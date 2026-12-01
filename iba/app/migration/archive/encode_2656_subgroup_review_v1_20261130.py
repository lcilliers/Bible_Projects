"""encode_2656_subgroup_review_v1_20261130.py -- escalation #2656 (design outputs/escalation/2656-subgroup-makeup-and-review-design-v2-20261130.md;
researcher 2026-11-30, #2656 v8, verbatim: "I approve with this, but with the retention of the volume check in a sub group, and where the subgroup is
still to large, that it can be split into packets.  there is no need to consolidate the packets in the verse reading phase, it can be pulled together in
the inner being meaning phase."). D1(a), D2(a), D3(a).

  cfg_setting group.screen        new: share_cut 0.05, verses_shown 3, gloss_chars 160, phrase_window 2
  cfg_setting group.review        new: max_occurrences 120, max_codes 25
  cfg_setting layer.read_types    new read `review` (ReadReview); grouping, words and behaviours name what they now show (codes and makeup; phrases;
                                  shared codes)
  cfg_setting layer.answer_items  ReadReview: screen, decision, split
  cfg_setting layer.refusals      lib/subgroupreview scanned; the review read in reads_order and site_reads; its 16 refusals keyed
  cfg_method_rule                 GP-05 new; GP-02 and GP-03 reworded for an excluded pair (D1)
  cfg_enum                        collection_subgroup_surface.state excluded; surface_event.action screen_exclude, screen_keep, subgroup_review
  cfg_step, cfg_write_grant       collection.read_review, collection.record_review
  cfg_behaviour_rule 139          its sizing before S1 is the review (GP-05); mechanically_enforced
  cfg_utility                     lib/subgroupreview.py, and this migration's own row
Written through configmaint.apply_logged. Named snapshot before a live apply; after the live apply the file archives itself. Idempotent.
Usage: python iba/app/migration/encode_2656_subgroup_review_v1_20261130.py [--db PATH] [--dry-run] [--no-snapshot]
"""
import argparse
import json
import pathlib
import sys

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "iba" / "app").is_dir())
sys.path.insert(0, str(ROOT))
from iba.app.handlers.configmaint import apply_logged, archive_migration  # noqa: E402
from iba.app.lib import refusalrules  # noqa: E402
from iba.app.lib.cfg import Cfg  # noqa: E402

DEFAULT_DB = ROOT / "iba" / "app" / "db" / "iba.db"
RUN_ID = "DEVMODE-2656-SUBGROUPREVIEW-20261130"
MODULE = "encode_2656_subgroup_review_v1_20261130"
SRC = "escalation #2656, design v2 (outputs/escalation/2656-subgroup-makeup-and-review-design-v2-20261130.md), approved by the researcher 2026-11-30 (#2656 v8)"
SETTINGS = [
    ("group.screen", {"share_cut": 0.05, "verses_shown": 3, "gloss_chars": 160, "phrase_window": 2},
     "#2656 G2, G4: the screen of a subgroup's pairs (a surface with one of its codes). share_cut: a pair is listed for a judgement (keep or exclude) when "
     "the ESV renders its code by a word of the collection in less than this share of the code's occurrences in the Bible (measured 2026-11-30 over 44 "
     "subgroups: at 0.05 it lists 278 of 1,446 occurrences, among them the future auxiliary will on and, to be, which; and H0559 to say in thought, which "
     "is kept: the share is a pointer, not a verdict). verses_shown: the verses of a pair shown in the review package. gloss_chars: the length of a "
     "code's short gloss. phrase_window: the words on each side of a surface that make two occurrences of one word the same phrase at S1."),
    ("group.review", {"max_occurrences": 120, "max_codes": 25},
     "#2656 G3, GP-05: a subgroup with more occurrences or more codes than these, counted without its excluded pairs, is reviewed before its S1 opens: "
     "split along its own differences or kept with its reason. 120 is about half the 1.1 unit (120 x 430 characters a reading, desire 2026-11-30); "
     "25: the subgroups over it on 2026-11-30 are will (69), thinking and thought (66), weighing and taking account of (44) and desire (43), every "
     "other has 21 or fewer."),
]
REVIEW = {
    "step": "review", "command": "ReadReview", "items": [], "package_max_chars": 100000,
    "what": ("The review of one subgroup before its S1 opens (#2656, GP-05): its size and makeup, the screen pairs to judge, and for a subgroup over "
             "cfg_setting group.review the decision to keep it or split it along its own differences. Nothing is consolidated: a code under several "
             "surfaces or subgroups stays apart; the subgroups are read together for their collective meaning at 3.2."),
    "read": ["Read `unit` (why the subgroup is reviewed), `surfaces` (each with its codes and counts) and `codes` (each code's gloss, its count here, its "
             "rendering share and the other subgroups that hold it).",
             "Each `screen` pair is a surface with a code the ESV seldom renders by a word of the collection; read its verses. Exclude it only where the "
             "surface is not the collection's word at all (the future auxiliary will aligned to and); where the code carries any sense of the collection "
             "in its verses, keep it. Where in doubt, keep.",
             "Over the review size, look for the natural split: the differences within the subgroup (a noun of one kind of meaning, a verb form of "
             "another; a sense one code carries and another does not) that let each part be judged on its own."],
    "write": ["Answer every `screen` pair: `answer` keep or exclude, with its `reason` in words.",
              "Over the review size, before the loop has started: `decision` keep (with the reason why it is one meaning however large) or split, and "
              "for split each new subgroup in `splits`: `name` (a new name, never an existing subgroup), `definition` (the meaning its surfaces share) "
              "and `surfaces` (surfaces of this subgroup, each in one split). The surfaces not named stay in this subgroup.",
              "Then: stage each item with Collection-Build.ps1 -Action Answer -Packet <packet> -Item <item> -Set 'field=value',...; -Action "
              "CheckAnswer -Packet <packet>; then -Action RecordReview -Packet <packet>."],
    "rules": ["GP-01", "GP-03", "GP-04", "GP-05"],
}
READ_ADD = {
    "grouping": ("read", "Each row also gives the surface's `codes` in the collection (count, short gloss, rendering share), and `makeup` what each current "
                         "subgroup holds (#2656 G1). They are evidence of size and makeup: the surface is still placed whole, and renderings are never "
                         "merged to reduce volume."),
    "words": ("read", "Occurrences of a word in the same phrase sit together, each after the first marked `same_phrase_as` (#2656 G4): one reading may "
                      "hold them, and every verse is still read."),
    "behaviours": ("read", "`shared` lists each code rendered under more than one subgroup, with its subgroups, surfaces and counts and the findings to "
                           "take up that rest on it (#2656 G5): what the renderings differentiate is read together here for the collective meaning."),
}
ITEMS = {
    "screen": {"in": "screen", "match": "pair", "required": ["pair", "answer", "reason"], "fields": {"pair": "str", "answer": "str", "reason": "text"},
               "note": "one screen pair (surface|code): answer keep or exclude, with its reason."},
    "decision": {"in": ".", "required": ["decision", "reason"], "fields": {"decision": "str", "reason": "text"},
                 "note": "over the review size: decision keep or split, with its reason (GP-05)."},
    "split": {"in": "splits", "match": "name", "add": True, "optional": True, "required": ["name", "definition", "surfaces"],
              "fields": {"name": "str", "definition": "text", "surfaces": "strs"},
              "note": "one new subgroup of a split: its name (new), definition and surfaces (of this subgroup)."},
}
REFUSALS = [
    {"key": "GP-05", "match": "cannot be opened: it is reviewed first"},
    {"key": "PC-05", "match": "is reviewed already: run LayerNext"},
    {"key": "PC-03", "match": "is not a screen pair of the subgroup"},
    {"key": "PC-04", "match": ": the answer is keep or exclude, not "},
    {"key": "PC-02", "match": ": the reason says in words why ("},
    {"key": "PC-02", "match": " screen pair(s) not answered: "},
    {"key": "GP-05", "match": "is over the review size (cfg_setting group.review): the decision is keep or split"},
    {"key": "PC-02", "match": ": its reason says in words why ("},
    {"key": "GP-05", "match": "has started: a subgroup is split only before its S1 opens"},
    {"key": "GP-05", "match": "a split is the review of a subgroup over the review size"},
    {"key": "GP-05", "match": "splits are given only with the decision split"},
    {"key": "GP-05", "match": "the decision split names at least one new subgroup"},
    {"key": "GP-05", "match": "a review never moves a surface into an existing subgroup and never joins"},
    {"key": "PC-02", "match": ": names no surface"},
    {"key": "PC-03", "match": " is not a surface of the subgroup "},
    {"key": "PC-02", "match": " is placed twice"},
]
GP05 = {"step": "collection.record_review", "rule_key": "GP-05 a-large-subgroup-is-reviewed-before-S1", "ordinal": 4, "active": 1,
        "rule_text": ("Before a subgroup's S1 opens, its size and makeup are measured (lib/subgroupreview.py). A subgroup with a screen pair to judge, or "
                      "with more occurrences or codes than cfg_setting group.review, is reviewed first (ReadReview). Each screen pair is kept or "
                      "excluded with its reason; a pair is excluded only where the surface is not the collection's word at all, and kept where its "
                      "code carries any sense of the collection, or where in doubt. A subgroup over the size is split along the differences within "
                      "it into new subgroups, each judged on its own, or kept with the reason it is one meaning. A review never moves a surface into "
                      "an existing subgroup and never joins subgroups; nothing is consolidated to reduce volume. A code rendered under several "
                      "surfaces or subgroups stays apart: the subgroups are read together for their collective meaning at 3.2."),
        "source_doc": (SRC + '; researcher, #2656 v6, verbatim: "having three surfaces for a single strong is significant, and consolidating it for '
                       'the sake of reducing volume is not the right strategy"'),
        "enforced_by": "lib/subgroupreview.py, lib/readcommands.py read_review and record_review, the S1 gate of lib/layerreading.open_step, lib/layerloop.next_action"}
GP02_OLD = "a surface placed whole in one subgroup (never by Strong's code), a surface set aside with its reason."
GP02_NEW = ("a surface placed whole in one subgroup (never split by Strong's code into meanings), a surface set aside with its reason. A pair of a "
            "surface and a code on which the surface is not the collection's word at all is excluded by the review of its subgroup (GP-05, #2656), "
            "beside the surface's whole row.")
GP03_OLD = "A surface whose codes carry different meanings is NOT split and NOT set aside: it stays whole in one subgroup and its codes are its hidden meanings, recorded in stage 1 and step 1.2."
GP03_NEW = ("A surface whose codes carry different meanings is NOT split and NOT set aside: it stays whole in one subgroup and its codes are its hidden "
            "meanings, recorded in stage 1 and step 1.2. Only a code on which the surface is not the collection's word at all (the ESV future "
            "auxiliary will aligned to and) is excluded, as a pair, by the review (GP-05, #2656); where in doubt it is kept.")
ENUMS = [("collection_subgroup_surface.state", "excluded"), ("surface_event.action", "screen_exclude"), ("surface_event.action", "screen_keep"),
         ("surface_event.action", "subgroup_review")]
STEPS = [("collection.read_review", "iba.app.handlers.collectionbuild:read_review", "utility",
          "the review package of one subgroup before its S1 opens (-Collection, -Subgroup): its size and makeup, the screen pairs to keep or exclude, and "
          "over cfg_setting group.review the decision to keep it or split it -- see lib/readcommands.py read_review, lib/subgroupreview.py (escalation #2656)",
          ["read_packet", "read_failure"]),
         ("collection.record_review", "iba.app.handlers.collectionbuild:record_review", "operations",
          "check the ReadReview answer staged on the packet whole and write it: pairs kept or excluded, the subgroup kept or split into new subgroups, "
          "the review marked; -Check previews -- see lib/readcommands.py record_review (escalation #2656)",
          ["collection_subgroup_surface", "collection_subgroup", "surface_event", "collection_layer_item", "ib_node", "ib_observation",
           "ib_observation_change", "read_answer", "read_packet", "read_failure"])]
B139_OLD = ("Before a subgroup's loop opens at S1, the package sizes every read of that loop (S1, 1.1, 1.2, 2.1, the evidence validation, 3.1) against "
            "its limit in cfg_setting layer.read_types: from the data each read draws on that exist before S1 (occurrences, verses, lexicon, older "
            "observations), with a stated allowance for the observations the earlier steps will add, and LayerNext reports the sizes and which reads "
            "will be served in parts. Each read measures its package again when it is served.")
B139_NEW = ("Before a subgroup's loop opens at S1, its size and makeup are measured, and a subgroup over cfg_setting group.review, or with a screen "
            "pair to judge, is reviewed (GP-05): split along its own differences or kept with its reason; LayerNext names the review. Each read "
            "measures its package when it is served.")
B139_BY = ("lib/subgroupreview.py with ReadReview and RecordReview, the S1 gate of lib/layerreading.open_step and lib/layerloop.next_action (the "
           "review before S1, #2656); lib/readcommands.py split_package and _serve with lib/readanswer.py assemble_unit (the read in parts, #2654)")


def plan(conn):
    ops = []
    for key, value, use in SETTINGS:
        r = conn.execute("SELECT value FROM cfg_setting WHERE key=?", (key,)).fetchone()
        if r is None:
            ops.append(("cfg_setting", "insert", {}, {"key": key, "value": json.dumps(value), "use": use, "module": "layer", "inactive": 0}))
        elif json.loads(r[0]) != value:
            ops.append(("cfg_setting", "update", {"key": key}, {"value": json.dumps(value), "use": use}))
    types = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.read_types'").fetchone()[0])
    new = json.loads(json.dumps(types))
    new["review"] = REVIEW
    for read, (field, line) in READ_ADD.items():
        if line not in new[read].get(field, []):
            new[read][field] = list(new[read].get(field, [])) + [line]
    if new != types:
        ops.append(("cfg_setting", "update", {"key": "layer.read_types"}, {"value": json.dumps(new, ensure_ascii=False)}))
    ai = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.answer_items'").fetchone()[0])
    if ai.get("ReadReview") != ITEMS:
        ai["ReadReview"] = ITEMS
        ops.append(("cfg_setting", "update", {"key": "layer.answer_items"}, {"value": json.dumps(ai, ensure_ascii=False)}))
    if not conn.execute("SELECT 1 FROM cfg_method_rule WHERE rule_key=?", (GP05["rule_key"],)).fetchone():
        ops.append(("cfg_method_rule", "insert", {}, dict(GP05)))
    for rid, old, newt in ((244, GP02_OLD, GP02_NEW), (245, GP03_OLD, GP03_NEW)):
        t = conn.execute("SELECT rule_text FROM cfg_method_rule WHERE id=?", (rid,)).fetchone()[0]
        if old in t and newt not in t:
            ops.append(("cfg_method_rule", "update", {"id": rid}, {"rule_text": t.replace(old, newt)}))
    for name, value in ENUMS:
        if not conn.execute("SELECT 1 FROM cfg_enum WHERE name=? AND value=?", (name, value)).fetchone():
            top = conn.execute("SELECT coalesce(max(ordinal), -1) FROM cfg_enum WHERE name=?", (name,)).fetchone()[0]
            ops.append(("cfg_enum", "insert", {}, {"name": name, "value": value, "ordinal": top + 1 + sum(1 for o in ops if o[0] == "cfg_enum" and o[3]["name"] == name), "inactive": 0}))
    top = conn.execute("SELECT coalesce(max(ordinal), 0) FROM cfg_step WHERE work_package='collection-build'").fetchone()[0]
    for step, handler, kind, does, grants in STEPS:
        if not conn.execute("SELECT 1 FROM cfg_step WHERE step=?", (step,)).fetchone():
            top += 1
            ops.append(("cfg_step", "insert", {}, {"work_package": "collection-build", "ordinal": top, "step": step, "handler": handler, "scope": "none",
                                                  "does": does, "inactive": 0, "kind": kind}))
        for t in grants:
            if not conn.execute("SELECT 1 FROM cfg_write_grant WHERE writer=? AND table_name=? AND database='iba'", (step, t)).fetchone():
                ops.append(("cfg_write_grant", "insert", {}, {"writer": step, "table_name": t, "database": "iba", "inactive": 0}))
    b = conn.execute("SELECT rule_text, enforcement_status, enforced_by FROM cfg_behaviour_rule WHERE id=139").fetchone()
    if B139_OLD in b[0] or b[1] != "mechanically_enforced" or b[2] != B139_BY:
        ops.append(("cfg_behaviour_rule", "update", {"id": 139}, {"rule_text": b[0].replace(B139_OLD, B139_NEW), "enforcement_status": "mechanically_enforced",
                                                                  "enforced_by": B139_BY}))
    reg = refusalrules.load(conn)
    reg2 = json.loads(json.dumps(reg))
    reg2["scan"]["modules"] = sorted(set(reg2["scan"]["modules"]) | {"lib/subgroupreview"})
    reg2["site_reads"].update({"readcommands.read_review": ["review"], "readcommands.record_review": ["review"], "subgroupreview": ["review"],
                               "layerreading.open_step": sorted(set(reg2["site_reads"].get("layerreading.open_step", reg2["site_reads"].get("layerreading", []))) | {"review"})})
    if "review" not in reg2["reads_order"]:
        reg2["reads_order"].insert(reg2["reads_order"].index("grouping") + 1, "review")
    have = {(e["key"], e["match"]) for e in reg2["entries"]}
    reg2["entries"] += [dict(e) for e in REFUSALS if (e["key"], e["match"]) not in have]
    built, unkeyed, dead, _ = refusalrules.build(ROOT, reg2)
    if unkeyed or dead:
        raise SystemExit("the refusal registry would not be whole: unkeyed " + "; ".join(u["template"][:80] for u in unkeyed) + " | dead " + "; ".join(d["match"] for d in dead))
    if built != reg:
        ops.append(("cfg_setting", "update", {"key": refusalrules.SETTING}, {"value": json.dumps(built, ensure_ascii=False)}))
    for module, path, purpose, exempt_reason in (
            ("subgroupreview", "iba/app/lib/subgroupreview.py", "#2656: the makeup of a collection's subgroups, the screen of pairs that are not the collection's word, "
             "and the review of a subgroup before its S1 (GP-05)", "the cut, the verses shown, the gloss length, the phrase window and the review sizes are "
             "cfg_setting group.screen and group.review; the code holds no tunable value"),
            (MODULE, f"iba/app/migration/{MODULE}.py", "migration of #2656: the review of a subgroup before S1 (GP-05), the screen, the makeup",
             "a one-off migration; its values are the config it writes")):
        if not conn.execute("SELECT 1 FROM cfg_utility WHERE module=?", (module,)).fetchone():
            ops.append(("cfg_utility", "insert", {}, {"module": module, "file_path": path, "purpose": purpose, "inactive": 1 if module == MODULE else 0,
                                                      "config_exempt": 1, "config_exempt_reason": exempt_reason, "crash_escalation_reviewed": 0,
                                                      "crash_escalation_note": None}))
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
        print(f"named rollback snapshot: {dbsnapshot.snapshot('pre-2656-subgroupreview-apply', named=True)}")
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
