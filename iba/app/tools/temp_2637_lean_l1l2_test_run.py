"""temp_2637_lean_l1l2_test_run.py -- #2637 v44, the lean package run, parts L1 and L2: the run session (/start-run, /close-run)
(outputs/escalation/2637-lean-package-run-v1-20261130.md, researcher 2026-11-30 "Approve as recommended").

Runs on a COPY of iba.db (never live); every file it writes is in a scratch folder.
  M   the migration applies and its re-run writes nothing; layer.run_start is set; the control map names the two commands
  R   compliance: the run mode delivers exactly the rules layer.run_start names, each one the standard start delivers; the standard and
      developer modes deliver what they did before the migration; the template of a run session says `Mode: run`, holds those rows only,
      and parse and session_mode read it back as run
  H   the point-of-use hook, run as Claude Code runs it (payload on stdin, the copy as IBA_RULES_DB, a scratch root): in a run session the
      first LayerNext call is shown no method rule (M:) and no USER-GUIDE lines and is far shorter; in a standard session it is shown them
  C   the close: SC18 finds a run session that served no packet; on the real entice window (since 2026-11-30T06:03:10Z, the transcripts of
      that run) it reports the Cycle audit's verdict for entice with the calls outside the package; the close titles carry SC18
Prints only failures and the count (B:20).
Usage: python iba/app/tools/temp_2637_lean_l1l2_test_run.py <db copy>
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
from iba.app.handlers import session_close as sc  # noqa: E402
from iba.app.lib import compliance  # noqa: E402
from iba.app.lib.cfg import Cfg  # noqa: E402

LIVE = ROOT / "iba" / "app" / "db" / "iba.db"
MIG = next(p for p in [ROOT / "iba" / "app" / "migration" / n / "encode_2637_lean_l1l2_v1_20261130.py" for n in ("", "archive")] if p.exists())
HOOK = ROOT / ".claude" / "hooks" / "rules_at_point_of_use.py"
SCRATCH = pathlib.Path(tempfile.mkdtemp(prefix="iba-2637-l1l2-"))
res = []


def case(cid, ok, ev=""):
    res.append(bool(ok))
    if not ok:
        print(f"[FAIL] {cid}: {str(ev)[:900]}")


def hook(db, root, sid):
    payload = {"tool_name": "PowerShell", "session_id": sid, "cwd": str(root),
               "tool_input": {"command": ".\\iba\\app\\ps\\Collection-Build.ps1 -Action LayerNext -Collection entice"}}
    r = subprocess.run([sys.executable, str(HOOK)], input=json.dumps(payload), capture_output=True, text=True, encoding="utf-8",
                       env={**os.environ, "IBA_RULES_DB": db})
    try:
        return json.loads(r.stdout or "{}")
    except ValueError:
        return {"raw": r.stdout, "err": r.stderr}


def reason(out) -> str:
    return str((out.get("hookSpecificOutput") or {}).get("permissionDecisionReason") or out.get("reason") or out)


def main(db):
    if pathlib.Path(db).resolve() == LIVE.resolve():
        sys.exit("refused: runs on a copy only")
    ro = sqlite3.connect(f"file:{pathlib.Path(db).as_posix()}?mode=ro", uri=True)
    before = {m: [r["id"] for r in compliance.rules(ro, m)] for m in ("standard", "developer")}
    ro.close()
    out = [subprocess.run([sys.executable, str(MIG), "--db", db, "--no-snapshot"], capture_output=True, text=True) for _ in range(2)]
    case("M1 the migration applies and its re-run writes nothing", "applied (run" in out[0].stdout and "already applied: 0" in out[1].stdout,
         (out[0].stdout[-400:], out[0].stderr[-800:], out[1].stdout[-200:]))
    cfg = Cfg(pathlib.Path(db))
    conn = cfg.conn
    rs = compliance.run_start(conn)
    case("M2 layer.run_start holds rules, point_of_use_drop and close_skip", rs.get("rules") and rs.get("point_of_use_drop") == ["M", "usage"]
         and rs.get("close_skip") == ["SC2", "SC15", "SC17"], rs)
    home = conn.execute("SELECT home FROM cfg_control_home WHERE kind='session_procedure'").fetchone()[0]
    case("M3 the control map names start-run.md and close-run.md, and both files exist", "start-run.md" in home and "close-run.md" in home
         and (ROOT / ".claude/commands/start-run.md").exists() and (ROOT / ".claude/commands/close-run.md").exists(), home)

    # R: compliance
    run_ids = [r["id"] for r in compliance.rules(conn, "run")]
    std = [r["id"] for r in compliance.rules(conn, "standard")]
    case("R1 the run mode delivers exactly the rules layer.run_start names", sorted(run_ids) == sorted(rs["rules"]), (sorted(set(rs["rules"]) ^ set(run_ids))))
    case("R2 each of them is one the standard start delivers", set(run_ids) <= set(std), set(run_ids) - set(std))
    case(f"R3 the run mode delivers fewer rules ({len(run_ids)} against {len(std)})", len(run_ids) < len(std))
    case("R4 the standard and developer modes deliver what they did before", all([r["id"] for r in compliance.rules(conn, m)] == before[m]
                                                                                  for m in ("standard", "developer")))
    cfg.conn.execute("UPDATE cfg_setting SET value=? WHERE key='compliance.dir'", (json.dumps((SCRATCH / "compliance").as_posix() + "/"),))
    cfg.conn.commit()
    import iba.app.lib.sessionwindow as sw
    real_root = sw.repo_root
    sw.repo_root = lambda: SCRATCH
    try:
        sid_run, sid_std = "aaaa1111-test-run", "bbbb2222-test-std"
        p_run, made = compliance.template(cfg, sid_run, "run")
        text = p_run.read_text(encoding="utf-8")
        rows = [ln.split("|")[1].strip() for ln in text.splitlines() if ln.startswith("| ") and not ln.startswith("| id") and ln.count("|") >= 4]
        case("R5 the run template says Mode: run and holds a row for each run rule only", made and "Mode: run" in text and sorted(rows) == sorted(run_ids),
             (text[:300], sorted(set(rows) ^ set(run_ids))))
        case("R6 parse and session_mode read the run mode back", compliance.parse(p_run)["mode"] == "run" and compliance.session_mode(cfg, sid_run) == "run")
        p_std, _ = compliance.template(cfg, sid_std, "standard")
        case("R7 a standard template reads back as standard", compliance.session_mode(cfg, sid_std) == "standard" and compliance.session_mode(cfg, "") == "standard")

        # H: the hook as Claude Code runs it
        hroot = SCRATCH / "hookroot"
        (hroot / ".claude").mkdir(parents=True, exist_ok=True)
        (hroot / "Logs").mkdir(exist_ok=True)
        shutil.copytree(SCRATCH / "compliance", hroot / "Logs" / "compliance")
        (hroot / "iba" / "app").mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / "iba" / "app" / "USER-GUIDE.md", hroot / "iba" / "app" / "USER-GUIDE.md")
        cfg.conn.execute("UPDATE cfg_setting SET value=? WHERE key='compliance.dir'", (json.dumps("Logs/compliance/"),))
        cfg.conn.commit()
        r_run = reason(hook(db, hroot, sid_run))
        (hroot / ".claude" / ".rules-shown.json").unlink(missing_ok=True)
        r_std = reason(hook(db, hroot, sid_std))
        case("H1 a standard session is shown the method rules and the USER-GUIDE lines", "- M:" in r_std and "How to run" in r_std, r_std[:400])
        case("H2 a run session is shown no method rule and no USER-GUIDE lines", "- M:" not in r_run and "How to run" not in r_run, r_run[:600])
        case(f"H3 the run session's first LayerNext is far shorter ({len(r_run)} characters against {len(r_std)})", len(r_run) * 4 < len(r_std), (len(r_run), len(r_std)))
        print(f"[info] point-of-use text of the first LayerNext: run {len(r_run)}, standard {len(r_std)} characters")
    finally:
        sw.repo_root = real_root

    # C: the close
    class D:
        pass
    d = D()
    d.conn = conn
    f = sc._sc18(cfg, d, "2099-01-01T00:00:00Z")
    case("C1 SC18: a run session that served no packet is a finding", len(f) == 1 and f[0]["key"] == "SC18:none", f)
    f = sc._sc18(cfg, d, "2026-11-30T06:03:10Z")
    ent = [x for x in f if x["key"] == "SC18:entice"]
    case("C2 SC18 on the real entice window reports the audit's verdict for entice, naming the calls outside the package",
         ent and "FAIL" in ent[0]["text"] and "call(s) outside the package" in ent[0]["text"], f)
    case("C3 the close report has an SC18 section", "SC18" in sc._STEP_TITLES)
    cfg.close()


if __name__ == "__main__":
    try:
        main(sys.argv[1])
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"{sum(res)} of {len(res)} passed")
