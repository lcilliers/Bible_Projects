# ReadEvidence -- entice / putting to the test -- step 2.1 -- packet 37

## What to do

The evidence validation (B5) of one subgroup, after its sweep, the gate before 3.1: the code checks of its observations (shown in `code_checks`), and the reading of every evidence observation of the subgroup (its own of S1 to 2.1, and the older ones on its occurrences kept as evidence) for whether it is true, founded and coherent with the others. Inner being is not judged here; the two validations are never run together.

Read:
- Read the code checks first: a failing check names observations to repair (unmarked, no node, a word node missing a column without its reason, a trace to a deleted observation, two of one text, a B1 observation no sense traces, a sense the 2.1 observations on its occurrences do not trace, an older observation left open).
- Take one observation at a time (`observations`, in the order of the steps): its text, basis and grounds against its verses (`verses`) and the observations it traces. Is it true of those verses? Does it say more than they show? Does it contradict another observation of the subgroup?

Write:
- The items of `observations`, one entry for each observation of the package: verdict true, with `why` (what in the verses and the data bears it out); or verdict repair, with `why` (what is wrong) and `actions`: the actions of the validation that repair it (cfg_setting validate.reading actions, each with its parameters, for example {"action": "restate", "oid": id, "new_text": ..., "checked": ..., "reason": ...}, or delete_neither, complete_node, add_trace).
- A repair is checked as it is written; an observation that cannot be made true is deleted with its reason.
- A text with a superlative or universal word (cfg_setting layer.read_types universal_words) is refused unless the item gives 'confirmed_universal=true' and the text says every case was checked (B:36); otherwise word it to what was read.
- Then: stage each answer item with Collection-Build.ps1 -Action Answer -Packet <packet> -Item <item> [-Parent <id>] -Set 'field=value',... (the items and their fields are listed at the end of the view; nothing is written by hand, and a text with ' doubles it: ''); -Action AnswerList -Packet <packet> shows what is still unanswered; -Action CheckAnswer -Packet <packet> lists every problem at once, each with its rule, nothing written; then -Action RecordEvidence -Packet <packet>. The record refuses the whole answer on any fault and lists every fault.

## Refused when (by rule)

- B:127: (each item is read and said in its own words)
- B:36: a superlative or universal word stands only where every case was checked
- DA-02: belongs to collection; the nodes do not carry the collections
- IB-07: is not marked evidence: an inner-being observation traces to evidence; an observation does not trace itself
- LR-01: is not closed (every row answered
- LR-02: names no occurrence (fill occurrences
- PC-01: -File is not taken: an answer is written item by item; give the packet of this read; -Packet is the number of a packet; -Packet is required: the number of the packet the read printed; does not exist: give the number the read command printed; is not a step of the layered reading; is not a live subgroup of; no live collection; has no live subgroup; cannot read ;  are required;  is required
- PC-02: -Withdraw takes -AnswerId; the -Set values could not be read; -Set is required: the item's fields; -Item is required: the kind of answer item; a list of numbers separated by commas; a number is required, not; each value is given as 'field=value'; is a map: give each entry as; takes no '.; are not taken by this item; it takes; is not an item of a; give -Parent <; takes no -Parent; it answers: give '; each is required of this item; a replacement is the same item under the same parent; this is answered already (answer; answer (its `command` must be; is a list of {observation, action, reason; the answer holds no ; answered twice; a true observation takes no action; unknown parameter(s); a sheet is an object; missing parameter(s); this is not the answer of a read
- PC-03: is not a staged item of packet; is not one the packet offers; is not an older live observation on the occurrences of this row; is not an open old observation of this subgroup; not an evidence observation of; a deferral names a live collection; has no matching live verse_lexical row; both must be different live observations;  is not an occurrence of ; is not a live observation; is not a live node; does not exist;  is not a ; merge names a live observation to keep; defer names a live collection
- PC-04: true or false, not; action is one of the validation actions the packet lists; not a value the form allows; basis must be one of; role must be one of; route must be one of; tag must be one of; stage must be one of; nature must be one of; verdict is true or repair; cannot be modified (allowed:; not in live cfg_enum ib_observation; action is one of; names its marker, nature one of; is not an action of the validation
- PC-05: answer the packet the latest read printed; the evidence validation of ; has no open row; its group is retired or missing; has no evidence-validation row; carry names a LATER step of; the loop is for one subgroup at a time; partner collection 
- PC-06: is held by another process;  s, more than 
- PC-07: have no answer items configured; the answer items of the reads are not configured; cfg_setting layer.reading is missing; cfg_setting layer.scan; layer.reading step ; (apply iba/app/migration/archive/; the code is ahead of the config; have no nature in cfg_setting layer.reading; the read names rule(s) not active; is empty: run install_nature; are not ib_observation.tag values;  is missing
- RG-16: a data flag is recorded only at the steps; data_flags is a list of flags
- RW-01: say it in words; needs its reason, in words; say in words what was checked; say what it states that the existing record does not; state the finding the collection is to close; say in words which words it relies on; say in words why the word supports no finding; is the last word node of observation; already holds that occurrence: drop the node instead; its occurrence is on no live node of; carry gives its reason in words
- RW-03: is already live as observation; the same text as; a merge is for the same description
- RW-04: the text says what was found in words; the observation text is missing or under; is a bare negation with no actual content
- RW-13: are still open in the ledger; have no answer in fill.older; its fate is not recorded; is not in the change log of observation; the change log does not show it
- RW-14: the statement used more than
- VA-02: why says, in words,; a repair names the actions
- VA-03: name the carrying observations; the mapping is stated in words; occurrence(s) are on no node of; not carried needs its reason
- VA-04: only an observation that is neither is deleted here; repair those traces first
- VA-05: a deferred observation is marked now

## Limits

- grounds and every reason: characters at least: 10
- observation text: characters at least: 40
- consecutive verse words a text may copy, at most: 7

## The rules

- VA-01 a-sheet-is-one-checked-transaction: A sheet of validation actions is checked whole (every action named, its parameters complete) and written in one transaction: any action the tables refuse refuses the whole sheet and nothing is kept. -Check runs every action and rolls back. Every change is kept in ib_observation_change with its reason (RW-01); nothing is physically deleted.
- VA-02 repair-first-and-every-finding-acted-on: A finding of the validation is repaired first: a wording that is untrue or stronger than its verse is restated and the restatement checked against the base data; a node missing a column is completed, or the reason the data cannot give it is recorded; a duplicate is consolidated; a node is deleted only when another live node carries its occurrence or it supports no finding of its observation. A finding is left open only when a named collection's validation will touch the observation: the deferral to that collection and the finding are recorded, and the check accepts it as deferred. A finding with no named owner is closed in the validation.
- VA-03 consumption-is-verified-before-deletion: An older observation is deleted as consumed only when live observations carry its meaning: every word occurrence of it is on a live node of a carrier or named as not carried with its reason, the mapping is stated in words (what the old says, which carrier states each part), the traces to it are re-pointed or replaced, and the consumption is kept as `consumed_by`. An observation that holds more than one finding is split first.
- VA-04 neither-evidence-nor-inner-being-is-deleted: An observation that is neither evidence nor inner being contributes nothing to the purposes of the observations (researcher, 2026-11-22): it is commented with its reason and the word occurrences no other live observation holds, then deleted. An observation already marked, or one another observation traces, is not deleted this way.
- VA-05 the-marker-follows-content-not-stage: Evidence states what the data are or show, tied to a verse. Inner being states how something works in the inner being, based on evidence, a building block of the stage 5 claims. The marker (ib_observation.nature) follows the content and purpose of the observation, never its stage (RS-04): an observation of any stage may be inner being when it traces to evidence. One that states both is split. The marker is set when the observation is created, by the item that is answered (cfg_setting layer.reading items.<item>.nature); a finding file never sets it; the validation changes it only where the content shows the item's nature does not hold.
- VA-06 evidence-validation-gates-inner-being-validation: The validation runs in two layers, never concurrently: evidence first, then inner being. The inner-being layer is judged only when the evidence layer passes (every in-scope observation marked, none without a live node, no word node missing a required column without its reason, no live trace to a deleted observation, no two of one meaning). A later evidence change reopens only the inner-being rows it touches. In the build this gate is: step 3.1 does not open before the evidence layer passes, and step 3.3 does not close before both layers pass (cfg_setting layer.reading open_gate and closing_gate).
- RW-01 changed-only-by-reading: No observation is changed except by a reading, and every change is recorded with its reason. An observation no longer supported by the verse is soft-deleted, with the reason.
- RW-03 no-duplicates-multi-node: One observation per finding: the same description is never written twice. Applied to another verse, word or scope it gains a node on the existing observation.
- RW-04 concise-verse-specific: Observation text is concise and tied to this verse's content, never a restatement of the word's dictionary sense. A transliteration is never given without its gloss.
- RW-06 resolved-fresh-on-evidence: Verse references are resolved fresh at write time, never taken from the text written. Relations are recorded only on evidence.
- RW-11 missing-is-named: Missing data in the base extract is named as a gap, never substituted from memory or outside knowledge.
- DA-02 a-node-per-occurrence-with-its-surfaces-collection: A node is on one occurrence (verse_lexical_id) and carries the collection of its surface (a supportive node, the collection of the surface it supports); a node already on the observation for the same occurrence is not written twice, and takes the role. A node with no collection to carry, or on a verse out of scope (B:130), is not written and is listed.
- IB-07 inner-being-observations-trace-to-evidence: Every live observation marked inner_being holds at least one live traced node on a live observation marked evidence, or on a live inner-being observation that itself traces to evidence (the trace chain of stage 4: a 3.2 behaviour traces the 3.1 elements it gathers, a 3.3 match the 3.1 and 3.2 observations it comes from; at most three links), unless it is recorded self-evidencing: it quotes its verse in full and holds a word node for every word it relies on. A traced node never points at a deleted observation. A trace points first at existing evidence; an evidence observation is created only when none states the fact and it states what the nodes and the quotation do not. An inner-being observation traced to evidence not yet marked is pending, not failed.
- LR-01 a-step-opens-on-gates-and-derives-its-ledger: A step of the layered reading opens only when the grouping is finished (every surface placed in a subgroup or isolated with its reason, every subgroup holding a surface) and the previous step is closed; with -Subgroup the needs and gates are judged for that subgroup alone (#2538). Step S1 is read after the grouping; step 1.1 needs step S1 closed: every word of the subgroup (surface and lettered Strong's code) answered and validated. Opening derives one ledger row for each aspect the data demands (cfg_setting layer.reading); an aspect the data no longer demands is retired, a new one is added, and a second open changes nothing.
- PC-01 the-command-names-a-live-unit: A read or record command names a live collection, a live subgroup of it where the read is by subgroup, and a step or item the layered reading knows. A command that names one that does not exist is refused and writes nothing.
- PC-02 the-answer-is-the-packet-form: An answer is the output form its read wrote: the `command` of that read; every entry an object, or a list, where the form has one; each field in its place with its type (a key unique in the answer, a text, a reason in words); each item answered once; and at least one entry where the form asks for entries. A file in another shape is refused whole and nothing is written.
- PC-03 names-are-those-the-packet-offers: Every ledger row, occurrence, observation, sense, node, verse and collection an answer names is one the packet offered for this unit, or a key the answer itself defines, and is live in the database. A name outside them is refused.
- PC-04 values-from-the-allowed-lists: Every coded value of an answer (kind, basis, item, part, role, route, mode, polarity, flag type, disposition, verdict, action, nature, stage, status) is one of the values the configuration allows for it (cfg_enum, cfg_setting layer.reading, reading.observation_items, validate.reading), as the packet lists them. Any other value is refused.
- PC-05 the-unit-is-at-its-step: A read or record runs only where the ledger has its unit at that step: the row open, or answered and not yet validated, and the steps before it closed (S1 before 1.1; the 2.1 rows before the sweep; the sweep before the evidence validation; its gate before 3.1; every subgroup through 3.1 before 3.2). Out of order it is refused, and the message names what comes first.
- PC-06 within-the-configured-limits: A read writes its packet within the time and size the configuration sets (cfg_setting layer.read_types: limits, package_max_chars, read_max_seconds). A read that would exceed them is refused, nothing is written, and the limit is named.
- PC-07 the-config-the-code-needs-is-present: The code of the reading runs only where the configuration it reads is in place (the settings, steps, items, natures, enums and rules it names). Where the code is ahead of the configuration, the command is refused and names what is missing.
- RW-13 older-observations-answered-at-record: Every older live observation with a live node on an occurrence of the row (a stage that is not the build's own) is answered in fill.older when the row is recorded, once: keep or restate (each with its marker), merge into a named observation, consume (live observations carry its meaning, stated in words, verified before it is deleted), delete as neither (comment first), or defer to a named collection (marked now; only the finding is left to that collection). An observation already marked by the validation, answered in a build or deferred is not asked again. A new observation whose text equals that of another live observation of the collection is refused, the other named. LayerCheck re-derives both from the tables. The end state of a collection's build is that every observation of its scope is marked and fixed or deleted, every word node complete or with its reason, and each deferral owned by a named collection.
- RW-14 every-lookup-is-pinpointed: A lookup of related data in the build or the validation is by an indexed column and takes a chunk of ids (cfg_setting layer.scan chunk); none runs once for each item of a list, and a statement that uses more work than layer.scan max_vm_ops is stopped and named, nothing written (lib/scanguard.py). The tests refuse a statement of the build whose query plan scans a table (layer.scan scan_ok lists the temporary tables a statement may scan).
- B:127 collection-taken-through-whole-path-with-researcher: The unit of study is the collection. Each collection taken up in the study goes through the whole path: observations, claims, narration (the narrative's chapter 10 is built by collection). Claude reads the evidence and decides in the majority of cases, the researcher scrutinises Claude's judgement and decides what the evidence cannot settle (collection-reading-runs-in-layers); Claude prepares and presents the aspects of the synergy and analysis in a form the researcher can digest, and records everything faithfully and completely in the database so that every step is traceable. No bulk or one-shot analysis, by Claude or by a model on the Ollama server, is used to produce the study result: the nuances of the base data are too varied and interwoven to be reduced to a narrow band. Item-by-item roles written in one pass, templated observation text and sense groups assigned by pattern are not a substitute for reading and articulating each discovery (for example what is sought, what is found or not found, why and when). Engagement of a collection (Engagement.ps1) is a preparatory step inside this path, not the result.
- B:36 no-unsubstantiated-superlatives: A superlative claim ('most', 'clearest', 'strongest', and similar) is not written unless every candidate was actually checked against it — an unverified superlative is exactly the kind of unearned-confidence claim `inferential-not-confirmed` already forbids, made concrete.
- LR-02 nodes-are-built-from-the-data: The nodes of a layer observation are the occurrences the aspect demands (a word's occurrences, the group's occurrences, the partner's occurrences in the verses they share), written by the recorder with the collection and the subgroup of each surface; they are never typed. An item answered by senses (word-sense) names, for each sense, the occurrences it holds for, and together the senses cover every occurrence; the recorder checks them against the data. The interpretation is the observation text, founded in what the evidence shows (basis stated or read, B:131) and tied to its verses (the text names them and does not restate them): the items of every step (S1, 1.1, 1.2, 2.1) state what the dictionary, the verses and the stored structure show of a word and never what a word does for the inner being; their nodes carry the role lexical and no route. The whole file is checked and written in one transaction; any problem refuses all of it. A row answered again withdraws its earlier observations with the reason. The one exception is a data flag (item data_flag at S1 and 2.1, tag data-error, RG-16): it states an error in the stored data, not a reading of the word, so its occurrences also stand in the row's readings and it is not counted among them (#2637 C8, researcher 2026-11-30).
- RG-16 homonym-and-data-error: A word that is only a homonym or a name, with no meaningful context, is recorded as such (tag no-human-context) and left. Data errors found while reading are flagged (tag data-error), not fixed in the reading. At S1 and 2.1 the flag is the answer item data_flag of the row it is seen in (cfg_setting layer.reading data_flag); at 3.1 it is a flag finding.

## item

evidence-validation

## made

2026-11-30T06:19:01Z

## batch

- observations: 40
- left_after_this: 58
- evidence_in_scope: 99
- observations_in_scope: 102

## code_checks

- passes: true
- findings: {"unmarked": [], "no_node": [], "word_missing": [], "traced_dead": [], "duplicate_text": [], "b1_not_traced_by_a_sense": [], "sense_not_traced_by_2_1": [], "older_open": []}

## observations

- observation: 24533
  step: S1
  item: word-sense
  kind: term
  text: In Mat 18:7 the plural noun names the occasions of stumbling that the world is warned must come; the ESV renders skandala (stumbling blocks) as temptations to sin, so the English hides the image of a trap-stick or obstacle.
  basis: read
  grounds: temptations to sin; it is necessary that temptations come
  traces: []
  verses: ["Mat 18:7"]
  the verses, with their stored structure:
    - Mat 18:7: “ Woe to the world for temptations to sin! For it is necessary that temptations come, but woe to the one by whom the temptation comes!
- observation: 24534
  step: S1
  item: word-sense
  kind: term
  text: In Mat 6:13 and Luk 11:4 temptation is a trial the one praying asks God not to lead him into, set beside the plea for deliverance from evil in Matthew and beside the forgiveness of sins in Luke; the noun is the place one is led into.
  basis: stated
  grounds: lead us not into temptation
  traces: []
  verses: ["Luk 11:4", "Mat 6:13"]
  the verses, with their stored structure:
    - Luk 11:4: and forgive us our sins, for we ourselves forgive everyone who is indebted to us. And lead us not into temptation.”
    - Mat 6:13: And lead us not into temptation, but deliver us from evil.
- observation: 24535
  step: S1
  item: word-sense
  kind: term
  text: In Mat 26:41, Mar 14:38 and Luk 22:40, 22:46 temptation is a state the disciples may enter, which watching and praying are to keep them from; in Matthew and Mark it stands beside the willing spirit and weak flesh, in Luk 22:46 against their sleeping.
  basis: stated
  grounds: Watch and pray; enter into temptation; Why are you sleeping
  traces: []
  verses: ["Luk 22:40", "Luk 22:46", "Mar 14:38", "Mat 26:41"]
  the verses, with their stored structure:
    - Luk 22:40: And when he came to the place, he said to them, “ Pray that you may not enter into temptation.”
    - Luk 22:46: and he said to them, “ Why are you sleeping? Rise and pray that you may not enter into temptation.”
    - Mar 14:38: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
    - Mat 26:41: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
- observation: 24536
  step: S1
  item: word-sense
  kind: term
  text: In 1Cor 10:13 temptation is what overtakes a person, said to be common to man; God sets its measure and with it provides a way of escape so that it can be endured; the noun is first the subject and then the setting of that provision.
  basis: stated
  grounds: No temptation has overtaken you; with the temptation; the way of escape
  traces: []
  verses: ["1Cor 10:13"]
  the verses, with their stored structure:
    - 1Cor 10:13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
- observation: 24537
  step: S1
  item: word-sense
  kind: term
  text: In 1Ti 6:9 temptation is something fallen into, set in a row with a snare and with senseless and harmful desires, by those who want to be rich; the noun stands as a place of falling that ends in ruin and destruction.
  basis: stated
  grounds: desire to be rich fall into temptation, into a snare
  traces: []
  verses: ["1Ti 6:9"]
  the verses, with their stored structure:
    - 1Ti 6:9: But those who desire to be rich fall into temptation, into a snare, into many senseless and harmful desires that plunge people into ruin and destruction.
- observation: 24538
  step: S1
  item: word-sense
  kind: term
  text: In Luk 4:13 temptation is counted as the attempts the devil made on Jesus in the wilderness, brought to an end before he departed until an opportune time; here the noun names a series of solicitations made by an agent.
  basis: stated
  grounds: the devil had ended every temptation
  traces: []
  verses: ["Luk 4:13"]
  the verses, with their stored structure:
    - Luk 4:13: And when the devil had ended every temptation, he departed from him until an opportune time.
- observation: 24539
  step: S1
  item: word-sense
  kind: term
  text: In Mat 18:7 the singular noun is the one occasion of stumbling, said to come through a person on whom the woe falls; as with the plural in the same verse, the ESV temptation renders skandalon (stumbling block).
  basis: stated
  grounds: woe to the one by whom the temptation comes
  traces: []
  verses: ["Mat 18:7"]
  the verses, with their stored structure:
    - Mat 18:7: “ Woe to the world for temptations to sin! For it is necessary that temptations come, but woe to the one by whom the temptation comes!
- observation: 24540
  step: S1
  item: word-sense
  kind: term
  text: In Mat 4:1 and Mar 1:13 tempted is passive and said of Jesus in the wilderness, with the devil or Satan named as the one who tempts; Matthew gives it as the purpose of the Spirit's leading him there, Mark as lasting through forty days.
  basis: stated
  grounds: to be tempted by the devil; being tempted by Satan
  traces: []
  verses: ["Mar 1:13", "Mat 4:1"]
  the verses, with their stored structure:
    - Mar 1:13: And he was in the wilderness forty days, being tempted by Satan. And he was with the wild animals, and the angels were ministering to him.
    - Mat 4:1: Then Jesus was led up by the Spirit into the wilderness to be tempted by the devil.
- observation: 24541
  step: S1
  item: word-sense
  kind: term
  text: In 1Cor 10:13 tempted is passive and said of believers, with God as the one who will not let it go beyond their ability; the act is measured by God though he is not named as the one who tempts.
  basis: stated
  grounds: not let you be tempted beyond your ability
  traces: []
  verses: ["1Cor 10:13"]
  the verses, with their stored structure:
    - 1Cor 10:13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
- observation: 24542
  step: S1
  item: word-sense
  kind: term
  text: In Gal 6:1 tempted is an aorist passive in a warning to those who restore one caught in transgression: in doing so they too may come under the same pull, which keeping watch on oneself guards against.
  basis: read
  grounds: Keep watch on yourself, lest you too be tempted
  traces: []
  verses: ["Gal 6:1"]
  the verses, with their stored structure:
    - Gal 6:1: Brothers, if anyone is caught in any transgression, you who are spiritual should restore him in a spirit of gentleness. Keep watch on yourself, lest you too be tempted.
- observation: 24543
  step: S1
  item: word-sense
  kind: term
  text: In 1Th 3:5 the verb is active, with the tempter as its subject and the Thessalonians as its object; Paul fears it may have happened and his labour among them come to nothing, so their faith is what was at stake.
  basis: stated
  grounds: the tempter had tempted you; our labor would be in vain
  traces: []
  verses: ["1Th 3:5"]
  the verses, with their stored structure:
    - 1Th 3:5: For this reason, when I could bear it no longer, I sent to learn about your faith, for fear that somehow the tempter had tempted you and our labor would be in vain.
- observation: 24544
  step: S1
  item: word-sense
  kind: term
  text: In Heb 2:18 and 4:15 tempted is passive and said of Jesus as having undergone it, with suffering, as others do yet without sin; in 2:18 it is also said of those presently under it, whom he is therefore able to help.
  basis: stated
  grounds: suffered when tempted; those who are being tempted; tempted as we are, yet without sin
  traces: []
  verses: ["Heb 2:18", "Heb 4:15"]
  the verses, with their stored structure:
    - Heb 2:18: For because he himself has suffered when tempted, he is able to help those who are being tempted.
    - Heb 4:15: For we do not have a high priest who is unable to sympathize with our weaknesses, but one who in every respect has been tempted as we are, yet without sin.
- observation: 24545
  step: S1
  item: word-sense
  kind: term
  text: In Jam 1:13 tempted is passive, said of a person under it who names God as its source; the verse denies that claim, so the word here is the setting of a wrong naming of the agent.
  basis: stated
  grounds: when he is tempted; I am being tempted by God
  traces: []
  verses: ["Jam 1:13"]
  the verses, with their stored structure:
    - Jam 1:13: Let no one say when he is tempted, “I am being tempted by God,” for God cannot be tempted with evil, and he himself tempts no one.
- observation: 24546
  step: S1
  item: word-sense
  kind: term
  text: In Jam 1:14 tempted is passive and the agent named is the person's own desire, which lures and entices him; no other party is named as the one who tempts.
  basis: stated
  grounds: enticed by his own desire
  traces: []
  verses: ["Jam 1:14"]
  the verses, with their stored structure:
    - Jam 1:14: But each person is tempted when he is lured and enticed by his own desire.
- observation: 24547
  step: S1
  item: word-sense
  kind: term
  text: In Jam 1:13 tempts is an active present with God as subject under negation: God is said to tempt no one, the denial that answers the claim made earlier in the same verse.
  basis: stated
  grounds: he himself tempts no one
  traces: []
  verses: ["Jam 1:13"]
  the verses, with their stored structure:
    - Jam 1:13: Let no one say when he is tempted, “I am being tempted by God,” for God cannot be tempted with evil, and he himself tempts no one.
- observation: 24548
  step: S1
  item: word-sense
  kind: term
  text: In 1Cor 7:5 tempt is active with Satan as subject and the married couple as object; the occasion given is their lack of self-control after a time apart, which coming together again is to forestall.
  basis: stated
  grounds: Satan may not tempt you; your lack of self-control
  traces: []
  verses: ["1Cor 7:5"]
  the verses, with their stored structure:
    - 1Cor 7:5: Do not deprive one another, except perhaps by agreement for a limited time, that you may devote yourselves to prayer; but then come together again, so that Satan may not tempt you because of your lack of self-control.
- observation: 24550
  step: 1.1
  item: group-definition
  kind: group
  text: Occasion of stumbling: skandalon rendered temptation, the thing that trips a person into sin, said to come into the world and to come through someone, in Mat 18:7 (plural and singular).
  basis: read
  grounds: stumbling block; a cause or occasion of sinning
  traces: [24533, 24539]
  verses: ["Mat 18:7"]
  the verses, with their stored structure:
    - Mat 18:7: “ Woe to the world for temptations to sin! For it is necessary that temptations come, but woe to the one by whom the temptation comes!
- observation: 24551
  step: 1.1
  item: group-definition
  kind: group
  text: The trial as a condition one comes into: the noun peirasmos as something a person is led into, enters, is overtaken by or falls into, in Mat 6:13, Luk 11:4, Mat 26:41, Mar 14:38, Luk 22:40, 22:46, 1Cor 10:13 and 1Ti 6:9.
  basis: read
  grounds: a putting to the proof, proof, trial
  traces: [24534, 24535, 24536, 24537]
  verses: ["1Cor 10:13", "1Ti 6:9", "Luk 11:4", "Luk 22:40", "Luk 22:46", "Mar 14:38", "Mat 26:41", "Mat 6:13"]
  the verses, with their stored structure:
    - 1Cor 10:13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
    - 1Ti 6:9: But those who desire to be rich fall into temptation, into a snare, into many senseless and harmful desires that plunge people into ruin and destruction.
    - Luk 11:4: and forgive us our sins, for we ourselves forgive everyone who is indebted to us. And lead us not into temptation.”
    - Luk 22:40: And when he came to the place, he said to them, “ Pray that you may not enter into temptation.”
    - Luk 22:46: and he said to them, “ Why are you sleeping? Rise and pray that you may not enter into temptation.”
    - Mar 14:38: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
    - Mat 26:41: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
    - Mat 6:13: And lead us not into temptation, but deliver us from evil.
- observation: 24552
  step: 1.1
  item: group-definition
  kind: group
  text: Solicitation by an adversary: the tempting done by a named opposer, the devil, Satan or the tempter, as an act aimed at a person, in Mat 4:1, Mar 1:13, Luk 4:13, 1Th 3:5 and 1Cor 7:5.
  basis: read
  grounds: to try to trap; direct temptation to sin
  traces: [24538, 24540, 24543, 24548]
  verses: ["1Cor 7:5", "1Th 3:5", "Luk 4:13", "Mar 1:13", "Mat 4:1"]
  the verses, with their stored structure:
    - 1Cor 7:5: Do not deprive one another, except perhaps by agreement for a limited time, that you may devote yourselves to prayer; but then come together again, so that Satan may not tempt you because of your lack of self-control.
    - 1Th 3:5: For this reason, when I could bear it no longer, I sent to learn about your faith, for fear that somehow the tempter had tempted you and our labor would be in vain.
    - Luk 4:13: And when the devil had ended every temptation, he departed from him until an opportune time.
    - Mar 1:13: And he was in the wilderness forty days, being tempted by Satan. And he was with the wild animals, and the angels were ministering to him.
    - Mat 4:1: Then Jesus was led up by the Spirit into the wilderness to be tempted by the devil.
- observation: 24553
  step: 1.1
  item: group-definition
  kind: group
  text: Being put to the trial with its source in question: tempted without a named adversary, its measure set by God in 1Cor 10:13, its agent denied to be God and named as one's own desire in Jam 1:13-14, and undergone by Jesus and others in Heb 2:18, 4:15 and Gal 6:1.
  basis: read
  grounds: to try, subject to trial, examine
  traces: [24541, 24542, 24544, 24545, 24546, 24547]
  verses: ["1Cor 10:13", "Gal 6:1", "Heb 2:18", "Heb 4:15", "Jam 1:13", "Jam 1:14"]
  the verses, with their stored structure:
    - 1Cor 10:13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
    - Gal 6:1: Brothers, if anyone is caught in any transgression, you who are spiritual should restore him in a spirit of gentleness. Keep watch on yourself, lest you too be tempted.
    - Heb 2:18: For because he himself has suffered when tempted, he is able to help those who are being tempted.
    - Heb 4:15: For we do not have a high priest who is unable to sympathize with our weaknesses, but one who in every respect has been tempted as we are, yet without sin.
    - Jam 1:13: Let no one say when he is tempted, “I am being tempted by God,” for God cannot be tempted with evil, and he himself tempts no one.
    - Jam 1:14: But each person is tempted when he is lured and enticed by his own desire.
- observation: 24554
  step: 1.2
  item: strong-enrichment
  kind: enrichment
  text: G4625 skandalon is at root the trap-spring or snare, and by extension a stumbling block and an occasion of sinning; LSJ also gives a trap laid for an enemy. The ESV rendering temptation in Mat 18:7 keeps the occasion and drops the image of the trap.
  basis: read
  grounds: a trap-spring; occasion of sinning; trap or snare laid for an enemy
  traces: [24550]
  verses: ["Mat 18:7"]
  the verses, with their stored structure:
    - Mat 18:7: “ Woe to the world for temptations to sin! For it is necessary that temptations come, but woe to the one by whom the temptation comes!
- observation: 24555
  step: 1.2
  item: strong-enrichment
  kind: enrichment
  text: G3986G peirasmos is a putting to the proof, a trial, and in the NT temptation; Mounce and the meaning range list Mt 6:13, 26:41 and 1Cor 10:13 under trial, temptation, and LSJ adds trial and, in one LXX use, worry. The lexicon bears out the noun as the trial one is in, in Mat 6:13, Luk 22:40 and 1Ti 6:9.
  basis: read
  grounds: a putting to the proof, proof, trial; trial, temptation
  traces: [24551]
  verses: ["1Cor 10:13", "1Ti 6:9", "Luk 11:4", "Luk 22:40", "Luk 22:46", "Mar 14:38", "Mat 26:41", "Mat 6:13"]
  the verses, with their stored structure:
    - 1Cor 10:13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
    - 1Ti 6:9: But those who desire to be rich fall into temptation, into a snare, into many senseless and harmful desires that plunge people into ruin and destruction.
    - Luk 11:4: and forgive us our sins, for we ourselves forgive everyone who is indebted to us. And lead us not into temptation.”
    - Luk 22:40: And when he came to the place, he said to them, “ Pray that you may not enter into temptation.”
    - Luk 22:46: and he said to them, “ Why are you sleeping? Rise and pray that you may not enter into temptation.”
    - Mar 14:38: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
    - Mat 26:41: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
    - Mat 6:13: And lead us not into temptation, but deliver us from evil.
- observation: 24556
  step: 1.2
  item: strong-enrichment
  kind: enrichment
  text: Two codes carry this sense: G3985G peirazo, which the lexicon gives as to tempt and to try to trap, with Mt 4:1 cited, and G3986G peirasmos, whose range lists direct temptation to sin at Lk 4:13; Mounce sets the devil's tempting, that the believer might fail, against testing. This bears out Mat 4:1, Luk 4:13 and 1Th 3:5.
  basis: read
  grounds: to try to trap; direct temptation to sin; the devil tempts that the believer might fail
  traces: [24552]
  verses: ["1Cor 7:5", "1Th 3:5", "Luk 4:13", "Mar 1:13", "Mat 4:1"]
  the verses, with their stored structure:
    - 1Cor 7:5: Do not deprive one another, except perhaps by agreement for a limited time, that you may devote yourselves to prayer; but then come together again, so that Satan may not tempt you because of your lack of self-control.
    - 1Th 3:5: For this reason, when I could bear it no longer, I sent to learn about your faith, for fear that somehow the tempter had tempted you and our labor would be in vain.
    - Luk 4:13: And when the devil had ended every temptation, he departed from him until an opportune time.
    - Mar 1:13: And he was in the wilderness forty days, being tempted by Satan. And he was with the wild animals, and the angels were ministering to him.
    - Mat 4:1: Then Jesus was led up by the Spirit into the wilderness to be tempted by the devil.
- observation: 24557
  step: 1.2
  item: strong-enrichment
  kind: enrichment
  text: G3985G peirazo is to make proof or trial of, with good or mischievous intent, and to try or subject to trial, with 1Cor 10:13 cited; Mounce puts the difference between test and temptation in the intent of the one who tries, which fits the question of source in Jam 1:13-14 and the measured trial of 1Cor 10:13. LSJ cites the perfect participle at Heb 4:15.
  basis: read
  grounds: whether with good or mischievous intent; to try, subject to trial, examine
  traces: [24553]
  verses: ["1Cor 10:13", "Gal 6:1", "Heb 2:18", "Heb 4:15", "Jam 1:13", "Jam 1:14"]
  the verses, with their stored structure:
    - 1Cor 10:13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
    - Gal 6:1: Brothers, if anyone is caught in any transgression, you who are spiritual should restore him in a spirit of gentleness. Keep watch on yourself, lest you too be tempted.
    - Heb 2:18: For because he himself has suffered when tempted, he is able to help those who are being tempted.
    - Heb 4:15: For we do not have a high priest who is unable to sympathize with our weaknesses, but one who in every respect has been tempted as we are, yet without sin.
    - Jam 1:13: Let no one say when he is tempted, “I am being tempted by God,” for God cannot be tempted with evil, and he himself tempts no one.
    - Jam 1:14: But each person is tempted when he is lured and enticed by his own desire.
- observation: 24558
  step: 2.1
  item: double-meaning
  kind: face
  text: In Mat 18:7 the surface temptation stands on G4625 skandalon (stumbling block), a noun in the nominative as subject of comes, where elsewhere in the subgroup the same English word stands on G3986G peirasmos.
  basis: read
  grounds: woe to the one by whom the temptation comes
  traces: [24550]
  verses: ["Mat 18:7"]
  the verses, with their stored structure:
    - Mat 18:7: “ Woe to the world for temptations to sin! For it is necessary that temptations come, but woe to the one by whom the temptation comes!
- observation: 24559
  step: 2.1
  item: double-meaning
  kind: face
  text: In Mat 6:13, Mat 26:41, Mar 14:38, Luk 4:13, Luk 11:4, Luk 22:40, 22:46, 1Cor 10:13 (twice) and 1Ti 6:9 the surface temptation stands on G3986G peirasmos, mostly as the object of into after lead, enter or fall, and in 1Cor 10:13 once as subject and once after with.
  basis: read
  grounds: lead us not into temptation; enter into temptation; fall into temptation; with the temptation
  traces: [24551, 24552]
  verses: ["1Cor 10:13", "1Ti 6:9", "Luk 11:4", "Luk 22:40", "Luk 22:46", "Luk 4:13", "Mar 14:38", "Mat 26:41", "Mat 6:13"]
  the verses, with their stored structure:
    - 1Cor 10:13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
    - 1Ti 6:9: But those who desire to be rich fall into temptation, into a snare, into many senseless and harmful desires that plunge people into ruin and destruction.
    - Luk 11:4: and forgive us our sins, for we ourselves forgive everyone who is indebted to us. And lead us not into temptation.”
    - Luk 22:40: And when he came to the place, he said to them, “ Pray that you may not enter into temptation.”
    - Luk 22:46: and he said to them, “ Why are you sleeping? Rise and pray that you may not enter into temptation.”
    - Luk 4:13: And when the devil had ended every temptation, he departed from him until an opportune time.
    - Mar 14:38: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
    - Mat 26:41: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
    - Mat 6:13: And lead us not into temptation, but deliver us from evil.
- observation: 24560
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Mat 6:13 and Luk 11:4 the negator me reaches the verb lead, not the noun: temptation is the place one asks not to be led into. In Mat 6:13 evil stands after but as that from which deliverance is asked; in Luk 11:4 pas (everyone) reaches the debtors forgiven, not temptation.
  basis: read
  grounds: lead us not into temptation, but deliver us from evil; forgive everyone who is indebted to us
  traces: [24551]
  verses: ["Luk 11:4", "Mat 6:13"]
  the verses, with their stored structure:
    - Luk 11:4: and forgive us our sins, for we ourselves forgive everyone who is indebted to us. And lead us not into temptation.”
    - Mat 6:13: And lead us not into temptation, but deliver us from evil.
- observation: 24561
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Luk 22:40 and 22:46 the negator me reaches the infinitive or subjunctive enter, inside the content of the command pray: what is prayed against is entering, with temptation the object of into.
  basis: read
  grounds: Pray that you may not enter into temptation
  traces: [24551]
  verses: ["Luk 22:40", "Luk 22:46"]
  the verses, with their stored structure:
    - Luk 22:40: And when he came to the place, he said to them, “ Pray that you may not enter into temptation.”
    - Luk 22:46: and he said to them, “ Why are you sleeping? Rise and pray that you may not enter into temptation.”
- observation: 24562
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Mat 26:41 and Mar 14:38 the negation sits in the conjunction hina me (G3363, that not) and reaches enter; the adjectives willing and weak that follow are predicates of spirit and flesh in the next clause and do not qualify temptation.
  basis: read
  grounds: that you may not enter into temptation; The spirit indeed is willing, but the flesh is weak
  traces: [24551]
  verses: ["Mar 14:38", "Mat 26:41"]
  the verses, with their stored structure:
    - Mar 14:38: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
    - Mat 26:41: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
- observation: 24563
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Luk 4:13 the adjective pas stands before temptation and counts it as a completed series; devil is the subject of the participle ended, so the noun is the object of his finishing.
  basis: read
  grounds: when the devil had ended every temptation
  traces: [24552]
  verses: ["Luk 4:13"]
  the verses, with their stored structure:
    - Luk 4:13: And when the devil had ended every temptation, he departed from him until an opportune time.
- observation: 24564
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Mat 4:1 and Mar 1:13 the preposition hupo (by) with devil or Satan gives the agent of the passive tempted; wilderness gives the place in both, forty gives the length of days in Mar 1:13, and the adverb then ties Mat 4:1 to what precedes it.
  basis: read
  grounds: to be tempted by the devil; in the wilderness forty days, being tempted by Satan
  traces: [24552]
  verses: ["Mar 1:13", "Mat 4:1"]
  the verses, with their stored structure:
    - Mar 1:13: And he was in the wilderness forty days, being tempted by Satan. And he was with the wild animals, and the angels were ministering to him.
    - Mat 4:1: Then Jesus was led up by the Spirit into the wilderness to be tempted by the devil.
- observation: 24565
  step: 2.1
  item: qualifier
  kind: pairing
  text: In 1Cor 7:5 tempt stands under the conjunction hina me (G3363, so that not); the negator me at the head reaches deprive, except with by agreement limits that deprivation, and again qualifies come together; because of with self-control gives the occasion of the tempting.
  basis: read
  grounds: Do not deprive one another, except perhaps by agreement; come together again; because of your lack of self-control
  traces: [24552]
  verses: ["1Cor 7:5"]
  the verses, with their stored structure:
    - 1Cor 7:5: Do not deprive one another, except perhaps by agreement for a limited time, that you may devote yourselves to prayer; but then come together again, so that Satan may not tempt you because of your lack of self-control.
- observation: 24566
  step: 2.1
  item: qualifier
  kind: pairing
  text: In 1Cor 10:13 the negator ou (no) reaches the noun temptation as subject of overtaken, and ei me (except) with the adjective anthropinos (human, rendered common to man) limits it to what is human.
  basis: read
  grounds: No temptation has overtaken you that is not common to man
  traces: [24551]
  verses: ["1Cor 10:13"]
  the verses, with their stored structure:
    - 1Cor 10:13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
- observation: 24567
  step: 2.1
  item: qualifier
  kind: pairing
  text: In 1Cor 10:13 faithful is predicated of God; the negator ou reaches let, so God does not let the believers be tempted, and beyond with ability bounds the passive tempted; with (sun) the temptation sets the way of escape alongside it.
  basis: read
  grounds: God is faithful, and he will not let you be tempted beyond your ability; with the temptation
  traces: [24551, 24553]
  verses: ["1Cor 10:13"]
  the verses, with their stored structure:
    - 1Cor 10:13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
- observation: 24568
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Gal 6:1 the negator me (lest) reaches tempted itself, in a clause of what to avoid after keep watch on yourself; spiritual qualifies the restorers addressed, not the tempting.
  basis: read
  grounds: you who are spiritual; Keep watch on yourself, lest you too be tempted
  traces: [24553]
  verses: ["Gal 6:1"]
  the verses, with their stored structure:
    - Gal 6:1: Brothers, if anyone is caught in any transgression, you who are spiritual should restore him in a spirit of gentleness. Keep watch on yourself, lest you too be tempted.
- observation: 24569
  step: 2.1
  item: qualifier
  kind: pairing
  text: In 1Th 3:5 the negative adverb meketi (no longer) reaches bear, Paul's not bearing it, and vain (kenos) qualifies labor; neither reaches the verb tempted, whose stored morph sits on tempter (named in the S1 data flag).
  basis: read
  grounds: when I could bear it no longer; our labor would be in vain
  traces: [24552]
  verses: ["1Th 3:5"]
  the verses, with their stored structure:
    - 1Th 3:5: For this reason, when I could bear it no longer, I sent to learn about your faith, for fear that somehow the tempter had tempted you and our labor would be in vain.
- observation: 24570
  step: 2.1
  item: qualifier
  kind: pairing
  text: In 1Ti 6:9 the adjectives many, senseless and harmful qualify desires in the third phrase of the row of into-phrases, not temptation, which stands first in that row without a qualifier of its own.
  basis: read
  grounds: into many senseless and harmful desires
  traces: [24551]
  verses: ["1Ti 6:9"]
  the verses, with their stored structure:
    - 1Ti 6:9: But those who desire to be rich fall into temptation, into a snare, into many senseless and harmful desires that plunge people into ruin and destruction.
- observation: 24571
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Jam 1:13 the negative pronoun medeis is the subject of the command say and reaches the speaker, so the forbidden thing is the saying that names God as the agent of the two passive tempted.
  basis: read
  grounds: Let no one say when he is tempted, I am being tempted by God
  traces: [24553]
  verses: ["Jam 1:13"]
  the verses, with their stored structure:
    - Jam 1:13: Let no one say when he is tempted, “I am being tempted by God,” for God cannot be tempted with evil, and he himself tempts no one.
- observation: 24572
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Jam 1:13 the adjective apeirastos (untemptable, rendered cannot be tempted) with evil is said of God, and oudena (no one) is the object of the active tempts, so the negation falls on the object of God's tempting.
  basis: read
  grounds: God cannot be tempted with evil, and he himself tempts no one
  traces: [24553]
  verses: ["Jam 1:13"]
  the verses, with their stored structure:
    - Jam 1:13: Let no one say when he is tempted, “I am being tempted by God,” for God cannot be tempted with evil, and he himself tempts no one.
- observation: 24573
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Jam 1:14 the pronoun hekastos (each one) is the subject of tempted, and the adjective idios (own) qualifies desire, which hupo (by) makes the agent of the participles lured and enticed.
  basis: read
  grounds: each person is tempted; enticed by his own desire
  traces: [24553]
  verses: ["Jam 1:14"]
  the verses, with their stored structure:
    - Jam 1:14: But each person is tempted when he is lured and enticed by his own desire.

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

- package_chars: 47457
- seconds: 0.01

## How to answer (each item through the Answer command; nothing is written by hand)

- verdict: one observation read for truth: true with why, or repair with why and its actions. Fields: observation (int), verdict (str), why (text).
  Collection-Build.ps1 -Action Answer -Packet 37 -Item verdict -Set 'observation=...','verdict=...','why=...'
- action: one validation action of a repair, under the observation it repairs. Fields: action, and the parameters the packet lists for that action (validation_actions).
  Collection-Build.ps1 -Action Answer -Packet 37 -Item action -Parent <observation> -Set 'action=...','observation=...'
- repair: a repair the code checks ask for on an observation outside the package. Fields: action, and the parameters the packet lists for that action (validation_actions).
  Collection-Build.ps1 -Action Answer -Packet 37 -Item repair -Set 'action=...','observation=...'

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 37
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 37
Then: Collection-Build.ps1 -Action RecordEvidence -Packet 37

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadEvidence",
 "collection": "entice",
 "subgroup": "putting to the test",
 "observations": [
  {
   "observation": 24533,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24534,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24535,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24536,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24537,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24538,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24539,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24540,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24541,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24542,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24543,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24544,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24545,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24546,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24547,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24548,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24550,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24551,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24552,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24553,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24554,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24555,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24556,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24557,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24558,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24559,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24560,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24561,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24562,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24563,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24564,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24565,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24566,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24567,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24568,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24569,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24570,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24571,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24572,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24573,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  }
 ],
 "repairs": []
}
```
