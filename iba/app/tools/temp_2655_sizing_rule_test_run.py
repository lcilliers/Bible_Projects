"""temp_2655_sizing_rule_test_run.py -- #2655 (researcher 2026-11-30, "pickup and do 2655"): the migration that encodes rule 139,
unit-sized-before-its-loop-and-read-in-parts, the ruling of #2654.

Runs on a COPY of iba.db (never live).
  M   (on a copy taken before the live apply) the migration writes the rule, its scope row and its cfg_utility row through apply_logged, and its re-run writes nothing;
      on a later copy, the migration is in config
  D   delivery: the start (standard, run, developer) does not carry B:139; the run start stays a subset of the standard start
  H   the point-of-use hook, run as Claude Code runs it, shows B:139 at the first Collection-Build.ps1 LayerNext, and not at Escalation.ps1
  V   the config checks that bear on a new rule (rule scope, utility paths, hedge phrases, unenforced rules) report
      nothing new about it beyond the rule listed as buildable_not_built until #2654 is built
Prints only failures and the count (B:20).
Usage: python iba/app/tools/temp_2655_sizing_rule_test_run.py <db copy>
"""
import json
import os
import pathlib
import shutil
import sqlite3
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from iba.app.lib import cfgquality, compliance  # noqa: E402

LIVE = ROOT / "iba" / "app" / "db" / "iba.db"
MIG = next(p for p in [ROOT / "iba" / "app" / "migration" / n / "encode_2655_sizing_rule_v1_20261130.py" for n in ("", "archive")] if p.exists())
HOOK = ROOT / ".claude" / "hooks" / "rules_at_point_of_use.py"
SCRATCH = pathlib.Path(tempfile.mkdtemp(prefix="iba-2655-"))
res = []


def case(cid, ok, ev=""):
    res.append(bool(ok))
    if not ok:
        print(f"[FAIL] {cid}: {str(ev)[:900]}")


def checks(conn):
    app = ROOT / "iba" / "app"
    out = set()      # configmaint._validate_live opens the sibling databases beside the db file, so it cannot run on a scratch copy
    out |= set(cfgquality.find_rule_scope_gaps(conn, app))
    out |= set(cfgquality.find_utility_paths_missing(conn, ROOT))
    out |= set(cfgquality.find_hedge_phrases_in_active_config(conn))
    out |= set(cfgquality.find_unenforced_behaviour_rules(conn))
    return out


def hook(db, root, command):
    payload = {"tool_name": "PowerShell", "session_id": "cccc3333-test-2655", "cwd": str(root), "tool_input": {"command": command}}
    r = subprocess.run([sys.executable, str(HOOK)], input=json.dumps(payload), capture_output=True, text=True, encoding="utf-8",
                       env={**os.environ, "IBA_RULES_DB": db})
    try:
        o = json.loads(r.stdout or "{}")
    except ValueError:
        return f"raw: {r.stdout} {r.stderr}"
    return str((o.get("hookSpecificOutput") or {}).get("permissionDecisionReason") or o.get("reason") or o)


def main(db):
    if pathlib.Path(db).resolve() == LIVE.resolve():
        sys.exit("refused: runs on a copy only")
    conn = sqlite3.connect(db)
    conn.row_factory = sqlite3.Row
    before = checks(conn)
    # the migration was applied live 2026-11-30T17:10:55Z, so a later copy already holds it: checked in config, not re-run (as #2652, #2653)
    fresh = not conn.execute("SELECT 1 FROM cfg_utility WHERE module=?", (MIG.stem,)).fetchone()
    conn.close()

    if fresh:
        out = [subprocess.run([sys.executable, str(MIG), "--db", db, "--no-snapshot"], capture_output=True, text=True) for _ in range(2)]
        case("M1 the migration applies 3 writes and its re-run writes nothing", "applied (run DEVMODE-2655-SIZINGRULE-20261130): 3 write(s)"
             in out[0].stdout and "already applied: 0" in out[1].stdout, (out[0].stdout[-400:], out[0].stderr[-800:], out[1].stdout[-200:]))
        case("M2 a run on a copy leaves the migration file in place", MIG.exists())
    else:
        case("M1 the migration is in config", True)

    conn = sqlite3.connect(db)
    conn.row_factory = sqlite3.Row
    r = conn.execute("SELECT class, rule_key, active, enforcement_status, deliver_when, rule_text, source FROM cfg_behaviour_rule WHERE id=139").fetchone()
    case("M3 rule 139 is the proposed row, active, buildable_not_built", r and tuple(r)[:5] == ("development", "unit-sized-before-its-loop-and-read-in-parts", 1,
         "buildable_not_built", "always") and "never refused for size alone" in r[5] and '"pickup and do 2655"' in r[6], r)
    s = conn.execute("SELECT scope_kind, scope_value, inactive FROM cfg_rule_scope WHERE rule_ref='B:139'").fetchall()
    case("M4 its one scope row is ps Collection-Build.ps1", [tuple(x) for x in s] == [("ps", "Collection-Build.ps1", 0)], s)
    d = conn.execute("SELECT table_name, op FROM cfg_change_detail WHERE run_id='DEVMODE-2655-SIZINGRULE-20261130' ORDER BY id").fetchall()
    ins = [tuple(x) for x in d if x[1] == "insert"]
    case("M5 cfg_change_detail logs the three inserts under the run id (B:75), and after a live apply only the archive repoint besides",
         ins == [("cfg_behaviour_rule", "insert"), ("cfg_rule_scope", "insert"), ("cfg_utility", "insert")]
         and [tuple(x) for x in d if x[1] != "insert"] in ([], [("cfg_utility", "update")]), [tuple(x) for x in d])

    std = {x["id"] for x in compliance.rules(conn, "standard")}
    run = {x["id"] for x in compliance.rules(conn, "run")}
    dev = {x["id"] for x in compliance.rules(conn, "developer")}
    case("D1 no start delivers B:139 (it is a point-of-use rule)", "B:139" not in std | run | dev)
    case("D2 the run start stays a subset of the standard start", run <= std, run - std)

    hroot = SCRATCH / "hookroot"
    (hroot / ".claude").mkdir(parents=True)
    r1 = hook(db, hroot, ".\\iba\\app\\ps\\Collection-Build.ps1 -Action LayerNext -Collection desire")
    case("H1 the first Collection-Build.ps1 call is shown B:139", "B:139" in r1 and "unit-sized-before-its-loop-and-read-in-parts" in r1, r1[:600])
    r2 = hook(db, hroot, ".\\iba\\app\\ps\\Escalation.ps1 -Action List")
    case("H2 an Escalation.ps1 call is not shown B:139", "B:139" not in r2, r2[:300])

    after = checks(conn)
    new = sorted(after - before)
    unbuilt = [x for x in after if x.startswith("[development] #139 ") and x.endswith("buildable_not_built")]
    case("V1 the config checks report nothing new but the rule's own unbuilt state", len(unbuilt) == 1 and set(new) <= set(unbuilt), new)
    case("V2 the unenforced-rules report lists rule 139 until #2654 builds it", unbuilt, after)
    conn.close()


if __name__ == "__main__":
    try:
        main(sys.argv[1])
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"{sum(res)} of {len(res)} passed")
