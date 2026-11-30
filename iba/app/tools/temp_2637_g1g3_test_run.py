"""temp_2637_g1g3_test_run.py -- #2637 v35 gaps G1-G3 (researcher 2026-11-30 "Approve all as recommended", option a of each).

Runs on a COPY of iba.db: applies migration encode_2637_g1g3_v1_20261130 (and again, to show it writes nothing), then
  G1  the commands LayerNext prints for every collection with a subgroup in flight, and the printed forms for a plain name and a name with an
      apostrophe, are each one command layer.cycle allowed_shell accepts; the double-quoted form it used to print is refused
  G2  takes the unread collection through the grouping to 3.2 with the test reader of temp_2637_answer_table_test_run.py, ONLY through the
      handlers; in the 3.1 and 3.2 packets, before the reader's own findings, it stages findings with and without a route and runs CheckAnswer:
      the route is taken by the item, a party finding without it is refused by RG-06, a wrong value is refused, a route on a statement is refused,
      a party finding with its route raises no route refusal; each test finding is withdrawn, and the run goes on to record as before
  G3  the transcript audit (lib/cycleview.transcript_calls) on a made transcript: a Read and a Grep of a view pass; a Grep of the folder, of a
      package file and outside it, and a Glob, are listed; and on the real window of the harden run (since 2026-11-30T04:54:42Z) with the old
      and the new layer.cycle: the four Grep calls on views listed before and passed after, the two double-quoted calls listed in both
Prints only failures and the count (B:20); deletes the view files it causes.
Usage: python iba/app/tools/temp_2637_g1g3_test_run.py <db copy> [collection]
"""
import json
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import temp_2637_answer_table_test_run as at  # noqa: E402
from iba.app.handlers import collectionbuild as h  # noqa: E402
from iba.app.lib import cycleview, layerloop, readanswer  # noqa: E402
from iba.app.lib.cfg import Cfg  # noqa: E402

MIG = next(p for p in [ROOT / "iba" / "app" / "migration" / n / "encode_2637_g1g3_v1_20261130.py" for n in ("", "archive")] if p.exists())
case = at.case
HARDEN_SINCE = "2026-11-30T04:54:42Z"


def ok_shell(cmd, pats):
    return cycleview._allowed_shell(cmd.split("   (")[0], pats)


def g2_probe(cfg, pid, command):
    """The G2 cases on a served 3.1 or 3.2 packet; every test finding is withdrawn after."""
    conn = cfg.conn
    p = readanswer.packet(conn, pid)
    tmpl = p["package"]["answer"]["findings"][0]
    routes = cfg.enum("observation_route")
    case(f"{command} T1 the answer form offers the route values", tmpl.get("route") == " | ".join(routes), tmpl.get("route"))
    take = [x["observation"] for x in p["package"]["to_take_up"]]
    uses = (tmpl["parts"]["item"] or "").split(" | ")
    r = at.Reader(cfg)

    def stage(sets, expect_ok=True, cid=None):
        o = r.stage(pid, "finding", sets, expect_ok=expect_ok, cid=cid)
        m = re.search(r"answer (\d+)", o.message)
        return o, (int(m.group(1)) if m else None)

    def withdraw(aid):
        if aid:
            w = h.answer(at.ctx(cfg, "collection.answer", Packet=str(pid), AnswerId=str(aid), Withdraw="true"))
            case(f"{command} withdraw test finding {aid}", w.condition == "ok", w.message)

    def check():
        return h.check_answer(at.ctx(cfg, "collection.check_answer", Packet=str(pid))).message

    if command == "ReadElements":      # G1 on real data: the subgroup is in flight at 3.1, so LayerNext prints a command with it
        nx = layerloop.next_action(conn, cfg, p["collection"])
        cmds = [c for c in nx.get("commands") or [] if "-Subgroup" in c]
        pats = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.cycle'").fetchone()[0])["allowed_shell"]
        case("G1d real: LayerNext prints a command with the subgroup in flight", bool(cmds), nx.get("commands"))
        for c in cmds:
            print("    G1d:", c[:160])
            case(f"G1d real: LayerNext's printed command is allowed: {c}", ok_shell(c, pats), c)
    base = ["basis=read", f"rests_on={','.join(map(str, take))}", "role=characteristic"]
    if command == "ReadElements" and "party" in uses:
        o, aid = stage(["key=tp1", "kind=party", f"text={r.text('the one who hardens is the bearer of the act, a test party')}", "parts.item=party", *base])
        msg = check()
        case(f"{command} T2 a party finding without a route is refused by RG-06", "carries its route" in msg and "RG-06" in msg, msg[:900])
        withdraw(aid)
        o, aid = stage(["key=tp2", "kind=party", f"text={r.text('the one who hardens is the bearer of the act, a test party')}", "parts.item=party", "route=Z", *base],
                       expect_ok=False)
        case(f"{command} T3 a route not among {routes} is refused at Answer", o.condition != "ok" and "route" in o.message, o.message[:400])
        withdraw(aid if o.condition == "ok" else None)
        o, aid = stage(["key=tp3", "kind=party", f"text={r.text('the one who hardens is the bearer of the act, a test party')}", "parts.item=party", "route=B", *base],
                       cid=f"{command} T4a a party finding with route B is staged")
        msg = check()
        case(f"{command} T4 a party finding with its route raises no route refusal", "carries its route" not in msg and "takes no route" not in msg
             and "held only on a party" not in msg, msg[:900])
        staged = json.loads(conn.execute("SELECT fields FROM read_answer WHERE id=?", (aid,)).fetchone()[0]) if aid else {}
        case(f"{command} T5 the staged finding holds route B", staged.get("route") == "B", staged)
        withdraw(aid)
    elif command == "ReadElements":
        case(f"{command} T2 the 3.1 item uses party (test cannot run otherwise)", False, uses)
    else:
        o, aid = stage(["key=tb1", "kind=statement", f"text={r.text('the collection shows a test behaviour with a route')}", "parts.item=flag",
                        "parts.flag_type=discovery", "route=A", *base], cid=f"{command} T6a a finding with a route is staged (the item takes the field)")
        msg = check()
        case(f"{command} T6 a route on a statement reaches the recorder and is refused there", "held only on a party or link finding" in msg, msg[:900])
        withdraw(aid)


def main(db, coll="taste"):
    if pathlib.Path(db).resolve() == at.LIVE.resolve():
        sys.exit("refused: runs on a copy only")
    import sqlite3
    ro = sqlite3.connect(f"file:{pathlib.Path(db).as_posix()}?mode=ro", uri=True)      # the copy before the migration: the old settings (B:11, read-only)
    old_items = json.loads(ro.execute("SELECT value FROM cfg_setting WHERE key='layer.answer_items'").fetchone()[0])
    old_cyc = json.loads(ro.execute("SELECT value FROM cfg_setting WHERE key='layer.cycle'").fetchone()[0])
    ro.close()
    out = [subprocess.run([sys.executable, str(MIG), "--db", db, "--no-snapshot"], capture_output=True, text=True) for _ in range(2)]
    case("M1 the migration applies and its re-run writes nothing", "applied (run" in out[0].stdout and "already applied: 0" in out[1].stdout,
         (out[0].stdout[-400:], out[0].stderr[-800:], out[1].stdout[-200:]))
    cfg = Cfg(pathlib.Path(db))
    conn = cfg.conn
    items = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.answer_items'").fetchone()[0])
    cyc = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.cycle'").fetchone()[0])
    b138 = conn.execute("SELECT rule_text FROM cfg_behaviour_rule WHERE id=138").fetchone()[0]
    case("M2 the finding item of ReadElements and ReadBehaviours takes route", all(items[c]["finding"]["fields"].get("route") == "str" for c in ("ReadElements", "ReadBehaviours")),
         [items[c]["finding"]["fields"] for c in ("ReadElements", "ReadBehaviours")])
    case("M3 layer.cycle view_tools is Read and Grep; B:138 names a Read or a search (Grep) of a packet's view",
         cyc.get("view_tools") == ["Read", "Grep"] and "a Read or a search (Grep) of a packet's view" in b138, (cyc.get("view_tools"), b138[-220:]))
    for cmd, old in (("ReadElements", old_items), ("ReadBehaviours", old_items)):
        try:
            readanswer.parse_fields(old[cmd]["finding"], ["route=A"], {})
            refused = False
        except readanswer.AnswerError:
            refused = True
        case(f"M4 synthetic: before the change the {cmd} finding refuses route (the gap)", refused)
        case(f"M5 after the change the {cmd} finding takes route", readanswer.parse_fields(items[cmd]["finding"], ["route=A"], {}).get("route") == "A")

    # ── G1 ──
    pats = cyc["allowed_shell"]
    ps = ".\\iba\\app\\ps\\Collection-Build.ps1"
    for name in ("hardening", "God's hardening", "exertion toward an end"):
        for c in layerloop._commands(ps, "harden", "1.1", name, "none") + layerloop._commands(ps, "harden", "1.1", name, "done"):
            case(f"G1a the printed command for subgroup {name!r} is allowed: {c}", ok_shell(c, pats), c)
    case("G1b synthetic: the double-quoted form LayerNext used to print is refused",
         not ok_shell(f'{ps} -Action ReadElements -Collection harden -Subgroup "hardening"', pats))
    seen = 0
    for (cname,) in conn.execute("SELECT name FROM collection WHERE deleted=0"):
        try:
            r = layerloop.next_action(conn, cfg, cname)
        except Exception:
            continue
        for c in r.get("commands") or []:
            if "-Subgroup" in c:
                seen += 1
                case(f"G1c real: LayerNext of {cname} prints an allowed command: {c}", ok_shell(c, pats), c)
    print(f"  (G1c: {seen} printed command(s) with a subgroup checked on the copy's collections)")

    # ── G2, inside the reader's run ──
    orig_stage = at.Reader.stage
    probed = set()

    def stage(self, pid, item, sets, parent=None, expect_ok=True, cid=None):
        if item == "finding" and pid not in probed:
            p = readanswer.packet(self.cfg.conn, pid)
            if p["command"] in ("ReadElements", "ReadBehaviours"):
                probed.add(pid)
                at.Reader.stage = orig_stage
                try:
                    g2_probe(self.cfg, pid, p["command"])
                finally:
                    at.Reader.stage = stage
        return orig_stage(self, pid, item, sets, parent=parent, expect_ok=expect_ok, cid=cid)
    at.Reader.stage = stage
    try:
        at.main(db, coll)
    finally:
        at.Reader.stage = orig_stage
    case("G2z both the 3.1 and the 3.2 packet were probed", len(probed) == 2, probed)

    # ── G3 ──
    wd = (ROOT / json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.working_dir'").fetchone()[0])).resolve()
    view = wd / "readelements-x-hardening-20261130t053405.md"
    with tempfile.TemporaryDirectory() as td:
        calls = [("Read", {"file_path": str(view)}), ("Grep", {"pattern": "VIEWGREP", "path": str(view)}),
                 ("Grep", {"pattern": "RG-06", "path": str(wd)}), ("Grep", {"pattern": "x", "path": str(wd / "layer-x-3.1-20261130.json")}),
                 ("Grep", {"pattern": "x", "path": str(ROOT / "iba" / "app" / "lib" / "x.md")}), ("Glob", {"pattern": "*.md", "path": str(wd)})]
        lines = [{"type": "assistant", "timestamp": "2026-11-30T00:00:01Z",
                  "message": {"content": [{"type": "tool_use", "name": n, "input": i} for n, i in calls]}}]
        (pathlib.Path(td) / "s.jsonl").write_text("\n".join(json.dumps(x) for x in lines), encoding="utf-8")
        listed, n = cycleview.transcript_calls({**cyc, "transcript_dir": td}, wd, "2026-11-30T00:00:00Z")
        listed_old, _ = cycleview.transcript_calls({**old_cyc, "transcript_dir": td}, wd, "2026-11-30T00:00:00Z")
    case("G3a synthetic: a Read and a Grep of a view pass; a Grep of the folder, a package file, a file outside, and a Glob are listed",
         n == 6 and len(listed) == 4 and not any("VIEWGREP" in x for x in listed), listed)
    case("G3b synthetic: under the old setting the Grep of the view is listed", len(listed_old) == 5 and any("VIEWGREP" in x for x in listed_old), listed_old)
    new, nn = cycleview.transcript_calls(cyc, wd, HARDEN_SINCE)
    old, no = cycleview.transcript_calls(old_cyc, wd, HARDEN_SINCE)
    # the window runs to now, so it also holds later sessions (this one among them): only the harden run's own calls are judged
    g_old = [x for x in old if " Grep: " in x and x[:19] < "2026-11-30T05:40:00"]
    g_new = [x for x in new if " Grep: " in x and x[:19] < "2026-11-30T05:40:00"]
    dq = [x for x in new if "PowerShell: .\\iba\\app\\ps\\Collection-Build.ps1 -Action ReadElements" in x and '-Subgroup "' in x]
    print(f"  (G3c real window since {HARDEN_SINCE}: {no} calls read; harden-run Grep listed: old {len(g_old)}, new {len(g_new)}; double-quoted calls {len(dq)})")
    for x in g_old + dq:
        print("    ", x[:150])
    case("G3c real: the Grep calls on views the harden run made are listed under the old setting and pass under the new", len(g_old) >= 4 and not g_new, (g_old, g_new))
    case("G3d real: the two double-quoted ReadElements calls are still listed (G1 fixes what is printed, not what was run)", len(dq) == 2, dq)


if __name__ == "__main__":
    try:
        main(*sys.argv[1:])
    finally:
        for v in at.views:
            for q in (pathlib.Path(v), pathlib.Path(v).parent / "archive" / pathlib.Path(v).name):
                if q.exists():
                    q.unlink()
        print(f"{sum(at.res)} of {len(at.res)} passed")
