# ReadStructure -- desire / eager; eagerness -- step 2.1 -- packet 213

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readstructure-69cebc58af.md (rules version 69cebc58af). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## item

direction

## made

2026-12-01T15:52:17Z

## batch

- rows: 1
- rows_left_after_this: 17

## senses

- sense: 25839
  text: Eager expectation: an expectant waiting directed at a hoped-for outcome, held by Paul in Phili 1:20 and by the creation in Rom 8:19, both on G0603 (apokaradokia, eager expectation).
  verses: ["Phil.1.20", "Rom.8.19"]
- sense: 25840
  text: Readiness of mind: a willing promptness toward receiving or doing something, the Bereans receiving the word in Act 17:11 (G4288 prothumia, eagerness) and Paul ready to preach in Rome in Rom 1:15 (G4289 prothumos, eager).
  verses: ["Acts.17.11", "Rom.1.15"]
- sense: 25841
  text: Earnest effort toward a set task: diligent application to something to be done, Paul remembering the poor in Gal 2:10 and the believers keeping unity in Eph 4:3 (G4704 spoudazo, be eager), and the writer applied to writing in Jude 3 (G4710 spoude, diligence).
  verses: ["Gal.2.10", "Eph.4.3", "Jude.1.3"]
- sense: 25842
  text: Devoted pursuit named in persons: the Corinthians called aspirants or devotees of what they pursue, the manifestations of the Spirit, in 1Cor 14:12 (G2207 zelotes, zealot).
  verses: ["1Cor.14.12"]
- sense: 25843
  text: Longing turned to predatory appetite: the yearning of a lion to tear its prey, an image for the enemy of the psalmist in Psa 17:12 (H3700 kasaph, to long).
  verses: ["Ps.17.12"]

## rows

- ledger_id: 3867
  item: direction
  subject: 
  asks: Does the direction of travel the text states (from whom to whom, by the grammar) change across the verses of the subgroup? One finding for each distinct direction; it holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Rom 8:19", "Phili 1:20"]
  occurrences:
    - {"occurrence": 1479125, "reference": "Rom 8:19", "surface": "eager longing", "strong": "G0603", "as": "member", "position": 3}
    - {"occurrence": 1494018, "reference": "Phili 1:20", "surface": "eager expectation", "strong": "G0603", "as": "member", "position": 2}
    - {"occurrence": 1479128, "reference": "Rom 8:19", "surface": "god", "strong": "G2316", "as": "partner", "position": 6, "side": "after", "distance": 3}
    - {"occurrence": 1494032, "reference": "Phili 1:20", "surface": "christ", "strong": "G5547", "as": "partner", "position": 15, "side": "after", "distance": 13}
  older: []

## measured

- package_chars: 32164
- seconds: 0.01

## verses already served in this session (their text is in the packet named)

- packet 211: Phili 1:20
- packet 212: Rom 8:19

## How to answer (each item through the Answer command; nothing is written by hand)

- row: the disposition of one row: observed (with its findings), or none with its reason where the row allows none. Fields: ledger_id (int), disposition (str), reason (text).
  Collection-Build.ps1 -Action Answer -Packet 213 -Item row -Set 'ledger_id=...','disposition=...','reason=...'
- finding: one finding of a row that is observed. Fields: kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 213 -Item finding -Parent <ledger_id> -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 213 -Item older -Parent <ledger_id> -Set 'observation=...','action=...','nature=...'
- data_flag: a data error seen in the row's occurrences (RG-16): what is wrong in the stored data, in words, naming its verse, with the occurrences it is seen on; not a reading of the word, so those occurrences are still read in the row (LR-02). Fields: obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 213 -Item data_flag -Parent <ledger_id> -Set 'obs_text=...','basis=...','grounds=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 213 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 213
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 213
Then: Collection-Build.ps1 -Action RecordStructure -Packet 213

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadStructure",
 "collection": "desire",
 "subgroup": "eager; eagerness",
 "rows": [
  {
   "ledger_id": 3867,
   "item": "direction",
   "subject": "",
   "disposition": "observed | none",
   "findings": [
    {
     "kind": "relation",
     "obs_text": "",
     "basis": "read | stated",
     "grounds": "",
     "occurrences": []
    }
   ],
   "reason": "",
   "older": [],
   "data_flags": [
    {
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ]
  }
 ]
}
```
