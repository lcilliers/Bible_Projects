# ReadStructure -- desire / defiling passion -- step 2.1 -- packet 117

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readstructure-efa4cab520.md (rules version efa4cab520). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## item

qualifier

## made

2026-11-30T16:23:47Z

## batch

- rows: 1
- rows_left_after_this: 6

## senses

- sense: 25036
  text: Defilement as the character of a lust: in 2Pe 2:10 the subgroup holds one sense, miasmos ("defilement") naming the pollution that qualifies the craving it stands with, rendered in the ESV as "defiling passion".
  verses: ["2Pet.2.10"]

## rows

- ledger_id: 3169
  item: qualifier
  subject: 
  asks: Which qualifiers (negators and the words they reach, adjectives, adverbs, prepositional qualifiers) stand with the subgroup's surfaces, and what does each give by the grammar? Adjacency is not scope: state the word the negator or qualifier reaches. One finding for each distinct thing shown; it holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["2Pe 2:10"]
  occurrences:
    - {"occurrence": 1509185, "reference": "2Pe 2:10", "surface": "defiling passion", "strong": "G3394", "as": "member", "position": 5}
    - {"occurrence": 1509180, "reference": "2Pe 2:10", "surface": "especially", "strong": "G3122", "as": "partner", "position": 1, "side": "before", "distance": 4}
    - {"occurrence": 1509190, "reference": "2Pe 2:10", "surface": "willful", "strong": "G0829", "as": "partner", "position": 10, "side": "after", "distance": 5}
    - {"occurrence": 1509191, "reference": "2Pe 2:10", "surface": "not", "strong": "G3756", "as": "partner", "position": 11, "side": "after", "distance": 6}
  older:
    - {"observation": 15163, "stage": "prior-capture", "kind": "statement", "nature": null, "text": "Not trembling. \"Bold and willful, they do not tremble as they blaspheme the glorious ones, whereas angels, though greater in might and power, do not pronounce a blasphemous judgment against them before the Lord\" (2Pe 2:10–11). People without might speak where angels with more might hold back. This is held for 13.2.", "verses": ["2Pet.2.10", "2Pet.2.11"]}
    - {"observation": 17161, "stage": "prior-capture", "kind": "statement", "nature": null, "text": "Flesh rejecting authority: \"defile the flesh, reject authority\" (Jude 8); \"the lust of defiling passion … despise authority\" (2Pe 2:10).", "verses": ["Jude.1.8", "2Pet.2.10"]}
  the verses, with their stored structure:
    - 2Pe 2:10: and especially those who indulge in the lust of defiling passion and despise authority. Bold and willful, they do not tremble as they blaspheme the glorious ones,
       0 and G1161 CONJ | connective
       1 especially G3122 ADV | qualifier candidate; qualifier morph: adverb
       2 indulge G4198 V-PNP-APM
       3 in G3694 PREP
       4 lust G1939 N-DSF | member of this collection
       4 lust G4561 N-GSF | member of this collection
      *5 defiling passion G3394 N-GSM | member of this collection
       6 and G2532 CONJ | connective
       7 despise G2706 V-PAP-APM | word of another collection; collections scoff
       8 authority G2963 N-GSF | word of another collection; collections chief
       9 bold G5113 N-NPM | word of another collection; collections bold
       10 willful G0829 A-NPM | word of another collection; qualifier morph: adjective; collections willful
       11 not G3756 PRT-N | negator; qualifier negator; negator
       12 tremble G5141 V-PAI-3P | word of another collection; collections fear
       13 blaspheme G0987 V-PAP-NPM | word of another collection; collections blaspheme
       14 glorious ones G1391 N-APF

## measured

- package_chars: 30040
- seconds: 0.07

## How to answer (each item through the Answer command; nothing is written by hand)

- row: the disposition of one row: observed (with its findings), or none with its reason where the row allows none. Fields: ledger_id (int), disposition (str), reason (text).
  Collection-Build.ps1 -Action Answer -Packet 117 -Item row -Set 'ledger_id=...','disposition=...','reason=...'
- finding: one finding of a row that is observed. Fields: kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 117 -Item finding -Parent <ledger_id> -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 117 -Item older -Parent <ledger_id> -Set 'observation=...','action=...','nature=...'
- data_flag: a data error seen in the row's occurrences (RG-16): what is wrong in the stored data, in words, naming its verse, with the occurrences it is seen on; not a reading of the word, so those occurrences are still read in the row (LR-02). Fields: obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 117 -Item data_flag -Parent <ledger_id> -Set 'obs_text=...','basis=...','grounds=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 117 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 117
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 117
Then: Collection-Build.ps1 -Action RecordStructure -Packet 117

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadStructure",
 "collection": "desire",
 "subgroup": "defiling passion",
 "rows": [
  {
   "ledger_id": 3169,
   "item": "qualifier",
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
   "older": [
    {
     "observation": 15163,
     "action": "keep | restate | merge | consume | delete_neither | defer | carry",
     "reason": ""
    },
    {
     "observation": 17161,
     "action": "keep | restate | merge | consume | delete_neither | defer | carry",
     "reason": ""
    }
   ],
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
