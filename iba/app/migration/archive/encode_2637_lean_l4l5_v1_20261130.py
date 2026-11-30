"""encode_2637_lean_l4l5_v1_20261130.py -- escalation #2637 v44, the lean package run, researcher 2026-11-30 "Approve as recommended"
(outputs/escalation/2637-lean-package-run-v1-20261130.md, option a), parts L4 and L5:

  L4  cfg_setting layer.refusals     PC-02 keys the three refusals of Answer -Items (lib/readanswer.stage_many, _sets_of; handler answer)
  L5  cfg_setting layer.run_output   new: terse_steps, the collection-build steps whose PS wrapper prints no run header (run.py _terse)

Through configmaint.apply_logged; named snapshot before a live apply. Idempotent.
Usage: python iba/app/migration/encode_2637_lean_l4l5_v1_20261130.py [--db PATH] [--dry-run] [--no-snapshot]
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
RUN_ID = "DEVMODE-2637-LEAN-L4L5-20261130"
MODULE = "encode_2637_lean_l4l5_v1_20261130"
NEW_KEYS = [{"key": "PC-02", "match": "-Items stands alone"},
            {"key": "PC-02", "match": "each item gives `set`"},
            {"key": "PC-02", "match": "-Items is a JSON array of items"}]
TERSE = ["collection.answer", "collection.answer_list", "collection.check_answer", "collection.layer_next", "collection.group_record",
         "collection.record_words", "collection.record_senses", "collection.record_enrichment", "collection.record_structure",
         "collection.record_sweep", "collection.record_evidence", "collection.record_elements", "collection.record_behaviours"]
RUN_OUTPUT_USE = ("#2637 L5: the output of the package commands in a reading run. terse_steps: the collection-build steps whose PS wrapper "
                  "(iba/app/ps/Collection-Build.ps1) prints only the result line, without the run header (work package, step, run id); "
                  "the run id stays in the run table. Read by iba/app/run.py (_terse), which returns it as `terse` with the result.")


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
    row = conn.execute("SELECT value FROM cfg_setting WHERE key='layer.run_output'").fetchone()
    val = json.dumps({"terse_steps": TERSE})
    if row is None:
        ops.append(("cfg_setting", "insert", {}, {"key": "layer.run_output", "value": val, "use": RUN_OUTPUT_USE, "module": "layer", "inactive": 0}))
    elif json.loads(row[0]) != {"terse_steps": TERSE}:
        ops.append(("cfg_setting", "update", {"key": "layer.run_output"}, {"value": val}))
    if not conn.execute("SELECT 1 FROM cfg_utility WHERE module=?", (MODULE,)).fetchone():
        ops.append(("cfg_utility", "insert", {}, {"module": MODULE, "file_path": f"iba/app/migration/{MODULE}.py",
                                                  "purpose": "migration of #2637 L4-L5: refusal keys of Answer -Items, cfg_setting layer.run_output",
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
        print(f"named rollback snapshot: {dbsnapshot.snapshot('pre-2637-lean-l4l5-apply', named=True)}")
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
