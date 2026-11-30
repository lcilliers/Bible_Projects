# ReadEvidence -- entice / putting to the test -- step 2.1 -- packet 39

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

2026-11-30T06:24:17Z

## batch

- observations: 18
- left_after_this: 0
- evidence_in_scope: 99
- observations_in_scope: 102

## code_checks

- passes: true
- findings: {"unmarked": [], "no_node": [], "word_missing": [], "traced_dead": [], "duplicate_text": [], "b1_not_traced_by_a_sense": [], "sense_not_traced_by_2_1": [], "older_open": []}

## observations

- observation: 24614
  step: 2.1
  item: pairing
  kind: pairing
  text: In 1Ti 6:9 rich (plouteo, to be rich), three words before temptation, is the infinitive object of the wishing that marks those who fall; riches are what is wished, temptation where the wishers land.
  basis: read
  grounds: those who desire to be rich fall into temptation
  traces: [24551]
  verses: ["1Ti 6:9"]
  the verses, with their stored structure:
    - 1Ti 6:9: But those who desire to be rich fall into temptation, into a snare, into many senseless and harmful desires that plunge people into ruin and destruction.
- observation: 24615
  step: 2.1
  item: pairing
  kind: pairing
  text: In Mat 6:13 deliver (rhuomai), two words after temptation, is the second petition, set against not being brought into temptation by but: rescue from evil after the plea about entry.
  basis: read
  grounds: lead us not into temptation, but deliver us from evil
  traces: [24551]
  verses: ["Mat 6:13"]
  the verses, with their stored structure:
    - Mat 6:13: And lead us not into temptation, but deliver us from evil.
- observation: 24616
  step: 2.1
  item: pairing
  kind: pairing
  text: In Heb 2:18 help (boetheo), between the two tempted, is what Jesus is able to give: the one who was tempted helps those now being tempted, the help resting on his own having been tempted.
  basis: read
  grounds: he is able to help those who are being tempted
  traces: [24553]
  verses: ["Heb 2:18"]
  the verses, with their stored structure:
    - Heb 2:18: For because he himself has suffered when tempted, he is able to help those who are being tempted.
- observation: 24618
  step: 2.1
  item: pairing
  kind: pairing
  text: In 1Cor 7:5 self-control (akrasia, here its lack), four words after tempt, is governed by because of (dia): the lack of self-control is given as the opening through which Satan would tempt.
  basis: read
  grounds: Satan may not tempt you because of your lack of self-control
  traces: [24552]
  verses: ["1Cor 7:5"]
  the verses, with their stored structure:
    - 1Cor 7:5: Do not deprive one another, except perhaps by agreement for a limited time, that you may devote yourselves to prayer; but then come together again, so that Satan may not tempt you because of your lack of self-control.
- observation: 24619
  step: 2.1
  item: pairing
  kind: pairing
  text: In Mar 1:13 ministering (diakoneo, imperfect), nine words after tempted, has the angels as subject and Jesus as object; it stands in a later clause beside the wild animals, both in the setting of the forty days.
  basis: read
  grounds: being tempted by Satan; the angels were ministering to him
  traces: [24552]
  verses: ["Mar 1:13"]
  the verses, with their stored structure:
    - Mar 1:13: And he was in the wilderness forty days, being tempted by Satan. And he was with the wild animals, and the angels were ministering to him.
- observation: 24620
  step: 2.1
  item: pairing
  kind: pairing
  text: In Mat 18:7 the word stored as sin, two before temptations, is the first skandalon of the verse (G4625), which the ESV renders temptations to sin; the pairing with the collection sin rests on that rendering, not on a sin word.
  basis: read
  grounds: Woe to the world for temptations to sin
  traces: [24550]
  verses: ["Mat 18:7"]
  the verses, with their stored structure:
    - Mat 18:7: “ Woe to the world for temptations to sin! For it is necessary that temptations come, but woe to the one by whom the temptation comes!
- observation: 24621
  step: 2.1
  item: pairing
  kind: pairing
  text: In Luk 11:4 sins (hamartia), thirteen words before temptation, are what is asked to be forgiven in the first petition; the petition about temptation follows after the stated forgiving of debtors.
  basis: read
  grounds: forgive us our sins; And lead us not into temptation
  traces: [24551]
  verses: ["Luk 11:4"]
  the verses, with their stored structure:
    - Luk 11:4: and forgive us our sins, for we ourselves forgive everyone who is indebted to us. And lead us not into temptation.”
- observation: 24622
  step: 2.1
  item: pairing
  kind: pairing
  text: In Heb 4:15 sin (hamartia), three words after tempted, follows the preposition without (choris) and bounds the high priest's having been tempted: tempted as others are, with sin absent.
  basis: read
  grounds: tempted as we are, yet without sin
  traces: [24553]
  verses: ["Heb 4:15"]
  the verses, with their stored structure:
    - Heb 4:15: For we do not have a high priest who is unable to sympathize with our weaknesses, but one who in every respect has been tempted as we are, yet without sin.
- observation: 24623
  step: 2.1
  item: pairing
  kind: pairing
  text: In 1Cor 10:13 dunamai appears twice after tempted: as ability, the measure beyond which God will not let the tempting go, and as able, the capacity to endure that the way out serves.
  basis: read
  grounds: tempted beyond your ability; that you may be able to endure it
  traces: [24551, 24553]
  verses: ["1Cor 10:13"]
  the verses, with their stored structure:
    - 1Cor 10:13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
- observation: 24624
  step: 2.1
  item: pairing
  kind: pairing
  text: In Heb 2:18 able (dunamai), right after the first tempted, is said of Jesus: because he suffered in being tempted he is able to help, so the ability rests on his own tempting.
  basis: read
  grounds: has suffered when tempted, he is able to help
  traces: [24553]
  verses: ["Heb 2:18"]
  the verses, with their stored structure:
    - Heb 2:18: For because he himself has suffered when tempted, he is able to help those who are being tempted.
- observation: 24625
  step: 2.1
  item: pairing
  kind: pairing
  text: In Gal 6:1 caught (prolambano, overtaken, aorist passive), seventeen words before tempted, is said of the one in transgression; tempted at the end is said of the restorer, so the verse sets one caught beside one who may yet be tempted.
  basis: read
  grounds: if anyone is caught in any transgression; lest you too be tempted
  traces: [24553]
  verses: ["Gal 6:1"]
  the verses, with their stored structure:
    - Gal 6:1: Brothers, if anyone is caught in any transgression, you who are spiritual should restore him in a spirit of gentleness. Keep watch on yourself, lest you too be tempted.
- observation: 24626
  step: 2.1
  item: pairing
  kind: pairing
  text: In Mat 26:41, Mar 14:38, Luk 22:40 and 22:46 pray (proseuchomai, imperative), four or five words before temptation, governs the clause about not entering it: the content of the prayer commanded is the avoidance of entry.
  basis: read
  grounds: pray that you may not enter into temptation
  traces: [24551]
  verses: ["Luk 22:40", "Luk 22:46", "Mar 14:38", "Mat 26:41"]
  the verses, with their stored structure:
    - Luk 22:40: And when he came to the place, he said to them, “ Pray that you may not enter into temptation.”
    - Luk 22:46: and he said to them, “ Why are you sleeping? Rise and pray that you may not enter into temptation.”
    - Mar 14:38: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
    - Mat 26:41: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
- observation: 24627
  step: 2.1
  item: pairing
  kind: pairing
  text: In 1Cor 7:5 prayer (proseuche), seven words before tempt, is the purpose of the agreed time apart; the tempting by Satan is what follows if that time is not ended, so prayer and tempt sit in successive clauses.
  basis: read
  grounds: that you may devote yourselves to prayer; so that Satan may not tempt you
  traces: [24552]
  verses: ["1Cor 7:5"]
  the verses, with their stored structure:
    - 1Cor 7:5: Do not deprive one another, except perhaps by agreement for a limited time, that you may devote yourselves to prayer; but then come together again, so that Satan may not tempt you because of your lack of self-control.
- observation: 24628
  step: 2.1
  item: pairing
  kind: pairing
  text: In 1Cor 10:13 provide (poieo, make, future), two words after the second temptation, has God as subject and the way out as object: what God will make together with the temptation.
  basis: read
  grounds: with the temptation he will also provide the way of escape
  traces: [24551, 24553]
  verses: ["1Cor 10:13"]
  the verses, with their stored structure:
    - 1Cor 10:13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
- observation: 24629
  step: 2.1
  item: pairing
  kind: pairing
  text: In Mat 18:7 woe (ouai) frames the stumbling blocks twice: first said to the world, five words before the plural, then to the person through whom the singular comes, three words before it.
  basis: read
  grounds: Woe to the world for temptations to sin; woe to the one by whom the temptation comes
  traces: [24550]
  verses: ["Mat 18:7"]
  the verses, with their stored structure:
    - Mat 18:7: “ Woe to the world for temptations to sin! For it is necessary that temptations come, but woe to the one by whom the temptation comes!
- observation: 24630
  step: 2.1
  item: pairing
  kind: pairing
  text: In Mat 26:41 and Mar 14:38 watch (gregoreo, imperative) opens the verse, six or seven words before temptation, and is paired with pray: both commands govern the clause about not entering temptation.
  basis: read
  grounds: Watch and pray that you may not enter into temptation
  traces: [24551]
  verses: ["Mar 14:38", "Mat 26:41"]
  the verses, with their stored structure:
    - Mar 14:38: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
    - Mat 26:41: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
- observation: 24631
  step: 2.1
  item: pairing
  kind: pairing
  text: In Gal 6:1 watch is a different word, skopeo (look to, participle), five words before tempted, with yourself as object: the restorer is to look to himself, and lest you too be tempted gives what the looking guards against.
  basis: read
  grounds: Keep watch on yourself, lest you too be tempted
  traces: [24553]
  verses: ["Gal 6:1"]
  the verses, with their stored structure:
    - Gal 6:1: Brothers, if anyone is caught in any transgression, you who are spiritual should restore him in a spirit of gentleness. Keep watch on yourself, lest you too be tempted.
- observation: 24549
  step: older (lexical)
  item: null
  kind: data-error
  text: In 1Th 3:5 the occurrence stored for the ESV word tempted carries the morph V-PAP-NSM, a present active participle that fits the tempter, while the verb rendered had tempted is a finite past form: the morph of one word appears to stand on the other.
  basis: read
  grounds: the tempter had tempted you
  traces: []
  verses: ["1Th 3:5"]
  the verses, with their stored structure:
    - 1Th 3:5: For this reason, when I could bear it no longer, I sent to learn about your faith, for fear that somehow the tempter had tempted you and our labor would be in vain.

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

- package_chars: 34279
- seconds: 0.02

## How to answer (each item through the Answer command; nothing is written by hand)

- verdict: one observation read for truth: true with why, or repair with why and its actions. Fields: observation (int), verdict (str), why (text).
  Collection-Build.ps1 -Action Answer -Packet 39 -Item verdict -Set 'observation=...','verdict=...','why=...'
- action: one validation action of a repair, under the observation it repairs. Fields: action, and the parameters the packet lists for that action (validation_actions).
  Collection-Build.ps1 -Action Answer -Packet 39 -Item action -Parent <observation> -Set 'action=...','observation=...'
- repair: a repair the code checks ask for on an observation outside the package. Fields: action, and the parameters the packet lists for that action (validation_actions).
  Collection-Build.ps1 -Action Answer -Packet 39 -Item repair -Set 'action=...','observation=...'

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 39
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 39
Then: Collection-Build.ps1 -Action RecordEvidence -Packet 39

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadEvidence",
 "collection": "entice",
 "subgroup": "putting to the test",
 "observations": [
  {
   "observation": 24614,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24615,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24616,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24618,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24619,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24620,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24621,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24622,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24623,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24624,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24625,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24626,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24627,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24628,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24629,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24630,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24631,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24549,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  }
 ],
 "repairs": []
}
```
