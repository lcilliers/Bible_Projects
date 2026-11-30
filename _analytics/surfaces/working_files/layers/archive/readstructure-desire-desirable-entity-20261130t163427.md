# ReadStructure -- desire / desirable -- step 2.1 -- packet 126

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readstructure-efa4cab520.md (rules version efa4cab520). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## item

entity

## made

2026-11-30T16:34:27Z

## batch

- rows: 1
- rows_left_after_this: 5

## senses

- sense: 25051
  text: A person seen as a delight to be desired: chemed and machmad name men or a man as the desirable thing itself, by outward appearance in Eze 23:6, Eze 23:12 and Eze 23:23 (foreign officers and horsemen), and by the whole person described feature by feature in Song 5:16 (the beloved). In these verses the desirable one is a person, and the word stands as a noun of quality or as a predicate of that person.
  verses: ["Ezek.23.23", "Ezek.23.6", "Ezek.23.12", "Song.5.16"]
- sense: 25052
  text: What a people holds desirable or longs for: chemdah in 1Sa 9:20 is the desire of Israel, set by Samuel against the lost donkeys Saul was seeking, and pointed at Saul and his father house. Here the desirable thing belongs to a nation, as its valued possessions or as the object of its longing, and it is not a person seen for appearance.
  verses: ["1Sam.9.20"]

## rows

- ledger_id: 3191
  item: entity
  subject: 
  asks: Which entities (divine, human, other) are named or referred to, by name or pronoun, in the verses of the subgroup, and how does the text refer to them? One finding for each distinct thing shown; it holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Song 5:16"]
  occurrences:
    - {"occurrence": 1289904, "reference": "Song 5:16", "surface": "desirable", "strong": "H4261", "as": "member", "position": 3}
    - {"occurrence": 1289911, "reference": "Song 5:16", "surface": "friend", "strong": "H7453", "as": "partner", "position": 7, "side": "after", "distance": 4}
  older: []
  the verses, with their stored structure:
    - Song 5:16: His mouth is most sweet, and he is altogether desirable. This is my beloved and this is my friend, O daughters of Jerusalem.
       0 mouth H2441 HNcmsc
       1 most sweet H4477 HNcmpa
       1 his H9023 HSp3ms
       2 altogether H3605 HNcmsc
       2 and H9002 HC | connective
      *3 desirable H4261 HNcmpa | member of this collection
       3 his H9023 HSp3ms
       4 this H2088 HTm
       5 beloved H1730G HNcmsc | word of another collection; collections love
       6 this H2088 HTm
       6 and H9002 HC | connective
       6 my H9020 HSp1bs
       7 friend H7453 HNcmsc | entity (human); party human
       8 daughters H1323G HNcfpc
       8 my H9020 HSp1bs
       9 jerusalem H3389 HNpl

## measured

- package_chars: 28811
- seconds: 0.01

## How to answer (each item through the Answer command; nothing is written by hand)

- row: the disposition of one row: observed (with its findings), or none with its reason where the row allows none. Fields: ledger_id (int), disposition (str), reason (text).
  Collection-Build.ps1 -Action Answer -Packet 126 -Item row -Set 'ledger_id=...','disposition=...','reason=...'
- finding: one finding of a row that is observed. Fields: kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 126 -Item finding -Parent <ledger_id> -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 126 -Item older -Parent <ledger_id> -Set 'observation=...','action=...','nature=...'
- data_flag: a data error seen in the row's occurrences (RG-16): what is wrong in the stored data, in words, naming its verse, with the occurrences it is seen on; not a reading of the word, so those occurrences are still read in the row (LR-02). Fields: obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 126 -Item data_flag -Parent <ledger_id> -Set 'obs_text=...','basis=...','grounds=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 126 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 126
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 126
Then: Collection-Build.ps1 -Action RecordStructure -Packet 126

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadStructure",
 "collection": "desire",
 "subgroup": "desirable",
 "rows": [
  {
   "ledger_id": 3191,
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
