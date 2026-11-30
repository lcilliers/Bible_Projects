# ReadEnrichment -- desire / defiling passion -- step 1.2 -- packet 116

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readenrichment-ad94aa8af3.md (rules version ad94aa8af3). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## made

2026-11-30T16:23:20Z

## unit

- ledger_id: 3160
- senses: 1
- occurrences: 1
- codes: 1
- older: 0

## prompts


## senses

- sense: 25036
  text: Defilement as the character of a lust: in 2Pe 2:10 the subgroup holds one sense, miasmos ("defilement") naming the pollution that qualifies the craving it stands with, rendered in the ESV as "defiling passion".
  codes: ["G3394"]
  words: ["defiling passion|G3394"]
  occurrences: ["2Pe 2:10"]

## occurrences_in_no_sense


## codes

- G3394: {"surfaces": ["defiling passion"], "sense_head": "defilement", "meaning_range": "corruption, pollution, defilement; <b>pollution, corruption, defiling,</b> <ref='2Pe.2.10'>2Pet. 2:10</ref>*", "lsj": "<b> μι-ασμός</b>, ὁ, <br /> ={μίανσις}, [<a href=\"javascript:void(0)\" title=\" LXX.Wis.14.26, NT.2Pet.2.10, 1st-2nd c.AD: Plutarchus Biographus et Philosophus 2.393c, 3rd c.AD: Porphyrius Tyrius Philosophus “de Abstinentia - Porphyrii Opuscula” 4.20 (_plural_), 4th c.AD: Iamblichus Philosophus “de Mysteriis” 3.31 (_plural_). \">LXX+NT+1st c.AD+</a>]<br /><Level3><b>__2</b></Level3> <b>scandal, crime</b>, [<a href=\"javascript:void(0)\" title=\" 2nd c.AD: Galenus Medicus “περὶ ψυχῆς παθῶν κτλ. - Galeni Scripta Minora” 4 (_plural_). \">Refs 2nd c.AD+</a>]", "mounce": "corruption, pollution, defilement", "related": ["G3392 μιαίνω to stain"]}

## older


## measured

- package_chars: 25903
- seconds: 0.07

## How to answer (each item through the Answer command; nothing is written by hand)

- enrichment: the enrichment of one 1.1 sense, named by its sense. Fields: sense (str), kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 116 -Item enrichment -Set 'sense=...','kind=...','obs_text=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 116 -Item older -Set 'observation=...','action=...','nature=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 116 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 116
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 116
Then: Collection-Build.ps1 -Action RecordEnrichment -Packet 116

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadEnrichment",
 "collection": "desire",
 "subgroup": "defiling passion",
 "ledger_id": 3160,
 "enrichments": [
  {
   "sense": 25036,
   "kind": "enrichment",
   "obs_text": "",
   "basis": "read | stated",
   "grounds": ""
  }
 ],
 "older": []
}
```
