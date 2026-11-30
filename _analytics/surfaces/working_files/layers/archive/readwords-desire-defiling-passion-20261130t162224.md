# ReadWords -- desire / defiling passion -- step S1 -- packet 114

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readwords-2b76378285.md (rules version 2b76378285). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## made

2026-11-30T16:22:24Z

## batch

- words: 1
- words_left_after_this: 0

## prompts

- code: M0.1.1
  question: In this verse, looking at this specific occurrence (its surface form and morph_code), what does this term's name/form show about its essential nature here?
- code: M0.1.2
  question: In this verse, drawing on this term's lexicon entries but grounded in how it is actually used in this occurrence, what does it mean at the definitional level?
- code: M0.1.3
  question: In this verse, what directional, relational, or constitutional implication does this term's name carry as it functions in this specific occurrence?
- code: M0.4.1
  question: What is the grammatical/stem form of this term in this verse?
- code: M0.5.1
  question: In this verse, what does this term's root meaning show about how it operates in this specific occurrence?
- code: M0.5.2
  question: In this verse, what does this occurrence's own grammatical form (per its morph_code — e.g. noun, verb, adjective, participle) show about how the term operates here?
- code: M0.5.3
  question: In this verse, given this term's known semantic range — the breadth of meaning it can carry, including idiomatic, analogical, or combinatorial senses — where does this occurrence sit within that range, and what does that show about how the term operates here?
- code: M0.5.4
  question: In this verse, does this occurrence express a specific aspect — disposition versus act, received versus given, condition versus quality? Record which, or none.
- code: M0.5.5
  question: In this verse, among this term's own related terms, is there one that functions as this occurrence's structural opposite? Record it, or none.
- code: M0.5.6
  question: In this verse, among this term's own related terms, is there a person-type term relevant to this occurrence — one for a person who habitually possesses or exercises it? Record it, or none.
- code: M0.5.7
  question: In this verse, among this term's own related terms, is there a supplication or seeking term relevant to this occurrence — one for the act of seeking it from another? Record it, or none.
- code: M0.5.8
  question: In this verse, does this term's Testament context (OT Hebrew vs. NT Greek) affect how this specific occurrence should be interpreted, and if so, how? Record none if the Testament context makes no interpretive difference here.
- code: M0.5.9
  question: In this verse, if this term is newly coined in the NT period, what does that coinage show about how it functions in this occurrence? Record none if not applicable or not relevant to this occurrence.
- code: M0.5.11
  question: In this verse, where this occurrence's meaning diverges from the term's usual sense elsewhere, what nuance does that divergence carry here, and how does it compare to the word's other occurrences? Pay particular attention to this occurrence's own surface form/rendering — a marked or atypical surface form is often the visible trace of the divergence itself, not a separate fact. Record none if this occurrence matches the term's usual sense.

## words

- ledger_id: 3157
  word: defiling passion
  strong: G3394
  lexicon: {"sense_head": "defilement", "meaning_range": "corruption, pollution, defilement; <b>pollution, corruption, defiling,</b> <ref='2Pe.2.10'>2Pet. 2:10</ref>*", "lsj": "<b> μι-ασμός</b>, ὁ, <br /> ={μίανσις}, [<a href=\"javascript:void(0)\" title=\" LXX.Wis.14.26, NT.2Pet.2.10, 1st-2nd c.AD: Plutarchus Biographus et Philosophus 2.393c, 3rd c.AD: Porphyrius Tyrius Philosophus “de Abstinentia - Porphyrii Opuscula” 4.20 (_plural_), 4th c.AD: Iamblichus Philosophus “de Mysteriis” 3.31 (_plural_). \">LXX+NT+1st c.AD+</a>]<br /><Level3><b>__2</b></Level3> <b>scandal, crime</b>, [<a href=\"javascript:void(0)\" title=\" 2nd c.AD: Galenus Medicus “περὶ ψυχῆς παθῶν κτλ. - Galeni Scripta Minora” 4 (_plural_). \">Refs 2nd c.AD+</a>]", "mounce": "corruption, pollution, defilement", "related": ["G3392 μιαίνω to stain"]}
  occurrences:
    - {"occurrence": 1509185, "reference": "2Pe 2:10", "morph": "N-GSM", "unit": "defiling passion", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "and especially those who indulge in the lust of defiling passion and despise authority. Bold and willful, they do not tremble as they blaspheme the glorious ones,"}
  older:
    - {"observation": 17161, "stage": "prior-capture", "kind": "statement", "nature": null, "text": "Flesh rejecting authority: \"defile the flesh, reject authority\" (Jude 8); \"the lust of defiling passion … despise authority\" (2Pe 2:10).", "verses": ["Jude.1.8", "2Pet.2.10"]}

## measured

- package_chars: 31115
- seconds: 0.24

## How to answer (each item through the Answer command; nothing is written by hand)

- reading: one way the word is used, with the occurrences used that way. Fields: kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 114 -Item reading -Parent <ledger_id> -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 114 -Item older -Parent <ledger_id> -Set 'observation=...','action=...','nature=...'
- data_flag: a data error seen in the row's occurrences (RG-16): what is wrong in the stored data, in words, naming its verse, with the occurrences it is seen on; not a reading of the word, so those occurrences are still read in the row (LR-02). Fields: obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 114 -Item data_flag -Parent <ledger_id> -Set 'obs_text=...','basis=...','grounds=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 114 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 114
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 114
Then: Collection-Build.ps1 -Action RecordWords -Packet 114

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadWords",
 "collection": "desire",
 "subgroup": "defiling passion",
 "rows": [
  {
   "ledger_id": 3157,
   "word": "defiling passion|G3394",
   "readings": [
    {
     "kind": "term | face",
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ],
   "older": [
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
