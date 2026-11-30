# ReadEnrichment -- desire / desirable -- step 1.2 -- packet 123

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readenrichment-ad94aa8af3.md (rules version ad94aa8af3). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## made

2026-11-30T16:32:52Z

## unit

- ledger_id: 3183
- senses: 2
- occurrences: 5
- codes: 3
- older: 0

## prompts


## senses

- sense: 25051
  text: A person seen as a delight to be desired: chemed and machmad name men or a man as the desirable thing itself, by outward appearance in Eze 23:6, Eze 23:12 and Eze 23:23 (foreign officers and horsemen), and by the whole person described feature by feature in Song 5:16 (the beloved). In these verses the desirable one is a person, and the word stands as a noun of quality or as a predicate of that person.
  codes: ["H2531", "H4261"]
  words: ["desirable|H2531", "desirable|H4261"]
  occurrences: ["Eze 23:23", "Eze 23:6", "Eze 23:12", "Song 5:16"]
- sense: 25052
  text: What a people holds desirable or longs for: chemdah in 1Sa 9:20 is the desire of Israel, set by Samuel against the lost donkeys Saul was seeking, and pointed at Saul and his father house. Here the desirable thing belongs to a nation, as its valued possessions or as the object of its longing, and it is not a person seen for appearance.
  codes: ["H2532A"]
  words: ["desirable|H2532A"]
  occurrences: ["1Sa 9:20"]

## occurrences_in_no_sense


## codes

- H2531: {"surfaces": ["desirable"], "sense_head": "delight", "meaning_range": "desire, delight, beauty, desirable, pleasant", "lsj": "", "mounce": "", "related": ["H2530A חָמַד to desire", "H2530B חֲמוּדָה precious thing", "H2532A חֶמְדָּה desire", "H2532B חֲמוּדָה desirable thing", "H2533 חֶמְדָּן Hemdan", "H4261 מַחְמָד desire", "H4262 מַחְמֹד desirable"]}
- H2532A: {"surfaces": ["desirable"], "sense_head": "desire", "meaning_range": "desire, that which is desirable", "lsj": "", "mounce": "", "related": ["H2530A חָמַד to desire", "H2530B חֲמוּדָה precious thing", "H2531 חֶ֫מֶד delight", "H2532B חֲמוּדָה desirable thing", "H2533 חֶמְדָּן Hemdan", "H4261 מַחְמָד desire", "H4262 מַחְמֹד desirable"]}
- H4261: {"surfaces": ["desirable"], "sense_head": "desire", "meaning_range": "desire, desirable thing, pleasant thing", "lsj": "", "mounce": "", "related": ["H2530A חָמַד to desire", "H2530B חֲמוּדָה precious thing", "H2531 חֶ֫מֶד delight", "H2532A חֶמְדָּה desire", "H2532B חֲמוּדָה desirable thing", "H2533 חֶמְדָּן Hemdan", "H4262 מַחְמֹד desirable"]}

## older


## measured

- package_chars: 26892
- seconds: 0.06

## How to answer (each item through the Answer command; nothing is written by hand)

- enrichment: the enrichment of one 1.1 sense, named by its sense. Fields: sense (str), kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 123 -Item enrichment -Set 'sense=...','kind=...','obs_text=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 123 -Item older -Set 'observation=...','action=...','nature=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 123 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 123
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 123
Then: Collection-Build.ps1 -Action RecordEnrichment -Packet 123

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadEnrichment",
 "collection": "desire",
 "subgroup": "desirable",
 "ledger_id": 3183,
 "enrichments": [
  {
   "sense": 25051,
   "kind": "enrichment",
   "obs_text": "",
   "basis": "read | stated",
   "grounds": ""
  },
  {
   "sense": 25052,
   "kind": "enrichment",
   "obs_text": "",
   "basis": "read | stated",
   "grounds": ""
  }
 ],
 "older": []
}
```
