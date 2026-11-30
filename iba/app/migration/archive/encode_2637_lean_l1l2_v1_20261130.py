"""encode_2637_lean_l1l2_v1_20261130.py -- escalation #2637 v44, the lean package run, researcher 2026-11-30 "Approve as recommended"
(outputs/escalation/2637-lean-package-run-v1-20261130.md, option a), parts L1 and L2, the run session:

  cfg_setting layer.run_start     new: what a run session (/start-run, compliance Mode Run) is given -- `rules`, the rule ids delivered at
                                  its start (lib/compliance.rules); `point_of_use_drop`, what the point-of-use hook leaves out in it
                                  (.claude/hooks/rules_at_point_of_use.run_drop); `close_skip`, the close checks it does not run
                                  (handlers/session_close; SC18 audits the run instead)
  cfg_control_home session_procedure   its home names .claude/commands/start-run.md and close-run.md
Through configmaint.apply_logged; named snapshot before a live apply. Idempotent.
Usage: python iba/app/migration/encode_2637_lean_l1l2_v1_20261130.py [--db PATH] [--dry-run] [--no-snapshot]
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
RUN_ID = "DEVMODE-2637-LEAN-L1L2-20261130"
MODULE = "encode_2637_lean_l1l2_v1_20261130"
RUN_START = {
    "rules": ["G:governance.study_status", "G:governance.escalation.scope",
              "B:2", "B:4", "B:16", "B:19", "B:20", "B:21", "B:22", "B:24", "B:27", "B:28", "B:34", "B:36", "B:99", "B:100", "B:102",
              "B:114", "B:116", "B:127", "B:130", "B:131", "B:132", "B:133", "B:134", "B:137", "B:138", "E:5"],
    "point_of_use_drop": ["M", "usage"],
    "close_skip": ["SC2", "SC15", "SC17"]}
RUN_START_USE = ("#2637 L1, L2: a run session, one subgroup of a collection through the analytic package (.claude/commands/start-run.md, close-run.md; "
                 "its compliance file says Mode: run). rules: the rule ids delivered at its start (lib/compliance.rules, mode run), the rules that bear on "
                 "reading through the package; every other rule still reaches it at its point of use. point_of_use_drop: what the point-of-use hook leaves "
                 "out in it (M, the method rules, which each read gives in its rules file, layer.run_output rules_dir; usage, the USER-GUIDE lines). "
                 "close_skip: the close checks it does not run (SC2 spine, SC15 control files, SC17 project map); SC18 audits the run (the Cycle audit of "
                 "each collection it served a packet of, from the session's start).")
HOME = ".claude/commands/ (start-project.md, session-close.md, developer-mode.md, exit-developer-mode.md, start-run.md, close-run.md)"


def plan(conn, strict=True):
    ops = []
    from iba.app.lib import compliance
    missing = [r for r in RUN_START["rules"] if not any(x["id"] == r for x in compliance.rules(conn, "standard"))]
    if missing:
        raise SystemExit(f"refused: rule(s) not delivered at a standard start, so not given to a run session: {missing}")
    row = conn.execute("SELECT value FROM cfg_setting WHERE key='layer.run_start'").fetchone()
    if row is None:
        ops.append(("cfg_setting", "insert", {}, {"key": "layer.run_start", "value": json.dumps(RUN_START), "use": RUN_START_USE, "module": "layer", "inactive": 0}))
    elif json.loads(row[0]) != RUN_START:
        ops.append(("cfg_setting", "update", {"key": "layer.run_start"}, {"value": json.dumps(RUN_START)}))
    if conn.execute("SELECT home FROM cfg_control_home WHERE kind='session_procedure'").fetchone()[0] != HOME:
        ops.append(("cfg_control_home", "update", {"kind": "session_procedure"}, {"home": HOME}))
    if not conn.execute("SELECT 1 FROM cfg_utility WHERE module=?", (MODULE,)).fetchone():
        ops.append(("cfg_utility", "insert", {}, {"module": MODULE, "file_path": f"iba/app/migration/{MODULE}.py",
                                                  "purpose": "migration of #2637 L1-L2: cfg_setting layer.run_start, the run session in the control map",
                                                  "inactive": 1, "config_exempt": 1, "config_exempt_reason": "a one-off migration; its values are the config it writes",
                                                  "crash_escalation_reviewed": 0, "crash_escalation_note": None}))
    return ops, 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=str(DEFAULT_DB))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-snapshot", action="store_true")
    a = ap.parse_args()
    live = pathlib.Path(a.db).resolve() == DEFAULT_DB.resolve()
    cfg = Cfg(pathlib.Path(a.db))
    conn = cfg.conn
    ops, _ = plan(conn, strict=not a.dry_run)
    if a.dry_run or not ops:
        print(("DRY RUN: " if a.dry_run else "already applied: ") + f"{len(ops)} write(s)")
        for t, op, where, set_ in ops:
            print(" ", t, op, where or {k: str(set_[k])[:60] for k in list(set_)[:3]})
        return 0
    if live and not a.no_snapshot:
        from iba.app.lib import dbsnapshot
        print(f"named rollback snapshot: {dbsnapshot.snapshot('pre-2637-lean-l1l2-apply', named=True)}")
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
        print(f"archived: {archive_migration(conn, RUN_ID, __file__)}")
        conn.commit()
    return 0


if __name__ == "__main__":
    sys.exit(main())
