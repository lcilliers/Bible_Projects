"""encode_2637_g1g3_v1_20261130.py -- escalation #2637 v35 gaps G1-G3, researcher 2026-11-30 (standard session bf435b31) "Approve all as
recommended" (option a of each):

  G1  code only: the commands LayerNext and the read commands print give a subgroup in single quotes (lib/layerloop.psq), which
      cfg_setting layer.cycle allowed_shell accepts; nothing in config changes.
  G2  cfg_setting layer.answer_items     the finding item of ReadElements and ReadBehaviours takes `route` (str), so a party or link
                                         finding carries its route as RG-06 demands (lib/readcommands puts its values in the answer form)
  G3  cfg_setting layer.cycle            view_tools ["Read", "Grep"]: the audit allows a Read or a Grep of one packet view (lib/cycleview)
      cfg_behaviour_rule 138             its last sentence names a Read or a search (Grep) of a packet's view, as its earlier
                                         "reads only the view" does
Through configmaint.apply_logged; named snapshot before a live apply. Idempotent.
Usage: python iba/app/migration/encode_2637_g1g3_v1_20261130.py [--db PATH] [--dry-run] [--no-snapshot]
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
RUN_ID = "DEVMODE-2637-G1G3-20261130"
MODULE = "encode_2637_g1g3_v1_20261130"
VIEW_TOOLS = ["Read", "Grep"]
CYCLE_USE_ADD = (" view_tools (#2637 G3): the tools that may read one packet view (.md) in layer.working_dir without failing the audit, "
                 "a Read or a search (Grep) of that file.")
ROUTE_NOTE = " route: on a party or link finding only, A, B or C (RG-06; meaning B:72)."
B138_OLD = "or a Read of a packet's view fails the run"
B138_NEW = "or a Read or a search (Grep) of a packet's view fails the run"


def _set(conn, key):
    return json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key=? AND inactive=0", (key,)).fetchone()[0])


def plan(conn, strict=True):
    ops = []
    reg, unkeyed, dead, n = refusalrules.build(ROOT, json.loads(json.dumps(refusalrules.load(conn))))
    if unkeyed or dead:
        msg = ("refused, nothing written:\n" + "\n".join(f"  no entry keys {s['site']}:{s['line']} {s['template'][:110]!r}" for s in unkeyed)
               + "".join(f"\n  entry keys no site: {e}" for e in dead))
        if strict:
            raise SystemExit(msg)
        print(msg)
    value = json.dumps(reg, ensure_ascii=False)
    if conn.execute("SELECT value FROM cfg_setting WHERE key=?", (refusalrules.SETTING,)).fetchone()[0] != value:
        ops.append(("cfg_setting", "update", {"key": refusalrules.SETTING}, {"value": value}))
    # G2
    ai = _set(conn, "layer.answer_items")
    before = json.dumps(ai, sort_keys=True)
    for cmd in ("ReadElements", "ReadBehaviours"):
        it = ai[cmd]["finding"]
        it["fields"]["route"] = "str"
        if ROUTE_NOTE.strip() not in it["note"]:
            it["note"] = it["note"].rstrip() + ROUTE_NOTE
    if json.dumps(ai, sort_keys=True) != before:
        ops.append(("cfg_setting", "update", {"key": "layer.answer_items"}, {"value": json.dumps(ai, ensure_ascii=False)}))
    # G3
    val, use = conn.execute("SELECT value, use FROM cfg_setting WHERE key='layer.cycle'").fetchone()
    cyc = json.loads(val)
    sets = {}
    if cyc.get("view_tools") != VIEW_TOOLS:
        cyc["view_tools"] = VIEW_TOOLS
        sets["value"] = json.dumps(cyc, ensure_ascii=False)
    if CYCLE_USE_ADD.strip() not in (use or ""):
        sets["use"] = (use or "").rstrip() + CYCLE_USE_ADD
    if sets:
        ops.append(("cfg_setting", "update", {"key": "layer.cycle"}, sets))
    text = conn.execute("SELECT rule_text FROM cfg_behaviour_rule WHERE id=138").fetchone()[0]
    if B138_NEW not in text:
        if B138_OLD not in text:
            raise SystemExit("refused: B:138 no longer holds the sentence this migration amends; re-read it")
        ops.append(("cfg_behaviour_rule", "update", {"id": 138}, {"rule_text": text.replace(B138_OLD, B138_NEW)}))
    if not conn.execute("SELECT 1 FROM cfg_utility WHERE module=?", (MODULE,)).fetchone():
        ops.append(("cfg_utility", "insert", {}, {"module": MODULE, "file_path": f"iba/app/migration/{MODULE}.py",
                                                  "purpose": "migration of #2637 G1-G3: route on the 3.1 and 3.2 finding item, view_tools in the Cycle audit, B:138 wording",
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
        print(f"named rollback snapshot: {dbsnapshot.snapshot('pre-2637-g1g3-apply', named=True)}")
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
