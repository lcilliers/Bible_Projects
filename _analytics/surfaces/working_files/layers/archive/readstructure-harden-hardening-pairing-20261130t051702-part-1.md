# ReadStructure -- harden / hardening -- step 2.1 -- packet 15

## What to do

Step 2.1, the structure of one subgroup (stage 1, B3): what stands with the subgroup's words in each verse, read from the stored structure. One item at a time: double-meaning (a surface with more than one code), qualifier (negators and the word each reaches, adjectives, adverbs, prepositional qualifiers), entity (who is named or referred to), direction (from whom to whom, by the grammar), pairing (one row for each partner collection: its words in the verses shared with the subgroup). Nothing here says what anything does for the inner being; that begins at step 3.1.

Read:
- Take one row at a time (`rows`): what it asks, its occurrences (`as`: member, the subgroup's word; partner, the other word), and its verses.
- Read each verse (`verses`) from its stored structure, one line for each word: * marks an occurrence of the subgroup; then the position, surface, Strong's code and morph, and what the pairing makes of the word (its type, the qualifier it carries, a negator, a party, the collections of a word of another collection). Nothing is evaluated that is not stored.
- Where each word stands: its side and distance from the subgroup's word, from the positions. Adjacency is not scope: a negator or qualifier is read for the word it reaches by the grammar.
- A pairing row shows the WordNet control for its partner collection: a pairing WordNet gives and the verses do not show is one to look for; a pairing only the verses show has no control.
- Differences in meaning are read from the base data (the Strong's code, the morph, the construction), not from the English alone. The subgroup's 1.1 senses (`senses`) are what the findings build on.
- An older observation marked `class` matches one of the recurring classes (cfg_setting layer.read_types older_classes): the mark names the action the class usually takes; read it and confirm that action or answer otherwise, with its reason.

Write:
- The items of `rows`: for each row, disposition observed with its `findings`, or none with its `reason` (where the row allows none: nothing of the item stands with the subgroup in its verses).
- One finding for each distinct thing the structure shows; the same finding in several verses is ONE finding naming all its occurrences; a verse that shows something different is its own finding. Together the findings name every occurrence of the row (occurrence ids or verse references), each in one finding.
- kind: as the template gives it (pairing; relation for direction; face for double-meaning). obs_text: concise; names the verses it holds in, as the package writes the references (for example Act 18:4); states what the structure shows (which word, where it stands, what it reaches or gives by the grammar); never a verse restated, never what it does for the inner being.
- basis: stated (the verse says it) or read (read from the structure), with `grounds`: words copied exactly from the verses it is tied to (the record checks them).
- Each subgroup's surface has its own finding; none joins two subgroups. A data error is named in grounds, not fixed.
- `older`: answer each older observation shown under the row, once: keep (with `nature`), restate (with `nature`, `new_text`, `checked`), merge (with `into`), consume (with `carriers` ["this"] or observation ids, and `mapping`), delete_neither (with `reason`), carry (with `to` and `reason`), defer (with `collection`, `nature`, `finding`). One listed under another row is answered there.
- Where a reading, sense, enrichment or finding holds every occurrence of the row's subject, `occurrences` may be "all": the recorder names them.
- A text with a superlative or universal word (cfg_setting layer.read_types universal_words) is refused unless the item gives 'confirmed_universal=true' and the text says every case was checked (B:36); otherwise word it to what was read.
- A pairing whose partner word is used only grammatically in these verses (in order to, a future will, in return for) is answered disposition form_only with its reason: the row closes as none and no pairing is written. Each partner occurrence shows its position, side and distance from the subgroup's word.
- A data error seen in the stored data of a row (a surface stored on the wrong code, a wrong morph) is not read into the row: stage it as item data_flag of the row (-Parent <ledger_id>), saying in words what is wrong and naming its verse, with the occurrences it is seen on. It is written with tag data-error (RG-16); those occurrences are still read in the row's own readings or findings (LR-02).
- Then: stage each answer item with Collection-Build.ps1 -Action Answer -Packet <packet> -Item <item> [-Parent <id>] -Set 'field=value',... (the items and their fields are listed at the end of the view; nothing is written by hand, and a text with ' doubles it: ''); -Action AnswerList -Packet <packet> shows what is still unanswered; -Action CheckAnswer -Packet <packet> lists every problem at once, each with its rule, nothing written; then -Action RecordStructure -Packet <packet>. The record refuses the whole answer on any fault and lists every fault.

## Refused when (by rule)

- B:127: (each item is read and said in its own words)
- B:36: a superlative or universal word stands only where every case was checked
- DA-02: belongs to collection; the nodes do not carry the collections
- IB-07: is not marked evidence: an inner-being observation traces to evidence; an observation does not trace itself
- LR-01: is not closed (every row answered
- LR-02: the text names none of them; names its grounds in the words of the verse; are not words of the lexicon entries; are not words of the verses; the data holds no occurrence for this aspect; names the occurrences it is about; names no occurrence (fill occurrences; are already in another sense; are in no sense; no occurrence to adopt for
- LR-03: cannot be recorded as none; none needs its reason
- PC-01: -File is not taken: an answer is written item by item; give the packet of this read; -Packet is the number of a packet; -Packet is required: the number of the packet the read printed; does not exist: give the number the read command printed; is not a step of the layered reading; is not a live subgroup of; no live collection; has no live subgroup; -Item must be one of; cannot read ;  are required;  is required
- PC-02: -Withdraw takes -AnswerId; the -Set values could not be read; -Set is required: the item's fields; -Item is required: the kind of answer item; a list of numbers separated by commas; a number is required, not; each value is given as 'field=value'; is a map: give each entry as; takes no '.; are not taken by this item; it takes; is not an item of a; give -Parent <; takes no -Parent; it answers: give '; each is required of this item; a replacement is the same item under the same parent; this is answered already (answer; answer (its `command` must be; is a list of {observation, action, reason; the answer holds no ; (fill.senses): at least one; this is not the answer of a read
- PC-03: is not a staged item of packet; is not one the packet offers; not a ledger row of; is not a 2.1 row of subgroup; occurrences that are not occurrences of; is not an older live observation on the occurrences of this row; is not an open old observation of this subgroup; adopt names a live observation; a deferral names a live collection; has no matching live verse_lexical row; both must be different live observations;  is not an occurrence of ; is not a live observation; is not a live node; does not exist;  is not a ; merge names a live observation to keep; defer names a live collection
- PC-04: form_only is for a row of the items; true or false, not; action is one of the validation actions the packet lists; not a value the form allows; kind must be one of; basis must be one of; role must be one of; route must be one of; tag must be one of; stage must be one of; nature must be one of; disposition must be observed; is not a node role; cannot be modified (allowed:; not in live cfg_enum ib_observation; , the item takes ; action is one of; names its marker, nature one of
- PC-05: answer the packet the latest read printed; only an open or an unvalidated row is recorded;  row is answered by its own command; the evidence validation of ; has no open row; is open; other items are; its group is retired or missing; carry names a LATER step of; the loop is for one subgroup at a time; partner collection 
- PC-06: is held by another process;  took more than 
- PC-07: have no answer items configured; the answer items of the reads are not configured; cfg_setting layer.reading is missing; cfg_setting layer.scan; layer.reading step ; (apply iba/app/migration/archive/; the code is ahead of the config; have no nature in cfg_setting layer.reading; the read names rule(s) not active; is empty: run install_nature; are not ib_observation.tag values;  is missing
- RG-06: carries its route; this item takes no route
- RG-16: a data flag is recorded only at the steps; data_flags is a list of flags
- RW-01: say it in words; needs its reason, in words; say in words what was checked; say what it states that the existing record does not; state the finding the collection is to close; say in words which words it relies on; say in words why the word supports no finding; is the last word node of observation; already holds that occurrence: drop the node instead; its occurrence is on no live node of; carry gives its reason in words
- RW-03: is already live as observation; the same text as; a merge is for the same description
- RW-04: the text says what was found in words; restates the verse; the observation text is missing or under; is a bare negation with no actual content; is not the ESV's wording
- RW-09: adopt needs its reason in words
- RW-12: morph_code is empty but; ) has no 
- RW-13: are still open in the ledger; have no answer in fill.older; its fate is not recorded; is not in the change log of observation; the change log does not show it
- RW-14: the statement used more than
- VA-03: name the carrying observations; the mapping is stated in words; occurrence(s) are on no node of; not carried needs its reason
- VA-04: only an observation that is neither is deleted here; repair those traces first
- VA-05: is an inner-being finding (its nodes carry an inner-being role); a deferred observation is marked now

## Limits

- grounds and every reason: characters at least: 10
- observation text: characters at least: 40
- consecutive verse words a text may copy, at most: 7

## The rules

- RG-14 morph-read: Morph is read, not carried: where occurrences of a word show different stems or voices, record whether the subject does, undergoes or causes the act.
- RG-16 homonym-and-data-error: A word that is only a homonym or a name, with no meaningful context, is recorded as such (tag no-human-context) and left. Data errors found while reading are flagged (tag data-error), not fixed in the reading. At S1 and 2.1 the flag is the answer item data_flag of the row it is seen in (cfg_setting layer.reading data_flag); at 3.1 it is a flag finding.
- RG-21 grain: A word is read per its lettered Strong's code (its grain), never the bare lemma (B:113). The occurrences of a word with several senses are related per grain and never aggregated across grains: related verses are same-grain occurrences.
- RO11 one-row-per-code: One observation per finding, never a duplicate description; a finding applying to several verses or words carries several nodes, each with the word's role in it.
- RW-03 no-duplicates-multi-node: One observation per finding: the same description is never written twice. Applied to another verse, word or scope it gains a node on the existing observation.
- RW-04 concise-verse-specific: Observation text is concise and tied to this verse's content, never a restatement of the word's dictionary sense. A transliteration is never given without its gloss.
- RW-08 slants-own-rows: Where the evidence points to more than one reading, each is its own observation with its own evidence.
- RW-09 reread-builds-on-prior: A re-read includes the observations already recorded for the verse, so the reading sees prior findings and builds on them.
- RW-11 missing-is-named: Missing data in the base extract is named as a gap, never substituted from memory or outside knowledge.
- RW-13 older-observations-answered-at-record: Every older live observation with a live node on an occurrence of the row (a stage that is not the build's own) is answered in fill.older when the row is recorded, once: keep or restate (each with its marker), merge into a named observation, consume (live observations carry its meaning, stated in words, verified before it is deleted), delete as neither (comment first), or defer to a named collection (marked now; only the finding is left to that collection). An observation already marked by the validation, answered in a build or deferred is not asked again. A new observation whose text equals that of another live observation of the collection is refused, the other named. LayerCheck re-derives both from the tables. The end state of a collection's build is that every observation of its scope is marked and fixed or deleted, every word node complete or with its reason, and each deferral owned by a named collection.
- RS-04 existing-checked-accept-modify-delete: When a verse is worked, every existing observation and node on it, of any stage, is checked against the verse by its wording. The stage is not an indication of the nature of an observation and is never used to filter. Each observation is accepted, modified (changed in place; the old value, the new value and the reason are kept in ib_observation_change), soft deleted (the `deleted` column, with the reason), merged (a duplicate description, into the observation that is kept) or, when its wording shows it is not verse understanding, left exactly as it is with the reason. The check's fixes are part of it and need no separate approval. Nothing is physically deleted.
- LR-02 nodes-are-built-from-the-data: The nodes of a layer observation are the occurrences the aspect demands (a word's occurrences, the group's occurrences, the partner's occurrences in the verses they share), written by the recorder with the collection and the subgroup of each surface; they are never typed. An item answered by senses (word-sense) names, for each sense, the occurrences it holds for, and together the senses cover every occurrence; the recorder checks them against the data. The interpretation is the observation text, founded in what the evidence shows (basis stated or read, B:131) and tied to its verses (the text names them and does not restate them): the items of every step (S1, 1.1, 1.2, 2.1) state what the dictionary, the verses and the stored structure show of a word and never what a word does for the inner being; their nodes carry the role lexical and no route. The whole file is checked and written in one transaction; any problem refuses all of it. A row answered again withdraws its earlier observations with the reason. The one exception is a data flag (item data_flag at S1 and 2.1, tag data-error, RG-16): it states an error in the stored data, not a reading of the word, so its occurrences also stand in the row's readings and it is not counted among them (#2637 C8, researcher 2026-11-30).
- LR-03 none-needs-a-permitted-reason: An aspect is recorded as none only where its item allows it (cfg_setting layer.reading none_allowed) and with its reason in words. A group definition and a group's Strong's enrichment are always observed.
- DA-02 a-node-per-occurrence-with-its-surfaces-collection: A node is on one occurrence (verse_lexical_id) and carries the collection of its surface (a supportive node, the collection of the surface it supports); a node already on the observation for the same occurrence is not written twice, and takes the role. A node with no collection to carry, or on a verse out of scope (B:130), is not written and is listed.
- VA-03 consumption-is-verified-before-deletion: An older observation is deleted as consumed only when live observations carry its meaning: every word occurrence of it is on a live node of a carrier or named as not carried with its reason, the mapping is stated in words (what the old says, which carrier states each part), the traces to it are re-pointed or replaced, and the consumption is kept as `consumed_by`. An observation that holds more than one finding is split first.
- VA-04 neither-evidence-nor-inner-being-is-deleted: An observation that is neither evidence nor inner being contributes nothing to the purposes of the observations (researcher, 2026-11-22): it is commented with its reason and the word occurrences no other live observation holds, then deleted. An observation already marked, or one another observation traces, is not deleted this way.
- IB-07 inner-being-observations-trace-to-evidence: Every live observation marked inner_being holds at least one live traced node on a live observation marked evidence, or on a live inner-being observation that itself traces to evidence (the trace chain of stage 4: a 3.2 behaviour traces the 3.1 elements it gathers, a 3.3 match the 3.1 and 3.2 observations it comes from; at most three links), unless it is recorded self-evidencing: it quotes its verse in full and holds a word node for every word it relies on. A traced node never points at a deleted observation. A trace points first at existing evidence; an evidence observation is created only when none states the fact and it states what the nodes and the quotation do not. An inner-being observation traced to evidence not yet marked is pending, not failed.
- LR-01 a-step-opens-on-gates-and-derives-its-ledger: A step of the layered reading opens only when the grouping is finished (every surface placed in a subgroup or isolated with its reason, every subgroup holding a surface) and the previous step is closed; with -Subgroup the needs and gates are judged for that subgroup alone (#2538). Step S1 is read after the grouping; step 1.1 needs step S1 closed: every word of the subgroup (surface and lettered Strong's code) answered and validated. Opening derives one ledger row for each aspect the data demands (cfg_setting layer.reading); an aspect the data no longer demands is retired, a new one is added, and a second open changes nothing.
- PC-01 the-command-names-a-live-unit: A read or record command names a live collection, a live subgroup of it where the read is by subgroup, and a step or item the layered reading knows. A command that names one that does not exist is refused and writes nothing.
- PC-02 the-answer-is-the-packet-form: An answer is the output form its read wrote: the `command` of that read; every entry an object, or a list, where the form has one; each field in its place with its type (a key unique in the answer, a text, a reason in words); each item answered once; and at least one entry where the form asks for entries. A file in another shape is refused whole and nothing is written.
- PC-03 names-are-those-the-packet-offers: Every ledger row, occurrence, observation, sense, node, verse and collection an answer names is one the packet offered for this unit, or a key the answer itself defines, and is live in the database. A name outside them is refused.
- PC-04 values-from-the-allowed-lists: Every coded value of an answer (kind, basis, item, part, role, route, mode, polarity, flag type, disposition, verdict, action, nature, stage, status) is one of the values the configuration allows for it (cfg_enum, cfg_setting layer.reading, reading.observation_items, validate.reading), as the packet lists them. Any other value is refused.
- PC-05 the-unit-is-at-its-step: A read or record runs only where the ledger has its unit at that step: the row open, or answered and not yet validated, and the steps before it closed (S1 before 1.1; the 2.1 rows before the sweep; the sweep before the evidence validation; its gate before 3.1; every subgroup through 3.1 before 3.2). Out of order it is refused, and the message names what comes first.
- PC-06 within-the-configured-limits: A read writes its packet within the time and size the configuration sets (cfg_setting layer.read_types: limits, package_max_chars, read_max_seconds). A read that would exceed them is refused, nothing is written, and the limit is named.
- PC-07 the-config-the-code-needs-is-present: The code of the reading runs only where the configuration it reads is in place (the settings, steps, items, natures, enums and rules it names). Where the code is ahead of the configuration, the command is refused and names what is missing.
- RG-06 parties-and-route: Record the parties: who bears the act, who causes it, who is acted on (source, target, impact, purpose), and the route (cfg_enum observation_route), whose meaning is cfg_behaviour_rule 72 (route-verses-hib-other-beings-data-only): A another being in its own right, B another being with the human inner being, C no bearing, data only; a verse may take A and B. A non-human being is never itself a HIB; a collective stays one HIB; an implied party is named as referential, never asserted.
- RW-01 changed-only-by-reading: No observation is changed except by a reading, and every change is recorded with its reason. An observation no longer supported by the verse is soft-deleted, with the reason.
- RW-12 marker-and-node-columns-at-creation: An observation is created with its marker (ib_observation.nature, from the item answered, cfg_setting layer.reading items.<item>.nature; a finding file never sets it) and every word node with the columns of layer.reading node_required. A column the data cannot give (layer.reading node_gap_columns: an empty morph in the source row, a surface with no placement in the collection index) is left empty and its reason is kept on the node (disposition_note); any other missing column refuses the whole file and nothing is written. A trace to a deleted observation is refused (IB-07).
- RW-14 every-lookup-is-pinpointed: A lookup of related data in the build or the validation is by an indexed column and takes a chunk of ids (cfg_setting layer.scan chunk); none runs once for each item of a list, and a statement that uses more work than layer.scan max_vm_ops is stopped and named, nothing written (lib/scanguard.py). The tests refuse a statement of the build whose query plan scans a table (layer.scan scan_ok lists the temporary tables a statement may scan).
- VA-05 the-marker-follows-content-not-stage: Evidence states what the data are or show, tied to a verse. Inner being states how something works in the inner being, based on evidence, a building block of the stage 5 claims. The marker (ib_observation.nature) follows the content and purpose of the observation, never its stage (RS-04): an observation of any stage may be inner being when it traces to evidence. One that states both is split. The marker is set when the observation is created, by the item that is answered (cfg_setting layer.reading items.<item>.nature); a finding file never sets it; the validation changes it only where the content shows the item's nature does not hold.
- B:127 collection-taken-through-whole-path-with-researcher: The unit of study is the collection. Each collection taken up in the study goes through the whole path: observations, claims, narration (the narrative's chapter 10 is built by collection). Claude reads the evidence and decides in the majority of cases, the researcher scrutinises Claude's judgement and decides what the evidence cannot settle (collection-reading-runs-in-layers); Claude prepares and presents the aspects of the synergy and analysis in a form the researcher can digest, and records everything faithfully and completely in the database so that every step is traceable. No bulk or one-shot analysis, by Claude or by a model on the Ollama server, is used to produce the study result: the nuances of the base data are too varied and interwoven to be reduced to a narrow band. Item-by-item roles written in one pass, templated observation text and sense groups assigned by pattern are not a substitute for reading and articulating each discovery (for example what is sought, what is found or not found, why and when). Engagement of a collection (Engagement.ps1) is a preparatory step inside this path, not the result.
- B:36 no-unsubstantiated-superlatives: A superlative claim ('most', 'clearest', 'strongest', and similar) is not written unless every candidate was actually checked against it — an unverified superlative is exactly the kind of unearned-confidence claim `inferential-not-confirmed` already forbids, made concrete.

## item

pairing

## made

2026-11-30T05:17:02Z

## batch

- rows: 12
- rows_left_after_this: 15

## senses

- sense: 24415
  text: Made unyielding: a heart, spirit or self made firm, heavy or hard so that it holds out against a demand or a person, told with the strength root (Exo 7:13, Exo 14:4, Jos 11:20, 2Ch 36:13, Deu 15:7, Dan 5:20), the weight root (Exo 8:15, Exo 9:7, Exo 7:14, 1Sa 6:6) and the hardness roots (Exo 7:3, Deu 2:30, Job 9:4, Psa 95:8, Isa 63:17, Rom 9:18, Heb 3:8, Heb 3:13); the Lord, the person or no named agent does it, and the verses set it beside refusing to listen, to let go or to turn.
  verses: ["Exod.14.17", "Exod.10.1", "1Sam.6.6", "Heb.3.13", "2Chr.36.13", "Exod.7.13", "Exod.7.22", "Exod.8.19", "Exod.9.35", "Exod.9.12", "Exod.10.20", "Exod.10.27", "Exod.11.10", "Exod.14.8", "Exod.8.15", "Exod.9.34", "Exod.8.32", "Exod.9.7", "Exod.7.14", "Deut.2.30", "Job.9.4", "Dan.5.20", "Rom.9.18", "Heb.3.15", "Heb.4.7", "Heb.3.8", "Deut.15.7", "Josh.11.20", "Exod.14.4", "Exod.4.21", "Exod.7.3", "Ps.95.8", "Isa.63.17"]
- sense: 24416
  text: Made dull: hearts or minds made callous and unperceiving, the Greek verb and its noun, set beside not understanding, not perceiving or not seeing (Mar 6:52, Mar 8:17, Joh 12:40, 2Cor 3:14), and said of Israel as a group in part and for a time (Rom 11:7, Rom 11:25); the image is of a callus, a covering that dulls, rather than a will set against a demand.
  verses: ["Mark.8.17", "Mark.6.52", "Rom.11.7", "2Cor.3.14", "John.12.40", "Rom.11.25"]
- sense: 24417
  text: Hardened skin: a literal bodily hardening in Job 7:5, the skin of a sick man crusting and breaking open again, the one occurrence of the subgroup where the word names a physical surface and not a heart, spirit or person.
  verses: ["Job.7.5"]

## rows

- ledger_id: 2771
  item: pairing
  subject: heritage
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Isa 63:17"]
  occurrences:
    - {"occurrence": 1297920, "reference": "Isa 63:17", "surface": "harden", "strong": "H7188", "as": "member", "position": 5}
    - {"occurrence": 1297933, "reference": "Isa 63:17", "surface": "heritage", "strong": "H5159", "as": "partner", "position": 14, "side": "after", "distance": 9}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Isa 63:17: O Lord, why do you make us wander from your ways and harden our heart, so that we fear you not? Return for the sake of your servants, the tribes of your heritage.
       0 lord H3068G HNpt | entity (divine); party divine
       0 us H9035 HSp1bp
       1 why H4100 HPi
       1 to/for H9005 HR
       2 wander H8582 HVhi2ms | word of another collection; collections astray
       3 from H9006 HR
       4 ways H1870G HNcmpc
      *5 harden H7188 HVhi2ms | member of this collection
       5 your H9021 HSp2bs
       6 heart H3820A HNcmsc | word of another collection; collections heart
       7 fear H3374 HNcfsc | word of another collection; collections fear
       8 from H9006 HR
       8 our H9025 HSp1bp
       9 return H7725G HVqv2ms | word of another collection; collections return
       9 your H9021 HSp2ms
       10 sake H4616 HTc | connective
       11 servants H5650 HNcmpc | entity (human); party human
       12 tribes H7626H HNcmpc
       12 your H9021 HSp2ms
       13 your H9021 HSp2ms
       14 heritage H5159 HNcfsc | word of another collection; collections heritage
- ledger_id: 2772
  item: pairing
  subject: impartial
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Rom 11:25"]
  occurrences:
    - {"occurrence": 1478367, "reference": "Rom 11:25", "surface": "hardening", "strong": "G4457", "as": "member", "position": 12}
    - {"occurrence": 1478366, "reference": "Rom 11:25", "surface": "partial", "strong": "G3313", "as": "partner", "position": 11, "side": "before", "distance": 1}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Rom 11:25: Lest you be wise in your own sight, I do not want you to be unaware of this mystery, brothers: a partial hardening has come upon Israel, until the fullness of the Gentiles has come in.
       0 lest G1063 CONJ | connective
       0 lest G3363 CONJ | connective
       1 you G5209 P-2AP
       2 be G1510 V-PAS-2P
       3 wise G5429 A-NPM | word of another collection; qualifier morph: adjective; collections wise
       4 in G3844 PREP
       5 own G1438 F-2DPM
       6 want G2309 V-PAI-1S | word of another collection; collections desire
       7 be unaware G0050 V-PAN | word of another collection; collections know
       7 be unaware G3756 PRT-N | negator; qualifier negator; negator
       8 this G3778 D-ASN
       9 mystery G3466 N-ASN
       10 brothers G0080 N-VPM | entity (human); party human
       11 partial G3313 N-GSN | word of another collection; collections impartial
      *12 hardening G4457 N-NSF | member of this collection
       13 come G1096 V-2RAI-3S
       14 israel G2474 N-DSM-L
       15 until G0891 PREP
       15 until G3739 R-GSM
       16 fullness G4138 N-NSN
       17 gentiles G1484 N-GPN
       18 come in G1525 V-2AAS-3S
- ledger_id: 2773
  item: pairing
  subject: know
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Exo 14:4", "Mar 8:17", "Rom 11:25"]
  occurrences:
    - {"occurrence": 1007221, "reference": "Exo 14:4", "surface": "harden", "strong": "H2388G", "as": "member", "position": 0}
    - {"occurrence": 1421739, "reference": "Mar 8:17", "surface": "hardened", "strong": "G4456", "as": "member", "position": 18}
    - {"occurrence": 1478367, "reference": "Rom 11:25", "surface": "hardening", "strong": "G4457", "as": "member", "position": 12}
    - {"occurrence": 1007236, "reference": "Exo 14:4", "surface": "know", "strong": "H3045", "as": "partner", "position": 9, "side": "after", "distance": 9}
    - {"occurrence": 1421723, "reference": "Mar 8:17", "surface": "aware", "strong": "G1097", "as": "partner", "position": 2, "side": "before", "distance": 16}
    - {"occurrence": 1478361, "reference": "Rom 11:25", "surface": "be unaware", "strong": "G0050", "as": "partner", "position": 7, "side": "before", "distance": 5}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Exo 14:4: And I will harden Pharaoh’s heart, and he will pursue them, and I will get glory over Pharaoh and all his host, and the Egyptians shall know that I am the Lord.” And they did so.
      *0 harden H2388G HVpq1cs | member of this collection
       1 pharaoh’s H6547J HNtmsa | entity (human); party human
       2 heart H3820A HNcmsc | word of another collection; collections heart
       2 heart H0853 HTo | word of another collection; collections heart
       3 pursue H7291 HVqq3ms | word of another collection; collections strive
       3 pursue H0310A HAcmpc | word of another collection; qualifier morph: adjective; collections strive
       4 get glory H3513G HVNc1cs
       4 them H9038 HSp3mp
       5 pharaoh H6547J HNtmsa | entity (human); party human
       5 in/on/with H9003 HR
       6 all H3605 HNcmsc
       6 and H9002 HC | connective
       6 in/on/with H9003 HR
       7 host H2428A HNcmsc
       8 egyptians H4713 HNpl
       9 know H3045 HVqq3cp | word of another collection; collections know
       9 his H9023 HSp3ms
       10 i H0589 HPp1bs
       11 lord H3068G HNpt | entity (divine); party divine
       11 lord H3588A HTc | connective
       12 did H6213A HVqw3mp
       13 so H3651C HD | qualifier candidate; qualifier morph: adverb
    - Mar 8:17: And Jesus, aware of this, said to them, “ Why are you discussing the fact that you have no bread? Do you not yet perceive or understand? Are your hearts hardened?
       0 and G2532 CONJ | connective
       1 jesus G2424G N-NSM-P | entity (divine); party divine
       2 aware G1097 V-2AAP-NSM | word of another collection; collections know
       3 said G3004G V-PAI-3S
       4 them G0846 P-DPM
       5 why G5101 I-ASN
       6 discussing G1260 V-PNI-2P
       7 that G3754G CONJ | connective
       8 have G2192 V-PAI-2P
       9 no G3756 PRT-N | negator; qualifier negator; negator
       10 bread G0740 N-APM
       11 yet G3768 ADV-N | negator; qualifier negator; morph: adverb; negator
       12 perceive G3539 V-PAI-2P | word of another collection; collections wise
       13 or G3761 CONJ-N | negator; qualifier negator; negator
       14 understand G4920 V-PAI-2P | word of another collection; collections wise
       15 are G2192 V-PAI-2P
       16 your G5216 P-2GP
       17 hearts G2588 N-ASF | word of another collection; collections heart
      *18 hardened G4456 V-RPP-ASF | member of this collection
    - Rom 11:25: Lest you be wise in your own sight, I do not want you to be unaware of this mystery, brothers: a partial hardening has come upon Israel, until the fullness of the Gentiles has come in.
       0 lest G1063 CONJ | connective
       0 lest G3363 CONJ | connective
       1 you G5209 P-2AP
       2 be G1510 V-PAS-2P
       3 wise G5429 A-NPM | word of another collection; qualifier morph: adjective; collections wise
       4 in G3844 PREP
       5 own G1438 F-2DPM
       6 want G2309 V-PAI-1S | word of another collection; collections desire
       7 be unaware G0050 V-PAN | word of another collection; collections know
       7 be unaware G3756 PRT-N | negator; qualifier negator; negator
       8 this G3778 D-ASN
       9 mystery G3466 N-ASN
       10 brothers G0080 N-VPM | entity (human); party human
       11 partial G3313 N-GSN | word of another collection; collections impartial
      *12 hardening G4457 N-NSF | member of this collection
       13 come G1096 V-2RAI-3S
       14 israel G2474 N-DSM-L
       15 until G0891 PREP
       15 until G3739 R-GSM
       16 fullness G4138 N-NSN
       17 gentiles G1484 N-GPN
       18 come in G1525 V-2AAS-3S
- ledger_id: 2774
  item: pairing
  subject: live
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Exo 9:7"]
  occurrences:
    - {"occurrence": 1013864, "reference": "Exo 9:7", "surface": "hardened", "strong": "H3513H", "as": "member", "position": 10}
    - {"occurrence": 1013861, "reference": "Exo 9:7", "surface": "dead", "strong": "H4191", "as": "partner", "position": 7, "side": "before", "distance": 3}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Exo 9:7: And Pharaoh sent, and behold, not one of the livestock of Israel was dead. But the heart of Pharaoh was hardened, and he did not let the people go.
       0 pharaoh H6547J HNtmsa | entity (human); party human
       1 sent H7971G HVqw3ms
       2 behold H2009 HTj
       2 and H9002 HC | connective
       3 not H3808 HTn | negator; qualifier negator; negator
       4 one H0259 HAcfsa | qualifier candidate; qualifier morph: adjective
       4 one H5704 HR
       5 livestock H4735 HNcmsc
       5 from H9006 HR
       6 israel H3478 HNpl
       7 dead H4191 HVqp3ms | word of another collection; collections live
       8 heart H3820A HNcmsc | word of another collection; collections heart
       9 pharaoh H6547J HNtmsa | entity (human); party human
      *10 hardened H3513H HVqw3ms | member of this collection
       11 not H3808 HTn | negator; qualifier negator; negator
       11 and H9002 HC | connective
       12 people H5971A HNcmsa
       12 [the] H9009 HTd
       12 people H0853 HTo
       13 go H7971H HVpp3ms
- ledger_id: 2775
  item: pairing
  subject: majesty
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Dan 5:20"]
  occurrences:
    - {"occurrence": 1381238, "reference": "Dan 5:20", "surface": "hardened", "strong": "H8631", "as": "member", "position": 4}
    - {"occurrence": 1381246, "reference": "Dan 5:20", "surface": "glory", "strong": "H3367", "as": "partner", "position": 10, "side": "after", "distance": 6}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Dan 5:20: But when his heart was lifted up and his spirit was hardened so that he dealt proudly, he was brought down from his kingly throne, and his glory was taken from him.
       0 but H1768 AC | connective
       0 and H9002 AC | connective
       0 like/as H9004 AR
       1 heart H3825 ANcbsc | word of another collection; collections heart
       2 lifted up H7313 AVqp3ms
       3 spirit H7308 ANcbsc
       3 and H9002 AC | connective
       3 his H9023 ASp3ms
      *4 hardened H8631 AVqp3fs | member of this collection
       4 his H9023 ASp3ms
       5 dealt proudly H2103 AVhcc | word of another collection; collections pride
       5 to/for H9005 AR
       6 brought down H5182 AVHp3ms
       7 from H4481 AR
       8 kingly H4437 ANcfsc | word of another collection; collections chief
       9 throne H3764 ANcbsc
       10 glory H3367 ANcbsd | word of another collection; collections majesty
       10 [the] H9010 ATa
       10 and H9002 AC | connective
       10 his H9023 ASp3ms
       11 taken H5709 AVhp3mp | word of another collection; collections snatch
       12 from H4481 AR
       13 him H9033 ASp3ms
- ledger_id: 2776
  item: pairing
  subject: mighty
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Job 9:4"]
  occurrences:
    - {"occurrence": 1240604, "reference": "Job 9:4", "surface": "hardened", "strong": "H7185", "as": "member", "position": 4}
    - {"occurrence": 1240601, "reference": "Job 9:4", "surface": "mighty", "strong": "H0533", "as": "partner", "position": 2, "side": "before", "distance": 2}
    - {"occurrence": 1240603, "reference": "Job 9:4", "surface": "strength", "strong": "H3581B", "as": "partner", "position": 3, "side": "before", "distance": 1}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Job 9:4: He is wise in heart and mighty in strength — who has hardened himself against him, and succeeded?—
       0 wise H2450 HAamsc | word of another collection; qualifier morph: adjective; collections wise
       1 heart H3824 HNcmsa | word of another collection; collections heart
       2 mighty H0533 HAamsc | word of another collection; qualifier morph: adjective; collections mighty
       2 and H9002 HC | connective
       3 strength H3581B HNcmsa | word of another collection; collections mighty
      *4 hardened H7185 HVhp3ms | member of this collection
       4 who H4310 HPi
       5 against H0413 HR
       6 succeeded H7999A HVqw3ms
       6 him H9033 HSp3ms
- ledger_id: 2777
  item: pairing
  subject: mute
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Exo 9:34", "Rom 11:7", "2Cor 3:14"]
  occurrences:
    - {"occurrence": 1008028, "reference": "Exo 9:34", "surface": "hardened", "strong": "H3513H", "as": "member", "position": 8}
    - {"occurrence": 1478179, "reference": "Rom 11:7", "surface": "hardened", "strong": "G4456", "as": "member", "position": 12}
    - {"occurrence": 1486535, "reference": "2Cor 3:14", "surface": "hardened", "strong": "G4456", "as": "member", "position": 3}
    - {"occurrence": 1008023, "reference": "Exo 9:34", "surface": "ceased", "strong": "H2308", "as": "partner", "position": 5, "side": "before", "distance": 3}
    - {"occurrence": 1008024, "reference": "Exo 9:34", "surface": "ceased", "strong": "H3588A", "as": "partner", "position": 5, "side": "before", "distance": 3}
    - {"occurrence": 1478178, "reference": "Rom 11:7", "surface": "rest", "strong": "G3062", "as": "partner", "position": 11, "side": "before", "distance": 1}
    - {"occurrence": 1486546, "reference": "2Cor 3:14", "surface": "remains", "strong": "G3306", "as": "partner", "position": 14, "side": "after", "distance": 11}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Exo 9:34: But when Pharaoh saw that the rain and the hail and the thunder had ceased, he sinned yet again and hardened his heart, he and his servants.
       0 pharaoh H6547J HNtmsa | entity (human); party human
       1 saw H7200G HVqw3ms
       2 rain H4306 HNcmsa
       2 [the] H9009 HTd
       3 hail H1259 HNcmsa
       3 and H9002 HC | connective
       3 [the] H9009 HTd
       4 thunder H6963I HNcfpa
       4 and H9002 HC | connective
       4 [the] H9009 HTd
       5 ceased H2308 HVqp3ms | word of another collection; collections mute
       5 ceased H3588A HTc | word of another collection; collections mute
       6 sinned H2398 HVqcc | word of another collection; collections sin
       6 to/for H9005 HR
       7 again H3254G HVhw3ms
      *8 hardened H3513H HVhw3ms | member of this collection
       9 heart H3820A HNcmsc | word of another collection; collections heart
       10 his H9023 HSp3ms
       11 servants H5650 HNcmpc | entity (human); party human
       11 and H9002 HC | connective
       11 his H9023 HSp3ms
       11 servants H1931 HPp3ms
    - Rom 11:7: What then? Israel failed to obtain what it was seeking. The elect obtained it, but the rest were hardened,
       0 what G5101 I-ASN
       1 then G3767 CONJ | connective
       2 israel G2474 N-NSM-L
       3 failed G3756 PRT-N | negator; qualifier negator; negator
       4 obtain G2013 V-2AAI-3S | word of another collection; collections snatch
       5 what G3778 D-ASN
       6 seeking G1934 V-PAI-3S | word of another collection; collections search
       7 the G1161 CONJ | connective
       8 elect G1589 N-NSF
       9 obtained G2013 V-2AAI-3S
       10 but G1161 CONJ | connective
       11 rest G3062 A-NPM | word of another collection; qualifier morph: adjective; collections mute
      *12 hardened G4456 V-API-3P | member of this collection
    - 2Cor 3:14: But their minds were hardened. For to this day, when they read the old covenant, that same veil remains unlifted, because only through Christ is it taken away.
       0 but G0235 CONJ | connective
       1 their G0846 P-GPM
       2 minds G3540 N-NPN | word of another collection; collections heart
      *3 hardened G4456 V-API-3S | member of this collection
       4 for G1063 CONJ | connective
       5 to G0891 PREP
       6 this G4594 ADV | qualifier candidate; qualifier morph: adverb
       7 day G2250 N-GSF
       8 when G1909 PREP
       9 read G0320 N-DSF
       10 old G3820 A-GSF | word of another collection; qualifier morph: adjective; collections refresh
       11 covenant G1242 N-GSF
       12 same G0846 P-NSN
       13 veil G2571 N-NSN
       14 remains G3306 V-PAI-3S | word of another collection; collections mute
       15 unlifted G0343 V-PPP-NSN
       15 unlifted G3361 PRT-N | negator; qualifier negator; negator
       16 because G3754H CONJ | connective
       17 through G1722 PREP
       18 christ G5547 N-DSM-T | entity (divine); party divine
       19 away G2673 V-PPI-3S
- ledger_id: 2778
  item: pairing
  subject: offer
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Exo 7:14"]
  occurrences:
    - {"occurrence": 1010537, "reference": "Exo 7:14", "surface": "hardened", "strong": "H3515", "as": "member", "position": 6}
    - {"occurrence": 1010538, "reference": "Exo 7:14", "surface": "refuses", "strong": "H3985", "as": "partner", "position": 7, "side": "after", "distance": 1}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Exo 7:14: Then the Lord said to Moses, “ Pharaoh’s heart is hardened; he refuses to let the people go.
       0 lord H3068G HNpt | entity (divine); party divine
       1 said H0559 HVqw3ms
       2 to H0413 HR
       3 moses H4872 HNpm | entity (human); party human
       4 pharaoh’s H6547J HNtmsa | entity (human); party human
       5 heart H3820A HNcmsc | word of another collection; collections heart
      *6 hardened H3515 HAamsa | member of this collection; qualifier morph: adjective
       7 refuses H3985 HVpp3ms | word of another collection; collections offer
       8 people H5971A HNcmsa
       8 [the] H9009 HTd
       9 go H7971H HVpcc
       9 to/for H9005 HR
- ledger_id: 2779
  item: pairing
  subject: open
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Deu 15:7"]
  occurrences:
    - {"occurrence": 1078684, "reference": "Deu 15:7", "surface": "harden", "strong": "H0553", "as": "member", "position": 13}
    - {"occurrence": 1078687, "reference": "Deu 15:7", "surface": "shut", "strong": "H7092", "as": "partner", "position": 15, "side": "after", "distance": 2}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Deu 15:7: “ If among you, one of your brothers should become poor, in any of your towns within your land that the Lord your God is giving you, you shall not harden your heart or shut your hand against your poor brother,
       0 if H3588A HTc | connective
       1 one H0259 HNcfsc
       2 brothers H0251I HNcmpc
       3 become H1961 HVqi3ms
       4 poor H0034 HAamsa | word of another collection; qualifier morph: adjective; collections rich
       4 in/on/with H9003 HRd
       4 you H9031 HSp2ms
       5 any H0259 HNcfsc
       5 in/on/with H9003 HR
       5 your H9021 HSp2ms
       6 towns H8179H HNcmpc
       7 land H0776G HNcfsc
       7 in/on/with H9003 HR
       7 your H9021 HSp2ms
       8 that H0834A HTr | connective
       8 your H9021 HSp2ms
       9 lord H3068G HNpt | entity (divine); party divine
       10 god H0430G HNcmpc | entity (divine); party divine
       11 giving H5414G HVqrmsa | word of another collection; collections share
       11 your H9021 HSp2ms
       12 not H3808 HTn | negator; qualifier negator; negator
       12 to/for H9005 HRd
       12 you H9031 HSp2ms
      *13 harden H0553 HVpi2ms | member of this collection
       14 heart H3824 HNcmsc | word of another collection; collections heart
       14 heart H0853 HTo | word of another collection; collections heart
       15 shut H7092 HVqi2ms | word of another collection; collections open
       15 your H9021 HSp2ms
       15 shut H3808 HTn | negator; qualifier negator; negator
       15 and H9002 HC | connective
       16 hand H3027G HNcbsc
       16 hand H0853 HTo
       17 against H9006 HR
       18 poor H0034 HAamsa | word of another collection; qualifier morph: adjective; collections rich
       18 [the] H9009 HTd
       18 your H9021 HSp2ms
       19 brother H0251I HNcmsc
       19 from H9006 HR
       19 your H9021 HSp2ms
- ledger_id: 2780
  item: pairing
  subject: pride
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Dan 5:20"]
  occurrences:
    - {"occurrence": 1381238, "reference": "Dan 5:20", "surface": "hardened", "strong": "H8631", "as": "member", "position": 4}
    - {"occurrence": 1381240, "reference": "Dan 5:20", "surface": "dealt proudly", "strong": "H2103", "as": "partner", "position": 5, "side": "after", "distance": 1}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Dan 5:20: But when his heart was lifted up and his spirit was hardened so that he dealt proudly, he was brought down from his kingly throne, and his glory was taken from him.
       0 but H1768 AC | connective
       0 and H9002 AC | connective
       0 like/as H9004 AR
       1 heart H3825 ANcbsc | word of another collection; collections heart
       2 lifted up H7313 AVqp3ms
       3 spirit H7308 ANcbsc
       3 and H9002 AC | connective
       3 his H9023 ASp3ms
      *4 hardened H8631 AVqp3fs | member of this collection
       4 his H9023 ASp3ms
       5 dealt proudly H2103 AVhcc | word of another collection; collections pride
       5 to/for H9005 AR
       6 brought down H5182 AVHp3ms
       7 from H4481 AR
       8 kingly H4437 ANcfsc | word of another collection; collections chief
       9 throne H3764 ANcbsc
       10 glory H3367 ANcbsd | word of another collection; collections majesty
       10 [the] H9010 ATa
       10 and H9002 AC | connective
       10 his H9023 ASp3ms
       11 taken H5709 AVhp3mp | word of another collection; collections snatch
       12 from H4481 AR
       13 him H9033 ASp3ms
- ledger_id: 2781
  item: pairing
  subject: rebel
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["2Ch 36:13"]
  occurrences:
    - {"occurrence": 1210134, "reference": "2Ch 36:13", "surface": "hardened", "strong": "H0553", "as": "member", "position": 9}
    - {"occurrence": 1210122, "reference": "2Ch 36:13", "surface": "rebelled", "strong": "H4775", "as": "partner", "position": 1, "side": "before", "distance": 8}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - 2Ch 36:13: He also rebelled against King Nebuchadnezzar, who had made him swear by God. He stiffened his neck and hardened his heart against turning to the Lord, the God of Israel.
       0 also H1571 HD | qualifier candidate; qualifier morph: adverb
       0 and H9002 HC | connective
       1 rebelled H4775 HVqp3ms | word of another collection; collections rebel
       2 king H4428G HNcmsa
       2 in/on/with H9003 HRd
       3 nebuchadnezzar H5019 HNpm | entity (human); party human
       4 who H0834A HTr | connective
       5 made him swear H7650 HVhp3ms
       6 god H0430G HNcmpa | entity (divine); party divine
       6 in/on/with H9003 HR
       6 him H9033 HSp3ms
       7 stiffened H7185 HVhw3ms
       8 neck H6203 HNcmsc
       8 neck H0853 HTo
      *9 hardened H0553 HVpw3ms | member of this collection
       9 his H9023 HSp3ms
       10 heart H3824 HNcmsc | word of another collection; collections heart
       10 heart H0853 HTo | word of another collection; collections heart
       11 turning H7725I HVqcc | word of another collection; collections turn
       11 from H9006 HR
       11 his H9023 HSp3ms
       12 to H0413 HR
       13 lord H3068G HNpt | entity (divine); party divine
       14 god H0430G HNcmpc | entity (divine); party divine
       15 israel H3478 HNpl
- ledger_id: 2782
  item: pairing
  subject: refresh
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["2Cor 3:14"]
  occurrences:
    - {"occurrence": 1486535, "reference": "2Cor 3:14", "surface": "hardened", "strong": "G4456", "as": "member", "position": 3}
    - {"occurrence": 1486542, "reference": "2Cor 3:14", "surface": "old", "strong": "G3820", "as": "partner", "position": 10, "side": "after", "distance": 7}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - 2Cor 3:14: But their minds were hardened. For to this day, when they read the old covenant, that same veil remains unlifted, because only through Christ is it taken away.
       0 but G0235 CONJ | connective
       1 their G0846 P-GPM
       2 minds G3540 N-NPN | word of another collection; collections heart
      *3 hardened G4456 V-API-3S | member of this collection
       4 for G1063 CONJ | connective
       5 to G0891 PREP
       6 this G4594 ADV | qualifier candidate; qualifier morph: adverb
       7 day G2250 N-GSF
       8 when G1909 PREP
       9 read G0320 N-DSF
       10 old G3820 A-GSF | word of another collection; qualifier morph: adjective; collections refresh
       11 covenant G1242 N-GSF
       12 same G0846 P-NSN
       13 veil G2571 N-NSN
       14 remains G3306 V-PAI-3S | word of another collection; collections mute
       15 unlifted G0343 V-PPP-NSN
       15 unlifted G3361 PRT-N | negator; qualifier negator; negator
       16 because G3754H CONJ | connective
       17 through G1722 PREP
       18 christ G5547 N-DSM-T | entity (divine); party divine
       19 away G2673 V-PPI-3S

## measured

- package_chars: 58177
- seconds: 0.03

## How to answer (each item through the Answer command; nothing is written by hand)

- row: the disposition of one row: observed (with its findings), or none with its reason where the row allows none. Fields: ledger_id (int), disposition (str), reason (text).
  Collection-Build.ps1 -Action Answer -Packet 15 -Item row -Set 'ledger_id=...','disposition=...','reason=...'
- finding: one finding of a row that is observed. Fields: kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 15 -Item finding -Parent <ledger_id> -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 15 -Item older -Parent <ledger_id> -Set 'observation=...','action=...','nature=...'
- data_flag: a data error seen in the row's occurrences (RG-16): what is wrong in the stored data, in words, naming its verse, with the occurrences it is seen on; not a reading of the word, so those occurrences are still read in the row (LR-02). Fields: obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 15 -Item data_flag -Parent <ledger_id> -Set 'obs_text=...','basis=...','grounds=...'

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 15
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 15
Then: Collection-Build.ps1 -Action RecordStructure -Packet 15

The answer form the items fill (for reference; it is assembled from the items):

```json
