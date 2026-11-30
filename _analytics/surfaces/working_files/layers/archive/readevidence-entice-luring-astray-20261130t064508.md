# ReadEvidence -- entice / luring astray -- step 2.1 -- packet 54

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

2026-11-30T06:45:08Z

## batch

- observations: 40
- left_after_this: 33
- evidence_in_scope: 116
- observations_in_scope: 121

## code_checks

- passes: true
- findings: {"unmarked": [], "no_node": [], "word_missing": [], "traced_dead": [], "duplicate_text": [], "b1_not_traced_by_a_sense": [], "sense_not_traced_by_2_1": [], "older_open": []}

## observations

- observation: 24689
  step: 2.1
  item: qualifier
  kind: pairing
  text: In 1Ki 22:20, 22:22 and 2Ch 18:19, 18:21 the repeated koh or kakah (one thing, another) gives the divided answers of the council to the question who will entice, and gam (also) with succeed and ken (so) reach the commission: the enticing is assured success and ordered done.
  basis: read
  grounds: one said one thing, and another said another; you shall succeed; go out and do so
  traces: [24666]
  verses: ["1Ki 22:20", "1Ki 22:22", "2Ch 18:19", "2Ch 18:21"]
  the verses, with their stored structure:
    - 1Ki 22:20: and the Lord said, ‘ Who will entice Ahab, that he may go up and fall at Ramoth-gilead?’ And one said one thing, and another said another.
    - 1Ki 22:22: And the Lord said to him, ‘ By what means?’ And he said, ‘I will go out, and will be a lying spirit in the mouth of all his prophets.’ And he said, ‘You are to entice him, and you shall succeed; go out and do so.’
    - 2Ch 18:19: And the Lord said, ‘ Who will entice Ahab the king of Israel, that he may go up and fall at Ramoth-gilead?’ And one said one thing, and another said another.
    - 2Ch 18:21: And he said, ‘I will go out, and will be a lying spirit in the mouth of all his prophets.’ And he said, ‘You are to entice him, and you shall succeed; go out and do so.’
- observation: 24690
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Job 34:30 godless (chaneph) qualifies the man who should not reign, three words before the snare word: the snare to the people is that godless ruler.
  basis: read
  grounds: that a godless man should not reign
  traces: [24668]
  verses: ["Job 34:30"]
  the verses, with their stored structure:
    - Job 34:30: that a godless man should not reign, that he should not ensnare the people.
- observation: 24691
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Job 36:18 the negator al, two words after entice, reaches turn aside in the second clause about the ransom; entice itself stands under lest (pen) in the warning, not under that negator.
  basis: read
  grounds: let not the greatness of the ransom turn you aside
  traces: [24665]
  verses: ["Job 36:18"]
  the verses, with their stored structure:
    - Job 36:18: Beware lest wrath entice you into scoffing, and let not the greatness of the ransom turn you aside.
- observation: 24692
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Psa 119:61 the negator lo, right after ensnare, reaches forget in the main clause: though hemmed in by the cords of the wicked, the psalmist does not forget the law.
  basis: read
  grounds: I do not forget your law
  traces: [24668]
  verses: ["Psa 119:61"]
  the verses, with their stored structure:
    - Psa 119:61: Though the cords of the wicked ensnare me, I do not forget your law.
- observation: 24693
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Pro 1:10 sinners (chattaim), right before entice, is its subject, and the negator al, right after, reaches consent: the enticing is conditional and the answer to it is a forbidden assent.
  basis: read
  grounds: if sinners entice you, do not consent
  traces: [24665]
  verses: ["Pro 1:10"]
  the verses, with their stored structure:
    - Pro 1:10: My son, if sinners entice you, do not consent.
- observation: 24694
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Pro 16:29 the negator lo reaches good, four and five words after entices: the way the neighbour is led on is described as not good.
  basis: read
  grounds: leads him in a way that is not good
  traces: [24665]
  verses: ["Pro 16:29"]
  the verses, with their stored structure:
    - Pro 16:29: A man of violence entices his neighbor and leads him in a way that is not good.
- observation: 24695
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Dan 11:32 flattery (chalaqqot, smooth words), right after seduce, gives the means by which the covenant violators are made godless.
  basis: read
  grounds: He shall seduce with flattery
  traces: [24666]
  verses: ["Dan 11:32"]
  the verses, with their stored structure:
    - Dan 11:32: He shall seduce with flattery those who violate the covenant, but the people who know their God shall stand firm and take action.
- observation: 24696
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Jam 1:14 hekastos (each one) is the subject and idios (own) qualifies desire, the agent of enticed: the bait is the person's own desire.
  basis: read
  grounds: each person is tempted; enticed by his own desire
  traces: [24664]
  verses: ["Jam 1:14"]
  the verses, with their stored structure:
    - Jam 1:14: But each person is tempted when he is lured and enticed by his own desire.
- observation: 24697
  step: 2.1
  item: qualifier
  kind: pairing
  text: In 2Pe 2:14 full of adultery and insatiable for sin qualify the eyes of the enticers before the verb, and unsteady (asteriktos) qualifies the souls enticed, right after it.
  basis: read
  grounds: eyes full of adultery, insatiable for sin. They entice unsteady souls
  traces: [24664]
  verses: ["2Pe 2:14"]
  the verses, with their stored structure:
    - 2Pe 2:14: They have eyes full of adultery, insatiable for sin. They entice unsteady souls. They have hearts trained in greed. Accursed children!
- observation: 24698
  step: 2.1
  item: qualifier
  kind: pairing
  text: In 2Pe 2:18 loud boasts (huperogka) give the speech by which they entice, and the word stored on those qualifies the ones enticed as escaping from people in error; the stored code is ontos (really) where the ESV reads barely.
  basis: read
  grounds: speaking loud boasts of folly; those who are barely escaping
  traces: [24664]
  verses: ["2Pe 2:18"]
  the verses, with their stored structure:
    - 2Pe 2:18: For, speaking loud boasts of folly, they entice by sensual passions of the flesh those who are barely escaping from those who live in error.
- observation: 24702
  step: 2.1
  item: entity
  kind: pairing
  text: In Num 25:18 the beguilers are the Midianites, referred to as they, and Cozbi is named with her father and called their sister; Israel is addressed as you, the one beguiled.
  basis: stated
  grounds: with which they beguiled you; Cozbi, the daughter of the chief of Midian, their sister
  traces: [24666]
  verses: ["Num 25:18"]
  the verses, with their stored structure:
    - Num 25:18: for they have harassed you with their wiles, with which they beguiled you in the matter of Peor, and in the matter of Cozbi, the daughter of the chief of Midian, their sister, who was killed on the day of the plague on account of Peor.”
- observation: 24703
  step: 2.1
  item: entity
  kind: pairing
  text: In Deu 13:6 the one who entices is an intimate, named in a list of brother, son, daughter, wife and a friend as close as one's own soul; the hearer is the one enticed.
  basis: stated
  grounds: the wife you embrace or your friend who is as your own soul
  traces: [24665]
  verses: ["Deu 13:6"]
  the verses, with their stored structure:
    - Deu 13:6: “ If your brother, the son of your mother, or your son or your daughter or the wife you embrace or your friend who is as your own soul entices you secretly, saying, ‘Let us go and serve other gods,’ which neither you nor your fathers have known,
- observation: 24704
  step: 2.1
  item: entity
  kind: pairing
  text: In Judg 14:15 Samson's wife is the one told to entice and Samson her husband the one to be enticed; the Philistines who command it are referred to as they.
  basis: stated
  grounds: they said to Samson's wife, Entice your husband
  traces: [24665]
  verses: ["Judg 14:15"]
  the verses, with their stored structure:
    - Judg 14:15: On the fourth day they said to Samson’s wife, “ Entice your husband to tell us what the riddle is, lest we burn you and your father’s house with fire. Have you invited us here to impoverish us?”
- observation: 24705
  step: 2.1
  item: entity
  kind: pairing
  text: In 1Ki 22:20-22 and 2Ch 18:19-20 the Lord is named as the one who asks and commissions, a spirit as the one who offers to entice, and Ahab, king of Israel, as the one to be enticed.
  basis: stated
  grounds: the Lord said, Who will entice Ahab; a spirit came forward and stood before the Lord
  traces: [24666]
  verses: ["1Ki 22:20", "1Ki 22:21", "1Ki 22:22", "2Ch 18:19", "2Ch 18:20"]
  the verses, with their stored structure:
    - 1Ki 22:20: and the Lord said, ‘ Who will entice Ahab, that he may go up and fall at Ramoth-gilead?’ And one said one thing, and another said another.
    - 1Ki 22:21: Then a spirit came forward and stood before the Lord, saying, ‘ I will entice him.’
    - 1Ki 22:22: And the Lord said to him, ‘ By what means?’ And he said, ‘I will go out, and will be a lying spirit in the mouth of all his prophets.’ And he said, ‘You are to entice him, and you shall succeed; go out and do so.’
    - 2Ch 18:19: And the Lord said, ‘ Who will entice Ahab the king of Israel, that he may go up and fall at Ramoth-gilead?’ And one said one thing, and another said another.
    - 2Ch 18:20: Then a spirit came forward and stood before the Lord, saying, ‘ I will entice him.’ And the Lord said to him, ‘ By what means?’
- observation: 24706
  step: 2.1
  item: entity
  kind: pairing
  text: In Job 31:9 a woman is named as what the heart is drawn toward, and the neighbour as the one at whose door Job would have lain in wait; Job is the speaker whose heart is in question.
  basis: stated
  grounds: enticed toward a woman; at my neighbor's door
  traces: [24667]
  verses: ["Job 31:9"]
  the verses, with their stored structure:
    - Job 31:9: “ If my heart has been enticed toward a woman, and I have lain in wait at my neighbor’s door,
- observation: 24707
  step: 2.1
  item: entity
  kind: pairing
  text: In Job 34:30 a man (adam), marked godless, is the one who should not reign, and the people are those he would be a snare to.
  basis: stated
  grounds: that a godless man should not reign
  traces: [24668]
  verses: ["Job 34:30"]
  the verses, with their stored structure:
    - Job 34:30: that a godless man should not reign, that he should not ensnare the people.
- observation: 24708
  step: 2.1
  item: entity
  kind: pairing
  text: In Pro 16:29 a man (ish) of violence is the one who entices and his neighbour the one enticed and led.
  basis: stated
  grounds: A man of violence entices his neighbor
  traces: [24665]
  verses: ["Pro 16:29"]
  the verses, with their stored structure:
    - Pro 16:29: A man of violence entices his neighbor and leads him in a way that is not good.
- observation: 24709
  step: 2.1
  item: entity
  kind: pairing
  text: In Dan 11:32 God is named as the one the steadfast people know, set after but against the covenant violators whom the king makes godless with flattery.
  basis: stated
  grounds: the people who know their God shall stand firm
  traces: [24666]
  verses: ["Dan 11:32"]
  the verses, with their stored structure:
    - Dan 11:32: He shall seduce with flattery those who violate the covenant, but the people who know their God shall stand firm and take action.
- observation: 24710
  step: 2.1
  item: direction
  kind: relation
  text: In Num 25:18 the direction runs from the Midianites to Israel: they beguiled you, the harassing and the deceit both coming from them, with Cozbi named among them.
  basis: stated
  grounds: they have harassed you with their wiles, with which they beguiled you
  traces: [24666]
  verses: ["Num 25:18"]
  the verses, with their stored structure:
    - Num 25:18: for they have harassed you with their wiles, with which they beguiled you in the matter of Peor, and in the matter of Cozbi, the daughter of the chief of Midian, their sister, who was killed on the day of the plague on account of Peor.”
- observation: 24711
  step: 2.1
  item: direction
  kind: relation
  text: In Deu 13:6 the direction runs from an intimate to the hearer, in secret, toward other gods; the closeness of the enticer is what the list stresses.
  basis: read
  grounds: your friend who is as your own soul entices you secretly
  traces: [24665]
  verses: ["Deu 13:6"]
  the verses, with their stored structure:
    - Deu 13:6: “ If your brother, the son of your mother, or your son or your daughter or the wife you embrace or your friend who is as your own soul entices you secretly, saying, ‘Let us go and serve other gods,’ which neither you nor your fathers have known,
- observation: 24712
  step: 2.1
  item: direction
  kind: relation
  text: In Judg 14:15 the direction runs in two steps: from the Philistines, by threat, to Samson's wife, and from her, by coaxing, to Samson.
  basis: read
  grounds: Entice your husband to tell us what the riddle is, lest we burn you
  traces: [24665]
  verses: ["Judg 14:15"]
  the verses, with their stored structure:
    - Judg 14:15: On the fourth day they said to Samson’s wife, “ Entice your husband to tell us what the riddle is, lest we burn you and your father’s house with fire. Have you invited us here to impoverish us?”
- observation: 24713
  step: 2.1
  item: direction
  kind: relation
  text: In 1Ki 22:20-22 and 2Ch 18:19-20 the direction runs from the Lord's question and commission, through a spirit who goes out, to Ahab through his prophets' mouths.
  basis: read
  grounds: Who will entice Ahab; I will entice him; You are to entice him
  traces: [24666]
  verses: ["1Ki 22:20", "1Ki 22:21", "1Ki 22:22", "2Ch 18:19", "2Ch 18:20"]
  the verses, with their stored structure:
    - 1Ki 22:20: and the Lord said, ‘ Who will entice Ahab, that he may go up and fall at Ramoth-gilead?’ And one said one thing, and another said another.
    - 1Ki 22:21: Then a spirit came forward and stood before the Lord, saying, ‘ I will entice him.’
    - 1Ki 22:22: And the Lord said to him, ‘ By what means?’ And he said, ‘I will go out, and will be a lying spirit in the mouth of all his prophets.’ And he said, ‘You are to entice him, and you shall succeed; go out and do so.’
    - 2Ch 18:19: And the Lord said, ‘ Who will entice Ahab the king of Israel, that he may go up and fall at Ramoth-gilead?’ And one said one thing, and another said another.
    - 2Ch 18:20: Then a spirit came forward and stood before the Lord, saying, ‘ I will entice him.’ And the Lord said to him, ‘ By what means?’
- observation: 24714
  step: 2.1
  item: direction
  kind: relation
  text: In Job 31:9 the direction runs from Job's heart toward a woman, the heart being drawn, and then outward to his neighbour's door in the act of lying in wait.
  basis: read
  grounds: my heart has been enticed toward a woman, and I have lain in wait
  traces: [24667]
  verses: ["Job 31:9"]
  the verses, with their stored structure:
    - Job 31:9: “ If my heart has been enticed toward a woman, and I have lain in wait at my neighbor’s door,
- observation: 24715
  step: 2.1
  item: direction
  kind: relation
  text: In Job 34:30 the direction runs from a godless ruler to the people under him, for whom his reign would be a snare.
  basis: read
  grounds: that he should not ensnare the people
  traces: [24668]
  verses: ["Job 34:30"]
  the verses, with their stored structure:
    - Job 34:30: that a godless man should not reign, that he should not ensnare the people.
- observation: 24716
  step: 2.1
  item: direction
  kind: relation
  text: In Pro 16:29 the direction runs from the man of violence to his neighbour, first in enticing and then in leading him onto the way.
  basis: stated
  grounds: entices his neighbor and leads him
  traces: [24665]
  verses: ["Pro 16:29"]
  the verses, with their stored structure:
    - Pro 16:29: A man of violence entices his neighbor and leads him in a way that is not good.
- observation: 24717
  step: 2.1
  item: direction
  kind: relation
  text: In Dan 11:32 the direction runs from the king to the covenant violators by flattery, while the people who know God are set apart from that movement.
  basis: read
  grounds: seduce with flattery those who violate the covenant
  traces: [24666]
  verses: ["Dan 11:32"]
  the verses, with their stored structure:
    - Dan 11:32: He shall seduce with flattery those who violate the covenant, but the people who know their God shall stand firm and take action.
- observation: 24718
  step: 2.1
  item: pairing
  kind: pairing
  text: In Judg 16:5 humble (anah, afflict), six words after seduce, is the end the lords name for the seducing: to find the means to overpower and bind Samson in order to subdue him.
  basis: read
  grounds: that we may bind him to humble him
  traces: [24665]
  verses: ["Judg 16:5"]
  the verses, with their stored structure:
    - Judg 16:5: And the lords of the Philistines came up to her and said to her, “ Seduce him, and see where his great strength lies, and by what means we may overpower him, that we may bind him to humble him. And we will each give you 1,100 pieces of silver.”
- observation: 24719
  step: 2.1
  item: pairing
  kind: pairing
  text: In 2Pe 2:14 accursed (katara, curse), seven words after entice, closes the verse as the name given to the enticers, children of curse, after the list of what fills their eyes and hearts.
  basis: read
  grounds: They entice unsteady souls; Accursed children
  traces: [24664]
  verses: ["2Pe 2:14"]
  the verses, with their stored structure:
    - 2Pe 2:14: They have eyes full of adultery, insatiable for sin. They entice unsteady souls. They have hearts trained in greed. Accursed children!
- observation: 24720
  step: 2.1
  item: pairing
  kind: pairing
  text: In 2Pe 2:14 adultery (moichalis), three words before entice, fills the eyes of those who entice: the enticers are described by a desire already at work in them before the act of enticing is named.
  basis: read
  grounds: They have eyes full of adultery
  traces: [24664]
  verses: ["2Pe 2:14"]
  the verses, with their stored structure:
    - 2Pe 2:14: They have eyes full of adultery, insatiable for sin. They entice unsteady souls. They have hearts trained in greed. Accursed children!
- observation: 24721
  step: 2.1
  item: pairing
  kind: pairing
  text: In Job 36:18 wrath (chemah), right before entice, is its subject: the warning is that wrath itself may incite Job into scoffing.
  basis: stated
  grounds: Beware lest wrath entice you into scoffing
  traces: [24665]
  verses: ["Job 36:18"]
  the verses, with their stored structure:
    - Job 36:18: Beware lest wrath entice you into scoffing, and let not the greatness of the ransom turn you aside.
- observation: 24722
  step: 2.1
  item: pairing
  kind: pairing
  text: In Judg 14:15 burn (saraph), four words after entice, is the Philistines' threat against the wife and her father's house: the command to entice is backed by a threat of fire.
  basis: read
  grounds: Entice your husband; lest we burn you and your father's house with fire
  traces: [24665]
  verses: ["Judg 14:15"]
  the verses, with their stored structure:
    - Judg 14:15: On the fourth day they said to Samson’s wife, “ Entice your husband to tell us what the riddle is, lest we burn you and your father’s house with fire. Have you invited us here to impoverish us?”
- observation: 24723
  step: 2.1
  item: pairing
  kind: pairing
  text: In 2Pe 2:18 error (plane, wandering), eight words after entice, names the way of life those enticed are escaping from: the enticing draws them back toward the people living in it.
  basis: read
  grounds: those who are barely escaping from those who live in error
  traces: [24664]
  verses: ["2Pe 2:18"]
  the verses, with their stored structure:
    - 2Pe 2:18: For, speaking loud boasts of folly, they entice by sensual passions of the flesh those who are barely escaping from those who live in error.
- observation: 24724
  step: 2.1
  item: pairing
  kind: pairing
  text: In 2Pe 2:18 loud boasts (huperogka, swollen words), two words before entice, are the speech that goes with the enticing, words of folly set beside the bait of the flesh.
  basis: read
  grounds: speaking loud boasts of folly, they entice
  traces: [24664]
  verses: ["2Pe 2:18"]
  the verses, with their stored structure:
    - 2Pe 2:18: For, speaking loud boasts of folly, they entice by sensual passions of the flesh those who are barely escaping from those who live in error.
- observation: 24725
  step: 2.1
  item: pairing
  kind: pairing
  text: In Judg 14:15 invited (qara, call), eight words after entice, is in the accusing question of the Philistines to the wife, that the feast invitation was to strip them; the call stands as the grievance behind the demand.
  basis: read
  grounds: Have you invited us here to impoverish us
  traces: [24665]
  verses: ["Judg 14:15"]
  the verses, with their stored structure:
    - Judg 14:15: On the fourth day they said to Samson’s wife, “ Entice your husband to tell us what the riddle is, lest we burn you and your father’s house with fire. Have you invited us here to impoverish us?”
- observation: 24726
  step: 2.1
  item: pairing
  kind: pairing
  text: In Num 25:18 chief (nasi), six words after beguiled, names Cozbi's father as a leader of Midian: the beguiling is tied to a woman of a ruling house.
  basis: read
  grounds: Cozbi, the daughter of the chief of Midian
  traces: [24666]
  verses: ["Num 25:18"]
  the verses, with their stored structure:
    - Num 25:18: for they have harassed you with their wiles, with which they beguiled you in the matter of Peor, and in the matter of Cozbi, the daughter of the chief of Midian, their sister, who was killed on the day of the plague on account of Peor.”
- observation: 24727
  step: 2.1
  item: pairing
  kind: pairing
  text: In Deu 13:6 and Job 31:27 secretly (seter, hiding place) stands right beside the entice word, after it in Deuteronomy and before it in Job: in both the enticing goes on hidden, by an intimate's whisper or in the heart.
  basis: read
  grounds: entices you secretly; my heart has been secretly enticed
  traces: [24665, 24667]
  verses: ["Deu 13:6", "Job 31:27"]
  the verses, with their stored structure:
    - Deu 13:6: “ If your brother, the son of your mother, or your son or your daughter or the wife you embrace or your friend who is as your own soul entices you secretly, saying, ‘Let us go and serve other gods,’ which neither you nor your fathers have known,
    - Job 31:27: and my heart has been secretly enticed, and my mouth has kissed my hand,
- observation: 24728
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 1:10 consent (abah, be willing), two words after entice and under the negator al, is the son's answer the verse forbids: the enticing is met by withholding willingness.
  basis: read
  grounds: if sinners entice you, do not consent
  traces: [24665]
  verses: ["Pro 1:10"]
  the verses, with their stored structure:
    - Pro 1:10: My son, if sinners entice you, do not consent.
- observation: 24730
  step: 2.1
  item: pairing
  kind: pairing
  text: In 1Ki 22:22 and 2Ch 18:21 lying (sheqer), six words before entice, qualifies the spirit in the prophets' mouths: the means of the enticing is falsehood spoken through prophets. WordNet pairs beguiled with beguile in this collection; these verses do not show it, and in Num 25:18 the cognate wiles (nekel) stands untagged.
  basis: read
  grounds: will be a lying spirit in the mouth of all his prophets; You are to entice him
  traces: [24666]
  verses: ["1Ki 22:22", "2Ch 18:21"]
  the verses, with their stored structure:
    - 1Ki 22:22: And the Lord said to him, ‘ By what means?’ And he said, ‘I will go out, and will be a lying spirit in the mouth of all his prophets.’ And he said, ‘You are to entice him, and you shall succeed; go out and do so.’
    - 2Ch 18:21: And he said, ‘I will go out, and will be a lying spirit in the mouth of all his prophets.’ And he said, ‘You are to entice him, and you shall succeed; go out and do so.’
- observation: 24731
  step: 2.1
  item: pairing
  kind: pairing
  text: In Jam 1:14 desire (epithumia), three words after enticed, is the agent by hupo: the bait that takes the person is his own desire. The WordNet control pairs entice with tempt, a pairing inside this collection, which this verse shows.
  basis: read
  grounds: lured and enticed by his own desire
  traces: [24664]
  verses: ["Jam 1:14"]
  the verses, with their stored structure:
    - Jam 1:14: But each person is tempted when he is lured and enticed by his own desire.
- observation: 24732
  step: 2.1
  item: pairing
  kind: pairing
  text: In 2Pe 2:18 passions (epithumiai), two words after entice, are the bait the false teachers use, desires of the flesh offered to those just escaping.
  basis: read
  grounds: they entice by sensual passions of the flesh
  traces: [24664]
  verses: ["2Pe 2:18"]
  the verses, with their stored structure:
    - 2Pe 2:18: For, speaking loud boasts of folly, they entice by sensual passions of the flesh those who are barely escaping from those who live in error.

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

- package_chars: 45071
- seconds: 0.02

## How to answer (each item through the Answer command; nothing is written by hand)

- verdict: one observation read for truth: true with why, or repair with why and its actions. Fields: observation (int), verdict (str), why (text).
  Collection-Build.ps1 -Action Answer -Packet 54 -Item verdict -Set 'observation=...','verdict=...','why=...'
- action: one validation action of a repair, under the observation it repairs. Fields: action, and the parameters the packet lists for that action (validation_actions).
  Collection-Build.ps1 -Action Answer -Packet 54 -Item action -Parent <observation> -Set 'action=...','observation=...'
- repair: a repair the code checks ask for on an observation outside the package. Fields: action, and the parameters the packet lists for that action (validation_actions).
  Collection-Build.ps1 -Action Answer -Packet 54 -Item repair -Set 'action=...','observation=...'

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 54
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 54
Then: Collection-Build.ps1 -Action RecordEvidence -Packet 54

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadEvidence",
 "collection": "entice",
 "subgroup": "luring astray",
 "observations": [
  {
   "observation": 24689,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24690,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24691,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24692,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24693,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24694,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24695,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24696,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24697,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24698,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24702,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24703,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24704,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24705,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24706,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24707,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24708,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24709,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24710,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24711,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24712,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24713,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24714,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24715,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24716,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24717,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24718,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24719,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24720,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24721,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24722,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24723,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24724,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24725,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24726,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24727,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24728,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24730,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24731,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24732,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  }
 ],
 "repairs": []
}
```
