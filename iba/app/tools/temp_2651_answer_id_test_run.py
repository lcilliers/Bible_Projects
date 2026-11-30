"""temp_2651_answer_id_test_run.py -- #2651: Collection-Build.ps1 -Action Answer refuses an -AnswerId that is not one whole number (a list, a word)
by name, keyed [PC-03], instead of crashing in readanswer.withdraw or stage; one id still withdraws and replaces as before.

Runs on a COPY of iba.db (its report and view folders pointed at a scratch folder, #2642): opens a GroupPull packet of the unread collection,
stages one item through the handler, then the cases. Prints only failures and the count (B:20); deletes the view files it causes.
Usage: python iba/app/tools/temp_2651_answer_id_test_run.py <db copy> [collection]
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import temp_2637_answer_table_test_run as at  # noqa: E402
from iba.app.handlers import collectionbuild as h  # noqa: E402
from iba.app.lib import refusalrules  # noqa: E402
from iba.app.lib.cfg import Cfg  # noqa: E402

case, ctx = at.case, at.ctx


def answer(cfg, **p):
    return h.answer(ctx(cfg, "collection.answer", **p))


def staged(conn, aid):
    return conn.execute("SELECT state FROM read_answer WHERE id=?", (aid,)).fetchone()[0]


def main(db, coll="taste"):
    at.scratch_folders(db)
    cfg = Cfg(pathlib.Path(db))
    conn = cfg.conn
    _, unkeyed, dead, _ = refusalrules.build(ROOT, refusalrules.load(conn))
    case("K1 every refusal site keyed, no entry dead (the new refusal among them)", not unkeyed and not dead,
         ([(s["site"], s["template"][:80]) for s in unkeyed[:3]], dead[:3]))
    p = at.packet_of(cfg, h.group_pull(ctx(cfg, "collection.group_pull", Collection=coll)))
    if p is None:
        case("K0 GroupPull serves a packet", False)
        return
    pid = str(p["id"])
    r = at.Reader(cfg)
    a = r.stage(p["id"], "group", ["name=" + coll + " id test", "definition=" + r.text("the test subgroup gathers the surfaces")])
    b = r.stage(p["id"], "group", ["name=" + coll + " id test two", "definition=" + r.text("a second test subgroup")])
    one, two = a.counts.get("answer"), b.counts.get("answer")
    if not (one and two):
        case("K2 two items staged", False, (a.message[:300], b.message[:300]))
        return
    for label, bad in (("a comma list", f"{one},{two}"), ("a list with spaces", f"{one}, {two}"), ("a word", "all"), ("a negative", "-1")):
        o = answer(cfg, Packet=pid, AnswerId=bad, Withdraw=True)
        case(f"W1 -Withdraw with {label} is refused, not a crash, keyed PC-03", o.condition == "refused" and "[PC-03]" in o.message
             and "one answer id per call" in o.message, (o.condition, o.message[:300]))
        o = answer(cfg, Packet=pid, Item="group", AnswerId=bad, Set=at.enc(["name=x", "definition=" + r.text("a replacement")]))
        case(f"R1 a replacement with {label} is refused, not a crash", o.condition == "refused" and "one answer id per call" in o.message,
             (o.condition, o.message[:300]))
    case("W2 nothing was withdrawn by the refused calls", staged(conn, one) == "staged" and staged(conn, two) == "staged",
         (staged(conn, one), staged(conn, two)))
    o = answer(cfg, Packet=pid, AnswerId="999999999", Withdraw=True)
    case("W3 one whole id not staged on the packet is refused as before", o.condition == "refused" and "is not a staged item of packet" in o.message,
         o.message[:300])
    o = answer(cfg, Packet=pid, AnswerId=str(one), Withdraw=True)
    case("W4 one staged id is withdrawn", o.condition == "ok" and staged(conn, one) == "withdrawn", (o.condition, o.message[:300]))
    o = answer(cfg, Packet=pid, Item="group", AnswerId=str(two), Set=at.enc(["name=" + coll + " id test two", "definition=" + r.text("the replacement")]))
    case("R2 one staged id is replaced", o.condition == "ok" and staged(conn, two) == "superseded", (o.condition, o.message[:300]))
    o = answer(cfg, Packet=pid, AnswerId=" ", Withdraw=True)
    case("W5 -Withdraw with no id is refused as before", o.condition == "refused" and "-Withdraw takes -AnswerId" in o.message, o.message[:300])


if __name__ == "__main__":
    try:
        if pathlib.Path(sys.argv[1]).resolve() == at.LIVE.resolve():
            sys.exit("refused: runs on a copy only")
        main(*sys.argv[1:])
    finally:
        for v in at.views:
            for q in (pathlib.Path(v), pathlib.Path(v).parent / "archive" / pathlib.Path(v).name):
                if q.exists():
                    q.unlink()
        print(f"{sum(at.res)} of {len(at.res)} passed")
