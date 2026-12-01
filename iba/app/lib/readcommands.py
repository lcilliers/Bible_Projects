"""readcommands.py -- one command for each read of the layered reading of a collection (escalation #2538; design outputs/escalation/2538-read-commands-design-v1-20261125.md).

Researcher, 2026-11-25: "you need to build each sub process as a separate command, which feeds you with exactly the instruction to read, and what to do with it. The next command then
picks up the result from the database and do the same".

Every read has two halves. `read_<x>` writes ONE package for the reader: the instruction for this read (cfg_setting layer.read_types.<x>: what to read, how, what to write; the rules it
keeps are named there by key and their text is read live from cfg_method_rule, never copied), only the data of this unit, pulled from the database by indexed lookups in chunks, and the
answer template. `record_<x>` takes the filled answer, checks it whole and writes it in one transaction through the recorder of the layered reading (layerreading.record, every check of
the recorder applies), validates the unit's ledger rows (layerreading.check) and names the next command. The next command reads only the database. The reader is Claude in a session
(cfg_method_rule CP-08); no model is called here.

Built so far: the words (step S1, item word-sense; specification v5 section B1), with the older observations on each word's occurrences shown in the package (RW-09) and answered in
the same record (RW-13: the recorder refuses a word whose older observations are not answered); the senses (step 1.1, item group-definition; section B2), the whole subgroup in one
package: its B1 observations, each with the occurrences it holds, gathered by the reader into senses that carry them (`carries`), a B1 observation split between senses by naming its
occurrences, the occurrences no B1 observation holds (function words of a phrase surface) named with the readings of their verse; the enrichment
(step 1.2, item strong-enrichment), one package per subgroup: each 1.1 sense with its codes, and the lexicon of every code (the three sources, cut to lexicon_chars); one
enrichment for each sense, taking the sense's occurrences; the structure (step 2.1, items double-meaning, qualifier, entity, direction, pairing), one item at a time in batches of
rows, the verses of the package once with their stored structure in compact lines, the subgroup's 1.1 senses once; the sweep and the evidence validation (the gates of 2.1); the elements (step 3.1, one package
per subgroup); the behaviours (step 3.2, item collection-gathering; one package for the collection: every inner-being observation of it, each whole with its subgroups and
occurrences, recorded whole through layerinner.record). Step 3.3 (ReadMatches) and the validation after stage 4 wait for every collection to be complete (researcher 2026-11-26).
"""
from __future__ import annotations

import datetime
import json
import pathlib
import re
import time

from . import layerloop
from . import layerreading as lr
from . import refusalrules
from . import scanguard as sg


class ReadError(Exception):
    """A usage or limit problem; routed as 'refused' and nothing is written."""


class ReadNext(ReadError):
    """Not a fault: the unit is read (or has nothing to read, or comes after another step) and the message names the next command. The handlers
    return it as ok and keep what the gate answered; it is never a refusal and never logged in read_failure (#2637 X5, catalogue K7)."""


def settings(cfg) -> dict:
    v = cfg.required_setting("layer.read_types")
    return json.loads(v) if isinstance(v, str) else v


def _check_written(conn, cfg, run_id: str, name: str, gname: str | None, prechecked: bool = False) -> dict:
    """The validation a Record runs after it writes: only the ledger rows this run answered (their run_id), and for a stage-4 record without running check_row again
    (layerinner.record has passed them through it in this transaction). Researcher 2026-11-26 (#2538): "do not run validation twice ... highly efficient and targeted"."""
    cid, _ = lr.ci._collection(conn, name)
    mine = {r[0] for r in conn.execute("SELECT id FROM collection_layer_item WHERE collection_id=? AND run_id=? AND deleted=0", (cid, run_id))}
    return lr.check(conn, cfg, run_id, name, subgroup=gname, only=mine, prechecked=mine if prechecked else None)


def _slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-")


# CheckAnswer (#2637 X3): the Record function of each read, by the `command` its answer names
CHECKS = {"ReadReview": "record_review", "ReadWords": "record_words", "ReadSenses": "record_senses", "ReadEnrichment": "record_enrichment", "ReadStructure": "record_structure",
          "ReadSweep": "record_sweep", "ReadEvidence": "record_evidence", "ReadElements": "record_elements", "ReadBehaviours": "record_behaviours"}

_HEADS = ("the file is refused, nothing written; problems:", "the answer is refused whole, nothing written:")


def _lines(text) -> list[str]:
    """The problem lines of a refusal, its heading taken off."""
    out = []
    for ln in str(text).split("\n"):
        ln = ln.strip()
        for h in _HEADS:
            if ln.startswith(h):
                ln = ln[len(h):].strip()
        if ln:
            out.append(ln)
    return out


def _faults(errors: list, collect: bool, write):
    """The checks of a Record command around its write (#2637 X3). Without collect: the answer's own problems refuse it before the recorder runs,
    and a refusal of the recorder is passed on as it is. With collect (CheckAnswer): the recorder runs anyway on what the answer's own checks let
    through, and every problem of both is listed in one refusal. `write` is None where nothing is left to write."""
    if errors and not collect:
        raise ReadError("the answer is refused whole, nothing written:\n  " + "\n  ".join(errors))
    r, more = None, []
    if write is not None:
        try:
            r = write()
        except (lr.LayerError, ReadError) as exc:
            if not collect:
                raise ReadError(str(exc))
            more = _lines(exc)
    if errors or more:
        raise ReadError("the answer is refused whole, nothing written:\n  " + "\n  ".join(errors + more))
    return r


def _cell(v) -> str:
    return v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)


def _field(x: str, y, pad: str = "  ") -> str:
    """One field of an element: a list of objects one object to a line, so no line runs long (#2637 v17)."""
    if isinstance(y, list) and y and all(isinstance(e, dict) for e in y):
        return f"{pad}{x}:\n" + "".join(f"{pad}  - {_cell(e)}\n" for e in y)
    return f"{pad}{x}: {_cell(y)}\n"


def _verse_block(v: dict) -> str:
    return f"    - {v.get('reference')}: {v.get('text', '')}\n" + "".join(f"      {w}\n" for w in v.get("words") or [])


def view(conn, pkg: dict) -> list[str]:
    """#2637 X1, design v2 F3: the readable view of a package: the instruction, what is refused by rule, the text of each rule, then the data,
    each element one block (one field to a line) holding the verses it names, and how to answer it (the Answer command, readanswer.how_to).
    Split into parts of at most cfg_setting layer.read_types limits.view_max_chars, never inside a block."""
    from . import readanswer
    lim = settings_of(conn)["limits"]["view_max_chars"]
    ins = pkg.get("instruction") or {}
    head = f"# {pkg.get('command')} -- {pkg.get('collection')}" + (f" / {pkg['subgroup']}" if pkg.get("subgroup") else "") + f" -- step {pkg.get('step')}" \
        + (f" -- packet {pkg['packet']}" if pkg.get("packet") else "") + "\n\n"
    part = pkg.get("part")
    if isinstance(part, dict) and part.get("packets"):      # #2654 (B:139)
        head += (f"**Part {part['k']} of {part['n']}** of this unit: its package is {part.get('unit_chars')} characters, over the limit of {part.get('limit')} "
                 f"(cfg_setting layer.read_types package_max_chars), so it is served in {part['n']} parts, packets {', '.join(map(str, part['packets']))}. "
                 f"Judge this part on its own and answer on its packet the elements it shows; nothing is carried from another part. Senses alike across "
                 f"parts stay as they are: they are pulled together at the inner-being steps (3.1, 3.2; #2654 v8). A finding of 3.1 or 3.2 may rest on "
                 f"what another part shows. CheckAnswer and the Record take any one of the packets and check and record the whole unit, once every part "
                 f"is answered.\n\n")
    ref = pkg.get("rules")
    if ref:      # #2637 L3: the instruction is in the rules file of the read, read once; the packet carries only the pointer
        lines = [head, "## The rules of this read\n\n", f"Read once, before the first packet of this read in a session: {ref['file']} (rules version {ref['version']}). "
                 "Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and "
                 "CheckAnswer and the Record refuse a packet served under an older one.\n"]
    else:
        lines = [head] + instruction_lines(ins)
    verses = {v["reference"]: v for v in pkg.get("verses") or [] if isinstance(v, dict) and v.get("reference")}
    placed = set()
    for k, v in pkg.items():
        if k in ("instruction", "answer", "command", "collection", "subgroup", "step", "packet", "verses", "rules", "part"):
            continue
        lines.append(f"\n## {k}\n\n")
        if isinstance(v, list):
            for it in v:
                if isinstance(it, dict) and it:
                    fields = list(it.items())
                    block = f"- {fields[0][0]}: {_cell(fields[0][1])}\n" + "".join(_field(x, y) for x, y in fields[1:])
                    refs = [r for r in (it.get("verses") or []) if isinstance(r, str) and r in verses]
                    if refs:      # F3: the element with the verses it names, so it is read whole in one place
                        block += "  the verses, with their stored structure:\n" + "".join(_verse_block(verses[r]) for r in refs)
                        placed |= set(refs)
                    lines.append(block)
                else:
                    lines.append(f"- {_cell(it)}\n")
        elif isinstance(v, dict):
            lines += [f"- {x}: {_cell(y)}\n" for x, y in v.items()]
        else:
            lines.append(_cell(v) + "\n")
    rest = [r for r in verses if r not in placed]
    if rest:
        lines.append("\n## verses\n\n")
        lines += [_verse_block(verses[r]) for r in rest]
    lines += ["\n## How to answer (each item through the Answer command; nothing is written by hand)\n\n"]
    lines += readanswer.how_to(conn, pkg.get("command"), pkg.get("packet"))
    if pkg.get("packet"):
        rec = {"GroupPull": "GroupRecord"}.get(pkg.get("command"), "Record" + str(pkg.get("command"))[len("Read"):])
        lines += [f"\nWhat is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet {pkg['packet']}\n",
                  f"Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet {pkg['packet']}\n",
                  f"Then: Collection-Build.ps1 -Action {rec} -Packet {pkg['packet']}\n"]
    lines += ["\nThe answer form the items fill (for reference; it is assembled from the items):\n\n```json\n", json.dumps(pkg.get("answer"), ensure_ascii=False, indent=1), "\n```\n"]
    parts, cur = [], ""
    for ln in lines:
        if cur and len(cur) + len(ln) > lim:
            parts.append(cur)
            cur = head + f"(continued, part {len(parts) + 1})\n\n"
        cur += ln
    return parts + [cur]


def settings_of(conn) -> dict:
    return json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.read_types'").fetchone()[0])


OLDER_LISTS = ("older", "older_inner_being", "older_unsettled")


def _mark_classes(conn, pkg: dict) -> None:
    """#2637 C7: each older observation a packet shows is marked with its class where its text matches one (cfg_setting layer.read_types
    older_classes: process notes, pointer notes, count notes, table fragments, headings, a bare label with a quote), with the action the class
    usually takes. The mark is a pointer for the reader, who confirms it or answers otherwise; nothing is decided by it."""
    classes = settings_of(conn).get("older_classes") or []
    if not classes:
        return
    pats = [(c, re.compile(c["pattern"])) for c in classes]

    def walk(node):
        if isinstance(node, dict):
            for k, v in node.items():
                if k in OLDER_LISTS and isinstance(v, list):
                    for o in v:
                        if isinstance(o, dict) and "observation" in o and isinstance(o.get("text"), str):
                            hit = next((c for c, p in pats if p.search(o["text"])), None)
                            if hit:
                                o["class"] = f"{hit['class']} (usually {hit['action']}: {hit['why']})"
                elif k != "answer":
                    walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)
    walk(pkg)


def instruction_lines(ins: dict) -> list[str]:
    """The instruction of a read as the reader reads it: what to do, what is refused by rule, the limits and the text of each rule."""
    lines = ["## What to do\n\n", ins.get("what", "") + "\n\n", "Read:\n"] + [f"- {x}\n" for x in ins.get("read", [])]
    lines += ["\nWrite:\n"] + [f"- {x}\n" for x in ins.get("write", [])]
    lines += ["\n## Refused when (by rule)\n\n"] + [f"- {k}: {'; '.join(v)}\n" for k, v in (ins.get("refused_when") or {}).items()]
    lines += ["\n## Limits\n\n"] + [f"- {k}: {v}\n" for k, v in (ins.get("limits") or {}).items()]
    lines += ["\n## The rules\n\n"] + [f"- {r['rule']}: {r['text']}\n" for r in ins.get("keep", [])]
    return lines


def rules_version(ins: dict) -> str:
    """#2637 L3: the version of a read's instruction, a hash of it: the same rules give the same version."""
    import hashlib
    return hashlib.sha256(json.dumps(ins, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:10]


def current_instruction(conn, command: str) -> dict | None:
    """The instruction a read of `command` would carry now (None for a command that is not a read of layer.read_types)."""
    rt = next((v for v in settings_of(conn).values() if isinstance(v, dict) and v.get("command") == command), None)
    return instruction(conn, rt) if rt else None


def rules_stale(conn, pkg: dict) -> str | None:
    """#2637 L3: where a packet's rules are no longer current (its rules version differs from the instruction its read carries now), the two
    versions as text; None while they are current."""
    ref = pkg.get("rules")
    if not ref:
        return None
    now = current_instruction(conn, pkg.get("command"))
    if now is None or rules_version(now) == ref["version"]:
        return None
    return f"version {ref['version']}, now {rules_version(now)}"


def _rules_file(conn, path: pathlib.Path, pkg: dict) -> dict | None:
    """#2637 L3: the rules file of the package's read, <working dir>/<layer.run_output rules_dir>/rules-<command>-<version>.md, written once for each version."""
    ins = pkg.get("instruction")
    row = conn.execute("SELECT value FROM cfg_setting WHERE key='layer.run_output' AND inactive=0").fetchone()
    sub = json.loads(row[0]).get("rules_dir") if row else None
    if not ins or not sub:      # without cfg_setting layer.run_output rules_dir, the view carries the instruction itself
        return None
    v = rules_version(ins)
    rf = path.parent / sub / f"rules-{str(pkg.get('command')).lower()}-{v}.md"
    if not rf.exists():
        rf.parent.mkdir(parents=True, exist_ok=True)
        rf.write_text("".join([f"# The rules of {pkg.get('command')} -- version {v}\n\n"] + instruction_lines(ins)), encoding="utf-8")
    return {"file": rf.as_posix(), "version": v}


def _write(conn, path: pathlib.Path, pkg: dict, run_id: str | None = None) -> int:
    """#2637 design v2 F1: the package is kept in read_packet (what the Answer and Record commands read; no JSON file is written) and its
    readable view is written for the reader: <name>.md, or <name>-part-<n>.md where it is split. Returns the packet id."""
    from . import readanswer
    _mark_classes(conn, pkg)
    pid = readanswer.record_packet(conn, pkg, [], run_id)
    pkg["packet"] = pid
    ref = _rules_file(conn, path, pkg)
    if ref:
        pkg["rules"] = ref
    parts = view(conn, pkg)
    paths = [path.with_suffix(".md") if len(parts) == 1 else path.with_name(f"{path.stem}-part-{i}.md") for i in range(1, len(parts) + 1)]
    for p, text in zip(paths, parts):
        p.write_text(text, encoding="utf-8")
    conn.execute("UPDATE read_packet SET package=?, views=? WHERE id=?", (json.dumps(pkg, ensure_ascii=False), json.dumps([p.as_posix() for p in paths]), pid))
    return pid


# ══ #2654 (B:139): a package over its limit is served in parts ═══════════════════════════════════════════════════════════════════════
def _reads_rules_file(conn) -> bool:
    row = conn.execute("SELECT value FROM cfg_setting WHERE key='layer.run_output' AND inactive=0").fetchone()
    return bool(row and json.loads(row[0]).get("rules_dir"))


def data_chars(conn, pkg: dict) -> int:
    """The size of a package as the reader reads it in its packet (#2654): every part of it but its instruction where the instruction is in
    the rules file of the read, read once (cfg_setting layer.run_output rules_dir), and but the measure itself."""
    drop = {"measured"} | ({"instruction"} if _reads_rules_file(conn) else set())
    return len(json.dumps({k: v for k, v in pkg.items() if k not in drop}, ensure_ascii=False))


def _scalars(node, out: set) -> set:
    """Every value a part's items name (ids, references, codes; a 'word|code' gives the code too), so what follows them can be found."""
    if isinstance(node, dict):
        for v in node.values():
            _scalars(v, out)
    elif isinstance(node, list):
        for v in node:
            _scalars(v, out)
    elif isinstance(node, (int, str)) and not isinstance(node, bool):
        out.add(str(node))
        if isinstance(node, str) and "|" in node and " | " not in node:
            out.add(node.rpartition("|")[2])
    return out


def _part(pkg: dict, spec: dict, chunk: list, named: dict) -> dict:
    """One part of a package: the package with each divided list cut to the chunk's items, each following list (verses, occurrences) and each
    following map (the meaning by code) cut to what the chunk's items name, and the answer form cut to the elements the part shows."""
    divide = spec["divide"]
    follow = [tuple(x) for x in spec.get("follow") or []]
    part = {k: v for k, v in pkg.items() if k not in ("answer", "measured")}
    for k in divide:
        if isinstance(pkg.get(k), list):
            part[k] = [el for kk, el in chunk if kk == k]
    sc = _scalars([el for kk, el in chunk if kk in divide], set())
    for fk, ff in follow:
        if isinstance(pkg.get(fk), list):
            sel = [el for el in pkg[fk] if str(el.get(ff)) in sc or any(el is x for kk, x in chunk if kk == fk)]
            part[fk] = sel
            sc = _scalars(sel, sc)
    for dk in spec.get("follow_keys") or []:
        if isinstance(pkg.get(dk), dict):
            part[dk] = {k: v for k, v in pkg[dk].items() if k in sc}
    ans = dict(pkg.get("answer") or {})
    for key, m in named.items():      # an element of the form named by a field (an older observation, a sense to enrich) is answered on the part that shows it
        if isinstance(ans.get(key), list):
            ans[key] = [el for el in ans[key] if not isinstance(el, dict) or str(el.get(m)) in sc]
    part["answer"] = ans
    return part


def split_package(conn, pkg: dict, spec: dict, limit: int) -> list[dict]:
    """#2654 (B:139): the parts of a package over its limit. The researcher, 2026-11-30: "if it is > 100000 split it in two, if it is > 200000
    split it in 3": n = ceil(size / limit) parts, the items of the divided lists taken in their order and never cut, each part about one n-th
    of the whole; a part still over the limit (what follows its items) gives one part more. A single item over the limit with what it needs is
    refused, named (PC-06)."""
    from . import readanswer
    import math
    specs = readanswer.items_of(conn).get(pkg.get("command")) or {}
    named = {sp["in"]: sp["match"] for sp in specs.values() if sp.get("match") and not sp.get("add") and "." not in sp["in"]}
    items = [(k, el) for k in spec["divide"] if isinstance(pkg.get(k), list) for el in pkg[k]]
    whole = _scalars([el for _, el in items], set())      # a following element no divided item names (a verse no observation covers) is divided itself
    for fk, ff in [tuple(x) for x in spec.get("follow") or []]:
        if isinstance(pkg.get(fk), list):
            items += [(fk, el) for el in pkg[fk] if str(el.get(ff)) not in whole]
            whole = _scalars([el for el in pkg[fk] if str(el.get(ff)) in whole], whole)
    if len(items) < 2:
        raise ReadError(f"the {pkg.get('command')} package of {pkg.get('subgroup') or pkg.get('collection')!r} is {data_chars(conn, pkg)} characters, more than {limit} "
                        f"(cfg_setting layer.read_types package_max_chars), and holds one item that cannot be divided; nothing is written")
    cost = [len(json.dumps(el, ensure_ascii=False)) + 2 for _, el in items]
    n = max(2, math.ceil(data_chars(conn, pkg) / limit))
    while n <= len(items):
        target = sum(cost) / n
        chunks, cur, size = [], [], 0
        for it, c in zip(items, cost):
            if cur and size + c > target and len(chunks) < n - 1:
                chunks.append(cur)
                cur, size = [], 0
            cur.append(it)
            size += c
        chunks.append(cur)
        parts = [_part(pkg, spec, ch, named) for ch in chunks]
        over = [(i, data_chars(conn, x)) for i, x in enumerate(parts) if data_chars(conn, x) > limit]
        if not over:
            return parts
        single = [i for i, _ in over if len(chunks[i]) == 1]
        if single:
            k, el = chunks[single[0]][0]
            name = next((f"{f} {el[f]}" for f in ("observation", "sense", "reference", "name", "ledger_id") if isinstance(el, dict) and f in el), k)
            raise ReadError(f"the {pkg.get('command')} package of {pkg.get('subgroup') or pkg.get('collection')!r} is served in parts, but one item ({k}: {name}) is "
                            f"{dict(over)[single[0]]} characters with what it needs, more than {limit} (cfg_setting layer.read_types package_max_chars); it cannot "
                            f"be divided; nothing is written")
        n += 1
    raise ReadError(f"the {pkg.get('command')} package of {pkg.get('subgroup') or pkg.get('collection')!r} could not be divided within {limit} characters "
                    f"(cfg_setting layer.read_types package_max_chars); nothing is written")


def _serve(conn, path: pathlib.Path, pkg: dict, rt: dict, run_id: str) -> list[int]:
    """Write a package whole, or in parts where it is over its limit (#2654, B:139: never refused for size alone). Each part is its own
    packet, view and answer form; the packets of the unit name each other, and CheckAnswer and the Record of any part take them together
    (readanswer.assemble_unit). Returns the packet ids."""
    limit = rt["package_max_chars"]
    chars = data_chars(conn, pkg)
    pkg.setdefault("measured", {})["package_chars"] = chars
    if chars <= limit:
        return [_write(conn, path, pkg, run_id)]
    if not (rt.get("parts") or {}).get("divide"):
        raise ReadError(f"the {pkg.get('command')} package of {pkg.get('subgroup') or pkg.get('collection')!r} is {chars} characters, more than {limit} "
                        f"(cfg_setting layer.read_types package_max_chars), and its read names no parts to divide it by; nothing is written")
    parts = split_package(conn, pkg, rt["parts"], limit)
    n = len(parts)
    ids = []
    for k, part in enumerate(parts, 1):
        part["part"] = {"k": k, "n": n, "unit_chars": chars, "limit": limit}
        part["measured"] = {"package_chars": data_chars(conn, part), "unit_chars": chars, "seconds": (pkg.get("measured") or {}).get("seconds")}
        ids.append(_write(conn, path.with_name(f"{path.stem}-part{k}of{n}{path.suffix}"), part, run_id))
    for k, (pid, part) in enumerate(zip(ids, parts), 1):      # every part names every packet of the unit; its view is written again to say so
        part["part"]["packets"] = ids
        views = json.loads(conn.execute("SELECT views FROM read_packet WHERE id=?", (pid,)).fetchone()[0] or "[]")
        for v in views:
            pathlib.Path(v).unlink(missing_ok=True)
        texts = view(conn, part)
        base = path.with_name(f"{path.stem}-part{k}of{n}{path.suffix}")
        paths = [base.with_suffix(".md") if len(texts) == 1 else base.with_name(f"{base.stem}-view-{i}.md") for i in range(1, len(texts) + 1)]
        for pth, text in zip(paths, texts):
            pth.write_text(text, encoding="utf-8")
        conn.execute("UPDATE read_packet SET package=?, views=? WHERE id=?", (json.dumps(part, ensure_ascii=False), json.dumps([x.as_posix() for x in paths]), pid))
    return ids


def instruction(conn, rt: dict) -> dict:
    """The instruction of one read: its own steps from config, and the text of each rule it keeps, read now from cfg_method_rule, or from cfg_behaviour_rule for a
    rule named B:<id> (a behaviour rule a read depends on, such as B:72, the meaning of the routes of a party finding; #2576). A rule that is missing or inactive refuses."""
    keep, missing = [], []
    for code in rt["rules"]:
        if str(code).startswith("B:"):
            r = conn.execute("SELECT 'B:' || id || ' ' || rule_key, rule_text FROM cfg_behaviour_rule WHERE active=1 AND id=?", (int(str(code)[2:]),)).fetchone()
        else:
            r = conn.execute("SELECT rule_key, rule_text FROM cfg_method_rule WHERE active=1 AND (rule_key=? OR rule_key LIKE ?)", (code, code + " %")).fetchone()
        if r is None:
            missing.append(code)
        else:
            keep.append({"rule": r[0], "text": r[1]})
    if missing:
        raise ReadError(f"the read names rule(s) not active in cfg_method_rule: {', '.join(missing)} (cfg_setting layer.read_types)")
    # #2637 X4: what the record and the gates of this read refuse, by rule (cfg_setting layer.refusals); each rule's text is in `keep`
    types = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.read_types'").fetchone()[0])
    read = next((k for k, v in types.items() if isinstance(v, dict) and v.get("command") and v.get("command") == rt.get("command")), None)
    refusals = refusalrules.for_read(refusalrules.load(conn), read) if read else {}
    lay = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.reading'").fetchone()[0])
    oi = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='reading.observation_items'").fetchone()[0])
    limits = {"grounds and every reason: characters at least": lay["min_reason_chars"], "observation text: characters at least": lay["min_text_chars"],
              "consecutive verse words a text may copy, at most": oi["max_verse_words_copied"]}      # the numbers the recorder applies (#2637 v20 K6)
    return {"what": rt["what"], "read": rt["read"], "write": rt["write"], "keep": keep, "refused_when": refusals, "limits": limits,
            "not_in_this_read": rt.get("not_in_this_read", "")}


def _subgroup(conn, name: str, subgroup: str) -> tuple[int, int, str]:
    c = conn.execute("SELECT id, name FROM collection WHERE deleted=0 AND lower(name)=?", (name.strip().lower(),)).fetchone()
    if c is None:
        raise ReadError(f"no live collection {name!r}")
    g = conn.execute("SELECT id, name FROM collection_subgroup WHERE collection_id=? AND deleted=0 AND lower(name)=?", (c[0], subgroup.strip().lower())).fetchone()
    if g is None:
        raise ReadError(f"collection {c[1]!r} has no live subgroup {subgroup!r}")
    return c[0], g[0], g[1]


def _word_rows(conn, cid: int, gid: int, step: str, item: str) -> list:
    return [r for r in lr._rows(conn, cid, step) if r[4] == gid and r[3] == item and r[6] != "retired"]


# ══ ReadWords / RecordWords: step S1, the words of one subgroup ═════════════════════════════════════════════════════════════════

def _phrase(occs: list, surface: str, window: int) -> None:
    """#2656 G4: the occurrences of one word whose verse has the same words around it (two on each side) sit together, in the order the first of each
    phrase stands, and each after the first is marked `same_phrase_as` the first's reference, so one reading may hold them. Every verse is still shown.
    `window` is the words on each side (cfg_setting group.screen phrase_window)."""
    word = (surface or "").lower().split()[-1] if (surface or "").split() else ""
    first, key_of = {}, []
    for i, oc in enumerate(occs):
        t = re.findall(r"[a-z\u2019']+", (oc.get("verse") or "").lower())
        j = t.index(word) if word in t else -1
        k = " ".join(t[max(0, j - window): j + window + 1]) if j >= 0 else None
        key_of.append(k)
        if k is not None and k in first:
            oc["same_phrase_as"] = occs[first[k]]["reference"]
        elif k is not None:
            first[k] = i
    rank = {i: (first.get(k, i) if k is not None else i, i) for i, k in enumerate(key_of)}
    occs[:] = [oc for _, oc in sorted(enumerate(occs), key=lambda x: rank[x[0]])]


def read_words(conn, cfg, run_id: str, name: str, subgroup: str, out_dir: pathlib.Path) -> dict:
    """Write the package of the next words of the subgroup to read. Opens step S1 for the subgroup if it is not open (the order gate and the grouping gate apply)."""
    t0 = time.monotonic()
    st = settings(cfg)
    rt, lim = st["words"], st["limits"]
    s = lr.settings(cfg)
    step, item = rt["step"], rt["item"]
    idef = s["items"][item]
    cid, gid, gname = _subgroup(conn, name, subgroup)
    rows = _word_rows(conn, cid, gid, step, item)
    opened = None
    if not rows:
        opened = lr.open_step(conn, cfg, run_id, name, step, subgroup=gname)
        rows = _word_rows(conn, cid, gid, step, item)
    todo = [r for r in rows if r[6] == "open" or (r[6] == "observed" and not r[9])]
    if not todo:
        raise ReadNext(f"every word of {gname!r} is read and validated ({len(rows)} rows); next: " + next_after_words(conn, cid, gid, name, gname, step))
    pulled = {}
    for part in sg.chunks([r[0] for r in todo], cfg):
        pulled.update(dict(conn.execute(f"SELECT id, pulled_at FROM collection_layer_item WHERE id IN ({','.join('?' * len(part))})", part).fetchall()))
    if any(not pulled.get(r[0]) for r in todo):      # a word already in a package and not yet answered is not sent again while any word has not been sent;
        todo = [r for r in todo if not pulled.get(r[0])]      # once every open word is sent, they are offered again, oldest package first (a package lost is not a word lost)
        todo.sort(key=lambda r: (r[6] != "observed", r[5]))      # a recorded row that failed its check first, then the open rows by word
    else:
        todo.sort(key=lambda r: (pulled.get(r[0]) or "", r[5]))
    L = lr.load(conn, cfg, name, pairs=False, subgroup=gname)
    gs = conn.execute("SELECT value FROM cfg_setting WHERE key='group.screen' AND inactive=0").fetchone()
    if gs is None:
        raise ReadError("cfg_setting group.screen is missing: the phrase window of ReadWords is not configured (#2656)")
    window = int(json.loads(gs[0])["phrase_window"])
    words, size, taken, shown_old = [], 0, [], {}
    layer = lr.step_def(s, step)["layer"]
    with sg.budget(conn, cfg, "ReadWords"):
        for r in todo:
            if len(words) >= rt["batch_words"]:
                break
            lid, subject = r[0], r[5]
            surface, _, strong = subject.rpartition("|")
            occ = [o for o, _ in lr.expected_nodes(L, item, gid, subject)]
            info, text_of = {}, {}
            for part in sg.chunks([o["vl_id"] for o in occ], cfg):
                for x in conn.execute("SELECT id, morph_code, unit_surface, surface_kind, is_negator, party_kind, narrative_morph FROM verse_lexical "
                                      f"WHERE id IN ({','.join('?' * len(part))})", part):
                    info[x[0]] = x
            for part in sg.chunks(sorted({o["verse_id"] for o in occ}), cfg):
                text_of.update({v[0]: v[1] for v in conn.execute(f"SELECT id, text FROM verse WHERE id IN ({','.join('?' * len(part))})", part)})
            occs = []
            for o in occ:
                x = info.get(o["vl_id"]) or (None,) * 7
                occs.append({"occurrence": o["vl_id"], "reference": o["reference"], "morph": x[1], "unit": x[2], "surface_kind": x[3], "negator": bool(x[4]),
                             "party_kind": x[5], "narrative": x[6], "verse": text_of.get(o["verse_id"]) or ""})
            _phrase(occs, surface, window)
            older = lr.bv.older_on(conn, cfg, s, [o["vl_id"] for o in occ], layer)      # the older observations on these occurrences: seen in the reading (RW-09), answered with it (RW-13)
            pending = sorted(set(older) - lr.bv.settled(conn, cfg, older) - lr.bv.carried_later(conn, older, step))
            olds, elsewhere = [], []
            for oid in pending:
                if oid in shown_old:
                    elsewhere.append({"observation": oid, "answered_under": shown_old[oid]})
                    continue
                o_ = conn.execute("SELECT id, stage, tag, nature, obs_text FROM ib_observation WHERE id=? AND deleted=0", (oid,)).fetchone()
                if o_ is None:
                    continue
                refs = [x[0] for x in conn.execute("SELECT DISTINCT verse_reference FROM ib_node WHERE observation_id=? AND deleted=0 AND verse_reference IS NOT NULL", (oid,))]
                olds.append({"observation": o_[0], "stage": o_[1], "kind": o_[2], "nature": o_[3], "text": o_[4] or "", "verses": refs})
                shown_old[oid] = subject
            w = {"ledger_id": lid, "word": surface, "strong": strong, "lexicon": lr._lexicon(conn, strong), "occurrences": occs, "older": olds}
            if elsewhere:
                w["older_answered_under_another_word"] = elsewhere
            if r[6] == "observed":
                w["recorded_before"] = "this word was recorded but its check failed: read it again (the record replaces the earlier reading)"
            n = len(json.dumps(w, ensure_ascii=False))
            if words and size + n > lim["package_max_chars"]:
                break
            words.append(w)
            taken.append(lid)
            size += n
            if time.monotonic() - t0 > lim["read_max_seconds"]:
                raise ReadError(f"ReadWords for {gname!r} took more than {lim['read_max_seconds']} s (cfg_setting layer.read_types limits) at word {subject}; nothing is written")
    for part in sg.chunks(taken, cfg):      # the ledger is stamped as the work happens: the package is an event of each row it carries
        conn.execute(f"UPDATE collection_layer_item SET pulled_at={lr.NOW}, updated_at={lr.NOW} WHERE id IN ({','.join('?' * len(part))})", part)
    left = len(todo) - len(words)
    kinds = " | ".join(idef.get("kinds", [idef["kind"]]))
    pkg = {"command": "ReadWords", "collection": L["name"], "subgroup": gname, "step": step,
           "made": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "batch": {"words": len(words), "words_left_after_this": left},
           "instruction": instruction(conn, rt), "prompts": lr._prompts(conn, idef.get("prompts", [])), "words": words,
           "answer": {"command": "ReadWords", "collection": L["name"], "subgroup": gname,
                      "rows": [{"ledger_id": w["ledger_id"], "word": f"{w['word']}|{w['strong']}",
                                "readings": [{"kind": kinds, "obs_text": "", "basis": "stated | read", "grounds": "", "occurrences": []}],
                                "older": [{"observation": o["observation"], "action": " | ".join(lr.bv.ACTIONS), "reason": ""} for o in w["older"]],
                                "data_flags": [dict(DATA_FLAG_FORM)]} for w in words]}}
    secs = round(time.monotonic() - t0, 2)
    chars = len(json.dumps(pkg, ensure_ascii=False))
    pkg["measured"] = {"package_chars": chars, "seconds": secs}
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"readwords-{_slug(L['name'])}-{_slug(gname)}-{datetime.datetime.now().strftime('%Y%m%dt%H%M%S')}.json"
    pid = _write(conn, path, pkg, run_id)
    return {"path": path, "packet": pid, "words": len(words), "left": left, "chars": chars, "seconds": secs, "opened": opened}


def record_words(conn, cfg, run_id: str, data: dict, keep: bool, collect: bool = False) -> dict:
    """Check a filled ReadWords answer whole and write it through the recorder; then validate the subgroup's rows and name the next command. keep=False previews (nothing kept)."""
    keep = keep and not collect      # CheckAnswer (#2637 X3): every check, nothing kept
    rt = settings(cfg)["words"]
    s = lr.settings(cfg)
    step, item = rt["step"], rt["item"]
    idef = s["items"][item]
    if data.get("command") != "ReadWords":
        raise ReadError("this is not a ReadWords answer (its `command` must be ReadWords; fill the `answer` part of the package)")
    name, sub = str(data.get("collection") or ""), str(data.get("subgroup") or "")
    cid, gid, gname = _subgroup(conn, name, sub)
    mine = {r[0]: r for r in _word_rows(conn, cid, gid, step, item)}
    errors, rows = [], []
    for i, row in enumerate(data.get("rows") or [], 1):
        lid = row.get("ledger_id")
        if lid not in mine:
            errors.append(f"row {i}: ledger {lid} is not a word of subgroup {gname!r} in step {step}")
            continue
        rows.append({"ledger_id": lid, "fill": {"disposition": "observed", "senses": row.get("readings") or [], "member_role": idef["member_role"], "older": row.get("older") or [],
                                                 "data_flags": row.get("data_flags") or []}})      # #2637 C8
    if not rows and not errors:
        errors.append("the answer holds no row")
    r = _faults(errors, collect, (lambda: lr.record(conn, cfg, run_id, {"collection": name, "step": step, "subgroup": gname, "rows": rows}, keep, collect=collect)) if rows else None)
    out = {"observed": r["observed"], "nodes": r["nodes"], "rows": len(rows), "flags": r.get("flags", 0)}
    if not keep:
        return {**out, "preview": True}
    _check_written(conn, cfg, run_id, name, gname)
    after = {x[0]: x for x in _word_rows(conn, cid, gid, step, item)}
    failed = [after[x["ledger_id"]][5] for x in rows if not after[x["ledger_id"]][9]]
    left = sum(1 for x in after.values() if x[6] == "open")
    return {**out, "validated": len(rows) - len(failed), "failed": failed, "words_open": left, "next": next_after_words(conn, cid, gid, name, gname, step)}


def _next(conn, cid: int, gid: int, name: str, gname: str, step: str, again: str, then: str, items=None) -> str:
    """The next command once an answer is recorded: `again` while any row of the step is open or failed its check, then `then`. Older observations of the step open on no row's occurrences
    are named: no package of the step carries them."""
    rows = [r for r in lr._rows(conn, cid, step) if r[4] == gid and r[6] != "retired"]
    cmd = f".\\iba\\app\\ps\\Collection-Build.ps1 -Collection {name} -Subgroup {layerloop.psq(gname)}"
    if any(r[3] != lr.bv.OLD_ITEM and (items is None or r[3] in items) and (r[6] == "open" or (r[6] == "observed" and not r[9])) for r in rows):
        return f"{cmd} -Action {again}"
    left = sum(1 for r in rows if r[3] == lr.bv.OLD_ITEM and r[6] == "open")
    if left:
        return (f"no command yet: {left} older observation(s) of step {step} are open but on no occurrence of the step's rows, so no package of the step carries them; they are answered by "
                f"the sweep at the end of step 2.1 (ReadSweep)")
    return f"{cmd} -Action {then}"


def next_after_words(conn, cid: int, gid: int, name: str, gname: str, step: str) -> str:
    return _next(conn, cid, gid, name, gname, step, "ReadWords", "ReadSenses")


def next_after_senses(conn, cid: int, gid: int, name: str, gname: str, step: str) -> str:
    return _next(conn, cid, gid, name, gname, step, "ReadSenses", "ReadEnrichment")


def _older(conn, cfg, s: dict, vl_ids: list, layer: int, step: str) -> list:
    """The older observations on these occurrences still to be answered at this step (RW-09, RW-13): not judged by a reading, not carried to a later step; each with its text and verses."""
    older = lr.bv.older_on(conn, cfg, s, vl_ids, layer)
    out = []
    for oid in sorted(set(older) - lr.bv.settled(conn, cfg, older) - lr.bv.carried_later(conn, older, step)):
        o_ = conn.execute("SELECT id, stage, tag, nature, obs_text FROM ib_observation WHERE id=? AND deleted=0", (oid,)).fetchone()
        if o_ is None:
            continue
        refs = [x[0] for x in conn.execute("SELECT DISTINCT verse_reference FROM ib_node WHERE observation_id=? AND deleted=0 AND verse_reference IS NOT NULL", (oid,))]
        out.append({"observation": o_[0], "stage": o_[1], "kind": o_[2], "nature": o_[3], "text": o_[4] or "", "verses": refs})
    return out


# ══ ReadSenses / RecordSenses: step 1.1, the senses of one subgroup ══════════════════════════════════════════════════════════════

def _senses_data(conn, cfg, s: dict, rt: dict, L: dict, gid: int, subject: str, item: str) -> dict:
    """The data of a senses read for one subgroup, read only: its occurrences, the B1 observations on them (each with the occurrences of the subgroup it holds), the occurrences no B1
    observation holds, and the sense head and meaning range of each code. Indexed lookups in chunks."""
    occ = {o["vl_id"]: o for o, _ in lr.expected_nodes(L, item, gid, subject)}
    b1 = lr.trace_targets(conn, 0, list(occ), [s["items"][item]["carries_all_of"]], L["cid"])
    held: dict = {}
    for part in sg.chunks(b1, cfg):
        for oid, vl in conn.execute(f"SELECT observation_id, verse_lexical_id FROM ib_node WHERE deleted=0 AND traced_observation_id IS NULL AND observation_id IN ({','.join('?' * len(part))})", part):
            if vl in occ:
                held.setdefault(oid, set()).add(vl)
    meta = {}
    for part in sg.chunks(b1, cfg):
        for r in conn.execute(f"SELECT id, tag, obs_text, basis, parts FROM ib_observation WHERE deleted=0 AND id IN ({','.join('?' * len(part))})", part):
            meta[r[0]] = r
    readings = []
    for oid in b1:
        if oid not in meta or oid not in held:
            continue
        _, tag, text, basis, parts = meta[oid]
        vls = sorted(held[oid], key=lambda v: (occ[v]["verse_id"], v))
        words = sorted({f"{occ[v]['surface']}|{occ[v]['strong']}" for v in vls})
        readings.append({"observation": oid, "words": words, "kind": tag, "text": text or "", "basis": basis, "grounds": (json.loads(parts) if parts else {}).get("grounds"),
                         "occurrences": [{"occurrence": v, "reference": occ[v]["reference"]} for v in vls]})
    covered = set().union(*held.values()) if held else set()
    in_verse: dict = {}      # the readings holding an occurrence in each verse: an occurrence no reading holds (a function word of a phrase surface, RG-22) is placed with its phrase
    for b, vls in held.items():
        for v in vls:
            in_verse.setdefault(occ[v]["verse_id"], set()).add(b)
    loose = [{"occurrence": v, "reference": o["reference"], "word": f"{o['surface']}|{o['strong']}", "readings_in_the_verse": sorted(in_verse.get(o["verse_id"], set()))}
             for v, o in occ.items() if v not in covered]
    codes = {}
    for code in sorted({o["strong"] for o in occ.values() if o["strong"]}):
        surfaces = sorted({o["surface"] for o in occ.values() if o["strong"] == code})
        if rt.get("full_lexicon"):      # the enrichment read: the lexicon is the point (R5): the three sources and the related words, each cut to lexicon_chars
            codes[code] = {"surfaces": surfaces, **lr._lexicon(conn, code, rt["lexicon_chars"])}
            continue
        h = conn.execute("SELECT head FROM strong_sense WHERE strong=? AND deleted=0", (code,)).fetchone()
        tree = [f"{r[0] or ''} {r[1] or ''}".strip() for r in conn.execute("SELECT sense_code, sense_text FROM strong_meaning_tree WHERE strong_variant=? AND deleted=0 ORDER BY sort", (code,))]
        codes[code] = {"surfaces": surfaces, "sense_head": h[0] if h else None, "meaning_range": "; ".join(tree)[:rt["lexicon_chars"]]}
    return {"occ": occ, "readings": readings, "loose": loose, "codes": codes, "held": held}


def read_senses(conn, cfg, run_id: str, name: str, subgroup: str, out_dir: pathlib.Path) -> dict:
    """Write the package of the senses of one subgroup (step 1.1): every B1 observation of the subgroup to gather into senses. Opens 1.1 for the subgroup if it is not open (S1 closed,
    the order gate)."""
    t0 = time.monotonic()
    st = settings(cfg)
    rt, lim = st["senses"], st["limits"]
    s = lr.settings(cfg)
    step, item = rt["step"], rt["item"]
    idef = s["items"][item]
    cid, gid, gname = _subgroup(conn, name, subgroup)
    rows = _word_rows(conn, cid, gid, step, item)
    opened = None
    if not rows:
        opened = lr.open_step(conn, cfg, run_id, name, step, subgroup=gname)
        rows = _word_rows(conn, cid, gid, step, item)
    todo = [r for r in rows if r[6] == "open" or (r[6] == "observed" and not r[9])]
    if not todo:
        raise ReadNext(f"the senses of {gname!r} are read and validated; next: " + next_after_senses(conn, cid, gid, name, gname, step))
    r = todo[0]
    L = lr.load(conn, cfg, name, pairs=False, subgroup=gname)
    with sg.budget(conn, cfg, "ReadSenses"):
        d = _senses_data(conn, cfg, s, rt, L, gid, r[5], item)
        older = _older(conn, cfg, s, list(d["occ"]), lr.step_def(s, step)["layer"], step)
    conn.execute(f"UPDATE collection_layer_item SET pulled_at={lr.NOW}, updated_at={lr.NOW} WHERE id=?", (r[0],))
    pkg = {"command": "ReadSenses", "collection": L["name"], "subgroup": gname, "step": step,
           "made": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "unit": {"ledger_id": r[0], "occurrences": len(d["occ"]), "readings": len(d["readings"]), "codes": len(d["codes"]), "older": len(older)},
           "instruction": instruction(conn, rt), "prompts": lr._prompts(conn, idef.get("prompts", [])),
           "readings": d["readings"], "occurrences_in_no_reading": d["loose"], "codes": d["codes"], "older": older,
           "answer": {"command": "ReadSenses", "collection": L["name"], "subgroup": gname, "ledger_id": r[0],
                      "senses": [{"kind": idef["kind"], "obs_text": "", "basis": "read | stated", "grounds": "", "carries": [], "occurrences": []}],
                      "older": [{"observation": o["observation"], "action": " | ".join(lr.bv.ACTIONS), "reason": ""} for o in older]}}
    if r[6] == "observed":
        pkg["recorded_before"] = "the senses were recorded but their check failed: read them again (the record replaces the earlier reading)"
    secs = round(time.monotonic() - t0, 2)
    chars = len(json.dumps(pkg, ensure_ascii=False))
    pkg["measured"] = {"package_chars": chars, "seconds": secs}
    if secs > lim["read_max_seconds"]:
        raise ReadError(f"ReadSenses for {gname!r} took {secs} s, more than {lim['read_max_seconds']} s (cfg_setting layer.read_types limits); nothing is written")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"readsenses-{_slug(L['name'])}-{_slug(gname)}-{datetime.datetime.now().strftime('%Y%m%dt%H%M%S')}.json"
    pids = _serve(conn, path, pkg, rt, run_id)      # #2654 (B:139): whole, or in parts where it is over its limit
    pid, chars = pids[0], pkg["measured"]["package_chars"]
    return {"path": path, "packet": pid, "parts": len(pids), "readings": len(d["readings"]), "occurrences": len(d["occ"]), "older": len(older), "chars": chars, "seconds": secs, "opened": opened}


def record_senses(conn, cfg, run_id: str, data: dict, keep: bool, collect: bool = False) -> dict:
    """Check a filled ReadSenses answer whole: each sense's `carries` (B1 observations of the subgroup) become the occurrences they hold, joined with any `occurrences` named; every B1
    observation is carried or has its occurrences named. Then write through the recorder (exactly once, coverage, text rules, traces to B1, RW-13), validate, name the next command."""
    keep = keep and not collect      # CheckAnswer (#2637 X3): every check, nothing kept
    rt = settings(cfg)["senses"]
    s = lr.settings(cfg)
    step, item = rt["step"], rt["item"]
    idef = s["items"][item]
    if data.get("command") != "ReadSenses":
        raise ReadError("this is not a ReadSenses answer (its `command` must be ReadSenses; fill the `answer` part of the package)")
    name, sub = str(data.get("collection") or ""), str(data.get("subgroup") or "")
    cid, gid, gname = _subgroup(conn, name, sub)
    mine = {r[0]: r for r in _word_rows(conn, cid, gid, step, item)}
    lid = data.get("ledger_id")
    if lid not in mine:
        raise ReadError(f"the answer is refused whole, nothing written:\n  ledger {lid} is not the {item} row of subgroup {gname!r} in step {step}")
    L = lr.load(conn, cfg, name, pairs=False, subgroup=gname)
    d = _senses_data(conn, cfg, s, rt, L, gid, mine[lid][5], item)
    errors, senses, carried = [], [], {}
    for k, sn in enumerate(data.get("senses") or [], 1):
        occs = list(sn.get("occurrences") or [])
        for b in sn.get("carries") or []:
            if b not in d["held"]:
                errors.append(f"sense {k}: carries {b!r}, which is not a B1 observation of subgroup {gname!r}")
                continue
            if b in carried:
                errors.append(f"sense {k}: B1 observation {b} is already carried by sense {carried[b]} (each B1 observation is carried by one sense; split it by naming its occurrences)")
            carried[b] = k
            occs += sorted(d["held"][b])
        senses.append({**{x: sn.get(x) for x in ("kind", "obs_text", "basis", "grounds")}, "occurrences": occs})
    named = {o for sn in senses for o in sn["occurrences"] if isinstance(o, int)}
    for b, vls in d["held"].items():
        if b not in carried and not (vls & named):
            errors.append(f"B1 observation {b} is carried by no sense and none of its occurrences is named (every B1 observation of the subgroup is carried)")
    if not senses:
        errors.append("the answer holds no sense")
    rows = [{"ledger_id": lid, "fill": {"disposition": "observed", "senses": senses, "member_role": idef["member_role"], "older": data.get("older") or []}}] if senses else []
    r = _faults(errors, collect, (lambda: lr.record(conn, cfg, run_id, {"collection": name, "step": step, "subgroup": gname, "rows": rows}, keep, collect=collect)) if rows else None)
    out = {"observed": r["observed"], "nodes": r["nodes"], "senses": len(senses)}
    if not keep:
        return {**out, "preview": True}
    _check_written(conn, cfg, run_id, name, gname)
    after = {x[0]: x for x in _word_rows(conn, cid, gid, step, item)}
    return {**out, "validated": bool(after[lid][9]), "reason": after[lid][8], "next": next_after_senses(conn, cid, gid, name, gname, step)}


# ══ ReadEnrichment / RecordEnrichment: step 1.2, what the codes of each sense say ═════════════════════════════════════════════════

def next_after_enrichment(conn, cid: int, gid: int, name: str, gname: str, step: str) -> str:
    return _next(conn, cid, gid, name, gname, step, "ReadEnrichment", "ReadStructure")


def read_enrichment(conn, cfg, run_id: str, name: str, subgroup: str, out_dir: pathlib.Path) -> dict:
    """Write the package of the enrichment of one subgroup (step 1.2): every 1.1 sense of the subgroup with the occurrences and words it holds, and the lexicon of every code (the three
    sources and the related words, each cut to lexicon_chars): one enrichment for each sense. Opens 1.2 for the subgroup if it is not open (1.1 closed, the order gate)."""
    t0 = time.monotonic()
    st = settings(cfg)
    rt, lim = st["enrichment"], st["limits"]
    s = lr.settings(cfg)
    step, item = rt["step"], rt["item"]
    cid, gid, gname = _subgroup(conn, name, subgroup)
    rows = _word_rows(conn, cid, gid, step, item)
    opened = None
    if not rows:
        opened = lr.open_step(conn, cfg, run_id, name, step, subgroup=gname)
        rows = _word_rows(conn, cid, gid, step, item)
    todo = [r for r in rows if r[6] == "open" or (r[6] == "observed" and not r[9])]
    if not todo:
        raise ReadNext(f"the enrichment of {gname!r} is read and validated; next: " + next_after_enrichment(conn, cid, gid, name, gname, step))
    r = todo[0]
    L = lr.load(conn, cfg, name, pairs=False, subgroup=gname)
    with sg.budget(conn, cfg, "ReadEnrichment"):
        d = _senses_data(conn, cfg, s, rt, L, gid, r[5], item)
        older = _older(conn, cfg, s, list(d["occ"]), lr.step_def(s, step)["layer"], step)
    conn.execute(f"UPDATE collection_layer_item SET pulled_at={lr.NOW}, updated_at={lr.NOW} WHERE id=?", (r[0],))
    senses = [{"sense": x["observation"], "text": x["text"], "codes": sorted({w.rpartition("|")[2] for w in x["words"]}), "words": x["words"],
               "occurrences": [o["reference"] for o in x["occurrences"]]} for x in d["readings"]]
    idef = s["items"][item]
    pkg = {"command": "ReadEnrichment", "collection": L["name"], "subgroup": gname, "step": step,
           "made": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "unit": {"ledger_id": r[0], "senses": len(senses), "occurrences": len(d["occ"]), "codes": len(d["codes"]), "older": len(older)},
           "instruction": instruction(conn, rt), "prompts": lr._prompts(conn, idef.get("prompts", [])),
           "senses": senses, "occurrences_in_no_sense": d["loose"], "codes": d["codes"], "older": older,
           "answer": {"command": "ReadEnrichment", "collection": L["name"], "subgroup": gname, "ledger_id": r[0],
                      "enrichments": [{"sense": x["sense"], "kind": idef["kind"], "obs_text": "", "basis": "read | stated", "grounds": ""} for x in senses],
                      "older": [{"observation": o["observation"], "action": " | ".join(lr.bv.ACTIONS), "reason": ""} for o in older]}}
    if r[6] == "observed":
        pkg["recorded_before"] = "the enrichment was recorded but its check failed: read it again (the record replaces the earlier reading)"
    secs = round(time.monotonic() - t0, 2)
    chars = len(json.dumps(pkg, ensure_ascii=False))
    pkg["measured"] = {"package_chars": chars, "seconds": secs}
    if secs > lim["read_max_seconds"]:
        raise ReadError(f"ReadEnrichment for {gname!r} took {secs} s, more than {lim['read_max_seconds']} s (cfg_setting layer.read_types limits); nothing is written")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"readenrichment-{_slug(L['name'])}-{_slug(gname)}-{datetime.datetime.now().strftime('%Y%m%dt%H%M%S')}.json"
    pids = _serve(conn, path, pkg, rt, run_id)      # #2654 (B:139): whole, or in parts where it is over its limit
    pid, chars = pids[0], pkg["measured"]["package_chars"]
    return {"path": path, "packet": pid, "parts": len(pids), "senses": len(senses), "codes": len(d["codes"]), "older": len(older), "chars": chars, "seconds": secs, "opened": opened}


def record_enrichment(conn, cfg, run_id: str, data: dict, keep: bool, collect: bool = False) -> dict:
    """Check a filled ReadEnrichment answer whole: one enrichment for each 1.1 sense of the subgroup, named by `sense`; each takes the sense's occurrences. An occurrence held by no sense
    is named in an enrichment's `occurrences`. Then write through the recorder (exactly once, coverage, lexicon grounds, traces to the sense, RW-13), validate, name the next command."""
    keep = keep and not collect      # CheckAnswer (#2637 X3): every check, nothing kept
    rt = settings(cfg)["enrichment"]
    s = lr.settings(cfg)
    step, item = rt["step"], rt["item"]
    idef = s["items"][item]
    if data.get("command") != "ReadEnrichment":
        raise ReadError("this is not a ReadEnrichment answer (its `command` must be ReadEnrichment; fill the `answer` part of the package)")
    name, sub = str(data.get("collection") or ""), str(data.get("subgroup") or "")
    cid, gid, gname = _subgroup(conn, name, sub)
    mine = {r[0]: r for r in _word_rows(conn, cid, gid, step, item)}
    lid = data.get("ledger_id")
    if lid not in mine:
        raise ReadError(f"the answer is refused whole, nothing written:\n  ledger {lid} is not the {item} row of subgroup {gname!r} in step {step}")
    L = lr.load(conn, cfg, name, pairs=False, subgroup=gname)
    d = _senses_data(conn, cfg, s, rt, L, gid, mine[lid][5], item)
    errors, built, done = [], [], {}
    for k, en in enumerate(data.get("enrichments") or [], 1):
        sid = en.get("sense")
        if sid not in d["held"]:
            errors.append(f"enrichment {k}: sense {sid!r} is not a 1.1 sense of subgroup {gname!r}")
            continue
        if sid in done:
            errors.append(f"enrichment {k}: sense {sid} is already enriched by enrichment {done[sid]} (one enrichment for each sense)")
            continue
        done[sid] = k
        built.append({**{x: en.get(x) for x in ("kind", "obs_text", "basis", "grounds")}, "occurrences": sorted(d["held"][sid]) + list(en.get("occurrences") or [])})
    for sid in sorted(set(d["held"]) - set(done)):
        errors.append(f"sense {sid} has no enrichment (one enrichment for each 1.1 sense of the subgroup)")
    if not built and not errors:
        errors.append("the answer holds no enrichment")
    rows = [{"ledger_id": lid, "fill": {"disposition": "observed", "senses": built, "member_role": idef["member_role"], "older": data.get("older") or []}}] if built else []
    r = _faults(errors, collect, (lambda: lr.record(conn, cfg, run_id, {"collection": name, "step": step, "subgroup": gname, "rows": rows}, keep, collect=collect)) if rows else None)
    out = {"observed": r["observed"], "nodes": r["nodes"], "enrichments": len(built)}
    if not keep:
        return {**out, "preview": True}
    _check_written(conn, cfg, run_id, name, gname)
    after = {x[0]: x for x in _word_rows(conn, cid, gid, step, item)}
    return {**out, "validated": bool(after[lid][9]), "reason": after[lid][8], "next": next_after_enrichment(conn, cid, gid, name, gname, step)}


# ══ ReadStructure / RecordStructure: step 2.1, what stands with the subgroup in each verse ═════════════════════════════════════════

STRUCTURE_ITEMS = ("double-meaning", "qualifier", "entity", "direction", "pairing")


def next_after_structure(conn, cid: int, gid: int, name: str, gname: str, step: str) -> str:
    return _next(conn, cid, gid, name, gname, step, "ReadStructure", "ReadSweep", STRUCTURE_ITEMS)


def _verse_lines(conn, cfg, L: dict, refs: set, gid: int) -> list:
    """The verses named, each with its text and one compact line for each word of the verse, from the stored structure (verse_lexical through the pairing load):
    position, surface, code, morph, then what the pairing makes of it (type, the qualifier it carries, a negator, a party), * for an occurrence of the subgroup."""
    rows = [x for x in L["pairs"]["rows"] if x["reference"] in refs]
    text = {}
    for part in sg.chunks(sorted({x["verse_id"] for x in rows}), cfg):
        if part:
            text.update({v[0]: v[1] for v in conn.execute(f"SELECT id, text FROM verse WHERE id IN ({','.join('?' * len(part))})", part)})
    member = {p["member"]["vl_id"]: p["member"] for p in L["pairs"]["pairs"]}
    mine = {o["vl_id"] for o in L["d"]["occurrences"] if o["group"] == gid}      # the subgroup's occurrences, with or without a pairing in the verse
    other = {p["other"]["vl_id"]: p["other"] for p in L["pairs"]["pairs"]}
    by: dict = {}
    for x in rows:
        by.setdefault(x["verse_id"], []).append(x)
    out = []
    for v in sorted(by, key=lambda i: by[i][0]["sk"]):
        words = []
        for x in sorted(by[v], key=lambda y: (y["position"] if y["position"] is not None else 0, y["code_ordinal"] or 0, y["vl_id"])):
            m = member.get(x["vl_id"]) or other.get(x["vl_id"]) or {}
            tags = [t for t in (m.get("type"), (f"qualifier {m['qualifier']}" if m.get("qualifier") else ""), ("negator" if x.get("is_negator") else ""),
                                (f"party {x['party_kind']}" if x.get("party_kind") else ""),
                                ("collections " + ", ".join(m["collections"]) if m.get("type") == "word of another collection" and m.get("collections") else "")) if t]
            words.append(f"{'*' if x['vl_id'] in mine else ' '}{x['position']} {x['surface']} {x['strong']} {x['morph']}" + (f" | {'; '.join(tags)}" if tags else ""))
        out.append({"reference": by[v][0]["reference"], "text": text.get(v) or "", "words": words})
    return out


def _positions(conn, cfg, occ: list) -> None:
    """#2637 E1: each occurrence of a 2.1 row with its word position in the verse (verse_lexical.position, the span's place), and each partner
    occurrence with its side (before or after) and distance (in word positions) from the nearest member occurrence of the same verse."""
    pos = {}
    for part in sg.chunks([o["occurrence"] for o in occ], cfg):
        pos.update({r[0]: (r[1], r[2]) for r in conn.execute(f"SELECT id, verse_id, position FROM verse_lexical WHERE id IN ({','.join('?' * len(part))})", part)})
    members: dict = {}
    for o in occ:
        v, p = pos.get(o["occurrence"], (None, None))
        o["position"] = p
        if o.get("as") == "member" and p is not None:
            members.setdefault(v, []).append(p)
    for o in occ:
        v, p = pos.get(o["occurrence"], (None, None))
        if o.get("as") != "member" and p is not None and members.get(v):
            m = min(members[v], key=lambda x: abs(x - p))
            o["side"], o["distance"] = ("before" if p < m else "after" if p > m else "same word"), abs(p - m)


DATA_FLAG_FORM = {"obs_text": "", "basis": "stated | read", "grounds": "", "occurrences": []}      # #2637 C8: a data error seen in the row (RG-16), at S1 and 2.1 only


def _structure_answer_row(x: dict, s: dict, form_only=()) -> dict:
    """The answer template of one 2.1 row; an item of cfg_setting layer.read_types structure.form_only_items may also be answered form_only (#2637 E4)."""
    disp = "observed | none" if x["none_allowed"] else "observed"
    if x["item"] in form_only and x["none_allowed"]:
        disp += " | form_only"
    return {"ledger_id": x["ledger_id"], "item": x["item"], "subject": x["subject"], "disposition": disp,
            "findings": [{"kind": s["items"][x["item"]]["kind"], "obs_text": "", "basis": "read | stated", "grounds": "", "occurrences": []}], "reason": "",
            "older": [{"observation": o["observation"], "action": " | ".join(lr.bv.ACTIONS), "reason": ""} for o in x["older"]], "data_flags": [dict(DATA_FLAG_FORM)]}


def read_structure(conn, cfg, run_id: str, name: str, subgroup: str, out_dir: pathlib.Path, item: str | None = None) -> dict:
    """Write the package of the next rows of step 2.1 for one subgroup: the rows of one item at a time (double-meaning, qualifier, entity, direction, then pairing, one row for each partner
    collection), at most batch_rows, within package_max_chars. Each row carries what it asks, the occurrences it demands (members and partners), the WordNet control of a pairing,
    and the older observations on its occurrences (each once); the verses of the package are given once, with their stored structure; the subgroup's 1.1 senses, which every finding
    traces to, are given once. Opens 2.1 for the subgroup if it is not open (1.2 closed, the order gate)."""
    t0 = time.monotonic()
    st = settings(cfg)
    rt, lim = st["structure"], st["limits"]
    s = lr.settings(cfg)
    step = rt["step"]
    cid, gid, gname = _subgroup(conn, name, subgroup)
    if item and item not in STRUCTURE_ITEMS:
        raise ReadError(f"-Item must be one of {list(STRUCTURE_ITEMS)}")
    rows = [r for r in lr._rows(conn, cid, step) if r[4] == gid and r[3] in STRUCTURE_ITEMS and r[6] != "retired"]
    opened = None
    if not rows:
        opened = lr.open_step(conn, cfg, run_id, name, step, subgroup=gname)
        rows = [r for r in lr._rows(conn, cid, step) if r[4] == gid and r[3] in STRUCTURE_ITEMS and r[6] != "retired"]
    todo = [r for r in rows if (r[6] == "open" or (r[6] == "observed" and not r[9])) and (not item or r[3] == item)]
    if not todo:
        if item and any(r[6] == "open" or (r[6] == "observed" and not r[9]) for r in rows):
            raise ReadError(f"no {item} row of {gname!r} is open; other items are: run ReadStructure without -Item")
        raise ReadNext(f"the structure of {gname!r} is read and validated ({len(rows)} rows); next: " + next_after_structure(conn, cid, gid, name, gname, step))
    pulled = {}
    for part in sg.chunks([r[0] for r in todo], cfg):
        pulled.update(dict(conn.execute(f"SELECT id, pulled_at FROM collection_layer_item WHERE id IN ({','.join('?' * len(part))})", part).fetchall()))
    fresh = [r for r in todo if not pulled.get(r[0])]
    pool = fresh or sorted(todo, key=lambda r: pulled.get(r[0]) or "")      # a row sent and not answered is sent again only when every open row has been sent
    first = sorted(pool, key=lambda r: (STRUCTURE_ITEMS.index(r[3]), r[5]))[0][3]
    pool = sorted([r for r in pool if r[3] == first], key=lambda r: r[5])      # one item for each package
    L = lr.load(conn, cfg, name, pairs=True, subgroup=gname)
    layer = lr.step_def(s, step)["layer"]
    out_rows, taken, refs, shown_old, wn = [], [], set(), {}, None
    ins = instruction(conn, rt)
    with sg.budget(conn, cfg, "ReadStructure"):
        l11 = [x[0] for x in conn.execute("SELECT id FROM collection_layer_item WHERE collection_id=? AND subgroup_id=? AND step='1.1' AND item='group-definition' AND deleted=0 AND state!='retired'", (cid, gid))]
        senses = []
        for lid1 in l11:
            for oid, text in conn.execute("SELECT id, obs_text FROM ib_observation WHERE stable_key >= ? AND stable_key < ? AND deleted=0", (f"layer:{lid1}:", f"layer:{lid1};")):
                refs1 = [x[0] for x in conn.execute("SELECT DISTINCT verse_reference FROM ib_node WHERE observation_id=? AND deleted=0 AND verse_reference IS NOT NULL", (oid,))]
                senses.append({"sense": oid, "text": text, "verses": refs1})
        size = len(json.dumps(ins, ensure_ascii=False)) + len(json.dumps(senses, ensure_ascii=False)) + 2000      # the fixed parts of the package (and its frame) count against the limit
        for r in pool:
            if len(out_rows) >= rt["batch_rows"]:
                break
            lid, item_, subject = r[0], r[3], r[5]
            idef = s["items"][item_]
            nodes = lr.expected_nodes(L, item_, gid, subject)
            occ = [{"occurrence": o["vl_id"], "reference": o["reference"], "surface": o["surface"], "strong": o["strong"], "as": role} for o, role in nodes]
            _positions(conn, cfg, occ)
            olds, elsewhere = [], []
            for o in _older(conn, cfg, s, [o["vl_id"] for o, _ in nodes], layer, step):
                if o["observation"] in shown_old:
                    elsewhere.append({"observation": o["observation"], "answered_under": shown_old[o["observation"]]})
                    continue
                shown_old[o["observation"]] = lid
                olds.append(o)
            row = {"ledger_id": lid, "item": item_, "subject": subject, "asks": idef["asks"], "none_allowed": idef["none_allowed"],
                   "verses": sorted({o["reference"] for o in occ}, key=lambda x: next((o["sk"] for o, _ in nodes if o["reference"] == x), x)), "occurrences": occ, "older": olds}
            if elsewhere:
                row["older_answered_under_another_row"] = elsewhere
            if item_ == "pairing":
                if wn is None:
                    wn = lr.wordnet_control(conn, L, gid)
                row["wordnet_control"] = wn.get(subject.replace("collection:", "")) or "WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)"
            if r[6] == "observed":
                row["recorded_before"] = "this row was recorded but its check failed: read it again (the record replaces the earlier reading)"
            n = len(json.dumps(row, ensure_ascii=False)) + sum(len(json.dumps(v, ensure_ascii=False)) for v in _verse_lines(conn, cfg, L, set(row["verses"]) - refs, gid))
            n += len(json.dumps(_structure_answer_row(row, s, rt.get("form_only_items", [])), ensure_ascii=False))      # its row of the answer template counts too
            if out_rows and size + n > rt["package_max_chars"]:
                break
            out_rows.append(row)
            taken.append(lid)
            refs |= set(row["verses"])
            size += n
            if time.monotonic() - t0 > lim["read_max_seconds"]:
                raise ReadError(f"ReadStructure for {gname!r} took more than {lim['read_max_seconds']} s (cfg_setting layer.read_types limits) at row {lid}; nothing is written")
        verses = _verse_lines(conn, cfg, L, refs, gid)
    for part in sg.chunks(taken, cfg):
        conn.execute(f"UPDATE collection_layer_item SET pulled_at={lr.NOW}, updated_at={lr.NOW} WHERE id IN ({','.join('?' * len(part))})", part)
    left = (len(fresh) if fresh else len(todo)) - len(out_rows)      # the open rows not yet in any package after this one
    pkg = {"command": "ReadStructure", "collection": L["name"], "subgroup": gname, "step": step, "item": first,
           "made": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "batch": {"rows": len(out_rows), "rows_left_after_this": left},
           "instruction": ins, "senses": senses, "verses": verses, "rows": out_rows,
           "answer": {"command": "ReadStructure", "collection": L["name"], "subgroup": gname,
                      "rows": [_structure_answer_row(x, s, rt.get("form_only_items", [])) for x in out_rows]}}
    secs = round(time.monotonic() - t0, 2)
    chars = len(json.dumps(pkg, ensure_ascii=False))
    pkg["measured"] = {"package_chars": chars, "seconds": secs}
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"readstructure-{_slug(L['name'])}-{_slug(gname)}-{_slug(first)}-{datetime.datetime.now().strftime('%Y%m%dt%H%M%S')}.json"
    pid = _write(conn, path, pkg, run_id)
    return {"path": path, "packet": pid, "item": first, "rows": len(out_rows), "left": left, "verses": len(verses), "chars": chars, "seconds": secs, "opened": opened}


def record_structure(conn, cfg, run_id: str, data: dict, keep: bool, collect: bool = False) -> dict:
    """Check a filled ReadStructure answer whole and write it through the recorder (each finding's occurrences, exactly the row's demanded occurrences where the item asks for all of them,
    the text rules, traces to the 1.1 senses, a none with its reason where the item allows it, RW-13); validate the subgroup's rows and name the next command. keep=False previews."""
    keep = keep and not collect      # CheckAnswer (#2637 X3): every check, nothing kept
    rt = settings(cfg)["structure"]
    s = lr.settings(cfg)
    step = rt["step"]
    if data.get("command") != "ReadStructure":
        raise ReadError("this is not a ReadStructure answer (its `command` must be ReadStructure; fill the `answer` part of the package)")
    name, sub = str(data.get("collection") or ""), str(data.get("subgroup") or "")
    cid, gid, gname = _subgroup(conn, name, sub)
    mine = {r[0]: r for r in lr._rows(conn, cid, step) if r[4] == gid and r[3] in STRUCTURE_ITEMS and r[6] != "retired"}
    errors, rows = [], []
    for i, row in enumerate(data.get("rows") or [], 1):
        lid = row.get("ledger_id")
        if lid not in mine:
            errors.append(f"row {i}: ledger {lid} is not a 2.1 row of subgroup {gname!r}")
            continue
        idef = s["items"][mine[lid][3]]
        disp = (row.get("disposition") or "").strip()
        reason = row.get("reason") or ""
        if disp == "form_only":      # #2637 E4: a partner used only grammatically closes its row as none, with its reason, and writes no pairing
            if mine[lid][3] not in rt.get("form_only_items", []) or not idef["none_allowed"]:
                errors.append(f"row {i} (ledger {lid}): form_only is for a row of the items {rt.get('form_only_items', [])} that allow none")
                continue
            disp, reason = "none", f"form only: {reason.strip()}"
            row = {**row, "findings": []}
        if disp not in ("observed", "none"):
            errors.append(f"row {i} (ledger {lid}): disposition must be observed or none")
            continue
        fill = {"disposition": disp, "member_role": idef["member_role"], "partner_role": idef.get("partner_role", ""), "reason": reason, "older": row.get("older") or [],
                "data_flags": row.get("data_flags") or []}      # #2637 C8
        if disp == "observed":
            fill["senses"] = row.get("findings") or []
        rows.append({"ledger_id": lid, "fill": fill})
    if not rows and not errors:
        errors.append("the answer holds no row")
    r = _faults(errors, collect, (lambda: lr.record(conn, cfg, run_id, {"collection": name, "step": step, "subgroup": gname, "rows": rows}, keep, collect=collect)) if rows else None)
    out = {"observed": r["observed"], "nodes": r["nodes"], "rows": len(rows), "flags": r.get("flags", 0)}
    if not keep:
        return {**out, "preview": True}
    _check_written(conn, cfg, run_id, name, gname)
    after = {x[0]: x for x in lr._rows(conn, cid, step)}
    failed = [f"{after[x['ledger_id']][3]} {after[x['ledger_id']][5]}".strip() + f" ({after[x['ledger_id']][8]})" for x in rows if not after[x["ledger_id"]][9]]
    left = sum(1 for x in after.values() if x[4] == gid and x[3] in STRUCTURE_ITEMS and x[6] == "open")
    return {**out, "validated": len(rows) - len(failed), "failed": failed, "rows_open": left, "next": next_after_structure(conn, cid, gid, name, gname, step)}


# ══ the gate rows of step 2.1: the sweep (B4) and the evidence validation (B5) ═══════════════════════════════════════════════════════════
# Both are ledger-only items of step 2.1, one row for each subgroup (cfg_setting layer.reading items sweep and evidence-validation): step 2.1 closes only when both are answered
# and validated, so 3.1 (which needs 2.1 closed) waits for them, and LayerNext names them. Their readiness and their validation are judged here from the tables.

SWEEP_ITEM, EVIDENCE_ITEM = "sweep", "evidence-validation"
GATE_ITEMS = (SWEEP_ITEM, EVIDENCE_ITEM)


def _ids_in(conn, sql: str, ids, cfg, extra: tuple = ()) -> list:
    out = []
    for part in sg.chunks(sorted(set(ids)), cfg):
        out += conn.execute(sql.replace("{ids}", ",".join("?" * len(part))), list(extra) + list(part)).fetchall()
    return out


def _gate_row(conn, cid: int, gid: int, item: str):
    return next((r for r in lr._rows(conn, cid, "2.1") if r[4] == gid and r[3] == item and r[6] != "retired"), None)


def _structure_done(conn, cid: int, gid: int) -> list:
    """The 2.1 rows of the subgroup not yet answered and validated (the items read by ReadStructure)."""
    return [r for r in lr._rows(conn, cid, "2.1") if r[4] == gid and r[3] in STRUCTURE_ITEMS and r[6] != "retired" and not (r[6] in ("observed", "none") and r[9])]


def _open_gate_rows(conn, cfg, run_id: str, name: str, gname: str, cid: int, gid: int) -> None:
    """The gate rows are made by opening 2.1 for the subgroup again (the order gate applies; nothing answered is touched)."""
    if _gate_row(conn, cid, gid, SWEEP_ITEM) is None or _gate_row(conn, cid, gid, EVIDENCE_ITEM) is None:
        lr.open_step(conn, cfg, run_id, name, "2.1", subgroup=gname)


def sweep_candidates(conn, cfg, s: dict, L: dict, cid: int, gid: int) -> dict:
    """{observation id: {...}}: every observation of the subgroup's scope still unmarked after B1 to B3 -- the older ones on its occurrences (buildvalidate.unmarked_in), any other unmarked
    observation of the scope the evidence validation reads (evidence_scope; for example the build observations of a group the regrouping deleted, whose rows were never retired, found on
    thought 2026-11-26), and those carried to the sweep whose ledger row is open. The same scope as the evidence checks, so the two never disagree."""
    out = dict(lr.unmarked_of(conn, cfg, s, L, gid))
    for oid, o in evidence_scope(conn, cfg, L, cid, gid)["obs"].items():
        if o["nature"] is None and oid not in out:
            out[oid] = {"observation": oid, "stage": o["stage"], "tag": o["kind"], "nature": None, "text": o["text"]}
    for (subj,) in conn.execute("SELECT subject FROM collection_layer_item WHERE collection_id=? AND subgroup_id=? AND item=? AND step='sweep' AND state='open' AND deleted=0", (cid, gid, lr.bv.OLD_ITEM)):
        if str(subj).isdigit() and int(subj) not in out:
            o_ = conn.execute("SELECT id, stage, tag, nature, obs_text FROM ib_observation WHERE id=? AND deleted=0", (int(subj),)).fetchone()
            if o_:
                out[o_[0]] = {"observation": o_[0], "stage": o_[1], "tag": o_[2], "nature": o_[3], "text": o_[4] or "", "carried_to_sweep": True}
    return out


def read_sweep(conn, cfg, run_id: str, name: str, subgroup: str, out_dir: pathlib.Path) -> dict:
    """The sweep (B4) of one subgroup: the package of its older observations still unmarked, each to be judged by content. Refused while a 2.1 row of the subgroup is not answered and
    validated. When nothing is left to sweep, the sweep row is answered as such from the tables and validated, and the next command is named."""
    t0 = time.monotonic()
    st = settings(cfg)
    rt, lim = st["sweep"], st["limits"]
    s = lr.settings(cfg)
    cid, gid, gname = _subgroup(conn, name, subgroup)
    _open_gate_rows(conn, cfg, run_id, name, gname, cid, gid)
    left = _structure_done(conn, cid, gid)
    if left:
        raise ReadError(f"the sweep of {gname!r} comes after its 2.1 rows: {len(left)} row(s) are not answered and validated; next: " + next_after_structure(conn, cid, gid, name, gname, "2.1"))
    row = _gate_row(conn, cid, gid, SWEEP_ITEM)
    L = lr.load(conn, cfg, name, pairs=False, subgroup=gname)
    with sg.budget(conn, cfg, "ReadSweep"):
        cands = sweep_candidates(conn, cfg, s, L, cid, gid)
    if not cands:
        if not (row[6] == "observed" and row[9]):
            conn.execute(f"UPDATE collection_layer_item SET state='observed', answered_at={lr.NOW}, reason=?, updated_at={lr.NOW}, run_id=? WHERE id=?",
                         ("swept: no older observation on the subgroup's occurrences is left unmarked after B1 to B3, and none is carried to the sweep", run_id, row[0]))
            _check_written(conn, cfg, run_id, name, gname)
        raise ReadNext(f"the sweep of {gname!r} has nothing to read: no older observation is left unmarked; the sweep row is answered as such. Next: "
                        + next_after_gate(conn, cid, gid, name, gname))
    occ = {o["vl_id"] for o in L["d"]["occurrences"] if o["group"] == gid}
    olds = []
    for oid in sorted(cands):
        c = cands[oid]
        nodes = conn.execute("SELECT n.verse_reference, n.verse_lexical_id, n.collection_id, c.name FROM ib_node n LEFT JOIN collection c ON c.id=n.collection_id "
                             "WHERE n.observation_id=? AND n.deleted=0 AND n.traced_observation_id IS NULL", (oid,)).fetchall()
        olds.append({"observation": oid, "stage": c.get("stage"), "kind": c.get("tag"), "text": c.get("text"), "verses": sorted({n[0] for n in nodes if n[0]}),
                     "nodes_here": sum(1 for n in nodes if n[1] in occ), "nodes_elsewhere": sum(1 for n in nodes if n[1] not in occ),
                     "collections": sorted({n[3] for n in nodes if n[3]}), **({"carried_to_sweep": True} if c.get("carried_to_sweep") else {})})
    conn.execute(f"UPDATE collection_layer_item SET pulled_at={lr.NOW}, updated_at={lr.NOW} WHERE id=?", (row[0],))
    pkg = {"command": "ReadSweep", "collection": L["name"], "subgroup": gname, "step": "2.1", "item": SWEEP_ITEM,
           "made": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "instruction": instruction(conn, rt), "older": olds,
           "answer": {"command": "ReadSweep", "collection": L["name"], "subgroup": gname,
                      "older": [{"observation": o["observation"], "action": "keep | delete_neither | defer", "nature": "evidence | inner_being", "reason": ""} for o in olds]}}
    secs = round(time.monotonic() - t0, 2)
    chars = len(json.dumps(pkg, ensure_ascii=False))
    pkg["measured"] = {"package_chars": chars, "seconds": secs}
    if secs > lim["read_max_seconds"]:
        raise ReadError(f"ReadSweep for {gname!r} took {secs} s, more than {lim['read_max_seconds']} s; nothing is written")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"readsweep-{_slug(L['name'])}-{_slug(gname)}-{datetime.datetime.now().strftime('%Y%m%dt%H%M%S')}.json"
    pid = _write(conn, path, pkg, run_id)
    return {"path": path, "packet": pid, "older": len(olds), "chars": chars, "seconds": secs}


def record_sweep(conn, cfg, run_id: str, data: dict, keep: bool, collect: bool = False) -> dict:
    """Check a filled ReadSweep answer whole and write it in one transaction: each older observation of the package answered once, keep (marked evidence or inner_being), delete_neither
    (comment first, its nodes here go; an observation held elsewhere loses only these) or defer (marked, deferred to a named collection). Then the sweep row is answered and validated."""
    keep = keep and not collect      # CheckAnswer (#2637 X3): every check, nothing kept
    st = settings(cfg)["sweep"]
    s = lr.settings(cfg)
    if data.get("command") != "ReadSweep":
        raise ReadError("this is not a ReadSweep answer (its `command` must be ReadSweep; fill the `answer` part of the package)")
    name, sub = str(data.get("collection") or ""), str(data.get("subgroup") or "")
    cid, gid, gname = _subgroup(conn, name, sub)
    row = _gate_row(conn, cid, gid, SWEEP_ITEM)
    if row is None:
        raise ReadError(f"subgroup {gname!r} has no sweep row: run ReadSweep first")
    L = lr.load(conn, cfg, name, pairs=False, subgroup=gname)
    cands = sweep_candidates(conn, cfg, s, L, cid, gid)
    home = (cid, {o["vl_id"] for o in L["d"]["occurrences"] if o["group"] == gid})
    errors, seen = [], set()
    answers = data.get("older") or []
    for i, a in enumerate(answers, 1):
        oid = a.get("observation")
        if oid in seen:
            errors.append(f"older {i}: observation {oid} is answered twice")
        seen.add(oid)
        if oid not in cands:
            errors.append(f"older {i}: observation {oid} is not an unmarked older observation of {gname!r} (read the sweep again)")
        if a.get("action") not in st["actions"]:
            errors.append(f"older {i} (observation {oid}): the sweep answers with one of {st['actions']}")
        if len((a.get("reason") or "").strip()) < 20:
            errors.append(f"older {i} (observation {oid}): the reason says, in words, what the observation states and why it is so judged (20 characters or more)")
    missing = sorted(set(cands) - seen)
    if missing:
        errors.append(f"{len(missing)} unmarked older observation(s) have no answer (for example {missing[:5]}): the sweep answers every one")
    if errors and not collect:
        raise ReadError("the answer is refused whole, nothing written:\n  " + "\n  ".join(errors))
    bad = {int(e.split(" ", 2)[1].rstrip(":")) for e in errors if e.startswith("older ") and e.split(" ", 2)[1].rstrip(":").isdigit()}
    conn.execute("SAVEPOINT read_sweep")
    try:
        for i, a in enumerate(answers, 1):
            if i in bad or a.get("observation") not in cands:
                continue
            if isinstance(a.get("uncarried"), dict):      # a JSON answer names occurrences as strings; the consumption compares occurrence ids
                a = {**a, "uncarried": {int(k): v for k, v in a["uncarried"].items()}}
            if collect:
                conn.execute("SAVEPOINT sweep_answer")
                try:
                    lr.bv._answer(cfg, conn, a["observation"], a, [], run_id, s, home=home, step="sweep")
                except (lr.bv.va.Refused, lr.bv.orec.Refused) as exc:
                    conn.execute("ROLLBACK TO sweep_answer")
                    conn.execute("RELEASE sweep_answer")
                    errors.append(f"older {i} (observation {a['observation']}): {exc}")
                    continue
                conn.execute("RELEASE sweep_answer")
            else:
                lr.bv._answer(cfg, conn, a["observation"], a, [], run_id, s, home=home, step="sweep")
            for (lid_,) in conn.execute("SELECT id FROM collection_layer_item WHERE collection_id=? AND subgroup_id=? AND item=? AND subject=? AND state='open' AND deleted=0",
                                        (cid, gid, lr.bv.OLD_ITEM, str(a["observation"]))).fetchall():
                conn.execute(f"UPDATE collection_layer_item SET state='observed', answered_at={lr.NOW}, reason=?, updated_at={lr.NOW}, run_id=? WHERE id=?",
                             (f"{a['action']}: {a['reason']}", run_id, lid_))
        conn.execute(f"UPDATE collection_layer_item SET state='observed', answered_at={lr.NOW}, reason=?, updated_at={lr.NOW}, run_id=? WHERE id=?",
                     (f"swept: {len(answers)} older observation(s) answered by content", run_id, row[0]))
        left = sweep_candidates(conn, cfg, s, L, cid, gid)
        if left and not errors:
            raise ReadError(f"after the answers {len(left)} older observation(s) are still unmarked (for example {sorted(left)[:5]}); nothing written")
        if errors:
            raise ReadError("the answer is refused whole, nothing written:\n  " + "\n  ".join(errors))
    except (lr.bv.va.Refused, lr.bv.orec.Refused) as exc:
        conn.execute("ROLLBACK TO read_sweep")
        conn.execute("RELEASE read_sweep")
        raise ReadError(f"the answer is refused whole, nothing written:\n  {exc}")
    except Exception:
        conn.execute("ROLLBACK TO read_sweep")
        conn.execute("RELEASE read_sweep")
        raise
    if not keep:
        conn.execute("ROLLBACK TO read_sweep")
        conn.execute("RELEASE read_sweep")
        return {"answered": len(answers), "preview": True}
    conn.execute("RELEASE read_sweep")
    _check_written(conn, cfg, run_id, name, gname)
    r2 = _gate_row(conn, cid, gid, SWEEP_ITEM)
    return {"answered": len(answers), "validated": bool(r2[9]), "reason": r2[8], "next": next_after_gate(conn, cid, gid, name, gname)}


def sweep_ok(conn, cfg, s: dict, L: dict, cid: int, gid: int) -> str | None:
    """None when the sweep of the subgroup holds (LayerCheck validates the sweep row by this); else why not."""
    left = sweep_candidates(conn, cfg, s, L, cid, gid)
    return None if not left else f"{len(left)} older observation(s) are still unmarked on the subgroup's occurrences (for example {sorted(left)[:5]}): run ReadSweep"


# ── the evidence validation (B5) ──

def evidence_scope(conn, cfg, L: dict, cid: int, gid: int) -> dict:
    """The observations of the subgroup (specification v5, 1A and B5): its own (the observations of its ledger rows of S1 to 2.1, by step) and the older ones with a live word node on
    its occurrences. {observation id: {"step": step or None, "item": item or None, "nature": ..., ...}}. Indexed lookups in chunks."""
    out: dict = {}
    for lid, step, item in conn.execute("SELECT id, step, item FROM collection_layer_item WHERE collection_id=? AND subgroup_id=? AND deleted=0 AND state!='retired' AND step IN ('S1','1.1','1.2','2.1') "
                                        "AND item NOT IN (?,?,?)", (cid, gid, lr.bv.OLD_ITEM, SWEEP_ITEM, EVIDENCE_ITEM)).fetchall():
        for (oid,) in conn.execute("SELECT id FROM ib_observation WHERE stable_key >= ? AND stable_key < ? AND deleted=0", (f"layer:{lid}:", f"layer:{lid};")):
            out[oid] = {"step": step, "item": item}
    occ = [o["vl_id"] for o in L["d"]["occurrences"] if o["group"] == gid]
    for oid, vl in conn.execute("SELECT DISTINCT observation_id, verse_lexical_id FROM ib_node WHERE deleted=0 AND verse_lexical_id IS NOT NULL AND collection_id=? "
                                "AND subgroup_id=?", (cid, gid)).fetchall():      # a node that carries the subgroup is in its scope (LR-05), as the 3.1 open gate judges it; a word node is one on an occurrence, whether or not it also traces (#2637 v20 K1)
        out.setdefault(oid, {"step": None, "item": None})
        if vl is not None and vl not in occ:
            occ.append(vl)
    for (oid,) in _ids_in(conn, "SELECT DISTINCT n.observation_id FROM ib_node n WHERE n.deleted=0 AND n.verse_lexical_id IN ({ids})", occ, cfg):
        out.setdefault(oid, {"step": None, "item": None})
    for r in _ids_in(conn, "SELECT id, stage, tag, nature, obs_text, basis, parts, deleted FROM ib_observation WHERE id IN ({ids})", list(out), cfg):
        if r[7]:
            out.pop(r[0], None)
            continue
        out[r[0]].update({"stage": r[1], "kind": r[2], "nature": r[3], "text": r[4] or "", "basis": r[5], "grounds": (json.loads(r[6]) if r[6] else {}).get("grounds")})
    return {"occ": occ, "obs": {k: v for k, v in out.items() if "stage" in v}}


def evidence_check(conn, cfg, L: dict, cid: int, gid: int, scope: dict | None = None) -> dict:
    """The code checks of the evidence validation of one subgroup (B5; VA-06, evidence layer only; inner being is not judged here): every observation marked; none without a live node;
    no word node missing a required column without its reason; no live trace to a deleted observation; no two of one text; every B1 observation traced by a sense; every sense traced
    by the 2.1 observations that stand on its occurrences, where there are any; no older observation of the subgroup left open in the ledger. {check: [ids]}; empty lists pass."""
    sc = scope or evidence_scope(conn, cfg, L, cid, gid)
    obs, occ = sc["obs"], set(sc["occ"])
    vr = cfg.required_setting("validate.reading")
    cols = (json.loads(vr) if isinstance(vr, str) else vr)["word_columns"]
    f = {k: [] for k in ("unmarked", "no_node", "word_missing", "traced_dead", "duplicate_text", "b1_not_traced_by_a_sense", "sense_not_traced_by_2_1", "older_open")}
    nodes: dict = {}
    for r in _ids_in(conn, f"SELECT id, observation_id, traced_observation_id, verse_lexical_id, disposition_note, {', '.join(cols)} FROM ib_node WHERE deleted=0 AND observation_id IN ({{ids}})", list(obs), cfg):
        nodes.setdefault(r[1], []).append(r)
    targets = {n[2] for ns in nodes.values() for n in ns if n[2] is not None}
    live = {r[0]: r[1] == 0 for r in _ids_in(conn, "SELECT id, deleted FROM ib_observation WHERE id IN ({ids})", targets, cfg)}
    texts: dict = {}
    for oid, o in obs.items():
        if o["nature"] is None:
            f["unmarked"].append(oid)
        ns = nodes.get(oid, [])
        if not ns:
            f["no_node"].append(oid)
        for n in ns:
            if n[2] is not None and n[3] is None:
                if not live.get(n[2], False) and o["nature"] != "inner_being":      # an inner-being observation's traces are the inner-being layer's (IB-07, C4), not judged here (VA-06)
                    f["traced_dead"].append(oid)
                continue
            if (o["step"] or n[3] in occ) and any(v is None for v in n[5:]) and not n[4]:
                f["word_missing"].append(oid)
        if o["nature"] == "evidence" and o["text"]:
            texts.setdefault((o["stage"], " ".join(o["text"].split()).lower()), []).append(oid)
    f["duplicate_text"] = [v for v in texts.values() if len(v) > 1]
    traces = {oid: {n[2] for n in nodes.get(oid, []) if n[2] is not None and n[3] is None} for oid in obs}
    words = {oid: {n[3] for n in nodes.get(oid, []) if n[3] is not None and n[2] is None} for oid in obs}
    b1 = [o for o, v in obs.items() if v["step"] == "S1"]
    senses = [o for o, v in obs.items() if v["step"] == "1.1"]
    b3 = [o for o, v in obs.items() if v["step"] == "2.1"]
    by_sense = set().union(*[traces[x] for x in senses]) if senses else set()
    f["b1_not_traced_by_a_sense"] = [o for o in b1 if o not in by_sense]
    for x in senses:
        stand = [y for y in b3 if words[y] & words[x]]
        if stand and not any(x in traces[y] for y in stand):
            f["sense_not_traced_by_2_1"].append(x)
    f["older_open"] = [int(r[0]) for r in conn.execute("SELECT subject FROM collection_layer_item WHERE collection_id=? AND subgroup_id=? AND item=? AND state='open' AND deleted=0",
                                                       (cid, gid, lr.bv.OLD_ITEM)) if str(r[0]).isdigit()]
    f = {k: sorted(set(v)) if k != "duplicate_text" else v for k, v in f.items()}
    return {"findings": f, "passes": not any(f.values()), "observations": len(obs), "evidence": sum(1 for v in obs.values() if v["nature"] == "evidence")}


def evidence_read(conn, cfg, ids) -> set:
    """The observations of `ids` whose truth and coherence a reading has recorded in the evidence validation (column evidence_read of ib_observation_change)."""
    return {r[0] for r in _ids_in(conn, "SELECT DISTINCT observation_id FROM ib_observation_change WHERE column_name='evidence_read' AND observation_id IN ({ids})", ids, cfg)}


def evidence_ok(conn, cfg, L: dict, cid: int, gid: int) -> str | None:
    """None when the evidence validation of the subgroup holds (LayerCheck validates the evidence-validation row by this): the code checks pass and every evidence observation of the
    subgroup is read; else why not."""
    sc = evidence_scope(conn, cfg, L, cid, gid)
    chk = evidence_check(conn, cfg, L, cid, gid, sc)
    if not chk["passes"]:
        return "the code checks do not pass: " + "; ".join(f"{k} {len(v)}" for k, v in chk["findings"].items() if v)
    ev = [o for o, v in sc["obs"].items() if v["nature"] == "evidence"]
    unread = sorted(set(ev) - evidence_read(conn, cfg, ev))
    return None if not unread else f"{len(unread)} evidence observation(s) not yet read for truth and coherence (for example {unread[:5]}): run ReadEvidence"


def _verses_of(conn, cfg, oids) -> tuple[dict, list]:
    """({observation: [references]}, [{reference, text}]) for the live word nodes of the observations (by verse_lexical_id, or by the osis reference of an older node without one), the verses once."""
    by_vl, by_osis = {}, {}
    for oid, vlid, ref in _ids_in(conn, "SELECT observation_id, verse_lexical_id, verse_reference FROM ib_node WHERE deleted=0 AND traced_observation_id IS NULL AND observation_id IN ({ids})", oids, cfg):
        if vlid is not None:
            by_vl.setdefault(vlid, set()).add(oid)
        elif ref:
            by_osis.setdefault(ref, set()).add(oid)
    holders: dict = {}
    for vlid, vid in _ids_in(conn, "SELECT id, verse_id FROM verse_lexical WHERE id IN ({ids})", list(by_vl), cfg):
        holders.setdefault(vid, set()).update(by_vl[vlid])
    for vid, osis in _ids_in(conn, "SELECT id, osisId FROM verse WHERE deleted=0 AND osisId IN ({ids})", list(by_osis), cfg):
        holders.setdefault(vid, set()).update(by_osis[osis])
    refs, verses = {}, []
    for vid, ref, text, osis in sorted((tuple(x) for x in _ids_in(conn, "SELECT id, reference, text, osisId FROM verse WHERE id IN ({ids})", list(holders), cfg)), key=lambda x: x[0]):
        verses.append({"reference": ref or osis, "text": text or ""})
        for oid in holders[vid]:
            refs.setdefault(oid, []).append(ref or osis)
    return refs, verses


def read_evidence(conn, cfg, run_id: str, name: str, subgroup: str, out_dir: pathlib.Path) -> dict:
    """The evidence validation (B5) of one subgroup: the code checks, and the package of the next evidence observations of the subgroup not yet read, in the order of the steps, each with its
    text, basis, grounds, verses and the observations it traces; the verses once. Refused while the sweep of the subgroup is not answered and validated."""
    t0 = time.monotonic()
    st = settings(cfg)
    rt, lim = st["evidence"], st["limits"]
    cid, gid, gname = _subgroup(conn, name, subgroup)
    _open_gate_rows(conn, cfg, run_id, name, gname, cid, gid)
    sw = _gate_row(conn, cid, gid, SWEEP_ITEM)
    if not (sw[6] == "observed" and sw[9]):
        raise ReadError(f"the evidence validation of {gname!r} comes after its sweep; next: " + next_after_gate(conn, cid, gid, name, gname))
    row = _gate_row(conn, cid, gid, EVIDENCE_ITEM)
    L = lr.load(conn, cfg, name, pairs=False, subgroup=gname)
    with sg.budget(conn, cfg, "ReadEvidence"):
        sc = evidence_scope(conn, cfg, L, cid, gid)
        from . import validationactions as va      # a trace to a deleted observation supports nothing: released before the checks, so it never holds the gate (#2618)
        va.release_dead_traces(conn, run_id, "Claude", list(sc["obs"]))
        chk = evidence_check(conn, cfg, L, cid, gid, sc)
        ev = [o for o, v in sc["obs"].items() if v["nature"] == "evidence"]
        unread = sorted(set(ev) - evidence_read(conn, cfg, ev), key=lambda o: (["S1", "1.1", "1.2", "2.1", None].index(sc["obs"][o]["step"]), o))
    if not unread:
        if chk["passes"] and not (row[6] == "observed" and row[9]):
            conn.execute(f"UPDATE collection_layer_item SET state='observed', answered_at={lr.NOW}, reason=?, updated_at={lr.NOW}, run_id=? WHERE id=?",
                         (f"validated: the code checks pass and all {len(ev)} evidence observations are read", run_id, row[0]))
            _check_written(conn, cfg, run_id, name, gname)
        if chk["passes"]:
            raise ReadNext(f"the evidence validation of {gname!r}: every evidence observation is read. Next: " + next_after_gate(conn, cid, gid, name, gname))
        # every observation is read but a code check fails: a package of the repairs alone, with the failing checks and the actions (#2637 v20 K1)
    traced = {}
    for r in _ids_in(conn, "SELECT observation_id, traced_observation_id FROM ib_node WHERE deleted=0 AND traced_observation_id IS NOT NULL AND observation_id IN ({ids})", unread, cfg):
        traced.setdefault(r[0], []).append(r[1])
    batch, size = [], 0
    for oid in unread:
        if len(batch) >= rt["batch_observations"]:
            break
        o = sc["obs"][oid]
        x = {"observation": oid, "step": o["step"] or f"older ({o['stage']})", "item": o["item"], "kind": o["kind"], "text": o["text"], "basis": o["basis"], "grounds": o["grounds"],
             "traces": sorted(traced.get(oid, []))}
        n = len(json.dumps(x, ensure_ascii=False)) + 300
        if batch and size + n > rt["package_max_chars"]:
            break
        batch.append(x)
        size += n
    from . import collectionvalidate as cv
    refs, verses = _verses_of(conn, cfg, [x["observation"] for x in batch])
    for x in batch:
        x["verses"] = sorted(set(refs.get(x["observation"], [])))
    conn.execute(f"UPDATE collection_layer_item SET pulled_at={lr.NOW}, updated_at={lr.NOW} WHERE id=?", (row[0],))
    pkg = {"command": "ReadEvidence", "collection": L["name"], "subgroup": gname, "step": "2.1", "item": EVIDENCE_ITEM,
           "made": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "batch": {"observations": len(batch), "left_after_this": len(unread) - len(batch), "evidence_in_scope": len(ev), "observations_in_scope": chk["observations"]},
           "code_checks": {"passes": chk["passes"], "findings": chk["findings"]},
           "instruction": instruction(conn, rt), "observations": batch, "verses": verses,
           "validation_actions": {k: list(cv._signature(f)[1]) for k, f in sorted(cv._actions(cfg).items())},
           "answer": {"command": "ReadEvidence", "collection": L["name"], "subgroup": gname,
                      "observations": [{"observation": x["observation"], "verdict": "true | repair", "why": "", "actions": []} for x in batch],
                      "repairs": []}}
    secs = round(time.monotonic() - t0, 2)
    chars = len(json.dumps(pkg, ensure_ascii=False))
    pkg["measured"] = {"package_chars": chars, "seconds": secs}
    if secs > lim["read_max_seconds"]:
        raise ReadError(f"ReadEvidence for {gname!r} took {secs} s, more than {lim['read_max_seconds']} s; nothing is written")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"readevidence-{_slug(L['name'])}-{_slug(gname)}-{datetime.datetime.now().strftime('%Y%m%dt%H%M%S')}.json"
    pid = _write(conn, path, pkg, run_id)
    return {"path": path, "packet": pid, "observations": len(batch), "left": len(unread) - len(batch), "passes": chk["passes"], "chars": chars, "seconds": secs}


def record_evidence(conn, cfg, run_id: str, data: dict, keep: bool, collect: bool = False) -> dict:
    """Check a filled ReadEvidence answer whole and write it in one transaction: each observation of the answer is an evidence observation of the subgroup, answered once, `true` (with
    `why`: what in the verses and the data bears it out) or `repair` (with `why` and the `actions` of the validation that repair it, cfg_setting validate.reading actions). The repairs are
    written through collectionvalidate.record; each observation answered is logged as read (evidence_read). When every evidence observation is read and the code checks pass, the
    evidence-validation row is answered and validated."""
    keep = keep and not collect      # CheckAnswer (#2637 X3): every check, nothing kept
    from . import collectionvalidate as cv
    from . import observationrecord as orec
    if data.get("command") != "ReadEvidence":
        raise ReadError("this is not a ReadEvidence answer (its `command` must be ReadEvidence; fill the `answer` part of the package)")
    name, sub = str(data.get("collection") or ""), str(data.get("subgroup") or "")
    cid, gid, gname = _subgroup(conn, name, sub)
    row = _gate_row(conn, cid, gid, EVIDENCE_ITEM)
    if row is None:
        raise ReadError(f"subgroup {gname!r} has no evidence-validation row: run ReadEvidence first")
    L = lr.load(conn, cfg, name, pairs=False, subgroup=gname)
    sc = evidence_scope(conn, cfg, L, cid, gid)
    ev = {o for o, v in sc["obs"].items() if v["nature"] == "evidence"}
    errors, seen, actions = [], set(), []
    items = data.get("observations") or []
    for i, a in enumerate(items, 1):
        oid, verdict, why = a.get("observation"), a.get("verdict"), (a.get("why") or "").strip()
        where = f"observation {i} ({oid})"
        if oid in seen:
            errors.append(f"{where}: answered twice")
        seen.add(oid)
        if oid not in ev:
            errors.append(f"{where}: not an evidence observation of {gname!r}")
        if verdict not in ("true", "repair"):
            errors.append(f"{where}: verdict is true or repair")
        if len(why) < 20:
            errors.append(f"{where}: why says, in words, what in the verses and the data bears it out or what is wrong (20 characters or more)")
        if verdict == "repair" and not a.get("actions"):
            errors.append(f"{where}: a repair names the actions of the validation that make it true")
        if verdict == "true" and a.get("actions"):
            errors.append(f"{where}: a true observation takes no action")
        actions += a.get("actions") or []
    actions += [x for x in (data.get("repairs") or []) if isinstance(x, dict)]      # repairs of the code checks, on observations outside this package (#2637 v20 K1)
    if not items and not data.get("repairs"):
        errors.append("the answer holds no observation")
    if errors and not collect:
        raise ReadError("the answer is refused whole, nothing written:\n  " + "\n  ".join(errors))
    conn.execute("SAVEPOINT read_evidence")
    try:
        repaired = {}
        if actions:
            try:
                repaired = cv.record(conn, cfg, run_id, {"collection": name, "actions": actions}, keep=True, collect=collect)
            except cv.ValidateError as exc:
                if not collect:
                    raise
                errors += _lines(exc)
        if errors:
            raise ReadError("the answer is refused whole, nothing written:\n  " + "\n  ".join(errors))
        for a in items:
            orec.log(conn, a["observation"], None, "evidence_read", None, a["verdict"], a["why"], None, run_id, lr.bv.WHO)
        chk = evidence_check(conn, cfg, L, cid, gid)
        ev2 = [o for o, v in evidence_scope(conn, cfg, L, cid, gid)["obs"].items() if v["nature"] == "evidence"]
        left = sorted(set(ev2) - evidence_read(conn, cfg, ev2))
        if not left and chk["passes"]:
            conn.execute(f"UPDATE collection_layer_item SET state='observed', answered_at={lr.NOW}, reason=?, updated_at={lr.NOW}, run_id=? WHERE id=?",
                         (f"validated: the code checks pass and all {len(ev2)} evidence observations are read", run_id, row[0]))
    except (cv.ValidateError, orec.Refused) as exc:
        conn.execute("ROLLBACK TO read_evidence")
        conn.execute("RELEASE read_evidence")
        raise ReadError(f"the answer is refused whole, nothing written:\n  {exc}")
    except Exception:
        conn.execute("ROLLBACK TO read_evidence")
        conn.execute("RELEASE read_evidence")
        raise
    out = {"read": len(items), "repairs": sum(1 for a in items if a["verdict"] == "repair"), "actions": len(actions), "left": len(left), "checks_pass": chk["passes"],
           "failing": {k: v[:5] for k, v in chk["findings"].items() if v}}
    if not keep:
        conn.execute("ROLLBACK TO read_evidence")
        conn.execute("RELEASE read_evidence")
        return {**out, "preview": True}
    conn.execute("RELEASE read_evidence")
    _check_written(conn, cfg, run_id, name, gname)
    r2 = _gate_row(conn, cid, gid, EVIDENCE_ITEM)
    return {**out, "validated": bool(r2[9]), "next": next_after_gate(conn, cid, gid, name, gname)}


def next_after_gate(conn, cid: int, gid: int, name: str, gname: str) -> str:
    """The next command at the end of step 2.1: ReadSweep until the sweep row is validated, then ReadEvidence until the evidence-validation row is, then step 3.1 of the subgroup."""
    cmd = f".\\iba\\app\\ps\\Collection-Build.ps1 -Collection {name} -Subgroup {layerloop.psq(gname)}"
    sw, ev = _gate_row(conn, cid, gid, SWEEP_ITEM), _gate_row(conn, cid, gid, EVIDENCE_ITEM)
    if sw is None or not (sw[6] == "observed" and sw[9]):
        return f"{cmd} -Action ReadSweep"
    if ev is None or not (ev[6] == "observed" and ev[9]):
        return f"{cmd} -Action ReadEvidence"
    return f"{cmd} -Action ReadElements  (step 2.1 is closed for the subgroup: step 3.1 is next)"


# ══ ReadElements / RecordElements: step 3.1, the elements of one subgroup (stage 4, C1) ═══════════════════════════════════════════

ELEMENTS_ITEM = "subgroup-analysis"


def next_after_elements(conn, cfg, name: str, gname: str) -> str:
    return (f".\\iba\\app\\ps\\Collection-Build.ps1 -Action LayerNext -Collection {name}  (the loop of {gname!r} is complete once 3.1 is validated: LayerNext names the next subgroup, "
            f"or 3.2 when every subgroup is through 3.1)")


def _elements_row(conn, cid: int, gid: int):
    return next((r for r in lr._rows(conn, cid, "3.1") if r[4] == gid and r[3] == ELEMENTS_ITEM and r[6] != "retired"), None)


def _earlier_readings(conn, cfg, cid: int, gid: int, vls, stages: list) -> list:
    """The inner-being observations of the build stages on the subgroup's occurrences that are not the subgroup's own (an earlier reading of a group the regrouping replaced, kept as inner
    being by the sweep): RW-13 answers only older observations of other stages, so these are answered in the record's `existing` (accept, modify, delete, merge, leave)."""
    own = set()
    for lid, in conn.execute("SELECT id FROM collection_layer_item WHERE collection_id=? AND subgroup_id=? AND deleted=0 AND state!='retired'", (cid, gid)).fetchall():
        own |= {r[0] for r in conn.execute("SELECT id FROM ib_observation WHERE stable_key >= ? AND stable_key < ? AND deleted=0", (f"layer:{lid}:", f"layer:{lid};"))}
    out, seen = [], set()
    for part in sg.chunks(sorted(vls), cfg):
        for r2 in conn.execute(f"SELECT DISTINCT o.id, o.stage, o.tag, o.obs_text FROM ib_observation o JOIN ib_node n ON n.observation_id=o.id WHERE o.deleted=0 AND n.deleted=0 "
                               f"AND o.nature='inner_being' AND o.stage IN ({','.join('?' * len(stages))}) AND n.verse_lexical_id IN ({','.join('?' * len(part))})", stages + part):
            if r2[0] not in seen and r2[0] not in own:
                seen.add(r2[0])
                out.append({"observation": r2[0], "stage": r2[1], "kind": r2[2], "text": r2[3] or ""})
    return sorted(out, key=lambda x: x["observation"])


def read_elements(conn, cfg, run_id: str, name: str, subgroup: str, out_dir: pathlib.Path) -> dict:
    """The package of step 3.1 of one subgroup (C1): the evidence observations of the subgroup to take up (by marker, the senses first; layerinner._sources), those it may rest on
    besides, the older inner-being observations on its occurrences to answer, its definition, the meaning by code, every verse of the subgroup with its text, the items a finding may
    use with their kinds, and the answer. One package for the subgroup, in parts where it is over its limit (#2654, rule 139): a 3.1 row is recorded whole (every observation taken up is rested on or declared not used), from the parts together. Opens 3.1 for the
    subgroup if it is not open (2.1 closed with its gates, the order gate, the evidence gate of 3.1)."""
    from . import layerinner as li
    t0 = time.monotonic()
    st = settings(cfg)
    rt, lim = st["elements"], st["limits"]
    s = lr.settings(cfg)
    cid, gid, gname = _subgroup(conn, name, subgroup)
    row = _elements_row(conn, cid, gid)
    opened = None
    if row is None:
        opened = lr.open_step(conn, cfg, run_id, name, "3.1", subgroup=gname)
        row = _elements_row(conn, cid, gid)
    if row is None:
        raise ReadError(f"step 3.1 has no row for {gname!r}: the subgroup has no evidence observation on its occurrences")
    if row[6] in ("observed", "none") and row[9]:
        raise ReadNext(f"the elements of {gname!r} are read and validated; next: " + next_after_elements(conn, cfg, name, gname))
    L = lr.load(conn, cfg, name, pairs=False, subgroup=gname)
    sd = lr.step_def(s, "3.1")
    idef = s["items"][ELEMENTS_ITEM]
    with sg.budget(conn, cfg, "ReadElements"):
        dem = li.demanded(L, ELEMENTS_ITEM, gid, "", conn)
        sources, required = li._sources(conn, s, L, sd, gid, "")
        order = {s["stages"]["1"]: 0, s["stages"]["2"]: 1, s["stages"]["0"]: 2}
        take = sorted((li._obs_line(conn, i) for i in required), key=lambda x: (order.get(x["stage"], 3), x["observation"]))
        besides = sorted((li._obs_line(conn, i) for i in sources - required), key=lambda x: (order.get(x["stage"], 3), x["observation"]))
        older = []
        stages = sorted(set(s["stages"].values()))
        seen = set()
        for part in sg.chunks(sorted(li._allowed(dem)), cfg):
            for r2 in conn.execute(f"SELECT DISTINCT o.id, o.stage, o.tag, o.obs_text FROM ib_observation o JOIN ib_node n ON n.observation_id=o.id WHERE o.deleted=0 AND n.deleted=0 "
                                   f"AND o.nature='inner_being' AND o.stage NOT IN ({','.join('?' * len(stages))}) AND n.verse_lexical_id IN ({','.join('?' * len(part))})", stages + part):
                if r2[0] not in seen:
                    seen.add(r2[0])
                    older.append({"observation": r2[0], "stage": r2[1], "kind": r2[2], "text": r2[3] or ""})
        answered = lr.bv.settled(conn, cfg, [o["observation"] for o in older]) | lr.bv.carried_later(conn, [o["observation"] for o in older], "3.1")
        for o in older:      # one answered at an earlier step is shown for the reading (IB-05) and answered again only if a finding changes it
            o["answered_before"] = o["observation"] in answered
        earlier = _earlier_readings(conn, cfg, cid, gid, li._allowed(dem), stages)
        verses = [{"reference": osis, "text": text} for osis, text in sorted(li._texts(conn, dem).items())]
        meaning = {}      # the head sense and the meaning range of each code, cut to lexicon_chars: the full lexicon is read at 1.2, whose enrichments 3.1 takes up (#2538: the whole lexicon was 301,474 of 388,907 characters for reasoning)
        for code in sorted({o["strong"] for o in dem if o["strong"]}):
            lx = lr._lexicon(conn, code, rt["lexicon_chars"])
            meaning[code] = {"sense_head": lx.get("sense_head"), "meaning_range": lx.get("meaning_range")}
    spec = lr.orec.items_setting(cfg)
    by_item = {i["key"]: i for i in spec["items"]}
    uses = [{"item": k, "name": by_item[k]["name"], "kinds": by_item[k]["kinds"], "bases": by_item[k]["bases"]} for k in idef["uses"] if k in by_item]
    conn.execute(f"UPDATE collection_layer_item SET pulled_at={lr.NOW}, updated_at={lr.NOW} WHERE id=?", (row[0],))
    occ = [{"occurrence": o["vl_id"], "reference": o["reference"], "osis": o["osis"], "surface": o["surface"], "strong": o["strong"]} for o in dem]
    allowed = li._allowed(dem)      # #2637 X2 (G1): the occurrences of this row each observation covers, so a finding names what it rests on and a role
    cmap = li._cover_map(conn, [x["observation"] for x in take + besides])
    for x in take + besides:
        x["covers"] = sorted(cmap.get(x["observation"], set()) & allowed)
    pkg = {"command": "ReadElements", "collection": L["name"], "subgroup": gname, "step": "3.1",
           "made": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "unit": {"ledger_id": row[0], "to_take_up": len(take), "may_rest_on_besides": len(besides), "older_inner_being": len(older), "earlier_readings": len(earlier),
                    "occurrences": len(occ), "verses": len(verses)},
           "instruction": instruction(conn, rt), "asks": idef["asks"], "uses": uses, "node_roles": lr.orec.node_role_groups(cfg), "allowed_values": lr.orec.allowed_values(cfg),
           "definition_of_the_subgroup": L["groups"][gid].get("note"), "meaning_by_code": meaning,
           "to_take_up": take, "may_rest_on_besides": besides, "older_inner_being": older, "earlier_readings": earlier, "occurrences": occ, "verses": verses,
           "answer": {"command": "ReadElements", "collection": L["name"], "subgroup": gname, "ledger_id": row[0],
                      "findings": [{"key": "f1", "kind": "", "text": "", "basis": "read | stated", "parts": {"item": " | ".join(idef["uses"]), "grounds": ""},
                                    "rests_on": ["<ids of the observations it rests on>"], "role": "<the node role of the words they cover>", "roles": {}, "route": " | ".join(lr.orec.allowed_values(cfg)["route"]),
                                    "read_back": []}],
                      "not_used": {}, "older": [{"observation": o["observation"], "action": " | ".join(lr.bv.ACTIONS), "reason": ""} for o in older if not o["answered_before"]],
                      "existing": [{"observation": o["observation"], "action": "accept | modify | delete | merge | leave", "reason": ""} for o in earlier]}}
    if row[6] == "observed":
        pkg["recorded_before"] = "the elements were recorded but their check failed: read them again (the record replaces the earlier reading)"
    secs = round(time.monotonic() - t0, 2)
    chars = len(json.dumps(pkg, ensure_ascii=False))
    pkg["measured"] = {"package_chars": chars, "seconds": secs}
    if secs > lim["read_max_seconds"]:
        raise ReadError(f"ReadElements for {gname!r} took {secs} s, more than {lim['read_max_seconds']} s; nothing is written")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"readelements-{_slug(L['name'])}-{_slug(gname)}-{datetime.datetime.now().strftime('%Y%m%dt%H%M%S')}.json"
    pids = _serve(conn, path, pkg, rt, run_id)      # #2654 (B:139): whole, or in parts where it is over its limit
    pid, chars = pids[0], pkg["measured"]["package_chars"]
    return {"path": path, "packet": pid, "parts": len(pids), "to_take_up": len(take), "older": len(older), "earlier": len(earlier), "verses": len(verses), "chars": chars, "seconds": secs, "opened": opened}


def record_elements(conn, cfg, run_id: str, data: dict, keep: bool, collect: bool = False) -> dict:
    """Check a filled ReadElements answer whole and write it through the recorder of stage 4 (layerinner.record: the finding rules, the traces to the evidence, the occurrences within
    what the finding rests on or read back, every observation taken up rested on or declared not used, the older inner-being observations answered, the written row checked as
    LayerCheck checks it); validate the row; name the next command. keep=False previews."""
    keep = keep and not collect      # CheckAnswer (#2637 X3): every check, nothing kept
    from . import layerinner as li
    if data.get("command") != "ReadElements":
        raise ReadError("this is not a ReadElements answer (its `command` must be ReadElements; fill the `answer` part of the package)")
    name, sub = str(data.get("collection") or ""), str(data.get("subgroup") or "")
    cid, gid, gname = _subgroup(conn, name, sub)
    row = _elements_row(conn, cid, gid)
    if row is None or data.get("ledger_id") != row[0]:
        raise ReadError(f"the answer is refused whole, nothing written:\n  ledger {data.get('ledger_id')} is not the 3.1 row of subgroup {gname!r}")
    s = lr.settings(cfg)
    L = lr.load(conn, cfg, name, pairs=False, subgroup=gname)
    dem = li.demanded(L, ELEMENTS_ITEM, gid, "", conn)
    earlier = {o["observation"] for o in _earlier_readings(conn, cfg, cid, gid, li._allowed(dem), sorted(set(s["stages"].values())))}
    named = {e.get("observation") for e in data.get("existing") or [] if isinstance(e, dict)}
    errors = []
    if earlier - named:
        errors.append(f"{len(earlier - named)} earlier reading(s) of the subgroup's scope have no answer in `existing` "
                      f"(for example {sorted(earlier - named)[:6]}): answer each with accept, modify, delete, merge or leave, with its reason")
    fill = {"disposition": "observed", "findings": data.get("findings") or [], "not_used": data.get("not_used") or {}, "older": data.get("older") or [], "existing": data.get("existing") or []}
    r = _faults(errors, collect, lambda: li.record(conn, cfg, run_id, {"collection": name, "step": "3.1", "subgroup": gname, "rows": [{"ledger_id": row[0], "fill": fill}]}, keep, collect=collect))
    out = {"observed": r["observed"], "nodes": r["nodes"]}
    if not keep:
        return {**out, "preview": True}
    _check_written(conn, cfg, run_id, name, gname, prechecked=True)
    r2 = _elements_row(conn, cid, gid)
    res = {**out, "validated": bool(r2[9]), "reason": (r2[8] or "")[:300] if not r2[9] else "", "next": next_after_elements(conn, cfg, name, gname)}
    if r2[9] and lr.superseded(conn, cid)["rows"]:      # the last subgroup through 3.1 closes 3.1 for the collection: the sweep runs here (researcher 2026-11-26, #2538)
        from . import layerloop
        if all(g["complete"] for g in layerloop.progress(conn, cfg, name)["subgroups"]):
            sw = lr.sweep_superseded(conn, cfg, run_id, name)
            res["swept"] = f"3.1 closed for the collection: {sw['rows']} row(s) of deleted subgroups retired, {sw['observations']} observation(s) removed"
    return res


# ══ ReadBehaviours / RecordBehaviours: step 3.2, the behaviours of the collection (stage 4, C2; #2538) ═════════════════════════════
# Researcher 2026-11-26: "step 3.2 is a fundamental part of the collection process and must be codified. it is not a process that is left open for interactive chat,
# although it is reading based and the method must be called from within a chat." One package for the collection (a 3.2 row is the collection's own and is recorded whole),
# written through the recorder of stage 4 (layerinner.record), checked as LayerCheck checks it.

BEHAVIOURS_ITEM = "collection-gathering"


def _behaviours_row(conn, cid: int):
    return next((r for r in lr._rows(conn, cid, "3.2") if r[3] == BEHAVIOURS_ITEM and r[6] != "retired"), None)


def next_after_behaviours(name: str) -> str:
    return (f".\\iba\\app\\ps\\Collection-Build.ps1 -Action LayerNext -Collection {name}  (3.2 is closed once its row is validated; 3.3 and the validation after stage 4 wait for "
            f"every collection to be complete)")


def _collection_of(conn, name: str) -> tuple[int, str]:
    try:
        return lr.ci._collection(conn, name)
    except lr.ci.IndexError_ as exc:
        raise ReadError(str(exc))


def _take_up_lines(conn, cfg, ids, sub_names: dict) -> list:
    """Each observation 3.2 takes up, whole: its text, kind, item, basis, the subgroups of its nodes, the 3.1 row it was written under (if any), and its occurrences (the nodes a finding may
    name, with their verses), each written "<occurrence id> <reference> (<surface>)". Read in chunks (idx_ib_node_observation_id)."""
    ids = sorted(ids)
    lines = {}
    for part in sg.chunks(ids, cfg):
        q = ",".join("?" * len(part))
        for oid, stage, tag, text, basis, parts, key in conn.execute(f"SELECT id, stage, tag, obs_text, basis, parts, stable_key FROM ib_observation WHERE id IN ({q})", part):
            lines[oid] = {"observation": oid, "stage": stage, "kind": tag, "item": (json.loads(parts) if parts else {}).get("item"), "basis": basis, "text": text or "",
                          "ledger_row": int(key.split(":")[1]) if (key or "").startswith("layer:") else None, "subgroups": set(), "occurrences": []}
        for oid, vl, ref, surf, sgid in conn.execute(f"SELECT observation_id, verse_lexical_id, verse_reference, surface, subgroup_id FROM ib_node WHERE deleted=0 AND traced_observation_id IS NULL "
                                                     f"AND verse_lexical_id IS NOT NULL AND observation_id IN ({q}) ORDER BY verse_lexical_id", part):
            lines[oid]["occurrences"].append(f"{vl} {ref} ({surf})")      # compact: "<occurrence id> <reference> (<surface>)"; as objects 3,342 nodes of thought took 241,016 characters
            if sgid in sub_names:
                lines[oid]["subgroups"].add(sub_names[sgid])
    out = []
    for oid in ids:
        x = lines[oid]
        x["subgroups"] = sorted(x["subgroups"])
        out.append(x)
    return sorted(out, key=lambda x: ((x["subgroups"] or ["~"])[0], x["observation"]))


def _shared(conn, cfg, cname: str, take: list) -> list:
    """#2656 G5: each code rendered under more than one subgroup of the collection, with its subgroups, their surfaces and counts, and the findings
    to take up that rest on its occurrences: what the renderings differentiate is read together here, at 3.2, for the collective meaning."""
    from . import subgroupreview as sr
    try:
        return sr.shared_for_behaviours(conn, cfg, cname, take)
    except sr.ReviewError:
        return []


def read_behaviours(conn, cfg, run_id: str, name: str, out_dir: pathlib.Path) -> dict:
    """The package of step 3.2 of a collection (C2): the 3.1 findings of its current subgroups to take up (layerinner._sources; researcher 2026-11-26), each whole with its subgroups and occurrences, the subgroups with their definitions, the items a finding may use with their kinds, the node roles, the older
    observations still unsettled on its occurrences, and the answer. Opens 3.2 if it is not open (every subgroup through 3.1)."""
    from . import layerinner as li
    t0 = time.monotonic()
    st = settings(cfg)
    rt, lim = st["behaviours"], st["limits"]
    s = lr.settings(cfg)
    cid, cname = _collection_of(conn, name)
    swept = None
    if lr.superseded(conn, cid)["rows"]:      # 3.1 closes with the sweep of what deleted subgroups left behind, run here by the method (researcher 2026-11-26, #2538)
        try:
            swept = lr.sweep_superseded(conn, cfg, run_id, cname)
        except lr.LayerError as exc:
            raise ReadError(f"3.1 is not closed for {cname!r}: {exc}")
    row = _behaviours_row(conn, cid)
    opened = None
    if row is None:
        opened = lr.open_step(conn, cfg, run_id, cname, "3.2")
        row = _behaviours_row(conn, cid)
    if row is None:
        raise ReadError(f"step 3.2 has no row for {cname!r}: the collection has no grouped occurrence")
    if row[6] in ("observed", "none") and row[9]:
        raise ReadNext(f"the behaviours of {cname!r} are read and validated; next: " + next_after_behaviours(cname))
    L = lr.load(conn, cfg, cname, pairs=False)
    sd = lr.step_def(s, "3.2")
    idef = s["items"][BEHAVIOURS_ITEM]
    subs = {r[0]: {"name": r[1], "definition": r[2]} for r in conn.execute("SELECT id, name, note FROM collection_subgroup WHERE collection_id=? AND deleted=0 ORDER BY id", (cid,))}
    with sg.budget(conn, cfg, "ReadBehaviours"):
        dem = li.demanded(L, BEHAVIOURS_ITEM, 0, "", conn)
        sources, required = li._sources(conn, s, L, sd, 0, "")
        take = _take_up_lines(conn, cfg, required, {k: v["name"] for k, v in subs.items()})
        older = lr.bv.older_on(conn, cfg, s, li._allowed(dem), 99)
        done = lr.bv.settled(conn, cfg, list(older))
        older = [{"observation": k, "stage": v.get("stage"), "kind": v.get("tag"), "nature": v.get("nature"), "text": v.get("text") or ""} for k, v in sorted(older.items()) if k not in done]
    spec = lr.orec.items_setting(cfg)
    by_item = {i["key"]: i for i in spec["items"]}
    uses = [{"item": k, "name": by_item[k]["name"], "kinds": by_item[k]["kinds"], "bases": by_item[k]["bases"]} for k in idef["uses"] if k in by_item]
    conn.execute(f"UPDATE collection_layer_item SET pulled_at={lr.NOW}, updated_at={lr.NOW} WHERE id=?", (row[0],))
    by_sub = {}
    for x in take:
        for g in x["subgroups"] or ["(no subgroup on its nodes)"]:
            by_sub.setdefault(g, []).append(x["observation"])
    pkg = {"command": "ReadBehaviours", "collection": cname, "step": "3.2",
           "made": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "unit": {"ledger_id": row[0], "to_take_up": len(take), "subgroups": len(subs), "older_unsettled": len(older), "occurrences": len(dem)},
           "instruction": instruction(conn, rt), "asks": idef["asks"], "uses": uses, "node_roles": lr.orec.node_role_groups(cfg), "allowed_values": lr.orec.allowed_values(cfg),
           "subgroups": [{"name": v["name"], "definition": v["definition"], "observations": by_sub.get(v["name"], [])} for v in subs.values()],
           "to_take_up": take, "older_unsettled": older,
           "shared": _shared(conn, cfg, cname, take),
           "answer": {"command": "ReadBehaviours", "collection": cname, "ledger_id": row[0], "disposition": "observed | none", "reason": "",
                      "findings": [{"key": "b1", "kind": "", "text": "", "basis": "read | stated", "parts": {"item": "flag", "flag_type": "discovery", "grounds": ""},
                                    "rests_on": ["<ids of the observations this behaviour gathers>"], "role": "<the node role of the words they cover>", "roles": {}, "route": " | ".join(lr.orec.allowed_values(cfg)["route"]),
                                    "read_back": []}],
                      "not_gathered": {}, "older": [{"observation": o["observation"], "action": " | ".join(lr.bv.ACTIONS), "reason": ""} for o in older], "existing": []}}
    if "(no subgroup on its nodes)" in by_sub:
        pkg["subgroups"].append({"name": "(no subgroup on its nodes)", "definition": None, "observations": by_sub["(no subgroup on its nodes)"]})
    if row[6] == "observed":
        pkg["recorded_before"] = "the behaviours were recorded but their check failed: read them again (the record replaces the earlier reading)"
    secs = round(time.monotonic() - t0, 2)
    chars = len(json.dumps(pkg, ensure_ascii=False))
    pkg["measured"] = {"package_chars": chars, "seconds": secs}
    max_s = rt.get("read_max_seconds", lim["read_max_seconds"])
    if secs > max_s:
        raise ReadError(f"ReadBehaviours for {cname!r} took {secs} s, more than {max_s} s (cfg_setting layer.read_types); nothing is written")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"readbehaviours-{_slug(cname)}-{datetime.datetime.now().strftime('%Y%m%dt%H%M%S')}.json"
    pids = _serve(conn, path, pkg, rt, run_id)      # #2654 (B:139): whole, or in parts where it is over its limit
    pid, chars = pids[0], pkg["measured"]["package_chars"]
    out = {"path": path, "packet": pid, "parts": len(pids), "to_take_up": len(take), "subgroups": len(subs), "older": len(older), "chars": chars, "seconds": secs, "opened": opened}
    if swept:
        out["swept"] = f"{swept['rows']} row(s) of deleted subgroups retired, {swept['observations']} observation(s) removed"
    return out


def record_behaviours(conn, cfg, run_id: str, data: dict, keep: bool, collect: bool = False) -> dict:
    """Check a filled ReadBehaviours answer whole and write it through the recorder of stage 4 (layerinner.record: at least one behaviour, a flag finding of type discovery; every finding
    rests on inner-being observations of the collection by traced nodes; its occurrences within theirs or read back; every observation taken up gathered or declared not gathered with
    its reason; the older observations answered; the written row checked as LayerCheck checks it); validate the collection's rows; name the next command. keep=False previews."""
    keep = keep and not collect      # CheckAnswer (#2637 X3): every check, nothing kept
    from . import layerinner as li
    if data.get("command") != "ReadBehaviours":
        raise ReadError("this is not a ReadBehaviours answer (its `command` must be ReadBehaviours; fill the `answer` part of the package)")
    cid, cname = _collection_of(conn, str(data.get("collection") or ""))
    row = _behaviours_row(conn, cid)
    if row is None or data.get("ledger_id") != row[0]:
        raise ReadError(f"the answer is refused whole, nothing written:\n  ledger {data.get('ledger_id')} is not the 3.2 row of {cname!r}")
    disp = data.get("disposition")
    if disp not in ("observed", "none"):
        raise ReadError("the answer is refused whole, nothing written:\n  `disposition` is observed (with findings) or none (with its reason)")
    fill = {"disposition": disp, "reason": data.get("reason") or "", "findings": data.get("findings") or [], "not_gathered": data.get("not_gathered") or {},
            "older": data.get("older") or [], "existing": data.get("existing") or []}
    r = _faults([], collect, lambda: li.record(conn, cfg, run_id, {"collection": cname, "step": "3.2", "rows": [{"ledger_id": row[0], "fill": fill}]}, keep, collect=collect))
    out = {"observed": r["observed"], "none": r["none"], "nodes": r["nodes"]}
    if not keep:
        return {**out, "preview": True}
    _check_written(conn, cfg, run_id, cname, None, prechecked=True)
    r2 = _behaviours_row(conn, cid)
    return {**out, "validated": bool(r2[9]), "reason": (r2[8] or "")[:300] if not r2[9] else "", "next": next_after_behaviours(cname)}


# ══ ReadReview / RecordReview: the review of a subgroup before its S1 (#2656, GP-05) ═══════════════════════════════════════════════════
def next_after_review(name: str) -> str:
    return f".\\iba\\app\\ps\\Collection-Build.ps1 -Action LayerNext -Collection {name}"


def read_review(conn, cfg, run_id: str, name: str, subgroup: str, out_dir: pathlib.Path) -> dict:
    """The package of the review of one subgroup before its S1 (#2656 G2, G3; method rule GP-05): its size and makeup (each surface and code with its
    count, short gloss, rendering share and the other subgroups that hold it), the screen pairs to keep or exclude, each with up to three of its
    verses, and, for a subgroup over cfg_setting group.review whose loop has not started, the decision to keep it or split it along its own
    differences into new subgroups. A subgroup needing no review is answered with ReadNext."""
    import collections
    from . import subgroupreview as sr
    t0 = time.monotonic()
    st = settings(cfg)
    rt = st["review"]
    cid, gid, gname = _subgroup(conn, name, subgroup)
    done = sr.reviewed(conn, gid)
    if done:
        raise ReadNext(f"the subgroup {gname!r} is reviewed ({done['decision']}); next: " + next_after_review(name))
    mk = sr.makeup(conn, cfg, name)
    why = sr.needs_review(conn, cfg, name, gid, mk)
    if not why:
        raise ReadNext(f"the subgroup {gname!r} needs no review (no screen pair, within cfg_setting group.review); next: " + next_after_review(name))
    g, L = mk["groups"][gid], mk["L"]
    started = conn.execute("SELECT 1 FROM collection_layer_item WHERE collection_id=? AND subgroup_id=? AND deleted=0 AND state!='retired' LIMIT 1",
                           (cid, gid)).fetchone() is not None
    big = sr.large(mk, gid)
    occ = [o for o in L["d"]["occurrences"] if o.get("group") == gid]
    by_surface = collections.defaultdict(collections.Counter)
    for o in occ:
        by_surface[o["surface"]][o["strong"] or "-"] += 1
    pairs = mk["pairs"].get(gid, [])
    pkg = {"command": "ReadReview", "collection": L["name"], "subgroup": gname, "step": "review",
           "made": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "unit": {"occurrences": g["occurrences"], "verses": g["verses"], "codes": g["codes"], "excluded_before": g["excluded"], "screen_pairs": len(pairs),
                    "over_the_review_size": big, "loop_started": started, "why_reviewed": why},
           "instruction": instruction(conn, rt), "review_size": mk["settings"][sr.REVIEW], "screen_cut": mk["settings"][sr.SCREEN]["share_cut"],
           "surfaces": [{"surface": s, "occurrences": sum(c.values()), "codes": ", ".join(f"{k} ({n})" for k, n in c.most_common())}
                        for s, c in sorted(by_surface.items(), key=lambda kv: -sum(kv[1].values()))],
           "codes": [{"code": c, "gloss": mk["codes"][c]["gloss"], "occurrences": mk["under"][c][gid], "rendering_share": mk["codes"][c]["share"],
                      "also_under": {mk["groups"][o]["name"]: n for o, n in mk["under"][c].items() if o != gid}}
                     for c in sorted((c for c in mk["under"] if gid in mk["under"][c]), key=lambda c: -mk["under"][c][gid])],
           "screen": pairs,
           "answer": {"command": "ReadReview", "collection": L["name"], "subgroup": gname,
                      "screen": [{"pair": p["pair"], "answer": "keep | exclude", "reason": ""} for p in pairs]}}
    if big and not started:
        pkg["answer"].update({"decision": "keep | split", "reason": "", "splits": [{"name": "", "definition": "", "surfaces": []}]})
    secs = round(time.monotonic() - t0, 2)
    pkg["measured"] = {"package_chars": data_chars(conn, pkg), "seconds": secs}
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"readreview-{_slug(L['name'])}-{_slug(gname)}-{datetime.datetime.now().strftime('%Y%m%dt%H%M%S')}.json"
    pids = _serve(conn, path, pkg, rt, run_id)
    return {"path": path, "packet": pids[0], "parts": len(pids), "screen_pairs": len(pairs), "over_the_review_size": big, "loop_started": started,
            "chars": pkg["measured"]["package_chars"], "seconds": secs}


def record_review(conn, cfg, run_id: str, data: dict, keep: bool, collect: bool = False) -> dict:
    """Check a filled ReadReview answer whole and write it (#2656, GP-05): each screen pair kept or excluded with its reason (collectionindex.exclude,
    screen_keep); a subgroup over the review size kept with its reason, or split into NEW subgroups along its own differences (make_group, place;
    an existing subgroup is refused: a review never moves a surface into one and never joins); the decision marked on the subgroup. Where the
    subgroup's loop has started, the S1 rows of the excluded words are retired with their observations (layerreading.open_step)."""
    from . import subgroupreview as sr
    keep = keep and not collect
    if data.get("command") != "ReadReview":
        raise ReadError("this is not a ReadReview answer (its `command` must be ReadReview; fill the `answer` part of the package)")
    name, sub = str(data.get("collection") or ""), str(data.get("subgroup") or "")
    cid, gid, gname = _subgroup(conn, name, sub)
    lay = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.reading'").fetchone()[0])
    minr, mint = lay["min_reason_chars"], lay["min_text_chars"]
    mk = sr.makeup(conn, cfg, name)
    pairs = {p["pair"] for p in mk["pairs"].get(gid, [])}
    errors, answered = [], {}
    if sr.reviewed(conn, gid):
        errors.append(f"the subgroup {gname!r} is reviewed already: run LayerNext")
    for i, x in enumerate(data.get("screen") or [], 1):
        p, a, why = str(x.get("pair") or ""), str(x.get("answer") or "").strip(), str(x.get("reason") or "").strip()
        if p not in pairs:
            errors.append(f"screen {i}: {p!r} is not a screen pair of the subgroup {gname!r} this packet offered")
            continue
        if a not in ("keep", "exclude"):
            errors.append(f"screen {p}: the answer is keep or exclude, not {a!r}")
            continue
        if len(why) < minr:
            errors.append(f"screen {p}: the reason says in words why ({minr} characters or more)")
        answered[p] = (a, why)
    left = sorted(pairs - set(answered))
    if left:
        errors.append(f"{len(left)} screen pair(s) not answered: {', '.join(left[:10])}{' ...' if len(left) > 10 else ''}")
    big = sr.large(mk, gid)
    started = conn.execute("SELECT 1 FROM collection_layer_item WHERE collection_id=? AND subgroup_id=? AND deleted=0 AND state!='retired' LIMIT 1",
                           (cid, gid)).fetchone() is not None
    dec, dwhy = str(data.get("decision") or "").strip(), str(data.get("reason") or "").strip()
    if " | " in dec:
        dec = ""
    splits = [s for s in data.get("splits") or [] if isinstance(s, dict) and str(s.get("name") or "").strip()]
    if big and not started:
        if dec not in ("keep", "split"):
            errors.append(f"the subgroup {gname!r} is over the review size (cfg_setting group.review): the decision is keep or split, not {dec!r} (GP-05)")
        elif len(dwhy) < minr:
            errors.append(f"the decision {dec}: its reason says in words why ({minr} characters or more)")
    if splits or dec == "split":
        mine = {r[2] for r in mk["L"]["index"] if r[4] == gid and r[5] == "placed"}
        existing = {r[0].lower() for r in conn.execute("SELECT name FROM collection_subgroup WHERE collection_id=? AND deleted=0", (cid,))}
        if started:
            errors.append(f"the loop of {gname!r} has started: a subgroup is split only before its S1 opens (GP-05)")
        elif not big:
            errors.append(f"a split is the review of a subgroup over the review size; {gname!r} is within it (cfg_setting group.review)")
        elif dec != "split":
            errors.append("splits are given only with the decision split")
        elif not splits:
            errors.append("the decision split names at least one new subgroup in `splits`, each with its name, definition and surfaces")
        seen, names = set(), set()
        for s in splits:
            n = str(s.get("name")).strip()
            if n.lower() in existing:
                errors.append(f"split {n!r}: an existing subgroup of the collection; a review never moves a surface into an existing subgroup and never joins (GP-05)")
            if n.lower() in names:
                errors.append(f"split {n!r}: named twice")
            names.add(n.lower())
            if len(str(s.get("definition") or "").strip()) < mint:
                errors.append(f"split {n!r}: its definition (the meaning its surfaces share) is missing or under {mint} characters")
            surfs = [str(x).strip().lower() for x in s.get("surfaces") or [] if str(x).strip()]
            if not surfs:
                errors.append(f"split {n!r}: names no surface")
            for x in surfs:
                if x not in mine:
                    errors.append(f"split {n!r}: {x!r} is not a surface of the subgroup {gname!r}")
                elif x in seen:
                    errors.append(f"split {n!r}: {x!r} is placed twice")
                seen.add(x)

    def write():
        conn.execute("SAVEPOINT review")
        lr.ci._MEMO = lr.ci.memo_codes(conn, [p.rsplit("|", 1)[0] for p in answered])      # one scan for the codes of every surface answered
        try:
            n_ex = n_keep = 0
            for p, (a, why) in answered.items():
                surface, code = p.rsplit("|", 1)
                if a == "exclude":
                    lr.ci.exclude(conn, run_id, name, surface, code, why)
                    n_ex += 1
                else:
                    lr.ci.screen_keep(conn, run_id, name, surface, code, why)
                    n_keep += 1
            made = []
            if dec == "split" and splits:
                for s in splits:
                    n = str(s.get("name")).strip()
                    made.append(lr.ci.make_group(conn, run_id, name, n, f"{str(s.get('definition')).strip()} [split from {gname} by its review, run {run_id}]")["id"])
                    lr.ci.place(conn, run_id, name, n, [str(x).strip().lower() for x in s.get("surfaces")], None,
                                f"split from {gname} along its own differences by its review (GP-05): {dwhy}")
                lr.ci.retire_empty_groups(conn, run_id, cid, f"the review of {gname}")
            lr.ci.review_mark(conn, run_id, gid, dec or "screen", dwhy or f"screen: {n_ex} excluded, {n_keep} kept")
            for ng in made:
                lr.ci.review_mark(conn, run_id, ng, f"split from {gname}", dwhy)
            if started and n_ex:      # the S1 rows of the excluded words are retired with their observations (the data no longer demands them)
                lr.open_step(conn, cfg, run_id, name, lr.settings(cfg)["steps"][0]["key"], subgroup=gname)
            if not keep:
                conn.execute("ROLLBACK TO review")
            conn.execute("RELEASE review")
            return {"excluded": n_ex, "kept": n_keep, "split_into": len(made)}
        except Exception:
            conn.execute("ROLLBACK TO review")
            conn.execute("RELEASE review")
            raise
        finally:
            lr.ci._MEMO = None
    r = _faults(errors, collect, write if (answered or dec) else None) or {"excluded": 0, "kept": 0, "split_into": 0}
    return {**r, "preview": not keep, "next": next_after_review(name)}
