"""encode_2655_sizing_rule_v1_20261130.py -- escalation #2655 (researcher 2026-11-30, Developer Mode: "pickup and do 2655"), the ruling of #2654.

Registers in config the rule that a subgroup is sized before its loop opens and an oversize read is served in parts:
  cfg_behaviour_rule 139 unit-sized-before-its-loop-and-read-in-parts, with its scope row ps Collection-Build.ps1 (delivered at the
                     first Collection-Build.ps1 call of a session, run or standard; design #2654 P3)
  cfg_utility        this migration's own row
Not placed in layer.run_start: that list holds only rules the start delivers, and a run session is shown this one at its first LayerNext.
Written through configmaint.apply_logged. Named snapshot before a live apply; after the live apply the file archives itself
(configmaint.archive_migration). Idempotent. Replaces the paused single-row Propose RUN-20261130_170443_286-CONFIGMAINT (Developer Mode
writes config by migration, USER-GUIDE section 4).
Usage: python iba/app/migration/encode_2655_sizing_rule_v1_20261130.py [--db PATH] [--dry-run] [--no-snapshot]
"""
import argparse
import pathlib
import sys

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "iba" / "app").is_dir())
sys.path.insert(0, str(ROOT))
from iba.app.handlers.configmaint import apply_logged, archive_migration  # noqa: E402
from iba.app.lib.cfg import Cfg  # noqa: E402

DEFAULT_DB = ROOT / "iba" / "app" / "db" / "iba.db"
RUN_ID = "DEVMODE-2655-SIZINGRULE-20261130"
MODULE = "encode_2655_sizing_rule_v1_20261130"
RULE = {
    "id": 139, "class": "development", "rule_key": "unit-sized-before-its-loop-and-read-in-parts",
    "rule_text": "Before a subgroup's loop opens at S1, the package sizes every read of that loop (S1, 1.1, 1.2, 2.1, the evidence validation, 3.1) against its limit in cfg_setting layer.read_types: from the data each read draws on that exist before S1 (occurrences, verses, lexicon, older observations), with a stated allowance for the observations the earlier steps will add, and LayerNext reports the sizes and which reads will be served in parts. Each read measures its package again when it is served. A read whose package exceeds its package_max_chars is served in several packets, each within the limit, never refused for size alone; the parts are drawn so that what one judgement needs stays in one packet, each later part shows what the earlier parts recorded, and the checks that span the unit (each occurrence in exactly one sense, every row closed) run over the whole unit when its last part is recorded. A limit is raised in place of a split only where the unit cannot be divided, with that reason in the setting's use text.",
    "source": "researcher, 2026-11-30, #2654, verbatim: \"previously I ruled that you need to size a subgroup before starting, and then split it into packets if needed. you abviously did not build this into package. Why not?\"; then: \"Yes, record and design\"; approved #2655, 2026-11-30, verbatim: \"pickup and do 2655\"",
    "enforced_by": "to be built under #2654: Collection-Build.ps1 -Action LayerNext (the size report before S1) and the Read commands of lib/readcommands.py (served in parts within package_max_chars); until then by Claude's own conduct: no oversize package is worked around, it is recorded on the run escalation",
    "active": 1, "enforcement_status": "buildable_not_built", "deliver_when": "always",
}


def plan(conn):
    ops = []
    if not conn.execute("SELECT 1 FROM cfg_behaviour_rule WHERE rule_key=?", (RULE["rule_key"],)).fetchone():
        if conn.execute("SELECT 1 FROM cfg_behaviour_rule WHERE id=?", (RULE["id"],)).fetchone():
            raise SystemExit(f"cfg_behaviour_rule id {RULE['id']} is taken by another rule: re-number before applying")
        ops.append(("cfg_behaviour_rule", "insert", {}, {**RULE, "added_at": "2026-11-30T17:30:00Z"}))
    if not conn.execute("SELECT 1 FROM cfg_rule_scope WHERE rule_ref='B:139'").fetchone():
        ops.append(("cfg_rule_scope", "insert", {}, {"rule_ref": "B:139", "scope_kind": "ps", "scope_value": "Collection-Build.ps1", "inactive": 0}))
    if not conn.execute("SELECT 1 FROM cfg_utility WHERE module=?", (MODULE,)).fetchone():
        ops.append(("cfg_utility", "insert", {}, {"module": MODULE, "file_path": f"iba/app/migration/{MODULE}.py",
                                                  "purpose": "migration of #2655: rule 139, a subgroup is sized before its loop and an oversize read is served in parts",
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
        print(f"named rollback snapshot: {dbsnapshot.snapshot('pre-2655-sizingrule-apply', named=True)}")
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
