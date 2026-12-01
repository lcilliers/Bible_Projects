"""temp_2654_read_in_parts_test_run.py -- #2654 (researcher 2026-11-30: "when a sub group is opened, get the packages if it is > 100000 split
it in two, if it is > 200000 split it in 3"): a package over its limit is served in n = ceil(size / limit) parts (rule 139).

Runs on a COPY of iba.db (never live); the copy's report and view folders point at a scratch folder.
  M   the migrations: the five new refusals keyed, one unit of 100000 for the four reads, their `parts`, PC-06, rule 139; then (#2654 v8) no
      extend item and rule 139's parts judged each on its own; a re-run of each writes nothing
  S   ReadSenses of desire / 'desire; desired; desires; desiring; desirous' (1.1 open, S1 done): measured as read, it is within 100000 and is
      one packet as before; with the copy's limit lowered, it is served in ceil(size / limit) parts, each within the limit, every reading,
      loose occurrence and older observation in exactly one part, the codes each part names with it, the answer form of each part its own
  A   the answer across the parts: a sense on part 1 and a sense on part 2, each judged on its own; extend is not an item; an older
      observation answered on a part that does not show it refused; CheckAnswer of any part checks the whole unit (the B1 observations of
      every part); a re-read supersedes every part
  E   ReadElements and ReadBehaviours packages (the latest live ones) divided with a lowered limit: each item in one part, every part within
      it, each verse with the occurrence that names it, the answer forms cut to the part
  W   a small unit (desirable, 1.1 done) is untouched: ReadNext as before
Prints only failures and the count (B:20).
Usage: python iba/app/tools/temp_2654_read_in_parts_test_run.py <db copy>
"""
import base64
import json
import math
import pathlib
import re
import sqlite3
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from iba.app.handlers import collectionbuild as h  # noqa: E402
from iba.app.handlers.base import Ctx  # noqa: E402
from iba.app.lib import readanswer, readcommands as rc  # noqa: E402
from iba.app.lib.cfg import Cfg  # noqa: E402
from iba.app.tools import temp_2637_answer_table_test_run as at  # noqa: E402

LIVE = ROOT / "iba" / "app" / "db" / "iba.db"
MIG = next(p for p in [ROOT / "iba" / "app" / "migration" / n / "encode_2654_read_in_parts_v1_20261130.py" for n in ("", "archive")] if p.exists())
MIG2 = next(p for p in [ROOT / "iba" / "app" / "migration" / n / "encode_2654_parts_alone_v1_20261130.py" for n in ("", "archive")] if p.exists())
COLL, SUB = "desire", "desire; desired; desires; desiring; desirous"
res = []


def case(cid, ok, ev=""):
    res.append(bool(ok))
    if not ok:
        print(f"[FAIL] {cid}: {str(ev)[:900]}")


def ctx(cfg, step, **p):
    return Ctx(db=None, cfg=cfg, step=None, run_id=f"TEST-2654-{step}", word="", word_id=None, params=p, step_id=step)


def enc(sets):
    return base64.b64encode(json.dumps(list(sets), ensure_ascii=False).encode("utf-8")).decode("ascii")


def set_limit(db, read, value):
    c = sqlite3.connect(db)
    v = json.loads(c.execute("SELECT value FROM cfg_setting WHERE key='layer.read_types'").fetchone()[0])
    v[read]["package_max_chars"] = value
    c.execute("UPDATE cfg_setting SET value=? WHERE key='layer.read_types'", (json.dumps(v, ensure_ascii=False),))
    c.commit()
    c.close()


def open_parts(conn, cmd):
    rows = conn.execute("SELECT id FROM read_packet WHERE command=? AND collection=? AND subgroup=? AND state='open' ORDER BY id", (cmd, COLL, SUB)).fetchall()
    return [readanswer.packet(conn, r[0]) for r in rows]


def ids(lst, f="observation"):
    return [x[f] for x in lst if isinstance(x, dict)]


def check_split(conn, pkg, spec, limit, tag):
    parts = rc.split_package(conn, pkg, spec, limit)
    n = len(parts)
    size = rc.data_chars(conn, pkg)
    case(f"{tag}1 the package of {size} characters is divided into at least ceil(size / {limit}) = {math.ceil(size / limit)} parts ({n})",
         n >= math.ceil(size / limit) and n >= 2, n)
    case(f"{tag}2 every part is within the limit", all(rc.data_chars(conn, x) <= limit for x in parts), [rc.data_chars(conn, x) for x in parts])
    for k in spec["divide"]:
        whole = [json.dumps(x, sort_keys=True) for x in pkg.get(k) or []]
        got = [json.dumps(x, sort_keys=True) for p in parts for x in p.get(k) or []]
        case(f"{tag}3 {k}: each item in exactly one part, in order", got == whole, (len(got), len(whole)))
    return parts


def main(db):
    if pathlib.Path(db).resolve() == LIVE.resolve():
        sys.exit("refused: runs on a copy only")
    at.scratch_folders(db)
    ro = sqlite3.connect(f"file:{pathlib.Path(db).as_posix()}?mode=ro", uri=True)
    fresh = not ro.execute("SELECT 1 FROM cfg_utility WHERE module=?", (MIG.stem,)).fetchone()
    ro.close()
    if fresh:
        out = [subprocess.run([sys.executable, str(MIG), "--db", db, "--no-snapshot"], capture_output=True, text=True) for _ in range(2)]
        case("M1 the migration applies 6 writes and its re-run writes nothing", "applied (run DEVMODE-2654-READINPARTS-20261130): 6 write(s)" in out[0].stdout
             and "already applied: 0" in out[1].stdout, (out[0].stdout[-400:], out[0].stderr[-1500:], out[1].stdout[-300:]))
    else:
        case("M1 the migration is in config", True)
    ro = sqlite3.connect(f"file:{pathlib.Path(db).as_posix()}?mode=ro", uri=True)
    fresh2 = not ro.execute("SELECT 1 FROM cfg_utility WHERE module=?", (MIG2.stem,)).fetchone()
    ro.close()
    if fresh2:
        out = [subprocess.run([sys.executable, str(MIG2), "--db", db, "--no-snapshot"], capture_output=True, text=True) for _ in range(2)]
        case("M1b the parts-alone migration applies 3 writes and its re-run writes nothing", "applied (run DEVMODE-2654-PARTSALONE-20261130): 3 write(s)" in out[0].stdout
             and "already applied: 0" in out[1].stdout, (out[0].stdout[-400:], out[0].stderr[-1500:], out[1].stdout[-300:]))
    else:
        case("M1b the parts-alone migration is in config", True)
    cfg = Cfg(pathlib.Path(db))
    conn = cfg.conn
    rt = rc.settings(cfg)
    case("M2 one unit of 100000 for senses, enrichment, elements and behaviours, each with its parts",
         all(rt[k]["package_max_chars"] == 100000 and rt[k]["parts"]["divide"] for k in ("senses", "enrichment", "elements", "behaviours")), {k: rt[k].get("package_max_chars") for k in rt if isinstance(rt[k], dict)})
    case("M3 ReadSenses has no extend item: a part's senses stand alone (#2654 v8)", "extend" not in readanswer.items_of(conn)["ReadSenses"])
    t139 = conn.execute("SELECT rule_text FROM cfg_behaviour_rule WHERE id=139").fetchone()[0]
    case("M3b rule 139: each part judged on its own, pulled together at 3.1 and 3.2", "each part is judged on its own" in t139 and "inner-being steps" in t139
         and "each later part shows what the earlier parts recorded" not in t139, t139)
    b = conn.execute("SELECT enforcement_status FROM cfg_behaviour_rule WHERE id=139").fetchone()
    case("M4 rule 139 is enforced (partially by #2654; mechanically once the review of #2656 is in)", b and b[0] in ("partially_enforced", "mechanically_enforced"), tuple(b) if b else b)

    # S: the blocked subgroup, whole at 100000, then in parts with the copy's limit lowered
    at.review_if_asked(cfg, COLL, SUB, at.Reader(cfg))      # #2656 (GP-05): where the review is in config, the subgroup is screened before its 1.1
    o = h.read_senses(ctx(cfg, "collection.read_senses", Collection=COLL, Subgroup=SUB))
    ps = open_parts(conn, "ReadSenses")
    case("S1 at the unit of 100000 the 1.1 package of the blocked subgroup is served as one packet (measured as read, without the rules file)",
         o.condition == "ok" and len(ps) == 1 and "part" not in ps[0]["package"], (o.condition, o.message[:500]))
    whole = ps[0]["package"] if ps else {}
    size = rc.data_chars(conn, whole) if whole else 0
    print(f"[info] the 1.1 package of {SUB!r}: {size} characters as read; {len(json.dumps(whole, ensure_ascii=False))} with the instruction")
    limit = max(5000, size // 3 + 1)
    set_limit(db, "senses", limit)
    cfg.close()
    cfg = Cfg(pathlib.Path(db))
    conn = cfg.conn
    o = h.read_senses(ctx(cfg, "collection.read_senses", Collection=COLL, Subgroup=SUB))
    ps = open_parts(conn, "ReadSenses")
    n = len(ps)
    case(f"S2 with the limit at {limit}, the package is served in ceil({size} / {limit}) = {math.ceil(size / limit)} parts or more, named in the message",
         o.condition == "ok" and n >= math.ceil(size / limit) and f"served in {n} parts" in o.message, (o.condition, n, o.message[:600]))
    case("S3 the earlier whole packet is superseded", conn.execute("SELECT state FROM read_packet WHERE command='ReadSenses' AND collection=? AND subgroup=? AND state='open' AND scope=''",
                                                                   (COLL, SUB)).fetchone() is None)
    if n < 2:
        print(f"{sum(res)} of {len(res)} passed (stopped: no parts)")
        return
    pk = [p["package"] for p in ps]
    case("S4 every part is within the limit and names the packets of the unit", all(rc.data_chars(conn, x) <= limit and x["part"]["packets"] == [p["id"] for p in ps] for x in pk),
         [(rc.data_chars(conn, x), x["part"]) for x in pk])
    for k in ("readings", "occurrences_in_no_reading", "older"):
        case(f"S5 {k}: each in exactly one part", sorted(json.dumps(x, sort_keys=True) for p in pk for x in p.get(k) or []) == sorted(json.dumps(x, sort_keys=True) for x in whole.get(k) or []))
    named = all(set(p["codes"]) == {w.rpartition("|")[2] for r in p["readings"] for w in r["words"]} | {o_["word"].rpartition("|")[2] for o_ in p["occurrences_in_no_reading"]}
                & set(whole["codes"]) for p in pk)
    case("S6 each part holds the codes its readings and loose occurrences name", named, [sorted(p["codes"]) for p in pk])
    case("S7 each part's answer form asks for the older observations it shows, and only those",
         all(sorted(ids(p["answer"]["older"])) == sorted(ids(p["older"])) for p in pk))
    views = [v for p in ps for v in p["views"]]
    case("S8 each part has its view, saying which part it is", all(pathlib.Path(v).exists() for v in views)
         and all(f"Part {i} of {n}" in pathlib.Path(ps[i - 1]["views"][0]).read_text(encoding="utf-8") for i in range(1, n + 1)), views)

    # A: answers across the parts
    p1, p2 = ps[0], ps[1]
    r1 = p1["package"]["readings"]
    r2 = p2["package"]["readings"]
    text = "The person sets the heart on what is wanted, and the wanting is named as a movement toward the thing desired, read in the verses of this part."
    st = h.answer(ctx(cfg, "collection.answer", Packet=str(p1["id"]), Item="sense",
                      Set=enc([f"obs_text={text}", "basis=read", "grounds=The readings of this part name the wanting and the thing wanted in each verse they hold.",
                               "carries=" + ",".join(str(r["observation"]) for r in r1)])))
    m = re.search(r"answer (\d+) staged", st.message)
    case("A1 a sense is staged on part 1", st.condition == "ok" and m, st.message)
    text2 = "A wish held toward what is not yet had, judged on the readings of the second part alone, each of them a desire set on its object."
    st2 = h.answer(ctx(cfg, "collection.answer", Packet=str(p2["id"]), Item="sense",
                       Set=enc([f"obs_text={text2}", "basis=read", "grounds=Each reading of the second part names the wish and the thing it reaches toward.",
                                "carries=" + ",".join(str(r["observation"]) for r in r2)])))
    case("A2 a sense of its own is staged on part 2", st2.condition == "ok", st2.message)
    bad = h.answer(ctx(cfg, "collection.answer", Packet=str(p2["id"]), Item="extend", Set=enc(["sense=1", "carries=1"])))
    case("A3 extend is not an item: nothing is carried across parts", bad.condition != "ok" and "is not an item of a ReadSenses answer" in bad.message, bad.message)
    other = [x for x in ps[1:] if x["package"]["older"]]
    if p1["package"]["older"] and other:
        oid = other[0]["package"]["older"][0]["observation"]
        wr = h.answer(ctx(cfg, "collection.answer", Packet=str(p1["id"]), Item="older", Set=enc([f"observation={oid}", "action=keep",
                                                                                                    "reason=Kept as it stands, read with the senses of this subgroup."])))
        case("A4 an older observation is answered on the part that shows it, not another", wr.condition != "ok" and "not one the packet offers" in wr.message, wr.message)
    data, _ = readanswer.assemble_unit(conn, p2["id"])
    carried = [c for s in data.get("senses") or [] for c in s.get("carries") or []]
    case("A5 the answer of the unit holds the two senses as staged, each carrying its own part's readings", len(data.get("senses") or []) == 2
         and sorted(data["senses"][0].get("carries") or []) == sorted(r["observation"] for r in r1)
         and sorted(data["senses"][1].get("carries") or []) == sorted(r["observation"] for r in r2)
         and sorted(carried) == sorted(r["observation"] for r in r1 + r2), data.get("senses"))
    ck = h.check_answer(ctx(cfg, "collection.check_answer", Packet=str(p1["id"])))
    rest = [r["observation"] for p in ps[2:] for r in p["package"]["readings"]]
    want = (not rest) or all(str(x) in ck.message for x in rest[:3])
    case("A6 CheckAnswer of part 1 checks the whole unit: it names the B1 observations of the later parts no sense carries yet, and none of parts 1-2",
         want and not any(f"B1 observation {r['observation']} is carried by no sense" in ck.message for r in r1 + r2), ck.message[:900])
    lst = h.answer_list(ctx(cfg, "collection.answer_list", Packet=str(p2["id"])))
    case("A7 AnswerList of a part names every part of its unit", lst.condition == "ok" and all(f"packet {p['id']}" in lst.message for p in ps), lst.message[-600:])
    o = h.read_senses(ctx(cfg, "collection.read_senses", Collection=COLL, Subgroup=SUB))
    case("A8 a new read supersedes every part of the unit", all(conn.execute("SELECT state FROM read_packet WHERE id=?", (p["id"],)).fetchone()[0] == "superseded" for p in ps), o.message[:300])

    # E: the elements and behaviours packages, divided
    for cmd, read, tag in (("ReadElements", "elements", "E"), ("ReadBehaviours", "behaviours", "B")):
        r = conn.execute("SELECT package FROM read_packet WHERE command=? ORDER BY length(package) DESC LIMIT 1", (cmd,)).fetchone()
        if r is None:
            case(f"{tag}0 a {cmd} package exists to divide", False)
            continue
        pkg = json.loads(r[0])
        for k in ("part", "packet", "rules"):
            pkg.pop(k, None)
        lim = rc.data_chars(conn, pkg) // 3 + 1
        parts = check_split(conn, pkg, rt[read]["parts"], lim, tag)
        if read == "elements":
            ok_v = all({v["reference"] for v in p["verses"]} >= {o_["osis"] for o_ in p["occurrences"] if any(o_["occurrence"] in x.get("covers", []) for x in p["to_take_up"] + p["may_rest_on_besides"])}
                       for p in parts)
            case("E4 each part holds the verse of every occurrence its observations cover", ok_v)
            case("E5 every verse of the package is in some part", {v["reference"] for v in pkg["verses"]} <= {v["reference"] for p in parts for v in p["verses"]})
            case("E6 each part's answer form asks for the earlier readings and older observations it shows",
                 all(sorted(ids(p["answer"]["existing"])) == sorted(ids(p["earlier_readings"])) for p in parts))

    # W: a small unit is untouched
    o = h.read_senses(ctx(cfg, "collection.read_senses", Collection=COLL, Subgroup="desirable"))
    case("W1 a unit already read gives ReadNext as before", o.condition == "ok" and "read and validated" in o.message, o.message[:300])
    cfg.conn.rollback()
    cfg.close()


if __name__ == "__main__":
    try:
        main(sys.argv[1])
    finally:
        print(f"{sum(res)} of {len(res)} passed")
