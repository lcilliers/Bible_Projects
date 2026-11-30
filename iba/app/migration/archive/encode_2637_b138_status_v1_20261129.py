"""encode_2637_b138_status_v1_20261129.py -- escalation #2637, design v2 F4: cfg_behaviour_rule 138 is now checked by a mechanical audit of the run
(Collection-Build.ps1 -Action Cycle -Since: refusals keyed, no crash, no stray file, no tool call outside the package in the session transcripts;
lib/cycleview.py). The audit checks only when it is run, so the rule is partially enforced: its enforced_by names the control.
Through configmaint.apply_logged. Idempotent. Usage: python iba/app/migration/encode_2637_b138_status_v1_20261129.py [--db PATH] [--dry-run]
"""
import argparse
import pathlib
import sys

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "iba" / "app").is_dir())
sys.path.insert(0, str(ROOT))
from iba.app.handlers.configmaint import apply_logged, archive_migration  # noqa: E402
from iba.app.lib.cfg import Cfg  # noqa: E402

DEFAULT_DB = ROOT / "iba" / "app" / "db" / "iba.db"
RUN_ID = "DEVMODE-2637-B138STATUS-20261129"
MODULE = "encode_2637_b138_status_v1_20261129"
SET = {"enforcement_status": "partially_enforced",
       "enforced_by": ("Collection-Build.ps1 -Action Cycle -Collection <name> -Since <the run's start> (lib/cycleview.py): every refusal line keyed, no crash, "
                       "no file the package commands do not write, and no tool call outside the package in the Claude Code session transcripts of the window "
                       "(cfg_setting layer.cycle allowed_shell, allowed_tools); the answers only through Collection-Build.ps1 -Action Answer (read_answer). "
                       "Partial: the audit checks only when it is run; the run and its result are recorded on the routine's escalation.")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=str(DEFAULT_DB))
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    cfg = Cfg(pathlib.Path(a.db))
    conn = cfg.conn
    cur = conn.execute("SELECT enforcement_status, enforced_by FROM cfg_behaviour_rule WHERE id=138").fetchone()
    ops = [] if cur == (SET["enforcement_status"], SET["enforced_by"]) else [("cfg_behaviour_rule", "update", {"id": 138}, SET)]
    if not conn.execute("SELECT 1 FROM cfg_utility WHERE module=?", (MODULE,)).fetchone():
        ops.append(("cfg_utility", "insert", {}, {"module": MODULE, "file_path": f"iba/app/migration/{MODULE}.py",
                                                  "purpose": "migration of #2637 design v2 F4: B:138 partially enforced by the Cycle audit",
                                                  "inactive": 1, "config_exempt": 1, "config_exempt_reason": "a one-off migration; its values are the config it writes",
                                                  "crash_escalation_reviewed": 0, "crash_escalation_note": None}))
    if a.dry_run or not ops:
        print(("DRY RUN: " if a.dry_run else "already applied: ") + f"{len(ops)} write(s)")
        return 0
    for t, op, where, set_ in ops:
        apply_logged(conn, RUN_ID, t, op, where, set_)
    conn.commit()
    print(f"applied (run {RUN_ID}): {len(ops)} write(s)")
    if pathlib.Path(a.db).resolve() == DEFAULT_DB.resolve():
        print(f"archived: {archive_migration(conn, RUN_ID, __file__)}")
        conn.commit()
    return 0


if __name__ == "__main__":
    sys.exit(main())
