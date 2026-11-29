# ReadBehaviours -- strive -- step 3.2

## What to do

Step 3.2, the behaviours of the collection (stage 4, C2), read once every subgroup is through 3.1 and the sweep has closed 3.1: which behaviours of the inner being the collection shows, DISCOVERED from the element observations of its subgroups. The input is the 3.1 findings of the current subgroups (`to_take_up`), each whole with its subgroups and occurrences, not the verses. A behaviour gathers elements; it is never a claim about what the behaviour is (that is stage 5).

Read:
- Apply IB-08 (what a behaviour is). Read every operation finding first, across all the subgroups (`subgroups` lists the findings on each), and write down its core operation in a few words, ignoring the word used for it: who or what does what.
- Put together the operation findings whose core operation is the same, even where they sit in different subgroups: the subgroups were made from the dictionary meaning of the words (stage 2), the behaviours from what the elements show the person doing.
- Attach to each group the other findings (object, polarity, enactment, role, circumstance, chain) that describe the same verses and the same act: each goes with the operation it describes, not with its subgroup.
- Test each group against IB-08: one operation? A group that holds two operations is split; two groups that hold one operation are joined.
- Name each behaviour by what is done, never by what it means for the inner being (stage 5).
- Read across the behaviours for what relates them: a chain from one into another, a party that acts on several (with its route, B:72), a dimension that runs through several (pursuit or refusal), a circumstance named in several.
- Every finding is in exactly one behaviour, or declared not gathered with its reason: the not gathered are those that show no working of a human inner being (another being in its own right, route A; a word that is not an act of the mind). Go back to a verse only where the findings do not settle a question, and say why (read_back).

Write:
- Fill `answer.findings`. Each behaviour is a finding of the item flag (`parts.item` flag, `parts.flag_type` discovery, `kind` statement) that names the behaviour, says which elements belong together and why, and gathers its element observations by a `traced` node on each. At least one behaviour, or `disposition` none with its reason.
- What relates elements across subgroups is a finding of operation (with its mode), chain (kind link), party (with the route, B:72), circumstance or role, each resting on the observations it relates by traced nodes.
- Every finding also has `occurrence` nodes, with their `role`, on occurrences the observations it rests on cover (each observation's `occurrences`); an occurrence outside them needs a `read_back` entry {verse: the osis id, why}.
- `not_gathered`: {observation id: reason} for every observation to take up that no finding rests on. Every one is rested on or declared, never both.
- `older`: answer each older unsettled observation on an occurrence your findings name (keep, restate, merge, consume, delete_neither, defer, carry).
- The text says what the observations show; it names its verses; it never restates a verse and never formulates the claim.
- In place of writing `nodes`, a finding may name `rests_on` (the observations it rests on) and `role` (the node role of the words they cover; `roles` {occurrence: role, or "" to leave one out} for the exceptions): the recorder writes a traced node on each and an occurrence node on each occurrence they cover (each observation's `covers` or `occurrences` lists them). Nodes written by hand are kept.
- Then: Collection-Build.ps1 -Action CheckAnswer -File <the answer file>: every problem at once, each with its rule, nothing written; correct the answer until it finds none, then -Action RecordBehaviours -File <the answer file>. The record refuses the whole file on any fault and lists every fault.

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
- LR-03: cannot be recorded as none; none needs its reason; `disposition` is observed (with findings) or none; recorded as none without a permitted reason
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
- RS-04:  needs its reason (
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
- IB-06 stage-4-check-rederives-from-the-tables: LayerCheck validates a stage 4 row from the tables alone: the demanded occurrences and the observations the row may rest on are re-derived; at least one live observation of the stage of its step (layer-3.1, layer-3.2 or layer-3.3) with its stable_key on the row; each observation's parts still valid and its item one the row uses; each live node has a valid role, a collection and its subgroup; each observation has a traced node on an observation the row may rest on; in 3.1 and 3.2 each occurrence node lies in the occurrences of the observations it rests on or its verse is in the recorded read-back; the completeness of IB-04 (not_used, not_gathered, the behaviour of 3.2); no observation restates a run of the verse longer than reading.observation_items max_verse_words_copied. A row that fails is unvalidated and its step is not closed.
- IB-07 inner-being-observations-trace-to-evidence: Every live observation marked inner_being holds at least one live traced node on a live observation marked evidence, or on a live inner-being observation that itself traces to evidence (the trace chain of stage 4: a 3.2 behaviour traces the 3.1 elements it gathers, a 3.3 match the 3.1 and 3.2 observations it comes from; at most three links), unless it is recorded self-evidencing: it quotes its verse in full and holds a word node for every word it relies on. A traced node never points at a deleted observation. A trace points first at existing evidence; an evidence observation is created only when none states the fact and it states what the nodes and the quotation do not. An inner-being observation traced to evidence not yet marked is pending, not failed.
- IB-08 what-a-behaviour-is: A behaviour (step 3.2) is one working of the inner being: one core operation, who or what does what, shown by several element observations of 3.1. Elements that show the same operation belong to one behaviour, whatever their mode, polarity, object, party or circumstance, and in whatever subgroup they sit; those differences are written as relating findings (operation, chain, party, circumstance, role). Different operations linked in sequence are a chain between behaviours, not one behaviour. A group that holds two operations is split; two groups that hold one operation are joined. An element that shows no working of a human inner being (another being in its own right, route A of B:72; a word that is not an act of the mind) is declared not gathered with its reason. A behaviour is named by what is done, never by what it means for the inner being (stage 5).
- RG-03 role-per-occurrence: Find the main inner-being operation, and give every word that bears on it its role in this finding (cfg_setting reading.node_roles): characteristic, qualifier and what it gives the characteristic, object or content, relational target, or enactment. A word read in the verse that holds nothing for the inner being is standalone. The role comes from this verse, never from the cluster tag. Where a standalone word proves to qualify a characteristic, it is a qualifier of it.
- RG-04 qualifier-binding: A qualifier gets no separate account of itself, but what it gives the characteristic it binds to is evaluated for its value and recorded as a qualification finding, applied by its nodes to the qualifier (role qualifier) and the characteristic (role characteristic). What it gives can vary widely: grade, nature, impact, size, relation, a measure, strengthening, ground, cause, object, setting or bait are examples, not a list (#2273 D9). A qualifier whose usage varies across contexts may earn its own reading later.
- RG-06 parties-and-route: Record the parties: who bears the act, who causes it, who is acted on (source, target, impact, purpose), and the route (cfg_enum observation_route), whose meaning is cfg_behaviour_rule 72 (route-verses-hib-other-beings-data-only): A another being in its own right, B another being with the human inner being, C no bearing, data only; a verse may take A and B. A non-human being is never itself a HIB; a collective stays one HIB; an implied party is named as referential, never asserted.
- RG-10 never-not-x: Never close a verse or item on 'not X'. A role label is never a verdict; the close records what the verse is. Silence about the inner being is a finding, recorded as data with its reason.
- RG-11 hidden-behind-act: A phenomenon hidden behind a stated or refrained act may be named, with the verb, clause or stated silence that grounds it, and whether it is stated or read.
- RG-13 source-vs-enablement: Keep the source of an interior state apart from the source of an enablement to act.
- RO11 one-row-per-code: One observation per finding, never a duplicate description; a finding applying to several verses or words carries several nodes, each with the word's role in it.
- RW-03 no-duplicates-multi-node: One observation per finding: the same description is never written twice. Applied to another verse, word or scope it gains a node on the existing observation.
- RW-04 concise-verse-specific: Observation text is concise and tied to this verse's content, never a restatement of the word's dictionary sense. A transliteration is never given without its gloss.
- RW-12 marker-and-node-columns-at-creation: An observation is created with its marker (ib_observation.nature, from the item answered, cfg_setting layer.reading items.<item>.nature; a finding file never sets it) and every word node with the columns of layer.reading node_required. A column the data cannot give (layer.reading node_gap_columns: an empty morph in the source row, a surface with no placement in the collection index) is left empty and its reason is kept on the node (disposition_note); any other missing column refuses the whole file and nothing is written. A trace to a deleted observation is refused (IB-07).
- VA-05 the-marker-follows-content-not-stage: Evidence states what the data are or show, tied to a verse. Inner being states how something works in the inner being, based on evidence, a building block of the stage 5 claims. The marker (ib_observation.nature) follows the content and purpose of the observation, never its stage (RS-04): an observation of any stage may be inner being when it traces to evidence. One that states both is split. The marker is set when the observation is created, by the item that is answered (cfg_setting layer.reading items.<item>.nature); a finding file never sets it; the validation changes it only where the content shows the item's nature does not hold.
- B:72 route-verses-hib-other-beings-data-only: The study's primary focus is the human inner being (HIB). Each verse read is routed by what it shows, and the route is recorded in its observation. (A) Other beings in their own right: a word used of God, angels, other spirits or nature (non-HIB) is routed to Ch 13 "Other beings" (13.1 Divine, 13.2 Angels, 13.3 Other spirits, 13.4 Nature), read for what the verses say that being is and does; for God, also how his character passed to the HIB through creation in his image, held open (#1984). (B) Another being interacting with the HIB is fully in HIB scope. A verse may take A and B, described from different angles. (C) A verse with no inner-being and no other-being bearing is still assessed and recorded as data, and does not enter the narrative.
- DA-02 a-node-per-occurrence-with-its-surfaces-collection: A node is on one occurrence (verse_lexical_id) and carries the collection of its surface (a supportive node, the collection of the surface it supports); a node already on the observation for the same occurrence is not written twice, and takes the role. A node with no collection to carry, or on a verse out of scope (B:130), is not written and is listed.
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

2026-11-29T07:56:54Z

## unit

- ledger_id: 2679
- to_take_up: 59
- subgroups: 4
- older_unsettled: 0
- occurrences: 173

## asks

Which behaviours does this collection show, discovered from the element observations of its subgroups? A behaviour may be one subgroup, part of one, or gather elements from several; a subgroup may form none. Record each behaviour as a finding of the item flag with flag_type discovery that names it and gathers its element observations by a traced node on each, saying which elements belong together and why; it states no claim about what the behaviour is (stage 5). Record also, as findings of operation, chain, party, circumstance or role, what relates elements across subgroups. Every 3.1 observation of the collection is gathered into a behaviour or declared not gathered, with the reason. Where the collection shows no behaviour, record none with its reason.

## uses

- item: flag
  name: a typed flag: data-quality, or discovery for the claims process
  kinds: ["statement"]
  bases: ["stated", "read"]
- item: operation
  name: the operation as an action description (who or what does what), its mode, the primary one
  kinds: ["statement"]
  bases: ["stated", "read"]
- item: chain
  name: the chain of operations the verse links in sequence
  kinds: ["link"]
  bases: ["stated", "read"]
- item: party
  name: the other party and the sequence, with the route
  kinds: ["party"]
  bases: ["stated", "read"]
- item: circumstance
  name: how it appears here: the circumstance of the verse
  kinds: ["statement"]
  bases: ["stated"]
- item: role
  name: its role: the qualifier and what it gives the characteristic
  kinds: ["qualification", "statement"]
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

## subgroups

- name: exertion toward an end
  definition: Words for putting effort into reaching or doing something: to strive and to endeavor, in all their forms, which WordNet pairs as synonyms in one network. [judged from the meaning of the surfaces in context, group-strive-20261126.json, run RUN-20261126_153832_454-COLLECTIONBUILD]
  observations: [24059, 24060, 24061, 24062, 24063, 24064, 24065, 24066, 24067, 24068, 24069, 24070, 24071, 24072, 24073, 24074, 24075, 24076, 24077, 24078, 24079, 24080, 24081, 24082, 24083, 24084, 24085]
- name: going after
  definition: Words for going after someone or something, following hard upon it to reach or take it: to pursue, in its two forms. [judged from the meaning of the surfaces in context, group-strive-20261126.json, run RUN-20261126_153832_454-COLLECTIONBUILD]
  observations: [24244, 24245, 24246, 24247, 24248, 24249, 24250, 24251, 24252, 24253, 24254, 24255, 24256, 24257, 24258, 24259, 24260, 24261]
- name: contention
  definition: A word for a state of conflict between parties, a quarrel or contest held between them: strife, the noun. [judged from the meaning of the surfaces in context, group-strive-20261126.json, run RUN-20261126_153832_454-COLLECTIONBUILD]
  observations: [24359, 24360, 24361, 24362, 24363, 24364, 24365, 24366, 24367, 24368, 24369]
- name: joint striving
  definition: A phrase for effort or contest carried on together with others, the striving shared by more than one party: strive together. [judged from the meaning of the surfaces in context, group-strive-20261126.json, run RUN-20261126_153832_454-COLLECTIONBUILD]
  observations: [24377, 24378, 24379]

## to_take_up

- observation: 24359
  stage: layer-3.1
  kind: statement
  item: operation
  basis: stated
  text: In Pro 15:18, Pro 16:28, Pro 26:21, Pro 28:25 and Pro 29:22 a man named by his trait stirs up, spreads or kindles strife among those around him; in Pro 10:12 hatred stirs it up.
  ledger_row: 2667
  subgroups: ["contention"]
  occurrences: ["1275910 Prov.15.18 (strife)", "1276006 Prov.29.22 (strife)", "1276026 Prov.30.33 (strife)", "1276486 Prov.28.25 (strife)", "1277687 Prov.17.19 (strife)", "1278214 Prov.16.28 (strife)", "1279105 Prov.17.14 (strife)", "1279117 Prov.22.10 (strife)", "1279197 Prov.26.21 (strife)", "1279211 Prov.13.10 (strife)", "1279293 Prov.20.3 (strife)", "1282867 Prov.10.12 (strife)", "1336333 Jer.15.10 (strife)"]
- observation: 24360
  stage: layer-3.1
  kind: link
  item: chain
  basis: stated
  text: The sayings name an inner source of the strife: hot temper and wrath (Pro 15:18, Pro 29:22), pressed anger (Pro 30:33), hatred (Pro 10:12), greed, wide of soul (Pro 28:25), insolence (Pro 13:10).
  ledger_row: 2667
  subgroups: ["contention"]
  occurrences: ["1275910 Prov.15.18 (strife)", "1276006 Prov.29.22 (strife)", "1276026 Prov.30.33 (strife)", "1276486 Prov.28.25 (strife)", "1279211 Prov.13.10 (strife)", "1282867 Prov.10.12 (strife)"]
- observation: 24361
  stage: layer-3.1
  kind: statement
  item: polarity
  basis: stated
  text: Strife is stilled or ended by an opposite: the one slow to anger quiets it (Pro 15:18), love covers offenses (Pro 10:12), driving out the scoffer makes it cease (Pro 22:10), and quitting at its start before it breaks out (Pro 17:14).
  ledger_row: 2667
  subgroups: ["contention"]
  occurrences: ["1275910 Prov.15.18 (strife)", "1279105 Prov.17.14 (strife)", "1279117 Prov.22.10 (strife)", "1279276 Prov.17.1 (strife)", "1282867 Prov.10.12 (strife)"]
- observation: 24362
  stage: layer-3.1
  kind: statement
  item: polarity
  basis: stated
  text: Keeping aloof from strife is honor and quarreling is the fool's (Pro 20:3); Abram refuses strife with Lot because they are kinsmen (Gen 13:8).
  ledger_row: 2667
  subgroups: ["contention"]
  occurrences: ["982129 Gen.13.8 (strife)", "1279293 Prov.20.3 (strife)"]
- observation: 24363
  stage: layer-3.1
  kind: statement
  item: circumstance
  basis: stated
  text: Strife is a state between persons who belong together or within a place: herdsmen of kinsmen (Gen 13:7), believers among themselves (1Cor 3:3), a house (Pro 17:1), a city (Psa 55:9), a people Moses bears (Deu 1:12).
  ledger_row: 2667
  subgroups: ["contention"]
  occurrences: ["982102 Gen.13.7 (strife)", "982129 Gen.13.8 (strife)", "1077356 Deut.1.12 (strife)", "1261431 Ps.55.9 (strife)", "1279162 Prov.23.29 (strife)", "1279276 Prov.17.1 (strife)", "1396305 Hab.1.3 (strife)", "1396307 Hab.1.3 (strife)", "1474520 Rom.1.29 (strife)", "1483152 1Cor.3.3 (strife)", "1489959 Gal.5.20 (strife)"]
- observation: 24364
  stage: layer-3.1
  kind: statement
  item: circumstance
  basis: stated
  text: In Rom 1:29, Gal 5:20 and 1Cor 3:3 strife stands in lists beside envy or jealousy, anger, enmity and dissensions, and in 1Cor 3:3 jealousy and strife mark the believers as still of the flesh.
  ledger_row: 2667
  subgroups: ["contention"]
  occurrences: ["1474520 Rom.1.29 (strife)", "1483152 1Cor.3.3 (strife)", "1489959 Gal.5.20 (strife)"]
- observation: 24365
  stage: layer-3.1
  kind: party
  item: party
  basis: stated
  text: In Psa 56:6, Psa 59:3, Isa 54:15 and Jer 15:10 strife is raised by many against one: enemies lying in wait against the speaker, anyone against Zion, the whole land against the prophet; the one it is raised against denies a cause in himself.
  ledger_row: 2667
  subgroups: ["contention"]
  occurrences: ["1146714 2Sam.22.44 (strife)", "1256723 Ps.18.43 (strife)", "1261407 Ps.31.20 (strife)", "1265839 Ps.56.6 (strife)", "1273173 Ps.59.3 (strife)", "1313770 Isa.54.15 (strife)", "1313776 Isa.54.15 (strife)", "1336333 Jer.15.10 (strife)"]
- observation: 24366
  stage: layer-3.1
  kind: party
  item: party
  basis: stated
  text: God delivers the king from strife (2Sa 22:44, Psa 18:43) and hides his own in the cover of his presence from the strife of tongues (Psa 31:20); in Isa 54:15 strife against Zion is not from him.
  ledger_row: 2667
  subgroups: ["contention"]
  occurrences: ["1146714 2Sam.22.44 (strife)", "1256723 Ps.18.43 (strife)", "1261407 Ps.31.20 (strife)", "1313770 Isa.54.15 (strife)", "1313776 Isa.54.15 (strife)"]
- observation: 24367
  stage: layer-3.1
  kind: link
  item: chain
  basis: stated
  text: Strife issues in further harm: transgression (Pro 29:22, Pro 17:19), separated friends (Pro 16:28), woes and wounds without cause (Pro 23:29), and destruction sought (Pro 17:19).
  ledger_row: 2667
  subgroups: ["contention"]
  occurrences: ["1276006 Prov.29.22 (strife)", "1277687 Prov.17.19 (strife)", "1278214 Prov.16.28 (strife)", "1279162 Prov.23.29 (strife)", "1282867 Prov.10.12 (strife)"]
- observation: 24368
  stage: layer-3.1
  kind: statement
  item: circumstance
  basis: stated
  text: In Job 33:19 a continual strife in the bones accompanies the rebuke of pain on the bed of the man the verse speaks of.
  ledger_row: 2667
  subgroups: ["contention"]
  occurrences: ["1242771 Job.33.19 (strife)"]
- observation: 24369
  stage: layer-3.1
  kind: statement
  item: circumstance
  basis: stated
  text: In Hab 1:3 strife and contention arise among the iniquity, wrong, destruction and violence the prophet is made to see.
  ledger_row: 2667
  subgroups: ["contention"]
  occurrences: ["1261431 Ps.55.9 (strife)", "1396305 Hab.1.3 (strife)", "1396307 Hab.1.3 (strife)"]
- observation: 24059
  stage: layer-3.1
  kind: statement
  item: operation
  basis: stated
  text: In Luk 13:24, Heb 4:11, Heb 12:14 and 1Cor 14:12 the hearers are called to put effort toward a goal: entry through the narrow door, entry into rest, peace and holiness, and excelling in building up the church.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1431899 Luke.13.24 (Strive)", "1483412 1Cor.14.12 (strive)", "1504215 Heb.4.11 (strive)", "1505281 Heb.12.14 (Strive)"]
- observation: 24060
  stage: layer-3.1
  kind: statement
  item: operation
  basis: stated
  text: In 1Th 2:17, 1Ti 4:10 and Gal 2:17 the writers report effort they themselves made toward a goal: to see the readers again, the end their labour serves, and being justified in Christ.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1490125 Gal.2.17 (endeavor)", "1497259 1Thess.2.17 (endeavored)", "1499524 1Tim.4.10 (strive)"]
- observation: 24061
  stage: layer-3.1
  kind: statement
  item: polarity
  basis: read
  text: In the verses of exertion toward a goal the act is a pursuit, never a refusal: each names something to be reached, an entry, a meeting, a standing, a state or a work, as 1Th 2:17, Luk 13:24 and Heb 12:14 show.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1285121 Eccl.2.22 (striving)", "1431899 Luke.13.24 (Strive)", "1483412 1Cor.14.12 (strive)", "1490125 Gal.2.17 (endeavor)", "1497259 1Thess.2.17 (endeavored)", "1499524 1Tim.4.10 (strive)", "1504215 Heb.4.11 (strive)", "1505281 Heb.12.14 (Strive)"]
- observation: 24062
  stage: layer-3.1
  kind: statement
  item: object
  basis: stated
  text: The goal of the effort differs by verse: an entry (Luk 13:24, Heb 4:11), a state to hold, peace and holiness (Heb 12:14), a standing before God (Gal 2:17), persons to meet (1Th 2:17), a work for others (1Cor 14:12).
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1431899 Luke.13.24 (Strive)", "1483412 1Cor.14.12 (strive)", "1490125 Gal.2.17 (endeavor)", "1497259 1Thess.2.17 (endeavored)", "1499524 1Tim.4.10 (strive)", "1504215 Heb.4.11 (strive)", "1505281 Heb.12.14 (Strive)"]
- observation: 24063
  stage: layer-3.1
  kind: qualification
  item: role
  basis: stated
  text: In 1Th 2:17 the comparative 'more eagerly' grades the effort and 'great desire' goes with it: the effort is heightened and joined to a longing to see the readers.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1497257 1Thess.2.17 (not)", "1497259 1Thess.2.17 (endeavored)", "1497260 1Thess.2.17 (more eagerly)", "1497262 1Thess.2.17 (great)"]
- observation: 24064
  stage: layer-3.1
  kind: link
  item: chain
  basis: stated
  text: In 1Ti 4:10 the toil and striving stand on a ground the verse gives after 'because': their hope, set and standing, rests on God, named as living and as Savior of all people.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1499524 1Tim.4.10 (strive)"]
- observation: 24065
  stage: layer-3.1
  kind: link
  item: chain
  basis: stated
  text: In 1Cor 14:12 the readers' eagerness for manifestations of the Spirit comes first, and the command to strive turns it toward excelling in building up the church.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1483412 1Cor.14.12 (strive)"]
- observation: 24066
  stage: layer-3.1
  kind: statement
  item: circumstance
  basis: stated
  text: In Luk 13:24 and Heb 4:11 the effort is set against a failure the verse names: many who seek to enter and are not able, and falling by the same disobedience.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1431899 Luke.13.24 (Strive)", "1504215 Heb.4.11 (strive)"]
- observation: 24067
  stage: layer-3.1
  kind: statement
  item: operation
  basis: stated
  text: In Ecc 2:22 the striving is of the heart, joined to toil under the sun, and the verse asks what a man has from it.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1285121 Eccl.2.22 (striving)"]
- observation: 24068
  stage: layer-3.1
  kind: statement
  item: circumstance
  basis: stated
  text: In 1Th 2:17 the effort to see the readers comes from writers absent in person but not in heart, addressed to them as brothers, and in 1Th 2:18 it was blocked by Satan.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1497259 1Thess.2.17 (endeavored)"]
- observation: 24069
  stage: layer-3.1
  kind: statement
  item: circumstance
  basis: stated
  text: In Gal 2:17 those who seek to be justified in Christ are found to be sinners, and the verse asks whether Christ then serves sin, and denies it.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1490125 Gal.2.17 (endeavor)"]
- observation: 24070
  stage: layer-3.1
  kind: statement
  item: operation
  basis: stated
  text: In Isa 45:9, Pro 28:4 and Isa 41:11 a person or party sets himself against another: one disputes with his maker, the law-keepers rouse themselves against the wicked, opponents quarrel with the one addressed.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1276887 Prov.28.4 (strive)", "1292401 Isa.41.11 (strive)", "1294373 Isa.45.9 (strives)"]
- observation: 24071
  stage: layer-3.1
  kind: statement
  item: object
  basis: stated
  text: The one opposed differs: the one who formed the striver (Isa 45:9), the wicked (Pro 28:4), and the one addressed, Israel (Isa 41:11).
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1276887 Prov.28.4 (strive)", "1292401 Isa.41.11 (strive)", "1294373 Isa.45.9 (strives)"]
- observation: 24072
  stage: layer-3.1
  kind: party
  item: party
  basis: stated
  text: In Isa 45:9 the other party of the dispute is the maker of the one who strives, pictured as the potter questioned by the clay, and a woe is pronounced on the striver.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1294373 Isa.45.9 (strives)"]
- observation: 24073
  stage: layer-3.1
  kind: statement
  item: circumstance
  basis: stated
  text: In Pro 28:4 striving against the wicked is what keeping the law looks like, set opposite the praise of the wicked by those who forsake the law.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1276887 Prov.28.4 (strive)"]
- observation: 24074
  stage: layer-3.1
  kind: statement
  item: circumstance
  basis: stated
  text: In Isa 41:11 those who strive against Israel come to nothing and perish, in parallel with the incensed, who are put to shame and confounded.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1292401 Isa.41.11 (strive)"]
- observation: 24075
  stage: layer-3.1
  kind: statement
  item: operation
  basis: stated
  text: In Exo 21:22 men fight one another and in Psa 60:1 David wars against two peoples: here the striving is bodily or armed fighting between parties, and neither verse states an inner act with it.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1015257 Exod.21.22 (strive)", "1254571 Ps.60.1 (strove)"]
- observation: 24076
  stage: layer-3.1
  kind: statement
  item: enactment
  basis: stated
  text: In Exo 21:22 the fight issues in a blow on a pregnant woman with no further harm, and the law sets a fine, certain to be paid as the judges determine.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1015257 Exod.21.22 (strive)"]
- observation: 24077
  stage: layer-3.1
  kind: party
  item: party
  basis: stated
  text: In Gen 32:28, Hos 12:3 and Hos 12:4 Jacob contends with God, and in Hos 12:4 with the angel; in Gen 32:28 also with men.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["987217 Gen.32.28 (striven)", "1385251 Hos.12.4 (strove)", "1387715 Hos.12.3 (strove)"]
- observation: 24078
  stage: layer-3.1
  kind: link
  item: chain
  basis: stated
  text: In Gen 32:28 and Hos 12:4 the contending is followed by prevailing; in Gen 32:28 it is the reason for the name Israel, and in Hos 12:4 Jacob then wept and sought favor.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["987217 Gen.32.28 (striven)", "1385251 Hos.12.4 (strove)"]
- observation: 24079
  stage: layer-3.1
  kind: statement
  item: operation
  basis: stated
  text: In Ecclesiastes the speaker looks over what is done under the sun, his own toil and knowing and the work of others, and names each a striving after wind (Ecc 1:14, 2:11 and the rest).
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1284708 Eccl.2.17 (striving)", "1285032 Eccl.2.11 (striving)", "1285196 Eccl.4.4 (striving)", "1285207 Eccl.4.6 (striving)", "1285680 Eccl.6.9 (striving)", "1287677 Eccl.2.26 (striving)", "1287996 Eccl.4.16 (striving)", "1288171 Eccl.1.17 (striving)", "1288469 Eccl.1.14 (striving)"]
- observation: 24080
  stage: layer-3.1
  kind: statement
  item: object
  basis: stated
  text: What is called a striving after wind is named in each verse: toil and its works (Ecc 2:11, 4:4, 4:6), knowing wisdom, madness and folly (Ecc 1:17), the sinner's gathering (Ecc 2:26), a following of people (Ecc 4:16), the wandering of the appetite (Ecc 6:9).
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1285032 Eccl.2.11 (striving)", "1285196 Eccl.4.4 (striving)", "1285207 Eccl.4.6 (striving)", "1285680 Eccl.6.9 (striving)", "1287677 Eccl.2.26 (striving)", "1287996 Eccl.4.16 (striving)", "1288171 Eccl.1.17 (striving)"]
- observation: 24081
  stage: layer-3.1
  kind: statement
  item: circumstance
  basis: stated
  text: Each verse joins the striving after wind to vanity, Ecc 2:11 adds that nothing is gained, and Ecc 4:16 that those who come later take no joy in the one followed.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1284708 Eccl.2.17 (striving)", "1285032 Eccl.2.11 (striving)", "1285196 Eccl.4.4 (striving)", "1285680 Eccl.6.9 (striving)", "1287677 Eccl.2.26 (striving)", "1287996 Eccl.4.16 (striving)", "1288469 Eccl.1.14 (striving)"]
- observation: 24082
  stage: layer-3.1
  kind: link
  item: chain
  basis: stated
  text: Ecc 4:4 names a man's envy of his neighbor as the source of the toil and skill called a striving after wind; Ecc 2:17 sets it with hating life, and the passage runs on to despair (Ecc 2:18-20).
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1284708 Eccl.2.17 (striving)", "1285196 Eccl.4.4 (striving)"]
- observation: 24083
  stage: layer-3.1
  kind: qualification
  item: role
  basis: stated
  text: In Ecc 4:6 and Ecc 6:9 'better' sets the striving after wind on the lesser side of a comparison: below a handful of quietness, and with the wandering appetite below the sight of the eyes.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1285199 Eccl.4.6 (Better)", "1285207 Eccl.4.6 (striving)", "1285671 Eccl.6.9 (Better)"]
- observation: 24084
  stage: layer-3.1
  kind: statement
  item: operation
  basis: stated
  text: In Ecc 1:17 the speaker applied his heart to know wisdom, madness and folly, and perceived that this knowing too was a striving after wind.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1288171 Eccl.1.17 (striving)"]
- observation: 24085
  stage: layer-3.1
  kind: party
  item: party
  basis: stated
  text: In Ecc 2:26 God gives wisdom, knowledge and joy to the one who pleases him, and to the sinner the business of gathering, which is called a striving after wind.
  ledger_row: 2342
  subgroups: ["exertion toward an end"]
  occurrences: ["1287677 Eccl.2.26 (striving)"]
- observation: 24244
  stage: layer-3.1
  kind: statement
  item: operation
  basis: stated
  text: In the battle and flight narratives (Gen 14:15, Exo 14:9, Judg 4:16, 1Sa 23:25, 2Sa 2:19, 2Ki 9:27, Jer 39:5 and the rest) one person or force runs after another who flees, to overtake, capture or strike them.
  ledger_row: 2536
  subgroups: ["going after"]
  occurrences: ["980685 Gen.14.15 (pursued)", "992262 Gen.35.5 (pursue)", "992265 Gen.35.5 (pursue)", "1002313 Gen.31.23 (pursued)", "1007225 Exod.14.4 (pursue)", "1007226 Exod.14.4 (pursue)", "1017218 Exod.14.8 (pursued)", "1017219 Exod.14.8 (pursued)", "1025306 Exod.14.9 (pursued)", "1025307 Exod.14.9 (pursued)", "1026620 Exod.14.23 (pursued)", "1049373 Num.14.45 (pursued)", "1072080 Deut.11.4 (pursued)", "1090121 Josh.8.16 (pursue)", "1090123 Josh.8.16 (pursue)", "1090124 Josh.8.16 (pursued)", "1090126 Josh.8.16 (pursued)", "1095124 Josh.10.19 (Pursue)", "1095125 Josh.10.19 (Pursue)", "1096187 Josh.2.5 (Pursue)", "1096929 Josh.8.24 (pursued)", "1099532 Josh.2.7 (pursued)", "1099870 Josh.8.17 (pursued)", "1100649 Josh.24.6 (pursued)", "1100651 Josh.24.6 (pursued)", "1108076 Judg.7.23 (pursued)", "1108735 Judg.20.43 (pursued)", "1112827 Judg.8.12 (pursued)", "1112828 Judg.8.12 (pursued)", "1113262 Judg.4.16 (pursued)", "1113263 Judg.4.16 (pursued)", "1113438 Judg.20.45 (pursued)", "1114265 Judg.7.25 (pursued)", "1114294 Judg.1.6 (pursued)", "1114295 Judg.1.6 (pursued)", "1121272 1Sam.26.18 (pursue)", "1127766 1Sam.30.8 (pursue)", "1127777 1Sam.30.8 (Pursue)", "1129782 1Sam.24.14 (pursue)", "1130463 1Sam.23.25 (pursued)", "1133706 1Sam.30.10 (pursued)", "1133770 1Sam.17.52 (pursued)", "1134485 1Sam.7.11 (pursued)", "1136445 2Sam.24.13 (pursue)", "1140278 2Sam.20.6 (pursue)", "1140280 2Sam.20.6 (pursue)", "1143028 2Sam.17.1 (pursue)", "1143029 2Sam.17.1 (pursue)", "1146428 2Sam.20.10 (pursued)", "1146430 2Sam.20.10 (pursued)", "1148875 2Sam.2.28 (pursued)", "1148876 2Sam.2.28 (pursued)", "1149386 2Sam.2.19 (pursued)", "1149387 2Sam.2.19 (pursued)", "1149715 2Sam.2.24 (pursued)", "1149716 2Sam.2.24 (pursued)", "1149814 2Sam.22.38 (pursued)", "1150573 2Sam.20.7 (pursue)", "1150575 2Sam.20.7 (pursue)", "1150647 2Sam.20.13 (pursue)", "1150649 2Sam.20.13 (pursue)", "1168621 1Kgs.20.20 (pursued)", "1176771 2Kgs.9.27 (pursued)", "1176772 2Kgs.9.27 (pursued)", "1185497 2Kgs.25.5 (pursued)", "1185498 2Kgs.25.5 (pursued)", "1201457 2Chr.14.13 (pursued)", "1218034 2Chr.13.19 (pursued)", "1218035 2Chr.13.19 (pursued)", "1271714 Ps.18.37 (pursued)", "1343502 Jer.39.5 (pursued)", "1343503 Jer.39.5 (pursued)", "1344701 Jer.52.8 (pursued)", "1344702 Jer.52.8 (pursued)", "1387729 Hos.8.3 (pursue)", "1389447 Amos.1.11 (pursued)", "1389449 Amos.1.11 (pursued)", "1519119 Rev.12.13 (pursued)"]
- observation: 24245
  stage: layer-3.1
  kind: statement
  item: operation
  basis: stated
  text: In Exo 15:9, Deu 19:6, 1Sa 25:29, Psa 7:5, Psa 109:16, Psa 143:3, Amo 1:11, Lam 3:43 and Rev 12:13 the pursuit is aimed at a person's life or at the weak, to destroy them.
  ledger_row: 2536
  subgroups: ["going after"]
  occurrences: ["1005416 Exod.15.9 (pursue)", "1066140 Deut.19.6 (pursue)", "1066141 Deut.19.6 (pursue)", "1131980 1Sam.25.29 (pursue)", "1237988 Job.19.28 (pursue)", "1239904 Job.19.22 (pursue)", "1254167 Ps.143.3 (pursued)", "1254311 Ps.109.16 (pursued)", "1255503 Ps.71.11 (pursue)", "1265931 Ps.7.5 (pursue)", "1346065 Lam.3.43 (pursued)", "1389447 Amos.1.11 (pursued)", "1389449 Amos.1.11 (pursued)", "1519119 Rev.12.13 (pursued)"]
- observation: 24246
  stage: layer-3.1
  kind: link
  item: chain
  basis: stated
  text: The verses name what drives the pursuit: the enemy's desire to have its fill (Exo 15:9), the avenger's hot anger (Deu 19:6), Edom's anger and wrath kept forever (Amo 1:11), and God's anger in Lam 3:43 and Lam 3:66.
  ledger_row: 2536
  subgroups: ["going after"]
  occurrences: ["1005416 Exod.15.9 (pursue)", "1066140 Deut.19.6 (pursue)", "1066141 Deut.19.6 (pursue)", "1346065 Lam.3.43 (pursued)", "1346070 Lam.3.66 (pursue)", "1389447 Amos.1.11 (pursued)", "1389449 Amos.1.11 (pursued)"]
- observation: 24247
  stage: layer-3.1
  kind: statement
  item: circumstance
  basis: stated
  text: The hostile pursuit is carried on without turning back and without pity: kindness not remembered (Psa 109:16), killing without pity (Lam 3:43), pity cast off (Amo 1:11), no turning back till they were consumed (Psa 18:37, 2Sa 22:38).
  ledger_row: 2536
  subgroups: ["going after"]
  occurrences: ["1149386 2Sam.2.19 (pursued)", "1149387 2Sam.2.19 (pursued)", "1149814 2Sam.22.38 (pursued)", "1254311 Ps.109.16 (pursued)", "1271714 Ps.18.37 (pursued)", "1346065 Lam.3.43 (pursued)", "1389447 Amos.1.11 (pursued)", "1389449 Amos.1.11 (pursued)"]
- observation: 24248
  stage: layer-3.1
  kind: statement
  item: enactment
  basis: stated
  text: What the pursuit issues in is named: taking and seizing (Gen 31:23, Judg 1:6, Jer 39:5), killing (Jos 8:24, Lam 3:43), destroying and consuming (Exo 15:9, Psa 18:37), death (Deu 19:6, Psa 109:16).
  ledger_row: 2536
  subgroups: ["going after"]
  occurrences: ["1002313 Gen.31.23 (pursued)", "1005416 Exod.15.9 (pursue)", "1066140 Deut.19.6 (pursue)", "1066141 Deut.19.6 (pursue)", "1086236 Deut.28.45 (pursue)", "1096929 Josh.8.24 (pursued)", "1114265 Judg.7.25 (pursued)", "1114294 Judg.1.6 (pursued)", "1114295 Judg.1.6 (pursued)", "1140278 2Sam.20.6 (pursue)", "1140280 2Sam.20.6 (pursue)", "1146428 2Sam.20.10 (pursued)", "1146430 2Sam.20.10 (pursued)", "1149814 2Sam.22.38 (pursued)", "1176771 2Kgs.9.27 (pursued)", "1176772 2Kgs.9.27 (pursued)", "1218034 2Chr.13.19 (pursued)", "1218035 2Chr.13.19 (pursued)", "1254311 Ps.109.16 (pursued)", "1255503 Ps.71.11 (pursue)", "1271714 Ps.18.37 (pursued)", "1343502 Jer.39.5 (pursued)", "1343503 Jer.39.5 (pursued)", "1346065 Lam.3.43 (pursued)", "1346070 Lam.3.66 (pursue)"]
- observation: 24249
  stage: layer-3.1
  kind: statement
  item: circumstance
  basis: stated
  text: The pursuit is stopped or not begun in Gen 35:5, where terror from God falls on the cities, and in 2Sa 2:28, where Joab's trumpet ends the pursuit and the fighting.
  ledger_row: 2536
  subgroups: ["going after"]
  occurrences: ["992262 Gen.35.5 (pursue)", "992265 Gen.35.5 (pursue)", "1148875 2Sam.2.28 (pursued)", "1148876 2Sam.2.28 (pursued)", "1478924 Rom.9.30 (pursue)"]
- observation: 24250
  stage: layer-3.1
  kind: party
  item: party
  basis: stated
  text: In Psa 83:15, Jer 29:18, Lam 3:66, Nah 1:8 and Eze 35:6 God is the pursuer, with tempest, sword, anger or blood, toward a people or his enemies.
  ledger_row: 2536
  subgroups: ["going after"]
  occurrences: ["1072275 Deut.28.22 (pursue)", "1086236 Deut.28.45 (pursue)", "1236036 Job.13.25 (pursue)", "1240364 Job.30.15 (pursued)", "1267293 Ps.83.15 (pursue)", "1318794 Jer.48.2 (pursue)", "1318795 Jer.48.2 (pursue)", "1332622 Jer.29.18 (pursue)", "1346070 Lam.3.66 (pursue)", "1348324 Ezek.35.6 (pursue)", "1348332 Ezek.35.6 (pursue)", "1396159 Nah.1.8 (pursue)"]
- observation: 24251
  stage: layer-3.1
  kind: party
  item: party
  basis: stated
  text: In Exo 14:4 and Exo 14:8 the Lord hardens Pharaoh's heart and Pharaoh pursues Israel, so that the Egyptians shall know that he is the Lord.
  ledger_row: 2536
  subgroups: ["going after"]
  occurrences: ["1007225 Exod.14.4 (pursue)", "1007226 Exod.14.4 (pursue)", "1017218 Exod.14.8 (pursued)", "1017219 Exod.14.8 (pursued)"]
- observation: 24252
  stage: layer-3.1
  kind: statement
  item: operation
  basis: stated
  text: In Rom 14:19, 1Cor 14:1, 1Ti 6:11, 2Ti 2:22, 1Pe 3:11, Psa 34:14 and Isa 51:1 the hearers are called to pursue a good: peace, love, righteousness, faith, godliness, steadfastness and gentleness.
  ledger_row: 2536
  subgroups: ["going after"]
  occurrences: ["1265368 Ps.34.14 (pursue)", "1306545 Isa.51.1 (pursue)", "1478924 Rom.9.30 (pursue)", "1479773 Rom.9.31 (pursued)", "1479969 Rom.14.19 (pursue)", "1483275 1Cor.14.1 (Pursue)", "1499466 1Tim.6.11 (Pursue)", "1499467 1Tim.6.11 (Pursue)", "1500395 2Tim.2.22 (pursue)", "1508465 1Pet.3.11 (pursue)"]
- observation: 24253
  stage: layer-3.1
  kind: link
  item: chain
  basis: stated
  text: The pursuit of a good comes after a turning or a flight: turn from evil and do good, then seek peace and pursue it (Psa 34:14, 1Pe 3:11); flee these things or youthful passions, then pursue righteousness (1Ti 6:11, 2Ti 2:22).
  ledger_row: 2536
  subgroups: ["going after"]
  occurrences: ["1265368 Ps.34.14 (pursue)", "1306545 Isa.51.1 (pursue)", "1387729 Hos.8.3 (pursue)", "1499466 1Tim.6.11 (Pursue)", "1499467 1Tim.6.11 (Pursue)", "1500395 2Tim.2.22 (pursue)", "1508465 1Pet.3.11 (pursue)"]
- observation: 24254
  stage: layer-3.1
  kind: statement
  item: circumstance
  basis: stated
  text: In Rom 9:30 and Rom 9:31 pursuit and attainment part: the nations that did not pursue righteousness reached it by faith, and Israel that pursued a law leading to it did not reach it.
  ledger_row: 2536
  subgroups: ["going after"]
  occurrences: ["1478924 Rom.9.30 (pursue)", "1479773 Rom.9.31 (pursued)"]
- observation: 24255
  stage: layer-3.1
  kind: statement
  item: operation
  basis: stated
  text: In Jude 7 and Hos 2:7 the going after is of a forbidden desire: other flesh, and lovers the wife does not overtake or find.
  ledger_row: 2536
  subgroups: ["going after"]
  occurrences: ["1385716 Hos.2.7 (pursue)", "1512349 Jude.1.7 (pursued)", "1512350 Jude.1.7 (pursued)"]
- observation: 24256
  stage: layer-3.1
  kind: link
  item: chain
  basis: stated
  text: In Hos 2:7 the failed pursuit of the lovers is followed by a turning back: the wife resolves to return to her first husband, for it was better then.
  ledger_row: 2536
  subgroups: ["going after"]
  occurrences: ["1385716 Hos.2.7 (pursue)", "1479773 Rom.9.31 (pursued)"]
- observation: 24257
  stage: layer-3.1
  kind: statement
  item: circumstance
  basis: stated
  text: In the chase narratives the pursued flee or escape, the other half of the pursuit (Judg 1:6, Judg 8:12, 1Ki 20:20, 2Ki 9:27), and in 2Sa 24:13 fleeing before pursuing foes is one of three judgments.
  ledger_row: 2536
  subgroups: ["going after"]
  occurrences: ["1112827 Judg.8.12 (pursued)", "1112828 Judg.8.12 (pursued)", "1113438 Judg.20.45 (pursued)", "1114294 Judg.1.6 (pursued)", "1114295 Judg.1.6 (pursued)", "1136445 2Sam.24.13 (pursue)", "1140278 2Sam.20.6 (pursue)", "1140280 2Sam.20.6 (pursue)", "1168621 1Kgs.20.20 (pursued)", "1176771 2Kgs.9.27 (pursued)", "1176772 2Kgs.9.27 (pursued)"]
- observation: 24258
  stage: layer-3.1
  kind: statement
  item: circumstance
  basis: stated
  text: In Job 30:15 Job's honor is chased off as by the wind while terrors are turned on him and his prosperity passes like a cloud.
  ledger_row: 2536
  subgroups: ["going after"]
  occurrences: ["1236036 Job.13.25 (pursue)", "1240364 Job.30.15 (pursued)"]
- observation: 24259
  stage: layer-3.1
  kind: link
  item: chain
  basis: stated
  text: Before the pursuit David inquires of the Lord and is told to pursue with the promise that he will surely overtake (1Sa 30:8); in Jos 8:16 and Judg 7:23 the people are first called together.
  ledger_row: 2536
  subgroups: ["going after"]
  occurrences: ["1090121 Josh.8.16 (pursue)", "1090123 Josh.8.16 (pursue)", "1090124 Josh.8.16 (pursued)", "1090126 Josh.8.16 (pursued)", "1108076 Judg.7.23 (pursued)", "1127766 1Sam.30.8 (pursue)", "1127777 1Sam.30.8 (Pursue)"]
