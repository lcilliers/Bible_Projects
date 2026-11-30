# ReadSenses -- desire / debauchery -- step 1.1 -- packet 105

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readsenses-ba62af4011.md (rules version ba62af4011). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## made

2026-11-30T13:00:55Z

## unit

- ledger_id: 3144
- occurrences: 3
- readings: 3
- codes: 1
- older: 0

## prompts


## readings

- observation: 25014
  words: ["debauchery|G0810"]
  kind: term
  text: In Eph 5:18 the noun (N-NSF) is the predicate of a relative clause: getting drunk with wine is itself named asotia, and it is set against being filled with the Spirit. I read the literal sense beside the ESV rendering: the a-privative with the root of sozo (to save) gives unsaving, wasteful excess, which the English debauchery can narrow to sexual vice.
  basis: stated
  grounds: for that is debauchery names the drinking itself, and but be filled with the Spirit is its contrast
  occurrences:
    - {"occurrence": 1492774, "reference": "Eph 5:18"}
- observation: 25015
  words: ["debauchery|G0810"]
  kind: term
  text: In Tit 1:6 the genitive noun (N-GSF) gives the content of a charge that could be brought against an elder candidate's children, paired with insubordination: here asotia is conduct seen by others and open to accusation, a standing name for wasteful, unrestrained living.
  basis: stated
  grounds: the charge of debauchery, joined by or insubordination, said of his children
  occurrences:
    - {"occurrence": 1501327, "reference": "Tit 1:6"}
- observation: 25016
  words: ["debauchery|G0810"]
  kind: term
  text: In 1Pe 4:4 the genitive noun (N-GSF) qualifies flood: asotia is the content of an overflowing excess that others share and that the readers do not join, so here the word names a common way of life seen in its abundance, and refusing it draws surprise and abuse.
  basis: stated
  grounds: join them in the same flood of debauchery, and they malign you
  occurrences:
    - {"occurrence": 1508398, "reference": "1Pe 4:4"}

## occurrences_in_no_reading


## codes

- G0810: {"surfaces": ["debauchery"], "sense_head": "debauchery", "meaning_range": "debauchery, dissipation, wildness; <b>dissoluteness, debauchery, wildness</b> <ref='Eph.5.18'>Eph. 5:18;</ref> <ref='Tit.1.6'>Tit. 1:6;</ref> <ref='1Pe.4.4'>1Pet. 4:4</ref>*"}

## older


## measured

- package_chars: 27292
- seconds: 0.11

## How to answer (each item through the Answer command; nothing is written by hand)

- sense: one sense of the subgroup, with the B1 observations it carries. Fields: kind (str), obs_text (text), basis (str), grounds (text), carries (ints), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 105 -Item sense -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 105 -Item older -Set 'observation=...','action=...','nature=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 105 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 105
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 105
Then: Collection-Build.ps1 -Action RecordSenses -Packet 105

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadSenses",
 "collection": "desire",
 "subgroup": "debauchery",
 "ledger_id": 3144,
 "senses": [
  {
   "kind": "group",
   "obs_text": "",
   "basis": "read | stated",
   "grounds": "",
   "carries": [],
   "occurrences": []
  }
 ],
 "older": []
}
```
