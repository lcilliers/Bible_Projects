"""encode_2654_parts_alone_v1_20261130.py -- escalation #2654 v8 (researcher 2026-11-30, Developer Mode): "I approve with this, but with the
retention of the volume check in a sub group, and where the subgroup is still to large, that it can be split into packets.  there is no need to
consolidate the packets in the verse reading phase, it can be pulled together in the inner being meaning phase."

The parts of a unit served in parts are judged each on its own; at the verse-reading steps nothing is carried across parts:
  cfg_setting layer.answer_items   ReadSenses loses `extend` (a sense continued from an earlier part); a part's senses stand alone
  cfg_behaviour_rule 139           its sentence on the parts: each part judged on its own, pulled together at the inner-being steps (3.1, 3.2)
  cfg_utility                      this migration's own row
The generic `refers` support of lib/readanswer.py (stage, assemble_unit) stays, with its keyed refusals; no read uses it now.
Written through configmaint.apply_logged. Named snapshot before a live apply; after the live apply the file archives itself. Idempotent.
Usage: python iba/app/migration/encode_2654_parts_alone_v1_20261130.py [--db PATH] [--dry-run] [--no-snapshot]
"""
import argparse
import json
import pathlib
import sys

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "iba" / "app").is_dir())
sys.path.insert(0, str(ROOT))
from iba.app.handlers.configmaint import apply_logged, archive_migration  # noqa: E402
from iba.app.lib.cfg import Cfg  # noqa: E402

DEFAULT_DB = ROOT / "iba" / "app" / "db" / "iba.db"
RUN_ID = "DEVMODE-2654-PARTSALONE-20261130"
MODULE = "encode_2654_parts_alone_v1_20261130"
OLD = ("the parts are drawn so that what one judgement needs stays in one packet, each later part shows what the earlier parts recorded, and the "
       "checks that span the unit (each occurrence in exactly one sense, every row closed) run over the whole unit when its last part is recorded.")
NEW = ("the parts are drawn so that what one judgement needs stays in one packet, and each part is judged on its own: at the verse-reading steps "
       "(1.1, 1.2) nothing is carried or consolidated across parts, and what is alike across parts is pulled together at the inner-being steps "
       "(3.1, 3.2); the checks that span the unit (each occurrence in exactly one sense, every row closed) run over the parts together when the "
       "unit is recorded.")
SOURCE_ADD = ('; #2654 v8, verbatim: "there is no need to consolidate the packets in the verse reading phase, it can be pulled together in the '
              'inner being meaning phase."')


def plan(conn):
    ops = []
    ai = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.answer_items'").fetchone()[0])
    if "extend" in ai.get("ReadSenses", {}):
        del ai["ReadSenses"]["extend"]
        ops.append(("cfg_setting", "update", {"key": "layer.answer_items"}, {"value": json.dumps(ai, ensure_ascii=False)}))
    text, source = conn.execute("SELECT rule_text, source FROM cfg_behaviour_rule WHERE id=139").fetchone()
    if OLD in text:
        ops.append(("cfg_behaviour_rule", "update", {"id": 139}, {"rule_text": text.replace(OLD, NEW), "source": source + SOURCE_ADD}))
    elif NEW not in text:
        raise SystemExit("cfg_behaviour_rule 139 is not the text this migration was written against")
    if not conn.execute("SELECT 1 FROM cfg_utility WHERE module=?", (MODULE,)).fetchone():
        ops.append(("cfg_utility", "insert", {}, {"module": MODULE, "file_path": f"iba/app/migration/{MODULE}.py",
                                                  "purpose": "migration of #2654 v8: the parts of a unit are judged each on its own; nothing is consolidated at 1.1 and 1.2",
                                                  "inactive": 1, "config_exempt": 1, "config_exempt_reason": "a one-off migration; its values are the config it writes",
                                                  "crash_escalation_reviewed": 0, "crash_escalation_note": None}))
    return ops


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=str(DEFAULT_DB))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-snapshot", action="store_true")
    a = ap.parse_args()
    live = pathlib.Path(a.db).resolve() == DEFAULT_DB.resolve()
    conn = Cfg(pathlib.Path(a.db)).conn
    ops = plan(conn)
    if a.dry_run or not ops:
        print(("DRY RUN: " if a.dry_run else "already applied: ") + f"{len(ops)} write(s)")
        for t, op, where, set_ in ops:
            print(" ", t, op, where or {k: set_[k] for k in list(set_)[:3]})
        return 0
    if live and not a.no_snapshot:
        from iba.app.lib import dbsnapshot
        print(f"named rollback snapshot: {dbsnapshot.snapshot('pre-2654-partsalone-apply', named=True)}")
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
    print(f"applied (run {RUN_ID}): {len(ops)} write(s)")
    if live:
        new = archive_migration(conn, RUN_ID, __file__)
        conn.commit()
        print(f"archived: {new}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
