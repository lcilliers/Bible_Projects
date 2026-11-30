"""encode_2637_data_flag_v1_20261130.py -- escalation #2637 C8, researcher 2026-11-30 "Option a"
(outputs/escalation/2637-c8-data-flag-options-v1-20261129.md): a data error seen at S1 or 2.1 is flagged on its occurrences.

  cfg_setting layer.reading data_flag      the steps that take a flag (S1, 2.1), its tag (data-error), nature (evidence) and stable-key prefix
  cfg_setting layer.answer_items           the item data_flag of ReadWords and ReadStructure (rows.data_flags, parent ledger_id)
  cfg_setting layer.read_types             a write line for words and structure saying how a data error is answered
  cfg_method_rule LR-02, RG-16             LR-02 states the exception (a flag is not a reading of the word); RG-16 names where the flag is recorded
  cfg_setting layer.refusals               the new refusal sites keyed (lib/layerreading._plan_flags)
Code: lib/layerreading._plan_flags, _write_flags (called from record); lib/readcommands (DATA_FLAG_FORM, record_words, record_structure).
Through configmaint.apply_logged; named snapshot before a live apply. Idempotent.
Usage: python iba/app/migration/encode_2637_data_flag_v1_20261130.py [--db PATH] [--dry-run] [--no-snapshot]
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
RUN_ID = "DEVMODE-2637-DATAFLAG-20261130"
MODULE = "encode_2637_data_flag_v1_20261130"
DATA_FLAG = {"steps": ["S1", "2.1"], "tag": "data-error", "nature": "evidence", "key": "dataflag",
             "note": ("#2637 C8 (researcher 2026-11-30): a data error seen while reading a row of S1 or 2.1 is one observation with this tag and nature and a node on each "
                      "occurrence it is seen on, answered as item data_flag of the row (cfg_setting layer.answer_items). Its stable key <key>:<ledger id>:<run>:<n> is outside the "
                      "row's range, so the row's readings are counted without it (LR-02); a row answered again withdraws its flags with its readings.")}
ITEM = {"in": "rows.data_flags", "parent": "ledger_id", "optional": True, "required": ["obs_text", "basis", "occurrences"],
        "fields": {"obs_text": "text", "basis": "str", "grounds": "text", "occurrences": "ids"},
        "note": ("a data error seen in the row's occurrences (RG-16): what is wrong in the stored data, in words, naming its verse, with the occurrences it is seen on; "
                 "not a reading of the word, so those occurrences are still read in the row (LR-02).")}
WRITE_LINE = ("A data error seen in the stored data of a row (a surface stored on the wrong code, a wrong morph) is not read into the row: stage it as item "
              "data_flag of the row (-Parent <ledger_id>), saying in words what is wrong and naming its verse, with the occurrences it is seen on. It is written "
              "with tag data-error (RG-16); those occurrences are still read in the row's own readings or findings (LR-02).")
LR02_ADD = (" The one exception is a data flag (item data_flag at S1 and 2.1, tag data-error, RG-16): it states an error in the stored data, not a reading of the word, "
            "so its occurrences also stand in the row's readings and it is not counted among them (#2637 C8, researcher 2026-11-30).")
RG16_ADD = (" At S1 and 2.1 the flag is the answer item data_flag of the row it is seen in (cfg_setting layer.reading data_flag); at 3.1 it is a flag finding.")
NEW_ENTRIES = [
    {"key": "RG-16", "match": "a data flag is recorded only at the steps"},
    {"key": "RG-16", "match": "data_flags is a list of flags"},
]


def registry(conn):
    reg = json.loads(json.dumps(refusalrules.load(conn)))
    have = {(e["key"], e["match"]) for e in reg["entries"]}
    reg["entries"] = [e for e in NEW_ENTRIES if (e["key"], e["match"]) not in have] + reg["entries"]
    return refusalrules.build(ROOT, reg)


def _set(conn, key):
    return json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key=? AND inactive=0", (key,)).fetchone()[0])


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
    lr_ = _set(conn, "layer.reading")
    if lr_.get("data_flag") != DATA_FLAG:
        lr_["data_flag"] = DATA_FLAG
        ops.append(("cfg_setting", "update", {"key": "layer.reading"}, {"value": json.dumps(lr_, ensure_ascii=False)}))
    ai = _set(conn, "layer.answer_items")
    before = json.dumps(ai, sort_keys=True)
    for cmd in ("ReadWords", "ReadStructure"):
        ai[cmd]["data_flag"] = ITEM
    if json.dumps(ai, sort_keys=True) != before:
        ops.append(("cfg_setting", "update", {"key": "layer.answer_items"}, {"value": json.dumps(ai, ensure_ascii=False)}))
    rt = _set(conn, "layer.read_types")
    before = json.dumps(rt, sort_keys=True)
    for read in ("words", "structure"):
        if WRITE_LINE not in rt[read]["write"]:
            rt[read]["write"].insert(max(len(rt[read]["write"]) - 1, 0), WRITE_LINE)
    for read in reg.get("reads_order") or []:      # a read whose refusals the registry now names prints those rules' text (the wrong-step refusal is met by every read the recorder serves)
        if read in rt and isinstance(rt[read], dict) and "rules" in rt[read]:
            need = sorted({e["key"] for e in reg["entries"] if read in e.get("reads", [])} - set(rt[read]["rules"]))
            rt[read]["rules"] = rt[read]["rules"] + need
    if json.dumps(rt, sort_keys=True) != before:
        ops.append(("cfg_setting", "update", {"key": "layer.read_types"}, {"value": json.dumps(rt, ensure_ascii=False)}))
    for key, add in (("LR-02", LR02_ADD), ("RG-16", RG16_ADD)):
        rid, text = conn.execute("SELECT id, rule_text FROM cfg_method_rule WHERE active=1 AND (rule_key=? OR rule_key LIKE ?)", (key, key + " %")).fetchone()
        if add.strip() not in text:
            ops.append(("cfg_method_rule", "update", {"id": rid}, {"rule_text": text.rstrip() + add}))
    if not conn.execute("SELECT 1 FROM cfg_utility WHERE module=?", (MODULE,)).fetchone():
        ops.append(("cfg_utility", "insert", {}, {"module": MODULE, "file_path": f"iba/app/migration/{MODULE}.py",
                                                  "purpose": "migration of #2637 C8: the data_flag item at S1 and 2.1 (tag data-error), LR-02 exception",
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
        print(f"named rollback snapshot: {dbsnapshot.snapshot('pre-2637-dataflag-apply', named=True)}")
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
