# ReadWords -- desire / debauchery -- step S1 -- packet 104

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readwords-2b76378285.md (rules version 2b76378285). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## made

2026-11-30T13:00:11Z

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

- ledger_id: 3143
  word: debauchery
  strong: G0810
  lexicon: {"sense_head": "debauchery", "meaning_range": "debauchery, dissipation, wildness; <b>dissoluteness, debauchery, wildness</b> <ref='Eph.5.18'>Eph. 5:18;</ref> <ref='Tit.1.6'>Tit. 1:6;</ref> <ref='1Pe.4.4'>1Pet. 4:4</ref>*", "lsj": "<b> ἀσωτία</b>, ἡ, <br /> <b>prodigality, wastefulness,</b> [<a href=\"javascript:void(0)\" title=\" 5th-6th c.BC: Plato Philosophus “Respublica” 560e, 4th c.BC: Aristoteles Philosophus “Ethica Nicomachea” 1107b10; τὴν ἀ. ὑγρότητα προσαγορεύουσιν 4th c.BC: Crobylus Comicus 4. \">Refs 5th c.BC+</a>]<br /><Level3><b>__2</b></Level3> <b>profligacy,</b> [<a href=\"javascript:void(0)\" title=\"NT.Eph.5.18, +others: _plural_, ἐν ἀσωτίαις καὶ κραιπάλαις 2nd c.AD: Herodianus Grammaticus 2.5.1.\">NT+2nd c.AD+</a>]", "mounce": "debauchery, dissipation, wildness", "related": ["G0811 ἀσώτως wildly", "G4982 σῴζω to save", "G4990 σωτήρ savior", "G4991 σωτηρία salvation", "G4992 σωτήριον saving"]}
  occurrences:
    - {"occurrence": 1492774, "reference": "Eph 5:18", "morph": "N-NSF", "unit": "debauchery", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "And do not get drunk with wine, for that is debauchery, but be filled with the Spirit,"}
    - {"occurrence": 1501327, "reference": "Tit 1:6", "morph": "N-GSF", "unit": "debauchery", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "if anyone is above reproach, the husband of one wife, and his children are believers and not open to the charge of debauchery or insubordination."}
    - {"occurrence": 1508398, "reference": "1Pe 4:4", "morph": "N-GSF", "unit": "debauchery", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "With respect to this they are surprised when you do not join them in the same flood of debauchery, and they malign you;"}
  older: []

## measured

- package_chars: 31356
- seconds: 0.26

## How to answer (each item through the Answer command; nothing is written by hand)

- reading: one way the word is used, with the occurrences used that way. Fields: kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 104 -Item reading -Parent <ledger_id> -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 104 -Item older -Parent <ledger_id> -Set 'observation=...','action=...','nature=...'
- data_flag: a data error seen in the row's occurrences (RG-16): what is wrong in the stored data, in words, naming its verse, with the occurrences it is seen on; not a reading of the word, so those occurrences are still read in the row (LR-02). Fields: obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 104 -Item data_flag -Parent <ledger_id> -Set 'obs_text=...','basis=...','grounds=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 104 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 104
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 104
Then: Collection-Build.ps1 -Action RecordWords -Packet 104

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadWords",
 "collection": "desire",
 "subgroup": "debauchery",
 "rows": [
  {
   "ledger_id": 3143,
   "word": "debauchery|G0810",
   "readings": [
    {
     "kind": "term | face",
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ],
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
