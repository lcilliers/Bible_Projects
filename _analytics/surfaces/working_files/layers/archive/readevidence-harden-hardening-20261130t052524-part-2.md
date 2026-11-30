# ReadEvidence -- harden / hardening -- step 2.1 -- packet 20

(continued, part 2)

- observation: 24467
  step: 2.1
  item: pairing
  kind: pairing
  text: In Jos 11:20 mercy (H8467, with the verb of being stored on it) stands seven places after harden in the purpose clause, negated by no: the hardened kings were to receive no mercy. The hardening and the denial of mercy belong to the same chain of purpose. WordNet gives no control for this pairing.
  basis: read
  grounds: and should receive no mercy
  traces: [24415]
  verses: ["Jos 11:20"]
  the verses, with their stored structure:
    - Jos 11:20: For it was the Lord’s doing to harden their hearts that they should come against Israel in battle, in order that they should be devoted to destruction and should receive no mercy but be destroyed, just as the Lord commanded Moses.

## validation_actions

- add_trace: ["oid", "target", "reason", "moved"]
- add_word_node: ["oid", "occurrence", "strong", "role", "reason"]
- annotate: ["oid", "note"]
- close_deferral: ["oid", "collection_id", "reason"]
- complete_node: ["node_id", "role", "collection_id", "reason"]
- consume: ["old_id", "carriers", "mapping", "uncarried"]
- create_observation: ["spec", "nature", "reason", "serves", "traces"]
- defer: ["oid", "collection_id", "finding"]
- delete_neither: ["oid", "reason", "node_ids"]
- drop_node: ["node_id", "carried_by", "reason"]
- drop_unrelated_node: ["node_id", "reason"]
- mark_self_evidencing: ["oid", "reason"]
- move_node: ["node_id", "to_obs", "reason"]
- note_node: ["node_id", "note"]
- restate: ["oid", "new_text", "checked", "reason", "more"]
- set_nature: ["oid", "nature", "reason"]

## measured

- package_chars: 54641
- seconds: 0.03

## How to answer (each item through the Answer command; nothing is written by hand)

- verdict: one observation read for truth: true with why, or repair with why and its actions. Fields: observation (int), verdict (str), why (text).
  Collection-Build.ps1 -Action Answer -Packet 20 -Item verdict -Set 'observation=...','verdict=...','why=...'
- action: one validation action of a repair, under the observation it repairs. Fields: action, and the parameters the packet lists for that action (validation_actions).
  Collection-Build.ps1 -Action Answer -Packet 20 -Item action -Parent <observation> -Set 'action=...','observation=...'
- repair: a repair the code checks ask for on an observation outside the package. Fields: action, and the parameters the packet lists for that action (validation_actions).
  Collection-Build.ps1 -Action Answer -Packet 20 -Item repair -Set 'action=...','observation=...'

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 20
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 20
Then: Collection-Build.ps1 -Action RecordEvidence -Packet 20

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadEvidence",
 "collection": "harden",
 "subgroup": "hardening",
 "observations": [
  {
   "observation": 24428,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24429,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24430,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24431,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24432,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24433,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24434,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24435,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24436,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24437,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24438,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24439,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24440,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24441,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24442,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24443,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24444,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24445,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24446,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24447,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24448,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24449,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24450,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24451,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24452,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24453,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24454,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24455,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24456,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24457,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24458,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24459,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24460,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24461,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24462,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24463,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24464,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24465,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24466,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24467,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  }
 ],
 "repairs": []
}
```
