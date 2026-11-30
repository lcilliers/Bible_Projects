# ReadEnrichment -- desire / ambition -- step 1.2 -- packet 68

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readenrichment-ad94aa8af3.md (rules version ad94aa8af3). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## made

2026-11-30T10:49:24Z

## unit

- ledger_id: 3002
- senses: 1
- occurrences: 1
- codes: 1
- older: 0

## prompts


## senses

- sense: 24797
  text: Ambition, a settled aim pursued with effort: the subgroup holds one sense, the aspiring of philotimeomai (to aspire) set on a named goal, in Rom 15:20 the goal of preaching the gospel where it has not yet been heard. The sense is the striving toward that goal by the one who sets it, not a desire for standing or honour, which the root carries in its range but the verse does not take up.
  codes: ["G5389"]
  words: ["ambition|G5389"]
  occurrences: ["Rom 15:20"]

## occurrences_in_no_sense


## codes

- G5389: {"surfaces": ["ambition"], "sense_head": "to aspire", "meaning_range": "to have an ambition, aspire to a goal; <i>primarily</i> <b>to be ambitious of honor;</b> by <i>implication</i> <b>to exert one's self</b> to accomplish a thing, <b>use one's utmost efforts, endeavor earnestly, aspire to a goal</b> <ref='Rom.15.20'>Rom. 15:20;</ref> <ref='2Co.5.9'>2Cor. 5:9;</ref> <ref='1Th.4.11'>1Thess. 4:11</ref>*", "lsj": "<b> φῐλοτῑμ-έομαι</b>, <br /> <i>future</i> ήσομαι [<a href=\"javascript:void(0)\" title=\" 5th-6th c.BC: Plato Philosophus “Phaedrus” 234a, 4th c.BC: Demosthenes Orator 20.103 \">Refs 5th c.BC+</a>]; later, <b>-ηθήσομαι</b>[<a href=\"javascript:void(0)\" title=\" 1st c.BC: Diodorus Siculus Historicus 11.18 \">Refs 1st c.BC+</a>] codices: <i>aorist</i> ἐφιλοτιμήθην [<a href=\"javascript:void(0)\" title=\" 5th-6th c.BC: Xenophon Historicus “Memorabilia” 2.9.3, 5th-6th c.BC: Plato Philosophus “Laches” 182b, 5th-6th c.BC: Isocrates Orator 4.44, 4th c.BC: Isaeus Orator 2.42; later, ἐφιλοτιμησάμην 2nd c.BC: Polybius Historicus 20.8.2, 2nd-3rd c.AD: Aelianus “Varia Historia” 3.1 (written ἐφιλοτειμήσετο “Ephe", "mounce": "to have an ambition, aspire to a goal", "related": ["G0866 ἀφιλάργυρος not greedy", "G2321 Θεόφιλος Theophilus", "G2705 καταφιλέω to kiss", "G4375 προσφιλής lovely", "G5092 τιμή honor", "G5359 Φιλαδέλφεια Philadelphia", "G5360 φιλαδελφία brotherly love", "G5361 φιλάδελφος loving the brothers", "G5362 φίλανδρος husband-loving", "G5363 φιλανθρωπία benevolence", "G5364 φιλανθρώπως benevolently", "G5365 φιλαργυρία love of money"]}

## older


## measured

- package_chars: 26777
- seconds: 0.07

## How to answer (each item through the Answer command; nothing is written by hand)

- enrichment: the enrichment of one 1.1 sense, named by its sense. Fields: sense (str), kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 68 -Item enrichment -Set 'sense=...','kind=...','obs_text=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 68 -Item older -Set 'observation=...','action=...','nature=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 68 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 68
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 68
Then: Collection-Build.ps1 -Action RecordEnrichment -Packet 68

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadEnrichment",
 "collection": "desire",
 "subgroup": "ambition",
 "ledger_id": 3002,
 "enrichments": [
  {
   "sense": 24797,
   "kind": "enrichment",
   "obs_text": "",
   "basis": "read | stated",
   "grounds": ""
  }
 ],
 "older": []
}
```
