# ReadElements -- entice / putting to the test -- step 3.1 -- packet 40

## What to do

Step 3.1, the elements of one subgroup (stage 4, C1; the end of the loop for the subgroup): what the evidence of the subgroup shows of the elements of a behaviour of the inner being. The input is the evidence observations of the subgroup by marker (`to_take_up`, the senses first, then the 2.1 findings and the older evidence), not the verses; the verses are kept for an occasional read-back. A finding is a building block, never a claim about the behaviour as a whole (that is stage 5).

Read:
- Read the observations to take up, in order: the senses (1.1) and their enrichments (1.2) first, then the 2.1 findings (pairings, qualifiers, entities, direction, double meanings), then the older evidence. The inner-being workings work more with the senses than with the surfaces, so findings rest on the senses first.
- For each item a finding may use (`uses`): what is done and its mode (operation, with its chain), whether a refusal or a pursuit (polarity), what it is directed at (object), the outward act (enactment), the other party with the route (party), the circumstance, and what a qualifier or a variation of the word gives the working (role, the dimension). Never the meaning of the word (stage 1).
- Read the older inner-being observations (`older_inner_being`) with them: each is considered first, accepted with a trace to evidence, restated where it says more than the evidence, consumed where a finding says the same, merged, or deleted where it cannot be made true.
- Go back to a verse (`verses`) only where the evidence does not settle the question, and say why.
- An older observation marked `class` matches one of the recurring classes (cfg_setting layer.read_types older_classes): the mark names the action the class usually takes; read it and confirm that action or answer otherwise, with its reason.

Write:
- The items of `findings`: each one observation, with a `key` unique in the answer, `kind` (of the item's kinds), `text`, `basis` (stated or read), `parts` with `item` (one of `uses`) and what the item needs (with `grounds`), and `nodes`: a `traced` node on each observation it rests on (from `to_take_up` or `may_rest_on_besides`) and an `occurrence` node, with its `role` chosen from the verse (characteristic, qualifier, object, relational target, enactment or standalone), on the occurrences those observations cover.
- An occurrence outside the observations a finding rests on is allowed only with a `read_back` entry on the finding: {verse: the osis id, why}.
- `not_used`: {observation id: reason} for every observation to take up that no finding rests on. Every one is rested on or declared, never both.
- `older`: answer, once, each older inner-being observation (`older_inner_being`) that has a node on an occurrence your findings name (RW-13; the record lists any it misses, and refuses an answer to one on no named occurrence: those are shown, not demanded, IB-05): keep (with nature inner_being: it stands, traced to evidence), restate, merge, consume (carriers ["this"] or ids, mapping), delete_neither, or defer (collection, nature, finding).
- `existing`: answer every earlier reading (`earlier_readings`: inner being of an earlier grouping on these occurrences) with accept, modify, delete, merge or leave, and its reason.
- The text says what the evidence shows of the element; it names its verses; it never restates a verse and never states the behaviour as a whole.
- In place of writing `nodes`, a finding may name `rests_on` (the observations it rests on) and `role` (the node role of the words they cover; `roles` {occurrence: role, or "" to leave one out} for the exceptions): the recorder writes a traced node on each and an occurrence node on each occurrence they cover (each observation's `covers` or `occurrences` lists them). Nodes written by hand are kept.
- A text with a superlative or universal word (cfg_setting layer.read_types universal_words) is refused unless the item gives 'confirmed_universal=true' and the text says every case was checked (B:36); otherwise word it to what was read.
- Then: stage each answer item with Collection-Build.ps1 -Action Answer -Packet <packet> -Item <item> [-Parent <id>] -Set 'field=value',... (the items and their fields are listed at the end of the view; nothing is written by hand, and a text with ' doubles it: ''); -Action AnswerList -Packet <packet> shows what is still unanswered; -Action CheckAnswer -Packet <packet> lists every problem at once, each with its rule, nothing written; then -Action RecordElements -Packet <packet>. The record refuses the whole answer on any fault and lists every fault.

## Refused when (by rule)

- B:127: (each item is read and said in its own words)
- B:36: a superlative or universal word stands only where every case was checked
- DA-02: is not a word of a collection; is in no collection: name the occurrence it supports; word node(s) carry no collection; names collection ; belongs to collection; has a node with no collection; the nodes do not carry the collections
- IB-02: are outside the observations the finding rests on; a finding rests on observations; rests on no observation (a traced node on each); which this row may not rest on; outside the observations it rests on; gives no reason in words
- IB-03: names its grounds in the words of the verse (parts.grounds; at least one node (what the finding applies to); only a term finding applies to a word with no verse
- IB-04: names an observation this row must take up; is neither rested on by a finding nor in; is both rested on by a finding and in; is part of this match and no finding traces it; without a reason in words; are neither rested on by a finding nor declared; declares an observation this row does not take up; of the match are not traced
- IB-06: its observations are missing or withdrawn; records are not readable; which this row does not use;  has stage ; has no node on an occurrence
- IB-07: is not marked evidence: an inner-being observation traces to evidence; an observation does not trace itself
- IB-08: the collection shows at least one behaviour; no behaviour: the collection row needs a flag finding
- LR-01: is not closed (every row answered
- LR-02: the data holds no occurrence for this aspect; names no occurrence (fill occurrences
- LR-03: cannot be recorded as none; none needs its reason; recorded as none without a permitted reason
- PC-01: -File is not taken: an answer is written item by item; give the packet of this read; -Packet is the number of a packet; -Packet is required: the number of the packet the read printed; does not exist: give the number the read command printed; is not a step of the layered reading; is not a live subgroup of; no live collection; has no live subgroup; cannot read ;  are required;  is required
- PC-02: -Withdraw takes -AnswerId; the -Set values could not be read; -Set is required: the item's fields; -Item is required: the kind of answer item; a list of numbers separated by commas; a number is required, not; each value is given as 'field=value'; is a map: give each entry as; takes no '.; are not taken by this item; it takes; is not an item of a; give -Parent <; takes no -Parent; it answers: give '; each is required of this item; a replacement is the same item under the same parent; this is answered already (answer; answer (its `command` must be; a node is an object; a finding is an object; parts is an object with; is a list of {observation, action, reason; a unique key is required; is a short name unique in the row; text is required; a read_back entry is ;  is {observation id: reason}; `traced` is the id of an observation; a node names the occurrence id of the word; a node names the word (strong); an `existing` entry names a live observation and an action; the row is answered by findings; this is not the answer of a read
- PC-03: is not a staged item of packet; is not one the packet offers; nothing written:
  ledger ; not a ledger row of; is not an occurrence this row may name; is neither a live observation nor a finding key; are not observations this row may rest on; is not an older live observation on the occurrences of this row; is not an open old observation of this subgroup; a deferral names a live collection; has no matching live verse_lexical row; both must be different live observations; is not a live occurrence of;  is not an occurrence of ; is not a live observation; is not a live node; does not exist;  is not a ; merge names a live observation to keep; defer names a live collection; which this row may not name
- PC-04: true or false, not; action is one of the validation actions the packet lists; not a value the form allows; kind must be one of; basis must be one of; role must be one of; route must be one of; tag must be one of; stage must be one of; nature must be one of; parts.item is one of; are not among; is written as a finding of the kind; has the basis; gives parts.polarity; gives parts.mode; gives parts.flag_type; disposition must be observed; cannot be modified (allowed:; not in live cfg_enum ib_observation; action is one of; names its marker, nature one of
- PC-05: answer the packet the latest read printed; only an open or an unvalidated row is recorded; the evidence validation of ; has no row for; has no open row; its group is retired or missing; carry names a LATER step of; the loop is for one subgroup at a time; the data no longer demands this aspect; partner collection 
- PC-06: is held by another process;  s, more than ;  characters, more than 
- PC-07: have no answer items configured; the answer items of the reads are not configured; cfg_setting layer.reading is missing; cfg_setting layer.scan; layer.reading step ; (apply iba/app/migration/archive/; the code is ahead of the config; have no nature in cfg_setting layer.reading; the read names rule(s) not active; is empty: run install_nature; are not ib_observation.tag values;  is missing
- RG-03: every node it holds bears on an act; has a node with no valid stage 4 role
- RG-04: a qualification finding applies to its qualifier
- RG-06: carries its route; is held only on a party or link finding
- RG-16: a data flag is recorded only at the steps; data_flags is a list of flags
- RS-04: earlier reading(s) of the subg;  needs its reason (
- RW-01: say it in words; needs its reason, in words; say in words what was checked; say what it states that the existing record does not; state the finding the collection is to close; say in words which words it relies on; say in words why the word supports no finding; is the last word node of observation; already holds that occurrence: drop the node instead; its occurrence is on no live node of; carry gives its reason in words
- RW-03: is already live as observation; the same text as; an existing finding takes nodes only; a merge is for the same description
- RW-04: the text says what was found in words; restates the verse; the observation text is missing or under; is a bare negation with no actual content
- RW-13: are still open in the ledger; have no answer in fill.older; its fate is not recorded; is not in the change log of observation; the change log does not show it
- RW-14: the statement used more than
- VA-03: name the carrying observations; the mapping is stated in words; occurrence(s) are on no node of; not carried needs its reason
- VA-04: only an observation that is neither is deleted here; repair those traces first
- VA-05: a deferred observation is marked now

## Limits

- grounds and every reason: characters at least: 10
- observation text: characters at least: 40
- consecutive verse words a text may copy, at most: 7

## The rules

- IB-02 stage-4-starts-from-the-observations: Stage 4 starts from the observations, not the verses (researcher, #2526 Q7, 2026-11-21): the subgroups and the stage 3 observations on them are the input, the behaviours are discovered from analysing them, and the base data is read back into only occasionally. Every finding of step 3.1 or 3.2 rests on named observations (a traced node on each, with an occurrence node as well) and its occurrence nodes lie within the occurrences those observations cover; an occurrence outside them is allowed only where the finding records a read-back (the verse and why). Each node has a role from reading.node_roles other than lexical, chosen by the reading. A 3.3 finding carries nodes on the occurrences of both sides in the shared verses. In 3.1 a qualification finding may also hold, with the role qualifier, the occurrences of the partner words the subgroup's 2.1 qualifier observations name, where the reading judges the qualifier bears on the working; a qualifier that does not bear on it is declared in not_used with its reason, never forced into a finding.
- IB-03 findings-follow-the-observation-rules: A finding of a stage 4 row is checked by the rules of observationrecord.check and check_item_parts (kind, text, basis, route, parts.item and what the item needs, node roles, collection of each node) and by RG, RW and RS, which are not restated here: one observation for each finding, never a duplicate, with a node on each word it applies to (RO11, RW-03); founded in the observations and never a restatement of the verse (B:131); parts.item is one of the items the row's item uses (cfg_setting layer.reading). An observation whose nodes all bear on an act is refused: those words are nodes of the observation of the act. A finding is a building block of a behaviour and never a claim (stage 5).
- IB-04 nothing-is-lost-on-the-way-to-stage-5: Nothing the step reads is lost on the way to stage 5. Step 3.1: every stage 3 observation of the subgroup is rested on by a finding or declared in not_used with its reason in words. Step 3.2: every 3.1 observation of the collection is gathered into a behaviour (a traced node on it from a flag finding of type discovery) or declared in not_gathered with its reason, and the row has at least one behaviour unless it is recorded as none with its reason. A behaviour names and gathers; it makes no claim about what the behaviour is.
- IB-05 earlier-observations-are-shown-not-demanded: An earlier inner-being observation with a node on the occurrences of a 3.1 row (any stage but those of the build: lexical, layer-1, layer-2, layer-3.1 to layer-3.3, and layer-3 before 2026-11-26) is shown in the pull for information and may be actioned in `existing`: accepted, modified, deleted, merged or left, each with its reason, through observationrecord (RW-01, RW-09); nothing is demanded of it, and it counts for nothing in the check. A row answered again withdraws its earlier observations with the reason. Every older live observation with a node on an occurrence of the row is answered in fill.older at the record of the row (RW-13); this rule's `existing` actions of stage 4 are unchanged.
- IB-07 inner-being-observations-trace-to-evidence: Every live observation marked inner_being holds at least one live traced node on a live observation marked evidence, or on a live inner-being observation that itself traces to evidence (the trace chain of stage 4: a 3.2 behaviour traces the 3.1 elements it gathers, a 3.3 match the 3.1 and 3.2 observations it comes from; at most three links), unless it is recorded self-evidencing: it quotes its verse in full and holds a word node for every word it relies on. A traced node never points at a deleted observation. A trace points first at existing evidence; an evidence observation is created only when none states the fact and it states what the nodes and the quotation do not. An inner-being observation traced to evidence not yet marked is pending, not failed.
- RG-03 role-per-occurrence: Find the main inner-being operation, and give every word that bears on it its role in this finding (cfg_setting reading.node_roles): characteristic, qualifier and what it gives the characteristic, object or content, relational target, or enactment. A word read in the verse that holds nothing for the inner being is standalone. The role comes from this verse, never from the cluster tag. Where a standalone word proves to qualify a characteristic, it is a qualifier of it.
- RG-04 qualifier-binding: A qualifier gets no separate account of itself, but what it gives the characteristic it binds to is evaluated for its value and recorded as a qualification finding, applied by its nodes to the qualifier (role qualifier) and the characteristic (role characteristic). What it gives can vary widely: grade, nature, impact, size, relation, a measure, strengthening, ground, cause, object, setting or bait are examples, not a list (#2273 D9). A qualifier whose usage varies across contexts may earn its own reading later.
- RG-06 parties-and-route: Record the parties: who bears the act, who causes it, who is acted on (source, target, impact, purpose), and the route (cfg_enum observation_route), whose meaning is cfg_behaviour_rule 72 (route-verses-hib-other-beings-data-only): A another being in its own right, B another being with the human inner being, C no bearing, data only; a verse may take A and B. A non-human being is never itself a HIB; a collective stays one HIB; an implied party is named as referential, never asserted.
- RG-10 never-not-x: Never close a verse or item on 'not X'. A role label is never a verdict; the close records what the verse is. Silence about the inner being is a finding, recorded as data with its reason.
- RG-11 hidden-behind-act: A phenomenon hidden behind a stated or refrained act may be named, with the verb, clause or stated silence that grounds it, and whether it is stated or read.
- RG-13 source-vs-enablement: Keep the source of an interior state apart from the source of an enablement to act.
- RG-24 adverbial-qualifier: A tagged word that works adverbially in an occurrence (a noun with a preposition qualifying the predicate, as 'in the counsel of the wicked') is a qualifier there, not the verse's characteristic. The role is per occurrence: the same word may be the characteristic elsewhere.
- RG-25 simile-tenor: In a simile, the predicates of the vehicle (the tree that yields, does not wither) are read for what they say of the one compared (the tenor), not as the vehicle's own acts.
- RO11 one-row-per-code: One observation per finding, never a duplicate description; a finding applying to several verses or words carries several nodes, each with the word's role in it.
- RW-03 no-duplicates-multi-node: One observation per finding: the same description is never written twice. Applied to another verse, word or scope it gains a node on the existing observation.
- RW-04 concise-verse-specific: Observation text is concise and tied to this verse's content, never a restatement of the word's dictionary sense. A transliteration is never given without its gloss.
- RW-12 marker-and-node-columns-at-creation: An observation is created with its marker (ib_observation.nature, from the item answered, cfg_setting layer.reading items.<item>.nature; a finding file never sets it) and every word node with the columns of layer.reading node_required. A column the data cannot give (layer.reading node_gap_columns: an empty morph in the source row, a surface with no placement in the collection index) is left empty and its reason is kept on the node (disposition_note); any other missing column refuses the whole file and nothing is written. A trace to a deleted observation is refused (IB-07).
- VA-05 the-marker-follows-content-not-stage: Evidence states what the data are or show, tied to a verse. Inner being states how something works in the inner being, based on evidence, a building block of the stage 5 claims. The marker (ib_observation.nature) follows the content and purpose of the observation, never its stage (RS-04): an observation of any stage may be inner being when it traces to evidence. One that states both is split. The marker is set when the observation is created, by the item that is answered (cfg_setting layer.reading items.<item>.nature); a finding file never sets it; the validation changes it only where the content shows the item's nature does not hold.
- B:72 route-verses-hib-other-beings-data-only: The study's primary focus is the human inner being (HIB). Each verse read is routed by what it shows, and the route is recorded in its observation. (A) Other beings in their own right: a word used of God, angels, other spirits or nature (non-HIB) is routed to Ch 13 "Other beings" (13.1 Divine, 13.2 Angels, 13.3 Other spirits, 13.4 Nature), read for what the verses say that being is and does; for God, also how his character passed to the HIB through creation in his image, held open (#1984). (B) Another being interacting with the HIB is fully in HIB scope. A verse may take A and B, described from different angles. (C) A verse with no inner-being and no other-being bearing is still assessed and recorded as data, and does not enter the narrative.
- DA-02 a-node-per-occurrence-with-its-surfaces-collection: A node is on one occurrence (verse_lexical_id) and carries the collection of its surface (a supportive node, the collection of the surface it supports); a node already on the observation for the same occurrence is not written twice, and takes the role. A node with no collection to carry, or on a verse out of scope (B:130), is not written and is listed.
- IB-06 stage-4-check-rederives-from-the-tables: LayerCheck validates a stage 4 row from the tables alone: the demanded occurrences and the observations the row may rest on are re-derived; at least one live observation of the stage of its step (layer-3.1, layer-3.2 or layer-3.3) with its stable_key on the row; each observation's parts still valid and its item one the row uses; each live node has a valid role, a collection and its subgroup; each observation has a traced node on an observation the row may rest on; in 3.1 and 3.2 each occurrence node lies in the occurrences of the observations it rests on or its verse is in the recorded read-back; the completeness of IB-04 (not_used, not_gathered, the behaviour of 3.2); no observation restates a run of the verse longer than reading.observation_items max_verse_words_copied. A row that fails is unvalidated and its step is not closed.
- IB-08 what-a-behaviour-is: A behaviour (step 3.2) is one working of the inner being: one core operation, who or what does what, shown by several element observations of 3.1. Elements that show the same operation belong to one behaviour, whatever their mode, polarity, object, party or circumstance, and in whatever subgroup they sit; those differences are written as relating findings (operation, chain, party, circumstance, role). Different operations linked in sequence are a chain between behaviours, not one behaviour. A group that holds two operations is split; two groups that hold one operation are joined. An element that shows no working of a human inner being (another being in its own right, route A of B:72; a word that is not an act of the mind) is declared not gathered with its reason. A behaviour is named by what is done, never by what it means for the inner being (stage 5).
- LR-01 a-step-opens-on-gates-and-derives-its-ledger: A step of the layered reading opens only when the grouping is finished (every surface placed in a subgroup or isolated with its reason, every subgroup holding a surface) and the previous step is closed; with -Subgroup the needs and gates are judged for that subgroup alone (#2538). Step S1 is read after the grouping; step 1.1 needs step S1 closed: every word of the subgroup (surface and lettered Strong's code) answered and validated. Opening derives one ledger row for each aspect the data demands (cfg_setting layer.reading); an aspect the data no longer demands is retired, a new one is added, and a second open changes nothing.
- LR-02 nodes-are-built-from-the-data: The nodes of a layer observation are the occurrences the aspect demands (a word's occurrences, the group's occurrences, the partner's occurrences in the verses they share), written by the recorder with the collection and the subgroup of each surface; they are never typed. An item answered by senses (word-sense) names, for each sense, the occurrences it holds for, and together the senses cover every occurrence; the recorder checks them against the data. The interpretation is the observation text, founded in what the evidence shows (basis stated or read, B:131) and tied to its verses (the text names them and does not restate them): the items of every step (S1, 1.1, 1.2, 2.1) state what the dictionary, the verses and the stored structure show of a word and never what a word does for the inner being; their nodes carry the role lexical and no route. The whole file is checked and written in one transaction; any problem refuses all of it. A row answered again withdraws its earlier observations with the reason. The one exception is a data flag (item data_flag at S1 and 2.1, tag data-error, RG-16): it states an error in the stored data, not a reading of the word, so its occurrences also stand in the row's readings and it is not counted among them (#2637 C8, researcher 2026-11-30).
- LR-03 none-needs-a-permitted-reason: An aspect is recorded as none only where its item allows it (cfg_setting layer.reading none_allowed) and with its reason in words. A group definition and a group's Strong's enrichment are always observed.
- PC-01 the-command-names-a-live-unit: A read or record command names a live collection, a live subgroup of it where the read is by subgroup, and a step or item the layered reading knows. A command that names one that does not exist is refused and writes nothing.
- PC-02 the-answer-is-the-packet-form: An answer is the output form its read wrote: the `command` of that read; every entry an object, or a list, where the form has one; each field in its place with its type (a key unique in the answer, a text, a reason in words); each item answered once; and at least one entry where the form asks for entries. A file in another shape is refused whole and nothing is written.
- PC-03 names-are-those-the-packet-offers: Every ledger row, occurrence, observation, sense, node, verse and collection an answer names is one the packet offered for this unit, or a key the answer itself defines, and is live in the database. A name outside them is refused.
- PC-04 values-from-the-allowed-lists: Every coded value of an answer (kind, basis, item, part, role, route, mode, polarity, flag type, disposition, verdict, action, nature, stage, status) is one of the values the configuration allows for it (cfg_enum, cfg_setting layer.reading, reading.observation_items, validate.reading), as the packet lists them. Any other value is refused.
- PC-05 the-unit-is-at-its-step: A read or record runs only where the ledger has its unit at that step: the row open, or answered and not yet validated, and the steps before it closed (S1 before 1.1; the 2.1 rows before the sweep; the sweep before the evidence validation; its gate before 3.1; every subgroup through 3.1 before 3.2). Out of order it is refused, and the message names what comes first.
- PC-06 within-the-configured-limits: A read writes its packet within the time and size the configuration sets (cfg_setting layer.read_types: limits, package_max_chars, read_max_seconds). A read that would exceed them is refused, nothing is written, and the limit is named.
- PC-07 the-config-the-code-needs-is-present: The code of the reading runs only where the configuration it reads is in place (the settings, steps, items, natures, enums and rules it names). Where the code is ahead of the configuration, the command is refused and names what is missing.
- RS-04 existing-checked-accept-modify-delete: When a verse is worked, every existing observation and node on it, of any stage, is checked against the verse by its wording. The stage is not an indication of the nature of an observation and is never used to filter. Each observation is accepted, modified (changed in place; the old value, the new value and the reason are kept in ib_observation_change), soft deleted (the `deleted` column, with the reason), merged (a duplicate description, into the observation that is kept) or, when its wording shows it is not verse understanding, left exactly as it is with the reason. The check's fixes are part of it and need no separate approval. Nothing is physically deleted.
- RW-01 changed-only-by-reading: No observation is changed except by a reading, and every change is recorded with its reason. An observation no longer supported by the verse is soft-deleted, with the reason.
- RW-13 older-observations-answered-at-record: Every older live observation with a live node on an occurrence of the row (a stage that is not the build's own) is answered in fill.older when the row is recorded, once: keep or restate (each with its marker), merge into a named observation, consume (live observations carry its meaning, stated in words, verified before it is deleted), delete as neither (comment first), or defer to a named collection (marked now; only the finding is left to that collection). An observation already marked by the validation, answered in a build or deferred is not asked again. A new observation whose text equals that of another live observation of the collection is refused, the other named. LayerCheck re-derives both from the tables. The end state of a collection's build is that every observation of its scope is marked and fixed or deleted, every word node complete or with its reason, and each deferral owned by a named collection.
- RW-14 every-lookup-is-pinpointed: A lookup of related data in the build or the validation is by an indexed column and takes a chunk of ids (cfg_setting layer.scan chunk); none runs once for each item of a list, and a statement that uses more work than layer.scan max_vm_ops is stopped and named, nothing written (lib/scanguard.py). The tests refuse a statement of the build whose query plan scans a table (layer.scan scan_ok lists the temporary tables a statement may scan).
- VA-03 consumption-is-verified-before-deletion: An older observation is deleted as consumed only when live observations carry its meaning: every word occurrence of it is on a live node of a carrier or named as not carried with its reason, the mapping is stated in words (what the old says, which carrier states each part), the traces to it are re-pointed or replaced, and the consumption is kept as `consumed_by`. An observation that holds more than one finding is split first.
- VA-04 neither-evidence-nor-inner-being-is-deleted: An observation that is neither evidence nor inner being contributes nothing to the purposes of the observations (researcher, 2026-11-22): it is commented with its reason and the word occurrences no other live observation holds, then deleted. An observation already marked, or one another observation traces, is not deleted this way.
- B:127 collection-taken-through-whole-path-with-researcher: The unit of study is the collection. Each collection taken up in the study goes through the whole path: observations, claims, narration (the narrative's chapter 10 is built by collection). Claude reads the evidence and decides in the majority of cases, the researcher scrutinises Claude's judgement and decides what the evidence cannot settle (collection-reading-runs-in-layers); Claude prepares and presents the aspects of the synergy and analysis in a form the researcher can digest, and records everything faithfully and completely in the database so that every step is traceable. No bulk or one-shot analysis, by Claude or by a model on the Ollama server, is used to produce the study result: the nuances of the base data are too varied and interwoven to be reduced to a narrow band. Item-by-item roles written in one pass, templated observation text and sense groups assigned by pattern are not a substitute for reading and articulating each discovery (for example what is sought, what is found or not found, why and when). Engagement of a collection (Engagement.ps1) is a preparatory step inside this path, not the result.
- B:36 no-unsubstantiated-superlatives: A superlative claim ('most', 'clearest', 'strongest', and similar) is not written unless every candidate was actually checked against it — an unverified superlative is exactly the kind of unearned-confidence claim `inferential-not-confirmed` already forbids, made concrete.
- RG-16 homonym-and-data-error: A word that is only a homonym or a name, with no meaningful context, is recorded as such (tag no-human-context) and left. Data errors found while reading are flagged (tag data-error), not fixed in the reading. At S1 and 2.1 the flag is the answer item data_flag of the row it is seen in (cfg_setting layer.reading data_flag); at 3.1 it is a flag finding.

## made

2026-11-30T06:25:34Z

## unit

- ledger_id: 2906
- to_take_up: 83
- may_rest_on_besides: 16
- older_inner_being: 3
- earlier_readings: 0
- occurrences: 25
- verses: 19

## asks

What do the stage 3 observations of this subgroup (its definition, its Strong's enrichment, its pairings, qualifiers, entities, direction, relations and double meanings, with the stage 1 senses) show of the elements of a behaviour of the inner being: what is done and its mode, whether a refusal or a pursuit, what it is directed at, the outward act, the other party with the route, the circumstance, the chain of operations, and the dimensions of the working (what a qualifier or a variation of the word gives it, from the lexical variation the stage 3 observations record)? Each finding is one observation that rests on named observations (a traced node on each) and carries nodes on the occurrences those observations cover, with the role each has; an occurrence outside them is allowed only with a read-back (the verse and why). Every stage 3 observation of the subgroup is rested on by a finding or declared not used, with the reason. A finding is a building block and never a claim about the behaviour as a whole (stage 5).

## uses

- item: role
  name: its role: the qualifier and what it gives the characteristic
  kinds: ["qualification", "statement"]
  bases: ["stated", "read"]
- item: polarity
  name: whether the act is a refusal or a pursuit
  kinds: ["statement"]
  bases: ["stated", "read"]
- item: object
  name: what the act is directed at or against
  kinds: ["statement"]
  bases: ["stated", "read"]
- item: enactment
  name: the outward act the inner act produces, where the verse states one
  kinds: ["statement"]
  bases: ["stated", "read"]
- item: party
  name: the other party and the sequence, with the route
  kinds: ["party"]
  bases: ["stated", "read"]
- item: circumstance
  name: how it appears here: the circumstance of the verse
  kinds: ["statement"]
  bases: ["stated"]
- item: operation
  name: the operation as an action description (who or what does what), its mode, the primary one
  kinds: ["statement"]
  bases: ["stated", "read"]
- item: chain
  name: the chain of operations the verse links in sequence
  kinds: ["link"]
  bases: ["stated", "read"]
- item: flag
  name: a typed flag: data-quality, or discovery for the claims process
  kinds: ["statement"]
  bases: ["stated", "read"]

## node_roles

- relevant: ["characteristic", "qualifier"]
- bears_on: ["object", "relational_target", "enactment"]
- recognised: ["standalone"]
- lexical: ["lexical"]

## allowed_values

- polarity: ["refusal", "pursuit"]
- mode: ["done", "foreseen", "commanded", "negated", "reported"]
- flag_type: ["data-quality", "discovery"]
- route: ["A", "B", "C"]
- basis: ["read", "stated"]

## definition_of_the_subgroup

null

## meaning_by_code

- G3985G: {"sense_head": "to test/tempt: tempt", "meaning_range": "to test, tempt; to try to trap; to examine (oneself). The difference between a test and a temptation is found in the tester’s motivations and expectations; the devil tempts that the believer might fail God’s standards of faith and so sin; God tests that he might determine and sharpen true character, with no focus on making the believer fail; <b>to make proof</b>, or <b>trial of, put to the proof,</b> whether with good or mischievous intent, <ref='Mat.16.1; 22:35'>Mt. 16:1; 22:35</ref>; <i>absolu"}
- G3986G: {"sense_head": "temptation/testing: temptation", "meaning_range": "test; trial; temptation; <b>a putting to the proof, proof, trial,</b> <ref='1Pe.4.12'>1Pet. 4:12;</ref> <ref='Heb.3.8'>Heb. 3:8;</ref> direct <b>temptation</b> to sin, <ref='Luk.4.13'>Lk. 4:13</ref>; <b>trial, temptation,</b> <ref='Mat.6.13; 26:41'>Mt. 6:13; 26:41</ref>; <ref='1Co.10.13'>1Cor. 10:13;</ref> <b>trial, calamity, affliction,</b> <ref='Luk.22.28'>Lk. 22:28</ref>"}
- G4625: {"sense_head": "stumbling block", "meaning_range": "stumbling block, obstacle, offense; something that causes sin; <i>primarily</i> <b>a trap-spring;</b> also <i>generically</i> <b>a stumbling block, anything against which one stumbles, an impediment, obstacle;</b> <i>metaphorically</i> <b>a cause of ruin, destruction, misery,</b> etc., <ref='Rom.9.33'>Rom. 9:33;</ref> 11:9; <ref='1Pe.2.8'>1Pet. 2:8;</ref> <b>a cause</b> or <b>occasion of sinning,</b> <ref='Mat.16.23; 18:7 (3'>Mt. 16:23; 18:7 (3</ref>x); <ref='Luk.17.1'>Lk. 17:1</ref>; <ref='Rom."}

## to_take_up

- observation: 24550
  stage: layer-1
  kind: group
  item: group-definition
  text: Occasion of stumbling: skandalon rendered temptation, the thing that trips a person into sin, said to come into the world and to come through someone, in Mat 18:7 (plural and singular).
  basis: read
  verses: ["Matt.18.7"]
  covers: [1414259, 1414266]
  the verses, with their stored structure:
    - Matt.18.7: “ Woe to the world for temptations to sin! For it is necessary that temptations come, but woe to the one by whom the temptation comes!
- observation: 24551
  stage: layer-1
  kind: group
  item: group-definition
  text: The trial as a condition one comes into: the noun peirasmos as something a person is led into, enters, is overtaken by or falls into, in Mat 6:13, Luk 11:4, Mat 26:41, Mar 14:38, Luk 22:40, 22:46, 1Cor 10:13 and 1Ti 6:9.
  basis: read
  verses: ["Matt.6.13", "Luke.11.4", "Matt.26.41", "Mark.14.38", "Luke.22.40", "Luke.22.46", "1Cor.10.13", "1Tim.6.9"]
  covers: [1410126, 1415872, 1427195, 1437354, 1437366, 1441456, 1482182, 1482200, 1499207]
  the verses, with their stored structure:
    - Matt.6.13: And lead us not into temptation, but deliver us from evil.
    - Luke.11.4: and forgive us our sins, for we ourselves forgive everyone who is indebted to us. And lead us not into temptation.”
    - Matt.26.41: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
    - Mark.14.38: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
    - Luke.22.40: And when he came to the place, he said to them, “ Pray that you may not enter into temptation.”
    - Luke.22.46: and he said to them, “ Why are you sleeping? Rise and pray that you may not enter into temptation.”
    - 1Cor.10.13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
    - 1Tim.6.9: But those who desire to be rich fall into temptation, into a snare, into many senseless and harmful desires that plunge people into ruin and destruction.
- observation: 24552
  stage: layer-1
  kind: group
  item: group-definition
  text: Solicitation by an adversary: the tempting done by a named opposer, the devil, Satan or the tempter, as an act aimed at a person, in Mat 4:1, Mar 1:13, Luk 4:13, 1Th 3:5 and 1Cor 7:5.
  basis: read
  verses: ["Luke.4.13", "Matt.4.1", "Mark.1.13", "1Thess.3.5", "1Cor.7.5"]
  covers: [1409978, 1423433, 1442281, 1483572, 1497464]
  the verses, with their stored structure:
    - Luke.4.13: And when the devil had ended every temptation, he departed from him until an opportune time.
    - Matt.4.1: Then Jesus was led up by the Spirit into the wilderness to be tempted by the devil.
    - Mark.1.13: And he was in the wilderness forty days, being tempted by Satan. And he was with the wild animals, and the angels were ministering to him.
    - 1Thess.3.5: For this reason, when I could bear it no longer, I sent to learn about your faith, for fear that somehow the tempter had tempted you and our labor would be in vain.
    - 1Cor.7.5: Do not deprive one another, except perhaps by agreement for a limited time, that you may devote yourselves to prayer; but then come together again, so that Satan may not tempt you because of your lack of self-control.
- observation: 24553
  stage: layer-1
  kind: group
  item: group-definition
  text: Being put to the trial with its source in question: tempted without a named adversary, its measure set by God in 1Cor 10:13, its agent denied to be God and named as one's own desire in Jam 1:13-14, undergone by Jesus and others in Heb 2:18 and 4:15, and warned of in Gal 6:1.
  basis: read
  verses: ["1Cor.10.13", "Gal.6.1", "Heb.4.15", "Heb.2.18", "Jas.1.13", "Jas.1.14"]
  covers: [1482195, 1491567, 1503442, 1504426, 1504429, 1506236, 1506237, 1506247, 1506390]
  the verses, with their stored structure:
    - 1Cor.10.13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
    - Gal.6.1: Brothers, if anyone is caught in any transgression, you who are spiritual should restore him in a spirit of gentleness. Keep watch on yourself, lest you too be tempted.
    - Heb.4.15: For we do not have a high priest who is unable to sympathize with our weaknesses, but one who in every respect has been tempted as we are, yet without sin.
    - Heb.2.18: For because he himself has suffered when tempted, he is able to help those who are being tempted.
    - Jas.1.13: Let no one say when he is tempted, “I am being tempted by God,” for God cannot be tempted with evil, and he himself tempts no one.
    - Jas.1.14: But each person is tempted when he is lured and enticed by his own desire.
- observation: 24554
  stage: layer-1
  kind: enrichment
  item: strong-enrichment
  text: G4625 skandalon is at root the trap-spring or snare, and by extension a stumbling block and an occasion of sinning; LSJ also gives a trap laid for an enemy. The ESV rendering temptation in Mat 18:7 keeps the occasion and drops the image of the trap.
  basis: read
  verses: ["Matt.18.7"]
  covers: [1414259, 1414266]
  the verses, with their stored structure:
    - Matt.18.7: “ Woe to the world for temptations to sin! For it is necessary that temptations come, but woe to the one by whom the temptation comes!
- observation: 24555
  stage: layer-1
  kind: enrichment
  item: strong-enrichment
  text: G3986G peirasmos is a putting to the proof, a trial, and in the NT temptation; the meaning range lists Mt 6:13, 26:41 and 1Cor 10:13 under trial, temptation, Mounce glosses test, trial, temptation, and LSJ gives trial and, in one LXX use, worry. The lexicon bears out the noun as the trial one is in, in Mat 6:13, Luk 22:40 and 1Ti 6:9.
  basis: read
  verses: ["Matt.6.13", "Matt.26.41", "Mark.14.38", "Luke.22.40", "Luke.22.46", "Luke.11.4", "1Cor.10.13", "1Tim.6.9"]
  covers: [1410126, 1415872, 1427195, 1437354, 1437366, 1441456, 1482182, 1482200, 1499207]
  the verses, with their stored structure:
    - Matt.6.13: And lead us not into temptation, but deliver us from evil.
    - Matt.26.41: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
    - Mark.14.38: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
    - Luke.22.40: And when he came to the place, he said to them, “ Pray that you may not enter into temptation.”
    - Luke.22.46: and he said to them, “ Why are you sleeping? Rise and pray that you may not enter into temptation.”
    - Luke.11.4: and forgive us our sins, for we ourselves forgive everyone who is indebted to us. And lead us not into temptation.”
    - 1Cor.10.13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
    - 1Tim.6.9: But those who desire to be rich fall into temptation, into a snare, into many senseless and harmful desires that plunge people into ruin and destruction.
- observation: 24556
  stage: layer-1
  kind: enrichment
  item: strong-enrichment
  text: Two codes carry this sense: G3985G peirazo, which the lexicon gives as to tempt and to try to trap, with Mt 4:1 cited, and G3986G peirasmos, whose range lists direct temptation to sin at Lk 4:13; Mounce sets the devil's tempting, that the believer might fail, against testing. This bears out Mat 4:1, Luk 4:13 and 1Th 3:5.
  basis: read
  verses: ["Matt.4.1", "Mark.1.13", "Luke.4.13", "1Cor.7.5", "1Thess.3.5"]
  covers: [1409978, 1423433, 1442281, 1483572, 1497464]
  the verses, with their stored structure:
    - Matt.4.1: Then Jesus was led up by the Spirit into the wilderness to be tempted by the devil.
    - Mark.1.13: And he was in the wilderness forty days, being tempted by Satan. And he was with the wild animals, and the angels were ministering to him.
    - Luke.4.13: And when the devil had ended every temptation, he departed from him until an opportune time.
    - 1Cor.7.5: Do not deprive one another, except perhaps by agreement for a limited time, that you may devote yourselves to prayer; but then come together again, so that Satan may not tempt you because of your lack of self-control.
    - 1Thess.3.5: For this reason, when I could bear it no longer, I sent to learn about your faith, for fear that somehow the tempter had tempted you and our labor would be in vain.
- observation: 24557
  stage: layer-1
  kind: enrichment
  item: strong-enrichment
  text: G3985G peirazo is to make proof or trial of, with good or mischievous intent, and to try or subject to trial, with 1Cor 10:13 cited; Mounce puts the difference between test and temptation in the intent of the one who tries, which fits the question of source in Jam 1:13-14 and the measured trial of 1Cor 10:13. LSJ cites the perfect participle at Heb 4:15.
  basis: read
  verses: ["1Cor.10.13", "Gal.6.1", "Heb.4.15", "Heb.2.18", "Jas.1.13", "Jas.1.14"]
  covers: [1482195, 1491567, 1503442, 1504426, 1504429, 1506236, 1506237, 1506247, 1506390]
  the verses, with their stored structure:
    - 1Cor.10.13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
    - Gal.6.1: Brothers, if anyone is caught in any transgression, you who are spiritual should restore him in a spirit of gentleness. Keep watch on yourself, lest you too be tempted.
    - Heb.4.15: For we do not have a high priest who is unable to sympathize with our weaknesses, but one who in every respect has been tempted as we are, yet without sin.
    - Heb.2.18: For because he himself has suffered when tempted, he is able to help those who are being tempted.
    - Jas.1.13: Let no one say when he is tempted, “I am being tempted by God,” for God cannot be tempted with evil, and he himself tempts no one.
    - Jas.1.14: But each person is tempted when he is lured and enticed by his own desire.
- observation: 22976
  stage: layer-2
  kind: pairing
  item: pairing
  text: In 1Th 3:5 tempted (G3985G) stands eleven words after for this reason, in the fear that moved the sending: the cause of the sending includes the worry that the tempter had tempted them.
  basis: read
  verses: ["1Thess.3.5"]
  covers: [1497464]
  the verses, with their stored structure:
    - 1Thess.3.5: For this reason, when I could bear it no longer, I sent to learn about your faith, for fear that somehow the tempter had tempted you and our labor would be in vain.
- observation: 24558
  stage: layer-2
  kind: face
  item: double-meaning
  text: In Mat 18:7 the surface temptation stands on G4625 skandalon (stumbling block), a noun in the nominative as subject of comes, where elsewhere in the subgroup the same English word stands on G3986G peirasmos.
  basis: read
  verses: ["Matt.18.7"]
  covers: [1414266]
  the verses, with their stored structure:
    - Matt.18.7: “ Woe to the world for temptations to sin! For it is necessary that temptations come, but woe to the one by whom the temptation comes!
- observation: 24559
  stage: layer-2
  kind: face
  item: double-meaning
  text: In Mat 6:13, Mat 26:41, Mar 14:38, Luk 4:13, Luk 11:4, Luk 22:40, 22:46, 1Cor 10:13 (twice) and 1Ti 6:9 the surface temptation stands on G3986G peirasmos, mostly as the object of into after lead, enter or fall, and in 1Cor 10:13 once as subject and once after with.
  basis: read
  verses: ["Matt.6.13", "Matt.26.41", "Mark.14.38", "Luke.4.13", "Luke.11.4", "Luke.22.40", "Luke.22.46", "1Cor.10.13", "1Tim.6.9"]
  covers: [1410126, 1415872, 1427195, 1437354, 1437366, 1441456, 1442281, 1482182, 1482200, 1499207]
  the verses, with their stored structure:
    - Matt.6.13: And lead us not into temptation, but deliver us from evil.
    - Matt.26.41: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
    - Mark.14.38: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
    - Luke.4.13: And when the devil had ended every temptation, he departed from him until an opportune time.
    - Luke.11.4: and forgive us our sins, for we ourselves forgive everyone who is indebted to us. And lead us not into temptation.”
    - Luke.22.40: And when he came to the place, he said to them, “ Pray that you may not enter into temptation.”
    - Luke.22.46: and he said to them, “ Why are you sleeping? Rise and pray that you may not enter into temptation.”
    - 1Cor.10.13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
    - 1Tim.6.9: But those who desire to be rich fall into temptation, into a snare, into many senseless and harmful desires that plunge people into ruin and destruction.
- observation: 24560
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In Mat 6:13 and Luk 11:4 the negator me reaches the verb lead, not the noun: temptation is the place one asks not to be led into. In Mat 6:13 evil stands after but as that from which deliverance is asked; in Luk 11:4 pas (everyone) reaches the debtors forgiven, not temptation.
  basis: read
  verses: ["Matt.6.13", "Luke.11.4"]
  covers: [1410126, 1441456]
  the verses, with their stored structure:
    - Matt.6.13: And lead us not into temptation, but deliver us from evil.
    - Luke.11.4: and forgive us our sins, for we ourselves forgive everyone who is indebted to us. And lead us not into temptation.”
- observation: 24561
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In Luk 22:40 and 22:46 the negator me reaches the infinitive or subjunctive enter, inside the content of the command pray: what is prayed against is entering, with temptation the object of into.
  basis: read
  verses: ["Luke.22.40", "Luke.22.46"]
  covers: [1437354, 1437366]
  the verses, with their stored structure:
    - Luke.22.40: And when he came to the place, he said to them, “ Pray that you may not enter into temptation.”
    - Luke.22.46: and he said to them, “ Why are you sleeping? Rise and pray that you may not enter into temptation.”
- observation: 24562
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In Mat 26:41 and Mar 14:38 the negation sits in the conjunction hina me (G3363, that not) and reaches enter; the adjectives willing and weak that follow are predicates of spirit and flesh in the next clause and do not qualify temptation.
  basis: read
  verses: ["Matt.26.41", "Mark.14.38"]
  covers: [1415872, 1427195]
  the verses, with their stored structure:
    - Matt.26.41: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
    - Mark.14.38: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
- observation: 24563
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In Luk 4:13 the adjective pas stands before temptation and counts it as a completed series; devil is the subject of the participle ended, so the noun is the object of his finishing.
  basis: read
  verses: ["Luke.4.13"]
  covers: [1442281]
  the verses, with their stored structure:
    - Luke.4.13: And when the devil had ended every temptation, he departed from him until an opportune time.
- observation: 24564
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In Mat 4:1 and Mar 1:13 the preposition hupo (by) with devil or Satan gives the agent of the passive tempted; wilderness gives the place in both, forty gives the length of days in Mar 1:13, and the adverb then ties Mat 4:1 to what precedes it.
  basis: read
  verses: ["Matt.4.1", "Mark.1.13"]
  covers: [1409978, 1423433]
  the verses, with their stored structure:
    - Matt.4.1: Then Jesus was led up by the Spirit into the wilderness to be tempted by the devil.
    - Mark.1.13: And he was in the wilderness forty days, being tempted by Satan. And he was with the wild animals, and the angels were ministering to him.
- observation: 24565
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In 1Cor 7:5 tempt stands under the conjunction hina me (G3363, so that not); the negator me at the head reaches deprive, except with by agreement limits that deprivation, and again qualifies come together; because of with self-control gives the occasion of the tempting.
  basis: read
  verses: ["1Cor.7.5"]
  covers: [1483572]
  the verses, with their stored structure:
    - 1Cor.7.5: Do not deprive one another, except perhaps by agreement for a limited time, that you may devote yourselves to prayer; but then come together again, so that Satan may not tempt you because of your lack of self-control.
- observation: 24566
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In 1Cor 10:13 the negator ou reaches the verb overtaken, with temptation as its subject (temptation has not taken you), and ei me (except) with the adjective anthropinos (human, rendered common to man) makes the clause an exception: none but a human one.
  basis: read
  verses: ["1Cor.10.13"]
  covers: [1482182]
  the verses, with their stored structure:
    - 1Cor.10.13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
- observation: 24567
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In 1Cor 10:13 faithful is predicated of God; the negator ou reaches let, so God does not let the believers be tempted, and beyond with ability bounds the passive tempted; with (sun) the temptation sets the way of escape alongside it.
  basis: read
  verses: ["1Cor.10.13"]
  covers: [1482195, 1482200]
  the verses, with their stored structure:
    - 1Cor.10.13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
- observation: 24568
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In Gal 6:1 the negator me (lest) reaches tempted itself, in a clause of what to avoid after keep watch on yourself; spiritual qualifies the restorers addressed, not the tempting.
  basis: read
  verses: ["Gal.6.1"]
  covers: [1491567]
  the verses, with their stored structure:
    - Gal.6.1: Brothers, if anyone is caught in any transgression, you who are spiritual should restore him in a spirit of gentleness. Keep watch on yourself, lest you too be tempted.
- observation: 24569
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In 1Th 3:5 the negative adverb meketi (no longer) reaches bear, Paul's not bearing it, and vain (kenos) qualifies labor; neither reaches the verb tempted, whose stored morph sits on tempter (named in the S1 data flag).
  basis: read
  verses: ["1Thess.3.5"]
  covers: [1497464]
  the verses, with their stored structure:
    - 1Thess.3.5: For this reason, when I could bear it no longer, I sent to learn about your faith, for fear that somehow the tempter had tempted you and our labor would be in vain.
- observation: 24570
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In 1Ti 6:9 the adjectives many, senseless and harmful qualify desires in the third phrase of the row of into-phrases, not temptation, which stands first in that row without a qualifier of its own.
  basis: read
  verses: ["1Tim.6.9"]
  covers: [1499207]
  the verses, with their stored structure:
    - 1Tim.6.9: But those who desire to be rich fall into temptation, into a snare, into many senseless and harmful desires that plunge people into ruin and destruction.
- observation: 24571
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In Jam 1:13 the negative pronoun medeis is the subject of the command say and reaches the speaker, so the forbidden thing is the saying that names God as the agent of the two passive tempted.
  basis: read
  verses: ["Jas.1.13"]
  covers: [1506236, 1506237]
  the verses, with their stored structure:
    - Jas.1.13: Let no one say when he is tempted, “I am being tempted by God,” for God cannot be tempted with evil, and he himself tempts no one.
- observation: 24572
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In Jam 1:13 the adjective apeirastos (untemptable, rendered cannot be tempted) with evil is said of God, and oudena (no one) is the object of the active tempts, so the negation falls on the object of God's tempting.
  basis: read
  verses: ["Jas.1.13"]
  covers: [1506247]
  the verses, with their stored structure:
    - Jas.1.13: Let no one say when he is tempted, “I am being tempted by God,” for God cannot be tempted with evil, and he himself tempts no one.
- observation: 24573
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In Jam 1:14 the pronoun hekastos (each one) is the subject of tempted, and the adjective idios (own) qualifies desire, which hupo (by) makes the agent of the participles lured and enticed.
  basis: read
  verses: ["Jas.1.14"]
  covers: [1506390]
  the verses, with their stored structure:
    - Jas.1.14: But each person is tempted when he is lured and enticed by his own desire.
- observation: 24574
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In Heb 4:15 the negator ou reaches have and me with dunamai (unable) reaches sympathize, a double negative about the high priest; the phrase kata panta (in respect of the whole) qualifies the perfect passive tempted, and without (choris) sin bounds it.
  basis: read
  verses: ["Heb.4.15"]
  covers: [1503442]
  the verses, with their stored structure:
    - Heb.4.15: For we do not have a high priest who is unable to sympathize with our weaknesses, but one who in every respect has been tempted as we are, yet without sin.
