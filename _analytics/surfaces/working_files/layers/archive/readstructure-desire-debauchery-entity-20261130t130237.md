# ReadStructure -- desire / debauchery -- step 2.1 -- packet 108

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readstructure-efa4cab520.md (rules version efa4cab520). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## item

entity

## made

2026-11-30T13:02:37Z

## batch

- rows: 1
- rows_left_after_this: 5

## senses

- sense: 25017
  text: One sense, dissolute and wasteful living (asotia, G0810), holds in Eph 5:18, Tit 1:6 and 1Pe 4:4: in the first it names what drunkenness is, in the second a charge that could be laid against a person, in the third an excess shared by a group. The three uses differ in construction, not in meaning.
  verses: ["Eph.5.18", "Titus.1.6", "1Pet.4.4"]

## rows

- ledger_id: 3153
  item: entity
  subject: 
  asks: Which entities (divine, human, other) are named or referred to, by name or pronoun, in the verses of the subgroup, and how does the text refer to them? One finding for each distinct thing shown; it holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Tit 1:6"]
  occurrences:
    - {"occurrence": 1501327, "reference": "Tit 1:6", "surface": "debauchery", "strong": "G0810", "as": "member", "position": 13}
    - {"occurrence": 1501320, "reference": "Tit 1:6", "surface": "wife", "strong": "G1135H", "as": "partner", "position": 6, "side": "before", "distance": 7}
  older: []
  the verses, with their stored structure:
    - Tit 1:6: if anyone is above reproach, the husband of one wife, and his children are believers and not open to the charge of debauchery or insubordination.
       0 if G1487G COND
       1 anyone G5100 I-NSM
       2 is G1510 V-PAI-3S
       3 above reproach G0410 A-NSM | qualifier candidate; qualifier morph: adjective
       4 husband G0435H N-NSM
       5 one G1520 A-GSF | qualifier candidate; qualifier morph: adjective
       6 wife G1135H N-GSF | entity (human); party human
       7 his G2192 V-PAP-NSM
       8 children G5043 N-APN
       9 believers G4103 A-APN | qualifier candidate; qualifier morph: adjective
       10 not G3361 PRT-N | negator; qualifier negator; negator
       11 open G1722 PREP | word of another collection; collections open
       12 charge G2724 N-DSF | word of another collection; collections command
      *13 debauchery G0810 N-GSF | member of this collection
       14 or G2228 CONJ | connective
       15 insubordination G0506 A-APN | qualifier candidate; qualifier morph: adjective

## measured

- package_chars: 28608
- seconds: 0.01

## How to answer (each item through the Answer command; nothing is written by hand)

- row: the disposition of one row: observed (with its findings), or none with its reason where the row allows none. Fields: ledger_id (int), disposition (str), reason (text).
  Collection-Build.ps1 -Action Answer -Packet 108 -Item row -Set 'ledger_id=...','disposition=...','reason=...'
- finding: one finding of a row that is observed. Fields: kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 108 -Item finding -Parent <ledger_id> -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 108 -Item older -Parent <ledger_id> -Set 'observation=...','action=...','nature=...'
- data_flag: a data error seen in the row's occurrences (RG-16): what is wrong in the stored data, in words, naming its verse, with the occurrences it is seen on; not a reading of the word, so those occurrences are still read in the row (LR-02). Fields: obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 108 -Item data_flag -Parent <ledger_id> -Set 'obs_text=...','basis=...','grounds=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 108 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 108
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 108
Then: Collection-Build.ps1 -Action RecordStructure -Packet 108

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadStructure",
 "collection": "desire",
 "subgroup": "debauchery",
 "rows": [
  {
   "ledger_id": 3153,
   "item": "entity",
   "subject": "",
   "disposition": "observed | none",
   "findings": [
    {
     "kind": "pairing",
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
