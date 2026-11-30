# ReadEnrichment -- desire / debauchery -- step 1.2 -- packet 106

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readenrichment-ad94aa8af3.md (rules version ad94aa8af3). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## made

2026-11-30T13:01:17Z

## unit

- ledger_id: 3145
- senses: 1
- occurrences: 3
- codes: 1
- older: 0

## prompts


## senses

- sense: 25017
  text: One sense, dissolute and wasteful living (asotia, G0810), holds in Eph 5:18, Tit 1:6 and 1Pe 4:4: in the first it names what drunkenness is, in the second a charge that could be laid against a person, in the third an excess shared by a group. The three uses differ in construction, not in meaning.
  codes: ["G0810"]
  words: ["debauchery|G0810"]
  occurrences: ["Eph 5:18", "Tit 1:6", "1Pe 4:4"]

## occurrences_in_no_sense


## codes

- G0810: {"surfaces": ["debauchery"], "sense_head": "debauchery", "meaning_range": "debauchery, dissipation, wildness; <b>dissoluteness, debauchery, wildness</b> <ref='Eph.5.18'>Eph. 5:18;</ref> <ref='Tit.1.6'>Tit. 1:6;</ref> <ref='1Pe.4.4'>1Pet. 4:4</ref>*", "lsj": "<b> ἀσωτία</b>, ἡ, <br /> <b>prodigality, wastefulness,</b> [<a href=\"javascript:void(0)\" title=\" 5th-6th c.BC: Plato Philosophus “Respublica” 560e, 4th c.BC: Aristoteles Philosophus “Ethica Nicomachea” 1107b10; τὴν ἀ. ὑγρότητα προσαγορεύουσιν 4th c.BC: Crobylus Comicus 4. \">Refs 5th c.BC+</a>]<br /><Level3><b>__2</b></Level3> <b>profligacy,</b> [<a href=\"javascript:void(0)\" title=\"NT.Eph.5.18, +others: _plural_, ἐν ἀσωτίαις καὶ κραιπάλαις 2nd c.AD: Herodianus Grammaticus 2.5.1.\">NT+2nd c.AD+</a>]", "mounce": "debauchery, dissipation, wildness", "related": ["G0811 ἀσώτως wildly", "G4982 σῴζω to save", "G4990 σωτήρ savior", "G4991 σωτηρία salvation", "G4992 σωτήριον saving"]}

## older


## measured

- package_chars: 26092
- seconds: 0.09

## How to answer (each item through the Answer command; nothing is written by hand)

- enrichment: the enrichment of one 1.1 sense, named by its sense. Fields: sense (str), kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 106 -Item enrichment -Set 'sense=...','kind=...','obs_text=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 106 -Item older -Set 'observation=...','action=...','nature=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 106 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 106
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 106
Then: Collection-Build.ps1 -Action RecordEnrichment -Packet 106

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadEnrichment",
 "collection": "desire",
 "subgroup": "debauchery",
 "ledger_id": 3145,
 "enrichments": [
  {
   "sense": 25017,
   "kind": "enrichment",
   "obs_text": "",
   "basis": "read | stated",
   "grounds": ""
  }
 ],
 "older": []
}
```
