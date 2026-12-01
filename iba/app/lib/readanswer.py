"""readanswer -- escalation #2637, design v2 F1 (outputs/escalation/2637-close-the-helper-gaps-v2-20261129.md): the answers of the analytic
reading package are written to the database, item by item, through one command, never as a file.

Researcher, 2026-11-29 (#2637 v24): "That means the exact reads are recorded exactly in the same way for every run, without having to first figure
out how the write/json should look like. this write table can contain all the read information and results, and be highly digestable for the
formulation of the observations."

  read_packet   one row for each package a read command serves: the command, the unit, the whole package (the data served and the answer form)
                and the paths of its readable view. A new read of the same unit supersedes the open packet.
  read_answer   one row for each answer item: the packet, the item kind, its parent in the form (a ledger row, an observation, a finding key),
                the common fields as columns and every field in `fields`. Staged by Collection-Build.ps1 -Action Answer; a replacement supersedes the
                row it replaces (kept); the Record of the packet marks the staged rows recorded.

What an item is, where it goes in the answer form and which fields it takes is cfg_setting layer.answer_items (by command). The reader never
writes JSON: `assemble` builds the answer the recorders take from the staged rows inside the code, and CheckAnswer and the Record commands run
on it as before. The checks an item can have on its own run when it is staged (the field, its type, its allowed value, the parent and the name
it answers, the length of its words, a text repeated in the packet); the checks of the whole answer run at CheckAnswer and at the Record.
"""
from __future__ import annotations

import base64
import copy
import json
import pathlib
import re

SETTING = "layer.answer_items"
TEXT_COLS = ("obs_text", "text", "new_text", "definition")      # the main text of an item, in column `text`
REASON_COLS = ("reason", "why")                                   # its reason, in column `reason`


class AnswerError(Exception):
    """A usage problem with an answer item; routed as 'refused' and nothing is written."""


def items_of(conn) -> dict:
    r = conn.execute("SELECT value FROM cfg_setting WHERE key=? AND inactive=0", (SETTING,)).fetchone()
    if r is None:
        raise AnswerError(f"cfg_setting {SETTING} is missing: the answer items of the reads are not configured")
    return json.loads(r[0])


def _limits(conn) -> dict:
    lay = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.reading'").fetchone()[0])
    rt = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.read_types'").fetchone()[0])
    return {"reason": lay["min_reason_chars"], "text": lay["min_text_chars"], "repeat": rt["limits"].get("max_repeated_text", 1)}


# ══ the packet ════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════
def _scope(pkg: dict) -> str:
    """What a packet covers within its unit: a structure batch by its item, a part of a unit served in parts by its place (#2654), every other
    read by its command alone."""
    part = pkg.get("part")
    if isinstance(part, dict) and part.get("k"):
        return f"part {part['k']} of {part['n']}"
    return str(pkg.get("item") or (pkg.get("batch") or {}).get("item") or "")


def _is_whole_or_part(scope: str) -> bool:
    return scope == "" or scope.startswith("part ")


def record_packet(conn, pkg: dict, views: list, run_id: str) -> int:
    """Keep a package served by a read: supersede the open packet of the same command and unit, insert this one. Returns its id."""
    cmd, coll, sub, scope = pkg.get("command"), pkg.get("collection"), pkg.get("subgroup"), _scope(pkg)
    if _is_whole_or_part(scope):
        if (pkg.get("part") or {}).get("k", 1) == 1:      # #2654: a new read of a unit supersedes its open packet, whole or in parts
            conn.execute("UPDATE read_packet SET state='superseded' WHERE state='open' AND command=? AND collection=? AND coalesce(subgroup,'')=coalesce(?,'') "
                         "AND (scope='' OR scope LIKE 'part %')", (cmd, coll, sub))
    else:
        conn.execute("UPDATE read_packet SET state='superseded' WHERE state='open' AND command=? AND collection=? AND coalesce(subgroup,'')=coalesce(?,'') AND scope=?",
                     (cmd, coll, sub, scope))
    cur = conn.execute("INSERT INTO read_packet (command, collection, subgroup, scope, package, views, state, run_id) VALUES (?,?,?,?,?,?, 'open', ?)",
                       (cmd, coll, sub, scope, json.dumps(pkg, ensure_ascii=False), json.dumps([pathlib.Path(v).as_posix() for v in views]), run_id))
    return cur.lastrowid


def packet(conn, pid) -> dict:
    try:
        pid = int(pid)
    except (TypeError, ValueError):
        raise AnswerError(f"-Packet is the number of a packet, which the read command printed (not {pid!r})")
    r = conn.execute("SELECT id, command, collection, subgroup, scope, package, views, state FROM read_packet WHERE id=?", (pid,)).fetchone()
    if r is None:
        raise AnswerError(f"packet {pid} does not exist: give the number the read command printed")
    return {"id": r[0], "command": r[1], "collection": r[2], "subgroup": r[3], "scope": r[4], "package": json.loads(r[5]), "views": json.loads(r[6] or "[]"), "state": r[7]}


def open_packet(conn, pid) -> dict:
    p = packet(conn, pid)
    if p["state"] != "open":
        raise AnswerError(f"packet {p['id']} is {p['state']}: answer the packet the latest read printed")
    return p


def unit_packets(conn, p: dict) -> list[int]:
    """#2654 (B:139): the packets of the unit a packet belongs to, in order: every part of a unit served in parts, or the packet alone."""
    part = (p.get("package") or {}).get("part")
    if isinstance(part, dict) and part.get("packets"):
        return [int(x) for x in part["packets"]]
    return [p["id"]]


def open_unit(conn, pid) -> dict:
    """The packet, refused unless it and every other part of its unit are open."""
    p = open_packet(conn, pid)
    for q in unit_packets(conn, p):
        if q != p["id"]:
            r = conn.execute("SELECT state FROM read_packet WHERE id=?", (q,)).fetchone()
            if r is None or r[0] != "open":
                raise AnswerError(f"packet {q}, another part of the unit of packet {p['id']}, is {r[0] if r else 'missing'}: answer the parts the latest read printed")
    return p


# ══ the fields of an item ═════════════════════════════════════════════════════════════════════════════════════════════════════════════
def decode_sets(raw: str) -> list[str]:
    """The -Set values of the command, passed base64-encoded (UTF-8 JSON list) by Collection-Build.ps1, so that no text is split or re-quoted."""
    if not raw:
        return []
    try:
        v = json.loads(base64.b64decode(raw).decode("utf-8"))
    except Exception:
        raise AnswerError("the -Set values could not be read: give each as 'field=value'")
    return [v] if isinstance(v, str) else [str(x) for x in v]


def _typed(name: str, typ: str, raw: str):
    s = raw.strip()
    if typ in ("text", "str"):
        return s
    if typ == "int":
        if not re.fullmatch(r"-?\d+", s):
            raise AnswerError(f"field {name}: a number is required, not {raw!r}")
        return int(s)
    if typ == "bool":
        if s.lower() not in ("true", "false"):
            raise AnswerError(f"field {name}: true or false, not {raw!r}")
        return s.lower() == "true"
    if typ in ("ints", "ids", "strs"):
        if typ == "ids" and s.lower() == "all":
            return "all"
        parts = [x.strip() for x in s.split(",") if x.strip()]
        if typ == "ints" and any(not re.fullmatch(r"-?\d+", x) for x in parts):
            raise AnswerError(f"field {name}: a list of numbers separated by commas, not {raw!r}")
        return [int(x) if re.fullmatch(r"-?\d+", x) else x for x in parts]
    return _free(name, s)


def _free(name: str, s: str):
    """A field of free type (a parameter of a validation action, an entry of a map): a number stays a number, a list of numbers a list."""
    if re.search(r"(text|reason|why|note|finding|mapping|checked|grounds|definition|meaning|implication)$", name):
        return s
    if re.fullmatch(r"-?\d+", s):
        return int(s)
    if re.fullmatch(r"\d+(\s*,\s*\d+)+", s):
        return [int(x) for x in s.split(",")]
    if s.lower() in ("true", "false"):
        return s.lower() == "true"
    return s


def parse_fields(spec: dict, sets: list[str], pkg: dict) -> dict:
    """{field: value} from the 'field=value' pairs, by the item's fields (a map field takes 'field.key=value'). A field the item does not take
    is refused, with the fields it does take."""
    allowed = spec["fields"]
    confirmed = [x for x in sets if x.split("=", 1)[0].strip() == "confirmed_universal"]      # F3: taken by every item, kept out of the answer
    sets = [x for x in sets if x not in confirmed]
    if allowed == "validation_actions":
        acts = pkg.get("validation_actions") or {}
        act = next((s.split("=", 1)[1].strip() for s in sets if "=" in s and s.split("=", 1)[0].strip() == "action"), None)
        if act not in acts:
            raise AnswerError(f"action is one of the validation actions the packet lists: {', '.join(sorted(acts))}")
        allowed = {"action": "str", **{p: "free" for p in acts[act]}}
    out, bad = {}, []
    for s in sets:
        if "=" not in s:
            raise AnswerError(f"{s[:60]!r}: each value is given as 'field=value'")
        k, v = s.split("=", 1)
        k = k.strip()
        top, _, sub = k.partition(".")
        typ = allowed.get(top)
        if typ is None:
            bad.append(k)
            continue
        if typ == "map":
            if not sub:
                raise AnswerError(f"field {top} is a map: give each entry as '{top}.<key>=value'")
            out.setdefault(top, {})[sub] = _free(sub, v.strip())
        elif sub:
            raise AnswerError(f"field {top} takes no '.{sub}'")
        else:
            out[k] = _typed(k, typ, v)
    if bad:
        raise AnswerError(f"field(s) {', '.join(bad)} are not taken by this item; it takes: {', '.join(allowed)}")
    if confirmed:
        out["_confirmed_universal"] = _typed("confirmed_universal", "bool", confirmed[-1].split("=", 1)[1])
    return out


def _universal(conn, fields: dict) -> list[str]:
    """F3 (B:36): a superlative or universal word in an item's text (cfg_setting layer.read_types universal_words), unless the item confirms it."""
    words = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.read_types'").fetchone()[0]).get("universal_words") or []
    if fields.get("_confirmed_universal") is True:
        return []
    problems = []
    for k in TEXT_COLS:
        t = fields.get(k)
        if isinstance(t, str):
            hit = [w for w in words if re.search(rf"\b{re.escape(w)}\b", t, flags=re.I)]
            if hit:
                problems.append(f"{k} holds {', '.join(repr(w) for w in hit)}: a superlative or universal word stands only where every case was checked; "
                           f"say so in the text and give 'confirmed_universal=true', or word it to what was read")
    return problems


# ══ where an item sits in the answer form ═════════════════════════════════════════════════════════════════════════════════════════════
def _parent_list(answer: dict, spec: dict, parent):
    """(the template element that holds the list, the list's key). A list at the top of the form has the form as its holder."""
    path = spec["in"].split(".")
    if len(path) == 1:
        return answer, path[0]
    outer, key = path[0], path[1]
    pk = spec["parent"]
    for el in answer.get(outer) or []:
        if isinstance(el, dict) and str(el.get(pk)) == str(parent):
            return el, key
    offered = [el.get(pk) for el in answer.get(outer) or [] if isinstance(el, dict)]
    raise AnswerError(f"{pk} {parent!r} is not one the packet offers; it offers: {', '.join(str(x) for x in offered[:20])}")


def _template_item(holder: dict, key: str, spec: dict, fields: dict) -> dict | None:
    """The element of the form this item answers (by its `match` field), or the form's first element as the pattern of a free list."""
    lst = holder.get(key)
    if not isinstance(lst, list):
        return None
    m = spec.get("match")
    if m and not spec.get("add"):
        for el in lst:
            if isinstance(el, dict) and str(el.get(m)) == str(fields.get(m)):
                return el
        offered = [el.get(m) for el in lst if isinstance(el, dict)]
        raise AnswerError(f"{m} {fields.get(m)!r} is not one the packet offers here; it offers: {', '.join(str(x) for x in offered[:30])}")
    return lst[0] if lst and isinstance(lst[0], dict) else None


def _choices(v) -> list | None:
    if isinstance(v, str) and " | " in v:
        return [x.strip() for x in v.split("|")]
    return None


def _check_values(tmpl: dict | None, fields: dict, pkg: dict, spec: dict, lim: dict) -> list[str]:
    """The checks an item can have on its own: an allowed value where the form or the packet lists the values, and the length of its words."""
    problems = []
    allowed = pkg.get("allowed_values") or {}
    into = (tmpl or {}).get(spec["into"]) if spec.get("into") else tmpl
    for k, v in fields.items():
        ch = _choices(into.get(k)) if isinstance(into, dict) else None
        if ch and isinstance(v, str) and v not in ch:
            problems.append(f"{k}: not a value the form allows ({', '.join(ch)}): {v!r}")
        if isinstance(v, dict):
            sub_t = into.get(k) if isinstance(into, dict) else None
            for sk, sv in v.items():
                ch2 = _choices(sub_t.get(sk)) if isinstance(sub_t, dict) else None
                ch2 = ch2 or (allowed.get(sk) if isinstance(allowed.get(sk), list) else None)
                if ch2 and isinstance(sv, str) and sv not in ch2:
                    problems.append(f"{k}.{sk}: not a value the form allows ({', '.join(str(x) for x in ch2)}): {sv!r}")
        if k in TEXT_COLS and isinstance(v, str) and len(v.strip()) < lim["text"]:
            problems.append(f"{k}: the text says what was found in words ({lim['text']} characters or more)")
        if k in REASON_COLS + ("grounds",) and isinstance(v, str) and v.strip() and len(v.strip()) < lim["reason"]:
            problems.append(f"{k}: say it in words ({lim['reason']} characters or more)")
    return problems


def _fixed(v) -> bool:
    return isinstance(v, str) and v != "" and " | " not in v and not v.startswith("<")


def _defaults(tmpl: dict | None, fields: dict, spec: dict) -> dict:
    """The fixed values of the form (a kind the read sets, a part item) taken where the item does not give them; a placeholder is never taken."""
    if not isinstance(tmpl, dict):
        return fields
    out = dict(fields)
    for k, v in list(out.items()):      # a value takes the type the form gives the field (an id the form holds as a number stays a number)
        if isinstance(tmpl.get(k), int) and not isinstance(tmpl.get(k), bool) and isinstance(v, str) and re.fullmatch(r"-?\d+", v.strip()):
            out[k] = int(v)
    for k, v in tmpl.items():
        if k in out or k == spec.get("match"):
            continue
        if _fixed(v) and k in spec["fields"]:
            out[k] = v
        elif isinstance(v, dict) and spec["fields"].get(k) == "map":
            fixed = {a: b for a, b in v.items() if _fixed(b)}
            if fixed:
                out[k] = fixed
    for k, v in (tmpl or {}).items():
        if isinstance(v, dict) and spec["fields"].get(k) == "map" and isinstance(out.get(k), dict):
            out[k] = {**{a: b for a, b in v.items() if _fixed(b)}, **out[k]}
    return out


# ══ the command ═══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════
def _row_values(fields: dict) -> dict:
    text = next((fields[k] for k in TEXT_COLS if isinstance(fields.get(k), str)), None)
    reason = next((fields[k] for k in REASON_COLS if isinstance(fields.get(k), str)), None)
    occ = fields.get("occurrences")
    return {"text": text, "reason": reason, "observation": fields.get("observation") if isinstance(fields.get("observation"), int) else None,
            "basis": fields.get("basis"), "grounds": fields.get("grounds"), "kind": fields.get("kind"), "action": fields.get("action"),
            "verdict": fields.get("verdict"), "nature": fields.get("nature"),
            "occurrences": occ if isinstance(occ, str) else (",".join(str(x) for x in occ) if isinstance(occ, list) else None)}


def _norm(t) -> str:
    return re.sub(r"\s+", " ", (t or "").strip().lower())


def repeats(conn, pid: int, lim: dict) -> list[str]:
    """F5 (B:127): the free texts of a packet's staged items (every part of its unit, #2654) that stand more than `max_repeated_text` times, word for word."""
    seen: dict = {}
    unit = unit_packets(conn, packet(conn, pid))
    for aid, text, reason in conn.execute(f"SELECT id, text, reason FROM read_answer WHERE packet_id IN ({','.join('?' * len(unit))}) AND state='staged'", unit):
        for t in {_norm(text), _norm(reason)}:
            if len(t) >= lim["reason"]:
                seen.setdefault(t, []).append(aid)
    return [f"answers {', '.join(str(x) for x in ids)} give the same words: {t[:80]!r}" for t, ids in seen.items() if len(ids) > lim["repeat"]]


def stage(conn, run_id: str, pid, item: str, parent, sets: list[str], replace=None) -> dict:
    """Collection-Build.ps1 -Action Answer: check one answer item on its own and stage it in read_answer (or, with `replace`, stage it in
    place of a staged item, which is kept as superseded). Returns {id, packet, item}."""
    p = open_packet(conn, pid)
    spec_all = items_of(conn).get(p["command"])
    if spec_all is None:
        raise AnswerError(f"the reads of command {p['command']} have no answer items configured (cfg_setting {SETTING})")
    if item not in spec_all:
        raise AnswerError(f"item {item!r} is not an item of a {p['command']} answer; its items are: {', '.join(spec_all)}")
    spec = spec_all[item]
    pkg = p["package"]
    answer = pkg.get("answer") or {}
    fields = parse_fields(spec, sets, pkg)
    if spec.get("parent") and (parent is None or str(parent).strip() == ""):
        raise AnswerError(f"item {item} sits under a {spec['parent']}: give -Parent <{spec['parent']}>")
    if not spec.get("parent") and parent not in (None, ""):
        raise AnswerError(f"item {item} takes no -Parent")
    key_field = spec.get("key_field") if spec.get("dict") else spec.get("match")
    if key_field and key_field not in fields:
        raise AnswerError(f"item {item} names the {key_field} it answers: give '{key_field}=...'")
    lacking = [f for f in spec.get("required", []) if f not in fields]
    if lacking:
        raise AnswerError(f"item {item} gives {', '.join(lacking)}: each is required of this item")
    if spec["in"] == ".":
        tmpl = answer
    else:
        holder, key = _parent_list(answer, spec, parent)
        tmpl = None if spec.get("dict") else _template_item(holder, key, spec, fields)
    lim = _limits(conn)
    problems = _check_values(tmpl, fields, pkg, spec, lim) + _universal(conn, fields)
    vals = _row_values(fields)
    mine = {t for t in (_norm(vals["text"]), _norm(vals["reason"])) if len(t) >= lim["reason"]}
    for t in mine:      # F5 (B:127): a text already standing max_repeated_text times in the packet is refused
        holders = [aid for aid, text, reason in conn.execute("SELECT id, text, reason FROM read_answer WHERE packet_id=? AND state='staged' AND id!=?",
                                                              (p["id"], int(replace or 0))) if t in (_norm(text), _norm(reason))]
        if len(holders) >= lim["repeat"]:
            problems.append(f"the same words as answer(s) {', '.join(map(str, holders))}: {t[:80]!r} (each item is read and said in its own words)")
    if problems:
        raise AnswerError("the item is refused, nothing written:\n  " + "\n  ".join(problems))
    unit = unit_packets(conn, p)
    ref = spec.get("refers")      # #2654: an item naming an item staged on a part of the unit (a sense continued from an earlier part)
    if ref:
        rid = fields.get(ref["field"])
        hit = conn.execute(f"SELECT packet_id FROM read_answer WHERE id=? AND item=? AND state='staged' AND packet_id IN ({','.join('?' * len(unit))})",
                           [rid if isinstance(rid, int) else -1, ref["item"]] + unit).fetchone()
        if hit is None:
            raise AnswerError(f"the item is refused, nothing written:\n  {ref['field']} {rid!r} is not a staged {ref['item']} of this unit "
                              f"(packets {', '.join(map(str, unit))}): give the answer id AnswerList prints for it")
    if replace is not None:
        old = conn.execute("SELECT id, packet_id, item, parent, state FROM read_answer WHERE id=?", (int(replace),)).fetchone()
        if old is None or old[1] != p["id"] or old[4] != "staged":
            raise AnswerError(f"answer {replace} is not a staged item of packet {p['id']}: AnswerList -Packet {p['id']} lists them")
        if old[2] != item or str(old[3] or "") != str(parent or ""):
            raise AnswerError(f"answer {replace} is item {old[2]} under {old[3]!r}: a replacement is the same item under the same parent")
    elif key_field or spec["in"] == ".":
        for aid, q, f in conn.execute(f"SELECT id, packet_id, fields FROM read_answer WHERE packet_id IN ({','.join('?' * len(unit))}) AND item=? "
                                      "AND coalesce(parent,'')=? AND state='staged'", unit + [item, str(parent or "")]):
            if spec["in"] == "." or str(json.loads(f).get(key_field)) == str(fields.get(key_field)):
                if q == p["id"]:
                    raise AnswerError(f"this is answered already (answer {aid}): give -AnswerId {aid} to replace it")
                raise AnswerError(f"this is answered already (answer {aid} on packet {q}, another part of this unit): replace it there, "
                                  f"-Packet {q} -AnswerId {aid}")
    cur = conn.execute("INSERT INTO read_answer (packet_id, item, parent, seq, fields, text, reason, observation, basis, grounds, kind, action, verdict, nature, occurrences, "
                       "state, run_id) VALUES (?,?,?, (SELECT coalesce(max(seq),0)+1 FROM read_answer WHERE packet_id=?), ?,?,?,?,?,?,?,?,?,?,?, 'staged', ?)",
                       (p["id"], item, str(parent) if parent not in (None, "") else None, p["id"], json.dumps(fields, ensure_ascii=False), vals["text"], vals["reason"],
                        vals["observation"], vals["basis"], vals["grounds"], vals["kind"], vals["action"], vals["verdict"], vals["nature"], vals["occurrences"], run_id))
    new = cur.lastrowid
    if replace is not None:
        conn.execute("UPDATE read_answer SET state='superseded', superseded_by=? WHERE id=?", (new, int(replace)))
    return {"id": new, "packet": p["id"], "item": item}


def _sets_of(el) -> list[str]:
    """The fields of one item of -Items as 'field=value' strings: a list of them as -Set takes, or an object {field: value} (a list value
    is joined with commas, as a list field is given on -Set)."""
    s = el.get("set")
    if isinstance(s, list):
        return [str(x) for x in s]
    if isinstance(s, dict):
        return [f"{k}={','.join(str(x) for x in v) if isinstance(v, list) else ('true' if v is True else 'false' if v is False else v)}" for k, v in s.items()]
    raise AnswerError("each item gives `set`: an object {\"field\": \"value\"} or a list of 'field=value'")


def stage_many(conn, run_id: str, pid, raw: str) -> dict:
    """Collection-Build.ps1 -Action Answer -Items (#2637 L4): the items of a packet in one call, a JSON array of {item, parent?, set}. Each item
    goes through stage() exactly as one Answer call, in order, in its own savepoint: a refused item is rolled back alone and listed with its
    place, the others stay staged. Returns {packet, staged: [(n, item, id)], refused: [(n, item, reason)]}."""
    try:
        els = json.loads(raw)
    except ValueError as exc:
        raise AnswerError(f"-Items is not a JSON array: {exc}")
    if not isinstance(els, list) or not els or not all(isinstance(e, dict) for e in els):
        raise AnswerError("-Items is a JSON array of items, each {\"item\": ..., \"parent\": ... (where the item sits under one), \"set\": {...}}")
    p = open_packet(conn, pid)
    staged, refused = [], []
    for n, el in enumerate(els, 1):
        item = str(el.get("item") or "").strip()
        conn.execute("SAVEPOINT answer_item")
        try:
            if not item:
                raise AnswerError("`item` is required: the kind of answer item (the view of the packet lists them)")
            r = stage(conn, run_id, p["id"], item, el.get("parent"), _sets_of(el))
            conn.execute("RELEASE answer_item")
            staged.append((n, item, r["id"]))
        except AnswerError as exc:
            conn.execute("ROLLBACK TO answer_item")
            conn.execute("RELEASE answer_item")
            refused.append((n, item or "?", str(exc)))
    return {"packet": p["id"], "staged": staged, "refused": refused}


def withdraw(conn, pid, aid) -> dict:
    p = open_packet(conn, pid)
    r = conn.execute("SELECT id FROM read_answer WHERE id=? AND packet_id=? AND state='staged'", (int(aid), p["id"])).fetchone()
    if r is None:
        raise AnswerError(f"answer {aid} is not a staged item of packet {p['id']}: AnswerList -Packet {p['id']} lists them")
    conn.execute("UPDATE read_answer SET state='withdrawn' WHERE id=?", (r[0],))
    return {"id": r[0], "packet": p["id"]}


# ══ the answer the recorders take ═════════════════════════════════════════════════════════════════════════════════════════════════════
def _placeholder(el) -> bool:
    """An element of the form still as the read wrote it: every text empty or a list of choices, every id list empty or a <hint>."""
    if not isinstance(el, dict):
        return False
    for v in el.values():
        if isinstance(v, str) and v and " | " not in v and not v.startswith("<"):
            if v not in ("",):
                return False
    return any(isinstance(v, str) and (v == "" or " | " in v) for v in el.values())


def assemble(conn, pid) -> tuple[dict, dict]:
    """(the answer, the packet): the packet's answer form with its staged items put in place. A list whose elements the form names (an older
    observation, a ledger row, a surface) keeps the elements no item answers as the form wrote them, so the recorder names them as unanswered;
    a free list (readings, senses, findings, repairs) holds the staged items only."""
    p = packet(conn, pid)
    specs = items_of(conn).get(p["command"]) or {}
    answer = copy.deepcopy(p["package"].get("answer") or {})
    order = {k: i for i, k in enumerate(specs)}
    staged = sorted(((r[0], r[1], r[2], json.loads(r[3])) for r in conn.execute(
        "SELECT id, item, parent, fields FROM read_answer WHERE packet_id=? AND state='staged' ORDER BY seq, id", (p["id"],))),
        key=lambda x: (order.get(x[1], 99), x[0]))       # a finding before its read_back
    cleared = set()
    for aid, item, parent, fields in staged:
        spec = specs.get(item)
        if spec is None:
            continue
        if spec["in"] == ".":
            answer.update(fields)
            continue
        holder, key = _parent_list(answer, spec, parent)
        if spec.get("dict"):
            d = holder.get(key) if isinstance(holder.get(key), dict) else {}
            d = {k: v for k, v in d.items() if not str(k).startswith("<")}
            d[str(fields[spec["key_field"]])] = fields.get(spec["value_field"], "")
            holder[key] = d
            continue
        lst = holder.get(key) if isinstance(holder.get(key), list) else []
        m = spec.get("match")
        if m and not spec.get("add"):
            for i, el in enumerate(lst):
                if isinstance(el, dict) and str(el.get(m)) == str(fields.get(m)):
                    if spec.get("into"):
                        base = {k: v for k, v in (el.get(spec["into"]) or {}).items() if _fixed(v)}
                        el[spec["into"]] = {**base, **{k: v for k, v in fields.items() if k != m}}
                    else:
                        keep = {k: v for k, v in el.items() if k not in spec["fields"] or k == m}
                        keep = {k: v for k, v in keep.items() if not (isinstance(v, str) and (" | " in v or v.startswith("<")))}
                        lst[i] = {**keep, **_defaults(el, fields, spec), m: el[m]}      # the element keeps its own name as the form holds it
                    break
        else:
            tmpl = lst[0] if (id(holder), key) not in cleared and lst and isinstance(lst[0], dict) else None
            if (id(holder), key) not in cleared:
                holder["__tmpl__" + key] = tmpl
                lst = []
                cleared.add((id(holder), key))
            lst.append(_defaults(holder.get("__tmpl__" + key), fields, spec))
        holder[key] = lst
    for item, spec in specs.items():          # a free list no item answered loses its placeholder; a dict its <hint>
        if spec["in"] == "." or (spec.get("match") and not spec.get("add")):
            continue
        path = spec["in"].split(".")
        holders = [answer] if len(path) == 1 else [el for el in answer.get(path[0]) or [] if isinstance(el, dict)]
        for h in holders:
            v = h.get(path[-1])
            if isinstance(v, list) and (id(h), path[-1]) not in cleared:
                h[path[-1]] = [x for x in v if not _placeholder(x)]
            elif isinstance(v, dict):
                h[path[-1]] = {k: x for k, x in v.items() if not str(k).startswith("<")}
    _strip(answer)
    return answer, p


def _merge_into(out: dict, a: dict, specs: dict) -> None:
    """#2654: join the answer of one part into the answer of the unit. A list the form names by a field (an older observation, a sense to
    enrich) keeps one element per name, an answered one before one still as the form wrote it; a free list (senses, findings) takes every item;
    a map takes every entry; a top-level value is taken where the unit has none yet."""
    named = {sp["in"]: sp["match"] for sp in specs.values() if sp.get("match") and not sp.get("add") and "." not in sp["in"]}
    for k, v in a.items():
        if k not in out:
            out[k] = copy.deepcopy(v)
            continue
        o = out[k]
        if isinstance(v, list) and isinstance(o, list):
            m = named.get(k)
            if not m:
                o.extend(copy.deepcopy(v))
                continue
            for el in v:
                i = next((j for j, x in enumerate(o) if isinstance(x, dict) and isinstance(el, dict) and str(x.get(m)) == str(el.get(m))), None)
                if i is None:
                    o.append(copy.deepcopy(el))
                elif _placeholder(o[i]) and not _placeholder(el):
                    o[i] = copy.deepcopy(el)
        elif isinstance(v, dict) and isinstance(o, dict):
            o.update(copy.deepcopy(v))
        elif not _fixed(o) and _fixed(v):
            out[k] = v


def assemble_unit(conn, pid) -> tuple[dict, dict]:
    """(the answer of the whole unit, the packet): for a packet that is one part of a unit served in parts (#2654, B:139), the answers of
    every part joined into one, with each continuation (an item that `refers` to an item staged on a part) added to the item it names; for
    any other packet, assemble() alone. The Record and CheckAnswer of any part take the unit whole."""
    p = packet(conn, pid)
    unit = unit_packets(conn, p)
    specs = items_of(conn).get(p["command"]) or {}
    if len(unit) == 1 and not any(sp.get("refers") for sp in specs.values()):
        return assemble(conn, pid)
    free = [(item, sp["in"]) for item, sp in specs.items() if not sp.get("match") and not sp.get("refers") and not sp.get("dict") and sp["in"] not in (".",) and "." not in sp["in"]]
    out, order = None, []
    for q in unit:
        a, _ = assemble(conn, q)
        for item, key in free:      # the staged items of a free list, in the order assemble() places them, so a continuation finds its item
            mine = [(key, r[0]) for r in conn.execute("SELECT id FROM read_answer WHERE packet_id=? AND item=? AND state='staged' ORDER BY id", (q, item))]
            if not mine and isinstance(a.get(key), list):
                a[key] = []      # a part with no item of a free list adds nothing to it: the form's pattern element is not an answer
            order += mine
        if out is None:
            out = copy.deepcopy(a)
        else:
            _merge_into(out, a, specs)
    for item, sp in specs.items():
        ref = sp.get("refers")
        if not ref:
            continue
        out.pop(sp["in"], None)
        target = specs[ref["item"]]["in"]
        pos = [aid for key, aid in order if key == target]
        for fid, f in conn.execute(f"SELECT id, fields FROM read_answer WHERE item=? AND state='staged' AND packet_id IN ({','.join('?' * len(unit))}) ORDER BY id",
                                   [item] + unit):
            fields = json.loads(f)
            rid = fields.get(ref["field"])
            if rid not in pos or pos.index(rid) >= len(out.get(target) or []):
                raise AnswerError(f"answer {fid} continues {ref['item']} {rid}, which is not a staged {ref['item']} of this unit")
            el = out[target][pos.index(rid)]
            for k, v in fields.items():
                if k != ref["field"] and isinstance(v, list):
                    el[k] = list(el.get(k) or []) + v
    return out, p


def _strip(node) -> None:
    if isinstance(node, dict):
        for k in [k for k in node if str(k).startswith(("__tmpl__", "_confirmed"))]:
            del node[k]
        for v in node.values():
            _strip(v)
    elif isinstance(node, list):
        for v in node:
            _strip(v)


def whole_checks(conn, pid) -> list[str]:
    """The checks of the whole answer the recorders do not make: F5, a text repeated across the packet's items (B:127)."""
    return [f"{x} (each item is read and said in its own words)" for x in repeats(conn, int(pid), _limits(conn))]


def listing(conn, pid) -> list[str]:
    """AnswerList: what is staged, and what the packet asks for that is still unanswered, by parent."""
    p = packet(conn, pid)
    specs = items_of(conn).get(p["command"]) or {}
    answer = p["package"].get("answer") or {}
    rows = conn.execute("SELECT id, item, parent, fields, state FROM read_answer WHERE packet_id=? ORDER BY seq, id", (p["id"],)).fetchall()
    unit = unit_packets(conn, p)
    others = []
    if len(unit) > 1:      # #2654: a part names the other parts of its unit and what each holds staged
        for q in unit:
            n = conn.execute("SELECT count(*) FROM read_answer WHERE packet_id=? AND state IN ('staged','recorded')", (q,)).fetchone()[0]
            others.append(f"  part {unit.index(q) + 1} of {len(unit)}: packet {q}, {n} item(s) staged" + (" (this packet)" if q == p["id"] else ""))
    staged = [(r[0], r[1], r[2], json.loads(r[3])) for r in rows if r[4] in ("staged", "recorded")]
    out = [f"packet {p['id']} -- {p['command']} {p['collection']}" + (f" / {p['subgroup']}" if p["subgroup"] else "") + (f" ({p['scope']})" if p["scope"] else "")
           + f" -- {p['state']}; {len(staged)} item(s) staged, {len(rows) - len(staged)} replaced or withdrawn"]
    for aid, item, parent, d in staged:
        lead = next((f"{k}={d[k]}" for k in ("observation", "ledger_id", "key", "name", "surface", "sense", "action", "verdict", "disposition") if k in d), "")
        txt = next((d[k] for k in TEXT_COLS + REASON_COLS if isinstance(d.get(k), str)), "")
        out.append(f"  answer {aid}: {item}" + (f" under {parent}" if parent else "") + (f" {lead}" if lead else "") + (f" -- {txt[:90]}" if txt else ""))
    missing = []
    for item, spec in specs.items():
        m = spec.get("match")
        path = spec["in"].split(".")
        if spec["in"] == "." or spec.get("dict"):
            continue
        holders = [(None, answer)] if len(path) == 1 else [(el.get(spec["parent"]), el) for el in answer.get(path[0]) or [] if isinstance(el, dict)]
        for par, h in holders:
            if m and not spec.get("add"):
                for el in h.get(path[-1]) or []:
                    if isinstance(el, dict) and not any(r[1] == item and str(r[2] or "") == str(par or "") and str(r[3].get(m)) == str(el.get(m)) for r in staged):
                        missing.append(f"  {item}" + (f" under {par}" if par is not None else "") + f": {m}={el.get(m)}")
            elif not spec.get("optional") and not any(r[1] == item and str(r[2] or "") == str(par or "") for r in staged):
                missing.append(f"  {item}" + (f" under {par}" if par is not None else "") + ": none staged")
    out.append(f"still unanswered: {len(missing)}")
    if others:
        out += ["the unit is served in parts; CheckAnswer and the Record of any part take every part together:"] + others
    return out + missing


def done(conn, pid, run_id: str) -> list[str]:
    """After the Record of a packet: the packet and its staged items recorded; its view moved to the archive folder beside it."""
    moved = []
    for q in unit_packets(conn, packet(conn, pid)):      # #2654: every part of a unit served in parts is recorded with it
        p = packet(conn, q)
        conn.execute("UPDATE read_packet SET state='recorded', recorded_at=strftime('%Y-%m-%dT%H:%M:%SZ','now'), recorded_run_id=? WHERE id=?", (run_id, p["id"]))
        conn.execute("UPDATE read_answer SET state='recorded' WHERE packet_id=? AND state='staged'", (p["id"],))
        mine = []
        for v in p["views"]:
            src = pathlib.Path(v)
            if src.exists():
                dst = src.parent / "archive" / src.name
                dst.parent.mkdir(parents=True, exist_ok=True)
                src.replace(dst)
                mine.append(dst.as_posix())
        if mine:
            conn.execute("UPDATE read_packet SET views=? WHERE id=?", (json.dumps(mine), p["id"]))
        moved += mine
    return moved


def how_to(conn, command: str, pid=None) -> list[str]:
    """The answer items of a read, for its view: each item, its parent and fields, with the command that stages it."""
    specs = items_of(conn).get(command) or {}
    n = pid if pid is not None else "<packet>"
    out = []
    for item, spec in specs.items():
        if isinstance(spec["fields"], dict):
            f = ", ".join(f"{k} ({v})" for k, v in spec["fields"].items())
            ex = ",".join(f"'{k}=...'" for k in list(spec["fields"])[:3])
        else:
            f, ex = "action, and the parameters the packet lists for that action (validation_actions)", "'action=...','observation=...'"
        par = f" -Parent <{spec['parent']}>" if spec.get("parent") else ""
        out.append(f"- {item}: {spec.get('note', '')} Fields: {f}.\n  Collection-Build.ps1 -Action Answer -Packet {n} -Item {item}{par} -Set {ex}\n")
    out.append(f"\nEvery item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: "
               f"Collection-Build.ps1 -Action Answer -Packet {n} -Items '[{{\"item\":\"<item>\",\"parent\":\"<where it sits under one>\",\"set\":{{\"<field>\":\"<value>\"}}}}, ...]' "
               f"(one JSON array in single quotes; an apostrophe in a value is doubled)\n")
    return out
