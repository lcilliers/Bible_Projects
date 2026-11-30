# ReadStructure -- entice / putting to the test -- step 2.1 -- packet 34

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

2026-11-30T06:14:50Z

## batch

- rows: 14
- rows_left_after_this: 10

## senses

- sense: 24550
  text: Occasion of stumbling: skandalon rendered temptation, the thing that trips a person into sin, said to come into the world and to come through someone, in Mat 18:7 (plural and singular).
  verses: ["Matt.18.7"]
- sense: 24551
  text: The trial as a condition one comes into: the noun peirasmos as something a person is led into, enters, is overtaken by or falls into, in Mat 6:13, Luk 11:4, Mat 26:41, Mar 14:38, Luk 22:40, 22:46, 1Cor 10:13 and 1Ti 6:9.
  verses: ["Matt.6.13", "Luke.11.4", "Matt.26.41", "Mark.14.38", "Luke.22.40", "Luke.22.46", "1Cor.10.13", "1Tim.6.9"]
- sense: 24552
  text: Solicitation by an adversary: the tempting done by a named opposer, the devil, Satan or the tempter, as an act aimed at a person, in Mat 4:1, Mar 1:13, Luk 4:13, 1Th 3:5 and 1Cor 7:5.
  verses: ["Luke.4.13", "Matt.4.1", "Mark.1.13", "1Thess.3.5", "1Cor.7.5"]
- sense: 24553
  text: Being put to the trial with its source in question: tempted without a named adversary, its measure set by God in 1Cor 10:13, its agent denied to be God and named as one's own desire in Jam 1:13-14, and undergone by Jesus and others in Heb 2:18, 4:15 and Gal 6:1.
  verses: ["1Cor.10.13", "Gal.6.1", "Heb.4.15", "Heb.2.18", "Jas.1.13", "Jas.1.14"]

## rows

- ledger_id: 2865
  item: pairing
  subject: faint
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Mat 26:41", "Mar 14:38"]
  occurrences:
    - {"occurrence": 1415872, "reference": "Mat 26:41", "surface": "temptation", "strong": "G3986G", "as": "member", "position": 7}
    - {"occurrence": 1427195, "reference": "Mar 14:38", "surface": "temptation", "strong": "G3986G", "as": "member", "position": 6}
    - {"occurrence": 1415878, "reference": "Mat 26:41", "surface": "weak", "strong": "G0772G", "as": "partner", "position": 13, "side": "after", "distance": 6}
    - {"occurrence": 1427201, "reference": "Mar 14:38", "surface": "weak", "strong": "G0772G", "as": "partner", "position": 12, "side": "after", "distance": 6}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Mat 26:41: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
       0 watch G1127 V-PAM-2P | word of another collection; collections watch
       1 and G2532 CONJ | connective
       2 pray G4336 V-PNM-2P | word of another collection; collections supplication
       3 that G3363 CONJ | connective
       4 not G3363 CONJ | connective
       5 enter G1525 V-2AAS-2P
       6 into G1519 PREP
      *7 temptation G3986G N-ASM | member of this collection
       8 spirit G4151G N-NSN
       9 indeed G3303 PRT | connective
       10 willing G4289 A-NSN | word of another collection; qualifier morph: adjective; collections desire
       11 but G1161 CONJ | connective
       12 flesh G4561 N-NSF
       13 weak G0772G A-NSF | word of another collection; qualifier morph: adjective; collections faint
    - Mar 14:38: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
       0 watch G1127 V-PAM-2P | word of another collection; collections watch
       1 and G2532 CONJ | connective
       2 pray G4336 V-PNM-2P | word of another collection; collections supplication
       3 that G3363 CONJ | connective
       4 enter G1525 V-2AAS-2P
       5 into G1519 PREP
      *6 temptation G3986G N-ASM | member of this collection
       7 spirit G4151G N-NSN
       8 indeed G3303 PRT | connective
       9 willing G4289 A-NSN | word of another collection; qualifier morph: adjective; collections desire
       10 but G1161 CONJ | connective
       11 flesh G4561 N-NSF
       12 weak G0772G A-NSF | word of another collection; qualifier morph: adjective; collections faint
- ledger_id: 2866
  item: pairing
  subject: folly
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["1Ti 6:9"]
  occurrences:
    - {"occurrence": 1499207, "reference": "1Ti 6:9", "surface": "temptation", "strong": "G3986G", "as": "member", "position": 5}
    - {"occurrence": 1499212, "reference": "1Ti 6:9", "surface": "senseless", "strong": "G0453", "as": "partner", "position": 10, "side": "after", "distance": 5}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - 1Ti 6:9: But those who desire to be rich fall into temptation, into a snare, into many senseless and harmful desires that plunge people into ruin and destruction.
       0 but G1161 CONJ | connective
       1 desire G1014 V-PNP-NPM | word of another collection; collections desire
       2 rich G4147 V-PAN | word of another collection; collections rich
       3 fall G1706 V-PAI-3P
       4 into G1519 PREP
      *5 temptation G3986G N-ASM | member of this collection
       6 into G2532 CONJ | connective
       7 snare G3803 N-ASF
       8 into G2532 CONJ | connective
       9 many G4183 A-APF | qualifier candidate; qualifier morph: adjective
       10 senseless G0453 A-APF | word of another collection; qualifier morph: adjective; collections folly
       11 and G2532 CONJ | connective
       12 harmful G0983 A-APF | qualifier candidate; qualifier morph: adjective
       13 desires G1939 N-APF | word of another collection; collections desire
       14 that G3748 R-NPF
       15 plunge G1036 V-PAI-3P
       16 people G0444 N-APM | entity (human); party human
       17 into G1519 PREP
       18 ruin G3639 N-ASM | word of another collection; collections destruction
       19 and G2532 CONJ | connective
       20 destruction G0684 N-ASF | word of another collection; collections destruction
- ledger_id: 2867
  item: pairing
  subject: forgive
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Luk 11:4"]
  occurrences:
    - {"occurrence": 1441456, "reference": "Luk 11:4", "surface": "temptation", "strong": "G3986G", "as": "member", "position": 17}
    - {"occurrence": 1441440, "reference": "Luk 11:4", "surface": "forgive", "strong": "G0863H", "as": "partner", "position": 1, "side": "before", "distance": 16}
    - {"occurrence": 1441447, "reference": "Luk 11:4", "surface": "forgive", "strong": "G0863H", "as": "partner", "position": 8, "side": "before", "distance": 9}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Luk 11:4: and forgive us our sins, for we ourselves forgive everyone who is indebted to us. And lead us not into temptation.”
       0 and G2532 CONJ | connective
       1 forgive G0863H V-2AAM-2S | word of another collection; collections forgive
       2 us G2254 P-1DP
       3 our G2257 P-1GP
       4 sins G0266 N-APF | word of another collection; collections sin
       5 for G1063 CONJ | connective
       6 we G0846 P-NPM
       7 ourselves G2532 CONJ | connective
       8 forgive G0863H V-PAI-1P | word of another collection; collections forgive
       9 everyone G3956 A-DSM | qualifier candidate; qualifier morph: adjective
       10 indebted G3784 V-PAP-DSM
       11 us G2254 P-1DP
       12 and G2532 CONJ | connective
       13 lead G1533 V-2AAS-2S | word of another collection; collections govern
       14 us G2248 P-1AP
       15 not G3361 PRT-N | negator; qualifier negator; negator
       16 into G1519 PREP
      *17 temptation G3986G N-ASM | member of this collection
- ledger_id: 2868
  item: pairing
  subject: govern
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Mat 6:13", "Luk 11:4"]
  occurrences:
    - {"occurrence": 1410126, "reference": "Mat 6:13", "surface": "temptation", "strong": "G3986G", "as": "member", "position": 5}
    - {"occurrence": 1441456, "reference": "Luk 11:4", "surface": "temptation", "strong": "G3986G", "as": "member", "position": 17}
    - {"occurrence": 1410122, "reference": "Mat 6:13", "surface": "lead", "strong": "G1533", "as": "partner", "position": 1, "side": "before", "distance": 4}
    - {"occurrence": 1441452, "reference": "Luk 11:4", "surface": "lead", "strong": "G1533", "as": "partner", "position": 13, "side": "before", "distance": 4}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Mat 6:13: And lead us not into temptation, but deliver us from evil.
       0 and G2532 CONJ | connective
       1 lead G1533 V-2AAS-2S | word of another collection; collections govern
       2 us G2248 P-1AP
       3 not G3361 PRT-N | negator; qualifier negator; negator
       4 into G1519 PREP
      *5 temptation G3986G N-ASM | member of this collection
       6 but G0235 CONJ | connective
       7 deliver G4506 V-ADM-2S | word of another collection; collections save
       8 us G2248 P-1AP
       9 from G0575 PREP
       10 evil G4190 A-GSN | word of another collection; qualifier qualifier subgroup: Bad (a quality of something); morph: adjective; collections evildoer
    - Luk 11:4: and forgive us our sins, for we ourselves forgive everyone who is indebted to us. And lead us not into temptation.”
       0 and G2532 CONJ | connective
       1 forgive G0863H V-2AAM-2S | word of another collection; collections forgive
       2 us G2254 P-1DP
       3 our G2257 P-1GP
       4 sins G0266 N-APF | word of another collection; collections sin
       5 for G1063 CONJ | connective
       6 we G0846 P-NPM
       7 ourselves G2532 CONJ | connective
       8 forgive G0863H V-PAI-1P | word of another collection; collections forgive
       9 everyone G3956 A-DSM | qualifier candidate; qualifier morph: adjective
       10 indebted G3784 V-PAP-DSM
       11 us G2254 P-1DP
       12 and G2532 CONJ | connective
       13 lead G1533 V-2AAS-2S | word of another collection; collections govern
       14 us G2248 P-1AP
       15 not G3361 PRT-N | negator; qualifier negator; negator
       16 into G1519 PREP
      *17 temptation G3986G N-ASM | member of this collection
- ledger_id: 2869
  item: pairing
  subject: guard
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Heb 4:15"]
  occurrences:
    - {"occurrence": 1503442, "reference": "Heb 4:15", "surface": "tempted", "strong": "G3985G", "as": "member", "position": 12}
    - {"occurrence": 1503437, "reference": "Heb 4:15", "surface": "weaknesses", "strong": "G0769G", "as": "partner", "position": 7, "side": "before", "distance": 5}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Heb 4:15: For we do not have a high priest who is unable to sympathize with our weaknesses, but one who in every respect has been tempted as we are, yet without sin.
       0 for G1063 CONJ | connective
       1 not G3756 PRT-N | negator; qualifier negator; negator
       2 have G2192 V-PAI-1P
       3 high priest G0749 N-ASM
       4 unable G3361 PRT-N | negator; qualifier negator; negator
       4 unable G1410 V-PNP-ASM
       5 sympathize G4834 V-AAN | word of another collection; collections compassion
       6 our G2257 P-1GP
       7 weaknesses G0769G N-DPF | word of another collection; collections guard
       8 but G1161 CONJ | connective
       9 in G2596 PREP
       10 every G3956 A-APN | qualifier candidate; qualifier morph: adjective
       11 respect G2596 PREP | word of another collection; collections honor
      *12 tempted G3985G V-RPP-ASM | member of this collection
       13 as we are G3665 N-ASF
       14 without G5565 PREP
       15 sin G0266 N-GSF | word of another collection; collections sin
- ledger_id: 2870
  item: pairing
  subject: honor
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Heb 4:15"]
  occurrences:
    - {"occurrence": 1503442, "reference": "Heb 4:15", "surface": "tempted", "strong": "G3985G", "as": "member", "position": 12}
    - {"occurrence": 1503441, "reference": "Heb 4:15", "surface": "respect", "strong": "G2596", "as": "partner", "position": 11, "side": "before", "distance": 1}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Heb 4:15: For we do not have a high priest who is unable to sympathize with our weaknesses, but one who in every respect has been tempted as we are, yet without sin.
       0 for G1063 CONJ | connective
       1 not G3756 PRT-N | negator; qualifier negator; negator
       2 have G2192 V-PAI-1P
       3 high priest G0749 N-ASM
       4 unable G3361 PRT-N | negator; qualifier negator; negator
       4 unable G1410 V-PNP-ASM
       5 sympathize G4834 V-AAN | word of another collection; collections compassion
       6 our G2257 P-1GP
       7 weaknesses G0769G N-DPF | word of another collection; collections guard
       8 but G1161 CONJ | connective
       9 in G2596 PREP
       10 every G3956 A-APN | qualifier candidate; qualifier morph: adjective
       11 respect G2596 PREP | word of another collection; collections honor
      *12 tempted G3985G V-RPP-ASM | member of this collection
       13 as we are G3665 N-ASF
       14 without G5565 PREP
       15 sin G0266 N-GSF | word of another collection; collections sin
- ledger_id: 2871
  item: pairing
  subject: know
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["1Th 3:5"]
  occurrences:
    - {"occurrence": 1497464, "reference": "1Th 3:5", "surface": "tempted", "strong": "G3985G", "as": "member", "position": 12}
    - {"occurrence": 1497458, "reference": "1Th 3:5", "surface": "learn", "strong": "G1097", "as": "partner", "position": 7, "side": "before", "distance": 5}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - 1Th 3:5: For this reason, when I could bear it no longer, I sent to learn about your faith, for fear that somehow the tempter had tempted you and our labor would be in vain.
       0 this G3778 D-ASN
       1 reason G1223 PREP | word of another collection; collections thought
       2 i G2504 P-1NS
       3 bear G4722 V-PAP-NSM | word of another collection; collections endure
       4 longer G3371 ADV-N | qualifier candidate; qualifier morph: adverb
       5 sent G3992 V-AAI-1S
       6 to G1519 PREP
       7 learn G1097 V-2AAN | word of another collection; collections know
       8 your G5216 P-2GP
       9 faith G4102G N-ASF | word of another collection; collections believe
       10 somehow G3381 PRT | connective
       10 somehow G4458 PRT
       11 tempter G3985G V-AAI-3S
      *12 tempted G3985G V-PAP-NSM | member of this collection
       13 you G5209 P-2AP
       14 and G2532 None | connective
       15 our G2257 P-1GP
       16 labor G2873 N-NSM | word of another collection; collections labor
       17 be G1096 V-2ADS-3S
       18 in G1519 PREP
       19 vain G2756 A-ASN | word of another collection; qualifier morph: adjective; collections pride
- ledger_id: 2872
  item: pairing
  subject: labor
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["1Th 3:5"]
  occurrences:
    - {"occurrence": 1497464, "reference": "1Th 3:5", "surface": "tempted", "strong": "G3985G", "as": "member", "position": 12}
    - {"occurrence": 1497468, "reference": "1Th 3:5", "surface": "labor", "strong": "G2873", "as": "partner", "position": 16, "side": "after", "distance": 4}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - 1Th 3:5: For this reason, when I could bear it no longer, I sent to learn about your faith, for fear that somehow the tempter had tempted you and our labor would be in vain.
       0 this G3778 D-ASN
       1 reason G1223 PREP | word of another collection; collections thought
       2 i G2504 P-1NS
       3 bear G4722 V-PAP-NSM | word of another collection; collections endure
       4 longer G3371 ADV-N | qualifier candidate; qualifier morph: adverb
       5 sent G3992 V-AAI-1S
       6 to G1519 PREP
       7 learn G1097 V-2AAN | word of another collection; collections know
       8 your G5216 P-2GP
       9 faith G4102G N-ASF | word of another collection; collections believe
       10 somehow G3381 PRT | connective
       10 somehow G4458 PRT
       11 tempter G3985G V-AAI-3S
      *12 tempted G3985G V-PAP-NSM | member of this collection
       13 you G5209 P-2AP
       14 and G2532 None | connective
       15 our G2257 P-1GP
       16 labor G2873 N-NSM | word of another collection; collections labor
       17 be G1096 V-2ADS-3S
       18 in G1519 PREP
       19 vain G2756 A-ASN | word of another collection; qualifier morph: adjective; collections pride
- ledger_id: 2873
  item: pairing
  subject: loyalty
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["1Cor 10:13"]
  occurrences:
    - {"occurrence": 1482182, "reference": "1Cor 10:13", "surface": "temptation", "strong": "G3986G", "as": "member", "position": 1}
    - {"occurrence": 1482195, "reference": "1Cor 10:13", "surface": "tempted", "strong": "G3985G", "as": "member", "position": 12}
    - {"occurrence": 1482200, "reference": "1Cor 10:13", "surface": "temptation", "strong": "G3986G", "as": "member", "position": 17}
    - {"occurrence": 1482190, "reference": "1Cor 10:13", "surface": "faithful", "strong": "G4103", "as": "partner", "position": 7, "side": "before", "distance": 5}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - 1Cor 10:13: No temptation has overtaken you that is not common to man. God is faithful, and he will not let you be tempted beyond your ability, but with the temptation he will also provide the way of escape, that you may be able to endure it.
       0 no G3756 PRT-N | negator; qualifier negator; negator
      *1 temptation G3986G N-NSM | member of this collection
       2 overtaken G2983 V-2RAI-3S
       3 you G5209 P-2AP
       4 that G1487H COND
       4 that G3361 PRT-N | negator; qualifier negator; negator
       5 man G0442 A-NSM | entity (human); qualifier morph: adjective; party human
       6 god G1161 CONJ | connective
       6 god G2316 N-NSM-T | entity (divine); party divine
       7 faithful G4103 A-NSM | word of another collection; qualifier morph: adjective; collections loyalty
       8 he G3739 None
       9 not G3756 PRT-N | negator; qualifier negator; negator
       10 let G1439 V-FAI-3S
       11 you G5209 P-2AP
      *12 tempted G3985G V-APN | member of this collection
       13 beyond G5228 PREP
       14 ability G1410 V-PNI-2P | word of another collection; collections skill
       15 but G0235 CONJ | connective
       16 with G4862 PREP
      *17 temptation G3986G N-DSM | member of this collection
       18 also G2532 CONJ | connective
       19 provide G4160G V-FAI-3S | word of another collection; collections supply
       20 escape G1545 N-ASF | word of another collection; collections escape
       21 you G5209 P-2AP
       22 able G1410 V-PNN | word of another collection; collections skill
       23 endure G5297 V-2AAN | word of another collection; collections endure
- ledger_id: 2874
  item: pairing
  subject: pain
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Heb 2:18"]
  occurrences:
    - {"occurrence": 1504426, "reference": "Heb 2:18", "surface": "tempted", "strong": "G3985G", "as": "member", "position": 4}
    - {"occurrence": 1504429, "reference": "Heb 2:18", "surface": "tempted", "strong": "G3985G", "as": "member", "position": 7}
    - {"occurrence": 1504425, "reference": "Heb 2:18", "surface": "suffered", "strong": "G3958", "as": "partner", "position": 3, "side": "before", "distance": 1}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Heb 2:18: For because he himself has suffered when tempted, he is able to help those who are being tempted.
       0 for G1063 CONJ | connective
       1 because G1722 PREP
       1 because G3739 R-DSN
       2 himself G0846 P-NSM
       3 suffered G3958 V-2RAI-3S | word of another collection; collections pain
      *4 tempted G3985G V-APP-NSM | member of this collection
       5 able G1410 V-PNI-3S | word of another collection; collections skill
       6 help G0997 V-AAN | word of another collection; collections save
      *7 tempted G3985G V-PPP-DPM | member of this collection
- ledger_id: 2875
  item: pairing
  subject: pride
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["1Th 3:5"]
  occurrences:
    - {"occurrence": 1497464, "reference": "1Th 3:5", "surface": "tempted", "strong": "G3985G", "as": "member", "position": 12}
    - {"occurrence": 1497471, "reference": "1Th 3:5", "surface": "vain", "strong": "G2756", "as": "partner", "position": 19, "side": "after", "distance": 7}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - 1Th 3:5: For this reason, when I could bear it no longer, I sent to learn about your faith, for fear that somehow the tempter had tempted you and our labor would be in vain.
       0 this G3778 D-ASN
       1 reason G1223 PREP | word of another collection; collections thought
       2 i G2504 P-1NS
       3 bear G4722 V-PAP-NSM | word of another collection; collections endure
       4 longer G3371 ADV-N | qualifier candidate; qualifier morph: adverb
       5 sent G3992 V-AAI-1S
       6 to G1519 PREP
       7 learn G1097 V-2AAN | word of another collection; collections know
       8 your G5216 P-2GP
       9 faith G4102G N-ASF | word of another collection; collections believe
       10 somehow G3381 PRT | connective
       10 somehow G4458 PRT
       11 tempter G3985G V-AAI-3S
      *12 tempted G3985G V-PAP-NSM | member of this collection
       13 you G5209 P-2AP
       14 and G2532 None | connective
       15 our G2257 P-1GP
       16 labor G2873 N-NSM | word of another collection; collections labor
       17 be G1096 V-2ADS-3S
       18 in G1519 PREP
       19 vain G2756 A-ASN | word of another collection; qualifier morph: adjective; collections pride
- ledger_id: 2876
  item: pairing
  subject: refresh
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Gal 6:1"]
  occurrences:
    - {"occurrence": 1491567, "reference": "Gal 6:1", "surface": "tempted", "strong": "G3985G", "as": "member", "position": 20}
    - {"occurrence": 1491557, "reference": "Gal 6:1", "surface": "restore", "strong": "G2675", "as": "partner", "position": 10, "side": "before", "distance": 10}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Gal 6:1: Brothers, if anyone is caught in any transgression, you who are spiritual should restore him in a spirit of gentleness. Keep watch on yourself, lest you too be tempted.
       0 brothers G0080 N-VPM | entity (human); party human
       1 if G1437 COND | connective
       2 anyone G0444 N-NSM | entity (human); party human
       3 caught G4301 V-APS-3S | word of another collection; collections snatch
       4 in G1722 PREP
       5 any G5100 X-DSN
       6 transgression G3900 N-DSN | word of another collection; collections crime
       7 you G5210 P-2NP
       8 who G3588 None
       9 spiritual G4152 A-NPM | qualifier candidate; qualifier morph: adjective
       10 restore G2675 V-PAM-2P | word of another collection; collections refresh
       11 him G5108 D-ASM
       12 in G1722 PREP
       13 spirit G4151G N-DSN
       14 gentleness G4236 N-GSF | word of another collection; collections compassion
       15 watch G4648 V-PAP-NSM | word of another collection; collections watch
       16 yourself G4572 F-2ASM
       17 lest G3361 PRT-N | negator; qualifier negator; negator
       18 you G4771 None
       19 too G2532 CONJ | connective
      *20 tempted G3985G V-APS-2S | member of this collection
- ledger_id: 2877
  item: pairing
  subject: rich
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["1Ti 6:9"]
  occurrences:
    - {"occurrence": 1499207, "reference": "1Ti 6:9", "surface": "temptation", "strong": "G3986G", "as": "member", "position": 5}
    - {"occurrence": 1499204, "reference": "1Ti 6:9", "surface": "rich", "strong": "G4147", "as": "partner", "position": 2, "side": "before", "distance": 3}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - 1Ti 6:9: But those who desire to be rich fall into temptation, into a snare, into many senseless and harmful desires that plunge people into ruin and destruction.
       0 but G1161 CONJ | connective
       1 desire G1014 V-PNP-NPM | word of another collection; collections desire
       2 rich G4147 V-PAN | word of another collection; collections rich
       3 fall G1706 V-PAI-3P
       4 into G1519 PREP
      *5 temptation G3986G N-ASM | member of this collection
       6 into G2532 CONJ | connective
       7 snare G3803 N-ASF
       8 into G2532 CONJ | connective
       9 many G4183 A-APF | qualifier candidate; qualifier morph: adjective
       10 senseless G0453 A-APF | word of another collection; qualifier morph: adjective; collections folly
       11 and G2532 CONJ | connective
       12 harmful G0983 A-APF | qualifier candidate; qualifier morph: adjective
       13 desires G1939 N-APF | word of another collection; collections desire
       14 that G3748 R-NPF
       15 plunge G1036 V-PAI-3P
       16 people G0444 N-APM | entity (human); party human
       17 into G1519 PREP
       18 ruin G3639 N-ASM | word of another collection; collections destruction
       19 and G2532 CONJ | connective
       20 destruction G0684 N-ASF | word of another collection; collections destruction
- ledger_id: 2878
  item: pairing
  subject: save
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Mat 6:13", "Heb 2:18"]
  occurrences:
    - {"occurrence": 1410126, "reference": "Mat 6:13", "surface": "temptation", "strong": "G3986G", "as": "member", "position": 5}
    - {"occurrence": 1504426, "reference": "Heb 2:18", "surface": "tempted", "strong": "G3985G", "as": "member", "position": 4}
    - {"occurrence": 1504429, "reference": "Heb 2:18", "surface": "tempted", "strong": "G3985G", "as": "member", "position": 7}
    - {"occurrence": 1410128, "reference": "Mat 6:13", "surface": "deliver", "strong": "G4506", "as": "partner", "position": 7, "side": "after", "distance": 2}
    - {"occurrence": 1504428, "reference": "Heb 2:18", "surface": "help", "strong": "G0997", "as": "partner", "position": 6, "side": "before", "distance": 1}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Mat 6:13: And lead us not into temptation, but deliver us from evil.
       0 and G2532 CONJ | connective
       1 lead G1533 V-2AAS-2S | word of another collection; collections govern
       2 us G2248 P-1AP
       3 not G3361 PRT-N | negator; qualifier negator; negator
       4 into G1519 PREP
      *5 temptation G3986G N-ASM | member of this collection
       6 but G0235 CONJ | connective
       7 deliver G4506 V-ADM-2S | word of another collection; collections save
       8 us G2248 P-1AP
       9 from G0575 PREP
       10 evil G4190 A-GSN | word of another collection; qualifier qualifier subgroup: Bad (a quality of something); morph: adjective; collections evildoer
    - Heb 2:18: For because he himself has suffered when tempted, he is able to help those who are being tempted.
       0 for G1063 CONJ | connective
       1 because G1722 PREP
       1 because G3739 R-DSN
       2 himself G0846 P-NSM
       3 suffered G3958 V-2RAI-3S | word of another collection; collections pain
      *4 tempted G3985G V-APP-NSM | member of this collection
       5 able G1410 V-PNI-3S | word of another collection; collections skill
       6 help G0997 V-AAN | word of another collection; collections save
      *7 tempted G3985G V-PPP-DPM | member of this collection

## measured

- package_chars: 56497
- seconds: 0.02

## How to answer (each item through the Answer command; nothing is written by hand)

- row: the disposition of one row: observed (with its findings), or none with its reason where the row allows none. Fields: ledger_id (int), disposition (str), reason (text).
  Collection-Build.ps1 -Action Answer -Packet 34 -Item row -Set 'ledger_id=...','disposition=...','reason=...'
- finding: one finding of a row that is observed. Fields: kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 34 -Item finding -Parent <ledger_id> -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 34 -Item older -Parent <ledger_id> -Set 'observation=...','action=...','nature=...'
- data_flag: a data error seen in the row's occurrences (RG-16): what is wrong in the stored data, in words, naming its verse, with the occurrences it is seen on; not a reading of the word, so those occurrences are still read in the row (LR-02). Fields: obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 34 -Item data_flag -Parent <ledger_id> -Set 'obs_text=...','basis=...','grounds=...'

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 34
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 34
