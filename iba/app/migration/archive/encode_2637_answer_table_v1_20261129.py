"""encode_2637_answer_table_v1_20261129.py -- escalation #2637, design v2 (outputs/escalation/2637-close-the-helper-gaps-v2-20261129.md).

The answers of the analytic reading package are written to the database through one command, item by item; the run audit reads the session
transcript.
  F1  cfg_table / cfg_column / cfg_index / cfg_enum  read_packet and read_answer; cfg_setting layer.answer_items (the items of each read's
      answer, where each goes and the fields it takes); cfg_step collection.answer and collection.answer_list with their routing and grants;
      every read and record step may write read_packet and read_answer; cfg_utility readanswer
  F2  cfg_setting layer.read_types: each read's `Then:` line names the Answer, AnswerList, CheckAnswer and Record commands with -Packet
  F4  cfg_setting layer.cycle: the transcript folder, the shell commands and tools a run may use; cfg_behaviour_rule 138 names the check
  F5  cfg_setting layer.read_types limits.max_repeated_text; B:127 keys the refusal of a repeated text
  the refusal registry (layer.refusals) scans lib/readanswer and the new handlers, each refusal keyed
Through configmaint.apply_logged; named snapshot before a live apply; the tables are built from config after. Idempotent.
Usage: python iba/app/migration/encode_2637_answer_table_v1_20261129.py [--db PATH] [--dry-run] [--no-snapshot]
"""
import argparse
import json
import pathlib
import re
import sys

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "iba" / "app").is_dir())
sys.path.insert(0, str(ROOT))
from iba.app.handlers.configmaint import apply_logged, archive_migration  # noqa: E402
from iba.app.lib import refusalrules  # noqa: E402
from iba.app.lib.cfg import Cfg  # noqa: E402

DEFAULT_DB = ROOT / "iba" / "app" / "db" / "iba.db"
RUN_ID = "DEVMODE-2637-ANSWERTABLE-20261129"
MODULE = "encode_2637_answer_table_v1_20261129"
SRC = "escalation #2637, design v2 F1 (outputs/escalation/2637-close-the-helper-gaps-v2-20261129.md)"
BY_P = "iba/app/lib/readanswer.py record_packet (every read command, through readcommands._write)"
BY_A = "iba/app/lib/readanswer.py stage (Collection-Build.ps1 -Action Answer); done (the Record of the packet)"
NOW = "(strftime('%Y-%m-%dT%H:%M:%SZ','now'))"
TABLES = {
    "read_packet": ("one row per package a read command served",
                    "#2637 design v2 F1: what a read command served the reader -- the command, the unit (collection, subgroup, scope), the whole package "
                    "(the data and the answer form, JSON) and the paths of its readable view. The Answer, AnswerList, CheckAnswer and Record commands read "
                    "it by its id; no package file is written. A new read of the same unit supersedes the open packet.",
                    [("id", "INTEGER", 1, 1, None, "surrogate PK; the packet number the read prints", None),
                     ("command", "TEXT", 0, 1, None, "the read command (ReadWords ... ReadBehaviours, GroupPull)", None),
                     ("collection", "TEXT", 0, 1, None, "the collection read", None),
                     ("subgroup", "TEXT", 0, 0, None, "the subgroup read; NULL for a collection-level read (grouping, 3.2)", None),
                     ("scope", "TEXT", 0, 1, "''", "within the unit: a structure batch's item (pairing, qualifier, ...); empty for every other read", None),
                     ("package", "TEXT", 0, 1, None, "the whole package as served, JSON: instruction, data, answer form", None),
                     ("views", "TEXT", 0, 0, None, "JSON list of the paths of its readable view (moved to archive/ when the packet is recorded)", None),
                     ("state", "TEXT", 0, 1, "'open'", "open (being answered), recorded (its Record wrote it), superseded (a new read of the unit)", "enum.read_packet_state"),
                     ("run_id", "TEXT", 0, 0, None, "the run of the read that served it", None),
                     ("created_at", "TEXT", 0, 1, NOW, "when it was served (ISO-8601 UTC)", None),
                     ("recorded_at", "TEXT", 0, 0, None, "when its Record wrote it", None),
                     ("recorded_run_id", "TEXT", 0, 0, None, "the run of the Record that wrote it", None)],
                    [("ix_read_packet_unit", "collection,subgroup,command,state")], BY_P),
    "read_answer": ("one row per answer item staged on a packet",
                    "#2637 design v2 F1: one answer item of a read (a reading, sense, enrichment, finding, older-observation answer, verdict, repair, "
                    "element, behaviour, group, placement), staged by Collection-Build.ps1 -Action Answer after the checks the item can have on its own; "
                    "the item kinds and their fields are cfg_setting layer.answer_items. The Record of the packet assembles the answer from the staged "
                    "rows and marks them recorded. A replaced item is kept (superseded, superseded_by). The common fields are columns for reading and "
                    "counting; every field is in `fields`.",
                    [("id", "INTEGER", 1, 1, None, "surrogate PK; the answer number the Answer command prints", None),
                     ("packet_id", "INTEGER", 0, 1, None, "the packet it answers", "fk.read_packet.id"),
                     ("item", "TEXT", 0, 1, None, "the item kind (cfg_setting layer.answer_items of the packet's command)", None),
                     ("parent", "TEXT", 0, 0, None, "where it sits in the answer form: a ledger row, an observation or a finding key; NULL at the top", None),
                     ("seq", "INTEGER", 0, 1, None, "its order in the packet", None),
                     ("fields", "TEXT", 0, 1, None, "every field of the item as given, JSON", None),
                     ("text", "TEXT", 0, 0, None, "its main text (obs_text, text, new_text, definition)", None),
                     ("reason", "TEXT", 0, 0, None, "its reason (reason, why)", None),
                     ("observation", "INTEGER", 0, 0, None, "the observation it answers, where it answers one", None),
                     ("basis", "TEXT", 0, 0, None, "stated or read, where given", None),
                     ("grounds", "TEXT", 0, 0, None, "what in the verse shows it, where given", None),
                     ("kind", "TEXT", 0, 0, None, "the observation kind, where given", None),
                     ("action", "TEXT", 0, 0, None, "the action, where given (keep, restate, merge, ...; a validation action)", None),
                     ("verdict", "TEXT", 0, 0, None, "true or repair, where given (evidence validation)", None),
                     ("nature", "TEXT", 0, 0, None, "evidence or inner_being, where given", None),
                     ("occurrences", "TEXT", 0, 0, None, "the occurrences it names, comma-separated, or all", None),
                     ("state", "TEXT", 0, 1, "'staged'", "staged, superseded (replaced), withdrawn, recorded (its packet's Record wrote it)", "enum.read_answer_state"),
                     ("superseded_by", "INTEGER", 0, 0, None, "the item that replaced it", "fk.read_answer.id"),
                     ("run_id", "TEXT", 0, 0, None, "the run of the Answer command", None),
                     ("created_at", "TEXT", 0, 1, NOW, "when it was staged (ISO-8601 UTC)", None)],
                    [("ix_read_answer_packet", "packet_id,state,item")], BY_A),
}
ENUMS = {"read_packet_state": ["open", "recorded", "superseded"], "read_answer_state": ["staged", "superseded", "withdrawn", "recorded"]}

OLDER = {"observation": "int", "action": "str", "nature": "str", "reason": "text", "new_text": "text", "checked": "text", "into": "int", "carriers": "strs",
         "mapping": "text", "to": "str", "collection": "str", "finding": "text", "uncarried": "map"}
OLDER_NOTE = "the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes."
FINDING = {"key": "str", "kind": "str", "text": "text", "basis": "str", "parts": "map", "rests_on": "ints", "role": "str", "roles": "map"}
ITEMS = {
    "GroupPull": {
        "group": {"in": "groups", "match": "name", "add": True, "required": ["name", "definition"], "fields": {"name": "str", "definition": "text"},
                  "note": "one subgroup of the collection: its name and its definition (the meaning its surfaces share)."},
        "placement": {"in": "rows", "match": "surface", "into": "fill", "required": ["surface", "group"],
                      "fields": {"surface": "str", "group": "str", "certainty": "str", "uncertain": "text", "reason": "text"},
                      "note": "one surface placed whole in a group (or group=set_aside with its reason)."}},
    "ReadWords": {
        "reading": {"in": "rows.readings", "parent": "ledger_id", "required": ["obs_text", "basis", "grounds", "occurrences"],
                    "fields": {"kind": "str", "obs_text": "text", "basis": "str", "grounds": "text", "occurrences": "ids"},
                    "note": "one way the word is used, with the occurrences used that way."},
        "older": {"in": "rows.older", "parent": "ledger_id", "match": "observation", "required": ["observation", "action"], "fields": OLDER, "note": OLDER_NOTE}},
    "ReadSenses": {
        "sense": {"in": "senses", "required": ["obs_text", "basis", "grounds"],
                  "fields": {"kind": "str", "obs_text": "text", "basis": "str", "grounds": "text", "carries": "ints", "occurrences": "ids"},
                  "note": "one sense of the subgroup, with the B1 observations it carries."},
        "older": {"in": "older", "match": "observation", "required": ["observation", "action"], "fields": OLDER, "note": OLDER_NOTE}},
    "ReadEnrichment": {
        "enrichment": {"in": "enrichments", "match": "sense", "required": ["sense", "obs_text", "basis", "grounds"],
                       "fields": {"sense": "str", "kind": "str", "obs_text": "text", "basis": "str", "grounds": "text", "occurrences": "ids"},
                       "note": "the enrichment of one 1.1 sense, named by its sense."},
        "older": {"in": "older", "match": "observation", "required": ["observation", "action"], "fields": OLDER, "note": OLDER_NOTE}},
    "ReadStructure": {
        "row": {"in": "rows", "match": "ledger_id", "required": ["ledger_id", "disposition"], "fields": {"ledger_id": "int", "disposition": "str", "reason": "text"},
                "note": "the disposition of one row: observed (with its findings), or none with its reason where the row allows none."},
        "finding": {"in": "rows.findings", "parent": "ledger_id", "optional": True, "required": ["obs_text", "basis", "grounds", "occurrences"],
                    "fields": {"kind": "str", "obs_text": "text", "basis": "str", "grounds": "text", "occurrences": "ids"},
                    "note": "one finding of a row that is observed."},
        "older": {"in": "rows.older", "parent": "ledger_id", "match": "observation", "required": ["observation", "action"], "fields": OLDER, "note": OLDER_NOTE}},
    "ReadSweep": {
        "older": {"in": "older", "match": "observation", "required": ["observation", "action", "reason"],
                  "fields": {"observation": "int", "action": "str", "nature": "str", "reason": "text", "collection": "str", "finding": "text"},
                  "note": "one older observation judged by its content: keep (with nature), delete_neither, or defer (with collection, nature, finding)."}},
    "ReadEvidence": {
        "verdict": {"in": "observations", "match": "observation", "required": ["observation", "verdict", "why"],
                    "fields": {"observation": "int", "verdict": "str", "why": "text"},
                    "note": "one observation read for truth: true with why, or repair with why and its actions."},
        "action": {"in": "observations.actions", "parent": "observation", "optional": True, "fields": "validation_actions",
                   "note": "one validation action of a repair, under the observation it repairs."},
        "repair": {"in": "repairs", "optional": True, "fields": "validation_actions",
                   "note": "a repair the code checks ask for on an observation outside the package."}},
    "ReadElements": {
        "finding": {"in": "findings", "match": "key", "add": True, "required": ["key", "kind", "text", "basis", "rests_on"], "fields": FINDING,
                    "note": "one element finding: key, kind, text, basis, parts.<part>=value, rests_on (observation ids), role, roles.<occurrence>=role."},
        "read_back": {"in": "findings.read_back", "parent": "key", "optional": True, "required": ["verse", "why"], "fields": {"verse": "str", "why": "text"},
                      "note": "a verse read back for a finding, where an occurrence lies outside the observations it rests on."},
        "not_used": {"in": "not_used", "dict": True, "key_field": "observation", "value_field": "reason", "required": ["observation", "reason"],
                     "fields": {"observation": "int", "reason": "text"}, "note": "a stage 3 observation no element rests on, with why."},
        "older": {"in": "older", "match": "observation", "required": ["observation", "action"], "fields": OLDER, "note": OLDER_NOTE},
        "existing": {"in": "existing", "match": "observation", "required": ["observation", "action"],
                     "fields": {"observation": "int", "action": "str", "reason": "text", "into": "int", "set": "map"},
                     "note": "an earlier reading: accept, modify (set.<field>=value), delete, merge (into) or leave, with its reason."}},
    "ReadBehaviours": {
        "header": {"in": ".", "required": ["disposition"], "fields": {"disposition": "str", "reason": "text"},
                   "note": "the disposition of the collection's 3.2 row: observed, or none with its reason."},
        "finding": {"in": "findings", "match": "key", "add": True, "required": ["key", "kind", "text", "basis", "rests_on"], "fields": FINDING,
                    "note": "one behaviour: a finding of parts.item=flag, parts.flag_type=discovery, gathering its elements (rests_on)."},
        "read_back": {"in": "findings.read_back", "parent": "key", "optional": True, "required": ["verse", "why"], "fields": {"verse": "str", "why": "text"},
                      "note": "a verse read back for a behaviour."},
        "not_gathered": {"in": "not_gathered", "dict": True, "key_field": "observation", "value_field": "reason", "required": ["observation", "reason"],
                         "fields": {"observation": "int", "reason": "text"}, "note": "an element observation no behaviour gathers, with why."},
        "older": {"in": "older", "match": "observation", "required": ["observation", "action"], "fields": OLDER, "note": OLDER_NOTE},
        "existing": {"in": "existing", "match": "observation", "optional": True, "required": ["observation", "action"],
                     "fields": {"observation": "int", "action": "str", "reason": "text", "into": "int", "set": "map"}, "note": "an earlier reading answered."}},
}
READ_STEPS = ["collection.read_words", "collection.read_senses", "collection.read_enrichment", "collection.read_structure", "collection.read_sweep",
              "collection.read_evidence", "collection.read_elements", "collection.read_behaviours", "collection.group_pull"]
LOGGED_NEW = ["collection.group_pull", "collection.group_record", "collection.answer"]
RECORD_STEPS = ["collection.record_words", "collection.record_senses", "collection.record_enrichment", "collection.record_structure", "collection.record_sweep",
                "collection.record_evidence", "collection.record_elements", "collection.record_behaviours", "collection.group_record", "collection.check_answer"]
NEW_STEPS = {
    "collection.answer": ("answer", "stage one answer item of a read packet in read_answer after the checks the item can have on its own; -AnswerId replaces, "
                          "-Withdraw withdraws -- see handlers/collectionbuild.py answer, lib/readanswer.py (escalation #2637 design v2 F1)", ["read_answer", "read_failure"]),
    "collection.answer_list": ("answer_list", "list the items staged on a read packet and what it still asks for, by parent; read-only -- see handlers/collectionbuild.py "
                               "answer_list (escalation #2637 design v2 F1)", []),
}
MESSAGE = ("refused, nothing written -- the reason follows (a usage outcome kept in read_failure for learning, not recorded as an escalation; #2637)")
RECORD_OF = {"words": "RecordWords", "senses": "RecordSenses", "enrichment": "RecordEnrichment", "structure": "RecordStructure", "sweep": "RecordSweep",
             "evidence": "RecordEvidence", "elements": "RecordElements", "behaviours": "RecordBehaviours", "grouping": "GroupRecord"}
THEN = ("Then: stage each answer item with Collection-Build.ps1 -Action Answer -Packet <packet> -Item <item> [-Parent <id>] -Set 'field=value',... "
        "(the items and their fields are listed at the end of the view; nothing is written by hand, and a text with ' doubles it: ''); "
        "-Action AnswerList -Packet <packet> shows what is still unanswered; -Action CheckAnswer -Packet <packet> lists every problem at once, each with "
        "its rule, nothing written; then -Action {rec} -Packet <packet>. The record refuses the whole answer on any fault and lists every fault.")
CYCLE_ADD = {
    "transcript_dir": "~/.claude/projects/C--Bible-study-projects",
    "allowed_shell": [r"(?:\.[\\/])?iba[\\/]app[\\/]ps[\\/](?:Collection-Build|Escalation)\.ps1"
                      r"(?:\s+-[A-Za-z]+(?:\s+(?:'(?:[^']|'')*'|[^\s'\";|&$`(){}]+)(?:\s*,\s*(?:'(?:[^']|'')*'|[^\s'\";|&$`(){},]+))*)?)*\s*"],
    "allowed_tools": ["mcp__ccd_*"],
}
B138_OLD = "In the run Claude reads only the input packet the read command writes, writes only the output packet in the form that input packet prescribes, and runs only the package commands"
B138_NEW = ("In the run Claude reads only the view of the input packet the read command writes, writes its answer only item by item through Collection-Build.ps1 "
            "-Action Answer in the form that packet prescribes, and runs only the package commands")
B138_ADD = (" The audit reads the Claude Code session transcripts of the window (Collection-Build.ps1 -Action Cycle -Since, cfg_setting layer.cycle): any tool call "
            "that is not a package command with literal parameters or a Read of a packet's view fails the run, named with its time and command.")
NEW_ENTRIES = [     # every refusal site of the new code keyed (from the dry run on a copy); put before the older entries, so they win on their own text
    {"key": "B:127", "match": "(each item is read and said in its own words)"},
    {"key": "PC-01", "match": "-File is not taken: an answer is written item by item"},
    {"key": "PC-01", "match": "give the packet of this read"},
    {"key": "PC-01", "match": "-Packet is the number of a packet"},
    {"key": "PC-01", "match": "-Packet is required: the number of the packet the read printed"},
    {"key": "PC-05", "match": "answer the packet the latest read printed"},
    {"key": "PC-02", "match": "-Withdraw takes -AnswerId"},
    {"key": "PC-02", "match": "the -Set values could not be read"},
    {"key": "PC-02", "match": "-Set is required: the item's fields"},
    {"key": "PC-02", "match": "-Item is required: the kind of answer item"},
    {"key": "PC-04", "match": "true or false, not"},
    {"key": "PC-02", "match": "a list of numbers separated by commas"},
    {"key": "PC-02", "match": "a number is required, not"},
    {"key": "PC-02", "match": "each value is given as 'field=value'"},
    {"key": "PC-02", "match": "is a map: give each entry as"},
    {"key": "PC-02", "match": "takes no '."},
    {"key": "PC-02", "match": "are not taken by this item; it takes"},
    {"key": "PC-07", "match": "have no answer items configured"},
    {"key": "PC-07", "match": "the answer items of the reads are not configured"},
    {"key": "PC-02", "match": "is not an item of a"},
    {"key": "PC-02", "match": "give -Parent <"},
    {"key": "PC-02", "match": "takes no -Parent"},
    {"key": "PC-02", "match": "it answers: give '"},
    {"key": "PC-02", "match": "each is required of this item"},
    {"key": "PC-03", "match": "is not a staged item of packet"},
    {"key": "PC-02", "match": "a replacement is the same item under the same parent"},
    {"key": "PC-02", "match": "this is answered already (answer"},
    {"key": "PC-03", "match": "is not one the packet offers"},
    {"key": "PC-04", "match": "action is one of the validation actions the packet lists"},
    {"key": "PC-04", "match": "not a value the form allows"},
    {"key": "RW-04", "match": "the text says what was found in words"},
    {"key": "RW-01", "match": "say it in words"},
    {"key": "PC-01", "match": "does not exist: give the number the read command printed"},
]
EXEMPT = [{"site": "readanswer.listing", "reason": "AnswerList's report lines of what is still unanswered; not a refusal"}]


def registry(conn):
    reg = json.loads(json.dumps(refusalrules.load(conn)))
    if "lib/readanswer" not in reg["scan"]["modules"]:
        reg["scan"]["modules"].append("lib/readanswer")
    only = reg["scan"]["only"].setdefault("handlers/collectionbuild", [])
    for fn in ("answer", "answer_list", "_answer_input", "group_record"):
        if fn not in only:
            only.append(fn)
    reads = reg.get("reads_order") or []
    reg["site_reads"]["readanswer"] = reads
    reg["site_reads"]["collectionbuild.answer"] = reads
    reg["site_reads"]["collectionbuild.answer_list"] = reads
    reg["site_reads"]["collectionbuild._answer_input"] = reads
    reg["site_reads"]["collectionbuild.group_record"] = ["grouping"]
    if "the item is refused, nothing written:" not in reg["scan"]["headings"]:
        reg["scan"]["headings"].append("the item is refused, nothing written:")
    reg["exempt"] = reg.get("exempt", []) + [x for x in EXEMPT if x["site"] not in {y["site"] for y in reg.get("exempt", [])}]
    have = {(e["key"], e["match"]) for e in reg["entries"]}
    reg["entries"] = [e for e in NEW_ENTRIES if (e["key"], e["match"]) not in have] + reg["entries"]
    reg, unkeyed, dead, n = refusalrules.build(ROOT, reg)
    return reg, unkeyed, dead, n


def plan(conn, strict=True):
    ops = []
    for t, (grain, use, cols, idx, by) in TABLES.items():
        if not conn.execute("SELECT 1 FROM cfg_table WHERE name=?", (t,)).fetchone():
            ops.append(("cfg_table", "insert", {}, {"database": "iba", "name": t, "grain": grain, "use": use, "inactive": 0, "category": "data"}))
        for k, (name, typ, pk, nn, dflt, use_c, exp) in enumerate(cols):
            if not conn.execute("SELECT 1 FROM cfg_column WHERE table_name=? AND name=?", (t, name)).fetchone():
                fk = exp[3:] if exp and exp.startswith("fk.") else None
                ops.append(("cfg_column", "insert", {}, {"database": "iba", "table_name": t, "name": name, "ordinal": k, "type": typ, "is_pk": pk, "notnull": nn,
                                                         "is_unique": 0, "dflt": dflt, "fk": fk, "use": use_c, "expectation": None if fk else exp,
                                                         "source": SRC, "filled_by": by, "inactive": 0}))
        for iname, icols in idx:
            if not conn.execute("SELECT 1 FROM cfg_index WHERE table_name=? AND name=?", (t, iname)).fetchone():
                for k, col in enumerate(icols.split(",")):
                    ops.append(("cfg_index", "insert", {}, {"table_name": t, "name": iname, "col": col, "ordinal": k, "partial_where": None}))
    for name, vals in ENUMS.items():
        for k, v in enumerate(vals):
            if not conn.execute("SELECT 1 FROM cfg_enum WHERE name=? AND value=?", (name, v)).fetchone():
                ops.append(("cfg_enum", "insert", {}, {"name": name, "value": v, "ordinal": k, "inactive": 0}))
    for st, (fn, does, grants) in NEW_STEPS.items():
        if not conn.execute("SELECT 1 FROM cfg_step WHERE step=?", (st,)).fetchone():
            ordinal = conn.execute("SELECT coalesce(max(ordinal),0)+1 FROM cfg_step WHERE work_package='collection-build'").fetchone()[0] + len(
                [o for o in ops if o[0] == "cfg_step"])
            ops.append(("cfg_step", "insert", {}, {"work_package": "collection-build", "ordinal": ordinal, "step": st,
                                                   "handler": f"iba.app.handlers.collectionbuild:{fn}", "scope": "none", "does": does, "inactive": 0, "kind": "operations"}))
        if not conn.execute("SELECT 1 FROM cfg_on_fail WHERE step=? AND condition='refused'", (st,)).fetchone():
            ops.append(("cfg_on_fail", "insert", {}, {"step": st, "condition": "refused", "path": "report-continue", "resolver": None, "message": MESSAGE,
                                                      "route": "terminal", "inactive": 0}))
        for t in grants:
            if not conn.execute("SELECT 1 FROM cfg_write_grant WHERE writer=? AND table_name=? AND database='iba'", (st, t)).fetchone():
                ops.append(("cfg_write_grant", "insert", {}, {"writer": st, "table_name": t, "database": "iba", "inactive": 0}))
    for st in LOGGED_NEW:      # the grouping steps are now logged in read_failure (handlers/collectionbuild._logged), with their refused routing
        if not conn.execute("SELECT 1 FROM cfg_on_fail WHERE step=? AND condition='refused'", (st,)).fetchone() and not any(o[0] == "cfg_on_fail" and o[3]["step"] == st for o in ops):
            ops.append(("cfg_on_fail", "insert", {}, {"step": st, "condition": "refused", "path": "report-continue", "resolver": None, "message": MESSAGE,
                                                      "route": "terminal", "inactive": 0}))
        if not conn.execute("SELECT 1 FROM cfg_write_grant WHERE writer=? AND table_name='read_failure' AND database='iba'", (st,)).fetchone() and not any(
                o[0] == "cfg_write_grant" and o[3]["writer"] == st and o[3]["table_name"] == "read_failure" for o in ops):
            ops.append(("cfg_write_grant", "insert", {}, {"writer": st, "table_name": "read_failure", "database": "iba", "inactive": 0}))
    for st in READ_STEPS + RECORD_STEPS:
        for t in (["read_packet"] if st in READ_STEPS else ["read_packet", "read_answer"]):
            if not conn.execute("SELECT 1 FROM cfg_write_grant WHERE writer=? AND table_name=? AND database='iba'", (st, t)).fetchone():
                ops.append(("cfg_write_grant", "insert", {}, {"writer": st, "table_name": t, "database": "iba", "inactive": 0}))
    if not conn.execute("SELECT 1 FROM cfg_setting WHERE key='layer.answer_items'").fetchone():
        ops.append(("cfg_setting", "insert", {}, {"key": "layer.answer_items", "value": json.dumps(ITEMS, ensure_ascii=False), "module": "layer", "inactive": 0,
                                                  "use": "#2637 design v2 F1: the items of each read's answer, by command (lib/readanswer.py): `in` where the item goes in the answer "
                                                         "form (list, or parent list.child list, or . for the form itself), `parent` the field of the parent element named by "
                                                         "-Parent, `match` the field naming the element it answers (`add` a free list keyed by it), `into` a sub-object it fills, "
                                                         "`dict`/`key_field`/`value_field` an item kept as a map entry, `fields` the fields it takes and their types (text, str, "
                                                         "int, ints, ids, strs, map; validation_actions: the parameters the packet lists), `required`, `optional` (AnswerList "
                                                         "does not ask for one), `note` (printed in the view)."}))
    elif json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.answer_items'").fetchone()[0]) != ITEMS:
        ops.append(("cfg_setting", "update", {"key": "layer.answer_items"}, {"value": json.dumps(ITEMS, ensure_ascii=False)}))
    reg, unkeyed, dead, n = registry(conn)
    if unkeyed or dead:
        msg = ("refused, nothing written:\n" + "\n".join(f"  no entry keys {s['site']}:{s['line']} {s['template'][:110]!r}" for s in unkeyed)
               + "".join(f"\n  entry keys no site: {e}" for e in dead))
        if strict:
            raise SystemExit(msg)
        print(msg)
    value = json.dumps(reg, ensure_ascii=False)
    if conn.execute("SELECT value FROM cfg_setting WHERE key=?", (refusalrules.SETTING,)).fetchone()[0] != value:
        ops.append(("cfg_setting", "update", {"key": refusalrules.SETTING}, {"value": value}))
    rt = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.read_types'").fetchone()[0])
    before = json.dumps(rt, sort_keys=True)
    rt["limits"].setdefault("max_repeated_text", 1)
    for read, rec in RECORD_OF.items():
        need = sorted({e["key"] for e in reg["entries"] if read in e.get("reads", [])} - set(rt[read]["rules"]))
        rt[read]["rules"] = rt[read]["rules"] + need
        w = rt[read]["write"]
        for k, line in enumerate(w):
            if line.startswith("Then: ") and "-File" in line:
                w[k] = THEN.format(rec=rec)
            elif line.startswith("Fill `answer."):
                w[k] = re.sub(r"^Fill `answer\.(\w+)`", r"The items of `\1`", line)
    if json.dumps(rt, sort_keys=True) != before:
        ops.append(("cfg_setting", "update", {"key": "layer.read_types"}, {"value": json.dumps(rt, ensure_ascii=False)}))
    cyc = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.cycle'").fetchone()[0])
    cyc2 = {**cyc, **{k: v for k, v in CYCLE_ADD.items() if k not in cyc}}
    if cyc2 != cyc:
        ops.append(("cfg_setting", "update", {"key": "layer.cycle"}, {"value": json.dumps(cyc2)}))
    b = conn.execute("SELECT rule_text FROM cfg_behaviour_rule WHERE id=138").fetchone()[0]
    if B138_OLD in b:
        ops.append(("cfg_behaviour_rule", "update", {"id": 138}, {"rule_text": b.replace(B138_OLD, B138_NEW) + B138_ADD}))
    for mod, path, purpose, exempt, reason in [
            ("readanswer", "iba/app/lib/readanswer.py", "#2637 design v2 F1: the read packets and the answer items of the analytic reading package (read_packet, read_answer)",
             1, "the items, their fields and the limits are read from cfg_setting layer.answer_items, layer.read_types and layer.reading; the code holds no tunable value"),
            (MODULE, f"iba/app/migration/{MODULE}.py", "migration of #2637 design v2: read_packet, read_answer, layer.answer_items, the Answer and AnswerList steps, the transcript audit",
             1, "a one-off migration; its values are the config it writes")]:
        if not conn.execute("SELECT 1 FROM cfg_utility WHERE module=?", (mod,)).fetchone():
            ops.append(("cfg_utility", "insert", {}, {"module": mod, "file_path": path, "purpose": purpose, "inactive": 1 if mod == MODULE else 0, "config_exempt": exempt,
                                                      "config_exempt_reason": reason, "crash_escalation_reviewed": 0, "crash_escalation_note": None}))
    return ops, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=str(DEFAULT_DB))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-snapshot", action="store_true")
    a = ap.parse_args()
    live = pathlib.Path(a.db).resolve() == DEFAULT_DB.resolve()
    cfg = Cfg(pathlib.Path(a.db))
    conn = cfg.conn
    ops, n = plan(conn, strict=not a.dry_run)
    if a.dry_run or not ops:
        print(("DRY RUN: " if a.dry_run else "already applied: ") + f"{len(ops)} write(s); {n} refusal sites")
        for t, op, where, set_ in ops:
            print(" ", t, op, where or {k: str(set_[k])[:60] for k in list(set_)[:3]})
        return 0
    if live and not a.no_snapshot:
        from iba.app.lib import dbsnapshot
        print(f"named rollback snapshot: {dbsnapshot.snapshot('pre-2637-answertable-apply', named=True)}")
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
    from iba.app.lib.db import table_ddl
    c2 = Cfg(pathlib.Path(a.db))
    for t in TABLES:
        create_sql, index_sql = table_ddl(c2, t)
        conn.execute(create_sql.replace("CREATE TABLE ", "CREATE TABLE IF NOT EXISTS ", 1))
        for sql in index_sql:
            conn.execute(sql.replace("CREATE INDEX ", "CREATE INDEX IF NOT EXISTS ", 1))
    conn.commit()
    print(f"applied (run {RUN_ID}): {len(ops)} write(s); {n} refusal sites keyed; tables {', '.join(TABLES)} built")
    if live:
        print(f"archived: {archive_migration(conn, RUN_ID, __file__)}")
        conn.commit()
    return 0


if __name__ == "__main__":
    sys.exit(main())
