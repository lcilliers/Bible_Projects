"""temp_2649_rules_hook_sessions_test_run.py -- #2649: .claude/hooks/rules_at_point_of_use.py keeps what it has shown per session
(.claude/rules-shown/<session_id>.json), so two sessions running at the same time do not reset each other's list.

Runs the hook as Claude Code does (JSON on stdin, a subprocess) on a scratch project root holding a copy of USER-GUIDE.md, against a COPY of
iba.db (IBA_RULES_DB). Prints only failures and the count (B:20).
Usage: python iba/app/tools/temp_2649_rules_hook_sessions_test_run.py <db copy>
"""
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[3]
HOOK = ROOT / ".claude" / "hooks" / "rules_at_point_of_use.py"
LIVE = ROOT / "iba" / "app" / "db" / "iba.db"
CALL = {"tool_name": "PowerShell", "tool_input": {"command": ".\\iba\\app\\ps\\Escalation.ps1 -Action Update -Id 1 -AnsweredBy Claude"}}
res = []


def case(cid, ok, ev=""):
    res.append(bool(ok))
    if not ok:
        print(f"[FAIL] {cid}: {str(ev)[:600]}")


def hook(db, root, session, call=CALL):
    p = subprocess.run([sys.executable, str(HOOK)], input=json.dumps({**call, "session_id": session, "cwd": str(root)}), capture_output=True,
                       text=True, env={**os.environ, "IBA_RULES_DB": db})
    out = json.loads(p.stdout or "{}")
    return "deny" if out.get("hookSpecificOutput", {}).get("permissionDecision") == "deny" else "allow"


def main(db):
    if pathlib.Path(db).resolve() == LIVE.resolve():
        sys.exit("refused: runs on a copy only")
    root = pathlib.Path(tempfile.mkdtemp(prefix="iba-2649-"))
    (root / ".claude").mkdir()
    (root / "iba" / "app").mkdir(parents=True)
    shutil.copy(ROOT / "iba" / "app" / "USER-GUIDE.md", root / "iba" / "app" / "USER-GUIDE.md")
    a, b = "aaaaaaaa-0000-0000-0000-000000000001", "bbbbbbbb-0000-0000-0000-000000000002"
    seq = [hook(db, root, s) for s in (a, b, a, b, a)]
    case("S1 two sessions alternating: each is refused once, then passes (before #2649: refused every time)",
         seq == ["deny", "deny", "allow", "allow", "allow"], seq)
    files = sorted(p.name for p in (root / ".claude" / "rules-shown").glob("*.json"))
    case("S2 one state file per session", files == [a + ".json", b + ".json"], files)
    st = json.loads((root / ".claude" / "rules-shown" / (a + ".json")).read_text(encoding="utf-8"))
    case("S3 the file holds its session's id and what it was shown", st["session_id"] == a and st["shown"], st)
    case("S4 no shared state file is written", not (root / ".claude" / ".rules-shown.json").exists())
    c = "cccc/../..\\x"
    seq = [hook(db, root, c), hook(db, root, c)]
    names = sorted(p.name for p in (root / ".claude" / "rules-shown").glob("*.json"))
    case("S5 a session id with path characters stays a file name inside the folder, refused once then passes",
         seq == ["deny", "allow"] and "cccc_______x.json" in names and len(list(root.rglob("*.json"))) == 3, (seq, names))
    seq = [hook(db, root, ""), hook(db, root, "")]
    case("S6 no session id: refused once then passes, kept as no-session", seq == ["deny", "allow"]
         and (root / ".claude" / "rules-shown" / "no-session.json").exists(), seq)
    case("S7 a call with no operation is allowed and writes nothing for a new session",
         hook(db, root, "dddd", {"tool_name": "Read", "tool_input": {"file_path": "x"}}) == "allow"
         and not (root / ".claude" / "rules-shown" / "dddd.json").exists())
    shutil.rmtree(root, ignore_errors=True)


if __name__ == "__main__":
    try:
        main(*sys.argv[1:])
    finally:
        print(f"{sum(res)} of {len(res)} passed")
