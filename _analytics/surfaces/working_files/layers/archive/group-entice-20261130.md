# GroupPull -- entice -- step grouping -- packet 25

## What to do

The grouping of one collection (stage 2): every surface of the collection placed in a subgroup by its meaning in context, from the WordNet tables; no verse is read.

Read:
- Take one row at a time (`rows`): the surface, its base, its link to the collection, the WordNet evidence (its network group, its pairs in the collection) and the seed group.
- The word family is the default gathering; a form goes to another subgroup only with a stated difference in kind of meaning (GP-01, GP-04). A surface WordNet does not hold is a subgroup of its own.

Write:
- Fill `groups`: each subgroup's `name` and `definition` (the meaning its surfaces share). Fill each row's `fill`: `group` (one of `groups`), `certainty` decided or uncertain, and for uncertain `uncertain` (what is left open); a surface plainly not a member in meaning is set aside with its `reason`.
- A surface is placed whole, never by Strong's code; every surface of the collection is answered once.
- Then: stage each answer item with Collection-Build.ps1 -Action Answer -Packet <packet> -Item <item> [-Parent <id>] -Set 'field=value',... (the items and their fields are listed at the end of the view; nothing is written by hand, and a text with ' doubles it: ''); -Action AnswerList -Packet <packet> shows what is still unanswered; -Action CheckAnswer -Packet <packet> lists every problem at once, each with its rule, nothing written; then -Action GroupRecord -Packet <packet>. The record refuses the whole answer on any fault and lists every fault.

## Refused when (by rule)

- B:127: (each item is read and said in its own words)
- B:36: a superlative or universal word stands only where every case was checked
- GP-01: surfaces are split by Strong's code in the index
- GP-02: surfaces are not answered
- GP-03: a surface is placed whole, never by Strong's code; an answer by code is not allowed; a surface set aside gives its reason
- GP-04: an uncertain placement says what is left open
- PC-01: -File is not taken: an answer is written item by item; give the packet of this read; -Packet is the number of a packet; -Packet is required: the number of the packet the read printed; does not exist: give the number the read command printed; cannot read ;  is required
- PC-02: -Withdraw takes -AnswerId; the -Set values could not be read; -Set is required: the item's fields; -Item is required: the kind of answer item; a list of numbers separated by commas; a number is required, not; each value is given as 'field=value'; is a map: give each entry as; takes no '.; are not taken by this item; it takes; is not an item of a; give -Parent <; takes no -Parent; it answers: give '; each is required of this item; a replacement is the same item under the same parent; this is answered already (answer; named twice; answered twice
- PC-03: is not a staged item of packet; is not one the packet offers; not a surface of the index of; is not in the file's list of groups
- PC-04: true or false, not; action is one of the validation actions the packet lists; not a value the form allows; certainty is decided or uncertain
- PC-05: answer the packet the latest read printed; has no index rows
- PC-06: is held by another process
- PC-07: have no answer items configured; the answer items of the reads are not configured;  is missing
- RW-01: say it in words
- RW-04: the text says what was found in words

## Limits

- grounds and every reason: characters at least: 10
- observation text: characters at least: 40
- consecutive verse words a text may copy, at most: 7

## The rules

- GP-01 meaning-from-the-dictionary: The surfaces of a collection are grouped into subgroups by their meaning in context. The unit is the surface (the ESV word); a word family is the default gathering and a form may go to another subgroup where its meaning differs. The meaning is read from the surface in its verses; a surface may carry a hidden meaning in the different Strong's codes used for it, so the codes are evidence, and the dictionary meaning (strong_sense, strong_meaning_tree, the lexicons) is a pointer and not the basis. The grouping is made first, from the WordNet tables (the network group and the pairs of each surface; a surface WordNet does not hold is a subgroup of its own) and reads no verse; the words are read afterwards, inside the subgroup (#2538). Membership of the collection is settled and is not re-judged. Nothing in the grouping judges what a word does for the inner being; a concept comes into play only in stage 4 (researcher, #2463 v16, #2515 v20, #2526 Q1 to Q6, 2026-11-21).
- GP-02 whole-file-in-one-transaction: A grouping file is checked whole and written in one transaction, or refused: every surface of the collection answered once, every subgroup named once with the meaning it holds and holding a surface, a surface placed whole in one subgroup (never by Strong's code), a surface set aside with its reason. Each change is a surface_event with its reason.
- GP-03 set-aside-by-meaning: A surface plainly not a member of the collection in meaning (a different word that happens to share the spelling, a preposition) is set aside in the index (state isolated) with the reason and is not grouped; the change procedure moves it out of the collection. A surface whose codes carry different meanings is NOT split and NOT set aside: it stays whole in one subgroup and its codes are its hidden meanings, recorded in stage 1 and step 1.2. A word that is a function word in every occurrence needs no placement (RG-22).
- GP-04 uncertain-and-the-researchers-correction: A placement that is open between two subgroups is marked uncertain with what is unsettled and listed in the scrutiny report. The researcher's Subgroup instruction corrects a placement and wins over Claude's. A small collection is one subgroup by default; a split needs a stated difference in kind of meaning.
- PC-01 the-command-names-a-live-unit: A read or record command names a live collection, a live subgroup of it where the read is by subgroup, and a step or item the layered reading knows. A command that names one that does not exist is refused and writes nothing.
- PC-02 the-answer-is-the-packet-form: An answer is the output form its read wrote: the `command` of that read; every entry an object, or a list, where the form has one; each field in its place with its type (a key unique in the answer, a text, a reason in words); each item answered once; and at least one entry where the form asks for entries. A file in another shape is refused whole and nothing is written.
- PC-03 names-are-those-the-packet-offers: Every ledger row, occurrence, observation, sense, node, verse and collection an answer names is one the packet offered for this unit, or a key the answer itself defines, and is live in the database. A name outside them is refused.
- PC-04 values-from-the-allowed-lists: Every coded value of an answer (kind, basis, item, part, role, route, mode, polarity, flag type, disposition, verdict, action, nature, stage, status) is one of the values the configuration allows for it (cfg_enum, cfg_setting layer.reading, reading.observation_items, validate.reading), as the packet lists them. Any other value is refused.
- PC-05 the-unit-is-at-its-step: A read or record runs only where the ledger has its unit at that step: the row open, or answered and not yet validated, and the steps before it closed (S1 before 1.1; the 2.1 rows before the sweep; the sweep before the evidence validation; its gate before 3.1; every subgroup through 3.1 before 3.2). Out of order it is refused, and the message names what comes first.
- PC-07 the-config-the-code-needs-is-present: The code of the reading runs only where the configuration it reads is in place (the settings, steps, items, natures, enums and rules it names). Where the code is ahead of the configuration, the command is refused and names what is missing.
- B:127 collection-taken-through-whole-path-with-researcher: The unit of study is the collection. Each collection taken up in the study goes through the whole path: observations, claims, narration (the narrative's chapter 10 is built by collection). Claude reads the evidence and decides in the majority of cases, the researcher scrutinises Claude's judgement and decides what the evidence cannot settle (collection-reading-runs-in-layers); Claude prepares and presents the aspects of the synergy and analysis in a form the researcher can digest, and records everything faithfully and completely in the database so that every step is traceable. No bulk or one-shot analysis, by Claude or by a model on the Ollama server, is used to produce the study result: the nuances of the base data are too varied and interwoven to be reduced to a narrow band. Item-by-item roles written in one pass, templated observation text and sense groups assigned by pattern are not a substitute for reading and articulating each discovery (for example what is sought, what is found or not found, why and when). Engagement of a collection (Engagement.ps1) is a preparatory step inside this path, not the result.
- RW-01 changed-only-by-reading: No observation is changed except by a reading, and every change is recorded with its reason. An observation no longer supported by the verse is soft-deleted, with the reason.
- RW-04 concise-verse-specific: Observation text is concise and tied to this verse's content, never a restatement of the word's dictionary sense. A transliteration is never given without its gloss.
- B:36 no-unsubstantiated-superlatives: A superlative claim ('most', 'clearest', 'strongest', and similar) is not written unless every candidate was actually checked against it — an unverified superlative is exactly the kind of unearned-confidence claim `inferential-not-confirmed` already forbids, made concrete.
- PC-06 within-the-configured-limits: A read writes its packet within the time and size the configuration sets (cfg_setting layer.read_types: limits, package_max_chars, read_max_seconds). A read that would exceed them is refused, nothing is written, and the limit is named.

## pulled

2026-11-30T06:03:21Z

## asks

Place each surface, whole, in the subgroup of its meaning. The file gives, for each surface, its base and what the WordNet tables say of it (its network group and its pairs with the other surfaces of the collection) and a seed grouping; no verse is read at this step. Start from the seed (surfaces of one word family stay together unless their forms differ in meaning) and amend it by meaning. A surface that WordNet does not hold (a phrase, or a surface with no pair) is a subgroup on its own and still goes through the subgroup analysis. Name each subgroup for the kind of meaning its surfaces share and define it in a sentence. Membership of the collection is settled: set a surface aside only where it is plainly not a member in meaning, with the reason, and the change procedure moves it out. A surface is never split by Strong's code. Mark a placement that is open as uncertain and say what is unsettled. Nothing here judges what a word does for the inner being: a concept (a behaviour) comes into play only in stage 4.

## groups

- name: beguiled
  definition: 
- name: being tempted
  definition: 
- name: ensnare
  definition: 
- name: entice; enticed; entices
  definition: 
- name: seduce
  definition: 
- name: tempt; tempted; tempts
  definition: 
- name: temptation; temptations
  definition: 

## rows

- surface: beguiled
  base: beguile
  link: synonym
  wordnet: {"in_wordnet": true, "network_kind": "main", "network_group": 1, "pairs_in_collection": 0, "neighbours": []}
  seed_group: beguiled
  current: {"state": "unplaced", "group": null}
  fill: {"group": "beguiled", "reason": "", "certainty": "decided | uncertain", "uncertain": ""}
- surface: being tempted
  base: being tempted
  link: phrase
  wordnet: {"in_wordnet": false, "network_kind": null, "network_group": null, "pairs_in_collection": 0, "neighbours": []}
  seed_group: being tempted
  current: {"state": "unplaced", "group": null}
  fill: {"group": "being tempted", "reason": "", "certainty": "decided | uncertain", "uncertain": ""}
- surface: ensnare
  base: ensnare
  link: synonym
  wordnet: {"in_wordnet": true, "network_kind": "no_pair", "network_group": 127, "pairs_in_collection": 0, "neighbours": []}
  seed_group: ensnare
  current: {"state": "unplaced", "group": null}
  fill: {"group": "ensnare", "reason": "", "certainty": "decided | uncertain", "uncertain": ""}
- surface: entice
  base: entice
  link: core
  wordnet: {"in_wordnet": true, "network_kind": "main", "network_group": 1, "pairs_in_collection": 5, "neighbours": [{"surface": "enticed", "type": "same_base", "weight": 1}, {"surface": "entices", "type": "same_base", "weight": 1}, {"surface": "tempt", "type": "synonym", "weight": 1}, {"surface": "tempted", "type": "synonym", "weight": 1}, {"surface": "tempts", "type": "synonym", "weight": 1}]}
  seed_group: entice; enticed; entices
  current: {"state": "unplaced", "group": null}
  fill: {"group": "entice; enticed; entices", "reason": "", "certainty": "decided | uncertain", "uncertain": ""}
- surface: enticed
  base: entice
  link: synonym
  wordnet: {"in_wordnet": true, "network_kind": "main", "network_group": 1, "pairs_in_collection": 5, "neighbours": [{"surface": "entice", "type": "same_base", "weight": 1}, {"surface": "entices", "type": "same_base", "weight": 1}, {"surface": "tempt", "type": "synonym", "weight": 1}, {"surface": "tempted", "type": "synonym", "weight": 1}, {"surface": "tempts", "type": "synonym", "weight": 1}]}
  seed_group: entice; enticed; entices
  current: {"state": "unplaced", "group": null}
  fill: {"group": "entice; enticed; entices", "reason": "", "certainty": "decided | uncertain", "uncertain": ""}
- surface: entices
  base: entice
  link: synonym
  wordnet: {"in_wordnet": true, "network_kind": "main", "network_group": 1, "pairs_in_collection": 5, "neighbours": [{"surface": "entice", "type": "same_base", "weight": 1}, {"surface": "enticed", "type": "same_base", "weight": 1}, {"surface": "tempt", "type": "synonym", "weight": 1}, {"surface": "tempted", "type": "synonym", "weight": 1}, {"surface": "tempts", "type": "synonym", "weight": 1}]}
  seed_group: entice; enticed; entices
  current: {"state": "unplaced", "group": null}
  fill: {"group": "entice; enticed; entices", "reason": "", "certainty": "decided | uncertain", "uncertain": ""}
- surface: seduce
  base: seduce
  link: synonym
  wordnet: {"in_wordnet": true, "network_kind": "main", "network_group": 1, "pairs_in_collection": 0, "neighbours": []}
  seed_group: seduce
  current: {"state": "unplaced", "group": null}
  fill: {"group": "seduce", "reason": "", "certainty": "decided | uncertain", "uncertain": ""}
- surface: tempt
  base: tempt
  link: synonym
  wordnet: {"in_wordnet": true, "network_kind": "main", "network_group": 1, "pairs_in_collection": 7, "neighbours": [{"surface": "tempted", "type": "same_base", "weight": 6}, {"surface": "tempts", "type": "same_base", "weight": 6}, {"surface": "entice", "type": "synonym", "weight": 1}, {"surface": "enticed", "type": "synonym", "weight": 1}, {"surface": "entices", "type": "synonym", "weight": 1}, {"surface": "temptation", "type": "derivational", "weight": 1}, {"surface": "temptations", "type": "derivational", "weight": 1}]}
  seed_group: tempt; tempted; tempts
  current: {"state": "unplaced", "group": null}
  fill: {"group": "tempt; tempted; tempts", "reason": "", "certainty": "decided | uncertain", "uncertain": ""}
- surface: temptation
  base: tempt
  link: synonym
  wordnet: {"in_wordnet": true, "network_kind": "main", "network_group": 1, "pairs_in_collection": 4, "neighbours": [{"surface": "temptations", "type": "same_base", "weight": 3}, {"surface": "tempt", "type": "derivational", "weight": 1}, {"surface": "tempted", "type": "derivational", "weight": 1}, {"surface": "tempts", "type": "derivational", "weight": 1}]}
  seed_group: temptation; temptations
  current: {"state": "unplaced", "group": null}
  fill: {"group": "temptation; temptations", "reason": "", "certainty": "decided | uncertain", "uncertain": ""}
- surface: temptations
  base: temptation
  link: synonym
  wordnet: {"in_wordnet": true, "network_kind": "main", "network_group": 1, "pairs_in_collection": 4, "neighbours": [{"surface": "temptation", "type": "same_base", "weight": 3}, {"surface": "tempt", "type": "derivational", "weight": 1}, {"surface": "tempted", "type": "derivational", "weight": 1}, {"surface": "tempts", "type": "derivational", "weight": 1}]}
  seed_group: temptation; temptations
  current: {"state": "unplaced", "group": null}
  fill: {"group": "temptation; temptations", "reason": "", "certainty": "decided | uncertain", "uncertain": ""}
- surface: tempted
  base: tempt
  link: synonym
  wordnet: {"in_wordnet": true, "network_kind": "main", "network_group": 1, "pairs_in_collection": 7, "neighbours": [{"surface": "tempt", "type": "same_base", "weight": 6}, {"surface": "tempts", "type": "same_base", "weight": 6}, {"surface": "entice", "type": "synonym", "weight": 1}, {"surface": "enticed", "type": "synonym", "weight": 1}, {"surface": "entices", "type": "synonym", "weight": 1}, {"surface": "temptation", "type": "derivational", "weight": 1}, {"surface": "temptations", "type": "derivational", "weight": 1}]}
  seed_group: tempt; tempted; tempts
  current: {"state": "unplaced", "group": null}
  fill: {"group": "tempt; tempted; tempts", "reason": "", "certainty": "decided | uncertain", "uncertain": ""}
- surface: tempts
  base: tempt
  link: synonym
  wordnet: {"in_wordnet": true, "network_kind": "main", "network_group": 1, "pairs_in_collection": 7, "neighbours": [{"surface": "tempt", "type": "same_base", "weight": 6}, {"surface": "tempted", "type": "same_base", "weight": 6}, {"surface": "entice", "type": "synonym", "weight": 1}, {"surface": "enticed", "type": "synonym", "weight": 1}, {"surface": "entices", "type": "synonym", "weight": 1}, {"surface": "temptation", "type": "derivational", "weight": 1}, {"surface": "temptations", "type": "derivational", "weight": 1}]}
  seed_group: tempt; tempted; tempts
  current: {"state": "unplaced", "group": null}
  fill: {"group": "tempt; tempted; tempts", "reason": "", "certainty": "decided | uncertain", "uncertain": ""}

## How to answer (each item through the Answer command; nothing is written by hand)

- group: one subgroup of the collection: its name and its definition (the meaning its surfaces share). Fields: name (str), definition (text).
  Collection-Build.ps1 -Action Answer -Packet 25 -Item group -Set 'name=...','definition=...'
- placement: one surface placed whole in a group (or group=set_aside with its reason). Fields: surface (str), group (str), certainty (str), uncertain (text), reason (text).
  Collection-Build.ps1 -Action Answer -Packet 25 -Item placement -Set 'surface=...','group=...','certainty=...'

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 25
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 25
Then: Collection-Build.ps1 -Action GroupRecord -Packet 25

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "GroupPull",
 "collection": "entice",
 "groups": [
  {
   "name": "beguiled",
   "definition": ""
  },
  {
   "name": "being tempted",
   "definition": ""
  },
  {
   "name": "ensnare",
   "definition": ""
  },
  {
   "name": "entice; enticed; entices",
   "definition": ""
  },
  {
   "name": "seduce",
   "definition": ""
  },
  {
   "name": "tempt; tempted; tempts",
   "definition": ""
  },
  {
   "name": "temptation; temptations",
   "definition": ""
  }
 ],
 "rows": [
  {
   "surface": "beguiled",
   "fill": {
    "group": "beguiled",
    "reason": "",
    "certainty": "decided | uncertain",
    "uncertain": ""
   }
  },
  {
   "surface": "being tempted",
   "fill": {
    "group": "being tempted",
    "reason": "",
    "certainty": "decided | uncertain",
    "uncertain": ""
   }
  },
  {
   "surface": "ensnare",
   "fill": {
    "group": "ensnare",
    "reason": "",
    "certainty": "decided | uncertain",
    "uncertain": ""
   }
  },
  {
   "surface": "entice",
   "fill": {
    "group": "entice; enticed; entices",
    "reason": "",
    "certainty": "decided | uncertain",
    "uncertain": ""
   }
  },
  {
   "surface": "enticed",
   "fill": {
    "group": "entice; enticed; entices",
    "reason": "",
    "certainty": "decided | uncertain",
    "uncertain": ""
   }
  },
  {
   "surface": "entices",
   "fill": {
    "group": "entice; enticed; entices",
    "reason": "",
    "certainty": "decided | uncertain",
    "uncertain": ""
   }
  },
  {
   "surface": "seduce",
   "fill": {
    "group": "seduce",
    "reason": "",
    "certainty": "decided | uncertain",
    "uncertain": ""
   }
  },
  {
   "surface": "tempt",
   "fill": {
    "group": "tempt; tempted; tempts",
    "reason": "",
    "certainty": "decided | uncertain",
    "uncertain": ""
   }
  },
  {
   "surface": "temptation",
   "fill": {
    "group": "temptation; temptations",
    "reason": "",
    "certainty": "decided | uncertain",
    "uncertain": ""
   }
  },
  {
   "surface": "temptations",
   "fill": {
    "group": "temptation; temptations",
    "reason": "",
    "certainty": "decided | uncertain",
    "uncertain": ""
   }
  },
  {
   "surface": "tempted",
   "fill": {
    "group": "tempt; tempted; tempts",
    "reason": "",
    "certainty": "decided | uncertain",
    "uncertain": ""
   }
  },
  {
   "surface": "tempts",
   "fill": {
    "group": "tempt; tempted; tempts",
    "reason": "",
    "certainty": "decided | uncertain",
    "uncertain": ""
   }
  }
 ]
}
```
