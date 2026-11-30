# ReadEvidence -- harden / hardening -- step 2.1 -- packet 20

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

2026-11-30T05:25:24Z

## batch

- observations: 40
- left_after_this: 78
- evidence_in_scope: 160
- observations_in_scope: 166

## code_checks

- passes: true
- findings: {"unmarked": [], "no_node": [], "word_missing": [], "traced_dead": [], "duplicate_text": [], "b1_not_traced_by_a_sense": [], "sense_not_traced_by_2_1": [], "older_open": []}

## observations

- observation: 24428
  step: 2.1
  item: qualifier
  kind: pairing
  text: In the Exodus plague verses (Exo 4:21, Exo 7:13, Exo 7:22, Exo 8:15, Exo 8:19, Exo 9:12, Exo 9:35, Exo 10:20, Exo 10:27, Exo 11:10) and in Deu 2:30 the negator H3808 does not reach the hardening verb: it stands after it, or before it in Deu 2:30, and reaches the next verb, listen or let go, or would and pass by. The hardening clause itself carries no qualifier; in Exo 7:22 the adverb stored with magicians reaches their doing the same.
  basis: read
  grounds: and he would not listen to them; and he did not let the people of Israel go
  traces: [24415]
  verses: ["Deu 2:30", "Exo 10:20", "Exo 10:27", "Exo 11:10", "Exo 4:21", "Exo 7:13", "Exo 7:22", "Exo 8:15", "Exo 8:19", "Exo 9:12", "Exo 9:35"]
  the verses, with their stored structure:
    - Deu 2:30: But Sihon the king of Heshbon would not let us pass by him, for the Lord your God hardened his spirit and made his heart obstinate, that he might give him into your hand, as he is this day.
    - Exo 10:20: But the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go.
    - Exo 10:27: But the Lord hardened Pharaoh’s heart, and he would not let them go.
    - Exo 11:10: Moses and Aaron did all these wonders before Pharaoh, and the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go out of his land.
    - Exo 4:21: And the Lord said to Moses, “ When you go back to Egypt, see that you do before Pharaoh all the miracles that I have put in your power. But I will harden his heart, so that he will not let the people go.
    - Exo 7:13: Still Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 7:22: But the magicians of Egypt did the same by their secret arts. So Pharaoh’s heart remained hardened, and he would not listen to them, as the Lord had said.
    - Exo 8:15: But when Pharaoh saw that there was a respite, he hardened his heart and would not listen to them, as the Lord had said.
    - Exo 8:19: Then the magicians said to Pharaoh, “ This is the finger of God.” But Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 9:12: But the Lord hardened the heart of Pharaoh, and he did not listen to them, as the Lord had spoken to Moses.
    - Exo 9:35: So the heart of Pharaoh was hardened, and he did not let the people of Israel go, just as the Lord had spoken through Moses.
- observation: 24429
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Exo 8:32 the hardening is qualified by this time also, the adverb H1571 with the phrase of the time, marking it as a repeat of Exo 8:15; the negator after it reaches let go, not the hardening.
  basis: read
  grounds: But Pharaoh hardened his heart this time also
  traces: [24415]
  verses: ["Exo 8:32"]
  the verses, with their stored structure:
    - Exo 8:32: But Pharaoh hardened his heart this time also, and did not let the people go.
- observation: 24430
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Exo 9:7 two negators stand on either side of the hardening and neither reaches it: the one before, with one, reaches dead (not one of the livestock died), and the one after reaches let go; the verb of hardening has no qualifier.
  basis: read
  grounds: not one of the livestock of Israel was dead; and he did not let the people go
  traces: [24415]
  verses: ["Exo 9:7"]
  the verses, with their stored structure:
    - Exo 9:7: And Pharaoh sent, and behold, not one of the livestock of Israel was dead. But the heart of Pharaoh was hardened, and he did not let the people go.
- observation: 24431
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Exo 14:4, Exo 14:8 and Exo 14:17 the word stored as an adjective, H0310A after, follows the hardening and gives the direction of the pursuit that results from it (after them, after the people of Israel); in Exo 14:4 the adverb so reaches they did, the obedience of Israel, and not the hardening.
  basis: read
  grounds: and he will pursue them; And they did so; so that they shall go in after them
  traces: [24415]
  verses: ["Exo 14:17", "Exo 14:4", "Exo 14:8"]
  the verses, with their stored structure:
    - Exo 14:17: And I will harden the hearts of the Egyptians so that they shall go in after them, and I will get glory over Pharaoh and all his host, his chariots, and his horsemen.
    - Exo 14:4: And I will harden Pharaoh’s heart, and he will pursue them, and I will get glory over Pharaoh and all his host, and the Egyptians shall know that I am the Lord.” And they did so.
    - Exo 14:8: And the Lord hardened the heart of Pharaoh king of Egypt, and he pursued the people of Israel while the people of Israel were going out defiantly.
- observation: 24432
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Deu 15:7 the negator H3808 stands before the verb and reaches it: the hardening is forbidden; a second negator, stored with shut, reaches the shutting of the hand; the adjective poor, before and after, qualifies the brother against whom the heart is not to be made firm.
  basis: read
  grounds: you shall not harden your heart or shut your hand against your poor brother
  traces: [24415]
  verses: ["Deu 15:7"]
  the verses, with their stored structure:
    - Deu 15:7: “ If among you, one of your brothers should become poor, in any of your towns within your land that the Lord your God is giving you, you shall not harden your heart or shut your hand against your poor brother,
- observation: 24433
  step: 2.1
  item: qualifier
  kind: pairing
  text: In 2Ch 36:13 the adverb also opens the verse and reaches rebelled, adding the revolt against Nebuchadnezzar to what the king had done before; the hardening later in the verse has no qualifier and is set beside stiffening the neck.
  basis: read
  grounds: He also rebelled against King Nebuchadnezzar
  traces: [24415]
  verses: ["2Ch 36:13"]
  the verses, with their stored structure:
    - 2Ch 36:13: He also rebelled against King Nebuchadnezzar, who had made him swear by God. He stiffened his neck and hardened his heart against turning to the Lord, the God of Israel.
- observation: 24434
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Job 9:4 the adjectives wise and mighty stand before the hardening and qualify God, wise in heart and mighty in strength; the one who hardened himself against him is another, the unnamed who of the question, and his verb has no qualifier.
  basis: read
  grounds: He is wise in heart and mighty in strength
  traces: [24415]
  verses: ["Job 9:4"]
  the verses, with their stored structure:
    - Job 9:4: He is wise in heart and mighty in strength — who has hardened himself against him, and succeeded?—
- observation: 24435
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Psa 95:8 and its citations in Heb 3:8, Heb 3:15 and Heb 4:7 the negator stands directly before the verb and reaches it, making a prohibition; in Hebrews the adverb today is set before it (twice in Heb 4:7, with again opening the verse), and in Heb 3:8 the adjective stored as wilderness gives the place of the rebellion.
  basis: read
  grounds: do not harden your hearts; Today, if you hear his voice; on the day of testing in the wilderness
  traces: [24415]
  verses: ["Heb 3:15", "Heb 3:8", "Heb 4:7", "Psa 95:8"]
  the verses, with their stored structure:
    - Heb 3:15: As it is said, “ Today, if you hear his voice, do not harden your hearts as in the rebellion.”
    - Heb 3:8: do not harden your hearts as in the rebellion, on the day of testing in the wilderness,
    - Heb 4:7: again he appoints a certain day, “ Today,” saying through David so long afterward, in the words already quoted, “ Today, if you hear his voice, do not harden your hearts.”
    - Psa 95:8: do not harden your hearts, as at Meribah, as on the day at Massah in the wilderness,
- observation: 24436
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Heb 3:13 the qualifiers of time, each day and today, reach the exhortation, not the hardening: exhort one another daily while it is called today; the passive hardening comes in the purpose clause after them, with its means named.
  basis: read
  grounds: But exhort one another; as long as it is called
  traces: [24415]
  verses: ["Heb 3:13"]
  the verses, with their stored structure:
    - Heb 3:13: But exhort one another every day, as long as it is called “ today,” that none of you may be hardened by the deceitfulness of sin.
- observation: 24437
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Mar 6:52 and Mar 8:17 the negators stand before the hardened hearts and reach the verbs of knowing: did not understand about the loaves; not yet perceive or understand, with no bread before them. The participle hardened has no qualifier; the negated knowing is set beside it.
  basis: read
  grounds: for they did not understand about the loaves; Do you not yet perceive or understand
  traces: [24416]
  verses: ["Mar 6:52", "Mar 8:17"]
  the verses, with their stored structure:
    - Mar 6:52: for they did not understand about the loaves, but their hearts were hardened.
    - Mar 8:17: And Jesus, aware of this, said to them, “ Why are you discussing the fact that you have no bread? Do you not yet perceive or understand? Are your hearts hardened?
- observation: 24438
  step: 2.1
  item: qualifier
  kind: pairing
  text: In 2Cor 3:14 the qualifiers come after the hardened minds and reach the veil: to this day, when the old covenant is read, the veil remains, with the negator stored on unlifted reaching lifted; the adjective old qualifies the covenant. The verb hardened has no qualifier.
  basis: read
  grounds: For to this day, when they read the old covenant; that same veil remains unlifted
  traces: [24416]
  verses: ["2Cor 3:14"]
  the verses, with their stored structure:
    - 2Cor 3:14: But their minds were hardened. For to this day, when they read the old covenant, that same veil remains unlifted, because only through Christ is it taken away.
- observation: 24439
  step: 2.1
  item: qualifier
  kind: pairing
  text: In 1Sa 6:6 the two hardening verbs carry no qualifier of their own; the negator stored with dealt reaches send in the second question, which asks whether the Egyptians did not release Israel in the end, and the relative stored on hardened is the as of the comparison with the Egyptians.
  basis: read
  grounds: did they not send the people away; as the Egyptians and Pharaoh hardened their hearts
  traces: [24415]
  verses: ["1Sa 6:6"]
  the verses, with their stored structure:
    - 1Sa 6:6: Why should you harden your hearts as the Egyptians and Pharaoh hardened their hearts? After he had dealt severely with them, did they not send the people away, and they departed?
- observation: 24440
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Rom 11:7 the negator stored as failed reaches obtain (Israel did not obtain what it sought), and the adjective rest stands right before hardened as its subject, the rest set apart from the elect; the hardening itself is not qualified.
  basis: read
  grounds: Israel failed to obtain what it was seeking; but the rest were hardened
  traces: [24416]
  verses: ["Rom 11:7"]
  the verses, with their stored structure:
    - Rom 11:7: What then? Israel failed to obtain what it was seeking. The elect obtained it, but the rest were hardened,
- observation: 24441
  step: 2.1
  item: qualifier
  kind: pairing
  text: In Rom 11:25 the adjective wise and the negator of be unaware stand in the opening clauses and reach the readers (a warning against self-conceit; Paul wanting them informed), not the noun hardening; the noun is qualified by the stored word partial (in part) right before it and bounded by until.
  basis: read
  grounds: a partial hardening has come upon Israel; this mystery, brothers
  traces: [24416]
  verses: ["Rom 11:25"]
  the verses, with their stored structure:
    - Rom 11:25: Lest you be wise in your own sight, I do not want you to be unaware of this mystery, brothers: a partial hardening has come upon Israel, until the fullness of the Gentiles has come in.
- observation: 24442
  step: 2.1
  item: entity
  kind: pairing
  text: In Exo 4:21, Exo 7:3, Exo 9:12, Exo 10:1, Exo 10:20, Exo 10:27, Exo 11:10, Exo 14:4, Exo 14:8 and Exo 14:17 the Lord is named as subject of the hardening, by name or by the first person I in his own speech to Moses, and Pharaoh (with his servants in Exo 10:1, the Egyptians in Exo 14:17) is the one whose heart is the object; Moses and Aaron appear as the ones spoken to or who did the wonders.
  basis: read
  grounds: But the Lord hardened the heart of Pharaoh; And I will harden the hearts of the Egyptians
  traces: [24415]
  verses: ["Exo 10:1", "Exo 10:20", "Exo 10:27", "Exo 11:10", "Exo 14:17", "Exo 14:4", "Exo 14:8", "Exo 4:21", "Exo 7:3", "Exo 9:12"]
  the verses, with their stored structure:
    - Exo 10:1: Then the Lord said to Moses, “ Go in to Pharaoh, for I have hardened his heart and the heart of his servants, that I may show these signs of mine among them,
    - Exo 10:20: But the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go.
    - Exo 10:27: But the Lord hardened Pharaoh’s heart, and he would not let them go.
    - Exo 11:10: Moses and Aaron did all these wonders before Pharaoh, and the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go out of his land.
    - Exo 14:17: And I will harden the hearts of the Egyptians so that they shall go in after them, and I will get glory over Pharaoh and all his host, his chariots, and his horsemen.
    - Exo 14:4: And I will harden Pharaoh’s heart, and he will pursue them, and I will get glory over Pharaoh and all his host, and the Egyptians shall know that I am the Lord.” And they did so.
    - Exo 14:8: And the Lord hardened the heart of Pharaoh king of Egypt, and he pursued the people of Israel while the people of Israel were going out defiantly.
    - Exo 4:21: And the Lord said to Moses, “ When you go back to Egypt, see that you do before Pharaoh all the miracles that I have put in your power. But I will harden his heart, so that he will not let the people go.
    - Exo 7:3: But I will harden Pharaoh’s heart, and though I multiply my signs and wonders in the land of Egypt,
    - Exo 9:12: But the Lord hardened the heart of Pharaoh, and he did not listen to them, as the Lord had spoken to Moses.
- observation: 24443
  step: 2.1
  item: entity
  kind: pairing
  text: In Exo 7:13, Exo 7:14, Exo 7:22, Exo 8:15, Exo 8:19, Exo 8:32, Exo 9:7, Exo 9:34 and Exo 9:35 Pharaoh is named as the hardener or as the owner of the heart that hardens with no agent, joined by his servants in Exo 9:34; the Lord is named after the hardening only in the formula as the Lord had said, or as the speaker in Exo 7:14, and God is named by the magicians in Exo 8:19.
  basis: read
  grounds: he sinned yet again and hardened his heart, he and his servants; as the Lord had said
  traces: [24415]
  verses: ["Exo 7:13", "Exo 7:14", "Exo 7:22", "Exo 8:15", "Exo 8:19", "Exo 8:32", "Exo 9:34", "Exo 9:35", "Exo 9:7"]
  the verses, with their stored structure:
    - Exo 7:13: Still Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 7:14: Then the Lord said to Moses, “ Pharaoh’s heart is hardened; he refuses to let the people go.
    - Exo 7:22: But the magicians of Egypt did the same by their secret arts. So Pharaoh’s heart remained hardened, and he would not listen to them, as the Lord had said.
    - Exo 8:15: But when Pharaoh saw that there was a respite, he hardened his heart and would not listen to them, as the Lord had said.
    - Exo 8:19: Then the magicians said to Pharaoh, “ This is the finger of God.” But Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 8:32: But Pharaoh hardened his heart this time also, and did not let the people go.
    - Exo 9:34: But when Pharaoh saw that the rain and the hail and the thunder had ceased, he sinned yet again and hardened his heart, he and his servants.
    - Exo 9:35: So the heart of Pharaoh was hardened, and he did not let the people of Israel go, just as the Lord had spoken through Moses.
    - Exo 9:7: And Pharaoh sent, and behold, not one of the livestock of Israel was dead. But the heart of Pharaoh was hardened, and he did not let the people go.
- observation: 24444
  step: 2.1
  item: entity
  kind: pairing
  text: In Deu 2:30 and Jos 11:20 the Lord is named as the one who hardens kings outside Israel: Sihon king of Heshbon by name, and in Jos 11:20 the kings of Canaan referred to only by their; Moses is named in Jos 11:20 as the one to whom the command was given.
  basis: read
  grounds: But Sihon the king of Heshbon; just as the Lord commanded Moses
  traces: [24415]
  verses: ["Deu 2:30", "Jos 11:20"]
  the verses, with their stored structure:
    - Deu 2:30: But Sihon the king of Heshbon would not let us pass by him, for the Lord your God hardened his spirit and made his heart obstinate, that he might give him into your hand, as he is this day.
    - Jos 11:20: For it was the Lord’s doing to harden their hearts that they should come against Israel in battle, in order that they should be devoted to destruction and should receive no mercy but be destroyed, just as the Lord commanded Moses.
- observation: 24445
  step: 2.1
  item: entity
  kind: pairing
  text: In 2Ch 36:13 the hardener is the king of Judah, referred to only by he from the verses before, and three other entities are named: Nebuchadnezzar, the king he rebelled against; God, by whom he had sworn; and the Lord, the God of Israel, from whom he would not turn.
  basis: read
  grounds: He also rebelled against King Nebuchadnezzar; who had made him swear by God
  traces: [24415]
  verses: ["2Ch 36:13"]
  the verses, with their stored structure:
    - 2Ch 36:13: He also rebelled against King Nebuchadnezzar, who had made him swear by God. He stiffened his neck and hardened his heart against turning to the Lord, the God of Israel.
- observation: 24446
  step: 2.1
  item: entity
  kind: pairing
  text: In 1Sa 6:6 the ones addressed are the Philistines, referred to as you, and the named entities are the Egyptians and Pharaoh, set as the earlier hardeners; God is referred to only by he, the one who dealt severely with them.
  basis: read
  grounds: Why should you harden your hearts as the Egyptians and Pharaoh; After he had dealt severely with them
  traces: [24415]
  verses: ["1Sa 6:6"]
  the verses, with their stored structure:
    - 1Sa 6:6: Why should you harden your hearts as the Egyptians and Pharaoh hardened their hearts? After he had dealt severely with them, did they not send the people away, and they departed?
- observation: 24447
  step: 2.1
  item: entity
  kind: pairing
  text: In Deu 15:7 and Isa 63:17 Israel is the party, addressed as you or speaking as we and us, and the Lord is named beside it: in Deu 15:7 as the Lord your God who gives the land, in Isa 63:17 as the one addressed in the complaint, with your servants the tribes named as those for whose sake he should return.
  basis: read
  grounds: that the Lord your God is giving you; Return for the sake of your servants
  traces: [24415]
  verses: ["Deu 15:7", "Isa 63:17"]
  the verses, with their stored structure:
    - Deu 15:7: “ If among you, one of your brothers should become poor, in any of your towns within your land that the Lord your God is giving you, you shall not harden your heart or shut your hand against your poor brother,
    - Isa 63:17: O Lord, why do you make us wander from your ways and harden our heart, so that we fear you not? Return for the sake of your servants, the tribes of your heritage.
- observation: 24448
  step: 2.1
  item: entity
  kind: pairing
  text: In the New Testament verses the entities are the speaker and those spoken of: Jesus addressing the disciples in Mar 8:17; Paul addressing the brothers about Israel in Rom 11:25; Christ named in 2Cor 3:14 as the one through whom the veil is taken away; and David named in Heb 4:7 as the one through whom God speaks the today.
  basis: read
  grounds: And Jesus, aware of this, said to them; saying through David so long afterward
  traces: [24415, 24416]
  verses: ["2Cor 3:14", "Heb 4:7", "Mar 8:17", "Rom 11:25"]
  the verses, with their stored structure:
    - 2Cor 3:14: But their minds were hardened. For to this day, when they read the old covenant, that same veil remains unlifted, because only through Christ is it taken away.
    - Heb 4:7: again he appoints a certain day, “ Today,” saying through David so long afterward, in the words already quoted, “ Today, if you hear his voice, do not harden your hearts.”
    - Mar 8:17: And Jesus, aware of this, said to them, “ Why are you discussing the fact that you have no bread? Do you not yet perceive or understand? Are your hearts hardened?
    - Rom 11:25: Lest you be wise in your own sight, I do not want you to be unaware of this mystery, brothers: a partial hardening has come upon Israel, until the fullness of the Gentiles has come in.
- observation: 24449
  step: 2.1
  item: direction
  kind: relation
  text: From the Lord to the heart of another: in Exo 4:21, Exo 7:3, Exo 9:12, Exo 10:1, Exo 10:20, Exo 10:27, Exo 11:10, Exo 14:4, Exo 14:8, Exo 14:17, Deu 2:30 and Jos 11:20 the causative stem runs from the Lord as subject to the heart or spirit of Pharaoh, the Egyptians, Sihon or the kings of Canaan as object; in Isa 63:17 the people ask the Lord why the act runs from him to their own heart.
  basis: read
  grounds: But the Lord hardened the heart of Pharaoh; why do you make us wander from your ways and harden our heart
  traces: [24415]
  verses: ["Deu 2:30", "Exo 10:1", "Exo 10:20", "Exo 10:27", "Exo 11:10", "Exo 14:17", "Exo 14:4", "Exo 14:8", "Exo 4:21", "Exo 7:3", "Exo 9:12", "Isa 63:17", "Jos 11:20"]
  the verses, with their stored structure:
    - Deu 2:30: But Sihon the king of Heshbon would not let us pass by him, for the Lord your God hardened his spirit and made his heart obstinate, that he might give him into your hand, as he is this day.
    - Exo 10:1: Then the Lord said to Moses, “ Go in to Pharaoh, for I have hardened his heart and the heart of his servants, that I may show these signs of mine among them,
    - Exo 10:20: But the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go.
    - Exo 10:27: But the Lord hardened Pharaoh’s heart, and he would not let them go.
    - Exo 11:10: Moses and Aaron did all these wonders before Pharaoh, and the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go out of his land.
    - Exo 14:17: And I will harden the hearts of the Egyptians so that they shall go in after them, and I will get glory over Pharaoh and all his host, his chariots, and his horsemen.
    - Exo 14:4: And I will harden Pharaoh’s heart, and he will pursue them, and I will get glory over Pharaoh and all his host, and the Egyptians shall know that I am the Lord.” And they did so.
    - Exo 14:8: And the Lord hardened the heart of Pharaoh king of Egypt, and he pursued the people of Israel while the people of Israel were going out defiantly.
    - Exo 4:21: And the Lord said to Moses, “ When you go back to Egypt, see that you do before Pharaoh all the miracles that I have put in your power. But I will harden his heart, so that he will not let the people go.
    - Exo 7:3: But I will harden Pharaoh’s heart, and though I multiply my signs and wonders in the land of Egypt,
    - Exo 9:12: But the Lord hardened the heart of Pharaoh, and he did not listen to them, as the Lord had spoken to Moses.
    - Isa 63:17: O Lord, why do you make us wander from your ways and harden our heart, so that we fear you not? Return for the sake of your servants, the tribes of your heritage.
    - Jos 11:20: For it was the Lord’s doing to harden their hearts that they should come against Israel in battle, in order that they should be devoted to destruction and should receive no mercy but be destroyed, just as the Lord commanded Moses.
- observation: 24450
  step: 2.1
  item: direction
  kind: relation
  text: From a person to his own heart: in Exo 8:15, Exo 8:32 and Exo 9:34 Pharaoh (with his servants in Exo 9:34) is subject and his own heart the object; in 2Ch 36:13 the king of Judah hardens his own heart; in 1Sa 6:6 the Egyptians and Pharaoh hardened their own hearts and the Philistines are asked why they would do the same to theirs.
  basis: read
  grounds: he hardened his heart and would not listen to them; He stiffened his neck and hardened his heart
  traces: [24415]
  verses: ["1Sa 6:6", "2Ch 36:13", "Exo 8:15", "Exo 8:32", "Exo 9:34"]
  the verses, with their stored structure:
    - 1Sa 6:6: Why should you harden your hearts as the Egyptians and Pharaoh hardened their hearts? After he had dealt severely with them, did they not send the people away, and they departed?
    - 2Ch 36:13: He also rebelled against King Nebuchadnezzar, who had made him swear by God. He stiffened his neck and hardened his heart against turning to the Lord, the God of Israel.
    - Exo 8:15: But when Pharaoh saw that there was a respite, he hardened his heart and would not listen to them, as the Lord had said.
    - Exo 8:32: But Pharaoh hardened his heart this time also, and did not let the people go.
    - Exo 9:34: But when Pharaoh saw that the rain and the hail and the thunder had ceased, he sinned yet again and hardened his heart, he and his servants.
- observation: 24451
  step: 2.1
  item: direction
  kind: relation
  text: No direction from an agent: in Exo 7:13, Exo 7:14, Exo 7:22, Exo 8:19, Exo 9:7 and Exo 9:35 the heart of Pharaoh is itself the subject of an intransitive verb or a predicate adjective, and in Mar 8:17, Rom 11:25 and 2Cor 3:14 the hearts, Israel or the minds undergo the hardening with no agent named; the grammar states a condition, not who caused it.
  basis: read
  grounds: So the heart of Pharaoh was hardened; But their minds were hardened
  traces: [24415, 24416]
  verses: ["2Cor 3:14", "Exo 7:13", "Exo 7:14", "Exo 7:22", "Exo 8:19", "Exo 9:35", "Exo 9:7", "Mar 8:17", "Rom 11:25"]
  the verses, with their stored structure:
    - 2Cor 3:14: But their minds were hardened. For to this day, when they read the old covenant, that same veil remains unlifted, because only through Christ is it taken away.
    - Exo 7:13: Still Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 7:14: Then the Lord said to Moses, “ Pharaoh’s heart is hardened; he refuses to let the people go.
    - Exo 7:22: But the magicians of Egypt did the same by their secret arts. So Pharaoh’s heart remained hardened, and he would not listen to them, as the Lord had said.
    - Exo 8:19: Then the magicians said to Pharaoh, “ This is the finger of God.” But Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 9:35: So the heart of Pharaoh was hardened, and he did not let the people of Israel go, just as the Lord had spoken through Moses.
    - Exo 9:7: And Pharaoh sent, and behold, not one of the livestock of Israel was dead. But the heart of Pharaoh was hardened, and he did not let the people go.
    - Mar 8:17: And Jesus, aware of this, said to them, “ Why are you discussing the fact that you have no bread? Do you not yet perceive or understand? Are your hearts hardened?
    - Rom 11:25: Lest you be wise in your own sight, I do not want you to be unaware of this mystery, brothers: a partial hardening has come upon Israel, until the fullness of the Gentiles has come in.
- observation: 24452
  step: 2.1
  item: direction
  kind: relation
  text: A command to the hearers about their own heart: in Deu 15:7 the Lord your God, through the law, tells Israel not to make its heart firm, and the direction of that heart is turned toward a poor brother; in Heb 4:7 God, speaking through David, tells the hearers not to harden their hearts, the act running from them to their own hearts in response to his voice.
  basis: read
  grounds: you shall not harden your heart; if you hear his voice, do not harden your hearts
  traces: [24415]
  verses: ["Deu 15:7", "Heb 4:7"]
  the verses, with their stored structure:
    - Deu 15:7: “ If among you, one of your brothers should become poor, in any of your towns within your land that the Lord your God is giving you, you shall not harden your heart or shut your hand against your poor brother,
    - Heb 4:7: again he appoints a certain day, “ Today,” saying through David so long afterward, in the words already quoted, “ Today, if you hear his voice, do not harden your hearts.”
- observation: 24453
  step: 2.1
  item: pairing
  kind: pairing
  text: Wonders (H4159) stand with the hardening in two Exodus verses, on opposite sides: in Exo 7:3 after it, five places on, as the Lord promises to multiply his signs and wonders in the same sentence as the hardening; in Exo 11:10 before it, four places back, as the wonders Moses and Aaron did before Pharaoh, told just before the Lord hardened his heart. WordNet gives no control for this pairing.
  basis: read
  grounds: though I multiply my signs and wonders; Moses and Aaron did all these wonders before Pharaoh
  traces: [24415]
  verses: ["Exo 11:10", "Exo 7:3"]
  the verses, with their stored structure:
    - Exo 11:10: Moses and Aaron did all these wonders before Pharaoh, and the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go out of his land.
    - Exo 7:3: But I will harden Pharaoh’s heart, and though I multiply my signs and wonders in the land of Egypt,
- observation: 24454
  step: 2.1
  item: pairing
  kind: pairing
  text: In Isa 63:17 wander (H8582, Hiphil, make to wander) stands three places before harden, both causative verbs of the same subject, the Lord, joined by and under the one why: making the people wander from his ways and making their heart hard are asked about together. WordNet gives no control for this pairing.
  basis: read
  grounds: why do you make us wander from your ways and harden our heart
  traces: [24415]
  verses: ["Isa 63:17"]
  the verses, with their stored structure:
    - Isa 63:17: O Lord, why do you make us wander from your ways and harden our heart, so that we fear you not? Return for the sake of your servants, the tribes of your heritage.
- observation: 24455
  step: 2.1
  item: pairing
  kind: pairing
  text: In Joh 12:40 blinded (G5186) opens the verse, four places before hardened, both with the same subject and joined by and: eyes are the object of the one, heart of the other, and the purpose clause after them takes up both organs again in seeing with the eyes and understanding with the heart. WordNet gives no control for this pairing.
  basis: read
  grounds: He has blinded their eyes and hardened their heart
  traces: [24416]
  verses: ["Joh 12:40"]
  the verses, with their stored structure:
    - Joh 12:40: “He has blinded their eyes and hardened their heart, lest they see with their eyes, and understand with their heart, and turn, and I would heal them.”
- observation: 24456
  step: 2.1
  item: pairing
  kind: pairing
  text: In Heb 3:13 called (G2564G, passive) stands six places before hardened in the time clause, as long as it is called today: it names the day of the exhortation and has no grammatical link to the hardening, which follows in the purpose clause. WordNet gives no control for this pairing.
  basis: read
  grounds: as long as it is called
  traces: [24415]
  verses: ["Heb 3:13"]
  the verses, with their stored structure:
    - Heb 3:13: But exhort one another every day, as long as it is called “ today,” that none of you may be hardened by the deceitfulness of sin.
- observation: 24457
  step: 2.1
  item: pairing
  kind: pairing
  text: In Dan 5:20 kingly (H4437, kingdom) stands four places after hardened, in the clause of the fall, naming the throne he lost. The verse runs from the lifted heart and hardened spirit, through acting proudly, to losing throne and glory. WordNet gives no control for this pairing.
  basis: read
  grounds: he was brought down from his kingly throne
  traces: [24415]
  verses: ["Dan 5:20"]
  the verses, with their stored structure:
    - Dan 5:20: But when his heart was lifted up and his spirit was hardened so that he dealt proudly, he was brought down from his kingly throne, and his glory was taken from him.
- observation: 24458
  step: 2.1
  item: pairing
  kind: pairing
  text: In Jos 11:20 battle (H4421) stands four places after harden, in the clause that gives the result of the hardening: that the kings should come against Israel in battle. The hardening is the means, the battle what it leads to. WordNet gives no control for this pairing.
  basis: read
  grounds: that they should come against Israel in battle
  traces: [24415]
  verses: ["Jos 11:20"]
  the verses, with their stored structure:
    - Jos 11:20: For it was the Lord’s doing to harden their hearts that they should come against Israel in battle, in order that they should be devoted to destruction and should receive no mercy but be destroyed, just as the Lord commanded Moses.
- observation: 24459
  step: 2.1
  item: pairing
  kind: pairing
  text: In Jos 11:20 commanded (H6680, with the relative stored on it) closes the verse ten places after harden: the whole sequence of hardening, battle and destruction is set as matching what the Lord commanded Moses. The WordNet control pairs hardened and hardening with set as synonyms; that sense of set is not what the verse shows, which is a command given earlier.
  basis: read
  grounds: just as the Lord commanded Moses
  traces: [24415]
  verses: ["Jos 11:20"]
  the verses, with their stored structure:
    - Jos 11:20: For it was the Lord’s doing to harden their hearts that they should come against Israel in battle, in order that they should be devoted to destruction and should receive no mercy but be destroyed, just as the Lord commanded Moses.
- observation: 24460
  step: 2.1
  item: pairing
  kind: pairing
  text: In Heb 3:13 deceitfulness (G0539, dative) stands right after hardened and gives the means of the passive verb: hardened by the deceitfulness of sin, the noun sin depending on it. It is the one verse of the subgroup where the means of the hardening is named. WordNet gives no control for this pairing.
  basis: read
  grounds: may be hardened by the deceitfulness of sin
  traces: [24415]
  verses: ["Heb 3:13"]
  the verses, with their stored structure:
    - Heb 3:13: But exhort one another every day, as long as it is called “ today,” that none of you may be hardened by the deceitfulness of sin.
- observation: 24461
  step: 2.1
  item: pairing
  kind: pairing
  text: In 1Sa 6:6 departed (H1980G) is the last word of the verse, four places after the second hardening: in the question that recalls how the Egyptians, after being dealt with severely, sent Israel away and they left. The departure stands as the outcome the hardening did not prevent. WordNet gives no control for this pairing.
  basis: read
  grounds: did they not send the people away, and they departed
  traces: [24415]
  verses: ["1Sa 6:6"]
  the verses, with their stored structure:
    - 1Sa 6:6: Why should you harden your hearts as the Egyptians and Pharaoh hardened their hearts? After he had dealt severely with them, did they not send the people away, and they departed?
- observation: 24462
  step: 2.1
  item: pairing
  kind: pairing
  text: In Rom 9:18 wills (G2309) stands twice, two places before and two after hardens, closing each half of the balanced sentence: the mercy and the hardening are each tied to whomever he wills. The WordNet control pairs hardened with soft as antonyms; no word of softness stands in the verse.
  basis: read
  grounds: he has mercy on whomever he wills, and he hardens whomever he wills
  traces: [24415]
  verses: ["Rom 9:18"]
  the verses, with their stored structure:
    - Rom 9:18: So then he has mercy on whomever he wills, and he hardens whomever he wills.
- observation: 24463
  step: 2.1
  item: pairing
  kind: pairing
  text: In Rom 11:25 want (G2309) stands six places before the noun hardening and belongs to Paul, I do not want you unaware: it reaches the readers knowing the mystery and has no grammatical link to the hardening of Israel.
  basis: read
  grounds: I do not want you to be unaware of this mystery
  traces: [24416]
  verses: ["Rom 11:25"]
  the verses, with their stored structure:
    - Rom 11:25: Lest you be wise in your own sight, I do not want you to be unaware of this mystery, brothers: a partial hardening has come upon Israel, until the fullness of the Gentiles has come in.
- observation: 24464
  step: 2.1
  item: pairing
  kind: pairing
  text: In Jos 11:20 devoted to destruction (H2763A) and destroyed (H8045) stand five and eight places after harden, in the purpose clauses: in order that they be devoted to destruction and be destroyed. The connectives H4616 and H3588A are stored on the same surfaces. The verse gives the destruction as the end the hardening served. WordNet gives no control for this pairing.
  basis: read
  grounds: in order that they should be devoted to destruction; but be destroyed
  traces: [24415]
  verses: ["Jos 11:20"]
  the verses, with their stored structure:
    - Jos 11:20: For it was the Lord’s doing to harden their hearts that they should come against Israel in battle, in order that they should be devoted to destruction and should receive no mercy but be destroyed, just as the Lord commanded Moses.
- observation: 24465
  step: 2.1
  item: pairing
  kind: pairing
  text: In Heb 3:13 exhort (G3870, present imperative) opens the verse, twelve places before hardened: the command to exhort one another is the main clause, and the hardening stands in the purpose clause that depends on it, as the thing the daily exhortation is to keep from happening. WordNet gives no control for this pairing.
  basis: read
  grounds: But exhort one another; that none of you may be hardened
  traces: [24415]
  verses: ["Heb 3:13"]
  the verses, with their stored structure:
    - Heb 3:13: But exhort one another every day, as long as it is called “ today,” that none of you may be hardened by the deceitfulness of sin.
- observation: 24466
  step: 2.1
  item: pairing
  kind: pairing
  text: In Isa 63:17 fear (H3374, noun) stands two places after harden, with from, in the result of the hardening: the heart made hard so that there is no fear of the Lord. The noun is the outcome the people name for the hardening they ask about. WordNet gives no control for this pairing.
  basis: read
  grounds: harden our heart, so that we fear you not
  traces: [24415]
  verses: ["Isa 63:17"]
  the verses, with their stored structure:
    - Isa 63:17: O Lord, why do you make us wander from your ways and harden our heart, so that we fear you not? Return for the sake of your servants, the tribes of your heritage.
