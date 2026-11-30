# ReadEvidence -- harden / hardening -- step 2.1 -- packet 22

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

2026-11-30T05:30:32Z

## batch

- observations: 38
- left_after_this: 0
- evidence_in_scope: 160
- observations_in_scope: 166

## code_checks

- passes: true
- findings: {"unmarked": [], "no_node": [], "word_missing": [], "traced_dead": [], "duplicate_text": [], "b1_not_traced_by_a_sense": [], "sense_not_traced_by_2_1": [], "older_open": []}

## observations

- observation: 13651
  step: older (prior-capture)
  item: null
  kind: link
  text: go astray in their heart → provoked → swore in my wrath → shall not enter (Heb 3:10–11); exhort one another every day → none hardened (3:13); unable to enter because of unbelief (3:19).
  basis: stated
  grounds: null
  traces: []
  verses: ["Heb 3:10", "Heb 3:11", "Heb 3:13", "Heb 3:19"]
  the verses, with their stored structure:
    - Heb 3:10: Therefore I was provoked with that generation, and said, ‘They always go astray in their heart; they have not known my ways.’
    - Heb 3:11: As I swore in my wrath, ‘They shall not enter my rest.’”
    - Heb 3:13: But exhort one another every day, as long as it is called “ today,” that none of you may be hardened by the deceitfulness of sin.
    - Heb 3:19: So we see that they were unable to enter because of unbelief.
- observation: 13764
  step: older (prior-capture)
  item: null
  kind: term
  text: The same root, used of God, means glory: kaved, "to be heavy", is the word for Pharaoh's hardened heart (Exo 8:15, 32; 9:34; 10:1), and in the same narrative God says "I will harden [chazaq] Pharaoh's heart ... and I will get glory [kaved] over Pharaoh" (Exo 14:4, 17); the root that makes the human heart heavy makes God glorious (also Lev 10:3; Isa 26:15; Hag 1:8; Eze 28:22; 39:13).
  basis: stated
  grounds: null
  traces: []
  verses: ["Exo 10:1", "Exo 14:17", "Exo 14:4", "Exo 8:15", "Exo 8:32", "Exo 9:34"]
  the verses, with their stored structure:
    - Exo 10:1: Then the Lord said to Moses, “ Go in to Pharaoh, for I have hardened his heart and the heart of his servants, that I may show these signs of mine among them,
    - Exo 14:17: And I will harden the hearts of the Egyptians so that they shall go in after them, and I will get glory over Pharaoh and all his host, his chariots, and his horsemen.
    - Exo 14:4: And I will harden Pharaoh’s heart, and he will pursue them, and I will get glory over Pharaoh and all his host, and the Egyptians shall know that I am the Lord.” And they did so.
    - Exo 8:15: But when Pharaoh saw that there was a respite, he hardened his heart and would not listen to them, as the Lord had said.
    - Exo 8:32: But Pharaoh hardened his heart this time also, and did not let the people go.
    - Exo 9:34: But when Pharaoh saw that the rain and the hail and the thunder had ceased, he sinned yet again and hardened his heart, he and his servants.
- observation: 13911
  step: older (prior-capture)
  item: null
  kind: statement
  text: Exo 11:10 "the Lord hardened Pharaoh's heart". Genuine. The offender's heart, hardened. New here (no batch cites it). Moses's hot anger (11:8) is set between God's announcement and the heart that will not yield.
  basis: stated
  grounds: null
  traces: []
  verses: ["Exo 11:10", "Exo 11:8"]
  the verses, with their stored structure:
    - Exo 11:10: Moses and Aaron did all these wonders before Pharaoh, and the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go out of his land.
    - Exo 11:8: And all these your servants shall come down to me and bow down to me, saying, ‘ Get out, you and all the people who follow you.’ And after that I will go out.” And he went out from Pharaoh in hot anger.
- observation: 14534
  step: older (prior-capture)
  item: null
  kind: statement
  text: Part C: Heb 3:10; 3:11; 3:17; 4:3: Hebrews reads Psalm 95 to a new audience:; "Take care, brothers, lest there be in any of you an evil, unbelieving heart, leading you to fall away from the living God. But exhort one another every day, as long as it is called 'today,' that none of you may be hardened by the deceitfulness of sin" (Heb 3:12–13); "So we see that they were unable to enter because of unbelief" (3:19); "let us fear lest any of you should seem to have failed to reach it" (4:1); "we who have believed enter that rest" (4:3); The wilderness provocation is made a daily warning, kept by exhorting one another — part A's "remember and do not forget" (Deu 9:7) in a new form; Seat ; In the verse: Heb 3:10 "go astray in their heart". The fathers'. Genuine; Outside: Heb 3:8, 15 "do not harden your hearts"; 3:12 "evil, unbelieving heart".
  basis: stated
  grounds: null
  traces: []
  verses: ["Deu 9:7", "Heb 3:10", "Heb 3:11", "Heb 3:12", "Heb 3:13", "Heb 3:15", "Heb 3:19", "Heb 3:8", "Heb 4:1", "Heb 4:3"]
  the verses, with their stored structure:
    - Deu 9:7: Remember and do not forget how you provoked the Lord your God to wrath in the wilderness. From the day you came out of the land of Egypt until you came to this place, you have been rebellious against the Lord.
    - Heb 3:10: Therefore I was provoked with that generation, and said, ‘They always go astray in their heart; they have not known my ways.’
    - Heb 3:11: As I swore in my wrath, ‘They shall not enter my rest.’”
    - Heb 3:12: Take care, brothers, lest there be in any of you an evil, unbelieving heart, leading you to fall away from the living God.
    - Heb 3:13: But exhort one another every day, as long as it is called “ today,” that none of you may be hardened by the deceitfulness of sin.
    - Heb 3:15: As it is said, “ Today, if you hear his voice, do not harden your hearts as in the rebellion.”
    - Heb 3:19: So we see that they were unable to enter because of unbelief.
    - Heb 3:8: do not harden your hearts as in the rebellion, on the day of testing in the wilderness,
    - Heb 4:1: Therefore, while the promise of entering his rest still stands, let us fear lest any of you should seem to have failed to reach it.
    - Heb 4:3: For we who have believed enter that rest, as he has said, “ As I swore in my wrath, ‘They shall not enter my rest,’” although his works were finished from the foundation of the world.
- observation: 14585
  step: older (prior-capture)
  item: null
  kind: statement
  text: Where it comes from: From accumulated provocation: "since the day their fathers came out of Egypt, even to this day" (2Ki 21:15); From the king's heart hardened against turning: Zedekiah "stiffened his neck and hardened his heart against turning to the Lord" (2Ch 36:13).
  basis: stated
  grounds: null
  traces: []
  verses: ["2Ch 36:13"]
  the verses, with their stored structure:
    - 2Ch 36:13: He also rebelled against King Nebuchadnezzar, who had made him swear by God. He stiffened his neck and hardened his heart against turning to the Lord, the God of Israel.
- observation: 15113
  step: older (prior-capture)
  item: null
  kind: statement
  text: The heart rises out of what it has been given. This is the clearest single pattern in the batch, and the verses state it each time: Strength. Uzziah "was marvelously helped, till he was strong. But when he was strong, he grew proud, to his destruction" (2Ch 26:15–16); Healing and honour. Hezekiah was healed, given a sign, and "exalted in the sight of all nations". Then: "But Hezekiah did not make return according to the benefit done to him, for his heart was proud" (2Ch 32:23–25). Here pride is a failure to return what was received. It was humbled the next verse (32:26, carried from M09); Greatness and majesty. "the Most High God gave Nebuchadnezzar your father kingship and greatness and glory and majesty ... But when his heart was lifted up and his spirit was hardened so that he dealt proudly, he was brought down" (Dan 5:18–20). It lasted "until he knew that the Most High God rules the kingdom of mankind" (5:21); Wealth. "by your great wisdom in your trade you have increased your wealth, and your heart has become proud in your wealth" (Eze 28:5); Beauty. "You were blameless in your ways from the day you were created, till unrighteousness was found in you ... Your heart was proud because of your beauty; you corrupted your wisdom for the sake of your splendor" (Eze 28:15–17); Height. The cedar God made beautiful ("I made it beautiful", Eze 31:9): "its heart was proud of its height" (31:10).
  basis: stated
  grounds: null
  traces: []
  verses: ["2Ch 26:15", "2Ch 26:16", "2Ch 32:24", "2Ch 32:25", "Dan 5:18", "Dan 5:19", "Dan 5:20", "Dan 5:21", "Eze 28:15", "Eze 28:17", "Eze 28:5", "Eze 31:10"]
  the verses, with their stored structure:
    - 2Ch 26:15: In Jerusalem he made machines, invented by skillful men, to be on the towers and the corners, to shoot arrows and great stones. And his fame spread far, for he was marvelously helped, till he was strong.
    - 2Ch 26:16: But when he was strong, he grew proud, to his destruction. For he was unfaithful to the Lord his God and entered the temple of the Lord to burn incense on the altar of incense.
    - 2Ch 32:24: In those days Hezekiah became sick and was at the point of death, and he prayed to the Lord, and he answered him and gave him a sign.
    - 2Ch 32:25: But Hezekiah did not make return according to the benefit done to him, for his heart was proud. Therefore wrath came upon him and Judah and Jerusalem.
    - Dan 5:18: O king, the Most High God gave Nebuchadnezzar your father kingship and greatness and glory and majesty.
    - Dan 5:19: And because of the greatness that he gave him, all peoples, nations, and languages trembled and feared before him. Whom he would, he killed, and whom he would, he kept alive; whom he would, he raised up, and whom he would, he humbled.
    - Dan 5:20: But when his heart was lifted up and his spirit was hardened so that he dealt proudly, he was brought down from his kingly throne, and his glory was taken from him.
    - Dan 5:21: He was driven from among the children of mankind, and his mind was made like that of a beast, and his dwelling was with the wild donkeys. He was fed grass like an ox, and his body was wet with the dew of heaven, until he knew that the Most High God rules the kingdom of mankind and sets over it whom he will.
    - Eze 28:15: You were blameless in your ways from the day you were created, till unrighteousness was found in you.
    - Eze 28:17: Your heart was proud because of your beauty; you corrupted your wisdom for the sake of your splendor. I cast you to the ground; I exposed you before kings, to feast their eyes on you.
    - Eze 28:5: by your great wisdom in your trade you have increased your wealth, and your heart has become proud in your wealth —
    - Eze 31:10: “ Therefore thus says the Lord God: Because it towered high and set its top among the clouds, and its heart was proud of its height,
- observation: 15330
  step: older (prior-capture)
  item: null
  kind: statement
  text: In every group with an inner bearing, the verses set it against a rising. Humbling oneself answers pride of heart (2Ch 32:26). Failing to humble oneself goes with a lifted-up self, a hardened heart and a stiff neck (Dan 5:22–23; 2Ch 36:12–13). Being humbled by God is set against the heart that is lifted up in plenty (Deu 8:14). The proud are brought low so that "the Lord alone will be exalted" (Isa 2:11, 17).
  basis: stated
  grounds: null
  traces: []
  verses: ["2Ch 32:26", "2Ch 36:12", "2Ch 36:13", "Dan 5:22", "Deu 8:14", "Isa 2:11", "Isa 2:17"]
  the verses, with their stored structure:
    - 2Ch 32:26: But Hezekiah humbled himself for the pride of his heart, both he and the inhabitants of Jerusalem, so that the wrath of the Lord did not come upon them in the days of Hezekiah.
    - 2Ch 36:12: He did what was evil in the sight of the Lord his God. He did not humble himself before Jeremiah the prophet, who spoke from the mouth of the Lord.
    - 2Ch 36:13: He also rebelled against King Nebuchadnezzar, who had made him swear by God. He stiffened his neck and hardened his heart against turning to the Lord, the God of Israel.
    - Dan 5:22: And you his son, Belshazzar, have not humbled your heart, though you knew all this,
    - Deu 8:14: then your heart be lifted up, and you forget the Lord your God, who brought you out of the land of Egypt, out of the house of slavery,
    - Isa 2:11: The haughty looks of man shall be brought low, and the lofty pride of men shall be humbled, and the Lord alone will be exalted in that day.
    - Isa 2:17: And the haughtiness of man shall be humbled, and the lofty pride of men shall be brought low, and the Lord alone will be exalted in that day.
- observation: 15335
  step: older (prior-capture)
  item: null
  kind: statement
  text: What it is set against: pride of heart (2Ch 32:25); "you have lifted up yourself against the Lord" (Dan 5:23), as his father's "heart was lifted up and his spirit was hardened so that he dealt proudly" (5:20); "He stiffened his neck and hardened his heart against turning" (2Ch 36:13); "Do not now be stiff-necked … but yield yourselves" (2Ch 30:8), answered by mocking in some and humbling in others (30:10–11; carried); "How long will you refuse to humble yourself before me?" (Exo 10:3), said to Pharaoh, whose heart is hardened (10:1).
  basis: stated
  grounds: null
  traces: []
  verses: ["2Ch 32:25", "2Ch 36:13", "Dan 5:20", "Exo 10:1", "Exo 10:3"]
  the verses, with their stored structure:
    - 2Ch 32:25: But Hezekiah did not make return according to the benefit done to him, for his heart was proud. Therefore wrath came upon him and Judah and Jerusalem.
    - 2Ch 36:13: He also rebelled against King Nebuchadnezzar, who had made him swear by God. He stiffened his neck and hardened his heart against turning to the Lord, the God of Israel.
    - Dan 5:20: But when his heart was lifted up and his spirit was hardened so that he dealt proudly, he was brought down from his kingly throne, and his glory was taken from him.
    - Exo 10:1: Then the Lord said to Moses, “ Go in to Pharaoh, for I have hardened his heart and the heart of his servants, that I may show these signs of mine among them,
    - Exo 10:3: So Moses and Aaron went in to Pharaoh and said to him, “ Thus says the Lord, the God of the Hebrews, ‘ How long will you refuse to humble yourself before me? Let my people go, that they may serve me.
- observation: 15584
  step: older (prior-capture)
  item: null
  kind: statement
  text: Means, set against the rich: "A rich man's wealth is his strong city; the poverty of the poor is their ruin" (Pro 10:15); "The rich rules over the poor" (Pro 22:7); "The rich shall not give more, and the poor shall not give less" (Exo 30:15); "one of your brothers should become poor … you shall not harden your heart or shut your hand" (Deu 15:7).
  basis: stated
  grounds: null
  traces: []
  verses: ["Deu 15:7", "Exo 30:15", "Pro 10:15", "Pro 22:7"]
  the verses, with their stored structure:
    - Deu 15:7: “ If among you, one of your brothers should become poor, in any of your towns within your land that the Lord your God is giving you, you shall not harden your heart or shut your hand against your poor brother,
    - Exo 30:15: The rich shall not give more, and the poor shall not give less, than the half shekel, when you give the Lord’s offering to make atonement for your lives.
    - Pro 10:15: A rich man’s wealth is his strong city; the poverty of the poor is their ruin.
    - Pro 22:7: The rich rules over the poor, and the borrower is the slave of the lender.
- observation: 15830
  step: older (prior-capture)
  item: null
  kind: statement
  text: H3513H "to honor: heavy" (filed under Grief): what it actually is in these verses: "hardened" (made heavy) the heart of Pharaoh (Exo 8:15, 32; 9:7, 34; 10:1; 1Sa 6:6; Isa 6:10 "ears heavy")
  basis: stated
  grounds: null
  traces: []
  verses: ["1Sa 6:6", "Exo 10:1", "Exo 8:15", "Exo 8:32", "Exo 9:34", "Exo 9:7", "Isa 6:10"]
  the verses, with their stored structure:
    - 1Sa 6:6: Why should you harden your hearts as the Egyptians and Pharaoh hardened their hearts? After he had dealt severely with them, did they not send the people away, and they departed?
    - Exo 10:1: Then the Lord said to Moses, “ Go in to Pharaoh, for I have hardened his heart and the heart of his servants, that I may show these signs of mine among them,
    - Exo 8:15: But when Pharaoh saw that there was a respite, he hardened his heart and would not listen to them, as the Lord had said.
    - Exo 8:32: But Pharaoh hardened his heart this time also, and did not let the people go.
    - Exo 9:34: But when Pharaoh saw that the rain and the hail and the thunder had ceased, he sinned yet again and hardened his heart, he and his servants.
    - Exo 9:7: And Pharaoh sent, and behold, not one of the livestock of Israel was dead. But the heart of Pharaoh was hardened, and he did not let the people go.
    - Isa 6:10: Make the heart of this people dull, and their ears heavy, and blind their eyes; lest they see with their eyes, and hear with their ears, and understand with their hearts, and turn and be healed.”
- observation: 15839
  step: older (prior-capture)
  item: null
  kind: statement
  text: Reverent fear (of God) placed in or governing the heart: "I will put the fear of me in their hearts" (Jer 32:40); "I will give them one heart … that they may fear me forever" (Jer 32:39); "unite my heart to fear your name" (Psa 86:11); "Oh that they had such a heart as this always, to fear me" (Deu 5:29); "my heart stands in awe of your words" (Psa 119:161); Opposite: "harden our heart, so that we fear you not" (Isa 63:17); "Blessed is the one who fears the Lord always, but whoever hardens his heart will fall" (Pro 28:14); "Transgression speaks to the wicked deep in his heart; there is no fear of God before his eyes" (Psa 36:1); [Claude reading] Hardening of heart is set against the fear of God. The fear of God is something God can put into the heart.
  basis: read
  grounds: null
  traces: []
  verses: ["Deu 5:29", "Isa 63:17", "Jer 32:39", "Jer 32:40", "Pro 28:14", "Psa 119:161", "Psa 36:1", "Psa 86:11"]
  the verses, with their stored structure:
    - Deu 5:29: Oh that they had such a heart as this always, to fear me and to keep all my commandments, that it might go well with them and with their descendants forever!
    - Isa 63:17: O Lord, why do you make us wander from your ways and harden our heart, so that we fear you not? Return for the sake of your servants, the tribes of your heritage.
    - Jer 32:39: I will give them one heart and one way, that they may fear me forever, for their own good and the good of their children after them.
    - Jer 32:40: I will make with them an everlasting covenant, that I will not turn away from doing good to them. And I will put the fear of me in their hearts, that they may not turn from me.
    - Pro 28:14: Blessed is the one who fears the Lord always, but whoever hardens his heart will fall into calamity.
    - Psa 119:161: Sin and Shin Princes persecute me without cause, but my heart stands in awe of your words.
    - Psa 36:1: To the choirmaster. Of David, the servant of the Lord. Transgression speaks to the wicked deep in his heart; there is no fear of God before his eyes.
    - Psa 86:11: Teach me your way, O Lord, that I may walk in your truth; unite my heart to fear your name.
- observation: 15932
  step: older (prior-capture)
  item: null
  kind: statement
  text: Wonders set against a hardened heart: "I will harden Pharaoh's heart, and though I multiply my signs and wonders" (Exo 7:3; 4:21; 11:10).
  basis: stated
  grounds: null
  traces: []
  verses: ["Exo 10:1", "Exo 11:10", "Exo 4:21", "Exo 7:3"]
  the verses, with their stored structure:
    - Exo 10:1: Then the Lord said to Moses, “ Go in to Pharaoh, for I have hardened his heart and the heart of his servants, that I may show these signs of mine among them,
    - Exo 11:10: Moses and Aaron did all these wonders before Pharaoh, and the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go out of his land.
    - Exo 4:21: And the Lord said to Moses, “ When you go back to Egypt, see that you do before Pharaoh all the miracles that I have put in your power. But I will harden his heart, so that he will not let the people go.
    - Exo 7:3: But I will harden Pharaoh’s heart, and though I multiply my signs and wonders in the land of Egypt,
- observation: 15980
  step: older (prior-capture)
  item: null
  kind: statement
  text: 3.2 A hardened heart does not listen: "Pharaoh's heart was hardened, and he would not listen" (Exo 7:13, 22; 8:15, 19; 9:12); "They made their hearts diamond-hard lest they should hear the law … sent by his Spirit" (Zec 7:12) [D1]; "a hard forehead and a stubborn heart … not willing to listen" (Eze 3:7); "every one of you follows his stubborn, evil will [heart], refusing to listen to me" (Jer 16:12, d1); "did not obey or incline their ear, but … walked in the stubbornness of their evil hearts" (Jer 7:24; 11:8; 13:10); "if your heart turns away, and you will not hear" (Deu 30:17)
  basis: stated
  grounds: null
  traces: []
  verses: ["Deu 30:17", "Exo 7:13", "Exo 7:22", "Exo 8:15", "Exo 8:19", "Exo 9:12", "Eze 3:7", "Jer 11:8", "Jer 13:10", "Jer 16:12", "Jer 7:24", "Zec 7:12"]
  the verses, with their stored structure:
    - Deu 30:17: But if your heart turns away, and you will not hear, but are drawn away to worship other gods and serve them,
    - Exo 7:13: Still Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 7:22: But the magicians of Egypt did the same by their secret arts. So Pharaoh’s heart remained hardened, and he would not listen to them, as the Lord had said.
    - Exo 8:15: But when Pharaoh saw that there was a respite, he hardened his heart and would not listen to them, as the Lord had said.
    - Exo 8:19: Then the magicians said to Pharaoh, “ This is the finger of God.” But Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 9:12: But the Lord hardened the heart of Pharaoh, and he did not listen to them, as the Lord had spoken to Moses.
    - Eze 3:7: But the house of Israel will not be willing to listen to you, for they are not willing to listen to me: because all the house of Israel have a hard forehead and a stubborn heart.
    - Jer 11:8: Yet they did not obey or incline their ear, but everyone walked in the stubbornness of his evil heart. Therefore I brought upon them all the words of this covenant, which I commanded them to do, but they did not.”
    - Jer 13:10: This evil people, who refuse to hear my words, who stubbornly follow their own heart and have gone after other gods to serve them and worship them, shall be like this loincloth, which is good for nothing.
    - Jer 16:12: and because you have done worse than your fathers, for behold, every one of you follows his stubborn, evil will, refusing to listen to me.
    - Jer 7:24: But they did not obey or incline their ear, but walked in their own counsels and the stubbornness of their evil hearts, and went backward and not forward.
    - Zec 7:12: They made their hearts diamond-hard lest they should hear the law and the words that the Lord of hosts had sent by his Spirit through the former prophets. Therefore great anger came from the Lord of hosts.
- observation: 16066
  step: older (prior-capture)
  item: null
  kind: statement
  text: Verbs of strength are rendered as hardening: the earlier text cites Eze 2:4 and Eze 3:7 for strong of heart rendered stubborn; in Deu 2:30 made his heart obstinate is the Piel of H0553, to be strong, and in Dan 5:20 his spirit was hardened is the Aramaic H8631, to grow strong. These are different roots, not the one verb chazaq the earlier text named.
  basis: stated
  grounds: null
  traces: []
  verses: ["Dan 5:20", "Deu 2:30", "Eze 2:4", "Eze 3:7"]
  the verses, with their stored structure:
    - Dan 5:20: But when his heart was lifted up and his spirit was hardened so that he dealt proudly, he was brought down from his kingly throne, and his glory was taken from him.
    - Deu 2:30: But Sihon the king of Heshbon would not let us pass by him, for the Lord your God hardened his spirit and made his heart obstinate, that he might give him into your hand, as he is this day.
    - Eze 2:4: The descendants also are impudent and stubborn: I send you to them, and you shall say to them, ‘ Thus says the Lord God.’
    - Eze 3:7: But the house of Israel will not be willing to listen to you, for they are not willing to listen to me: because all the house of Israel have a hard forehead and a stubborn heart.
- observation: 16069
  step: older (prior-capture)
  item: null
  kind: statement
  text: Hardening | "I will harden [*strengthen*] his heart" (Exo 4:21); "Pharaoh's heart was hardened" (Exo 7:13, 22; 8:19; 9:12, 35; 10:20, 27; 11:10; 14:4, 8, 17); "to harden their hearts … that they should come against Israel" (Jos 11:20); "you shall not harden your heart or shut your hand against your poor brother" (Deu 15:7); Zedekiah "hardened his heart against turning to the Lord" (2Ch 36:13)
  basis: stated
  grounds: null
  traces: []
  verses: ["2Ch 36:13", "Deu 15:7", "Exo 10:20", "Exo 10:27", "Exo 11:10", "Exo 14:17", "Exo 14:4", "Exo 14:8", "Exo 4:21", "Exo 7:13", "Exo 7:22", "Exo 8:19", "Exo 9:12", "Exo 9:35", "Jos 11:20"]
  the verses, with their stored structure:
    - 2Ch 36:13: He also rebelled against King Nebuchadnezzar, who had made him swear by God. He stiffened his neck and hardened his heart against turning to the Lord, the God of Israel.
    - Deu 15:7: “ If among you, one of your brothers should become poor, in any of your towns within your land that the Lord your God is giving you, you shall not harden your heart or shut your hand against your poor brother,
    - Exo 10:20: But the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go.
    - Exo 10:27: But the Lord hardened Pharaoh’s heart, and he would not let them go.
    - Exo 11:10: Moses and Aaron did all these wonders before Pharaoh, and the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go out of his land.
    - Exo 14:17: And I will harden the hearts of the Egyptians so that they shall go in after them, and I will get glory over Pharaoh and all his host, his chariots, and his horsemen.
    - Exo 14:4: And I will harden Pharaoh’s heart, and he will pursue them, and I will get glory over Pharaoh and all his host, and the Egyptians shall know that I am the Lord.” And they did so.
    - Exo 14:8: And the Lord hardened the heart of Pharaoh king of Egypt, and he pursued the people of Israel while the people of Israel were going out defiantly.
    - Exo 4:21: And the Lord said to Moses, “ When you go back to Egypt, see that you do before Pharaoh all the miracles that I have put in your power. But I will harden his heart, so that he will not let the people go.
    - Exo 7:13: Still Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 7:22: But the magicians of Egypt did the same by their secret arts. So Pharaoh’s heart remained hardened, and he would not listen to them, as the Lord had said.
    - Exo 8:19: Then the magicians said to Pharaoh, “ This is the finger of God.” But Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 9:12: But the Lord hardened the heart of Pharaoh, and he did not listen to them, as the Lord had spoken to Moses.
    - Exo 9:35: So the heart of Pharaoh was hardened, and he did not let the people of Israel go, just as the Lord had spoken through Moses.
    - Jos 11:20: For it was the Lord’s doing to harden their hearts that they should come against Israel in battle, in order that they should be devoted to destruction and should receive no mercy but be destroyed, just as the Lord commanded Moses.
- observation: 16121
  step: older (prior-capture)
  item: null
  kind: statement
  text: In Joh 12:40 blinding the eyes and hardening the heart are two acts of one subject, joined by and, followed by a purpose clause with seeing with the eyes and understanding with the heart; the earlier list also cited Mar 10:49, Luk 4:18 and 2Sa 5:8, which speak of the blind and not of hardening.
  basis: stated
  grounds: null
  traces: []
  verses: ["2Sa 5:8", "Joh 12:40", "Luk 4:18", "Mar 10:49"]
  the verses, with their stored structure:
    - 2Sa 5:8: And David said on that day, “ Whoever would strike the Jebusites, let him get up the water shaft to attack ‘the lame and the blind,’ who are hated by David’s soul.” Therefore it is said, “The blind and the lame shall not come into the house.”
    - Joh 12:40: “He has blinded their eyes and hardened their heart, lest they see with their eyes, and understand with their heart, and turn, and I would heal them.”
    - Luk 4:18: “The Spirit of the Lord is upon me, because he has anointed me to proclaim good news to the poor. He has sent me to proclaim liberty to the captives and recovering of sight to the blind, to set at liberty those who are oppressed,
    - Mar 10:49: And Jesus stopped and said, “ Call him.” And they called the blind man, saying to him, “Take heart. Get up; he is calling you.”
- observation: 16213
  step: older (prior-capture)
  item: null
  kind: statement
  text: In Exo 9:7 Pharaoh sends and finds that the livestock of Israel did not die, and the next clause, opened by but, is that his heart was heavy and he did not let the people go: the verse sets what he learned and the heavy heart in sequence.
  basis: stated
  grounds: null
  traces: []
  verses: ["Exo 9:7"]
  the verses, with their stored structure:
    - Exo 9:7: And Pharaoh sent, and behold, not one of the livestock of Israel was dead. But the heart of Pharaoh was hardened, and he did not let the people go.
- observation: 16400
  step: older (prior-capture)
  item: null
  kind: statement
  text: Testing God: "They tested God in their heart by demanding the food they craved [*for their nephesh*]" (Psa 78:18); "do not harden your hearts as in the rebellion, on the day of testing" (Heb 3:8).
  basis: stated
  grounds: null
  traces: []
  verses: ["Heb 3:8", "Psa 78:18"]
  the verses, with their stored structure:
    - Heb 3:8: do not harden your hearts as in the rebellion, on the day of testing in the wilderness,
    - Psa 78:18: They tested God in their heart by demanding the food they craved.
- observation: 16572
  step: older (prior-capture)
  item: null
  kind: statement
  text: Sin and hardening: "he sinned yet again and hardened his heart" (Exo 9:34).
  basis: stated
  grounds: null
  traces: []
  verses: ["Exo 9:34"]
  the verses, with their stored structure:
    - Exo 9:34: But when Pharaoh saw that the rain and the hail and the thunder had ceased, he sinned yet again and hardened his heart, he and his servants.
- observation: 16691
  step: older (prior-capture)
  item: null
  kind: statement
  text: 9.2 The proud and the lowly spirit: "Pride goes before destruction, and a haughty spirit before a fall" (Pro 16:18) [H1]; "the patient in spirit is better than the proud in spirit" (Ecc 7:8) [H1]; "One's pride will bring him low, but he who is lowly in spirit will obtain honor" (Pro 29:23) [H1]; "It is better to be of a lowly spirit with the poor than to divide the spoil with the proud" (Pro 16:19) [H1]; "when his heart was lifted up and his spirit was hardened so that he dealt proudly, he was brought down" (Dan 5:20) [H1] — heart lifted, spirit hardened, then Dan 5:22 "you … have not humbled your heart" (§10); [Claude reading] Pride and lowliness are predicated of the human spirit as freely as of the heart. Here the spirit is the *carriage* of the person, high or low. This is one of the most concentrated human-spirit groups in the batch.
  basis: read
  grounds: null
  traces: []
  verses: ["Dan 5:20", "Dan 5:22", "Ecc 7:8", "Pro 16:18", "Pro 16:19", "Pro 29:23"]
  the verses, with their stored structure:
    - Dan 5:20: But when his heart was lifted up and his spirit was hardened so that he dealt proudly, he was brought down from his kingly throne, and his glory was taken from him.
    - Dan 5:22: And you his son, Belshazzar, have not humbled your heart, though you knew all this,
    - Ecc 7:8: Better is the end of a thing than its beginning, and the patient in spirit is better than the proud in spirit.
    - Pro 16:18: Pride goes before destruction, and a haughty spirit before a fall.
    - Pro 16:19: It is better to be of a lowly spirit with the poor than to divide the spoil with the proud.
    - Pro 29:23: One’s pride will bring him low, but he who is lowly in spirit will obtain honor.
- observation: 16716
  step: older (prior-capture)
  item: null
  kind: statement
  text: The heart toward the poor: "you shall not harden your heart or shut your hand against your poor brother" (Deu 15:7).
  basis: stated
  grounds: null
  traces: []
  verses: ["Deu 15:7"]
  the verses, with their stored structure:
    - Deu 15:7: “ If among you, one of your brothers should become poor, in any of your towns within your land that the Lord your God is giving you, you shall not harden your heart or shut your hand against your poor brother,
- observation: 16731
  step: older (prior-capture)
  item: null
  kind: statement
  text: Hardened: "the Lord hardened the heart of Pharaoh king of Egypt" (Exo 14:8; 4:21); "the Lord your God hardened his spirit and made his heart obstinate, that he might give him into your hand" (Deu 2:30) [H1] (Sihon)
  basis: stated
  grounds: null
  traces: []
  verses: ["Deu 2:30", "Exo 14:8", "Exo 4:21"]
  the verses, with their stored structure:
    - Deu 2:30: But Sihon the king of Heshbon would not let us pass by him, for the Lord your God hardened his spirit and made his heart obstinate, that he might give him into your hand, as he is this day.
    - Exo 14:8: And the Lord hardened the heart of Pharaoh king of Egypt, and he pursued the people of Israel while the people of Israel were going out defiantly.
    - Exo 4:21: And the Lord said to Moses, “ When you go back to Egypt, see that you do before Pharaoh all the miracles that I have put in your power. But I will harden his heart, so that he will not let the people go.
- observation: 16735
  step: older (prior-capture)
  item: null
  kind: statement
  text: 1.2 The heart that claims a throne: "You said in your heart, 'I will ascend to heaven … I will set my throne on high'" (Isa 14:13); "in his own mind he shall become great … he shall even rise up against the Prince of princes" (Dan 8:25); "in her heart she says, 'I sit as a queen, I am no widow'" (Rev 18:7); "the arrogant heart of the king of Assyria" (Isa 10:12); "Your heart was proud because of your beauty … I exposed you before kings" (Eze 28:17); "when his heart was lifted up and his spirit was hardened … he was brought down from his kingly throne" (Dan 5:20). Then "his mind was made like that of a beast … until he knew that the Most High God rules the kingdom of mankind" (5:21). See Batch G §14.10.
  basis: stated
  grounds: null
  traces: []
  verses: ["Dan 5:20", "Dan 5:21", "Dan 8:25", "Eze 28:17", "Isa 10:12", "Isa 14:13", "Rev 18:7"]
  the verses, with their stored structure:
    - Dan 5:20: But when his heart was lifted up and his spirit was hardened so that he dealt proudly, he was brought down from his kingly throne, and his glory was taken from him.
    - Dan 5:21: He was driven from among the children of mankind, and his mind was made like that of a beast, and his dwelling was with the wild donkeys. He was fed grass like an ox, and his body was wet with the dew of heaven, until he knew that the Most High God rules the kingdom of mankind and sets over it whom he will.
    - Dan 8:25: By his cunning he shall make deceit prosper under his hand, and in his own mind he shall become great. Without warning he shall destroy many. And he shall even rise up against the Prince of princes, and he shall be broken —but by no human hand.
    - Eze 28:17: Your heart was proud because of your beauty; you corrupted your wisdom for the sake of your splendor. I cast you to the ground; I exposed you before kings, to feast their eyes on you.
    - Isa 10:12: When the Lord has finished all his work on Mount Zion and on Jerusalem, he will punish the speech of the arrogant heart of the king of Assyria and the boastful look in his eyes.
    - Isa 14:13: You said in your heart, ‘I will ascend to heaven; above the stars of God I will set my throne on high; I will sit on the mount of assembly in the far reaches of the north;
    - Rev 18:7: As she glorified herself and lived in luxury, so give her a like measure of torment and mourning, since in her heart she says, ‘I sit as a queen, I am no widow, and mourning I shall never see.’
- observation: 16808
  step: older (prior-capture)
  item: null
  kind: statement
  text: 4.2 Going astray — five agents: The heart itself: "a people who go astray in their heart" (Psa 95:10); The spirit, with a way back: "those who go astray in spirit will come to understanding" (Isa 29:24) [H1]; A foreign spirit: "a spirit of whoredom has led them astray" (Hos 4:12) [X]; "The Lord has mingled within her a spirit of confusion … as a drunken man staggers" (Isa 19:14) [X]; God: "O Lord, why do you make us wander from your ways and harden our heart?" (Isa 63:17). Context 63:1–6, 15–17: this complaint follows the divine warrior's "day of vengeance was in my heart" (63:4) and a plea that "the stirring of your inner parts and your compassion are held back" (63:15). → §6.1; The loss of understanding: "He takes away understanding [*heart*] from the chiefs … and makes them wander in a trackless waste" (Job 12:24)
  basis: stated
  grounds: null
  traces: []
  verses: ["Hos 4:12", "Isa 19:14", "Isa 29:24", "Isa 63:15", "Isa 63:17", "Isa 63:4", "Job 12:24", "Psa 95:10"]
  the verses, with their stored structure:
    - Hos 4:12: My people inquire of a piece of wood, and their walking staff gives them oracles. For a spirit of whoredom has led them astray, and they have left their God to play the whore.
    - Isa 19:14: The Lord has mingled within her a spirit of confusion, and they will make Egypt stagger in all its deeds, as a drunken man staggers in his vomit.
    - Isa 29:24: And those who go astray in spirit will come to understanding, and those who murmur will accept instruction.”
    - Isa 63:15: Look down from heaven and see, from your holy and beautiful habitation. Where are your zeal and your might? The stirring of your inner parts and your compassion are held back from me.
    - Isa 63:17: O Lord, why do you make us wander from your ways and harden our heart, so that we fear you not? Return for the sake of your servants, the tribes of your heritage.
    - Isa 63:4: For the day of vengeance was in my heart, and my year of redemption had come.
    - Job 12:24: He takes away understanding from the chiefs of the people of the earth and makes them wander in a trackless waste.
    - Psa 95:10: For forty years I loathed that generation and said, “They are a people who go astray in their heart, and they have not known my ways.”
