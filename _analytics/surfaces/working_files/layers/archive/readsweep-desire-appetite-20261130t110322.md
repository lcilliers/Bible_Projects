# ReadSweep -- desire / appetite -- step 2.1 -- packet 84

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readsweep-311dd5274f.md (rules version 311dd5274f). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## item

sweep

## made

2026-11-30T11:03:22Z

## older

- observation: 13966
  stage: prior-capture
  kind: statement
  text: Outside: Job 6:7 "My appetite refuses to touch them" (nephesh). Appetite-sense, the bearer's own (C v3 §1.1, §9.4). Job 9:4 "wise in heart" is God's (#1890 findings §4.1). Job 14:13 is the verse G v3 §16 left for M20 or unit 2 (U1 §R-V). It is read here: its movement is hiding until the wrath passes, followed by being remembered. It is not a death-wish.
  verses: ["Job.14.13", "Job.6.7", "Job.9.4"]
  nodes_here: 1
  nodes_elsewhere: 4
  collections: ["anger", "desire", "heart", "offer", "wise"]
  class: pointer note (usually delete_neither: it points elsewhere and states no finding of its own)
- observation: 14612
  stage: prior-capture
  kind: statement
  text: Seat: In the verse: Job 6:4 "my spirit drinks their poison". Job's own, as receiver. Genuine. A v3 §1; pilot §2 ("the spirit that receives the anger"); U1 §8 and §39; Outside: Job 6:7 "My appetite refuses to touch them" (nephesh). Appetite-sense, the bearer's own. Job 9:4 "wise in heart" is God's. Job 14:13 is the verse G v3 §16 left for M20 or unit 2. It is read here: its movement is hiding until the wrath passes, followed by being remembered. It is not a death-wish; Nothing new in the seat. Part A has Job 6:4 as its single verse where God's anger is located inside the human seat by the bearer himself. Parts B and C are expected to add the laments.
  verses: ["Job.14.13", "Job.6.4", "Job.6.7", "Job.9.4"]
  nodes_here: 1
  nodes_elsewhere: 6
  collections: ["anger", "desire", "destruction", "heart", "offer", "wise"]
- observation: 16996
  stage: prior-capture
  kind: statement
  text: 0. Data notes: Jer 4:19 "I writhe in pain" tagged H3176G "to wait" (M68). The Kethiv/Qere allows *yāḥal* "wait" or *ḥûl* "writhe" [lexical; verify]. ESV follows *ḥûl*.; 2Sa 18:14 "waste time … heart of Absalom" (literal heart; M68).; Psa 58:2 "deal out" and Psa 78:50 "made a path" tagged "to envy" (H6424 *pālas* "weigh / level") — M28.; Pro 9:4, 16 "turn in here" (M11); Luk 4:1, 14 "returned" (travel, M11).; "High places taken away" beside "heart wholly true" (1Ki 15:14; 2Ch 15:17; 20:33; 17:6; M11).; Jon 1:4 "the ship threatened [*thought*] to break up" (H2803 "devise", M64) — a lexical curiosity only.; Lev 7:18 "credited"; Exo 35:35; 36:8 "designer / skillfully" (M64). The last two tie back to "wise of heart" = skill (Batch B §2.1).; Col 2:1 "face" and Gal 1:16 "anyone" (G4561 "flesh" behind idioms).; Job 7:5 "my skin hardens" (literal body; M75).; Flesh = meat, appetite = nephesh in the Deuteronomy meat laws (Deu 12:15, 20–21; 14:26): "because you crave [*your nephesh desires*] meat" (d0/d1). This is the plainest place where *nephesh* is appetite. It is kept in §1.1.; Distance note. Positions are in original-language word order [verify]. d0 = one token carries both tags (e.g. Deu 12:20 "crave" = *nephesh* + desire; 2Pe 2:10 "lust" = flesh + desire).
  verses: ["1Kgs.15.14", "2Chr.15.17", "2Chr.17.6", "2Chr.20.33", "2Pet.2.10", "2Sam.18.14", "Col.2.1", "Deut.12.15", "Deut.12.20", "Deut.12.21", "Deut.14.26", "Exod.35.35", "Exod.36.8", "Gal.1.16", "Jer.4.19", "Jonah.1.4", "Lev.7.18", "Luke.4.1", "Luke.4.14", "Prov.9.16", "Prov.9.4"]
  nodes_here: 1
  nodes_elsewhere: 39
  collections: ["count", "desire", "heart", "oppress", "pain", "real", "return", "shatter", "skill", "snatch", "turn"]
- observation: 17900
  stage: prior-capture
  kind: statement
  text: The question. *"For who knows what is good for man while he lives the few days of his vain life, which he passes like a shadow?"* (Ecc 6:12). It closes the passage already in 10.6: the man who lacks nothing yet cannot enjoy it (6:2), and *"Better is the sight of the eyes than the wandering of the appetite"* (6:9).
  verses: ["Eccl.6.12", "Eccl.6.2", "Eccl.6.9"]
  nodes_here: 1
  nodes_elsewhere: 12
  collections: ["desire", "know", "live", "pride"]
- observation: 17902
  stage: prior-capture
  kind: statement
  text: It is narrowed to one thing. Elsewhere in 10.6 wanting is scattered: "the wandering of the appetite" (Ecc 6:9) and "various passions" (Tit 3:3).
  verses: ["Eccl.6.9", "Titus.3.3"]
  nodes_here: 1
  nodes_elsewhere: 1
  collections: ["desire"]

## measured

- package_chars: 25466
- seconds: 0.02

## How to answer (each item through the Answer command; nothing is written by hand)

- older: one older observation judged by its content: keep (with nature), delete_neither, or defer (with collection, nature, finding). Fields: observation (int), action (str), nature (str), reason (text), collection (str), finding (text).
  Collection-Build.ps1 -Action Answer -Packet 84 -Item older -Set 'observation=...','action=...','nature=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 84 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 84
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 84
Then: Collection-Build.ps1 -Action RecordSweep -Packet 84

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadSweep",
 "collection": "desire",
 "subgroup": "appetite",
 "older": [
  {
   "observation": 13966,
   "action": "keep | delete_neither | defer",
   "nature": "evidence | inner_being",
   "reason": ""
  },
  {
   "observation": 14612,
   "action": "keep | delete_neither | defer",
   "nature": "evidence | inner_being",
   "reason": ""
  },
  {
   "observation": 16996,
   "action": "keep | delete_neither | defer",
   "nature": "evidence | inner_being",
   "reason": ""
  },
  {
   "observation": 17900,
   "action": "keep | delete_neither | defer",
   "nature": "evidence | inner_being",
   "reason": ""
  },
  {
   "observation": 17902,
   "action": "keep | delete_neither | defer",
   "nature": "evidence | inner_being",
   "reason": ""
  }
 ]
}
```
