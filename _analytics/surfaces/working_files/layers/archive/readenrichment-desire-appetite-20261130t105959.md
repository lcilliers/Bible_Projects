# ReadEnrichment -- desire / appetite -- step 1.2 -- packet 77

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readenrichment-ad94aa8af3.md (rules version ad94aa8af3). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## made

2026-11-30T10:59:59Z

## unit

- ledger_id: 3038
- senses: 3
- occurrences: 12
- codes: 2
- older: 0

## prompts


## senses

- sense: 24821
  text: Bodily appetite for food and drink: the hunger of a living being that wants, is filled or left unfilled, drives labour, or turns away from food in sickness, held in Job 38:39, Deu 14:26, Pro 6:30, Pro 13:25, Ecc 6:7, Pro 16:26, Job 6:7 and Job 33:20, for lions and for people.
  codes: ["H2416C", "H5315L"]
  words: ["appetite|H2416C", "appetite|H5315L"]
  occurrences: ["Ecc 6:7", "Deu 14:26", "Job 6:7", "Job 33:20", "Pro 6:30", "Pro 13:25", "Pro 16:26", "Job 38:39"]
- sense: 24822
  text: Appetite as a craving past need: a person given to it at a ruler table in Pro 23:2, a roving want set against what the eyes have in Ecc 6:9, and the unfilled greed for gain of the shepherds pictured as dogs in Isa 56:11.
  codes: ["H5315L"]
  words: ["appetite|H5315L"]
  occurrences: ["Pro 23:2", "Ecc 6:9", "Isa 56:11"]
- sense: 24823
  text: Appetite given by figure to Sheol in Isa 5:14: the grave pictured as widening its throat and mouth to take in the nobles and crowds of Jerusalem, a use of the word for a place and not a living being.
  codes: ["H5315L"]
  words: ["appetite|H5315L"]
  occurrences: ["Isa 5:14"]

## occurrences_in_no_sense


## codes

- H2416C: {"surfaces": ["appetite"], "sense_head": "living thing", "meaning_range": "1) living thing, animal; 1a) animal; 1b) life; 1c) appetite; 1d) revival, renewal; Aramaic equivalent: <i>che.va</i> (חֵיוָא \"beast\" H2423)", "lsj": "", "mounce": "", "related": ["H2416A חַי alive", "H2416B חַי kinsfolk", "H2416D חַיָּה community", "H2416E חַיִּים life", "H2419 חִיאֵל Hiel", "H2421 חָיָה to live", "H2422 חָיֶה vigorous", "H2423 חֵיוָא beast", "H2424 חַיּוּת living", "H2425 חָיַי to live", "H3171G יְחִיאֵל Jehiel", "H3171H יְחִיאֵל Jehiel"]}
- H5315L: {"surfaces": ["appetite"], "sense_head": "soul: appetite", "meaning_range": "1) soul, self, life, creature, person, appetite, mind, living being, desire, emotion, passion; 1a) that which breathes, the breathing substance or being, soul, the inner being of man; 1b) living being; 1c) living being (with life in the blood); 1d) the man himself, self, person or individual; 1e) seat of the appetites; 1f) seat of emotions and passions; 1g) activity of mind; 1g1) uncertain; 1h) activity of the will; 1h1) uncertain; 1i) activity of the character; 1i1) uncertain", "lsj": "", "mounce": "", "related": ["H5305 נָפִישׁ Naphish", "H5314 נָפַשׁ be refreshed", "H5315G נֶ֫פֶשׁ soul", "H5315H נֶ֫פֶשׁ soul: life", "H5315I נֶ֫פֶשׁ soul: myself", "H5315J נֶ֫פֶשׁ soul: person", "H5315K נֶ֫פֶשׁ soul: animal", "H5315M נֶ֫פֶשׁ soul: dead", "H5315N נֶ֫פֶשׁ soul: neck", "H5317 נֹ֫פֶת honey", "H5320 נַפְתֻּחִים Naphtuhim"]}

## older


## measured

- package_chars: 27528
- seconds: 0.06

## How to answer (each item through the Answer command; nothing is written by hand)

- enrichment: the enrichment of one 1.1 sense, named by its sense. Fields: sense (str), kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 77 -Item enrichment -Set 'sense=...','kind=...','obs_text=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 77 -Item older -Set 'observation=...','action=...','nature=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 77 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 77
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 77
Then: Collection-Build.ps1 -Action RecordEnrichment -Packet 77

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadEnrichment",
 "collection": "desire",
 "subgroup": "appetite",
 "ledger_id": 3038,
 "enrichments": [
  {
   "sense": 24821,
   "kind": "enrichment",
   "obs_text": "",
   "basis": "read | stated",
   "grounds": ""
  },
  {
   "sense": 24822,
   "kind": "enrichment",
   "obs_text": "",
   "basis": "read | stated",
   "grounds": ""
  },
  {
   "sense": 24823,
   "kind": "enrichment",
   "obs_text": "",
   "basis": "read | stated",
   "grounds": ""
  }
 ],
 "older": []
}
```
