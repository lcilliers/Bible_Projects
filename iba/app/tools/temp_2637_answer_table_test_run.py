"""temp_2637_answer_table_test_run.py -- #2637 design v2 (outputs/escalation/2637-close-the-helper-gaps-v2-20261129.md): the answers written to
read_answer through the Answer command, the packet in read_packet, the view with its rows whole and its answer commands, the transcript audit, the
refusal of repeated text. Runs on a COPY of iba.db, whose surfaces.exports_root and layer.working_dir it first points at a scratch folder (scratch_folders, #2642;
temp_2637_g1g3_test_run.py and temp_2637_data_flag_test_run.py call it too); prints only failures and the count (B:20); deletes the view files it causes.

A test reader (`Reader` below) answers every read of one unread collection, from the grouping to 3.1, ONLY through the handlers of the package
commands (answer, check_answer, record_*): no answer is written as JSON. Its texts are test texts, made from the packet's own data, so the copy's
records mean nothing for the study; the cases test the commands, not a reading (B:138: a copy test proves the commands, never the routine).
Usage: python iba/app/tools/temp_2637_answer_table_test_run.py <db copy> [collection]
"""
import base64
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from iba.app.handlers import collectionbuild as h  # noqa: E402
from iba.app.handlers.base import Ctx  # noqa: E402
from iba.app.lib import cycleview, readanswer, refusalrules  # noqa: E402
from iba.app.lib.cfg import Cfg  # noqa: E402

LIVE = ROOT / "iba" / "app" / "db" / "iba.db"
MIG = next(p for p in [ROOT / "iba" / "app" / "migration" / n / "encode_2637_answer_table_v1_20261129.py" for n in ("", "archive")] if p.exists())
MIG2 = next(p for p in [ROOT / "iba" / "app" / "migration" / n / "encode_2637_section4_v1_20261129.py" for n in ("", "archive")] if p.exists())
MIG3 = next((p for p in [ROOT / "iba" / "app" / "migration" / n / "encode_2637_data_flag_v1_20261130.py" for n in ("", "archive")] if p.exists()), None)      # C8: applied after MIG, as live
res, views, log = [], [], []


def case(cid, ok, ev=""):
    res.append(bool(ok))
    if not ok:
        print(f"[FAIL] {cid}: {str(ev)[:900]}")


def ctx(cfg, step, **p):
    return Ctx(db=None, cfg=cfg, step=None, run_id=f"TEST-2637-AT-{step}", word="", word_id=None, params=p, step_id=step)


def enc(sets):
    return base64.b64encode(json.dumps(list(sets), ensure_ascii=False).encode("utf-8")).decode("ascii")


def packet_of(cfg, o):
    m = re.search(r"packet (\d+);", o.message)
    if not m:
        return None
    p = readanswer.packet(cfg.conn, int(m.group(1)))
    views.extend(p["views"])
    return p


class Reader:
    """Answers a packet from its own data, item by item, through h.answer only. Every text is distinct (F5)."""

    def __init__(self, cfg):
        self.cfg, self.n = cfg, 0

    def text(self, what, ref=""):
        self.n += 1
        return f"Test answer {self.n} of the copy run: {what}" + (f", as {ref} shows it" if ref else "") + "."

    def stage(self, pid, item, sets, parent=None, expect_ok=True, cid=None):
        p = {"Packet": str(pid), "Item": item, "Set": enc(sets)}
        if parent is not None:
            p["Parent"] = str(parent)
        o = h.answer(ctx(self.cfg, "collection.answer", **p))
        log.append((item, o.condition, o.message[:300]))
        if expect_ok and o.condition != "ok":
            case(cid or f"stage {item}", False, o.message)
        return o

    def grounds(self, pkg, refs=None):
        """An exact run of words of a verse the packet shows (the first verse it names, or one of `refs`)."""
        for v in _verses(pkg):
            if refs and v["reference"] not in refs:
                continue
            words = v["text"].split()
            if len(words) >= 3:
                return v["reference"], " ".join(words[:3])
        return None, None


def _verses(node, out=None):
    """Every {reference, text} the packet holds, wherever it holds it."""
    out = [] if out is None else out
    if isinstance(node, dict):
        ref = node.get("reference")
        txt = node.get("text") if isinstance(node.get("text"), str) else node.get("verse")
        if isinstance(ref, str) and isinstance(txt, str) and txt:
            out.append({"reference": ref, "text": txt})
        for v in node.values():
            _verses(v, out)
    elif isinstance(node, list):
        for v in node:
            _verses(v, out)
    return out


def lexrun(pkg):
    """An exact run of the lexicon text the packet shows (the ground of 1.1 and 1.2): the meaning range of its first code, its first plain words."""
    for v in (pkg.get("codes") or {}).values():
        words = re.sub(r"<[^>]+>", " ", str(v.get("meaning_range") or v.get("sense_head") or "")).split()
        if len(words) >= 3:
            return " ".join(words[:3]).rstrip(",;")
    return "to taste, eat"


def older_items(r, pid, olds, parent=None):
    for o in olds:
        r.stage(pid, "older", [f"observation={o['observation']}", "action=keep", "nature=evidence",
                               f"reason={r.text('it stands as evidence of its verse, kept as it is')}"], parent=parent)


SCRATCH_KEYS = ("surfaces.exports_root", "layer.working_dir")      # the archive folder (governance.oneoff_report_archive_dir) is a subfolder name


def scratch_folders(db):
    """#2642: point the copy's report and view folders at a scratch folder, so a copy run writes nothing under _analytics/surfaces (the pattern of
    temp_2637_lean_l3_test_run.py). Returns the scratch folder."""
    if pathlib.Path(db).resolve() == LIVE.resolve():
        sys.exit("refused: runs on a copy only")
    import sqlite3
    import tempfile
    scratch = pathlib.Path(tempfile.mkdtemp(prefix="iba-2642-"))
    c = sqlite3.connect(db)
    for k in SCRATCH_KEYS:
        d = scratch / k
        d.mkdir(parents=True, exist_ok=True)
        c.execute("UPDATE cfg_setting SET value=? WHERE key=?", (json.dumps(d.as_posix()), k))
    c.commit()
    c.close()
    return scratch


def record(cfg, step, fn, pid):
    c = h.check_answer(ctx(cfg, "collection.check_answer", Packet=str(pid)))
    o = getattr(h, fn)(ctx(cfg, step, Packet=str(pid)))
    return c, o


def review_if_asked(cfg, coll, gname, r):
    """#2656 (GP-05): the review of a subgroup before its S1 (or, its S1 closed earlier, before its 1.1), through ReadReview, Answer and
    RecordReview, where it is asked: every screen pair kept, and over the review size the subgroup kept whole. Nothing where none is asked."""
    o = h.read_review(ctx(cfg, "collection.read_review", Collection=coll, Subgroup=gname))
    p = packet_of(cfg, o)
    if p is None:
        return None
    pkg = p["package"]
    for x in pkg.get("screen", []):
        r.stage(p["id"], "screen", [f"pair={x['pair']}", "answer=keep", "reason=" + r.text(f"the pair {x['pair']} is kept, its code read as the collection's word")])
    if "decision" in pkg.get("answer", {}):
        r.stage(p["id"], "decision", ["decision=keep", "reason=" + r.text("the subgroup is kept whole as one meaning")])
    c, o = record(cfg, "collection.record_review", "record_review", p["id"])
    case(f"V1 the review of {gname!r} is answered and recorded where it is asked (#2656)", c.condition == "ok" and o.condition == "ok", (c.message, o.message))
    return o


def main(db, coll="taste"):
    if pathlib.Path(db).resolve() == LIVE.resolve():
        sys.exit("refused: runs on a copy only")
    # A1, A1b: the answer-table and section 4 migrations were applied live 2026-11-29; an archived migration re-run on later code refuses by design (its scan
    # meets refusal sites only later migrations key, #2637 C8), so the copy is checked for their config instead of re-running them
    import sqlite3
    c0 = sqlite3.connect(db)
    mods = {r[0] for r in c0.execute("SELECT module FROM cfg_utility WHERE module IN (?,?)", (MIG.stem, MIG2.stem))}
    rt0 = json.loads(c0.execute("SELECT value FROM cfg_setting WHERE key='layer.read_types'").fetchone()[0])
    case("A1b section 4 migration is in config", MIG2.stem in mods and "older_classes" in rt0 and "form_only_items" in rt0["structure"], mods)
    case("A1 the answer-table migration is in config", MIG.stem in mods and c0.execute("SELECT 1 FROM cfg_setting WHERE key='layer.answer_items' AND inactive=0").fetchone(), mods)
    c0.close()
    if MIG3:
        out = [subprocess.run([sys.executable, str(MIG3), "--db", db], capture_output=True, text=True) for _ in range(2)]
        case("A1c the data-flag migration applies after it and its re-run writes nothing", "already applied: 0" in out[1].stdout, (out[0].stdout[-300:], out[0].stderr[-600:]))
    scratch_folders(db)
    cfg = Cfg(pathlib.Path(db))
    conn = cfg.conn
    reg = refusalrules.load(conn)
    _, unkeyed, dead, _ = refusalrules.build(ROOT, reg)
    case("A2 every refusal site keyed, no entry dead", not unkeyed and not dead, (unkeyed[:3], dead[:3]))
    r = Reader(cfg)

    # ── the grouping ───────────────────────────────────────────────────────────────────────────────────────
    o = h.group_pull(ctx(cfg, "collection.group_pull", Collection=coll))
    p = packet_of(cfg, o)
    case("G1 GroupPull keeps its packet in read_packet and names it with the next commands", p is not None and "-Action Answer -Packet" in o.message
         and "GroupRecord -Packet" in o.message, o.message[:400])
    if p is None:
        return
    pkg = p["package"]
    case("G2 no package JSON is written; the view is", all(v.endswith(".md") for v in p["views"]) and all(pathlib.Path(v).exists() for v in p["views"])
         and not list(pathlib.Path(p["views"][0]).parent.glob(f"group-{coll}-*.json")), p["views"])
    view = "".join(pathlib.Path(v).read_text(encoding="utf-8") for v in p["views"])
    case("G3 the view lists the answer items with their commands", "-Action Answer -Packet " + str(p["id"]) + " -Item placement" in view, view[-800:])
    gname = f"{coll} as tested"
    r.stage(p["id"], "group", ["name=" + gname, "definition=" + r.text("the test subgroup gathers the surfaces of the collection")])
    o2 = r.stage(p["id"], "group", ["name=" + gname, "definition=" + r.text("the same subgroup named a second time, to be refused")], expect_ok=False)
    case("G4 an item answered twice is refused, naming the answer to replace", o2.condition == "refused" and "-AnswerId" in o2.message and "[PC-02]" in o2.message, o2.message)
    o3 = r.stage(p["id"], "placement", ["surface=nosuchword", "group=" + gname], expect_ok=False)
    case("G5 a name the packet does not offer is refused [PC-03]", o3.condition == "refused" and "[PC-03]" in o3.message, o3.message)
    o4 = r.stage(p["id"], "placement", [f"surface={pkg['rows'][0]['surface']}", "group=" + gname, "certainty=sure"], expect_ok=False)
    case("G6 a value outside the form's choices is refused [PC-04]", o4.condition == "refused" and "[PC-04]" in o4.message, o4.message)
    o5 = r.stage(p["id"], "placement", [f"surface={pkg['rows'][0]['surface']}", "colour=red"], expect_ok=False)
    case("G7 a field the item does not take is refused, naming the fields it takes", o5.condition == "refused" and "it takes:" in o5.message, o5.message)
    for row in pkg["rows"]:
        r.stage(p["id"], "placement", [f"surface={row['surface']}", "group=" + gname, "certainty=decided"])
    lst = h.answer_list(ctx(cfg, "collection.answer_list", Packet=str(p["id"])))
    case("G8 AnswerList shows nothing unanswered", "still unanswered: 0" in lst.message, lst.message[-500:])
    of = h.group_record(ctx(cfg, "collection.group_record", File="x.json"))
    case("G9 a -File answer is refused [PC-01]", of.condition == "refused" and "[PC-01]" in of.message, of.message)
    c, o = record(cfg, "collection.group_record", "group_record", p["id"])
    case("G10 CheckAnswer and GroupRecord pass on the staged items", c.condition == "ok" and o.condition == "ok", (c.message, o.message))
    st = conn.execute("SELECT state FROM read_packet WHERE id=?", (p["id"],)).fetchone()[0]
    na = conn.execute("SELECT count(*) FROM read_answer WHERE packet_id=? AND state='recorded'", (p["id"],)).fetchone()[0]
    case("G11 the packet and its items are recorded; the view moved to archive/", st == "recorded" and na == len(pkg["rows"]) + 1
         and all("/archive/" in v for v in readanswer.packet(conn, p["id"])["views"]), (st, na))

    # ── the review of the subgroup before its S1, where it is asked (#2656, GP-05) ───────────────────────────────
    review_if_asked(cfg, coll, gname, r)

    # ── S1 the words ───────────────────────────────────────────────────────────────────────────────────────
    for _ in range(20):
        o = h.read_words(ctx(cfg, "collection.read_words", Collection=coll, Subgroup=gname))
        p = packet_of(cfg, o)
        if p is None:
            break
        pkg = p["package"]
        for w in pkg["words"]:
            ref, gr = r.grounds(w)
            r.stage(p["id"], "reading", ["kind=term", f"obs_text={r.text('the word ' + w['word'] + ' is used of the test sense', ref)}", "basis=read",
                                         f"grounds={gr}", "occurrences=all"], parent=w["ledger_id"])
            older_items(r, p["id"], w.get("older") or [], parent=w["ledger_id"])
        c, o2 = record(cfg, "collection.record_words", "record_words", p["id"])
        case(f"W1 RecordWords from the table (packet {p['id']})", o2.condition == "ok", (c.message[:600], o2.message[:600]))
        if o2.condition != "ok":
            return
    case("W2 the words are read", "every word" in o.message or "read and validated" in o.message, o.message[:300])

    # ── 1.1 the senses ─────────────────────────────────────────────────────────────────────────────────────
    o = h.read_senses(ctx(cfg, "collection.read_senses", Collection=coll, Subgroup=gname))
    p = packet_of(cfg, o)
    case("S1 ReadSenses serves a packet", p is not None, o.message[:400])
    if p is None:
        return
    pkg = p["package"]
    b1 = ",".join(str(x["observation"]) for x in pkg["readings"])
    first = pkg["readings"][0]
    loose = [str(x["occurrence"]) for x in pkg.get("occurrences_in_no_reading") or []]
    ref = first["occurrences"][0]["reference"] if isinstance(first["occurrences"], list) else ""
    r.stage(p["id"], "sense", ["kind=" + pkg["answer"]["senses"][0]["kind"], f"obs_text={r.text('the subgroup has one test sense', ref)}", "basis=read",
                               f"grounds={lexrun(pkg)}", f"carries={b1}"] + ([f"occurrences={','.join(loose)}"] if loose else []))
    older_items(r, p["id"], pkg.get("older") or [])
    c, o = record(cfg, "collection.record_senses", "record_senses", p["id"])
    case("S2 RecordSenses from the table", o.condition == "ok", (c.message[:600], o.message[:600]))

    # ── 1.2 the enrichment ─────────────────────────────────────────────────────────────────────────────────
    o = h.read_enrichment(ctx(cfg, "collection.read_enrichment", Collection=coll, Subgroup=gname))
    p = packet_of(cfg, o)
    case("E1 ReadEnrichment serves a packet", p is not None, o.message[:400])
    if p is None:
        return
    pkg = p["package"]
    for sn in pkg["senses"]:
        refs = list(dict.fromkeys(re.findall(r"\b[1-3]?[A-Z][a-z]{1,3} \d+:\d+\b", json.dumps(sn))))
        r.stage(p["id"], "enrichment", [f"sense={sn['sense']}", f"obs_text={r.text('the codes of the test sense agree in the lexicon', ', '.join(refs[:3]))}",
                                        "basis=read", f"grounds={lexrun(pkg)}"])
    older_items(r, p["id"], pkg.get("older") or [])
    c, o = record(cfg, "collection.record_enrichment", "record_enrichment", p["id"])
    case("E2 RecordEnrichment from the table", o.condition == "ok", (c.message[:600], o.message[:600]))

    # ── 2.1 the structure ──────────────────────────────────────────────────────────────────────────────────
    partner_seen, form_only_row, form_only_done = [], [None], None
    for _ in range(30):
        o = h.read_structure(ctx(cfg, "collection.read_structure", Collection=coll, Subgroup=gname))
        p = packet_of(cfg, o)
        if p is None:
            break
        pkg = p["package"]
        vtext = "".join(pathlib.Path(v).read_text(encoding="utf-8") for v in p["views"])
        if pkg.get("rows") and pkg["rows"][0].get("verses"):
            case("T0 the view holds each row with its verses (F3)", "the verses, with their stored structure:" in vtext, vtext[:300])
        partner_seen.extend(o for row in pkg["rows"] for o in row.get("occurrences") or [] if o.get("as") == "partner")
        for row in pkg["rows"]:
            if row["item"] == "pairing" and form_only_row[0] is None:
                form_only_row[0] = row["ledger_id"]
                r.stage(p["id"], "row", [f"ledger_id={row['ledger_id']}", "disposition=form_only", f"reason={r.text('the partner word serves the grammar of the clause here')}"])
            elif row.get("none_allowed"):
                r.stage(p["id"], "row", [f"ledger_id={row['ledger_id']}", "disposition=none", f"reason={r.text('nothing of ' + row['item'] + ' stands with the subgroup here')}"])
            else:
                r.stage(p["id"], "row", [f"ledger_id={row['ledger_id']}", "disposition=observed"])
                ref, gr = r.grounds(pkg, set(row.get("verses") or []))
                kind = pkg["answer"]["rows"][0]["findings"][0]["kind"]
                r.stage(p["id"], "finding", [f"kind={kind}", f"obs_text={r.text('the ' + row['item'] + ' ' + str(row.get('subject')) + ' stands with the word', ref)}",
                                             "basis=read", f"grounds={gr}", "occurrences=all"], parent=row["ledger_id"])
            older_items(r, p["id"], row.get("older") or [], parent=row["ledger_id"])
        c, o2 = record(cfg, "collection.record_structure", "record_structure", p["id"])
        case(f"T1 RecordStructure from the table (packet {p['id']}, {p['scope']})", o2.condition == "ok", (c.message[:700], o2.message[:700]))
        if o2.condition != "ok":
            return
        if form_only_row[0] is not None and form_only_done is None:
            form_only_done = conn.execute("SELECT state, reason FROM collection_layer_item WHERE id=?", (form_only_row[0],)).fetchone()

    # ── the sweep and the evidence validation ──────────────────────────────────────────────────────────────
    o = h.read_sweep(ctx(cfg, "collection.read_sweep", Collection=coll, Subgroup=gname))
    p = packet_of(cfg, o)
    if p is not None:
        for x in p["package"]["older"]:
            r.stage(p["id"], "older", [f"observation={x['observation']}", "action=keep", "nature=evidence", f"reason={r.text('it states what its verse shows')}"])
        c, o = record(cfg, "collection.record_sweep", "record_sweep", p["id"])
        case("V1 RecordSweep from the table", o.condition == "ok", (c.message[:600], o.message[:600]))
    for _ in range(10):
        o = h.read_evidence(ctx(cfg, "collection.read_evidence", Collection=coll, Subgroup=gname))
        p = packet_of(cfg, o)
        if p is None:
            break
        obs = p["package"]["observations"]
        if len(obs) >= 2:      # F5: the same why twice is refused at the item
            r.stage(p["id"], "verdict", [f"observation={obs[0]['observation']}", "verdict=true", "why=It states what its verse shows, tied to the verse."])
            o5 = r.stage(p["id"], "verdict", [f"observation={obs[1]['observation']}", "verdict=true", "why=It states what its verse shows, tied to the verse."], expect_ok=False)
            case("V2 F5 a repeated text is refused at the item [B:127]", o5.condition == "refused" and "[B:127]" in o5.message, o5.message)
            aid = conn.execute("SELECT max(id) FROM read_answer WHERE packet_id=? AND state='staged'", (p["id"],)).fetchone()[0]
            ow = h.answer(ctx(cfg, "collection.answer", Packet=str(p["id"]), AnswerId=str(aid), Withdraw="true"))
            case("V3 a staged item is withdrawn", ow.condition == "ok", ow.message)
        for x in obs:
            r.stage(p["id"], "verdict", [f"observation={x['observation']}", "verdict=true", f"why={r.text('the verse and the data bear out observation ' + str(x['observation']))}"])
        c, o2 = record(cfg, "collection.record_evidence", "record_evidence", p["id"])
        case(f"V4 RecordEvidence from the table (packet {p['id']})", o2.condition == "ok", (c.message[:700], o2.message[:700]))
        if o2.condition != "ok":
            return

    # ── 3.1 the elements ───────────────────────────────────────────────────────────────────────────────────
    o = h.read_elements(ctx(cfg, "collection.read_elements", Collection=coll, Subgroup=gname))
    p = packet_of(cfg, o)
    case("I1 ReadElements serves a packet", p is not None, o.message[:500])
    if p is not None:
        pkg = p["package"]
        take = [x["observation"] for x in pkg["to_take_up"]]
        uses = pkg["answer"]["findings"][0]["parts"]["item"].split(" | ")
        ref, gr = r.grounds(pkg)
        r.stage(p["id"], "finding", ["key=f1", "kind=statement", f"text={r.text('the subgroup shows one test element', ref)}", "basis=read", f"parts.item={uses[0]}",
                                     f"parts.grounds={gr}", f"rests_on={','.join(map(str, take))}", "role=characteristic"])
        older_items(r, p["id"], [x for x in pkg.get("older_inner_being") or [] if not x.get("answered_before")])
        c, o = record(cfg, "collection.record_elements", "record_elements", p["id"])
        case("I2 RecordElements from the table", o.condition == "ok", (c.message[:900], o.message[:900]))

    # ── 3.2 the behaviours (one subgroup: the collection is through 3.1) ───────────────────────────────────
    o = h.read_behaviours(ctx(cfg, "collection.read_behaviours", Collection=coll))
    p = packet_of(cfg, o)
    case("B1 ReadBehaviours serves a packet", p is not None, o.message[:500])
    if p is not None:
        pkg = p["package"]
        take = [x["observation"] for x in pkg["to_take_up"]]
        ref = next(iter(re.findall(r"\b[1-3]?[A-Z][a-z]{1,3} \d+:\d+\b", json.dumps(pkg["to_take_up"]))), "")
        ref, gr = r.grounds(pkg)
        if gr is None:       # the 3.2 packet names its verses without their text: the test takes a run from the copy's verse table
            ref = next(iter(re.findall(r"\b[1-3]?[A-Z][a-z]+\.\d+\.\d+\b", json.dumps(pkg["to_take_up"]))), "")
            vt = conn.execute("SELECT text FROM verse WHERE osisId=?", (ref,)).fetchone() if ref else None
            gr = " ".join(vt[0].split()[:3]) if vt else None
        r.stage(p["id"], "header", ["disposition=observed"])
        r.stage(p["id"], "finding", ["key=b1", "kind=statement", f"text={r.text('the collection shows one test behaviour', ref)}", "basis=read", "parts.item=flag",
                                     "parts.flag_type=discovery", f"parts.grounds={gr}", f"rests_on={','.join(map(str, take))}", "role=characteristic"])
        older_items(r, p["id"], pkg.get("older_unsettled") or [])
        c, o = record(cfg, "collection.record_behaviours", "record_behaviours", p["id"])
        case("B2 RecordBehaviours from the table", o.condition == "ok", (c.message[:900], o.message[:900]))

    # ── section 4 ──────────────────────────────────────────────────────────────────────────────────────────
    from iba.app.lib import readcommands as rc
    pk = {"rows": [{"older": [{"observation": 1, "text": "Read in batch 3 of the run."}, {"observation": 2, "text": "Ps 34:8 shows the tasting as an invitation to trust."}]}]}
    rc._mark_classes(conn, pk)
    o1, o2 = pk["rows"][0]["older"]
    case("D1 C7 an older observation of a recurring class is marked with its usual action; a finding is not", "process note" in o1.get("class", "") and "class" not in o2, pk)
    gp = h.group_pull(ctx(cfg, "collection.group_pull", Collection="heritage"))
    q = packet_of(cfg, gp)
    if q is not None:
        bad = r.stage(q["id"], "group", ["name=heritage tested", "definition=" + r.text("the most frequent sense of the inheritance words in the collection")], expect_ok=False)
        case("D2 F3 a superlative in a text is refused [B:36]", bad.condition == "refused" and "[B:36]" in bad.message, bad.message)
        good = r.stage(q["id"], "group", ["name=heritage tested", "definition=" + r.text("the most frequent sense, every case of the two surfaces checked"),
                                          "confirmed_universal=true"])
        case("D3 F3 the same text confirmed is staged, and the confirmation stays out of the answer", good.condition == "ok"
             and "_confirmed" not in json.dumps(readanswer.assemble(conn, q["id"])[0]), good.message)
    import sqlite3

    def locked(c):
        raise sqlite3.OperationalError("database is locked")
    lk = h._logged(locked)(ctx(cfg, "collection.answer"))
    case("D4 K10 a held database is retried, then refused by name [PC-06]", lk.condition == "refused" and "[PC-06]" in lk.message and "tried 3 times" in lk.message, lk.message)
    case("D5 E1 each partner occurrence of a 2.1 row has its position, side and distance", partner_seen and all("side" in o and "distance" in o for o in partner_seen),
         partner_seen[:2])
    case("D6 E4 a pairing answered form_only is recorded as none with its reason, and writes no pairing", form_only_done is not None and form_only_done[0] == "none"
         and str(form_only_done[1]).startswith("form only:"), form_only_done)

    # ── the transcript audit (F4) on a made transcript ─────────────────────────────────────────────────────
    import tempfile
    cyc = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.cycle'").fetchone()[0])
    with tempfile.TemporaryDirectory() as td:
        lines = [{"type": "assistant", "timestamp": "2026-11-29T10:00:01Z", "message": {"content": [
                    {"type": "tool_use", "name": "PowerShell", "input": {"command": ".\\iba\\app\\ps\\Collection-Build.ps1 -Action Answer -Packet 12 -Item reading -Parent 2223 -Set 'obs_text=In 1Th 2:17 it''s the effort','basis=read'"}},
                    {"type": "tool_use", "name": "PowerShell", "input": {"command": "$f = (Get-ChildItem x | Sort-Object LastWriteTime).FullName"}},
                    {"type": "tool_use", "name": "PowerShell", "input": {"command": ".\\iba\\app\\ps\\Collection-Build.ps1 -Action CheckAnswer -Packet 12; Get-Content x"}},
                    {"type": "tool_use", "name": "Write", "input": {"file_path": "C:/x/answer.json"}},
                    {"type": "tool_use", "name": "mcp__ccd_turn__update_plan", "input": {}}]}}]
        (pathlib.Path(td) / "s.jsonl").write_text("\n".join(json.dumps(x) for x in lines), encoding="utf-8")
        calls, n = cycleview.transcript_calls({**cyc, "transcript_dir": td}, ROOT, "2026-11-29T10:00:00Z")
    case("C1 F4 the audit lists the script, the chained command and the hand-written file, and passes the package command and the app tool",
         n == 5 and len(calls) == 3 and not any("-Item reading" in x for x in calls), calls)
    calls, n = cycleview.transcript_calls(cyc, ROOT, None)
    case("C2 F4 with no -Since the transcript is not audited (the audit then fails)", n is None, n)


if __name__ == "__main__":
    try:
        main(*sys.argv[1:])
    finally:
        for v in views:
            for q in (pathlib.Path(v), pathlib.Path(v).parent / "archive" / pathlib.Path(v).name):
                if q.exists():
                    q.unlink()
        print(f"{sum(res)} of {len(res)} passed")
