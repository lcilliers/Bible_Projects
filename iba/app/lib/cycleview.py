"""cycleview -- escalation #2637, plan v3 X6 and X7 (outputs/escalation/2637-build-plan-v3-20261126.md): the reading cycle of a collection (or one
subgroup) in one view, and the audit of a run that B:138 requires.

The view: each step of the loop with its state, the ledger rows by step and state, the packages the read commands wrote (by name), and every
refusal and crash kept in read_failure with its rule keys. The audit (the run passes only when all three hold):
  stated         every problem line of every refusal names its rule ([KEY], refusalrules.annotate): a line with no key is a rule the packet did
                 not state
  no crash       no crash of a read or record command in the window
  no other file  every file of the collection in the working folder written in the window is one a package command writes
                 (cfg_setting layer.cycle package_patterns, {c} the collection's slug)
The window starts at `since` (ISO-8601 UTC), or covers all time. Read-only; the handler writes the report (cfg_setting layer.cycle report_name).
"""
from __future__ import annotations

import datetime
import json
import pathlib
import re

from . import layerloop
from . import refusalrules


def _slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-")


def build(conn, cfg, name: str, subgroup: str | None = None, since: str | None = None) -> dict:
    """{lines: the report, verdict: pass or fail, unstated, crashes, other_files}."""
    cyc = json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.cycle'").fetchone()[0])
    wd = pathlib.Path(json.loads(conn.execute("SELECT value FROM cfg_setting WHERE key='layer.working_dir'").fetchone()[0]))
    prog = layerloop.progress(conn, cfg, name)
    coll, cid = prog["collection"], prog["cid"]
    subs = [g for g in prog["subgroups"] if subgroup is None or g["name"].lower() == subgroup.lower()]
    lines = [f"# Reading cycle -- {coll}" + (f" / {subgroup}" if subgroup else ""), "",
             f"Window: {'since ' + since if since else 'all time'}. Read-only view (Collection-Build.ps1 -Action Cycle; #2637 X6, X7).", "", "## Steps", ""]
    for g in subs:
        lines.append(f"- {g['name']}: " + ", ".join(f"{s} {v}" for s, v in g["steps"].items()) + (" -- complete" if g["complete"] else ""))
    lines.append("- the collection: " + ", ".join(f"{s} {v}" for s, v in prog["collection_steps"].items()))
    gids = [g["id"] for g in subs] or [0]
    q = "SELECT step, state, validated, count(*) FROM collection_layer_item WHERE collection_id=? AND deleted=0"
    args = [cid]
    if subgroup:
        q += f" AND subgroup_id IN ({','.join('?' * len(gids))})"
        args += gids
    lines += ["", "## Ledger", ""] + [f"- {r[0]} {r[1]}{' validated' if r[2] else ''}: {r[3]}" for r in conn.execute(q + " GROUP BY 1, 2, 3 ORDER BY 1, 2", args)]

    c = _slug(coll)
    pats = [re.compile(p.replace("{c}", re.escape(c))) for p in cyc["package_patterns"]]
    t0 = datetime.datetime.fromisoformat(since.replace("Z", "+00:00")).timestamp() if since else 0
    mine = sorted(p for p in wd.glob(f"*{c}*") if p.is_file() and p.stat().st_mtime >= t0
                  and (not subgroup or _slug(subgroup) in p.name or p.name.startswith(("group-", "readbehaviours-"))))
    pk = [p for p in mine if any(x.match(p.name) for x in pats)]
    other = [p for p in mine if p not in pk]
    q = "SELECT id, command, subgroup, scope, state, created_at FROM read_packet WHERE lower(collection)=lower(?)"
    args = [coll]
    if subgroup:
        q += " AND lower(coalesce(subgroup,''))=lower(?)"
        args.append(subgroup)
    if since:
        q += " AND created_at >= ?"
        args.append(since)
    packets = conn.execute(q + " ORDER BY id", args).fetchall()
    lines += ["", "## Packets served (read_packet)", ""] + [f"- packet {r[0]} {r[5]} {r[1]}" + (f" / {r[2]}" if r[2] else "") + (f" ({r[3]})" if r[3] else "") + f": {r[4]}"
                                                         for r in packets]
    if packets:
        n_items = conn.execute(f"SELECT state, count(*) FROM read_answer WHERE packet_id IN ({','.join('?' * len(packets))}) GROUP BY state", [r[0] for r in packets]).fetchall()
        lines.append("- answer items: " + (", ".join(f"{s} {n}" for s, n in n_items) or "none"))
    lines += ["", "## Views written in the working folder", ""] + [f"- {p.as_posix()}" for p in pk]

    q = "SELECT created_at, step, kind, subgroup, rule_keys, problems FROM read_failure WHERE collection=?"
    args = [coll]
    if subgroup:
        q += " AND lower(subgroup)=?"
        args.append(subgroup.lower())
    if since:
        q += " AND created_at >= ?"
        args.append(since)
    fails = conn.execute(q + " ORDER BY id", args).fetchall()
    heads = [h.split("{}")[-1].strip() for h in refusalrules.load(conn).get("scan", {}).get("headings", [])]
    unstated, crashes = [], []
    lines += ["", "## Refusals and crashes", ""]
    for at, step, kind, sub, keys, probs in fails:
        lines.append(f"- {at} {step} {kind}" + (f" ({sub})" if sub else "") + f": rules {keys or 'none'}")
        if kind == "crash":
            crashes.append(f"{at} {step}: {(probs or '').splitlines()[0][:200] if probs else ''}")
            continue
        for ln in (probs or "").split("\n"):
            s = ln.strip()
            if s and not s.startswith("[") and not any(s.startswith(h) or s.endswith(h) for h in heads):
                unstated.append(f"{at} {step}: {s[:200]}")
    calls, audited = transcript_calls(cyc, wd, since)
    ok = not unstated and not crashes and not other and not calls and audited is not None
    lines += ["", "## Audit (B:138)", "", f"- verdict: {'PASS' if ok else 'FAIL'}",
              f"- refusal lines naming no rule (unstated): {len(unstated)}"] + [f"  - {x}" for x in unstated]
    lines += [f"- crashes: {len(crashes)}"] + [f"  - {x}" for x in crashes]
    lines += [f"- files in the working folder no package command writes: {len(other)}"] + [f"  - {p.as_posix()}" for p in other]
    if audited is None:
        lines.append("- tool calls outside the package: NOT AUDITED -- give -Since (the run's start), so the session transcript of the run is read")
    else:
        lines.append(f"- tool calls outside the package (session transcripts, {audited} call(s) read): {len(calls)}")
        lines += [f"  - {x}" for x in calls]
    return {"lines": lines, "verdict": "pass" if ok else "fail", "unstated": unstated, "crashes": crashes, "other_files": [p.as_posix() for p in other],
            "calls": calls}


def _allowed_shell(cmd: str, pats: list) -> bool:
    return any(re.fullmatch(p, cmd.strip(), flags=re.S) for p in pats)


def transcript_calls(cyc: dict, wd: pathlib.Path, since: str | None) -> tuple[list, int | None]:
    """#2637 design v2 F4: every tool call of the Claude Code session transcripts in the window that is not a package command. Allowed: a shell
    command that is one package command with literal parameters (cfg_setting layer.cycle allowed_shell, regular expressions), a Read or a Grep
    (layer.cycle view_tools) of one view (.md) in the working folder, and the tools of the app itself (allowed_tools). Anything else is listed: a script, a pipe, a variable, a file written by
    hand. Returns (the calls listed, the number of calls read), or ([], None) where there is no window or no transcript folder."""
    if not since or not cyc.get("transcript_dir"):
        return [], None
    folder = pathlib.Path(cyc["transcript_dir"]).expanduser()
    if not folder.is_dir():
        return [], None
    t0 = datetime.datetime.fromisoformat(since.replace("Z", "+00:00"))
    shell, tools, views = cyc.get("allowed_shell", []), set(cyc.get("allowed_tools", [])), wd.resolve()
    view_tools = set(cyc.get("view_tools") or ["Read"])
    out, n = [], 0
    for f in sorted(folder.glob("*.jsonl")):
        if datetime.datetime.fromtimestamp(f.stat().st_mtime, datetime.timezone.utc) < t0:
            continue
        for line in f.open(encoding="utf-8", errors="replace"):
            try:
                o = json.loads(line)
            except ValueError:
                continue
            if o.get("type") != "assistant" or o.get("isSidechain"):
                continue
            ts = str(o.get("timestamp") or "")
            if ts < since:
                continue
            for c in (o.get("message") or {}).get("content") or []:
                if not (isinstance(c, dict) and c.get("type") == "tool_use"):
                    continue
                n += 1
                name, inp = c.get("name", ""), c.get("input") or {}
                if name in tools or any(name.startswith(t[:-1]) for t in tools if t.endswith("*")):
                    continue
                if name in ("PowerShell", "Bash") and _allowed_shell(str(inp.get("command", "")), shell):
                    continue
                if name in view_tools:      # #2637 G3 (researcher 2026-11-30, option a): a Read, or a search (Grep), of one packet view in the working folder
                    vp = str(inp.get("file_path") or inp.get("path") or "")
                    try:
                        if vp and pathlib.Path(vp).resolve().is_relative_to(views) and vp.endswith(".md"):
                            continue
                    except (OSError, ValueError):
                        pass
                what = inp.get("command") or inp.get("file_path") or inp.get("pattern") or json.dumps(inp, ensure_ascii=False)
                out.append(f"{ts[:19]} {name}: {' '.join(str(what).split())[:160]}")
    return out, n
