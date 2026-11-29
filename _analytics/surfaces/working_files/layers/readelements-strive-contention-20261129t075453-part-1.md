# ReadElements -- strive / contention -- step 3.1

## What to do

Step 3.1, the elements of one subgroup (stage 4, C1; the end of the loop for the subgroup): what the evidence of the subgroup shows of the elements of a behaviour of the inner being. The input is the evidence observations of the subgroup by marker (`to_take_up`, the senses first, then the 2.1 findings and the older evidence), not the verses; the verses are kept for an occasional read-back. A finding is a building block, never a claim about the behaviour as a whole (that is stage 5).

Read:
- Read the observations to take up, in order: the senses (1.1) and their enrichments (1.2) first, then the 2.1 findings (pairings, qualifiers, entities, direction, double meanings), then the older evidence. The inner-being workings work more with the senses than with the surfaces, so findings rest on the senses first.
- For each item a finding may use (`uses`): what is done and its mode (operation, with its chain), whether a refusal or a pursuit (polarity), what it is directed at (object), the outward act (enactment), the other party with the route (party), the circumstance, and what a qualifier or a variation of the word gives the working (role, the dimension). Never the meaning of the word (stage 1).
- Read the older inner-being observations (`older_inner_being`) with them: each is considered first, accepted with a trace to evidence, restated where it says more than the evidence, consumed where a finding says the same, merged, or deleted where it cannot be made true.
- Go back to a verse (`verses`) only where the evidence does not settle the question, and say why.

Write:
- Fill `answer.findings`: each one observation, with a `key` unique in the answer, `kind` (of the item's kinds), `text`, `basis` (stated or read), `parts` with `item` (one of `uses`) and what the item needs (with `grounds`), and `nodes`: a `traced` node on each observation it rests on (from `to_take_up` or `may_rest_on_besides`) and an `occurrence` node, with its `role` chosen from the verse (characteristic, qualifier, object, relational target, enactment or standalone), on the occurrences those observations cover.
- An occurrence outside the observations a finding rests on is allowed only with a `read_back` entry on the finding: {verse: the osis id, why}.
- `not_used`: {observation id: reason} for every observation to take up that no finding rests on. Every one is rested on or declared, never both.
- `older`: answer, once, each older inner-being observation (`older_inner_being`) that has a node on an occurrence your findings name (RW-13; the record lists any it misses, and refuses an answer to one on no named occurrence: those are shown, not demanded, IB-05): keep (with nature inner_being: it stands, traced to evidence), restate, merge, consume (carriers ["this"] or ids, mapping), delete_neither, or defer (collection, nature, finding).
- `existing`: answer every earlier reading (`earlier_readings`: inner being of an earlier grouping on these occurrences) with accept, modify, delete, merge or leave, and its reason.
- The text says what the evidence shows of the element; it names its verses; it never restates a verse and never states the behaviour as a whole.
- In place of writing `nodes`, a finding may name `rests_on` (the observations it rests on) and `role` (the node role of the words they cover; `roles` {occurrence: role, or "" to leave one out} for the exceptions): the recorder writes a traced node on each and an occurrence node on each occurrence they cover (each observation's `covers` or `occurrences` lists them). Nodes written by hand are kept.
- Then: Collection-Build.ps1 -Action CheckAnswer -File <the answer file>: every problem at once, each with its rule, nothing written; correct the answer until it finds none, then -Action RecordElements -File <the answer file>. The record refuses the whole file on any fault and lists every fault.

## Refused when (by rule)

- DA-02: is not a word of a collection; is in no collection: name the occurrence it supports; word node(s) carry no collection; names collection ; belongs to collection; has a node with no collection; the nodes do not carry the collections
- IB-02: are outside the observations the finding rests on; a finding rests on observations; rests on no observation (a traced node on each); which this row may not rest on; outside the observations it rests on; gives no reason in words
- IB-03: names its grounds in the words of the verse (parts.grounds; at least one node (what the finding applies to); only a term finding applies to a word with no verse
- IB-04: names an observation this row must take up; is neither rested on by a finding nor in; is both rested on by a finding and in; is part of this match and no finding traces it; without a reason in words; are neither rested on by a finding nor declared; declares an observation this row does not take up; of the match are not traced
- IB-06: its observations are missing or withdrawn; records are not readable; which this row does not use;  has stage ; has no node on an occurrence
- IB-07: is not marked evidence: an inner-being observation traces to evidence; an observation does not trace itself
- IB-08: the collection shows at least one behaviour; no behaviour: the collection row needs a flag finding
- LR-01: is not closed (every row answered
- LR-02: the data holds no occurrence for this aspect
- LR-03: cannot be recorded as none; none needs its reason; recorded as none without a permitted reason
- PC-01: is not a step of the layered reading; is not a live subgroup of; no live collection; has no live subgroup; cannot read ;  are required;  is required
- PC-02: answer (its `command` must be; a node is an object; a finding is an object; parts is an object with; is a list of {observation, action, reason; a unique key is required; is a short name unique in the row; text is required; a read_back entry is ;  is {observation id: reason}; `traced` is the id of an observation; a node names the occurrence id of the word; a node names the word (strong); an `existing` entry names a live observation and an action; the row is answered by findings; this is not the answer of a read
- PC-03: nothing written:
  ledger ; not a ledger row of; is not an occurrence this row may name; is neither a live observation nor a finding key; are not observations this row may rest on; is not an older live observation on the occurrences of this row; is not an open old observation of this subgroup; a deferral names a live collection; has no matching live verse_lexical row; both must be different live observations; is not a live occurrence of;  is not an occurrence of ; is not a live observation; is not a live node; does not exist;  is not a ; merge names a live observation to keep; defer names a live collection; which this row may not name
- PC-04: kind must be one of; basis must be one of; role must be one of; route must be one of; tag must be one of; stage must be one of; nature must be one of; parts.item is one of; are not among; is written as a finding of the kind; has the basis; gives parts.polarity; gives parts.mode; gives parts.flag_type; disposition must be observed; cannot be modified (allowed:; not in live cfg_enum ib_observation; action is one of; names its marker, nature one of
- PC-05: only an open or an unvalidated row is recorded; the evidence validation of ; has no row for; has no open row; its group is retired or missing; carry names a LATER step of; the loop is for one subgroup at a time; the data no longer demands this aspect; partner collection 
- PC-06:  s, more than ;  characters, more than 
- PC-07: cfg_setting layer.reading is missing; cfg_setting layer.scan; layer.reading step ; (apply iba/app/migration/archive/; the code is ahead of the config; have no nature in cfg_setting layer.reading; the read names rule(s) not active; is empty: run install_nature; are not ib_observation.tag values;  is missing
- RG-03: every node it holds bears on an act; has a node with no valid stage 4 role
- RG-04: a qualification finding applies to its qualifier
- RG-06: carries its route; is held only on a party or link finding
- RS-04: earlier reading(s) of the subg;  needs its reason (
- RW-01: needs its reason, in words; say in words what was checked; say what it states that the existing record does not; state the finding the collection is to close; say in words which words it relies on; say in words why the word supports no finding; is the last word node of observation; already holds that occurrence: drop the node instead; its occurrence is on no live node of; carry gives its reason in words
- RW-03: is already live as observation; the same text as; an existing finding takes nodes only; a merge is for the same description
- RW-04: restates the verse; is a bare negation with no actual content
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
- LR-02 nodes-are-built-from-the-data: The nodes of a layer observation are the occurrences the aspect demands (a word's occurrences, the group's occurrences, the partner's occurrences in the verses they share), written by the recorder with the collection and the subgroup of each surface; they are never typed. An item answered by senses (word-sense) names, for each sense, the occurrences it holds for, and together the senses cover every occurrence; the recorder checks them against the data. The interpretation is the observation text, founded in what the evidence shows (basis stated or read, B:131) and tied to its verses (the text names them and does not restate them): the items of every step (S1, 1.1, 1.2, 2.1) state what the dictionary, the verses and the stored structure show of a word and never what a word does for the inner being; their nodes carry the role lexical and no route. The whole file is checked and written in one transaction; any problem refuses all of it. A row answered again withdraws its earlier observations with the reason.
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

## made

2026-11-29T07:54:53Z

## unit

- ledger_id: 2667
- to_take_up: 91
- may_rest_on_besides: 15
- older_inner_being: 21
- earlier_readings: 0
- occurrences: 32
- verses: 30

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

- G2054: {"sense_head": "quarrel", "meaning_range": "quarrel, strife, dissension, discord; <b>altercation, strife,</b> <ref='Rom.13.13'>Rom. 13:13;</ref> <b>contentious disposition,</b> <ref='Rom.1.29'>Rom. 1:29;</ref> <ref='Php.1.15'>Phil. 1:15</ref>"}
- H1481B: {"sense_head": "to quarrel", "meaning_range": "1) to stir up trouble, strife, quarrel, gather together; 1a) (Qal); 1a1) to stir up strife; 1a2) to quarrel; 1b) (Hithpolel) to excite oneself"}
- H1961: {"sense_head": "to be", "meaning_range": "1) to be, become, come to pass, exist, happen, fall out; 1a) (Qal); 1a1) ---; 1a1a) to happen, fall out, occur, take place, come about, come to pass; 1a1b) to come about, come to pass; 1a2) to come into being, become; 1a2a) to arise, appear, come; 1a2b) to become; 1a2b1) to become; 1a2b2) to become like; 1a2b3) to be instituted, be established; 1a3) to be; 1a3a) to exist, be in existence; 1a3b) to abide, remain, continue (with word of place or time); 1a3c) to stand, lie, be in, be at, be situate"}
- H4066: {"sense_head": "strife", "meaning_range": "1) strife, contention; 1a) strife, contention; 1b) object of contention"}
- H4079: {"sense_head": "contention", "meaning_range": "strife, contention"}
- H4090: {"sense_head": "strife", "meaning_range": "strife, contention"}
- H4683: {"sense_head": "strife", "meaning_range": "strife, contention"}
- H4808: {"sense_head": "provocation", "meaning_range": "strife, contention"}
- H7230: {"sense_head": "abundance", "meaning_range": "1) multitude, abundance, greatness; 1a) multitude; 1a1) abundance, abundantly; 1a2) numerous; 1b) greatness"}
- H7379: {"sense_head": "strife", "meaning_range": "1) strife, controversy, dispute; 1a) strife, quarrel; 1b) dispute, controversy, case at law"}

## to_take_up

- observation: 24277
  stage: layer-1
  kind: group
  item: group-definition
  text: Discord among people: strife as a state between persons or in a place, in Gen 13:7, Gen 13:8, Deu 1:12, Psa 55:9, Pro 17:1, Pro 23:29, Hab 1:3, and in the vice lists of Rom 1:29, Gal 5:20 and 1Cor 3:3.
  basis: read
  verses: ["Rom.1.29", "1Cor.3.3", "Gal.5.20", "Gen.13.7", "Deut.1.12", "Ps.55.9", "Prov.17.1", "Hab.1.3", "Gen.13.8", "Prov.23.29"]
  covers: [982102, 982129, 1077356, 1261431, 1279162, 1279276, 1396305, 1396307, 1474520, 1483152, 1489959]
- observation: 24278
  stage: layer-1
  kind: group
  item: group-definition
  text: Strife stirred up by a person: strife roused, spread or kindled by one named by his trait or act, the hot-tempered, the greedy, the quarrelsome, hatred, insolence, pressed anger, in Pro 10:12, Pro 13:10, Pro 15:18, Pro 16:28, Pro 17:14, Pro 22:10, Pro 26:21, Pro 29:22, Pro 30:33.
  basis: read
  verses: ["Prov.15.18", "Prov.29.22", "Prov.28.25", "Prov.16.28", "Prov.17.14", "Prov.22.10", "Prov.10.12", "Prov.17.19", "Prov.13.10", "Prov.30.33", "Prov.26.21", "Prov.20.3"]
  covers: [1275910, 1276006, 1276026, 1276486, 1277687, 1278214, 1279105, 1279117, 1279197, 1279211, 1279293, 1282867]
- observation: 24279
  stage: layer-1
  kind: group
  item: group-definition
  text: Strife raised against someone: hostile strife stirred up against the speaker, Zion, the king or the faithful, from which God shelters or delivers them, in Psa 56:6, Psa 59:3, Isa 54:15, 2Sa 22:44, Psa 18:43, Psa 31:20, and Jer 15:10, where the prophet is the man all contend with.
  basis: read
  verses: ["Ps.56.6", "Ps.59.3", "Isa.54.15", "2Sam.22.44", "Ps.18.43", "Ps.31.20", "Jer.15.10"]
  covers: [1146714, 1256723, 1261407, 1265839, 1273173, 1313770, 1313776, 1336333]
- observation: 24280
  stage: layer-1
  kind: group
  item: group-definition
  text: Strife in the body: in Job 33:19 the man rebuked by pain on his bed has a continual strife in his bones.
  basis: read
  verses: ["Job.33.19"]
  covers: [1242771]
- observation: 24281
  stage: layer-1
  kind: enrichment
  item: strong-enrichment
  text: rib (H7379) is strife, dispute and a case at law; meribah (H4808, provocation) and midyan (H4079) are strife and contention; eris (G2054) is quarrel, dissension and a contentious disposition, which fits the vice lists of Rom 1:29 and Gal 5:20. hayah (H1961, to be) in Hab 1:3 is the verb of arising and adds no meaning of strife.
  basis: read
  verses: ["Gen.13.7", "Gen.13.8", "Deut.1.12", "Ps.55.9", "Prov.23.29", "Prov.17.1", "Hab.1.3", "Rom.1.29", "1Cor.3.3", "Gal.5.20"]
  covers: [982102, 982129, 1077356, 1261431, 1279162, 1279276, 1396305, 1396307, 1474520, 1483152, 1489959]
- observation: 24282
  stage: layer-1
  kind: enrichment
  item: strong-enrichment
  text: madon (H4066), medan (H4090) and matsah (H4683) are each given only as strife and contention, madon also as the object of contention; rib (H7379) adds quarrel and dispute. The lexicon gives no cause; the causes in Pro 10:12, Pro 15:18 and Pro 26:21 come from the verses.
  basis: read
  verses: ["Prov.15.18", "Prov.29.22", "Prov.30.33", "Prov.28.25", "Prov.17.19", "Prov.16.28", "Prov.17.14", "Prov.22.10", "Prov.26.21", "Prov.13.10", "Prov.20.3", "Prov.10.12"]
  covers: [1275910, 1276006, 1276026, 1276486, 1277687, 1278214, 1279105, 1279117, 1279197, 1279211, 1279293, 1282867]
- observation: 24283
  stage: layer-1
  kind: enrichment
  item: strong-enrichment
  text: gur (H1481B) is to stir up trouble and strife, to quarrel, in the Qal, and in the Hithpolel to excite oneself; rib (H7379) is strife and dispute. The lexicon bears out strife roused against another in Psa 59:3 and Isa 54:15.
  basis: read
  verses: ["2Sam.22.44", "Ps.18.43", "Ps.31.20", "Ps.56.6", "Ps.59.3", "Isa.54.15", "Jer.15.10"]
  covers: [1146714, 1256723, 1261407, 1265839, 1273173, 1313770, 1313776, 1336333]
- observation: 24284
  stage: layer-1
  kind: enrichment
  item: strong-enrichment
  text: rov (H7230) is multitude, abundance and greatness, not strife; the sense of strife in Job 33:19 is not borne out by this code and comes from the ESV rendering of the occurrence, a point on how the occurrence is coded.
  basis: read
  verses: ["Job.33.19"]
  covers: [1242771]
- observation: 24285
  stage: layer-2
  kind: face
  item: double-meaning
  text: In Gen 13:7, Deu 1:12, 2Sa 22:44, Psa 18:43, Psa 31:20, Psa 55:9, Pro 17:1, Pro 20:3, Pro 26:21, Pro 30:33, Jer 15:10 and Hab 1:3 the surface strife stands on rib (H7379), the noun of dispute and a case at law.
  basis: read
  verses: ["Gen.13.7", "Deut.1.12", "2Sam.22.44", "Ps.18.43", "Ps.31.20", "Ps.55.9", "Prov.17.1", "Prov.20.3", "Prov.26.21", "Prov.30.33", "Jer.15.10", "Hab.1.3"]
  covers: [982102, 1077356, 1146714, 1256723, 1261407, 1261431, 1276026, 1279197, 1279276, 1279293, 1336333, 1396305]
- observation: 24286
  stage: layer-2
  kind: face
  item: double-meaning
  text: In Proverbs the surface strife stands on four other nouns besides rib: madon (H4066) in Pro 15:18 and five more verses, medan (H4090) in Pro 10:12, matsah (H4683) in Pro 13:10 and 17:19, and midyan (H4079) in Pro 23:29; and in Gen 13:8 on meribah (H4808).
  basis: read
  verses: ["Gen.13.8", "Prov.10.12", "Prov.13.10", "Prov.15.18", "Prov.16.28", "Prov.17.14", "Prov.17.19", "Prov.22.10", "Prov.23.29", "Prov.28.25", "Prov.29.22"]
  covers: [982129, 1275910, 1276006, 1276486, 1277687, 1278214, 1279105, 1279117, 1279162, 1279211, 1282867]
- observation: 24287
  stage: layer-2
  kind: face
  item: double-meaning
  text: In Psa 56:6, Psa 59:3 and Isa 54:15 the surface strife stands on gur (H1481B), a verb: the English 'stir up strife' renders one verb, not a verb with a noun.
  basis: read
  verses: ["Ps.56.6", "Ps.59.3", "Isa.54.15"]
  covers: [1265839, 1273173, 1313770, 1313776]
- observation: 24288
  stage: layer-2
  kind: face
  item: double-meaning
  text: In Hab 1:3 the surface strife holds both rib (H7379, counted above) and hayah (H1961, arise), and in Job 33:19 it stands on rov (H7230, multitude), not on a word of strife.
  basis: read
  verses: ["Job.33.19", "Hab.1.3"]
  covers: [1242771, 1396307]
- observation: 24289
  stage: layer-2
  kind: face
  item: double-meaning
  text: In Rom 1:29, 1Cor 3:3 and Gal 5:20 the surface strife stands on eris (G2054), the Greek noun of quarrel and dissension.
  basis: read
  verses: ["Rom.1.29", "1Cor.3.3", "Gal.5.20"]
  covers: [1474520, 1483152, 1489959]
- observation: 24290
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In Gen 13:7 and Gen 13:8 'between' (H0996G) sets the parties of the strife, Abram and Lot and their herdsmen, and in Gen 13:8 'no' (H0408) negates the strife itself: let there be none.
  basis: read
  verses: ["Gen.13.7", "Gen.13.8"]
  covers: [982102, 982129]
- observation: 24291
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In Psa 59:3 and Jer 15:10 the negators deny a cause in the one the strife is raised against: no transgression or sin of the speaker, and the prophet has neither lent nor borrowed; in Psa 59:3 'fierce men' (H5794) names those who stir it.
  basis: read
  verses: ["Ps.59.3", "Jer.15.10"]
  covers: [1273173, 1336333]
- observation: 24292
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In Pro 15:18, Pro 20:3, Pro 22:10 and Pro 28:25 the qualifier names the trait of the one who stirs or stills strife: slow to anger, the fool, the scoffer, the greedy man.
  basis: read
  verses: ["Prov.15.18", "Prov.20.3", "Prov.22.10", "Prov.28.25"]
  covers: [1275910, 1276486, 1279117, 1279293]
- observation: 24293
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In Job 33:19, Pro 13:10, Pro 23:29, Pro 29:22 and Rom 1:29 the qualifier gives the measure of the strife or its company: continual, nothing but strife from insolence, wounds without cause, much transgression, full of envy, murder and strife.
  basis: read
  verses: ["Job.33.19", "Prov.13.10", "Prov.23.29", "Prov.29.22", "Rom.1.29"]
  covers: [1242771, 1276006, 1279162, 1279211, 1474520]
- observation: 24294
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In 1Cor 3:3 'still' and 'of the flesh' (G2089, G4559) qualify the believers among whom there is jealousy and strife: they are still of the flesh, and the negated question presses it.
  basis: read
  verses: ["1Cor.3.3"]
  covers: [1483152]
- observation: 24295
  stage: layer-2
  kind: pairing
  item: qualifier
  text: In the other verses of the row, Pro 16:28, Pro 17:1, Hab 1:3, 2Sa 22:44 and Psa 18:43, the qualifiers reach other words: close friends separated, a dry morsel better than a full house, before the prophet's eyes, a people not known.
  basis: read
  verses: ["2Sam.22.44", "Ps.18.43", "Prov.16.28", "Prov.17.1", "Hab.1.3"]
  covers: [1146714, 1256723, 1278214, 1279276, 1396305, 1396307]
- observation: 24296
  stage: layer-2
  kind: pairing
  item: entity
  text: In Gen 13:7 and Gen 13:8 the parties of the strife are named: Abram and Lot and their herdsmen, whom Abram calls kinsmen.
  basis: stated
  verses: ["Gen.13.7", "Gen.13.8"]
  covers: [982102, 982129]
- observation: 24297
  stage: layer-2
  kind: pairing
  item: entity
  text: In Pro 15:18, Pro 16:28, Pro 20:3, Pro 26:21 and Pro 29:22 the one who stirs or keeps from strife is 'a man' (ish) named by his trait; in Jer 15:10 the prophet calls himself a man of strife and a man of contention.
  basis: stated
  verses: ["Prov.15.18", "Prov.16.28", "Prov.20.3", "Prov.26.21", "Prov.29.22", "Jer.15.10"]
  covers: [1275910, 1276006, 1278214, 1279197, 1279293, 1336333]
- observation: 24298
  stage: layer-2
  kind: pairing
  item: entity
  text: In Psa 59:3 and Pro 28:25 the Lord is named beside the strife, addressed by the one it is raised against and as the one the trusting man relies on; in Psa 31:20 the men whose plots and tongues God hides his own from.
  basis: stated
  verses: ["Ps.31.20", "Ps.59.3", "Prov.28.25"]
  covers: [1261407, 1273173, 1276486]
- observation: 24299
  stage: layer-2
  kind: pairing
  item: entity
  text: In 1Cor 3:3 the strife among believers is called behaving in a human way (anthropos, G0444).
  basis: stated
  verses: ["1Cor.3.3"]
  covers: [1483152]
- observation: 24300
  stage: layer-2
  kind: relation
  item: direction
  text: In Gen 13:7, Gen 13:8 and 1Cor 3:3 the strife runs both ways between parties who belong together: kinsmen and their herdsmen, and believers among themselves.
  basis: read
  verses: ["Gen.13.7", "Gen.13.8", "1Cor.3.3"]
  covers: [982102, 982129, 1483152]
- observation: 24301
  stage: layer-2
  kind: relation
  item: direction
  text: In Pro 15:18, Pro 16:28, Pro 26:21, Pro 28:25 and Pro 29:22 the strife runs out from one man into the company around him: he stirs it up, spreads it or kindles it; in Pro 20:3 the man of honor keeps away from it.
  basis: read
  verses: ["Prov.15.18", "Prov.16.28", "Prov.20.3", "Prov.26.21", "Prov.28.25", "Prov.29.22"]
  covers: [1275910, 1276006, 1276486, 1278214, 1279197, 1279293]
- observation: 24302
  stage: layer-2
  kind: relation
  item: direction
  text: In Psa 59:3, Psa 31:20 and Jer 15:10 the strife is directed against one person by many: fierce men against the speaker, the strife of tongues against the faithful, the whole land against the prophet.
  basis: read
  verses: ["Ps.31.20", "Ps.59.3", "Jer.15.10"]
  covers: [1261407, 1273173, 1336333]
- observation: 24303
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 15:18, Pro 29:22 and Pro 30:33 anger or wrath (H2534, H0639G) is the source of the strife: the hot-tempered man and the man of wrath stir it up, and pressing anger produces it; in Pro 15:18 slowness to anger quiets it.
  basis: stated
  verses: ["Prov.15.18", "Prov.29.22", "Prov.30.33"]
  covers: [1275910, 1276006, 1276026]
- observation: 24304
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Gal 5:20 'fits of anger' (thumos, G2372) stand in the same list as strife among the works of the flesh.
  basis: stated
  verses: ["Gal.5.20"]
  covers: [1489959]
- observation: 24305
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Job 33:19 'rebuked' (H3198) names what the pain on the bed is: the man is rebuked by it, and the strife in his bones goes with it.
  basis: stated
  verses: ["Job.33.19"]
  covers: [1242771]
- observation: 24306
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Psa 31:20 'hide' (H5641) is God's sheltering of his own from the plots of men and the strife of tongues.
  basis: stated
  verses: ["Ps.31.20"]
  covers: [1261407]
- observation: 24307
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 10:12 'covers' (H3680) is what love does, set against hatred, which stirs up strife.
  basis: stated
  verses: ["Prov.10.12"]
  covers: [1282867]
- observation: 24308
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Job 33:19 'continual' (eythan, H0386) qualifies the strife in the bones: it does not let up.
  basis: stated
  verses: ["Job.33.19"]
  covers: [1242771]
- observation: 24309
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 10:12, Pro 17:19 and Pro 29:22 transgression or offense (pesha, H6588) stands with strife: love covers offenses, who loves transgression loves strife, and the man given to anger causes much transgression.
  basis: stated
  verses: ["Prov.10.12", "Prov.17.19", "Prov.29.22"]
  covers: [1276006, 1277687, 1282867]
- observation: 24310
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Psa 59:3 'transgression' (H6588) is denied: the strife is stirred up against the speaker for no transgression of his.
  basis: stated
  verses: ["Ps.59.3"]
  covers: [1273173]
- observation: 24311
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 16:28 'dishonest' (H8419) names the man who spreads strife, and in Rom 1:29 'deceit' (G1388) stands next to strife in the list.
  basis: stated
  verses: ["Prov.16.28", "Rom.1.29"]
  covers: [1278214, 1474520]
- observation: 24312
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 16:28 'separates' (H6504) is what the whisperer does to close friends, in the saying on the man who spreads strife.
  basis: stated
  verses: ["Prov.16.28"]
  covers: [1278214]
- observation: 24313
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Psa 55:9 and Hab 1:3 violence and destruction (H2555, H1104, H7701) stand beside strife in the city and before the prophet.
  basis: stated
  verses: ["Ps.55.9", "Hab.1.3"]
  covers: [1261431, 1396305, 1396307]
- observation: 24314
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 17:19 'destruction' (H7667) is what the one who makes his door high seeks, in the saying on loving strife.
  basis: stated
  verses: ["Prov.17.19"]
  covers: [1277687]
- observation: 24315
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 17:1 'dry' (H2720A) qualifies the morsel eaten in quiet, judged better than a house of feasting with strife.
  basis: stated
  verses: ["Prov.17.1"]
  covers: [1279276]
- observation: 24316
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Deu 1:12 'burden' (H4853A) is the weight Moses cannot bear alone, together with the people's strife.
  basis: stated
  verses: ["Deut.1.12"]
  covers: [1077356]
- observation: 24317
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Rom 1:29 unrighteousness, evil, malice and maliciousness (G0093, G4202, G4189, G2549, G2550) fill the people of whom strife is also said.
  basis: stated
  verses: ["Rom.1.29"]
  covers: [1474520]
- observation: 24318
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Hab 1:3 'wrong' (H5999) is what the prophet is made to look at, beside strife and contention arising.
  basis: stated
  verses: ["Hab.1.3"]
  covers: [1396305, 1396307]
- observation: 24319
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Rom 1:29 'filled' (G4137) governs the whole list: the people are filled with unrighteousness and full of envy, murder and strife.
  basis: stated
  verses: ["Rom.1.29"]
  covers: [1474520]
- observation: 24320
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 20:3 'fool' (H0191) names the one who is always quarreling, set against the man who keeps aloof from strife.
  basis: stated
  verses: ["Prov.20.3"]
  covers: [1279293]
- observation: 24321
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 28:25 'greedy' (H7342I, wide of soul) names the man who stirs up strife, set against the one who trusts in the Lord.
  basis: stated
  verses: ["Prov.28.25"]
  covers: [1276486]
- observation: 24322
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Rom 1:29 'covetousness' (G4124) stands in the same list as strife.
  basis: stated
  verses: ["Rom.1.29"]
  covers: [1474520]
- observation: 24323
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 20:3 'honor' (H3519) belongs to the man who keeps aloof from strife.
  basis: stated
  verses: ["Prov.20.3"]
  covers: [1279293]
- observation: 24324
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Rom 1:29, 1Cor 3:3 and Gal 5:20 envy or jealousy (G5355, G2205) stands next to strife each time, and in 1Cor 3:3 the pair marks the believers as of the flesh.
  basis: stated
  verses: ["Rom.1.29", "1Cor.3.3", "Gal.5.20"]
  covers: [1474520, 1483152, 1489959]
- observation: 24325
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Rom 1:29 'murder' (G5408) stands just before strife in the list of what the people are full of.
  basis: stated
  verses: ["Rom.1.29"]
  covers: [1474520]
- observation: 24326
  stage: layer-2
  kind: pairing
  item: pairing
  text: In 2Sa 22:44 and Psa 18:43 'known' (H3045) is negated: peoples the king had not known serve him after he is delivered from strife.
  basis: stated
  verses: ["2Sam.22.44", "Ps.18.43"]
  covers: [1146714, 1256723]
- observation: 24327
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 10:12 'hatred' (H8135) stirs up strife and 'love' (H0160) covers offenses, the two set against each other.
  basis: stated
  verses: ["Prov.10.12"]
  covers: [1282867]
- observation: 24328
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 17:19 'loves' (H0157G) is used twice: who loves transgression loves strife.
  basis: stated
  verses: ["Prov.17.19"]
  covers: [1277687]
- observation: 24329
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Gal 5:20 'enmity' (G2189) stands next to strife among the works of the flesh.
  basis: stated
  verses: ["Gal.5.20"]
  covers: [1489959]
- observation: 24330
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 17:1 'quiet' (H7962) and in Pro 22:10 'cease' (H7673A) are what strife is set against or ends in: a dry morsel with quiet, and quarreling ceasing when the scoffer is driven out.
  basis: stated
  verses: ["Prov.17.1", "Prov.22.10"]
  covers: [1279117, 1279276]
- observation: 24331
  stage: layer-2
  kind: pairing
  item: pairing
  text: In 1Cor 3:3 'still' (G2089) says the believers remain of the flesh while jealousy and strife are among them.
  basis: stated
  verses: ["1Cor.3.3"]
  covers: [1483152]
- observation: 24332
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 23:29 'complaining' (H7879) is asked about beside strife among the woes of the one who tarries over wine.
  basis: stated
  verses: ["Prov.23.29"]
  covers: [1279162]
- observation: 24333
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Psa 31:20 'presence' (H6440H) is the cover in which God hides his own from the strife of tongues.
  basis: stated
  verses: ["Ps.31.20"]
  covers: [1261407]
- observation: 24334
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 22:10 'abuse' (H7036) ceases with quarreling and strife when the scoffer is driven out.
  basis: stated
  verses: ["Prov.22.10"]
  covers: [1279117]
- observation: 24335
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Job 33:19 'pain' (H4341) on the bed is the means of the rebuke that goes with the strife in the bones.
  basis: stated
  verses: ["Job.33.19"]
  covers: [1242771]
- observation: 24336
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 23:29 'wounds' (H6482) without cause are asked about beside strife among the woes of the drinker.
  basis: stated
  verses: ["Prov.23.29"]
  covers: [1279162]
- observation: 24337
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Psa 31:20 'plots' (H7407) of men stand parallel to the strife of tongues, both what God hides his own from.
  basis: stated
  verses: ["Ps.31.20"]
  covers: [1261407]
- observation: 24338
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 13:10 'insolence' (H2087) is the source from which nothing but strife comes, set against wisdom with those who take advice.
  basis: stated
  verses: ["Prov.13.10"]
  covers: [1279211]
- observation: 24339
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 15:18, Pro 17:14, Pro 20:3, Pro 22:10, Pro 26:21, Jer 15:10 and Hab 1:3 a second word of quarrel or contention (H7379, H1566, H1779, H4079, H4066) stands beside strife in the same saying, as its pair or echo.
  basis: stated
  verses: ["Prov.15.18", "Prov.17.14", "Prov.20.3", "Prov.22.10", "Prov.26.21", "Jer.15.10", "Hab.1.3"]
  covers: [1275910, 1279105, 1279117, 1279197, 1279293, 1336333, 1396305, 1396307]
- observation: 24340
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Gal 5:20 'dissensions' (G1370) stands with strife among the works of the flesh.
  basis: stated
  verses: ["Gal.5.20"]
  covers: [1489959]
- observation: 24341
  stage: layer-2
  kind: pairing
  item: pairing
  text: In 2Sa 22:44 'kept' (H8104H) is God keeping the king as head of the nations after delivering him from strife.
  basis: stated
  verses: ["2Sam.22.44"]
  covers: [1146714]
- observation: 24342
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 28:25 'enriched' (H1878) is the outcome for the one who trusts in the Lord, set against the greedy man who stirs up strife.
  basis: stated
  verses: ["Prov.28.25"]
  covers: [1276486]
- observation: 24343
  stage: layer-2
  kind: pairing
  item: pairing
  text: In 2Sa 22:44 and Psa 18:43 'delivered' (H6403) is God's act that takes the king out of strife with his people.
  basis: stated
  verses: ["2Sam.22.44", "Ps.18.43"]
  covers: [1146714, 1256723]
- observation: 24344
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 22:10 'scoffer' (H3887) is the one whose driving out makes strife go out.
  basis: stated
  verses: ["Prov.22.10"]
  covers: [1279117]
- observation: 24345
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 17:19 'seeks' (H1245) is what the one who makes his door high does toward destruction, in the saying on loving strife.
  basis: stated
  verses: ["Prov.17.19"]
  covers: [1277687]
- observation: 24346
  stage: layer-2
  kind: pairing
  item: pairing
  text: In 2Sa 22:44 and Psa 18:43 'served' (H5647H) is what peoples not known do for the king delivered from strife.
  basis: stated
  verses: ["2Sam.22.44", "Ps.18.43"]
  covers: [1146714, 1256723]
- observation: 24347
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 29:22 'given' (baal, H1167I, master of) names the one given to anger who causes much transgression, in the saying on the man of wrath who stirs up strife.
  basis: stated
  verses: ["Prov.29.22"]
  covers: [1276006]
- observation: 24348
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 17:14 'breaks out' (H1566) is what the quarrel does if one does not quit when strife begins.
  basis: stated
  verses: ["Prov.17.14"]
  covers: [1279105]
- observation: 24349
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Psa 59:3 'sin' (H2403B) is denied of the speaker against whom strife is stirred.
  basis: stated
  verses: ["Ps.59.3"]
  covers: [1273173]
- observation: 24350
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Hab 1:3 'iniquity' (H0205G) is the first thing the prophet is made to see, before strife and contention arise.
  basis: stated
  verses: ["Hab.1.3"]
  covers: [1396305, 1396307]
- observation: 24351
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 15:18 'slow' (H0750, long) names the one slow to anger who quiets contention, set against the hot-tempered man who stirs up strife.
  basis: stated
  verses: ["Prov.15.18"]
  covers: [1275910]
- observation: 24352
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 13:10 'take advice' (H3289) names those with whom wisdom is, set against insolence, from which strife comes.
  basis: stated
  verses: ["Prov.13.10"]
  covers: [1279211]
- observation: 24353
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 23:29 woe and sorrow (H0188, H0017) open the list of the drinker's troubles in which strife stands.
  basis: stated
  verses: ["Prov.23.29"]
  covers: [1279162]
- observation: 24354
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Jer 15:10 'woe' (H0188) is the prophet's cry over his birth as a man of strife to the land.
  basis: stated
  verses: ["Jer.15.10"]
  covers: [1336333]
- observation: 24355
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 28:25 'trusts' (H0982) in the Lord names the one set against the greedy man who stirs up strife.
  basis: stated
  verses: ["Prov.28.25"]
  covers: [1276486]
- observation: 24356
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Psa 56:6 and Psa 59:3 waiting or lying in wait (H6960A, H0693) for the speaker's life goes with stirring up strife against him.
  basis: stated
  verses: ["Ps.56.6", "Ps.59.3"]
  covers: [1265839, 1273173]
- observation: 24357
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Psa 56:6 'watch' (H8104I) names the enemies' watching of the speaker's steps, together with stirring up strife and lurking.
  basis: stated
  verses: ["Ps.56.6"]
  covers: [1265839]
- observation: 24358
  stage: layer-2
  kind: pairing
  item: pairing
  text: In Pro 13:10 'wisdom' (H2451) is with those who take advice, set against insolence, from which strife comes.
  basis: stated
  verses: ["Prov.13.10"]
  covers: [1279211]
- observation: 12912
  stage: prior-capture
  kind: term
  item: null
  text: eris, machē, Meribah: strife, fights, a place named for a quarrel (Gal 5:20; Jam 4:1; Exo 17:7; Psa 95:8). The quarrel stored in a place name, and read again as a hardened heart (S).
  basis: stated
  verses: ["Gal.5.20", "Jas.4.1", "Exod.17.7", "Ps.95.8"]
  covers: [1489959]
- observation: 13731
  stage: prior-capture
  kind: statement
  item: null
  text: Gen 13:8: "Let there be no strife between you and me ... for we are kinsmen": strife refused on the ground of kinship.
  basis: stated
  verses: ["Gen.13.8"]
  covers: [982129]
