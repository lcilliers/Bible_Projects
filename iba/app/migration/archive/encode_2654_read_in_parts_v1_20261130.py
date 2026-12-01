"""encode_2654_read_in_parts_v1_20261130.py -- escalation #2654 (researcher 2026-11-30, Developer Mode): "none of D1-D3 will work.  what is
the optimal processing unit? it seems that you have set it to 100000.  So when a sub group is opened, get the packages if it is > 100000 split
it in two, if it is > 200000 split it in 3 I know there are some that will have 2000 verses, so this is likely to be large and the same formula
will work for it." Enforces rule 139 (unit-sized-before-its-loop-and-read-in-parts) in the reads that build one package per unit.

  cfg_setting layer.read_types   senses, enrichment, elements, behaviours: package_max_chars 100000 (one processing unit; enrichment was
                                 110000, elements and behaviours 400000), and `parts`: the lists a package over it is divided by (`divide`),
                                 the lists and maps that go with the items that name them (`follow`, `follow_keys`); its use text
  cfg_setting layer.answer_items ReadSenses gains `extend`: a sense staged on an earlier part, continued from a later one
  cfg_setting layer.refusals     the five refusals the parts add, keyed PC-03, PC-05, PC-06
  cfg_method_rule PC-06          a package over its size is served in parts; only an item that cannot be divided is refused for size
  cfg_behaviour_rule 139         enforcement_status partially_enforced, enforced_by naming the code (the size report before S1 is not built)
  cfg_utility                    this migration's own row
Code: lib/readcommands.py (split_package, _serve), lib/readanswer.py (unit_packets, assemble_unit), handlers/collectionbuild.py.
Written through configmaint.apply_logged. Named snapshot before a live apply; after the live apply the file archives itself. Idempotent.
Usage: python iba/app/migration/encode_2654_read_in_parts_v1_20261130.py [--db PATH] [--dry-run] [--no-snapshot]
"""
import argparse
import json
import pathlib
import sys

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "iba" / "app").is_dir())
sys.path.insert(0, str(ROOT))
from iba.app.handlers.configmaint import apply_logged, archive_migration  # noqa: E402
from iba.app.lib.cfg import Cfg  # noqa: E402

DEFAULT_DB = ROOT / "iba" / "app" / "db" / "iba.db"
RUN_ID = "DEVMODE-2654-READINPARTS-20261130"
MODULE = "encode_2654_read_in_parts_v1_20261130"
UNIT = 100000
PARTS = {
    "senses": {"divide": ["readings", "occurrences_in_no_reading", "older"], "follow_keys": ["codes"]},
    "enrichment": {"divide": ["senses", "occurrences_in_no_sense", "older"], "follow_keys": ["codes"]},
    "elements": {"divide": ["to_take_up", "may_rest_on_besides", "older_inner_being", "earlier_readings"],
                 "follow": [["occurrences", "occurrence"], ["verses", "reference"]], "follow_keys": ["meaning_by_code"]},
    "behaviours": {"divide": ["to_take_up", "older_unsettled"]},
}
USE_HEAD_END = "read_max_seconds (a read that takes longer is refused and writes nothing)"
USE_TAIL = (
    " The elements read (step 3.1) is one package for the subgroup and the behaviours read (3.2) one for the collection; lexicon_chars is the "
    "meaning range shown for each code (the full lexicon is read at 1.2). One processing unit, package_max_chars 100000, for senses, enrichment, "
    "elements and behaviours (#2654, researcher 2026-11-30; rule 139): a package's size is what the reader reads in the packet, its instruction "
    "left out where the instruction is in the rules file of the read (layer.run_output rules_dir). A package of size s over the unit is served in "
    "n = ceil(s / 100000) parts, never refused for size alone: `parts.divide` names the lists whose items are divided, in their order and never "
    "cut, about one n-th of the whole to a part; `parts.follow` the lists that go with the items that name them ([list, field]: a verse with the "
    "occurrence that names it), and `parts.follow_keys` the maps cut to the keys the part names (the meaning of a code); a part still over the "
    "unit gives one part more, and only an item that cannot be divided is refused (PC-06). Each part is its own packet; CheckAnswer and the "
    "Record of any part take every part together and record the unit once (lib/readanswer.assemble_unit). Before #2654 the elements and "
    "behaviours limit was 400000 (raised from 160000 on 2026-11-26, #2538, in place of a split) and the enrichment limit 110000.")
EXTEND = {"in": "extends", "refers": {"field": "sense", "item": "sense"}, "optional": True, "required": ["sense"],
          "fields": {"sense": "int", "carries": "ints", "occurrences": "ids"},
          "note": "a sense staged on another part of a unit served in parts, continued from this part: sense= its answer id (AnswerList of its packet), "
                  "with the B1 observations of this part it also carries and any occurrences it also holds."}
PC06 = ("A read writes its packet within the time and size the configuration sets (cfg_setting layer.read_types: limits, package_max_chars, "
        "read_max_seconds). A read that takes longer is refused, nothing is written, and the limit is named. A package over its size is served in "
        "parts, each within the size, never refused for size alone (rule 139; layer.read_types parts); only an item that cannot be divided and is "
        "over the size with what it needs is refused, named, and nothing is written.")
B139_ENFORCED = ("lib/readcommands.py split_package and _serve: ReadSenses, ReadEnrichment, ReadElements and ReadBehaviours measure the package "
                 "when it is served and serve one over package_max_chars in n = ceil(size / package_max_chars) parts (cfg_setting layer.read_types "
                 "parts); lib/readanswer.py assemble_unit: CheckAnswer and the Record of any part take the unit whole, the checks of the whole "
                 "answer run on it. Not built: the size report of every read of the loop before S1 opens (LayerNext); until it is, Claude "
                 "records any refusal for size on the run escalation (#2654).")


FOUR = ["senses", "enrichment", "elements", "behaviours"]
REFUSALS = [      # the refusals the parts add, each keyed to its rule of the read contract (every refusal names its rule, #2637 X4)
    {"key": "PC-05", "match": "answer the parts the latest read printed", "reads": FOUR},
    {"key": "PC-03", "match": " of this unit (packets ", "reads": ["senses"]},
    {"key": "PC-03", "match": ", which is not a staged ", "reads": ["senses"]},
    {"key": "PC-06", "match": " characters with what it needs, more than ", "reads": FOUR},
    {"key": "PC-06", "match": " could not be divided within ", "reads": FOUR},
]


def plan(conn):
    ops = []
    rf = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.refusals'").fetchone()[0])
    have = {(e["key"], e["match"]) for e in rf["entries"]}
    add = [e for e in REFUSALS if (e["key"], e["match"]) not in have]
    if add:
        rf["entries"] += add
        ops.append(("cfg_setting", "update", {"key": "layer.refusals"}, {"value": json.dumps(rf, ensure_ascii=False)}))
    row = conn.execute("SELECT value, use FROM cfg_setting WHERE key='layer.read_types'").fetchone()
    rt = json.loads(row[0])
    new = json.loads(row[0])
    for k, spec in PARTS.items():
        new[k]["package_max_chars"] = UNIT
        new[k]["parts"] = spec
    use = row[1]
    if USE_HEAD_END not in use and "#2654" not in use:
        raise SystemExit("cfg_setting layer.read_types use text is not the one this migration was written against")
    new_use = use if "#2654" in use else use[:use.index(USE_HEAD_END) + len(USE_HEAD_END)] + "." + USE_TAIL
    if new != rt or new_use != use:
        ops.append(("cfg_setting", "update", {"key": "layer.read_types"}, {"value": json.dumps(new, ensure_ascii=False), "use": new_use}))
    ai = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.answer_items'").fetchone()[0])
    if ai["ReadSenses"].get("extend") != EXTEND:
        ai["ReadSenses"]["extend"] = EXTEND
        ops.append(("cfg_setting", "update", {"key": "layer.answer_items"}, {"value": json.dumps(ai, ensure_ascii=False)}))
    if conn.execute("SELECT rule_text FROM cfg_method_rule WHERE id=269").fetchone()[0] != PC06:
        ops.append(("cfg_method_rule", "update", {"id": 269}, {"rule_text": PC06}))
    b = conn.execute("SELECT enforcement_status, enforced_by FROM cfg_behaviour_rule WHERE id=139").fetchone()
    if b is None:
        raise SystemExit("cfg_behaviour_rule 139 is missing: apply encode_2655_sizing_rule_v1_20261130 first")
    if tuple(b) != ("partially_enforced", B139_ENFORCED):
        ops.append(("cfg_behaviour_rule", "update", {"id": 139}, {"enforcement_status": "partially_enforced", "enforced_by": B139_ENFORCED}))
    if not conn.execute("SELECT 1 FROM cfg_utility WHERE module=?", (MODULE,)).fetchone():
        ops.append(("cfg_utility", "insert", {}, {"module": MODULE, "file_path": f"iba/app/migration/{MODULE}.py",
                                                  "purpose": "migration of #2654: one processing unit of 100000 characters; a package over it is served in parts (rule 139)",
                                                  "inactive": 1, "config_exempt": 1, "config_exempt_reason": "a one-off migration; its values are the config it writes",
                                                  "crash_escalation_reviewed": 0, "crash_escalation_note": None}))
    return ops


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=str(DEFAULT_DB))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-snapshot", action="store_true")
    a = ap.parse_args()
    live = pathlib.Path(a.db).resolve() == DEFAULT_DB.resolve()
    conn = Cfg(pathlib.Path(a.db)).conn
    ops = plan(conn)
    if a.dry_run or not ops:
        print(("DRY RUN: " if a.dry_run else "already applied: ") + f"{len(ops)} write(s)")
        for t, op, where, set_ in ops:
            print(" ", t, op, where or {k: set_[k] for k in list(set_)[:3]})
        return 0
    if live and not a.no_snapshot:
        from iba.app.lib import dbsnapshot
        print(f"named rollback snapshot: {dbsnapshot.snapshot('pre-2654-readinparts-apply', named=True)}")
    try:
        conn.execute("SAVEPOINT rel")
        for t, op, where, set_ in ops:
            apply_logged(conn, RUN_ID, t, op, where, set_)
        conn.execute("RELEASE rel")
        conn.commit()
    except Exception:
        conn.execute("ROLLBACK TO rel")
        conn.execute("RELEASE rel")
        raise
    print(f"applied (run {RUN_ID}): {len(ops)} write(s)")
    if live:
        new = archive_migration(conn, RUN_ID, __file__)
        conn.commit()
        print(f"archived: {new}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
