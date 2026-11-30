"""temp_2637_lean_l3_test_run.py -- #2637 v44, the lean package run, part L3: the rules of a read once per step, not in every packet view
(outputs/escalation/2637-lean-package-run-v1-20261130.md, researcher 2026-11-30 "Approve as recommended").

Runs on two COPIES of iba.db (never live); on each copy surfaces.exports_root and layer.working_dir are first pointed at a scratch folder (#2642).
  M   the migration applies and its re-run writes nothing; layer.run_output rules_dir is set; every refusal site is keyed
  A   copy A: the whole test reading of temp_2637_answer_table_test_run.py (grouping to 3.2) passes unchanged; then every packet it served
      points to the rules file of its read (one file for each read, every packet of a read the same version), its views carry the pointer
      and none of the instruction sections, the rules file carries them all; the views shrink; the Read message names the rules file; the
      Cycle audit lists no rules file as another file, and a Read of a rules file passes the transcript audit
  B   copy B: a GroupPull packet; a rule of the grouping changed in cfg_method_rule refuses CheckAnswer and GroupRecord [PC-07]; the rule put
      back, that refusal is gone; a packet with no rules pointer (served before L3) shows the whole instruction in its view
Prints only failures and the count (B:20).
Usage: python iba/app/tools/temp_2637_lean_l3_test_run.py <db copy A> <db copy B> [collection]
"""
import json
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import temp_2637_answer_table_test_run as at  # noqa: E402
from iba.app.handlers import collectionbuild as h  # noqa: E402
from iba.app.lib import cycleview, readcommands as rc, refusalrules  # noqa: E402
from iba.app.lib.cfg import Cfg  # noqa: E402

MIG = next(p for p in [ROOT / "iba" / "app" / "migration" / n / "encode_2637_lean_l3_v1_20261130.py" for n in ("", "archive")] if p.exists())
case = at.case
SCRATCH = pathlib.Path(tempfile.mkdtemp(prefix="iba-2637-l3-"))
SECTIONS = ("## What to do", "## Refused when (by rule)", "## Limits", "## The rules\n")


def prepare(db):
    if pathlib.Path(db).resolve() == at.LIVE.resolve():
        sys.exit("refused: runs on a copy only")
    out = [subprocess.run([sys.executable, str(MIG), "--db", db, "--no-snapshot"], capture_output=True, text=True) for _ in range(2)]
    import sqlite3
    c = sqlite3.connect(db)
    for k in ("surfaces.exports_root", "layer.working_dir"):
        d = SCRATCH / pathlib.Path(db).stem / k
        d.mkdir(parents=True, exist_ok=True)
        c.execute("UPDATE cfg_setting SET value=? WHERE key=?", (json.dumps(d.as_posix()), k))
    c.commit()
    c.close()
    return out


def run_a(db, coll):
    out = prepare(db)
    case("M1 the migration applies and its re-run writes nothing", "applied (run" in out[0].stdout and "already applied: 0" in out[1].stdout,
         (out[0].stdout[-400:], out[0].stderr[-800:], out[1].stdout[-200:]))
    cfg = Cfg(pathlib.Path(db))
    conn = cfg.conn
    case("M2 layer.run_output rules_dir is rules", json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.run_output'").fetchone()[0]).get("rules_dir") == "rules")
    _, unkeyed, dead, _ = refusalrules.build(ROOT, refusalrules.load(conn))
    case("M3 every refusal site keyed, no entry dead", not unkeyed and not dead, (unkeyed[:3], dead[:3]))
    first = conn.execute("SELECT coalesce(max(id), 0) FROM read_packet").fetchone()[0]
    cfg.close()
    msgs = []
    real_note = h._packet_note
    h._packet_note = lambda ctx, r, record: msgs.append(real_note(ctx, r, record)) or msgs[-1]
    n0 = len(at.res)
    at.main(db, coll)
    h._packet_note = real_note
    case(f"A1 the whole test reading passes with the rules in their files ({len(at.res) - n0} cases)", all(at.res[n0:]))
    cfg = Cfg(pathlib.Path(db))
    conn = cfg.conn
    pk = [(r[0], r[1], json.loads(r[2]), json.loads(r[3] or "[]")) for r in
          conn.execute("SELECT id, command, package, views FROM read_packet WHERE id > ? ORDER BY id", (first,))]
    case("A2 the run served packets of several reads", len({c for _, c, _, _ in pk}) >= 5, sorted({c for _, c, _, _ in pk}))
    by_cmd = {}
    with_view, without_view, n_views = 0, 0, 0
    for pid, cmd, pkg, views in pk:
        ref = pkg.get("rules")
        if not ref:
            case(f"A3 packet {pid} ({cmd}) points to the rules of its read", False, list(pkg))
            continue
        by_cmd.setdefault(cmd, set()).add((ref["file"], ref["version"]))
        rf = pathlib.Path(ref["file"])
        rtext = rf.read_text(encoding="utf-8") if rf.exists() else ""
        case(f"A4 the rules file of {cmd} holds every instruction section", rtext.startswith(f"# The rules of {cmd} -- version {ref['version']}")
             and all(s in rtext for s in SECTIONS), (rf, rtext[:300]))
        case(f"A5 the version of packet {pid} is the hash of its instruction and the file is in the working folder's rules folder",
             ref["version"] == rc.rules_version(pkg["instruction"]) and rf.parent.name == "rules" and rf.name == f"rules-{cmd.lower()}-{ref['version']}.md", ref)
        text = "".join(pathlib.Path(v).read_text(encoding="utf-8") for v in views if pathlib.Path(v).exists())
        n_views += sum(1 for v in views if pathlib.Path(v).exists())
        case(f"A6 the view of packet {pid} carries the pointer and no instruction section", text and "## The rules of this read" in text and ref["file"] in text
             and not any(s in text for s in SECTIONS), text[:600])
        with_view += len(text)
        bare = dict(pkg)
        bare.pop("rules")
        without_view += len("".join(rc.view(conn, bare)))
    case("A7 one rules file for each read: every packet of a read has the same version", by_cmd and all(len(v) == 1 for v in by_cmd.values()), by_cmd)
    case(f"A8 the views shrink: {with_view} characters against {without_view} with the instruction in each ({n_views} view files)",
         0 < with_view < without_view and n_views > 0, (with_view, without_view))
    print(f"[info] views {with_view} chars with L3, {without_view} without: {100 - 100 * with_view // max(without_view, 1)}% less")
    case("A9 the Read message names the rules file of the read", msgs and all("the rules of this read, read once" in m and "/rules/rules-" in m for m in msgs if m),
         msgs[:2])
    r = cycleview.build(conn, cfg, coll, None, None)
    case("A10 the Cycle audit lists no rules file as another file", not any("/rules/" in p for p in r["other_files"]), r["other_files"])
    cyc = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.cycle'").fetchone()[0])
    wd = pathlib.Path(json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.working_dir'").fetchone()[0]))
    rfile = next(iter(next(iter(by_cmd.values()))))[0]
    with tempfile.TemporaryDirectory() as td:
        lines = [{"type": "assistant", "timestamp": "2026-11-30T00:00:01Z", "message": {"content": [
            {"type": "tool_use", "name": "Read", "input": {"file_path": rfile}},
            {"type": "tool_use", "name": "Read", "input": {"file_path": str(wd.parent / "elsewhere.md")}}]}}]
        (pathlib.Path(td) / "s.jsonl").write_text("\n".join(json.dumps(x) for x in lines), encoding="utf-8")
        calls, n = cycleview.transcript_calls({**cyc, "transcript_dir": td}, wd, "2026-11-30T00:00:00Z")
    case("A11 a Read of a rules file passes the transcript audit; a Read outside the working folder is listed",
         n == 2 and len(calls) == 1 and "elsewhere.md" in calls[0], (n, calls))
    cfg.close()


def run_b(db, coll):
    prepare(db)
    cfg = Cfg(pathlib.Path(db))
    conn = cfg.conn
    o = h.group_pull(at.ctx(cfg, "collection.group_pull", Collection=coll))
    p = at.packet_of(cfg, o)
    case("B0 GroupPull serves a packet with a rules pointer", p is not None and p["package"].get("rules"), o.message[:300])
    if p is None:
        return
    pid = p["id"]
    rt = rc.settings(cfg)["grouping"]
    code = next(c for c in rt["rules"] if not str(c).startswith("B:"))
    key, text = conn.execute("SELECT rule_key, rule_text FROM cfg_method_rule WHERE active=1 AND (rule_key=? OR rule_key LIKE ?)", (code, code + " %")).fetchone()
    case("B1 with the rules unchanged the packet is current", rc.rules_stale(conn, dict(p["package"], packet=pid)) is None)
    conn.execute("UPDATE cfg_method_rule SET rule_text=? WHERE rule_key=?", (text + " (changed by the copy test)", key))
    conn.commit()
    c = h.check_answer(at.ctx(cfg, "collection.check_answer", Packet=str(pid)))
    g = h.group_record(at.ctx(cfg, "collection.group_record", Packet=str(pid)))
    case("B2 a rule of the read changed: CheckAnswer is refused, naming both versions [PC-07]", c.condition == "refused" and "changed after packet" in c.message
         and "[PC-07]" in c.message and p["package"]["rules"]["version"] in c.message, c.message)
    case("B3 and GroupRecord is refused the same way, nothing written", g.condition == "refused" and "changed after packet" in g.message
         and conn.execute("SELECT state FROM read_packet WHERE id=?", (pid,)).fetchone()[0] == "open", g.message)
    conn.execute("UPDATE cfg_method_rule SET rule_text=? WHERE rule_key=?", (text, key))
    conn.commit()
    c = h.check_answer(at.ctx(cfg, "collection.check_answer", Packet=str(pid)))
    case("B4 the rule put back: the rules refusal is gone (the packet is refused only for its unanswered items)", "changed after packet" not in c.message, c.message)
    bare = dict(p["package"])
    bare.pop("rules")
    text = "".join(rc.view(conn, bare))
    case("B5 a packet with no rules pointer (served before L3) shows the whole instruction in its view", all(s in text for s in SECTIONS), text[:400])
    at.views.extend(p["views"])
    cfg.close()


if __name__ == "__main__":
    a, b = sys.argv[1], sys.argv[2]
    coll = sys.argv[3] if len(sys.argv) > 3 else "taste"
    try:
        run_b(b, coll)
        run_a(a, coll)
    finally:
        for v in at.views:
            for q in (pathlib.Path(v), pathlib.Path(v).parent / "archive" / pathlib.Path(v).name):
                if q.exists():
                    q.unlink()
        print(f"{sum(at.res)} of {len(at.res)} passed")
