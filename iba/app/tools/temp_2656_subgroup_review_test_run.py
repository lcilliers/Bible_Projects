"""temp_2656_subgroup_review_test_run.py -- #2656 (design v2, approved 2026-11-30 v8): the makeup of the subgroups, the screen of pairs that are not
the collection's word, and the review of a subgroup before its S1 (GP-05).

Runs on a COPY of iba.db (never live); the copy's report and view folders point at a scratch folder.
  M   the migration (29 writes) and its re-run (none); the refusal registry whole
  G   GroupPull of desire: each surface's codes with count, gloss and rendering share; the makeup of the current subgroups; the codes under more than
      one subgroup (G2309 under want, desire and will)
  D0  a review a live run has since recorded on the desire subgroup is set back on the copy (its events soft-deleted, its unanswered 1.1 row too), only where it excluded
      nothing and its 1.1 is unanswered; otherwise D0 fails and the D cases do not run
  D   the desire subgroup (S1 closed before the review existed): LayerNext names its review; ReadSenses is refused until it is screened; the review
      package asks the screen alone (no split: its loop has started); answered (function words excluded, the rest kept) and recorded: the excluded
      pairs' S1 rows retired with their observations, the review marked, LayerNext names ReadSenses
  W   the will subgroup (over the review size, not started): its review asks the screen and the decision; a split into an existing subgroup is
      refused (GP-05); a split into a new subgroup is recorded: the new subgroup holds its surfaces, both are marked reviewed, the excluded pairs'
      occurrences are in no subgroup
  P   repeated phrases at S1 sit together and are marked (lib/readcommands._phrase)
  S   the 3.2 `shared` section names G2309 under each of its subgroups
  X   a small subgroup with no screen pair needs no review; IndexCheck finds no broken split rule and no excluded pair without its surface
Prints only failures and the count (B:20).
Usage: python iba/app/tools/temp_2656_subgroup_review_test_run.py <db copy>
"""
import base64
import json
import pathlib
import re
import sqlite3
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from iba.app.handlers import collectionbuild as h  # noqa: E402
from iba.app.handlers.base import Ctx  # noqa: E402
from iba.app.lib import collectionindex as ci  # noqa: E402
from iba.app.lib import readanswer, refusalrules  # noqa: E402
from iba.app.lib import readcommands as rc  # noqa: E402
from iba.app.lib import subgroupreview as sr  # noqa: E402
from iba.app.lib.cfg import Cfg  # noqa: E402
from iba.app.tools import temp_2637_answer_table_test_run as at  # noqa: E402

LIVE = ROOT / "iba" / "app" / "db" / "iba.db"
MIG = next(p for p in [ROOT / "iba" / "app" / "migration" / n / "encode_2656_subgroup_review_v1_20261130.py" for n in ("", "archive")] if p.exists())
COLL, DES, WILL = "desire", "desire; desired; desires; desiring; desirous", "will; willing; willingly; wills"
FUNCTION = {"which", "all", "[obj.]", "not", "also", "upon", "and", "to[wards]", "then", "surely", "there", "after", "like", "behold", "before", "if",
            "how?!", "if: is[question]", "if/whether or/though", "surely yes", "it/s/he", "once/when", "with", "for"}
res = []


def case(cid, ok, ev=""):
    res.append(bool(ok))
    if not ok:
        print(f"[FAIL] {cid}: {str(ev)[:900]}")


def ctx(cfg, step, **p):
    return Ctx(db=None, cfg=cfg, step=None, run_id=f"TEST-2656-{step}", word="", word_id=None, params=p, step_id=step)


def head(conn, code):
    r = conn.execute("SELECT head FROM strong_sense WHERE strong=? AND deleted=0", (code,)).fetchone()
    return (r[0] if r else "").lower()


def answer_screen(conn, pid, pairs, run):
    ex = 0
    for p in pairs:
        code = p["pair"].rsplit("|", 1)[1]
        if head(conn, code) in FUNCTION:
            a, why = "exclude", f"in {p['pair']} the surface renders {head(conn, code)!r}, not the collection's word; no sense of desire is carried"
            ex += 1
        else:
            a, why = "keep", f"in {p['pair']} the code carries a sense of the collection in its verses ({p['gloss'][:40]}), so it is kept"
        readanswer.stage(conn, run, pid, "screen", None, [f"pair={p['pair']}", f"answer={a}", f"reason={why}"])
    return ex


def main(db):
    if pathlib.Path(db).resolve() == LIVE.resolve():
        sys.exit("refused: runs on a copy only")
    at.scratch_folders(db)
    ro = sqlite3.connect(f"file:{pathlib.Path(db).as_posix()}?mode=ro", uri=True)
    fresh = not ro.execute("SELECT 1 FROM cfg_utility WHERE module=?", (MIG.stem,)).fetchone()
    ro.close()
    if fresh:
        out = [subprocess.run([sys.executable, str(MIG), "--db", db, "--no-snapshot"], capture_output=True, text=True) for _ in range(2)]
        case("M1 the migration applies 29 writes and its re-run writes nothing", "applied (run DEVMODE-2656-SUBGROUPREVIEW-20261130): 29 write(s)" in out[0].stdout
             and "already applied: 0" in out[1].stdout, (out[0].stdout[-400:], out[0].stderr[-1500:], out[1].stdout[-300:]))
    else:
        case("M1 the migration is in config", True)
    cfg = Cfg(pathlib.Path(db))
    conn = cfg.conn
    _, unkeyed, dead, _ = refusalrules.build(ROOT, refusalrules.load(conn))
    case("M2 every refusal site keyed, no entry dead", not unkeyed and not dead, ([u["template"][:80] for u in unkeyed], dead))

    # G: GroupPull's makeup
    o = h.group_pull(ctx(cfg, "collection.group_pull", Collection=COLL))
    m = re.search(r"packet (\d+)", o.message)
    pkg = readanswer.packet(conn, int(m.group(1)))["package"] if m else {}
    will = next((r for r in pkg.get("rows", []) if r["surface"] == "will"), {})
    case("G1 GroupPull gives each surface its codes with count, gloss and rendering share (will: G2532 'and' under 5%)",
         any(c["code"] == "G2532" and c["rendering_share"] < 0.05 and c["gloss"] for c in will.get("codes", [])), (o.message[:300], will.get("codes", [])[:4]))
    mk = {x["subgroup"]: x for x in pkg.get("makeup", [])}
    case("G2 the makeup of the current subgroups (will: 232 occurrences, 69 codes)", mk.get(WILL, {}).get("occurrences") == 232 and mk[WILL]["codes"] == 69, list(mk.items())[:3])
    sh = pkg.get("codes_under_more_than_one_subgroup", {}).get("G2309", {})
    case("G3 G2309 is named under want, desire and will, as information", set(sh) >= {WILL, DES, "want; wanted; wants"}, sh)

    # D: the desire subgroup, its S1 closed before the review existed. A live run may have screened it since (#2645, 2026-12-01: every pair kept); the copy is
    # set back to unscreened by soft-deleting that review's events, which is whole only where the review excluded nothing (no excluded index row, no S1 row retired by it)
    gid0 = conn.execute("SELECT id FROM collection_subgroup WHERE name=? AND deleted=0", (DES,)).fetchone()[0]
    runs = {r[0] for r in conn.execute("SELECT run_id FROM surface_event WHERE deleted=0 AND action='subgroup_review' AND subject_kind='collection_subgroup' AND subject_id=?", (gid0,))}
    if runs:
        ph = ",".join("?" * len(runs))
        excl = conn.execute(f"SELECT count(*) FROM surface_event WHERE deleted=0 AND action='screen_exclude' AND run_id IN ({ph})", sorted(runs)).fetchone()[0]
        retired = conn.execute(f"SELECT count(*) FROM collection_layer_item WHERE run_id IN ({ph}) AND state='retired'", sorted(runs)).fetchone()[0]
        opened = conn.execute("SELECT id, state, observation_id FROM collection_layer_item WHERE subgroup_id=? AND step='1.1' AND deleted=0", (gid0,)).fetchall()
        answered = [r for r in opened if r[1] != "open" or r[2] is not None]
        case("D0 the copy's desire review excluded nothing and its 1.1 is not answered, so it is set back to unscreened, 1.1 not opened, whole",
             excl == 0 and retired == 0 and not answered, (sorted(runs), excl, retired, answered))
        if excl or retired or answered:
            return
        conn.execute(f"UPDATE surface_event SET deleted=1 WHERE deleted=0 AND action IN ('subgroup_review','screen_keep') AND run_id IN ({ph})", sorted(runs))
        conn.executemany("UPDATE collection_layer_item SET deleted=1 WHERE id=?", [(r[0],) for r in opened])
        conn.commit()
    o = h.layer_next(ctx(cfg, "collection.layer_next", Collection=COLL))
    case("D1 LayerNext names the review of the desire subgroup", "ReadReview" in o.message and "step review" in o.message, o.message[-600:])
    o = h.read_senses(ctx(cfg, "collection.read_senses", Collection=COLL, Subgroup=DES))
    case("D2 ReadSenses is refused until the subgroup is screened", o.condition != "ok" and "reviewed first" in o.message, o.message[:400])
    o = h.read_review(ctx(cfg, "collection.read_review", Collection=COLL, Subgroup=DES))
    m = re.search(r"packet (\d+)", o.message)
    p = readanswer.packet(conn, int(m.group(1))) if m else {"package": {}}
    pk = p["package"]
    case("D3 the review package asks the screen alone (the loop has started: no decision, no split)", o.condition == "ok" and pk.get("screen")
         and "decision" not in pk.get("answer", {}) and pk.get("unit", {}).get("loop_started"), o.message[:400])
    if "id" not in p:      # no review package: the D cases that answer it cannot run
        return
    before = {r[0]: r[1] for r in conn.execute("SELECT subject, state FROM collection_layer_item WHERE subgroup_id=(SELECT id FROM collection_subgroup WHERE name=? AND deleted=0) "
                                               "AND step='S1' AND deleted=0", (DES,))}
    ex = answer_screen(conn, p["id"], pk.get("screen", []), "TEST-2656-D")
    conn.commit()
    ck = h.check_answer(ctx(cfg, "collection.check_answer", Packet=str(p["id"])))
    case("D4 CheckAnswer passes the answered screen", ck.condition == "ok", ck.message[:600])
    o = h.record_review(ctx(cfg, "collection.record_review", Packet=str(p["id"])))
    case(f"D5 RecordReview excludes {ex} pair(s) and keeps the rest", o.condition == "ok" and f"{ex} pair(s) excluded" in o.message, o.message[:400])
    gone = [pr["pair"] for pr in pk.get("screen", []) if head(conn, pr["pair"].rsplit("|", 1)[1]) in FUNCTION]
    after = {r[0]: r[1] for r in conn.execute("SELECT subject, state FROM collection_layer_item WHERE subgroup_id=(SELECT id FROM collection_subgroup WHERE name=? AND deleted=0) "
                                              "AND step='S1' AND deleted=0", (DES,))}
    case("D6 the S1 rows of the excluded words are retired", gone and all(after.get(x) == "retired" for x in gone if x in before) and any(x in before for x in gone),
         [(x, before.get(x), after.get(x)) for x in gone])
    gid = conn.execute("SELECT id FROM collection_subgroup WHERE name=? AND deleted=0", (DES,)).fetchone()[0]
    case("D7 the review is marked and no review is asked again", sr.reviewed(conn, gid) and sr.needs_review(conn, cfg, COLL, gid) is None)
    o = h.layer_next(ctx(cfg, "collection.layer_next", Collection=COLL))
    case("D8 LayerNext now names ReadSenses", "ReadSenses" in o.message, o.message[-400:])

    # W: the will subgroup, over the review size and not started
    o = h.read_review(ctx(cfg, "collection.read_review", Collection=COLL, Subgroup=WILL))
    m = re.search(r"packet (\d+)", o.message)
    p = readanswer.packet(conn, int(m.group(1))) if m else {"package": {}}
    pk = p["package"]
    case("W1 the review of will asks the screen and the decision", o.condition == "ok" and pk.get("screen") and "decision" in pk.get("answer", {})
         and pk["unit"]["over_the_review_size"], o.message[:400])
    answer_screen(conn, p["id"], pk.get("screen", []), "TEST-2656-W")
    readanswer.stage(conn, "TEST-2656-W", p["id"], "decision", None, ["decision=split", "reason=the willing forms name a readiness that the noun will does not"])
    bad = readanswer.stage(conn, "TEST-2656-W", p["id"], "split", None, [f"name={DES}", "definition=The surfaces of readiness and free offering, a willing heart that gives.",
                                                                        "surfaces=willing,willingly"])
    conn.commit()
    o = h.record_review(ctx(cfg, "collection.record_review", Packet=str(p["id"])))
    case("W2 a split into an existing subgroup is refused (GP-05)", o.condition != "ok" and "never moves a surface into an existing subgroup" in o.message, o.message[:500])
    readanswer.withdraw(conn, p["id"], bad["id"])
    readanswer.stage(conn, "TEST-2656-W", p["id"], "split", None, ["name=willing; willingly", "definition=The surfaces of readiness and free offering, a willing heart that gives.",
                                                                  "surfaces=willing,willingly"])
    conn.commit()
    o = h.record_review(ctx(cfg, "collection.record_review", Packet=str(p["id"])))
    case("W3 a split into a new subgroup is recorded", o.condition == "ok" and "split into 1 new subgroup" in o.message, o.message[:500])
    new = conn.execute("SELECT id FROM collection_subgroup WHERE name='willing; willingly' AND deleted=0").fetchone()
    placed = {r[0] for r in conn.execute("SELECT t.surface FROM collection_subgroup_surface i JOIN surface_term t ON t.id=i.term_id WHERE i.deleted=0 AND i.state='placed' "
                                         "AND i.subgroup_id=?", (new[0] if new else -1,))}
    case("W4 the new subgroup holds willing and willingly, and both subgroups are marked reviewed", placed == {"willing", "willingly"} and sr.reviewed(conn, new[0])
         and sr.reviewed(conn, conn.execute("SELECT id FROM collection_subgroup WHERE name=? AND deleted=0", (WILL,)).fetchone()[0]), placed)
    mk2 = sr.makeup(conn, cfg, COLL)
    wid = conn.execute("SELECT id FROM collection_subgroup WHERE name=? AND deleted=0", (WILL,)).fetchone()[0]
    g2532 = [o_ for o_ in mk2["L"]["d"]["occurrences"] if o_["surface"] == "will" and o_["strong"] == "G2532"]
    case("W5 the excluded pairs' occurrences are in no subgroup (will|G2532), and will is smaller", g2532 and all(o_.get("group") is None and o_.get("index_state") == "excluded"
         for o_ in g2532) and mk2["groups"][wid]["occurrences"] < 232, (len(g2532), mk2["groups"].get(wid)))

    # P: repeated phrases at S1
    occs = [{"reference": "A 1:1", "verse": "do you want me to go"}, {"reference": "B 1:1", "verse": "I want bread"}, {"reference": "C 1:1", "verse": "so do you want me to stay"}]
    rc._phrase(occs, "want", 2)
    case("P1 occurrences in the same phrase sit together and the second is marked", [o_["reference"] for o_ in occs] == ["A 1:1", "C 1:1", "B 1:1"]
         and occs[1].get("same_phrase_as") == "A 1:1" and "same_phrase_as" not in occs[2], occs)

    # S: shared at 3.2
    shared = {x["code"]: x for x in rc._shared(conn, cfg, COLL, [])}
    case("S1 the 3.2 section names G2309 under each of its subgroups", {s_["subgroup"] for s_ in shared.get("G2309", {}).get("subgroups", [])} >= {DES, "want; wanted; wants"},
         shared.get("G2309"))

    # X: small subgroups, IndexCheck
    mk3 = sr.makeup(conn, cfg, COLL)
    clean = [g for g in mk3["groups"] if not mk3["pairs"].get(g) and not sr.large(mk3, g) and not sr.reviewed(conn, g)]
    print(f"[info] appetite's screen pairs: {[x['pair'] for g, x_ in mk3['pairs'].items() if mk3['groups'][g]['name'] == 'appetite' for x in x_]}")
    case("X1 a subgroup with no screen pair and within the size needs no review", clean and all(sr.needs_review(conn, cfg, COLL, g, mk3) is None for g in clean),
         [mk3["groups"][g]["name"] for g in clean])
    f = {x["key"]: x["rows"] for x in ci.check(conn, cfg)}
    case("X2 IndexCheck: no broken split rule and no excluded pair without its surface", not [r for r in f.get("split-rule-broken", []) if r[0] == COLL]
         and not f.get("excluded-pair-without-its-surface"), (f.get("split-rule-broken"), f.get("excluded-pair-without-its-surface")))
    conn.rollback()
    cfg.close()


if __name__ == "__main__":
    try:
        main(sys.argv[1])
    finally:
        print(f"{sum(res)} of {len(res)} passed")
