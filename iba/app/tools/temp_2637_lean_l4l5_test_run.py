"""temp_2637_lean_l4l5_test_run.py -- #2637 v44, the lean package run, parts L4 and L5 (outputs/escalation/2637-lean-package-run-v1-20261130.md,
researcher 2026-11-30 "Approve as recommended").

Runs on two COPIES of iba.db (never live). On each copy the report and view folders (surfaces.exports_root, governance.oneoff_report_archive_dir,
layer.working_dir) are first pointed at a scratch folder, so nothing is written into the live folders (#2642).
  M   the migration applies and its re-run writes nothing; layer.run_output names the terse steps; every refusal site is keyed
  A   copy A: the whole test reading of temp_2637_answer_table_test_run.py (grouping to 3.2, every item kind of every read), with each item staged
      through Answer -Items (an array of one) instead of -Item/-Set: every case of that test must pass unchanged
  B   copy B: on a real GroupPull packet, -Items with several items: bad JSON, an empty array, -Items with -Item, a mixed array (one staged, two
      refused and listed by place with their rule), a repeat, then the whole grouping in one call, CheckAnswer and GroupRecord pass; the items
      file is deleted after every call
  T   L5: run._terse names the steps of layer.run_output and no other
  P   the PS wrapper (iba/app/ps/Collection-Build.ps1) with a stand-in `python` that captures what it is given: -Items reaches Python whole
      (double quotes, a doubled apostrophe, Greek and Hebrew letters), the run header is left out when the result is terse and printed when not
Prints only failures and the count (B:20).
Usage: python iba/app/tools/temp_2637_lean_l4l5_test_run.py <db copy A> <db copy B> [collection]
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
from iba.app import run as runmod  # noqa: E402
from iba.app.handlers import collectionbuild as h  # noqa: E402
from iba.app.lib import readanswer, refusalrules  # noqa: E402
from iba.app.lib.cfg import Cfg  # noqa: E402

MIG = next(p for p in [ROOT / "iba" / "app" / "migration" / n / "encode_2637_lean_l4l5_v1_20261130.py" for n in ("", "archive")] if p.exists())
case = at.case
SCRATCH = pathlib.Path(tempfile.mkdtemp(prefix="iba-2637-l4l5-"))
FILES = []


def prepare(db):
    """Apply the migration twice and point the copy's output folders at the scratch folder."""
    if pathlib.Path(db).resolve() == at.LIVE.resolve():
        sys.exit("refused: runs on a copy only")
    out = [subprocess.run([sys.executable, str(MIG), "--db", db, "--no-snapshot"], capture_output=True, text=True) for _ in range(2)]
    import sqlite3
    c = sqlite3.connect(db)
    for k in ("surfaces.exports_root", "layer.working_dir"):      # the archive folder (governance.oneoff_report_archive_dir) is a subfolder name
        d = SCRATCH / pathlib.Path(db).stem / k
        d.mkdir(parents=True, exist_ok=True)
        c.execute("UPDATE cfg_setting SET value=? WHERE key=?", (json.dumps(d.as_posix()), k))
    c.commit()
    c.close()
    return out


def items_call(cfg, pid, els, raw=None, **more):
    f = SCRATCH / f"items-{len(FILES)}.json"
    f.write_text(raw if raw is not None else json.dumps(els, ensure_ascii=False), encoding="utf-8")
    FILES.append(f)
    return h.answer(at.ctx(cfg, "collection.answer", Packet=str(pid), ItemsFile=str(f), **more))


def staged(conn, pid):
    return conn.execute("SELECT count(*) FROM read_answer WHERE packet_id=? AND state='staged'", (pid,)).fetchone()[0]


def run_a(db, coll):
    out = prepare(db)
    case("M1 the migration applies and its re-run writes nothing", "applied (run" in out[0].stdout and "already applied: 0" in out[1].stdout,
         (out[0].stdout[-400:], out[0].stderr[-800:], out[1].stdout[-200:]))
    cfg = Cfg(pathlib.Path(db))
    ro = json.loads(cfg.conn.execute("SELECT value FROM cfg_setting WHERE key='layer.run_output'").fetchone()[0])
    case("M2 layer.run_output names the answer, check, LayerNext and record steps", {"collection.answer", "collection.check_answer", "collection.layer_next",
         "collection.record_elements", "collection.group_record"} <= set(ro["terse_steps"]), ro)
    _, unkeyed, dead, _ = refusalrules.build(ROOT, refusalrules.load(cfg.conn))
    case("M3 every refusal site keyed, no entry dead", not unkeyed and not dead, (unkeyed[:3], dead[:3]))
    # T: L5
    case("T1 a terse step is terse", runmod._terse(cfg, "collection.answer") and runmod._terse(cfg, "collection.record_words"))
    case("T2 a step not named is not terse (a read, a status)", not runmod._terse(cfg, "collection.read_words") and not runmod._terse(cfg, "collection.status"))
    cfg.close()

    # A: every item of the test reading through -Items
    def stage(self, pid, item, sets, parent=None, expect_ok=True, cid=None):
        el = {"item": item, "set": list(sets)}
        if parent is not None:
            el["parent"] = parent
        o = items_call(self.cfg, pid, [el])
        at.log.append((item, o.condition, o.message[:300]))
        if expect_ok and o.condition != "ok":
            case(cid or f"A stage {item} through -Items", False, o.message)
        return o
    at.Reader.stage = stage
    n0 = len(at.res)
    at.main(db, coll)
    case(f"A1 the whole test reading passes with every item staged through -Items ({len(at.res) - n0} cases)", all(at.res[n0:]))


def run_b(db, coll):
    prepare(db)
    cfg = Cfg(pathlib.Path(db))
    conn = cfg.conn
    o = h.group_pull(at.ctx(cfg, "collection.group_pull", Collection=coll))
    p = at.packet_of(cfg, o)
    case("B0 GroupPull serves a packet", p is not None, o.message[:300])
    if p is None:
        return
    pid, rows = p["id"], p["package"]["rows"]
    view = "".join(pathlib.Path(v).read_text(encoding="utf-8") for v in p["views"])
    case("B1 the view shows the -Items form", f"-Action Answer -Packet {pid} -Items '[" in view, view[-900:])
    gname = f"{coll} in one call"
    b = items_call(cfg, pid, None, raw="[{\"item\": \"group\",")
    case("B2 bad JSON is refused whole, nothing staged", b.condition == "refused" and "not a JSON array" in b.message and staged(conn, pid) == 0, b.message)
    b = items_call(cfg, pid, [])
    case("B3 an empty array is refused [PC-02]", b.condition == "refused" and "JSON array of items" in b.message and "[PC-02]" in b.message, b.message)
    b = items_call(cfg, pid, [{"item": "group", "set": {"name": gname}}], Item="group")
    case("B4 -Items with -Item is refused, nothing staged [PC-02]", b.condition == "refused" and "stands alone" in b.message and "[PC-02]" in b.message
         and staged(conn, pid) == 0, b.message)
    b = items_call(cfg, pid, [{"item": "group", "set": {"name": gname, "definition": "Test answer of the copy run: a subgroup staged before the bad item."}}, {"item": "group"}])
    case("B5 an item without `set` is refused by place [PC-02], the other staged", b.condition == "refused" and "item 2 (group)" in b.message
         and "each item gives `set`" in b.message and "[PC-02]" in b.message and staged(conn, pid) == 1, b.message)
    readanswer.withdraw(conn, pid, conn.execute("SELECT max(id) FROM read_answer WHERE packet_id=? AND state='staged'", (pid,)).fetchone()[0])
    conn.commit()
    mixed = [{"item": "group", "set": ["name=" + gname, "definition=Test answer of the copy run: the subgroup that gathers the two surfaces, staged in one call."]},
             {"item": "placement", "set": {"surface": "nosuchword", "group": gname}},
             {"item": "placement", "set": {"surface": rows[0]["surface"], "colour": "red"}}]
    b = items_call(cfg, pid, mixed)
    case("B6 a mixed array: the good item staged, the two bad ones listed by place with their rule, nothing written for them",
         b.condition == "refused" and b.message.startswith("1 of 3 item(s) staged") and "item 2 (placement)" in b.message and "[PC-03]" in b.message
         and "item 3 (placement)" in b.message and "it takes:" in b.message and staged(conn, pid) == 1, b.message)
    b = items_call(cfg, pid, [{"item": "group", "set": {"name": gname, "definition": "Test answer of the copy run: the same subgroup named once more, in new words."}}])
    case("B7 a repeat of a staged item is refused, naming the answer to replace", b.condition == "refused" and "-AnswerId" in b.message and staged(conn, pid) == 1,
         b.message)
    whole = [{"item": "placement", "set": {"surface": r["surface"], "group": gname, "certainty": "decided"}} for r in rows]
    b = items_call(cfg, pid, whole)
    case(f"B8 every placement ({len(rows)}) in one call is staged", b.condition == "ok" and b.message.startswith(f"{len(rows)} of {len(rows)} item(s) staged")
         and "CheckAnswer -Packet" in b.message and staged(conn, pid) == len(rows) + 1, b.message)
    lst = h.answer_list(at.ctx(cfg, "collection.answer_list", Packet=str(pid)))
    case("B9 AnswerList shows nothing unanswered", "still unanswered: 0" in lst.message, lst.message[-400:])
    c, o = at.record(cfg, "collection.group_record", "group_record", pid)
    case("B10 CheckAnswer and GroupRecord pass on the items staged in one call", c.condition == "ok" and o.condition == "ok", (c.message, o.message))
    case("B11 the items file is deleted after every call", not any(f.exists() for f in FILES), [str(f) for f in FILES if f.exists()])
    at.views.extend(p["views"])
    cfg.close()


PS_FAKE = r"""
$real = (Get-Command python -CommandType Application | Select-Object -First 1).Source
function python {
    if ($args[0] -eq '-c') { return (& $real @args) }
    $out = [ordered]@{ args = @($args) }
    $i = [array]::IndexOf($args, ($args | Where-Object { $_ -like 'ItemsFile=*' } | Select-Object -First 1))
    if ($i -ge 0) { $out.items = [IO.File]::ReadAllText(($args[$i] -replace '^ItemsFile=', ''), [Text.Encoding]::UTF8) }
    [IO.File]::WriteAllText($env:IBA_TEST_CAPTURE, ($out | ConvertTo-Json -Depth 5 -Compress), [Text.UTF8Encoding]::new($false))
    $global:LASTEXITCODE = 0
    '{"step":"collection.answer","condition":"ok","path":"ok","message":"STAND-IN RESULT","counts":{},"terse":' + $env:IBA_TEST_TERSE + '}'
}
"""


def run_p():
    ps = ROOT / "iba" / "app" / "ps" / "Collection-Build.ps1"
    cap = SCRATCH / "capture.json"
    want = [{"item": "reading", "parent": 2223, "set": {"obs_text": "it's the \"effort\" of ἐπιθυμία and חָמַד", "basis": "read"}}]
    arg = json.dumps(want, ensure_ascii=False).replace("'", "''")
    for terse in ("true", "false"):
        script = PS_FAKE + f"\n& '{ps}' -Action Answer -Packet 12 -Items '{arg}'\n"
        sf = SCRATCH / f"p-{terse}.ps1"
        sf.write_text(script, encoding="utf-8-sig")
        r = subprocess.run(["pwsh", "-NoProfile", "-File", str(sf)], capture_output=True, text=True, encoding="utf-8",
                           env={**__import__("os").environ, "IBA_TEST_CAPTURE": str(cap), "IBA_TEST_TERSE": terse})
        got = json.loads(cap.read_text(encoding="utf-8")) if cap.exists() else {}
        if terse == "true":
            case("P1 -Items reaches Python whole: quotes, an apostrophe, Greek and Hebrew", json.loads(got.get("items") or "null") == want, (got, r.stderr[-500:]))
            case("P2 -Items goes as ItemsFile, not on the command line", any(str(a).startswith("ItemsFile=") for a in got.get("args", []))
                 and not any("obs_text" in str(a) for a in got.get("args", [])), got.get("args"))
            case("P3 a terse result prints no run header, only the result line", "STAND-IN RESULT" in r.stdout and "run_id" not in r.stdout, (r.stdout[-600:], r.stderr[-900:]))
        else:
            case("P4 a result that is not terse prints the run header", "STAND-IN RESULT" in r.stdout and "run_id" in r.stdout, (r.stdout[-600:], r.stderr[-900:]))
        cap.unlink(missing_ok=True)


if __name__ == "__main__":
    a, b = sys.argv[1], sys.argv[2]
    coll = sys.argv[3] if len(sys.argv) > 3 else "taste"
    try:
        run_p()
        run_b(b, coll)
        run_a(a, coll)
    finally:
        for v in at.views:
            for q in (pathlib.Path(v), pathlib.Path(v).parent / "archive" / pathlib.Path(v).name):
                if q.exists():
                    q.unlink()
        print(f"{sum(at.res)} of {len(at.res)} passed")
