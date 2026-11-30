# ReadEvidence -- harden / hardening -- step 2.1 -- packet 19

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

2026-11-30T05:22:32Z

## batch

- observations: 40
- left_after_this: 118
- evidence_in_scope: 160
- observations_in_scope: 166

## code_checks

- passes: true
- findings: {"unmarked": [], "no_node": [], "word_missing": [], "traced_dead": [], "duplicate_text": [], "b1_not_traced_by_a_sense": [], "sense_not_traced_by_2_1": [], "older_open": []}

## observations

- observation: 24387
  step: S1
  item: word-sense
  kind: term
  text: In Mar 6:52 and Mar 8:17 the perfect passive participle names a settled state of the hearts of the disciples, made dull and unresponsive, with no agent named; Mar 6:52 sets it after not understanding about the loaves, Mar 8:17 asks it as a question beside not yet perceiving or understanding.
  basis: stated
  grounds: Mar 6:52 their hearts were hardened beside did not understand about the loaves; Mar 8:17 Are your hearts hardened after Do you not yet perceive
  traces: []
  verses: ["Mar 6:52", "Mar 8:17"]
  the verses, with their stored structure:
    - Mar 6:52: for they did not understand about the loaves, but their hearts were hardened.
    - Mar 8:17: And Jesus, aware of this, said to them, “ Why are you discussing the fact that you have no bread? Do you not yet perceive or understand? Are your hearts hardened?
- observation: 24388
  step: S1
  item: word-sense
  kind: term
  text: In Rom 11:7 and 2Cor 3:14 the aorist passive says a group was made dull as an event that befell it, the agent left unnamed: in Rom 11:7 the rest of Israel, set against the elect who obtained what was sought; in 2Cor 3:14 their minds, tied to the veil that stays when the old covenant is read.
  basis: stated
  grounds: Rom 11:7 the rest were hardened after The elect obtained it; 2Cor 3:14 their minds were hardened, that same veil remains unlifted
  traces: []
  verses: ["2Cor 3:14", "Rom 11:7"]
  the verses, with their stored structure:
    - 2Cor 3:14: But their minds were hardened. For to this day, when they read the old covenant, that same veil remains unlifted, because only through Christ is it taken away.
    - Rom 11:7: What then? Israel failed to obtain what it was seeking. The elect obtained it, but the rest were hardened,
- observation: 24389
  step: S1
  item: word-sense
  kind: term
  text: In Joh 12:40 the aorist active has He as subject and their heart as object: the hardening is something done to the heart by another, paired with blinding their eyes, and followed by a purpose clause that keeps them from seeing, understanding with the heart and turning; the evangelist cites it from Isaiah.
  basis: stated
  grounds: Joh 12:40 He has blinded their eyes and hardened their heart, lest they see with their eyes
  traces: []
  verses: ["Joh 12:40"]
  the verses, with their stored structure:
    - Joh 12:40: “He has blinded their eyes and hardened their heart, lest they see with their eyes, and understand with their heart, and turn, and I would heal them.”
- observation: 24390
  step: S1
  item: word-sense
  kind: term
  text: In Heb 3:13 the aorist passive subjunctive stands in a purpose clause after a call to exhort one another daily: the hardening is a thing that may happen to any of you, and its means is named, the deceitfulness of sin; the setting is the today of Psalm 95 that Hebrews reapplies.
  basis: stated
  grounds: Heb 3:13 exhort one another every day, that none of you may be hardened by the deceitfulness of sin
  traces: []
  verses: ["Heb 3:13"]
  the verses, with their stored structure:
    - Heb 3:13: But exhort one another every day, as long as it is called “ today,” that none of you may be hardened by the deceitfulness of sin.
- observation: 24391
  step: S1
  item: word-sense
  kind: term
  text: In 2Ch 36:13 the Piel wayyiqtol has Zedekiah as subject and his own heart as object: he made it firm against turning to the Lord, paired with stiffening his neck and following his rebellion against Nebuchadnezzar; the root means to be strong, so the English hardened renders a making strong turned against a return.
  basis: stated
  grounds: 2Ch 36:13 He stiffened his neck and hardened his heart against turning to the Lord
  traces: []
  verses: ["2Ch 36:13"]
  the verses, with their stored structure:
    - 2Ch 36:13: He also rebelled against King Nebuchadnezzar, who had made him swear by God. He stiffened his neck and hardened his heart against turning to the Lord, the God of Israel.
- observation: 24392
  step: S1
  item: word-sense
  kind: term
  text: In Exo 7:13, Exo 7:22, Exo 8:19 and Exo 9:35 the Qal wayyiqtol has the heart of Pharaoh as its own subject: the heart grew firm or held fast, an intransitive state with no agent in the clause, each time followed by his not listening or not letting Israel go, and closed by the formula as the Lord had said.
  basis: stated
  grounds: Exo 7:13 Pharaoh heart was hardened, and he would not listen; Exo 9:35 he did not let the people
  traces: []
  verses: ["Exo 7:13", "Exo 7:22", "Exo 8:19", "Exo 9:35"]
  the verses, with their stored structure:
    - Exo 7:13: Still Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 7:22: But the magicians of Egypt did the same by their secret arts. So Pharaoh’s heart remained hardened, and he would not listen to them, as the Lord had said.
    - Exo 8:19: Then the magicians said to Pharaoh, “ This is the finger of God.” But Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 9:35: So the heart of Pharaoh was hardened, and he did not let the people of Israel go, just as the Lord had spoken through Moses.
- observation: 24393
  step: S1
  item: word-sense
  kind: term
  text: In Exo 9:12, Exo 10:20, Exo 10:27, Exo 11:10 and Exo 14:8 the Piel wayyiqtol makes the Lord the subject who makes the heart of Pharaoh firm: a causative act on the heart, followed by his not listening or not letting the people go, and in Exo 14:8 by his pursuit of Israel as they went out.
  basis: stated
  grounds: Exo 9:12 the Lord hardened the heart of Pharaoh; Exo 14:8 he pursued the people of Israel
  traces: []
  verses: ["Exo 10:20", "Exo 10:27", "Exo 11:10", "Exo 14:8", "Exo 9:12"]
  the verses, with their stored structure:
    - Exo 10:20: But the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go.
    - Exo 10:27: But the Lord hardened Pharaoh’s heart, and he would not let them go.
    - Exo 11:10: Moses and Aaron did all these wonders before Pharaoh, and the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go out of his land.
    - Exo 14:8: And the Lord hardened the heart of Pharaoh king of Egypt, and he pursued the people of Israel while the people of Israel were going out defiantly.
    - Exo 9:12: But the Lord hardened the heart of Pharaoh, and he did not listen to them, as the Lord had spoken to Moses.
- observation: 24394
  step: S1
  item: word-sense
  kind: term
  text: In Exo 8:15, Exo 8:32 and Exo 9:34 the Hiphil has Pharaoh as the one who makes his own heart heavy, each time after a relief he saw (a respite, the plague lifted, rain and hail ceased); in Exo 9:34 his servants share the act and it is joined to his sinning again. The Hebrew says made heavy; the English hardened hides the weight image.
  basis: stated
  grounds: Exo 8:15 when Pharaoh saw that there was a respite, he hardened his heart; Exo 9:34 he sinned yet again
  traces: []
  verses: ["Exo 8:15", "Exo 8:32", "Exo 9:34"]
  the verses, with their stored structure:
    - Exo 8:15: But when Pharaoh saw that there was a respite, he hardened his heart and would not listen to them, as the Lord had said.
    - Exo 8:32: But Pharaoh hardened his heart this time also, and did not let the people go.
    - Exo 9:34: But when Pharaoh saw that the rain and the hail and the thunder had ceased, he sinned yet again and hardened his heart, he and his servants.
- observation: 24395
  step: S1
  item: word-sense
  kind: term
  text: In Exo 9:7 the Qal wayyiqtol makes the heart of Pharaoh itself the subject that became heavy, right after he sent and learned that the livestock of Israel had not died; the clause gives no agent and ends with his not letting the people go.
  basis: stated
  grounds: Exo 9:7 not one of the livestock of Israel was dead. But the heart of Pharaoh was hardened
  traces: []
  verses: ["Exo 9:7"]
  the verses, with their stored structure:
    - Exo 9:7: And Pharaoh sent, and behold, not one of the livestock of Israel was dead. But the heart of Pharaoh was hardened, and he did not let the people go.
- observation: 24396
  step: S1
  item: word-sense
  kind: face
  text: In 1Sa 6:6 the word is used outside the Exodus narrative, in the counsel of the Philistine priests: the Egyptians and Pharaoh making their hearts heavy is recalled as a past example, set beside a question to the Philistines not to do the same, and followed by the reminder that they sent the people away in the end.
  basis: stated
  grounds: 1Sa 6:6 Why should you harden your hearts as the Egyptians and Pharaoh
  traces: []
  verses: ["1Sa 6:6"]
  the verses, with their stored structure:
    - 1Sa 6:6: Why should you harden your hearts as the Egyptians and Pharaoh hardened their hearts? After he had dealt severely with them, did they not send the people away, and they departed?
- observation: 24397
  step: S1
  item: word-sense
  kind: term
  text: In Exo 10:1 the Hiphil perfect first person is the Lord speaking of his own act: he has made heavy the hearts of Pharaoh and of the servants, and gives the purpose of it, to show his signs among them; the act is told to Moses before he goes in to Pharaoh.
  basis: stated
  grounds: Exo 10:1 for I have hardened; that I may show these signs
  traces: []
  verses: ["Exo 10:1"]
  the verses, with their stored structure:
    - Exo 10:1: Then the Lord said to Moses, “ Go in to Pharaoh, for I have hardened his heart and the heart of his servants, that I may show these signs of mine among them,
- observation: 24398
  step: S1
  item: word-sense
  kind: term
  text: In Exo 7:14 the word is an adjective in a verbless clause, spoken by the Lord to Moses: the heart of Pharaoh is heavy, a present state, and the next clause gives what goes with it, his refusal to let the people go.
  basis: stated
  grounds: Exo 7:14 heart is hardened; he refuses to let the people go
  traces: []
  verses: ["Exo 7:14"]
  the verses, with their stored structure:
    - Exo 7:14: Then the Lord said to Moses, “ Pharaoh’s heart is hardened; he refuses to let the people go.
- observation: 24399
  step: S1
  item: word-sense
  kind: term
  text: In Deu 2:30 the Hiphil has the Lord your God as subject and the spirit of Sihon as object: he made it hard, beside making his heart obstinate, given as the reason Sihon would not let Israel pass, with the purpose of giving him into their hand.
  basis: stated
  grounds: Deu 2:30 the Lord your God hardened his spirit and made his heart obstinate
  traces: []
  verses: ["Deu 2:30"]
  the verses, with their stored structure:
    - Deu 2:30: But Sihon the king of Heshbon would not let us pass by him, for the Lord your God hardened his spirit and made his heart obstinate, that he might give him into your hand, as he is this day.
- observation: 24400
  step: S1
  item: word-sense
  kind: face
  text: In Job 9:4 the Hiphil is reflexive in use, with no organ named: who has made himself hard against him, a rhetorical question by Job about standing stiffly against God, whose expected answer is that such a one did not succeed; it follows the praise of God as wise in heart and mighty in strength.
  basis: read
  grounds: who has hardened himself against him
  traces: []
  verses: ["Job 9:4"]
  the verses, with their stored structure:
    - Job 9:4: He is wise in heart and mighty in strength — who has hardened himself against him, and succeeded?—
- observation: 24401
  step: S1
  item: word-sense
  kind: term
  text: In Dan 5:20 the Aramaic verb is a Peal perfect with his spirit as subject: the spirit of Nebuchadnezzar grew strong or firm, set beside his heart being lifted up and leading to his acting proudly; the root means to grow strong, and the English hardened renders a strengthening that turned to arrogance.
  basis: stated
  grounds: his heart was lifted up and his spirit was hardened; so that he dealt proudly
  traces: []
  verses: ["Dan 5:20"]
  the verses, with their stored structure:
    - Dan 5:20: But when his heart was lifted up and his spirit was hardened so that he dealt proudly, he was brought down from his kingly throne, and his glory was taken from him.
- observation: 24402
  step: S1
  item: word-sense
  kind: term
  text: In Rom 11:25 the noun names a hardening that has come upon Israel, qualified as partial and bounded in time, lasting till the full number of the nations is gathered in; Paul calls it a mystery he tells the brothers so that they are not wise in their own sight.
  basis: stated
  grounds: a partial hardening has come upon Israel; this mystery
  traces: []
  verses: ["Rom 11:25"]
  the verses, with their stored structure:
    - Rom 11:25: Lest you be wise in your own sight, I do not want you to be unaware of this mystery, brothers: a partial hardening has come upon Israel, until the fullness of the Gentiles has come in.
- observation: 24403
  step: S1
  item: word-sense
  kind: term
  text: In Rom 9:18 the present active indicative has God as subject with an open object, whomever he wills, and the clause stands in balance with his having mercy on whomever he wills; the verse draws the conclusion of the argument from Pharaoh before it.
  basis: stated
  grounds: he has mercy on whomever he wills, and he hardens whomever he wills
  traces: []
  verses: ["Rom 9:18"]
  the verses, with their stored structure:
    - Rom 9:18: So then he has mercy on whomever he wills, and he hardens whomever he wills.
- observation: 24404
  step: S1
  item: word-sense
  kind: face
  text: In Job 7:5 the Qal perfect is said of the skin of Job in his sickness: it crusts over and then breaks open again, a bodily condition described in literal terms beside flesh clothed with worms and dirt; no heart or spirit is in view.
  basis: stated
  grounds: my skin hardens, then breaks out afresh
  traces: []
  verses: ["Job 7:5"]
  the verses, with their stored structure:
    - Job 7:5: My flesh is clothed with worms and dirt; my skin hardens, then breaks out afresh.
- observation: 24405
  step: S1
  item: word-sense
  kind: term
  text: In Heb 3:8, Heb 3:15 and Heb 4:7 the aorist active subjunctive with the negative is a prohibition to the hearers, citing Psalm 95: do not make your hearts hard, tied to the today in which his voice is heard and to the rebellion in the wilderness as the example not to repeat.
  basis: stated
  grounds: do not harden your hearts as in the rebellion; Today, if you hear his voice
  traces: []
  verses: ["Heb 3:15", "Heb 3:8", "Heb 4:7"]
  the verses, with their stored structure:
    - Heb 3:15: As it is said, “ Today, if you hear his voice, do not harden your hearts as in the rebellion.”
    - Heb 3:8: do not harden your hearts as in the rebellion, on the day of testing in the wilderness,
    - Heb 4:7: again he appoints a certain day, “ Today,” saying through David so long afterward, in the words already quoted, “ Today, if you hear his voice, do not harden your hearts.”
- observation: 24406
  step: S1
  item: word-sense
  kind: term
  text: In Deu 15:7 the Piel imperfect with the negative is a command in the law for the poor: you shall not make your heart firm, paired with not shutting your hand against a brother who has become poor; the strengthening is turned against a person in need.
  basis: stated
  grounds: you shall not harden your heart or shut your hand against your poor brother
  traces: []
  verses: ["Deu 15:7"]
  the verses, with their stored structure:
    - Deu 15:7: “ If among you, one of your brothers should become poor, in any of your towns within your land that the Lord your God is giving you, you shall not harden your heart or shut your hand against your poor brother,
- observation: 24407
  step: S1
  item: word-sense
  kind: face
  text: In Jos 11:20 the code H1961, to be, stands for the Qal perfect of it was the Lord doing, which opens the clause; the hardening itself is the Piel infinitive of the strength verb read under H2388G, so this occurrence carries the being of the clause and not the act of making hard.
  basis: read
  grounds: For it was; to harden their hearts
  traces: []
  verses: ["Jos 11:20"]
  the verses, with their stored structure:
    - Jos 11:20: For it was the Lord’s doing to harden their hearts that they should come against Israel in battle, in order that they should be devoted to destruction and should receive no mercy but be destroyed, just as the Lord commanded Moses.
- observation: 24408
  step: S1
  item: word-sense
  kind: term
  text: In Exo 4:21, Exo 14:4 and Exo 14:17 the Lord announces in the first person that he will make firm the heart of Pharaoh or of the Egyptians, each with a result clause (he will not let the people go; he or they will pursue and go in after Israel) and in Exo 14:4 and 14:17 a purpose, that the Lord gets glory over Pharaoh.
  basis: stated
  grounds: But I will harden his heart; I will get glory over Pharaoh
  traces: []
  verses: ["Exo 14:17", "Exo 14:4", "Exo 4:21"]
  the verses, with their stored structure:
    - Exo 14:17: And I will harden the hearts of the Egyptians so that they shall go in after them, and I will get glory over Pharaoh and all his host, his chariots, and his horsemen.
    - Exo 14:4: And I will harden Pharaoh’s heart, and he will pursue them, and I will get glory over Pharaoh and all his host, and the Egyptians shall know that I am the Lord.” And they did so.
    - Exo 4:21: And the Lord said to Moses, “ When you go back to Egypt, see that you do before Pharaoh all the miracles that I have put in your power. But I will harden his heart, so that he will not let the people go.
- observation: 24409
  step: S1
  item: word-sense
  kind: term
  text: In Jos 11:20 the Piel infinitive is told after the event by the narrator: the hearts of the kings of Canaan were made firm by the Lord so that they came against Israel in battle, with the stated end that they be devoted to destruction and receive no mercy, as commanded to Moses.
  basis: stated
  grounds: to harden their hearts that they should come against Israel in battle
  traces: []
  verses: ["Jos 11:20"]
  the verses, with their stored structure:
    - Jos 11:20: For it was the Lord’s doing to harden their hearts that they should come against Israel in battle, in order that they should be devoted to destruction and should receive no mercy but be destroyed, just as the Lord commanded Moses.
- observation: 24410
  step: S1
  item: word-sense
  kind: term
  text: In 1Sa 6:6 the Piel imperfect second person plural is a question from the Philistine priests to their own people: why make your hearts heavy, the Egyptians and Pharaoh serving as the example, and the verse recalls that the Egyptians did send Israel away after being dealt with severely.
  basis: stated
  grounds: Why should you harden your hearts as the Egyptians and Pharaoh
  traces: []
  verses: ["1Sa 6:6"]
  the verses, with their stored structure:
    - 1Sa 6:6: Why should you harden your hearts as the Egyptians and Pharaoh hardened their hearts? After he had dealt severely with them, did they not send the people away, and they departed?
- observation: 24411
  step: S1
  item: word-sense
  kind: term
  text: In Exo 7:3 the Hiphil imperfect first person is the Lord announcing he will make the heart of Pharaoh hard, set together with multiplying his signs and wonders in Egypt, the two named in one sentence before the plagues begin.
  basis: stated
  grounds: But I will harden; though I multiply my signs and wonders
  traces: []
  verses: ["Exo 7:3"]
  the verses, with their stored structure:
    - Exo 7:3: But I will harden Pharaoh’s heart, and though I multiply my signs and wonders in the land of Egypt,
- observation: 24412
  step: S1
  item: word-sense
  kind: term
  text: In Psa 95:8 the Hiphil with the negative is a prohibition to the worshippers in the second person plural: do not make your hearts hard, anchored to two named places of the wilderness story, Meribah and the day at Massah; it is the text Hebrews later cites.
  basis: stated
  grounds: do not harden your hearts, as at Meribah; the day at Massah in the wilderness
  traces: []
  verses: ["Psa 95:8"]
  the verses, with their stored structure:
    - Psa 95:8: do not harden your hearts, as at Meribah, as on the day at Massah in the wilderness,
- observation: 24413
  step: S1
  item: word-sense
  kind: term
  text: In Isa 63:17 the Hiphil imperfect second person is addressed to the Lord in a complaint of the people: why do you make our heart hard, paired with making us wander from your ways, and its result named, so that we do not fear you; a plea to return follows.
  basis: stated
  grounds: why do you make us wander from your ways and harden our heart; so that we fear you not
  traces: []
  verses: ["Isa 63:17"]
  the verses, with their stored structure:
    - Isa 63:17: O Lord, why do you make us wander from your ways and harden our heart, so that we fear you not? Return for the sake of your servants, the tribes of your heritage.
- observation: 24415
  step: 1.1
  item: group-definition
  kind: group
  text: Made unyielding: a heart, spirit or self made firm, heavy or hard so that it holds out against a demand or a person, told with the strength root (Exo 7:13, Exo 14:4, Jos 11:20, 2Ch 36:13, Deu 15:7, Dan 5:20), the weight root (Exo 8:15, Exo 9:7, Exo 7:14, 1Sa 6:6) and the hardness roots (Exo 7:3, Deu 2:30, Job 9:4, Psa 95:8, Isa 63:17, Rom 9:18, Heb 3:8, Heb 3:13); the Lord, the person or no named agent does it, and the verses set it beside refusing to listen, to let go or to turn.
  basis: read
  grounds: to make hard, make stiff, make stubborn
  traces: [24390, 24391, 24392, 24393, 24394, 24395, 24396, 24397, 24398, 24399, 24400, 24401, 24403, 24405, 24406, 24407, 24408, 24409, 24410, 24411, 24412, 24413]
  verses: ["1Sa 6:6", "2Ch 36:13", "Dan 5:20", "Deu 15:7", "Deu 2:30", "Exo 10:1", "Exo 10:20", "Exo 10:27", "Exo 11:10", "Exo 14:17", "Exo 14:4", "Exo 14:8", "Exo 4:21", "Exo 7:13", "Exo 7:14", "Exo 7:22", "Exo 7:3", "Exo 8:15", "Exo 8:19", "Exo 8:32", "Exo 9:12", "Exo 9:34", "Exo 9:35", "Exo 9:7", "Heb 3:13", "Heb 3:15", "Heb 3:8", "Heb 4:7", "Isa 63:17", "Job 9:4", "Jos 11:20", "Psa 95:8", "Rom 9:18"]
  the verses, with their stored structure:
    - 1Sa 6:6: Why should you harden your hearts as the Egyptians and Pharaoh hardened their hearts? After he had dealt severely with them, did they not send the people away, and they departed?
    - 2Ch 36:13: He also rebelled against King Nebuchadnezzar, who had made him swear by God. He stiffened his neck and hardened his heart against turning to the Lord, the God of Israel.
    - Dan 5:20: But when his heart was lifted up and his spirit was hardened so that he dealt proudly, he was brought down from his kingly throne, and his glory was taken from him.
    - Deu 15:7: “ If among you, one of your brothers should become poor, in any of your towns within your land that the Lord your God is giving you, you shall not harden your heart or shut your hand against your poor brother,
    - Deu 2:30: But Sihon the king of Heshbon would not let us pass by him, for the Lord your God hardened his spirit and made his heart obstinate, that he might give him into your hand, as he is this day.
    - Exo 10:1: Then the Lord said to Moses, “ Go in to Pharaoh, for I have hardened his heart and the heart of his servants, that I may show these signs of mine among them,
    - Exo 10:20: But the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go.
    - Exo 10:27: But the Lord hardened Pharaoh’s heart, and he would not let them go.
    - Exo 11:10: Moses and Aaron did all these wonders before Pharaoh, and the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go out of his land.
    - Exo 14:17: And I will harden the hearts of the Egyptians so that they shall go in after them, and I will get glory over Pharaoh and all his host, his chariots, and his horsemen.
    - Exo 14:4: And I will harden Pharaoh’s heart, and he will pursue them, and I will get glory over Pharaoh and all his host, and the Egyptians shall know that I am the Lord.” And they did so.
    - Exo 14:8: And the Lord hardened the heart of Pharaoh king of Egypt, and he pursued the people of Israel while the people of Israel were going out defiantly.
    - Exo 4:21: And the Lord said to Moses, “ When you go back to Egypt, see that you do before Pharaoh all the miracles that I have put in your power. But I will harden his heart, so that he will not let the people go.
    - Exo 7:13: Still Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 7:14: Then the Lord said to Moses, “ Pharaoh’s heart is hardened; he refuses to let the people go.
    - Exo 7:22: But the magicians of Egypt did the same by their secret arts. So Pharaoh’s heart remained hardened, and he would not listen to them, as the Lord had said.
    - Exo 7:3: But I will harden Pharaoh’s heart, and though I multiply my signs and wonders in the land of Egypt,
    - Exo 8:15: But when Pharaoh saw that there was a respite, he hardened his heart and would not listen to them, as the Lord had said.
    - Exo 8:19: Then the magicians said to Pharaoh, “ This is the finger of God.” But Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 8:32: But Pharaoh hardened his heart this time also, and did not let the people go.
    - Exo 9:12: But the Lord hardened the heart of Pharaoh, and he did not listen to them, as the Lord had spoken to Moses.
    - Exo 9:34: But when Pharaoh saw that the rain and the hail and the thunder had ceased, he sinned yet again and hardened his heart, he and his servants.
    - Exo 9:35: So the heart of Pharaoh was hardened, and he did not let the people of Israel go, just as the Lord had spoken through Moses.
    - Exo 9:7: And Pharaoh sent, and behold, not one of the livestock of Israel was dead. But the heart of Pharaoh was hardened, and he did not let the people go.
    - Heb 3:13: But exhort one another every day, as long as it is called “ today,” that none of you may be hardened by the deceitfulness of sin.
    - Heb 3:15: As it is said, “ Today, if you hear his voice, do not harden your hearts as in the rebellion.”
    - Heb 3:8: do not harden your hearts as in the rebellion, on the day of testing in the wilderness,
    - Heb 4:7: again he appoints a certain day, “ Today,” saying through David so long afterward, in the words already quoted, “ Today, if you hear his voice, do not harden your hearts.”
    - Isa 63:17: O Lord, why do you make us wander from your ways and harden our heart, so that we fear you not? Return for the sake of your servants, the tribes of your heritage.
    - Job 9:4: He is wise in heart and mighty in strength — who has hardened himself against him, and succeeded?—
    - Jos 11:20: For it was the Lord’s doing to harden their hearts that they should come against Israel in battle, in order that they should be devoted to destruction and should receive no mercy but be destroyed, just as the Lord commanded Moses.
    - Psa 95:8: do not harden your hearts, as at Meribah, as on the day at Massah in the wilderness,
    - Rom 9:18: So then he has mercy on whomever he wills, and he hardens whomever he wills.
- observation: 24416
  step: 1.1
  item: group-definition
  kind: group
  text: Made dull: hearts or minds made callous and unperceiving, the Greek verb and its noun, set beside not understanding, not perceiving or not seeing (Mar 6:52, Mar 8:17, Joh 12:40, 2Cor 3:14), and said of Israel as a group in part and for a time (Rom 11:7, Rom 11:25); the image is of a callus, a covering that dulls, rather than a will set against a demand.
  basis: read
  grounds: to harden, deaden, make dull
  traces: [24387, 24388, 24389, 24402]
  verses: ["2Cor 3:14", "Joh 12:40", "Mar 6:52", "Mar 8:17", "Rom 11:25", "Rom 11:7"]
  the verses, with their stored structure:
    - 2Cor 3:14: But their minds were hardened. For to this day, when they read the old covenant, that same veil remains unlifted, because only through Christ is it taken away.
    - Joh 12:40: “He has blinded their eyes and hardened their heart, lest they see with their eyes, and understand with their heart, and turn, and I would heal them.”
    - Mar 6:52: for they did not understand about the loaves, but their hearts were hardened.
    - Mar 8:17: And Jesus, aware of this, said to them, “ Why are you discussing the fact that you have no bread? Do you not yet perceive or understand? Are your hearts hardened?
    - Rom 11:25: Lest you be wise in your own sight, I do not want you to be unaware of this mystery, brothers: a partial hardening has come upon Israel, until the fullness of the Gentiles has come in.
    - Rom 11:7: What then? Israel failed to obtain what it was seeking. The elect obtained it, but the rest were hardened,
- observation: 24417
  step: 1.1
  item: group-definition
  kind: group
  text: Hardened skin: a literal bodily hardening in Job 7:5, the skin of a sick man crusting and breaking open again, the one occurrence of the subgroup where the word names a physical surface and not a heart, spirit or person.
  basis: stated
  grounds: my skin hardens, then breaks out afresh
  traces: [24404]
  verses: ["Job 7:5"]
  the verses, with their stored structure:
    - Job 7:5: My flesh is clothed with worms and dirt; my skin hardens, then breaks out afresh.
- observation: 24418
  step: 1.2
  item: strong-enrichment
  kind: enrichment
  text: The lexicon bears out the sense through three images. Strength: H2388G (Qal grow firm, grow rigid in a bad sense; Piel make firm), H0553 (Piel make firm, make obstinate) and the Aramaic H8631 (grow strong, figuratively grow arrogant, Dan 5:20). Weight: H3513H and the adjective H3515 (make heavy, and also dull or unresponsive, Exo 8:15, Exo 7:14). Hardness: H7185 and H7188 (make hard, stiff, stubborn, Exo 7:3, Isa 63:17) and G4645 (make obstinate; LSJ sets it against softening, and in Rom 9:18 it stands as the negation of showing mercy). The weight root also carries dull, which touches the next sense. H0589, H2005, H0834A, H3588A and H1961 are function words or the verb to be stored on the surface (Exo 14:17, Exo 10:1, 1Sa 6:6, Jos 11:20), not words of hardening.
  basis: read
  grounds: to make rigid, make hard
  traces: [24415]
  verses: ["1Sa 6:6", "2Ch 36:13", "Dan 5:20", "Deu 15:7", "Deu 2:30", "Exo 10:1", "Exo 10:20", "Exo 10:27", "Exo 11:10", "Exo 14:17", "Exo 14:4", "Exo 14:8", "Exo 4:21", "Exo 7:13", "Exo 7:14", "Exo 7:22", "Exo 7:3", "Exo 8:15", "Exo 8:19", "Exo 8:32", "Exo 9:12", "Exo 9:34", "Exo 9:35", "Exo 9:7", "Heb 3:13", "Heb 3:15", "Heb 3:8", "Heb 4:7", "Isa 63:17", "Job 9:4", "Jos 11:20", "Psa 95:8", "Rom 9:18"]
  the verses, with their stored structure:
    - 1Sa 6:6: Why should you harden your hearts as the Egyptians and Pharaoh hardened their hearts? After he had dealt severely with them, did they not send the people away, and they departed?
    - 2Ch 36:13: He also rebelled against King Nebuchadnezzar, who had made him swear by God. He stiffened his neck and hardened his heart against turning to the Lord, the God of Israel.
    - Dan 5:20: But when his heart was lifted up and his spirit was hardened so that he dealt proudly, he was brought down from his kingly throne, and his glory was taken from him.
    - Deu 15:7: “ If among you, one of your brothers should become poor, in any of your towns within your land that the Lord your God is giving you, you shall not harden your heart or shut your hand against your poor brother,
    - Deu 2:30: But Sihon the king of Heshbon would not let us pass by him, for the Lord your God hardened his spirit and made his heart obstinate, that he might give him into your hand, as he is this day.
    - Exo 10:1: Then the Lord said to Moses, “ Go in to Pharaoh, for I have hardened his heart and the heart of his servants, that I may show these signs of mine among them,
    - Exo 10:20: But the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go.
    - Exo 10:27: But the Lord hardened Pharaoh’s heart, and he would not let them go.
    - Exo 11:10: Moses and Aaron did all these wonders before Pharaoh, and the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go out of his land.
    - Exo 14:17: And I will harden the hearts of the Egyptians so that they shall go in after them, and I will get glory over Pharaoh and all his host, his chariots, and his horsemen.
    - Exo 14:4: And I will harden Pharaoh’s heart, and he will pursue them, and I will get glory over Pharaoh and all his host, and the Egyptians shall know that I am the Lord.” And they did so.
    - Exo 14:8: And the Lord hardened the heart of Pharaoh king of Egypt, and he pursued the people of Israel while the people of Israel were going out defiantly.
    - Exo 4:21: And the Lord said to Moses, “ When you go back to Egypt, see that you do before Pharaoh all the miracles that I have put in your power. But I will harden his heart, so that he will not let the people go.
    - Exo 7:13: Still Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 7:14: Then the Lord said to Moses, “ Pharaoh’s heart is hardened; he refuses to let the people go.
    - Exo 7:22: But the magicians of Egypt did the same by their secret arts. So Pharaoh’s heart remained hardened, and he would not listen to them, as the Lord had said.
    - Exo 7:3: But I will harden Pharaoh’s heart, and though I multiply my signs and wonders in the land of Egypt,
    - Exo 8:15: But when Pharaoh saw that there was a respite, he hardened his heart and would not listen to them, as the Lord had said.
    - Exo 8:19: Then the magicians said to Pharaoh, “ This is the finger of God.” But Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 8:32: But Pharaoh hardened his heart this time also, and did not let the people go.
    - Exo 9:12: But the Lord hardened the heart of Pharaoh, and he did not listen to them, as the Lord had spoken to Moses.
    - Exo 9:34: But when Pharaoh saw that the rain and the hail and the thunder had ceased, he sinned yet again and hardened his heart, he and his servants.
    - Exo 9:35: So the heart of Pharaoh was hardened, and he did not let the people of Israel go, just as the Lord had spoken through Moses.
    - Exo 9:7: And Pharaoh sent, and behold, not one of the livestock of Israel was dead. But the heart of Pharaoh was hardened, and he did not let the people go.
    - Heb 3:13: But exhort one another every day, as long as it is called “ today,” that none of you may be hardened by the deceitfulness of sin.
    - Heb 3:15: As it is said, “ Today, if you hear his voice, do not harden your hearts as in the rebellion.”
    - Heb 3:8: do not harden your hearts as in the rebellion, on the day of testing in the wilderness,
    - Heb 4:7: again he appoints a certain day, “ Today,” saying through David so long afterward, in the words already quoted, “ Today, if you hear his voice, do not harden your hearts.”
    - Isa 63:17: O Lord, why do you make us wander from your ways and harden our heart, so that we fear you not? Return for the sake of your servants, the tribes of your heritage.
    - Job 9:4: He is wise in heart and mighty in strength — who has hardened himself against him, and succeeded?—
    - Jos 11:20: For it was the Lord’s doing to harden their hearts that they should come against Israel in battle, in order that they should be devoted to destruction and should receive no mercy but be destroyed, just as the Lord commanded Moses.
    - Psa 95:8: do not harden your hearts, as at Meribah, as on the day at Massah in the wilderness,
    - Rom 9:18: So then he has mercy on whomever he wills, and he hardens whomever he wills.
- observation: 24419
  step: 1.2
  item: strong-enrichment
  kind: enrichment
  text: The lexicon bears out the sense: G4456 is to turn to stone or to form a callus (LSJ), in the passive to become callous, unimpressible, dull (Mar 6:52, Mar 8:17, Rom 11:7, 2Cor 3:14), and G4457 is the process of a callus reuniting bones, used figuratively for obtuseness or blindness of the heart (Rom 11:25). Mounce also gives stubbornness for the noun, so the line to the sense of being made unyielding is not sharp in the lexicon; the verses of this subgroup set it beside not perceiving.
  basis: read
  grounds: to harden, deaden, make dull
  traces: [24416]
  verses: ["2Cor 3:14", "Joh 12:40", "Mar 6:52", "Mar 8:17", "Rom 11:25", "Rom 11:7"]
  the verses, with their stored structure:
    - 2Cor 3:14: But their minds were hardened. For to this day, when they read the old covenant, that same veil remains unlifted, because only through Christ is it taken away.
    - Joh 12:40: “He has blinded their eyes and hardened their heart, lest they see with their eyes, and understand with their heart, and turn, and I would heal them.”
    - Mar 6:52: for they did not understand about the loaves, but their hearts were hardened.
    - Mar 8:17: And Jesus, aware of this, said to them, “ Why are you discussing the fact that you have no bread? Do you not yet perceive or understand? Are your hearts hardened?
    - Rom 11:25: Lest you be wise in your own sight, I do not want you to be unaware of this mystery, brothers: a partial hardening has come upon Israel, until the fullness of the Gentiles has come in.
    - Rom 11:7: What then? Israel failed to obtain what it was seeking. The elect obtained it, but the rest were hardened,
- observation: 24420
  step: 1.2
  item: strong-enrichment
  kind: enrichment
  text: For Job 7:5 the lexicon gives H7280C only the bare gloss to harden, with no range, no LSJ and no Mounce entry; its related words are the homonyms of the same letters meaning to disturb and to rest. The sense of skin crusting rests on the verse, and the lexicon is a gap here, named and not filled.
  basis: stated
  grounds: my skin hardens, then breaks out afresh
  traces: [24417]
  verses: ["Job 7:5"]
  the verses, with their stored structure:
    - Job 7:5: My flesh is clothed with worms and dirt; my skin hardens, then breaks out afresh.
