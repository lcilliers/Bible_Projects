"""encode_2637_section4_v1_20261129.py -- escalation #2637, design v2 section 4 (outputs/escalation/2637-close-the-helper-gaps-v2-20261129.md): the
not-built list of BUILD.md 603.

  C7   cfg_setting layer.read_types older_classes: the recurring classes of older observations, each a pattern, the action it usually takes and why;
       every packet marks the older observations it shows (lib/readcommands._mark_classes); each read says so in its `read` lines
  E1   (code only: the 2.1 occurrences carry position, side and distance; readcommands._positions)
  E4   cfg_setting layer.read_types structure.form_only_items: a pairing row may be answered form_only (closed as none, reason kept, no pairing)
  F3   cfg_setting layer.read_types universal_words: a text holding one is refused unless the item confirms it (B:36)
  K10  cfg_setting layer.read_types limits.lock_retries, lock_wait_seconds: a held database or file is retried, then refused by name
  AnswerList logged in read_failure like the other commands (its grant); the refusal registry keys every new site
Through configmaint.apply_logged; named snapshot before a live apply. Idempotent.
Usage: python iba/app/migration/encode_2637_section4_v1_20261129.py [--db PATH] [--dry-run] [--no-snapshot]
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
RUN_ID = "DEVMODE-2637-SECTION4-20261129"
MODULE = "encode_2637_section4_v1_20261129"
CLASSES = [  # C7: the classes of the boast interventions (outputs/escalation/2637-manual-interventions-boast-boasting-v1-20261126.md, C7)
    {"class": "process note", "pattern": r"(?i)\b(batch \d+|read in (a |the )?batch|in this pass|this run|session \d{8})\b", "action": "delete_neither",
     "why": "it records how a reading was done, not what a verse shows"},
    {"class": "pointer note", "pattern": r"(?i)(\bchapter \d+|\bsection \d+(\.\d+)*|\bcluster [A-Z]\d+|\bM\d{1,3}\.\d+\b|\bOT-\d+(\.\d+)?\b|#\d{3,4}\b)",
     "action": "delete_neither", "why": "it points elsewhere and states no finding of its own"},
    {"class": "count note", "pattern": r"(?i)\b\d+ (hits|verses|occurrences|nodes|times)\b", "action": "delete_neither",
     "why": "a count is a fact of the data the tables already hold"},
    {"class": "table fragment", "pattern": r"\|[^|]*\|", "action": "delete_neither", "why": "a row cut out of a table, not a statement"},
    {"class": "heading", "pattern": r"^\s*(#{1,6}\s|[A-Z][^.!?]{0,60}:?\s*$)", "action": "delete_neither", "why": "a heading or a label, not a statement"},
    {"class": "bare label with a quote", "pattern": r"^\s*[\w'\- ]{1,40}:\s*[\"“'].{3,}[\"”']\s*\.?\s*$", "action": "consume or delete_neither",
     "why": "a label over a quotation: consumed where a reading states its finding, else neither"},
]
UNIVERSAL = ["most", "never", "always", "no verse", "every", "all"]
FORM_ONLY = ["pairing"]
READ_LINE_C7 = ("An older observation marked `class` matches one of the recurring classes (cfg_setting layer.read_types older_classes): the mark names the "
                "action the class usually takes; read it and confirm that action or answer otherwise, with its reason.")
WRITE_LINE_F3 = ("A text with a superlative or universal word (cfg_setting layer.read_types universal_words) is refused unless the item gives "
                 "'confirmed_universal=true' and the text says every case was checked (B:36); otherwise word it to what was read.")
WRITE_LINE_E4 = ("A pairing whose partner word is used only grammatically in these verses (in order to, a future will, in return for) is answered "
                 "disposition form_only with its reason: the row closes as none and no pairing is written. Each partner occurrence shows its position, "
                 "side and distance from the subgroup's word.")
NEW_ENTRIES = [
    {"key": "B:36", "match": "a superlative or universal word stands only where every case was checked"},
    {"key": "PC-04", "match": "form_only is for a row of the items"},
    {"key": "PC-06", "match": "is held by another process"},
]
READS = ["grouping", "words", "senses", "enrichment", "structure", "sweep", "evidence", "elements", "behaviours"]


def registry(conn):
    reg = json.loads(json.dumps(refusalrules.load(conn)))
    have = {(e["key"], e["match"]) for e in reg["entries"]}
    reg["entries"] = [e for e in NEW_ENTRIES if (e["key"], e["match"]) not in have] + reg["entries"]
    reg["site_reads"]["collectionbuild._logged"] = reg.get("reads_order") or READS
    only = reg["scan"]["only"].setdefault("handlers/collectionbuild", [])
    if "_logged" not in only:
        only.append("_logged")
    return refusalrules.build(ROOT, reg)


def plan(conn, strict=True):
    ops = []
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
    rt.setdefault("older_classes", CLASSES)
    rt.setdefault("universal_words", UNIVERSAL)
    rt["structure"].setdefault("form_only_items", FORM_ONLY)
    rt["limits"].setdefault("lock_retries", 3)
    rt["limits"].setdefault("lock_wait_seconds", 2)
    for read in READS:
        need = sorted({e["key"] for e in reg["entries"] if read in e.get("reads", [])} - set(rt[read]["rules"]))
        rt[read]["rules"] = rt[read]["rules"] + need
        if read not in ("grouping", "evidence") and READ_LINE_C7 not in rt[read]["read"]:
            rt[read]["read"].append(READ_LINE_C7)
        if read != "grouping" and WRITE_LINE_F3 not in rt[read]["write"]:
            rt[read]["write"].insert(max(len(rt[read]["write"]) - 1, 0), WRITE_LINE_F3)
    if WRITE_LINE_E4 not in rt["structure"]["write"]:
        rt["structure"]["write"].insert(max(len(rt["structure"]["write"]) - 1, 0), WRITE_LINE_E4)
    if json.dumps(rt, sort_keys=True) != before:
        ops.append(("cfg_setting", "update", {"key": "layer.read_types"}, {"value": json.dumps(rt, ensure_ascii=False)}))
    if not conn.execute("SELECT 1 FROM cfg_write_grant WHERE writer='collection.answer_list' AND table_name='read_failure' AND database='iba'").fetchone():
        ops.append(("cfg_write_grant", "insert", {}, {"writer": "collection.answer_list", "table_name": "read_failure", "database": "iba", "inactive": 0}))
    if not conn.execute("SELECT 1 FROM cfg_utility WHERE module=?", (MODULE,)).fetchone():
        ops.append(("cfg_utility", "insert", {}, {"module": MODULE, "file_path": f"iba/app/migration/{MODULE}.py",
                                                  "purpose": "migration of #2637 design v2 section 4: older classes, universal words, form_only, lock retry, AnswerList logged",
                                                  "inactive": 1, "config_exempt": 1, "config_exempt_reason": "a one-off migration; its values are the config it writes",
                                                  "crash_escalation_reviewed": 0, "crash_escalation_note": None}))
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
        print(f"named rollback snapshot: {dbsnapshot.snapshot('pre-2637-section4-apply', named=True)}")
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
    print(f"applied (run {RUN_ID}): {len(ops)} write(s); {n} refusal sites keyed")
    if live:
        print(f"archived: {archive_migration(conn, RUN_ID, __file__)}")
        conn.commit()
    return 0


if __name__ == "__main__":
    sys.exit(main())
