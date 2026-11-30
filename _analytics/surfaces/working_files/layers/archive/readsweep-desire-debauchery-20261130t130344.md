# ReadSweep -- desire / debauchery -- step 2.1 -- packet 111

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readsweep-311dd5274f.md (rules version 311dd5274f). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## item

sweep

## made

2026-11-30T13:03:44Z

## older

- observation: 17075
  stage: prior-capture
  kind: statement
  text: 3.4 Flesh and passion: "the works of the flesh are evident: sexual immorality, impurity, sensuality" (Gal 5:19); "abstain from the passions of the flesh, which wage war against your soul" (1Pe 2:11); "indulged in sexual immorality and pursued unnatural desire [*other flesh*]" (Jude 7); "do not get drunk with wine, for that is debauchery, but be filled with the Spirit" (Eph 5:18) [D3] — filled with wine vs filled with the Spirit; [lexical] Flesh = genitals in Eze 16:26 ("lustful [*great of flesh*] neighbors") and Eze 23:20.; Ezekiel: "defiled her with their whoring lust … she turned from them in disgust [*her nephesh*]" (Eze 23:17–18). The soul turns away in revulsion from what it lusted after.
  verses: ["1Pet.2.11", "Eph.5.18", "Ezek.16.26", "Ezek.23.17", "Ezek.23.18", "Gal.5.19", "Jude.1.7"]
  nodes_here: 1
  nodes_elsewhere: 19
  collections: ["adultery", "desire", "righteous", "unclean"]

## measured

- package_chars: 21764
- seconds: 0.02

## How to answer (each item through the Answer command; nothing is written by hand)

- older: one older observation judged by its content: keep (with nature), delete_neither, or defer (with collection, nature, finding). Fields: observation (int), action (str), nature (str), reason (text), collection (str), finding (text).
  Collection-Build.ps1 -Action Answer -Packet 111 -Item older -Set 'observation=...','action=...','nature=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 111 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 111
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 111
Then: Collection-Build.ps1 -Action RecordSweep -Packet 111

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadSweep",
 "collection": "desire",
 "subgroup": "debauchery",
 "older": [
  {
   "observation": 17075,
   "action": "keep | delete_neither | defer",
   "nature": "evidence | inner_being",
   "reason": ""
  }
 ]
}
```
