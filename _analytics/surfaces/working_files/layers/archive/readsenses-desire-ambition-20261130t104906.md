# ReadSenses -- desire / ambition -- step 1.1 -- packet 67

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readsenses-ba62af4011.md (rules version ba62af4011). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## made

2026-11-30T10:49:06Z

## unit

- ledger_id: 3001
- occurrences: 1
- readings: 1
- codes: 1
- older: 0

## prompts


## readings

- observation: 24796
  words: ["ambition|G5389"]
  kind: term
  text: In Rom 15:20 Paul uses the word of his own settled aim in mission: a present middle participle of philotimeomai (to aspire) whose object is the infinitive to preach the gospel, the aim then narrowed by where it goes (not where Christ is already named) and by why (so as not to build on a foundation another laid). The one who aspires is Paul himself, acting, and the present tense shows a standing practice rather than one act. The ESV ambition keeps the striving but hides the root love of honour (philo- with time, honour); I read that the verse sets no honour for Paul as the goal: the aim is defined by the reach of the gospel.
  basis: read
  grounds: I make it my ambition; to preach the gospel; not where Christ has already been named; lest I build on
  occurrences:
    - {"occurrence": 1474546, "reference": "Rom 15:20"}

## occurrences_in_no_reading


## codes

- G5389: {"surfaces": ["ambition"], "sense_head": "to aspire", "meaning_range": "to have an ambition, aspire to a goal; <i>primarily</i> <b>to be ambitious of honor;</b> by <i>implication</i> <b>to exert one's self</b> to accomplish a thing, <b>use one's utmost efforts, endeavor earnestly, aspire to a goal</b> <ref='Rom.15.20'>Rom. 15:20;</ref> <ref='2Co.5.9'>2Cor. 5:9;</ref> <ref='1Th.4.11'>1Thess. 4:11</ref>*"}

## older


## measured

- package_chars: 26686
- seconds: 0.07

## How to answer (each item through the Answer command; nothing is written by hand)

- sense: one sense of the subgroup, with the B1 observations it carries. Fields: kind (str), obs_text (text), basis (str), grounds (text), carries (ints), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 67 -Item sense -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 67 -Item older -Set 'observation=...','action=...','nature=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 67 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 67
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 67
Then: Collection-Build.ps1 -Action RecordSenses -Packet 67

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadSenses",
 "collection": "desire",
 "subgroup": "ambition",
 "ledger_id": 3001,
 "senses": [
  {
   "kind": "group",
   "obs_text": "",
   "basis": "read | stated",
   "grounds": "",
   "carries": [],
   "occurrences": []
  }
 ],
 "older": []
}
```
