# ReadSenses -- desire / appetite -- step 1.1 -- packet 76

## The rules of this read

Read once, before the first packet of this read in a session: _analytics/surfaces/working_files/layers/rules/rules-readsenses-ba62af4011.md (rules version ba62af4011). Every packet of this read served while its rules are unchanged points to this same file; a changed rule gives a new version, and CheckAnswer and the Record refuse a packet served under an older one.

## made

2026-11-30T10:59:34Z

## unit

- ledger_id: 3037
- occurrences: 12
- readings: 9
- codes: 2
- older: 0

## prompts


## readings

- observation: 24812
  words: ["appetite|H2416C"]
  kind: face
  text: In Job 38:39 the word, whose usual sense is a living creature, stands in construct with young lions as the thing to be satisfied: their hunger for prey, in a question asking Job whether he can fill it.
  basis: stated
  grounds: "satisfy the appetite of the young lions" beside "hunt the prey for the lion": the word is the lions own hunger, the object of satisfy
  occurrences:
    - {"occurrence": 1239801, "reference": "Job 38:39"}
- observation: 24813
  words: ["appetite|H5315L"]
  kind: term
  text: In Deu 14:26 the appetite is the subject that asks: the addressee wanting, named by the suffixed noun, chooses the oxen, sheep, wine or strong drink that the tithe money buys to be eaten before the Lord.
  basis: stated
  grounds: "whatever your appetite craves": the noun is the subject of the verb of craving, and its objects are the foods and drinks the verse lists
  occurrences:
    - {"occurrence": 1068286, "reference": "Deu 14:26"}
- observation: 24814
  words: ["appetite|H5315L"]
  kind: term
  text: In Pro 6:30, Pro 13:25 and Ecc 6:7 the appetite is bodily hunger as a need to be filled: the thief steals to fill it when hungry, the righteous eats until it is filled, and in Ecc 6:7 it stays unfilled though the labour of man goes to his mouth.
  basis: stated
  grounds: "to satisfy his appetite when he is hungry" (Pro 6:30), "enough to satisfy his appetite" (Pro 13:25), "his appetite is not satisfied" (Ecc 6:7): each pairs the noun with a verb of filling
  occurrences:
    - {"occurrence": 1285377, "reference": "Ecc 6:7"}
    - {"occurrence": 1276596, "reference": "Pro 6:30"}
    - {"occurrence": 1276614, "reference": "Pro 13:25"}
- observation: 24815
  words: ["appetite|H5315L"]
  kind: term
  text: In Job 6:7 and Job 33:20 the appetite is the subject that turns from food: in Job 6:7 Job says his own appetite refuses to touch what is offered, and in Job 33:20 the sick man loathes the choicest food in parallel with his life loathing bread.
  basis: stated
  grounds: "My appetite refuses to touch them" (Job 6:7); "his life loathes bread, and his appetite the choicest food" (Job 33:20), the verb of loathing shared across the two lines
  occurrences:
    - {"occurrence": 1235854, "reference": "Job 6:7"}
    - {"occurrence": 1235869, "reference": "Job 33:20"}
- observation: 24816
  words: ["appetite|H5315L"]
  kind: term
  text: In Pro 16:26 the appetite of the worker is the subject of labouring on his behalf: hunger, paired with the mouth that presses him, keeps him at his toil.
  basis: stated
  grounds: "A worker appetite works for him" with "his mouth urges him on" as the parallel line
  occurrences:
    - {"occurrence": 1276621, "reference": "Pro 16:26"}
- observation: 24817
  words: ["appetite|H5315L"]
  kind: term
  text: In Ecc 6:9 the appetite is set against what the eyes see as a roving want: its going after what is not at hand is judged worse than enjoying what is before one, and called vanity.
  basis: stated
  grounds: "Better is the sight of the eyes than the wandering of the appetite" and "this also is vanity"
  occurrences:
    - {"occurrence": 1285676, "reference": "Ecc 6:9"}
- observation: 24818
  words: ["appetite|H5315L"]
  kind: face
  text: In Isa 5:14 the word is given to Sheol, not to a person: Sheol widens its appetite and opens its mouth, a figure of the grave taking in the nobles and the crowds of Jerusalem in the judgment the verse announces.
  basis: stated
  grounds: "Sheol has enlarged its appetite and opened its mouth beyond measure", with "the nobility of Jerusalem and her multitude will go down"
  occurrences:
    - {"occurrence": 1293991, "reference": "Isa 5:14"}
- observation: 24819
  words: ["appetite|H5315L"]
  kind: term
  text: In Pro 23:2 the absolute noun is what a person is given to: appetite as the habit of the one seated at a ruler table, against which the knife at the throat is set as a curb.
  basis: read
  grounds: if you are given to appetite; put a knife to your throat
  occurrences:
    - {"occurrence": 1276639, "reference": "Pro 23:2"}
- observation: 24820
  words: ["appetite|H5315L"]
  kind: face
  text: In Isa 56:11 the appetite belongs to dogs strong in it, a figure for the shepherds of Israel: an unfilled want set beside their lack of understanding and each turning to his own gain, so that what is craved is profit, not food.
  basis: read
  grounds: The dogs have a mighty appetite; they are shepherds who have no understanding; each to his own gain
  occurrences:
    - {"occurrence": 1294083, "reference": "Isa 56:11"}

## occurrences_in_no_reading


## codes

- H2416C: {"surfaces": ["appetite"], "sense_head": "living thing", "meaning_range": "1) living thing, animal; 1a) animal; 1b) life; 1c) appetite; 1d) revival, renewal; Aramaic equivalent: <i>che.va</i> (חֵיוָא \"beast\" H2423)"}
- H5315L: {"surfaces": ["appetite"], "sense_head": "soul: appetite", "meaning_range": "1) soul, self, life, creature, person, appetite, mind, living being, desire, emotion, passion; 1a) that which breathes, the breathing substance or being, soul, the inner being of man; 1b) living being; 1c) living being (with life in the blood); 1d) the man himself, self, person or individual; 1e) seat of the appetites; 1f) seat of emotions and passions; 1g) activity of mind; 1g1) uncertain; 1h) activity of the will; 1h1) uncertain; 1i) activity of the character; 1i1) uncertain"}

## older


## measured

- package_chars: 30911
- seconds: 0.08

## How to answer (each item through the Answer command; nothing is written by hand)

- sense: one sense of the subgroup, with the B1 observations it carries. Fields: kind (str), obs_text (text), basis (str), grounds (text), carries (ints), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 76 -Item sense -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 76 -Item older -Set 'observation=...','action=...','nature=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 76 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 76
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 76
Then: Collection-Build.ps1 -Action RecordSenses -Packet 76

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadSenses",
 "collection": "desire",
 "subgroup": "appetite",
 "ledger_id": 3037,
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
