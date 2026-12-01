"""temp_2658_grounds_test_run.py -- the test plan of the lexicon grounds check of LR-02 (lib/layerreading.py _text_rules for the items with grounds_in lexicon: step 1.1
group-definition, step 1.2 strong-enrichment), escalation #2658: the grounds are checked against the text of each code that the read served (layerreading.served_meaning:
at 1.1 the sense the lettered code carries, its strong_sense head and meaning range; at 1.2 the lexicon), and one answer gives one result.

Runs on a COPY of iba.db (iba/app/lib/dbsnapshot.copy_db), never the live database; writes nothing (every record is a preview, rolled back). Prints only failures
and the count (B:20).
  T1-T3b  synthetic served text (served_meaning replaced in the process): a value cut inside a tag does not hide the next code's text, in either order; a run in no
          value is refused; text inside a tag is not grounds, text between tags is.
  T4      1.1 on the real data: grounds copied from a code's sense head and meaning range pass, twenty times one result.
  T5      1.1: grounds copied from the LSJ of a code (not served at 1.1) are refused.
  T6      1.2: the same LSJ grounds pass (the enrichment read serves the lexicon).
  T7      with a ReadSenses packet id: the code text the packet served equals served_meaning for every code of the packet.
  T8      with the packet id: RecordSenses previews that packet's staged answer under several hash seeds (each a new process) and gets one result every time.
Usage: python iba/app/tools/temp_2658_grounds_test_run.py <db copy> [ReadSenses packet id]
"""
import json
import os
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from iba.app.lib import layerreading as lr  # noqa: E402
from iba.app.lib.cfg import Cfg  # noqa: E402

SEEDS = (1, 2, 3, 6, 8, 9, 10)      # seeds under which the raw-lexicon check refused packet 138 differently (2, 6, 8, 9, 10) or passed it (1, 3)
SENSES, ENRICH = "group-definition", "strong-enrichment"


def one_preview(db: str, pid: str) -> str:
    """The result of one RecordSenses preview of the packet's staged answer: PASS, or the senses LR-02 refused."""
    from iba.app.lib import readanswer as ra, readcommands as rc
    cfg = Cfg(pathlib.Path(db))
    data, _ = ra.assemble_unit(cfg.conn, pid)
    try:
        rc.record_senses(cfg.conn, cfg, "TEST-2658", data, keep=False, collect=True)
        out = "PASS"
    except (rc.ReadError, lr.LayerError) as exc:
        out = "REFUSED " + json.dumps(sorted(x.split("sense ")[1].split(":")[0] for x in str(exc).splitlines() if "lexicon entries" in x))
    cfg.conn.rollback()
    return out


def main(db, pid=None):
    cfg = Cfg(pathlib.Path(db))
    conn = cfg.conn
    s = lr.settings(cfg)
    real = lr.served_meaning
    res = []

    def fake(entries):
        lr.served_meaning = lambda conn_, cfg_, item, c: entries.get(c, {})

    def check(codes, grounds, item=SENSES):
        nodes = [({"strong": c, "reference": "Gen 1:1", "text": "in the beginning", "verse_id": None}, None) for c in codes]
        errs = []
        lr._text_rules(cfg, conn, s, {"grounds_in": "lexicon"}, "an observation text of enough length for the rule", "read", grounds, nodes, "t", errs, item=item)
        return [e for e in errs if "lexicon entries" in e]

    fake({"A1": {"meaning_range": 'long text <a href="x" title=" cut here'}, "B2": {"meaning_range": "to long for, desire; wait longingly", "sense_head": "longing"}})
    res.append(("T1", "a value cut inside a tag does not hide the next code's text", check(["A1", "B2"], "to long for, desire; wait longingly") == []))
    res.append(("T1b", "the same with the codes in the other order", check(["B2", "A1"], "to long for, desire; wait longingly") == []))
    res.append(("T2", "a run in no value is refused", check(["A1", "B2"], "to long for, desire; to hate bitterly") != []))
    fake({"C3": {"meaning_range": '<b title="secret words here">shown words</b>'}})
    res.append(("T3", "text inside a tag is not grounds", check(["C3"], "secret words here") != []))
    res.append(("T3b", "text between tags is grounds", check(["C3"], "shown words") == []))
    lr.served_meaning = real
    r4 = {tuple(check(["G1937", "G2309", "G3713", "H0183", "H2655"], "to long for, desire; wait longingly")) for _ in range(20)}
    res.append(("T4", "1.1 real data: sense head and range grounds pass, one result in twenty", r4 == {()}))
    lsj = lr._words(str(lr._lexicon(conn, "G2309", 700).get("lsj") or "")).split()
    run = " ".join(lsj[2:7])
    res.append(("T5", f"1.1: grounds from the LSJ of G2309 ({run!r}), not served at 1.1, are refused", bool(run) and check(["G2309"], run) != []))
    res.append(("T6", "1.2: the same LSJ grounds pass (the enrichment read serves the lexicon)", bool(run) and check(["G2309"], run, ENRICH) == []))
    if pid:
        pkg = json.loads(conn.execute("SELECT package FROM read_packet WHERE id=?", (int(pid),)).fetchone()[0])
        diff = [c for c, v in pkg["codes"].items() if {k: x for k, x in v.items() if k != "surfaces"} != real(conn, cfg, SENSES, c)]
        res.append(("T7", f"packet {pid}: the code text served equals served_meaning for all {len(pkg['codes'])} codes (differ: {diff[:5]})", not diff))
        outs = {}
        for seed in SEEDS:
            env = {**os.environ, "PYTHONHASHSEED": str(seed), "PYTHONUTF8": "1"}
            p = subprocess.run([sys.executable, __file__, db, "--one", str(pid)], env=env, capture_output=True, text=True)
            outs[seed] = (p.stdout.strip().splitlines() or [p.stderr.strip()[-200:]])[-1]
        res.append(("T8", f"packet {pid} previewed under seeds {SEEDS}: one result {sorted(set(outs.values()))}", len(set(outs.values())) == 1))
    fails = [r for r in res if not r[2]]
    for cid, what, _ in fails:
        print(f"FAIL {cid}: {what}")
    for cid, what, ok in res:
        if cid in ("T7", "T8"):
            print(f"{cid}: {what}")
    print(f"{len(res) - len(fails)} of {len(res)} pass")
    return 1 if fails else 0


if __name__ == "__main__":
    if len(sys.argv) > 3 and sys.argv[2] == "--one":
        print(one_preview(sys.argv[1], sys.argv[3]))
        sys.exit(0)
    sys.exit(main(*sys.argv[1:]))
