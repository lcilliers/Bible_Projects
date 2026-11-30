"""#2645 test: the GroupPull seed folds a phrase or a surface with no WordNet pair into the word family it is built on, and the Subgroup command retires a subgroup it leaves empty.
Read-only on the seeds; the retire cases run inside a transaction that is rolled back. Prints only failures and a count, then the desire folds for the researcher."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from iba.app.lib.cfg import Cfg  # noqa: E402
from iba.app.lib import collectiongroup as cg, collectionindex as ci  # noqa: E402

cfg = Cfg()
conn = cfg.conn
fails, n = [], 0


def check(name, cond, detail=""):
    global n
    n += 1
    if not cond:
        fails.append(f"{name}: {detail}")


def seeds_of(coll):
    cid, cname = ci._collection(conn, coll)
    rows = cg._surfaces(conn, cid, cname)
    tids = [r[1] for r in rows]
    net, rel = cg._wordnet(conn, tids)
    base = {t: (b or s) for t, s, b in conn.execute("SELECT t.id, t.surface, b.surface FROM surface_term t LEFT JOIN surface_term b ON b.id=t.base_id WHERE t.id IN (%s)" % ",".join("?" * len(tids)), tids)}
    seed = cg._seeds(rows, net, rel, conn, base)
    return {r[2]: seed[r[1]] for r in rows}


# 1. desire: the researcher's list (#2645 v5)
s = seeds_of("desire")
want = {"desires to": "desire", "who desire": "desire", "earnestly desire": "desire", "heart’s desire": "desire", "sinful desire": "desire",
        "eager expectation": "eager", "eager longing": "eager", "long for": "longing", "longed for": "longing", "longingly": "longing",
        "yearn for": "yearning", "want to": "wanted", "willing to": "willing", "lustful": "lusted", "lustful talk": "lusted", "unhealthy craving": "craving"}
for surf, member in want.items():
    check(f"desire fold {surf}", member in s[surf].split("; "), f"seed {s[surf]!r}")
for surf in ("moved him", "moved them", "moves him"):
    check(f"desire moved {surf}", s[surf] == "moved; moves", f"seed {s[surf]!r}")
for surf in ("ambition", "appetite", "debauchery", "fervent", "pant", "worldly standards", "wanton"):
    check(f"desire alone {surf}", s[surf] == surf, f"seed {s[surf]!r}")
check("family name unchanged", s["desire"] == "desire; desired; desires; desiring", s["desire"])

# 2. the other grouped collections: what the rule folds (printed for reading)
other = {}
for (coll,) in conn.execute("SELECT DISTINCT c.name FROM collection_subgroup g JOIN collection c ON c.id=g.collection_id WHERE g.deleted=0 AND c.name!='desire'").fetchall():
    other[coll] = {k: v for k, v in seeds_of(coll).items() if " " in k or k not in v.split("; ")}

# 3. retire: synthetic, rolled back
conn.execute("SAVEPOINT t2645")
try:
    cid, _ = ci._collection(conn, "desire")
    ci.make_group(conn, "TEST-2645", "desire", "test-2645-a", "test")
    ci.make_group(conn, "TEST-2645", "desire", "test-2645-b", "test")
    ci.place(conn, "TEST-2645", "desire", "test-2645-a", ["ambition"], None, "test", retire_emptied=False)
    r = ci.place(conn, "TEST-2645", "desire", "test-2645-b", ["ambition"], None, "test", retire_emptied=True)
    live = {x[0] for x in conn.execute("SELECT name FROM collection_subgroup WHERE collection_id=? AND deleted=0", (cid,))}
    check("emptied group retired", "test-2645-a" not in live, r)
    check("receiving group kept", "test-2645-b" in live, r)
    check("original ambition group retired too", "ambition" not in live, r)
    check("retire reported", r.get("groups_retired", 0) >= 2, r)
    gid = conn.execute("SELECT id FROM collection_subgroup WHERE collection_id=? AND deleted=0 AND name='test-2645-b'", (cid,)).fetchone()[0]
    conn.execute("INSERT INTO collection_layer_item (collection_id, step, item, subgroup_id, subject, state, run_id, created_by) VALUES (?, 'S1', 'word-sense', ?, 'test', 'open', 'TEST-2645', 'test')", (cid, gid))
    ci.make_group(conn, "TEST-2645", "desire", "test-2645-c", "test")
    r2 = ci.place(conn, "TEST-2645", "desire", "test-2645-c", ["ambition"], None, "test", retire_emptied=True)
    live = {x[0] for x in conn.execute("SELECT name FROM collection_subgroup WHERE collection_id=? AND deleted=0", (cid,))}
    check("empty group with ledger rows kept", "test-2645-b" in live and "test-2645-b" in r2.get("empty_kept_for_ledger", ""), r2)
    r3 = ci.place(conn, "TEST-2645", "desire", "test-2645-c", ["ambition"], None, "test", retire_emptied=False)
    check("GroupRecord path retires nothing", "groups_retired" not in r3, r3)
finally:
    conn.execute("ROLLBACK TO t2645")
    conn.execute("RELEASE t2645")
    conn.rollback()
check("rollback left desire as it was", conn.execute("SELECT count(*) FROM collection_subgroup WHERE deleted=0 AND name LIKE 'test-2645%'").fetchone()[0] == 0)

print(f"{n - len(fails)} of {n} checks passed")
for f in fails:
    print("FAIL", f)
print("\ndesire seeds of the surfaces with no pair:")
for k in sorted(s):
    if " " in k or k not in s[k].split("; "):
        print(f"  {k} -> {s[k]}")
print("\nother collections, the same:")
for coll, d in other.items():
    for k, v in sorted(d.items()):
        print(f"  {coll}: {k} -> {v}")
