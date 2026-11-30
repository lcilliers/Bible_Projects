# ReadSenses -- desire / desirable -- step 1.1 -- packet 122

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readsenses-ba62af4011.md (rules version ba62af4011). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## made

2026-11-30T16:32:32Z

## unit

- ledger_id: 3182
- occurrences: 5
- readings: 3
- codes: 3
- older: 0

## prompts


## readings

- observation: 25048
  words: ["desirable|H2531"]
  kind: term
  text: In Eze 23:6, 23:12 and 23:23 chemed (delight) is a masculine singular noun in the bound phrase young men of delight, which the ESV renders desirable young men. It describes the Assyrian and Babylonian governors, commanders and horsemen by their appeal to the eye. In 23:6 and 23:12 they are the men Oholah and Oholibah lusted after. In 23:23 the same phrase names the men brought against Oholibah, so the appeal returns as the threat.
  basis: read
  grounds: clothed in purple, governors and commanders; She lusted after the Assyrians; all of them desirable young men; and all the Assyrians with them, desirable young men
  occurrences:
    - {"occurrence": 1360426, "reference": "Eze 23:23"}
    - {"occurrence": 1366221, "reference": "Eze 23:6"}
    - {"occurrence": 1366242, "reference": "Eze 23:12"}
- observation: 25049
  words: ["desirable|H2532A"]
  kind: term
  text: In 1Sa 9:20 chemdah (desire) is a feminine singular noun in construct with Israel, spoken by Samuel to Saul as a question about whom it is for. Two readings are open: the valued things of Israel (as the ESV renders it), or the desire of Israel, meaning what the nation longs for. I read the second as fitting the turn from lost donkeys to Saul and his father house as its object, with the first kept open.
  basis: read
  grounds: do not set your mind on them; for whom is all that is desirable in Israel; Is it not for you
  occurrences:
    - {"occurrence": 1121599, "reference": "1Sa 9:20"}
- observation: 25050
  words: ["desirable|H4261"]
  kind: term
  text: In Song 5:16 machmad (desire) is a masculine plural noun, literally his whole being is desirable things, which the ESV renders he is altogether desirable. The bride says it of her beloved. The plural gathers his features into one person as the object of her desire, after her description of his features in 5:10-16, and she ends by naming him beloved and friend.
  basis: read
  grounds: he is altogether desirable; This is my beloved and this is my friend
  occurrences:
    - {"occurrence": 1289904, "reference": "Song 5:16"}

## occurrences_in_no_reading


## codes

- H2531: {"surfaces": ["desirable"], "sense_head": "delight", "meaning_range": "desire, delight, beauty, desirable, pleasant"}
- H2532A: {"surfaces": ["desirable"], "sense_head": "desire", "meaning_range": "desire, that which is desirable"}
- H4261: {"surfaces": ["desirable"], "sense_head": "desire", "meaning_range": "desire, desirable thing, pleasant thing"}

## older


## measured

- package_chars: 27892
- seconds: 0.08

## How to answer (each item through the Answer command; nothing is written by hand)

- sense: one sense of the subgroup, with the B1 observations it carries. Fields: kind (str), obs_text (text), basis (str), grounds (text), carries (ints), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 122 -Item sense -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 122 -Item older -Set 'observation=...','action=...','nature=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 122 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 122
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 122
Then: Collection-Build.ps1 -Action RecordSenses -Packet 122

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadSenses",
 "collection": "desire",
 "subgroup": "desirable",
 "ledger_id": 3182,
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
