"""subgroupreview -- escalation #2656 (design outputs/escalation/2656-subgroup-makeup-and-review-design-v2-20261130.md, approved by the researcher
2026-11-30, #2656 v8): keep a subgroup from being large by accident, without consolidating what its renderings differentiate.

  makeup      what a collection's subgroups hold (G1): for each subgroup its occurrences, verses and codes; for each code its count, its short gloss
              and its rendering share (of all the code's occurrences in the Bible, the share the ESV renders by a word of the collection); the codes
              under more than one subgroup (information for 3.2, never a reason to merge); the screen pairs of each subgroup.
  screen      (G2) a pair is a surface with one of its codes ("will|G2532"). A pair whose rendering share is under cfg_setting group.screen share_cut
              is listed for a judgement: keep (the code carries a sense of the collection in its verses) or exclude (the surface here is not the
              collection's word at all). An excluded pair is a row of collection_subgroup_surface with that code and state `excluded`
              (collectionindex.exclude); its occurrences are in no subgroup and are not read. A kept pair is a surface_event `screen_keep`.
  review      (G3) a subgroup over cfg_setting group.review (max_occurrences, max_codes), or with a screen pair unanswered, is reviewed before its S1
              opens: ReadReview / RecordReview. The review splits the subgroup along the differences within it into new subgroups, each judged on
              its own, or keeps it with a reason; it never moves a surface into an existing subgroup and never joins (GP-05). The decision is a
              surface_event `subgroup_review` on the subgroup.
  shared      (G5) the codes under more than one subgroup, for the 3.2 package, where the subgroups are reviewed together for collective meaning.

The researcher, 2026-11-30 (#2656 v6): "having three surfaces for a single strong is significant, and consolidating it for the sake of reducing
volume is not the right strategy"; "when these subgroups are reviewed together in 3.2 then it is the time groups the different sub groups together
for collective meaning."
Read-only except record() and the writes it calls (collectionindex.exclude, make_group, place). No tunable value is held here: the cut, the verses shown
for a pair, the length of a gloss and the phrase window are cfg_setting group.screen; the sizes are group.review.
"""
from __future__ import annotations

import collections
import json
import re

SCREEN, REVIEW = "group.screen", "group.review"


class ReviewError(Exception):
    """A refusal of the review; routed as 'refused' and nothing is written."""


def settings(conn) -> dict:
    out = {}
    for key in (SCREEN, REVIEW):
        r = conn.execute("SELECT value FROM cfg_setting WHERE key=? AND inactive=0", (key,)).fetchone()
        if r is None:
            raise ReviewError(f"cfg_setting {key} is missing: the screen and the review of a subgroup are not configured (#2656)")
        out[key] = json.loads(r[0])
    return out


def stem(word: str) -> str:
    """A surface's word cut to its stem (desires, desiring -> desir; willingly -> will), so a code's renderings are matched to the collection's words."""
    parts = (word or "").lower().split()
    w = parts[-1] if parts else ""
    for suf in ("ingly", "ingness", "ness", "ous", "ing", "edly", "ed", "es", "ly", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            return w[: -len(suf)]
    return w


def gloss(conn, code: str, limit: int) -> str:
    """The short gloss of a code: its sense head and the first line of its meaning tree, markup removed."""
    head = conn.execute("SELECT head FROM strong_sense WHERE strong=? AND deleted=0", (code,)).fetchone()
    first = conn.execute("SELECT sense_text FROM strong_meaning_tree WHERE strong_variant=? AND deleted=0 ORDER BY sort LIMIT 1", (code,)).fetchone()
    text = "; ".join(x for x in ((head[0] if head else None), (first[0] if first else None)) if x)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text)).strip()[:limit]


def renderings(conn, code: str, memo: dict) -> collections.Counter:
    """How the ESV renders a code across the Bible: the stems of its surfaces in verse_lexical (indexed by strong), counted."""
    if code not in memo:
        memo[code] = collections.Counter(stem(r[0]) for r in conn.execute("SELECT surface FROM verse_lexical WHERE strong=? AND deleted=0", (code,)))
    return memo[code]


def kept(conn, cid: int) -> set:
    """The pairs of the collection kept at a screen (surface_event screen_keep on one of its index rows)."""
    return {r[0] for r in conn.execute(
        "SELECT e.value_after FROM surface_event e JOIN collection_subgroup_surface i ON i.id=e.subject_id WHERE e.deleted=0 AND e.action='screen_keep' "
        "AND e.subject_kind='collection_subgroup_surface' AND i.collection_id=?", (cid,))}


def reviewed(conn, gid: int):
    """The review decision recorded on a subgroup, or None."""
    r = conn.execute("SELECT value_after, reason FROM surface_event WHERE deleted=0 AND action='subgroup_review' AND subject_kind='collection_subgroup' AND subject_id=? "
                     "ORDER BY id DESC LIMIT 1", (gid,)).fetchone()
    return {"decision": r[0], "reason": r[1]} if r else None


def makeup(conn, cfg, name: str, L=None) -> dict:
    """G1: what the subgroups of a collection hold, and the screen pairs of each (G2). Reads the collection's occurrences once (layerreading.load) and
    each code's renderings once (verse_lexical by strong)."""
    from . import layerreading as lr
    st = settings(conn)
    cut = float(st[SCREEN]["share_cut"])
    if L is None:
        L = lr.load(conn, cfg, name, pairs=False)
    whole = {r[2]: r[4] for r in L["index"] if r[3] is None and r[5] == "placed"}      # a surface's subgroup, by its whole-surface row
    live, excluded = collections.defaultdict(list), collections.Counter()
    for o in L["d"]["occurrences"]:
        if o.get("group") is not None:
            live[o["group"]].append(o)
        elif o.get("index_state") == "excluded" and whole.get(o["surface"]) is not None:
            excluded[whole[o["surface"]]] += 1
    words = {stem(o["surface"]) for v in live.values() for o in v}
    memo: dict = {}
    keep = kept(conn, L["cid"])
    codes: dict = {}
    under = collections.defaultdict(collections.Counter)
    for gid, v in live.items():
        for o in v:
            if o["strong"]:
                under[o["strong"]][gid] += 1
    for code in under:
        r = renderings(conn, code, memo)
        total = sum(r.values())
        codes[code] = {"code": code, "gloss": gloss(conn, code, int(st[SCREEN]["gloss_chars"])), "bible": total,
                       "share": round(sum(n for w, n in r.items() if w in words) / total, 4) if total else 0.0}
    groups, pairs = {}, {}
    for gid, v in live.items():
        cc = collections.Counter(o["strong"] for o in v if o["strong"])
        groups[gid] = {"id": gid, "name": L["groups"][gid]["name"], "occurrences": len(v), "verses": len({o["verse_id"] for o in v}), "codes": len(cc),
                       "excluded": excluded.get(gid, 0)}
        per = collections.defaultdict(list)
        for o in v:
            if o["strong"]:
                per[f"{o['surface']}|{o['strong']}"].append(o)
        pairs[gid] = [{"pair": p, "count": len(os_), "gloss": codes[os_[0]["strong"]]["gloss"], "share": codes[os_[0]["strong"]]["share"],
                       "bible": codes[os_[0]["strong"]]["bible"], "verses": [{"reference": o["reference"], "text": o["text"] or ""} for o in os_[: int(st[SCREEN]["verses_shown"])]]}
                      for p, os_ in sorted(per.items()) if codes[os_[0]["strong"]]["share"] < cut and p not in keep]
    shared = {code: {groups[g]["name"]: n for g, n in sorted(c.items(), key=lambda x: -x[1])} for code, c in under.items() if len(c) > 1}
    return {"cid": L["cid"], "name": L["name"], "groups": groups, "codes": codes, "under": {k: dict(v) for k, v in under.items()}, "shared": shared,
            "pairs": pairs, "L": L, "settings": st}


def surface_codes(conn, cfg, name: str) -> dict:
    """G1, for GroupPull: each surface of the collection with its codes in the collection, each with its count, short gloss and rendering share (the
    collection's words are the stems of its member surfaces). The codes are evidence of size and makeup; the surface is still placed whole (GP-02)."""
    from . import collectionevidence as ev
    from . import collectionindex as ci
    st = settings(conn)
    # the member occurrences by the one membership rule (collectionevidence.build_collection), read from verse_lexical with no verse text (#2657: the pull reads no verse);
    # each placed by its index row, (surface, code) or the surface whole, as layerreading.load places them
    cid, cname = ci._collection(conn, name)
    d = ev.build_collection(conn, ev.resolve(conn, [cname])[0], ev.read_settings(cfg)["tiers"], ev.Order(conn), lean=True, text=False)
    by = {(r[0], r[1]): r[2] for r in conn.execute(
        "SELECT t.surface, i.strong, i.state FROM collection_subgroup_surface i JOIN surface_term t ON t.id=i.term_id WHERE i.deleted=0 AND i.collection_id=?", (cid,))}
    occ = [o for o in d["occurrences"] if by.get((o["surface"], o["strong"]), by.get((o["surface"], None), "not indexed")) not in ("isolated", "not indexed")]
    words = {stem(o["surface"]) for o in occ}
    memo, info = {}, {}
    by = collections.defaultdict(collections.Counter)
    for o in occ:
        if o["strong"]:
            by[o["surface"]][o["strong"]] += 1
    out = {}
    for surface, c in by.items():
        lst = []
        for code, n in c.most_common():
            if code not in info:
                r = renderings(conn, code, memo)
                tot = sum(r.values())
                info[code] = (gloss(conn, code, int(st[SCREEN]["gloss_chars"])), round(sum(k for w, k in r.items() if w in words) / tot, 4) if tot else 0.0)
            lst.append({"code": code, "occurrences": n, "gloss": info[code][0], "rendering_share": info[code][1]})
        out[surface] = lst
    return out


def large(mk: dict, gid: int) -> bool:
    rv = mk["settings"][REVIEW]
    g = mk["groups"].get(gid) or {"occurrences": 0, "codes": 0}
    return g["occurrences"] > int(rv["max_occurrences"]) or g["codes"] > int(rv["max_codes"])


def needs_review(conn, cfg, name: str, gid: int, mk=None, screen_only: bool = False) -> str | None:
    """None when the subgroup may open S1; else why it is reviewed first (GP-05): a screen pair not yet judged, or its size over group.review.
    screen_only: the pairs alone (a subgroup whose S1 closed before the review existed is screened before its 1.1; it is no longer split)."""
    if reviewed(conn, gid):
        return None
    mk = mk or makeup(conn, cfg, name)
    g = mk["groups"].get(gid)
    if g is None:
        return None
    why = []
    if mk["pairs"].get(gid):
        why.append(f"{len(mk['pairs'][gid])} pair(s) of a surface and a code the ESV renders by a word of the collection under "
                   f"{mk['settings'][SCREEN]['share_cut']:.0%} of the time, to be kept or excluded")
    if large(mk, gid) and not screen_only:
        rv = mk["settings"][REVIEW]
        why.append(f"{g['occurrences']} occurrences and {g['codes']} codes, over {rv['max_occurrences']} occurrences or {rv['max_codes']} codes (cfg_setting group.review)")
    return "; ".join(why) or None


def shared_for_behaviours(conn, cfg, name: str, take_up: list) -> list:
    """G5: each code under more than one subgroup, with its gloss, each subgroup's surfaces and count, and the 3.1 findings of the package that rest on
    its occurrences (each `to_take_up` element names its occurrences as '<vl id> <reference> (<surface>)')."""
    mk = makeup(conn, cfg, name)
    by_vl = {o["vl_id"]: o for o in mk["L"]["d"]["occurrences"] if o.get("group") is not None}
    out = []
    for code, subs in sorted(mk["shared"].items(), key=lambda kv: -sum(kv[1].values())):
        surf = collections.defaultdict(set)
        for o in by_vl.values():
            if o["strong"] == code:
                surf[mk["L"]["groups"][o["group"]]["name"]].add(o["surface"])
        rests = []
        for x in take_up:
            vls = {int(m) for m in re.findall(r"^(\d+) ", " ".join(str(s) for s in x.get("occurrences") or []), flags=re.M)}
            vls |= {int(str(s).split(" ", 1)[0]) for s in x.get("occurrences") or [] if str(s).split(" ", 1)[0].isdigit()}
            if any(by_vl.get(v, {}).get("strong") == code for v in vls):
                rests.append(x.get("observation"))
        out.append({"code": code, "gloss": mk["codes"][code]["gloss"], "subgroups": [{"subgroup": s, "surfaces": sorted(surf[s]), "occurrences": n} for s, n in subs.items()],
                    "findings_on_it": sorted(set(r for r in rests if r is not None))})
    return out
