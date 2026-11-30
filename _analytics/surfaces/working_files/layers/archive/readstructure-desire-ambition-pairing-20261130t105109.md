# ReadStructure -- desire / ambition -- step 2.1 -- packet 72

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readstructure-efa4cab520.md (rules version efa4cab520). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## item

pairing

## made

2026-11-30T10:51:09Z

## batch

- rows: 2
- rows_left_after_this: 0

## senses

- sense: 24797
  text: Ambition, a settled aim pursued with effort: the subgroup holds one sense, the aspiring of philotimeomai (to aspire) set on a named goal, in Rom 15:20 the goal of preaching the gospel where it has not yet been heard. The sense is the striving toward that goal by the one who sets it, not a desire for standing or honour, which the root carries in its range but the verse does not take up.
  verses: ["Rom.15.20"]

## rows

- ledger_id: 3005
  item: pairing
  subject: build
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Rom 15:20"]
  occurrences:
    - {"occurrence": 1474546, "reference": "Rom 15:20", "surface": "ambition", "strong": "G5389", "as": "member", "position": 2}
    - {"occurrence": 1474553, "reference": "Rom 15:20", "surface": "build", "strong": "G3618", "as": "partner", "position": 9, "side": "after", "distance": 7}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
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
- ledger_id: 3006
  item: pairing
  subject: preach
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Rom 15:20"]
  occurrences:
    - {"occurrence": 1474546, "reference": "Rom 15:20", "surface": "ambition", "strong": "G5389", "as": "member", "position": 2}
    - {"occurrence": 1474547, "reference": "Rom 15:20", "surface": "preach the gospel", "strong": "G2097", "as": "partner", "position": 3, "side": "after", "distance": 1}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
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

- package_chars: 30032
- seconds: 0.01

## How to answer (each item through the Answer command; nothing is written by hand)

- row: the disposition of one row: observed (with its findings), or none with its reason where the row allows none. Fields: ledger_id (int), disposition (str), reason (text).
  Collection-Build.ps1 -Action Answer -Packet 72 -Item row -Set 'ledger_id=...','disposition=...','reason=...'
- finding: one finding of a row that is observed. Fields: kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 72 -Item finding -Parent <ledger_id> -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 72 -Item older -Parent <ledger_id> -Set 'observation=...','action=...','nature=...'
- data_flag: a data error seen in the row's occurrences (RG-16): what is wrong in the stored data, in words, naming its verse, with the occurrences it is seen on; not a reading of the word, so those occurrences are still read in the row (LR-02). Fields: obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 72 -Item data_flag -Parent <ledger_id> -Set 'obs_text=...','basis=...','grounds=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 72 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 72
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 72
Then: Collection-Build.ps1 -Action RecordStructure -Packet 72

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadStructure",
 "collection": "desire",
 "subgroup": "ambition",
 "rows": [
  {
   "ledger_id": 3005,
   "item": "pairing",
   "subject": "build",
   "disposition": "observed | none | form_only",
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
  },
  {
   "ledger_id": 3006,
   "item": "pairing",
   "subject": "preach",
   "disposition": "observed | none | form_only",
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
