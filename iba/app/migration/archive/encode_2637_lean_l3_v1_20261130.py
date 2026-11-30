"""encode_2637_lean_l3_v1_20261130.py -- escalation #2637 v44, the lean package run, researcher 2026-11-30 "Approve as recommended"
(outputs/escalation/2637-lean-package-run-v1-20261130.md, option a), part L3, the rules of a read once per step, not in every packet view:

  cfg_setting layer.run_output   rules_dir: the subfolder of layer.working_dir that holds one rules file for each read and rules version
                                 (lib/readcommands._rules_file); its use text says so
  cfg_setting layer.refusals     PC-07 keys the refusal of a packet served under rules that have since changed (handler _answer_input)

Through configmaint.apply_logged; named snapshot before a live apply. Idempotent.
Usage: python iba/app/migration/encode_2637_lean_l3_v1_20261130.py [--db PATH] [--dry-run] [--no-snapshot]
"""
import argparse
import json
import pathlib
import sys

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "iba" / "app").is_dir())
sys.path.insert(0, str(ROOT))
from iba.app.handlers.configmaint import apply_logged, archive_migration  # noqa: E402
from iba.app.lib import refusalrules  # noqa: E402
from iba.app.lib.cfg import Cfg  # noqa: E402

DEFAULT_DB = ROOT / "iba" / "app" / "db" / "iba.db"
RUN_ID = "DEVMODE-2637-LEAN-L3-20261130"
MODULE = "encode_2637_lean_l3_v1_20261130"
NEW_KEYS = [{"key": "PC-07", "match": "changed after packet"}]
RULES_DIR = "rules"
USE_ADD = (" rules_dir (#2637 L3): the subfolder of layer.working_dir where each read's instruction (what to do, refused when, limits, the rules) "
           "is written once for each rules version, as rules-<command>-<version>.md; each packet view points to it instead of carrying it, and "
           "CheckAnswer and the Record refuse a packet served under an older version.")


def plan(conn, strict=True):
    ops = []
    reg = json.loads(json.dumps(refusalrules.load(conn)))
    have = {(e["key"], e["match"]) for e in reg["entries"]}
    for e in NEW_KEYS:
        if (e["key"], e["match"]) not in have:
            reg["entries"].append(dict(e))
    reg, unkeyed, dead, n = refusalrules.build(ROOT, reg)
    if unkeyed or dead:
        msg = ("refused, nothing written:\n" + "\n".join(f"  no entry keys {s['site']}:{s['line']} {s['template'][:110]!r}" for s in unkeyed)
               + "".join(f"\n  entry keys no site: {e}" for e in dead))
        if strict:
            raise SystemExit(msg)
        print(msg)
    value = json.dumps(reg, ensure_ascii=False)
    if conn.execute("SELECT value FROM cfg_setting WHERE key=?", (refusalrules.SETTING,)).fetchone()[0] != value:
        ops.append(("cfg_setting", "update", {"key": refusalrules.SETTING}, {"value": value}))
    val, use = conn.execute("SELECT value, use FROM cfg_setting WHERE key='layer.run_output'").fetchone()
    ro = json.loads(val)
    sets = {}
    if ro.get("rules_dir") != RULES_DIR:
        ro["rules_dir"] = RULES_DIR
        sets["value"] = json.dumps(ro)
    if USE_ADD.strip() not in (use or ""):
        sets["use"] = (use or "").rstrip() + USE_ADD
    if sets:
        ops.append(("cfg_setting", "update", {"key": "layer.run_output"}, sets))
    if not conn.execute("SELECT 1 FROM cfg_utility WHERE module=?", (MODULE,)).fetchone():
        ops.append(("cfg_utility", "insert", {}, {"module": MODULE, "file_path": f"iba/app/migration/{MODULE}.py",
                                                  "purpose": "migration of #2637 L3: rules_dir in cfg_setting layer.run_output, the refusal key of a packet under changed rules",
                                                  "inactive": 1, "config_exempt": 1, "config_exempt_reason": "a one-off migration; its values are the config it writes",
                                                  "crash_escalation_reviewed": 0, "crash_escalation_note": None}))
    return ops, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=str(DEFAULT_DB))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-snapshot", action="store_true")
    a = ap.parse_args()
    live = pathlib.Path(a.db).resolve() == DEFAULT_DB.resolve()
    cfg = Cfg(pathlib.Path(a.db))
    conn = cfg.conn
    ops, n = plan(conn, strict=not a.dry_run)
    if a.dry_run or not ops:
        print(("DRY RUN: " if a.dry_run else "already applied: ") + f"{len(ops)} write(s); {n} refusal sites")
        for t, op, where, set_ in ops:
            print(" ", t, op, where or {k: str(set_[k])[:60] for k in list(set_)[:3]})
        return 0
    if live and not a.no_snapshot:
        from iba.app.lib import dbsnapshot
        print(f"named rollback snapshot: {dbsnapshot.snapshot('pre-2637-lean-l3-apply', named=True)}")
    try:
        conn.execute("SAVEPOINT rel")
        for t, op, where, set_ in ops:
            apply_logged(conn, RUN_ID, t, op, where, set_)
        conn.execute("RELEASE rel")
        conn.commit()
    except Exception:
        conn.execute("ROLLBACK TO rel")
        conn.execute("RELEASE rel")
        raise
    print(f"applied (run {RUN_ID}): {len(ops)} write(s); {n} refusal sites keyed")
    if live:
        print(f"archived: {archive_migration(conn, RUN_ID, __file__)}")
        conn.commit()
    return 0


if __name__ == "__main__":
    sys.exit(main())
