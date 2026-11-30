# ReadSenses -- desire / defiling passion -- step 1.1 -- packet 115

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readsenses-ba62af4011.md (rules version ba62af4011). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## made

2026-11-30T16:23:05Z

## unit

- ledger_id: 3159
- occurrences: 1
- readings: 1
- codes: 1
- older: 0

## prompts


## readings

- observation: 25035
  words: ["defiling passion|G3394"]
  kind: term
  text: In 2Pe 2:10 miasmos ("defilement") is a noun in the genitive qualifying "lust" (epithumia): the craving is defined by defilement, as what it pursues or what marks it. The ESV renders the noun as "defiling passion", turning it into an adjective and supplying "passion"; the Greek noun names the defilement, and the desire itself is carried by "lust".
  basis: read
  grounds: the lust of defiling passion; who indulge in the lust
  occurrences:
    - {"occurrence": 1509185, "reference": "2Pe 2:10"}

## occurrences_in_no_reading


## codes

- G3394: {"surfaces": ["defiling passion"], "sense_head": "defilement", "meaning_range": "corruption, pollution, defilement; <b>pollution, corruption, defiling,</b> <ref='2Pe.2.10'>2Pet. 2:10</ref>*"}

## older


## measured

- package_chars: 26173
- seconds: 0.07

## How to answer (each item through the Answer command; nothing is written by hand)

- sense: one sense of the subgroup, with the B1 observations it carries. Fields: kind (str), obs_text (text), basis (str), grounds (text), carries (ints), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 115 -Item sense -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 115 -Item older -Set 'observation=...','action=...','nature=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 115 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 115
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 115
Then: Collection-Build.ps1 -Action RecordSenses -Packet 115

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadSenses",
 "collection": "desire",
 "subgroup": "defiling passion",
 "ledger_id": 3159,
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
