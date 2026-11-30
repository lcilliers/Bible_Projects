# ReadStructure -- desire / ambition -- step 2.1 -- packet 69

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readstructure-efa4cab520.md (rules version efa4cab520). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## item

qualifier

## made

2026-11-30T10:49:53Z

## batch

- rows: 1
- rows_left_after_this: 4

## senses

- sense: 24797
  text: Ambition, a settled aim pursued with effort: the subgroup holds one sense, the aspiring of philotimeomai (to aspire) set on a named goal, in Rom 15:20 the goal of preaching the gospel where it has not yet been heard. The sense is the striving toward that goal by the one who sets it, not a desire for standing or honour, which the root carries in its range but the verse does not take up.
  verses: ["Rom.15.20"]

## rows

- ledger_id: 3007
  item: qualifier
  subject: 
  asks: Which qualifiers (negators and the words they reach, adjectives, adverbs, prepositional qualifiers) stand with the subgroup's surfaces, and what does each give by the grammar? Adjacency is not scope: state the word the negator or qualifier reaches. One finding for each distinct thing shown; it holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Rom 15:20"]
  occurrences:
    - {"occurrence": 1474546, "reference": "Rom 15:20", "surface": "ambition", "strong": "G5389", "as": "member", "position": 2}
    - {"occurrence": 1474545, "reference": "Rom 15:20", "surface": "thus", "strong": "G3779", "as": "partner", "position": 1, "side": "before", "distance": 1}
    - {"occurrence": 1474548, "reference": "Rom 15:20", "surface": "not", "strong": "G3756", "as": "partner", "position": 4, "side": "after", "distance": 2}
    - {"occurrence": 1474555, "reference": "Rom 15:20", "surface": "someone else’s", "strong": "G0245", "as": "partner", "position": 11, "side": "after", "distance": 9}
  older:
    - {"observation": 17480, "stage": "prior-capture", "kind": "statement", "nature": null, "text": "15. Aims (10.7 *Setting the heart*): *\"I make it my ambition to preach the gospel, not where Christ has already been named\"* (Rom 15:20); *\"whether we are at home or away, we make it our aim to please him. For we must all appear before the judgment seat of Christ\"* (2Co 5:9–10); *\"aspire to live quietly, and to mind your own affairs, and to work with your hands\"* (1Th 4:11); *\"If anyone aspires to the office of overseer, he desires a noble task\"* (1Ti 3:1); The word (*philotimeomai*) is the one used for ambition. I read what it is aimed at in these verses as unexpected: going where no one has gone, pleasing him wherever one is, and quietness.", "verses": ["Rom.15.20", "1Thess.4.11", "1Tim.3.1"]}
  the verses, with their stored structure:
    - Rom 15:20: and thus I make it my ambition to preach the gospel, not where Christ has already been named, lest I build on someone else’s foundation,
       0 and G1161 CONJ | connective
       1 thus G3779 ADV | qualifier candidate; qualifier morph: adverb
      *2 ambition G5389 V-PNP-ASM | member of this collection
       3 preach the gospel G2097 V-PMN | word of another collection; collections preach
       4 not G3756 PRT-N | negator; qualifier negator; negator
       5 where G3699 CONJ | connective
       6 christ G5547 N-NSM-T | entity (divine); party divine
       7 named G3687 V-API-3S
       8 lest G3363 CONJ | connective
       9 build G3618 V-PAS-1S | word of another collection; collections build
       10 on G1909 PREP
       11 someone else’s G0245 A-ASM | qualifier candidate; qualifier morph: adjective
       12 foundation G2310 N-ASM

## measured

- package_chars: 29862
- seconds: 0.06

## How to answer (each item through the Answer command; nothing is written by hand)

- row: the disposition of one row: observed (with its findings), or none with its reason where the row allows none. Fields: ledger_id (int), disposition (str), reason (text).
  Collection-Build.ps1 -Action Answer -Packet 69 -Item row -Set 'ledger_id=...','disposition=...','reason=...'
- finding: one finding of a row that is observed. Fields: kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 69 -Item finding -Parent <ledger_id> -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 69 -Item older -Parent <ledger_id> -Set 'observation=...','action=...','nature=...'
- data_flag: a data error seen in the row's occurrences (RG-16): what is wrong in the stored data, in words, naming its verse, with the occurrences it is seen on; not a reading of the word, so those occurrences are still read in the row (LR-02). Fields: obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 69 -Item data_flag -Parent <ledger_id> -Set 'obs_text=...','basis=...','grounds=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 69 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 69
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 69
Then: Collection-Build.ps1 -Action RecordStructure -Packet 69

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadStructure",
 "collection": "desire",
 "subgroup": "ambition",
 "rows": [
  {
   "ledger_id": 3007,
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
     "observation": 17480,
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
