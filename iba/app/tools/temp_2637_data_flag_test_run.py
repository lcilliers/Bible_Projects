"""temp_2637_data_flag_test_run.py -- #2637 C8 (researcher 2026-11-30 "Option a"; outputs/escalation/2637-c8-data-flag-options-v1-20261129.md): a data error
seen at S1 or 2.1 is answered as item data_flag of its row and written as one observation tagged data-error on the occurrences it names, apart from the
row's readings (the exception to LR-02).

Runs on a COPY of iba.db: checks that migration encode_2637_data_flag_v1_20261130, applied live, is in the copy's config (#2652), then takes the unread collection
through the grouping, S1, 1.1, 1.2, 2.1 and the evidence validation with the test reader of temp_2637_answer_table_test_run.py, ONLY through the handlers
(answer, check_answer, record_*). Prints only failures and the count (B:20); deletes the view files it causes.
Usage: python iba/app/tools/temp_2637_data_flag_test_run.py <db copy> [collection]
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import temp_2637_answer_table_test_run as at  # noqa: E402
from iba.app.handlers import collectionbuild as h  # noqa: E402
from iba.app.lib import layerreading as lr, readanswer, refusalrules  # noqa: E402
from iba.app.lib.cfg import Cfg  # noqa: E402

MIG = next(p for p in [ROOT / "iba" / "app" / "migration" / n / "encode_2637_data_flag_v1_20261130.py" for n in ("", "archive")] if p.exists())
case, ctx, record = at.case, at.ctx, at.record


def flag_obs(conn, lid):
    return conn.execute("SELECT id, tag, nature, stage, stable_key, deleted, obs_text FROM ib_observation WHERE stable_key >= ? AND stable_key < ?",
                        (f"dataflag:{lid}:", f"dataflag:{lid};")).fetchall()


def main(db, coll="taste"):
    if pathlib.Path(db).resolve() == at.LIVE.resolve():
        sys.exit("refused: runs on a copy only")
    # A1: the migration was applied live 2026-11-30, so a copy already holds it; the copy is checked for it in config instead of re-running it (#2652,
    # as temp_2637_answer_table_test_run.py A1); A3 and A4 check what it set
    import sqlite3
    c0 = sqlite3.connect(f"file:{pathlib.Path(db).as_posix()}?mode=ro", uri=True)
    reg = c0.execute("SELECT 1 FROM cfg_utility WHERE module=?", (MIG.stem,)).fetchone()
    c0.close()
    case("A1 the data-flag migration is in config", reg, MIG.stem)
    at.scratch_folders(db)      # #2642: the copy writes no report or view under _analytics/surfaces
    cfg = Cfg(pathlib.Path(db))
    conn = cfg.conn
    _, unkeyed, dead, _ = refusalrules.build(ROOT, refusalrules.load(conn))
    case("A2 every refusal site keyed, no entry dead", not unkeyed and not dead, ([(s["site"], s["template"][:80]) for s in unkeyed[:3]], dead[:3]))
    s = lr.settings(cfg)
    case("A3 layer.reading data_flag holds the steps S1 and 2.1, tag data-error, nature evidence",
         s.get("data_flag", {}).get("steps") == ["S1", "2.1"] and s["data_flag"]["tag"] == "data-error" and s["data_flag"]["nature"] == "evidence", s.get("data_flag"))
    rules = {k: conn.execute("SELECT rule_text FROM cfg_method_rule WHERE active=1 AND rule_key LIKE ?", (k + " %",)).fetchone()[0] for k in ("LR-02", "RG-16")}
    case("A4 LR-02 states the exception, RG-16 names the item", "The one exception is a data flag" in rules["LR-02"] and "item data_flag" in rules["RG-16"], rules)
    r = at.Reader(cfg)

    # ── the grouping ──
    o = h.group_pull(ctx(cfg, "collection.group_pull", Collection=coll))
    p = at.packet_of(cfg, o)
    if p is None:
        case("G0 GroupPull serves a packet", False, o.message[:400])
        return
    gname = f"{coll} as flagged"
    r.stage(p["id"], "group", ["name=" + gname, "definition=" + r.text("the test subgroup gathers the surfaces of the collection")])
    for row in p["package"]["rows"]:
        r.stage(p["id"], "placement", [f"surface={row['surface']}", "group=" + gname, "certainty=decided"])
    c, o = record(cfg, "collection.group_record", "group_record", p["id"])
    case("G1 the grouping is recorded", o.condition == "ok", (c.message[:400], o.message[:400]))

    # ── S1: a flag on the first word ──
    at.review_if_asked(cfg, coll, gname, r)      # #2656 (GP-05): the review before S1, where it is asked
    s1_lid, s1_vl, s1_ref = None, None, ""
    for k in range(20):
        o = h.read_words(ctx(cfg, "collection.read_words", Collection=coll, Subgroup=gname))
        p = at.packet_of(cfg, o)
        if p is None:
            break
        pkg = p["package"]
        if k == 0:
            view = "".join(pathlib.Path(v).read_text(encoding="utf-8") for v in p["views"])
            case("W0 the S1 view lists the data_flag item with its command", f"-Packet {p['id']} -Item data_flag -Parent <ledger_id>" in view, view[-1500:])
            case("W0b the S1 form offers data_flags on each row", all("data_flags" in x for x in pkg["answer"]["rows"]), pkg["answer"]["rows"][0])
        for j, w in enumerate(pkg["words"]):
            ref, gr = r.grounds(w)
            r.stage(p["id"], "reading", ["kind=term", f"obs_text={r.text('the word ' + w['word'] + ' is used of the test sense', ref)}", "basis=read",
                                         f"grounds={gr}", "occurrences=all"], parent=w["ledger_id"])
            at.older_items(r, p["id"], w.get("older") or [], parent=w["ledger_id"])
            if k == 0 and j == 0:
                s1_lid, occ = w["ledger_id"], w["occurrences"][0]
                s1_ref = occ["reference"]
                s1_vl = occ["occurrence"]
                bad = r.stage(p["id"], "data_flag", [f"obs_text={r.text('the stored data puts this surface on a code it does not carry, a test flag', occ['reference'])}",
                                                     "basis=stated", "occurrences=999999999"], parent=s1_lid)
                ch = h.check_answer(ctx(cfg, "collection.check_answer", Packet=str(p["id"])))
                case("F1 a flag naming no occurrence of the word is refused at the check, keyed [PC-03]",
                     bad.condition == "ok" and ch.condition == "refused" and "data flag 1" in ch.message and "[PC-03]" in ch.message, (bad.message[:200], ch.message[:700]))
                aid = conn.execute("SELECT max(id) FROM read_answer WHERE packet_id=? AND item='data_flag' AND state='staged'", (p["id"],)).fetchone()[0]
                h.answer(ctx(cfg, "collection.answer", Packet=str(p["id"]), AnswerId=str(aid), Withdraw="true"))
                short = r.stage(p["id"], "data_flag", ["obs_text=wrong code", "basis=stated", f"occurrences={s1_vl}"], parent=s1_lid, expect_ok=False)
                ch = h.check_answer(ctx(cfg, "collection.check_answer", Packet=str(p["id"])))
                case("F2 a flag with too short a text is refused", short.condition == "refused" or (ch.condition == "refused" and "data flag 1" in ch.message), (short.message[:300], ch.message[:500]))
                if short.condition == "ok":
                    aid = conn.execute("SELECT max(id) FROM read_answer WHERE packet_id=? AND item='data_flag' AND state='staged'", (p["id"],)).fetchone()[0]
                    h.answer(ctx(cfg, "collection.answer", Packet=str(p["id"]), AnswerId=str(aid), Withdraw="true"))
                r.stage(p["id"], "data_flag", [f"obs_text={r.text('the stored data puts this surface on a code it does not carry, a test flag', occ['reference'])}",
                                               "basis=stated", f"grounds={r.text('the surface is stored on the wrong code')}", f"occurrences={s1_vl}"], parent=s1_lid)
        c, o2 = record(cfg, "collection.record_words", "record_words", p["id"])
        case(f"W1 RecordWords with a flag from the table (packet {p['id']})", c.condition == "ok" and o2.condition == "ok", (c.message[:700], o2.message[:700]))
        if o2.condition != "ok":
            return
    fl = flag_obs(conn, s1_lid)
    s1_stage = lr.stage_of(s, lr.step_def(s, "S1"))
    case("F3 the S1 flag is one live observation: tag data-error, nature evidence, the S1 stage, key dataflag:<ledger>:",
         len(fl) == 1 and fl[0][1] == "data-error" and fl[0][2] == "evidence" and fl[0][3] == s1_stage and not fl[0][5], fl)
    nodes = conn.execute("SELECT verse_lexical_id, role, collection_id, subgroup_id FROM ib_node WHERE observation_id=? AND deleted=0", (fl[0][0],)).fetchall() if fl else []
    case("F4 the flag has one node, on the occurrence it names, with the row's role", len(nodes) == 1 and nodes[0][0] == s1_vl and nodes[0][1] == s["items"]["word-sense"]["member_role"]
         if "word-sense" in s["items"] else len(nodes) == 1 and nodes[0][0] == s1_vl, nodes)
    row = conn.execute("SELECT state, validated FROM collection_layer_item WHERE id=?", (s1_lid,)).fetchone()
    readings = conn.execute("SELECT count(*) FROM ib_observation WHERE stable_key >= ? AND stable_key < ? AND deleted=0", (f"layer:{s1_lid}:", f"layer:{s1_lid};")).fetchone()[0]
    case("F5 the flagged row is observed and validated, its readings counted without the flag (LR-02)", tuple(row) == ("observed", 1) and readings >= 1, (row, readings))

    # ── 1.1: no data_flag item; the recorder refuses a flag at this step [RG-16] ──
    o = h.read_senses(ctx(cfg, "collection.read_senses", Collection=coll, Subgroup=gname))
    p = at.packet_of(cfg, o)
    if p is None:
        case("S0 ReadSenses serves a packet", False, o.message[:400])
        return
    pkg = p["package"]
    st = r.stage(p["id"], "data_flag", ["obs_text=" + r.text("a test flag where none is taken", "Gen 1:1"), "basis=stated", "occurrences=1"], expect_ok=False)
    case("F6 ReadSenses offers no data_flag item: staging one is refused", st.condition == "refused", st.message[:300])
    lid11 = conn.execute("SELECT id FROM collection_layer_item WHERE step='1.1' AND deleted=0 AND subgroup_id=(SELECT id FROM collection_subgroup WHERE name=?) LIMIT 1", (gname,)).fetchone()
    try:
        lr.record(conn, cfg, "TEST-2637-DF", {"collection": coll, "step": "1.1", "subgroup": gname, "rows": [{"ledger_id": lid11[0] if lid11 else 0, "fill": {
            "disposition": "observed", "senses": [], "data_flags": [{"obs_text": "x", "basis": "stated", "occurrences": []}]}}]}, keep=False)
        msg = ""
    except Exception as exc:
        msg = refusalrules.annotate(conn, str(exc))
    case("F7 the recorder refuses a flag at 1.1, keyed [RG-16]", "[RG-16]" in msg and "a data flag is recorded only at the steps" in msg, msg[:600])
    b1 = ",".join(str(x["observation"]) for x in pkg["readings"])
    first = pkg["readings"][0]
    loose = [str(x["occurrence"]) for x in pkg.get("occurrences_in_no_reading") or []]
    ref = first["occurrences"][0]["reference"] if isinstance(first["occurrences"], list) else ""
    case("F8 the S1 flag is not offered to 1.1 as a reading", str(fl[0][0]) not in b1.split(","), (fl[0][0], b1))
    r.stage(p["id"], "sense", ["kind=" + pkg["answer"]["senses"][0]["kind"], f"obs_text={r.text('the subgroup has one test sense', ref)}", "basis=read",
                               f"grounds={at.lexrun(pkg)}", f"carries={b1}"] + ([f"occurrences={','.join(loose)}"] if loose else []))
    at.older_items(r, p["id"], pkg.get("older") or [])
    c, o = record(cfg, "collection.record_senses", "record_senses", p["id"])
    case("S1 RecordSenses from the table", o.condition == "ok", (c.message[:600], o.message[:600]))

    # ── 1.2 ──
    o = h.read_enrichment(ctx(cfg, "collection.read_enrichment", Collection=coll, Subgroup=gname))
    p = at.packet_of(cfg, o)
    if p is None:
        case("E0 ReadEnrichment serves a packet", False, o.message[:400])
        return
    pkg = p["package"]
    for sn in pkg["senses"]:
        refs = list(dict.fromkeys(re.findall(r"\b[1-3]?[A-Z][a-z]{1,3} \d+:\d+\b", json.dumps(sn))))
        r.stage(p["id"], "enrichment", [f"sense={sn['sense']}", f"obs_text={r.text('the codes of the test sense agree in the lexicon', ', '.join(refs[:3]))}",
                                        "basis=read", f"grounds={at.lexrun(pkg)}"])
    at.older_items(r, p["id"], pkg.get("older") or [])
    c, o = record(cfg, "collection.record_enrichment", "record_enrichment", p["id"])
    case("E1 RecordEnrichment from the table", o.condition == "ok", (c.message[:600], o.message[:600]))

    # ── 2.1: a flag on the first observed row ──
    t_lid = None
    for _ in range(30):
        o = h.read_structure(ctx(cfg, "collection.read_structure", Collection=coll, Subgroup=gname))
        p = at.packet_of(cfg, o)
        if p is None:
            break
        pkg = p["package"]
        for row in pkg["rows"]:
            if row["item"] == "pairing" or row.get("none_allowed"):
                r.stage(p["id"], "row", [f"ledger_id={row['ledger_id']}", "disposition=none", f"reason={r.text('nothing of ' + row['item'] + ' stands with the subgroup here')}"])
            else:
                r.stage(p["id"], "row", [f"ledger_id={row['ledger_id']}", "disposition=observed"])
                ref, gr = r.grounds(pkg, set(row.get("verses") or []))
                kind = pkg["answer"]["rows"][0]["findings"][0]["kind"]
                r.stage(p["id"], "finding", [f"kind={kind}", f"obs_text={r.text('the ' + row['item'] + ' ' + str(row.get('subject')) + ' stands with the word', ref)}",
                                             "basis=read", f"grounds={gr}", "occurrences=all"], parent=row["ledger_id"])
            if t_lid is None and row.get("occurrences"):
                t_lid, oc = row["ledger_id"], row["occurrences"][0]
                r.stage(p["id"], "data_flag", [f"obs_text={r.text('the stored structure gives this occurrence a morph it does not have, a test flag', oc['reference'])}",
                                               "basis=stated", f"occurrences={oc['occurrence']}"], parent=t_lid)
            at.older_items(r, p["id"], row.get("older") or [], parent=row["ledger_id"])
        c, o2 = record(cfg, "collection.record_structure", "record_structure", p["id"])
        case(f"T1 RecordStructure from the table (packet {p['id']})", c.condition == "ok" and o2.condition == "ok", (c.message[:700], o2.message[:700]))
        if o2.condition != "ok":
            return
    ft = flag_obs(conn, t_lid) if t_lid else []
    case("F9 the 2.1 flag is one live data-error observation with the 2.1 stage", len(ft) == 1 and ft[0][1] == "data-error" and not ft[0][5]
         and ft[0][3] == lr.stage_of(s, lr.step_def(s, "2.1")), (t_lid, ft))

    # ── the sweep and the evidence validation: the flags are read there like any observation ──
    o = h.read_sweep(ctx(cfg, "collection.read_sweep", Collection=coll, Subgroup=gname))
    p = at.packet_of(cfg, o)
    if p is not None:
        for x in p["package"]["older"]:
            r.stage(p["id"], "older", [f"observation={x['observation']}", "action=keep", "nature=evidence", f"reason={r.text('it states what its verse shows')}"])
        c, o = record(cfg, "collection.record_sweep", "record_sweep", p["id"])
        case("V1 RecordSweep from the table", o.condition == "ok", (c.message[:600], o.message[:600]))
    seen = set()
    for _ in range(10):
        o = h.read_evidence(ctx(cfg, "collection.read_evidence", Collection=coll, Subgroup=gname))
        p = at.packet_of(cfg, o)
        if p is None:
            break
        for x in p["package"]["observations"]:
            seen.add(x["observation"])
            r.stage(p["id"], "verdict", [f"observation={x['observation']}", "verdict=true", f"why={r.text('the verse and the data bear out observation ' + str(x['observation']))}"])
        c, o2 = record(cfg, "collection.record_evidence", "record_evidence", p["id"])
        case(f"V2 RecordEvidence from the table (packet {p['id']})", o2.condition == "ok", (c.message[:700], o2.message[:700]))
        if o2.condition != "ok":
            return
    case("F10 the evidence validation reads both flags", fl and ft and {fl[0][0], ft[0][0]} <= seen, (fl[0][0] if fl else None, ft[0][0] if ft else None, len(seen)))

    # ── a row answered again withdraws its flags with its readings ──
    conn.execute("UPDATE collection_layer_item SET validated=0 WHERE id=?", (s1_lid,))      # on the copy only: the row reopened for the case
    item = conn.execute("SELECT item FROM collection_layer_item WHERE id=?", (s1_lid,)).fetchone()[0]
    try:
        lr.record(conn, cfg, "TEST-2637-DF-AGAIN", {"collection": coll, "step": "S1", "subgroup": gname, "rows": [{"ledger_id": s1_lid, "fill": {
            "disposition": "observed", "member_role": s["items"][item]["member_role"], "older": [],
            "senses": [{"kind": "term", "obs_text": r.text("the word is read again without its flag", s1_ref),
                        "basis": "stated", "occurrences": "all"}]}}]}, keep=True)
        err = ""
    except Exception as exc:
        err = str(exc)
    after = flag_obs(conn, s1_lid)
    dn = conn.execute("SELECT count(*) FROM ib_node WHERE observation_id=? AND deleted=0", (fl[0][0],)).fetchone()[0] if fl else -1
    case("F11 the row answered again withdraws its flag and the flag's nodes", not err and after and all(x[5] for x in after) and dn == 0, (err[:600], after, dn))
    conn.rollback()


if __name__ == "__main__":
    try:
        main(*sys.argv[1:])
    finally:
        for v in at.views:
            for q in (pathlib.Path(v), pathlib.Path(v).parent / "archive" / pathlib.Path(v).name):
                if q.exists():
                    q.unlink()
        print(f"{sum(at.res)} of {len(at.res)} passed")
