# ReadStructure -- harden / hardening -- step 2.1 -- packet 12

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

2026-11-30T05:12:36Z

## batch

- rows: 11
- rows_left_after_this: 33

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

- ledger_id: 2754
  item: pairing
  subject: amazement
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Exo 7:3", "Exo 11:10"]
  occurrences:
    - {"occurrence": 1007384, "reference": "Exo 7:3", "surface": "harden", "strong": "H7185", "as": "member", "position": 1}
    - {"occurrence": 1017198, "reference": "Exo 11:10", "surface": "hardened", "strong": "H2388G", "as": "member", "position": 8}
    - {"occurrence": 1007392, "reference": "Exo 7:3", "surface": "wonders", "strong": "H4159", "as": "partner", "position": 6, "side": "after", "distance": 5}
    - {"occurrence": 1007394, "reference": "Exo 7:3", "surface": "wonders", "strong": "H0853", "as": "partner", "position": 6, "side": "after", "distance": 5}
    - {"occurrence": 1017190, "reference": "Exo 11:10", "surface": "wonders", "strong": "H4159", "as": "partner", "position": 4, "side": "before", "distance": 4}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Exo 7:3: But I will harden Pharaoh’s heart, and though I multiply my signs and wonders in the land of Egypt,
       0 i H0589 HPp1bs
      *1 harden H7185 HVhi1cs | member of this collection
       1 and H9002 HC
       2 pharaoh’s H6547J HNtmsa | entity (human); party human
       3 heart H3820A HNcmsc | word of another collection; collections heart
       3 heart H0853 HTo | word of another collection; collections heart
       4 multiply H7235A HVhq1cs
       5 signs H0226G HNcfpc
       5 signs H0853 HTo
       6 wonders H4159 HNcmpc | word of another collection; collections amazement
       6 my H9020 HSp1bs
       6 wonders H0853 HTo | word of another collection; collections amazement
       6 and H9002 HC | connective
       7 land H0776G HNcfsc
       7 in/on/with H9003 HR
       7 my H9020 HSp1bs
       8 egypt H4714G HNpl
    - Exo 11:10: Moses and Aaron did all these wonders before Pharaoh, and the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go out of his land.
       0 moses H4872 HNpm | entity (human); party human
       0 and H9002 HC | connective
       1 aaron H0175 HNpm | entity (human); party human
       1 and H9002 HC | connective
       2 did H6213A HVqp3cp
       3 all H3605 HNcmsc
       3 all H0853 HTo
       4 wonders H4159 HNcmpa | word of another collection; collections amazement
       4 [the] H9009 HTd
       5 before H6440G HNcmpc
       5 to/for H9005 HR
       5 before H0428 HTm
       5 [the] H9009 HTd
       6 pharaoh H6547J HNtmsa | entity (human); party human
       7 lord H3068G HNpt | entity (divine); party divine
      *8 hardened H2388G HVpw3ms | member of this collection
       9 pharaoh’s H6547J HNtmsa | entity (human); party human
       10 heart H3820A HNcmsc | word of another collection; collections heart
       10 heart H0853 HTo | word of another collection; collections heart
       11 not H3808 HTn | negator; qualifier negator; negator
       11 and H9002 HC | connective
       12 people H1121G HNcmpc
       12 people H0853 HTo
       13 israel H3478 HNpl
       14 out H7971H HVpp3ms
       15 his H9023 HSp3ms
       16 land H0776G HNcfsc
       16 from H9006 HR
- ledger_id: 2755
  item: pairing
  subject: astray
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Isa 63:17"]
  occurrences:
    - {"occurrence": 1297920, "reference": "Isa 63:17", "surface": "harden", "strong": "H7188", "as": "member", "position": 5}
    - {"occurrence": 1297917, "reference": "Isa 63:17", "surface": "wander", "strong": "H8582", "as": "partner", "position": 2, "side": "before", "distance": 3}
  older:
    - {"observation": 16837, "stage": "prior-capture", "kind": "statement", "nature": null, "text": "Jeremiah's sequence — context read, Jer 20:7–14: \"you have deceived me\" (7); \"there is in my heart as it were a burning fire shut up in my bones … I cannot [hold it in]\" (9); \"my close friends, watching for my fall … 'take our revenge on him'\" (10); → \"let me see your vengeance … to you have I committed my cause\" (12); → \"Sing to the Lord; praise the Lord! For he has delivered the life of the needy\" (13); → \"Cursed be the day on which I was born!\" (14); Jer 11:18–21 has the same prayer, and names \"the men of Anathoth, who seek your life\" (21).; [Claude reading]; Vengeance changes value with the heart that holds it. In the Philistines' soul it is malice. In God's heart it stands in one line with redemption (Isa 63:4). To the anxious heart it is rescue (Isa 35:4).; The prophet's heart does not take vengeance; it hands vengeance over. The friends want \"our revenge\" (20:10). Jeremiah asks to *see* God's (20:12). The handing over (\"to you have I committed my cause\") is what makes the praise of 20:13 possible. Two verses later the heart falls to cursing its birth (20:14). The inner seat swings from fire, to entrusting, to praise, to despair in five verses (cf. the despairing soul, Batch G §6).; What follows the divine heart's vengeance is complaint (Isa 63:15–17): the people ask where God's compassion has gone and why he makes them wander (§4.2).", "verses": ["Jer.11.21", "Isa.63.4", "Isa.35.4", "Isa.63.15", "Isa.63.17"]}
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
- ledger_id: 2756
  item: pairing
  subject: blind
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Joh 12:40"]
  occurrences:
    - {"occurrence": 1455577, "reference": "Joh 12:40", "surface": "hardened", "strong": "G4456", "as": "member", "position": 4}
    - {"occurrence": 1455573, "reference": "Joh 12:40", "surface": "blinded", "strong": "G5186", "as": "partner", "position": 0, "side": "before", "distance": 4}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Joh 12:40: “He has blinded their eyes and hardened their heart, lest they see with their eyes, and understand with their heart, and turn, and I would heal them.”
       0 blinded G5186 V-RAI-3S | word of another collection; collections blind
       1 their G0846 P-GPM
       2 eyes G3788 N-APM
       3 and G2532 CONJ | connective
      *4 hardened G4456 V-AAI-3S | member of this collection
       5 their G0846 P-GPM
       6 heart G2588 N-ASF | word of another collection; collections heart
       7 lest G3363 CONJ | connective
       8 see G1492H V-2AAS-3P
       9 eyes G3788 N-DPM
       10 and G2532 CONJ | connective
       11 understand G3539 V-AAS-3P | word of another collection; collections wise
       12 heart G2588 N-DSF | word of another collection; collections heart
       13 and G2532 CONJ | connective
       14 turn G1994 V-2APS-3P | word of another collection; collections turn
       15 and G2532 CONJ | connective
       16 heal G2390 V-FDI-1S | word of another collection; collections save
       17 them G0846 P-APM
- ledger_id: 2757
  item: pairing
  subject: call
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Heb 3:13"]
  occurrences:
    - {"occurrence": 1502795, "reference": "Heb 3:13", "surface": "hardened", "strong": "G4645", "as": "member", "position": 13}
    - {"occurrence": 1502789, "reference": "Heb 3:13", "surface": "called", "strong": "G2564G", "as": "partner", "position": 7, "side": "before", "distance": 6}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Heb 3:13: But exhort one another every day, as long as it is called “ today,” that none of you may be hardened by the deceitfulness of sin.
       0 but G0235 CONJ | connective
       1 exhort G3870 V-PAM-2P | word of another collection; collections exhort
       2 one another G1438 F-2APM
       3 every G2596 PREP
       3 every G1538 A-ASF | qualifier candidate; qualifier morph: adjective
       4 day G2250 N-ASF
       5 as G0891 PREP
       6 it G3739 R-GSM
       7 called G2564G V-PPI-3S | word of another collection; collections call
       8 today G4594 ADV | qualifier candidate; qualifier morph: adverb
       9 that G3363 CONJ | connective
       10 none G5100 X-NSM
       11 of G1537 PREP
       12 you G5216 P-2GP
      *13 hardened G4645 V-APS-3S | member of this collection
       14 deceitfulness G0539 N-DSF | word of another collection; collections deceive
       15 sin G0266 N-GSF | word of another collection; collections sin
- ledger_id: 2758
  item: pairing
  subject: chief
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Dan 5:20"]
  occurrences:
    - {"occurrence": 1381238, "reference": "Dan 5:20", "surface": "hardened", "strong": "H8631", "as": "member", "position": 4}
    - {"occurrence": 1381244, "reference": "Dan 5:20", "surface": "kingly", "strong": "H4437", "as": "partner", "position": 8, "side": "after", "distance": 4}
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
- ledger_id: 2759
  item: pairing
  subject: combat
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Jos 11:20"]
  occurrences:
    - {"occurrence": 1094524, "reference": "Jos 11:20", "surface": "harden", "strong": "H2388G", "as": "member", "position": 3}
    - {"occurrence": 1094525, "reference": "Jos 11:20", "surface": "harden", "strong": "H1961", "as": "member", "position": 3}
    - {"occurrence": 1094533, "reference": "Jos 11:20", "surface": "battle", "strong": "H4421", "as": "partner", "position": 7, "side": "after", "distance": 4}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Jos 11:20: For it was the Lord’s doing to harden their hearts that they should come against Israel in battle, in order that they should be devoted to destruction and should receive no mercy but be destroyed, just as the Lord commanded Moses.
       0 for H9006 HR
       1 lord’s H3068G HNpt | entity (divine); party divine
       1 lord’s H3588A HTc | connective
       1 lord’s H0854 HTo
       2 to H9005 HR
      *3 harden H2388G HVpcc | member of this collection
      *3 harden H1961 HVqp3fs | member of this collection
       4 hearts H3820A HNcmsc | word of another collection; collections heart
       4 hearts H0853 HTo | word of another collection; collections heart
       5 against H7122H HVqcc
       5 to/for H9005 HR
       5 their H9028 HSp3mp
       6 israel H3478 HNpl
       6 israel H0854 HR
       7 battle H4421 HNcfsa | word of another collection; collections combat
       7 [the] H9009 HTd
       8 devoted to destruction H2763A HVhcc | word of another collection; collections destruction
       8 devoted to destruction H4616 HTc | word of another collection; collections destruction
       9 no H1115 HNcbsa
       10 mercy H8467 HNcfsa | word of another collection; collections forgive
       10 them H9038 HSp3mp
       10 to/for H9005 HR
       10 mercy H1961 HVqcc | word of another collection; collections forgive
       10 to/for H9005 HRd
       10 them H9038 HSp3mp
       11 destroyed H8045 HVhcc | word of another collection; collections destruction
       11 destroyed H3588A HTc | word of another collection; collections destruction
       11 destroyed H4616 HTc | word of another collection; collections destruction
       12 lord H3068G HNpt | entity (divine); party divine
       13 commanded H6680 HVpp3ms | word of another collection; collections command
       13 them H9038 HSp3mp
       13 commanded H0834A HTr | word of another collection; collections command
       13 like/as H9004 HR
       14 moses H4872 HNpm | entity (human); party human
       14 moses H0853 HTo
- ledger_id: 2760
  item: pairing
  subject: command
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Jos 11:20"]
  occurrences:
    - {"occurrence": 1094524, "reference": "Jos 11:20", "surface": "harden", "strong": "H2388G", "as": "member", "position": 3}
    - {"occurrence": 1094525, "reference": "Jos 11:20", "surface": "harden", "strong": "H1961", "as": "member", "position": 3}
    - {"occurrence": 1094548, "reference": "Jos 11:20", "surface": "commanded", "strong": "H6680", "as": "partner", "position": 13, "side": "after", "distance": 10}
    - {"occurrence": 1094550, "reference": "Jos 11:20", "surface": "commanded", "strong": "H0834A", "as": "partner", "position": 13, "side": "after", "distance": 10}
  older: []
  wordnet_control: {"pairs": 2, "types": {"synonym": 2}, "examples": [{"surface": "hardened", "partner_surface": "set", "type": "synonym", "weight": 1}, {"surface": "hardening", "partner_surface": "set", "type": "synonym", "weight": 1}]}
  the verses, with their stored structure:
    - Jos 11:20: For it was the Lord’s doing to harden their hearts that they should come against Israel in battle, in order that they should be devoted to destruction and should receive no mercy but be destroyed, just as the Lord commanded Moses.
       0 for H9006 HR
       1 lord’s H3068G HNpt | entity (divine); party divine
       1 lord’s H3588A HTc | connective
       1 lord’s H0854 HTo
       2 to H9005 HR
      *3 harden H2388G HVpcc | member of this collection
      *3 harden H1961 HVqp3fs | member of this collection
       4 hearts H3820A HNcmsc | word of another collection; collections heart
       4 hearts H0853 HTo | word of another collection; collections heart
       5 against H7122H HVqcc
       5 to/for H9005 HR
       5 their H9028 HSp3mp
       6 israel H3478 HNpl
       6 israel H0854 HR
       7 battle H4421 HNcfsa | word of another collection; collections combat
       7 [the] H9009 HTd
       8 devoted to destruction H2763A HVhcc | word of another collection; collections destruction
       8 devoted to destruction H4616 HTc | word of another collection; collections destruction
       9 no H1115 HNcbsa
       10 mercy H8467 HNcfsa | word of another collection; collections forgive
       10 them H9038 HSp3mp
       10 to/for H9005 HR
       10 mercy H1961 HVqcc | word of another collection; collections forgive
       10 to/for H9005 HRd
       10 them H9038 HSp3mp
       11 destroyed H8045 HVhcc | word of another collection; collections destruction
       11 destroyed H3588A HTc | word of another collection; collections destruction
       11 destroyed H4616 HTc | word of another collection; collections destruction
       12 lord H3068G HNpt | entity (divine); party divine
       13 commanded H6680 HVpp3ms | word of another collection; collections command
       13 them H9038 HSp3mp
       13 commanded H0834A HTr | word of another collection; collections command
       13 like/as H9004 HR
       14 moses H4872 HNpm | entity (human); party human
       14 moses H0853 HTo
- ledger_id: 2761
  item: pairing
  subject: deceive
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Heb 3:13"]
  occurrences:
    - {"occurrence": 1502795, "reference": "Heb 3:13", "surface": "hardened", "strong": "G4645", "as": "member", "position": 13}
    - {"occurrence": 1502796, "reference": "Heb 3:13", "surface": "deceitfulness", "strong": "G0539", "as": "partner", "position": 14, "side": "after", "distance": 1}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Heb 3:13: But exhort one another every day, as long as it is called “ today,” that none of you may be hardened by the deceitfulness of sin.
       0 but G0235 CONJ | connective
       1 exhort G3870 V-PAM-2P | word of another collection; collections exhort
       2 one another G1438 F-2APM
       3 every G2596 PREP
       3 every G1538 A-ASF | qualifier candidate; qualifier morph: adjective
       4 day G2250 N-ASF
       5 as G0891 PREP
       6 it G3739 R-GSM
       7 called G2564G V-PPI-3S | word of another collection; collections call
       8 today G4594 ADV | qualifier candidate; qualifier morph: adverb
       9 that G3363 CONJ | connective
       10 none G5100 X-NSM
       11 of G1537 PREP
       12 you G5216 P-2GP
      *13 hardened G4645 V-APS-3S | member of this collection
       14 deceitfulness G0539 N-DSF | word of another collection; collections deceive
       15 sin G0266 N-GSF | word of another collection; collections sin
- ledger_id: 2762
  item: pairing
  subject: depart
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["1Sa 6:6"]
  occurrences:
    - {"occurrence": 1128427, "reference": "1Sa 6:6", "surface": "harden", "strong": "H3513H", "as": "member", "position": 1}
    - {"occurrence": 1128433, "reference": "1Sa 6:6", "surface": "hardened", "strong": "H3513H", "as": "member", "position": 5}
    - {"occurrence": 1128435, "reference": "1Sa 6:6", "surface": "hardened", "strong": "H0834A", "as": "member", "position": 5}
    - {"occurrence": 1128448, "reference": "1Sa 6:6", "surface": "departed", "strong": "H1980G", "as": "partner", "position": 9, "side": "after", "distance": 4}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - 1Sa 6:6: Why should you harden your hearts as the Egyptians and Pharaoh hardened their hearts? After he had dealt severely with them, did they not send the people away, and they departed?
       0 why H4100 HPi
       0 and H9002 HC | connective
       0 to/for H9005 HR
      *1 harden H3513H HVpi2mp | member of this collection
       2 hearts H3824 HNcmsc | word of another collection; collections heart
       2 hearts H0853 HTo | word of another collection; collections heart
       3 egyptians H4713 HNpl
       4 pharaoh H6547J HNtmsa | entity (human); party human
       4 and H9002 HC | connective
      *5 hardened H3513H HVpp3cp | member of this collection
       5 your H9026 HSp2mp
      *5 hardened H0834A HTr | member of this collection
       5 like/as H9004 HR
       6 hearts H3820A HNcmsc | word of another collection; collections heart
       6 hearts H0853 HTo | word of another collection; collections heart
       7 dealt H5953A HVtp3ms
       7 their H9028 HSp3mp
       7 dealt H3808 HTn | negator; qualifier negator; negator
       7 [¿] H9008 HTi
       7 dealt H0834A HTr | connective
       7 like/as H9004 HR
       8 send H7971G HVpw3mp
       8 in/on/with H9003 HRd
       8 them H9038 HSp3mp
       9 departed H1980G HVqw3mp | word of another collection; collections depart
       9 them H9038 HSp3mp
- ledger_id: 2763
  item: pairing
  subject: desire
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Rom 9:18", "Rom 11:25"]
  occurrences:
    - {"occurrence": 1477454, "reference": "Rom 9:18", "surface": "hardens", "strong": "G4645", "as": "member", "position": 6}
    - {"occurrence": 1478367, "reference": "Rom 11:25", "surface": "hardening", "strong": "G4457", "as": "member", "position": 12}
    - {"occurrence": 1477452, "reference": "Rom 9:18", "surface": "wills", "strong": "G2309", "as": "partner", "position": 4, "side": "before", "distance": 2}
    - {"occurrence": 1477456, "reference": "Rom 9:18", "surface": "wills", "strong": "G2309", "as": "partner", "position": 8, "side": "after", "distance": 2}
    - {"occurrence": 1478360, "reference": "Rom 11:25", "surface": "want", "strong": "G2309", "as": "partner", "position": 6, "side": "before", "distance": 6}
  older: []
  wordnet_control: {"pairs": 1, "types": {"antonym": 1}, "examples": [{"surface": "hardened", "partner_surface": "soft", "type": "antonym", "weight": 2}]}
  the verses, with their stored structure:
    - Rom 9:18: So then he has mercy on whomever he wills, and he hardens whomever he wills.
       0 so G0686 CONJ | connective
       1 then G3767 CONJ | connective
       2 mercy G1653 V-PAI-3S | word of another collection; collections forgive
       3 whomever G3739 R-ASM
       4 wills G2309 V-PAI-3S | word of another collection; collections desire
       5 and G1161 CONJ | connective
      *6 hardens G4645 V-PAI-3S | member of this collection
       7 whomever G3739 R-ASM
       8 wills G2309 V-PAI-3S | word of another collection; collections desire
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
- ledger_id: 2764
  item: pairing
  subject: destruction
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Jos 11:20"]
  occurrences:
    - {"occurrence": 1094524, "reference": "Jos 11:20", "surface": "harden", "strong": "H2388G", "as": "member", "position": 3}
    - {"occurrence": 1094525, "reference": "Jos 11:20", "surface": "harden", "strong": "H1961", "as": "member", "position": 3}
    - {"occurrence": 1094535, "reference": "Jos 11:20", "surface": "devoted to destruction", "strong": "H2763A", "as": "partner", "position": 8, "side": "after", "distance": 5}
    - {"occurrence": 1094536, "reference": "Jos 11:20", "surface": "devoted to destruction", "strong": "H4616", "as": "partner", "position": 8, "side": "after", "distance": 5}
    - {"occurrence": 1094544, "reference": "Jos 11:20", "surface": "destroyed", "strong": "H8045", "as": "partner", "position": 11, "side": "after", "distance": 8}
    - {"occurrence": 1094545, "reference": "Jos 11:20", "surface": "destroyed", "strong": "H3588A", "as": "partner", "position": 11, "side": "after", "distance": 8}
    - {"occurrence": 1094546, "reference": "Jos 11:20", "surface": "destroyed", "strong": "H4616", "as": "partner", "position": 11, "side": "after", "distance": 8}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Jos 11:20: For it was the Lord’s doing to harden their hearts that they should come against Israel in battle, in order that they should be devoted to destruction and should receive no mercy but be destroyed, just as the Lord commanded Moses.
       0 for H9006 HR
       1 lord’s H3068G HNpt | entity (divine); party divine
       1 lord’s H3588A HTc | connective
       1 lord’s H0854 HTo
       2 to H9005 HR
      *3 harden H2388G HVpcc | member of this collection
      *3 harden H1961 HVqp3fs | member of this collection
       4 hearts H3820A HNcmsc | word of another collection; collections heart
       4 hearts H0853 HTo | word of another collection; collections heart
       5 against H7122H HVqcc
       5 to/for H9005 HR
       5 their H9028 HSp3mp
       6 israel H3478 HNpl
       6 israel H0854 HR
       7 battle H4421 HNcfsa | word of another collection; collections combat
       7 [the] H9009 HTd
       8 devoted to destruction H2763A HVhcc | word of another collection; collections destruction
       8 devoted to destruction H4616 HTc | word of another collection; collections destruction
       9 no H1115 HNcbsa
       10 mercy H8467 HNcfsa | word of another collection; collections forgive
       10 them H9038 HSp3mp
       10 to/for H9005 HR
       10 mercy H1961 HVqcc | word of another collection; collections forgive
       10 to/for H9005 HRd
       10 them H9038 HSp3mp
       11 destroyed H8045 HVhcc | word of another collection; collections destruction
       11 destroyed H3588A HTc | word of another collection; collections destruction
       11 destroyed H4616 HTc | word of another collection; collections destruction
       12 lord H3068G HNpt | entity (divine); party divine
       13 commanded H6680 HVpp3ms | word of another collection; collections command
       13 them H9038 HSp3mp
       13 commanded H0834A HTr | word of another collection; collections command
       13 like/as H9004 HR
       14 moses H4872 HNpm | entity (human); party human
       14 moses H0853 HTo

## measured

- package_chars: 56871
- seconds: 0.02

## How to answer (each item through the Answer command; nothing is written by hand)

- row: the disposition of one row: observed (with its findings), or none with its reason where the row allows none. Fields: ledger_id (int), disposition (str), reason (text).
  Collection-Build.ps1 -Action Answer -Packet 12 -Item row -Set 'ledger_id=...','disposition=...','reason=...'
- finding: one finding of a row that is observed. Fields: kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 12 -Item finding -Parent <ledger_id> -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 12 -Item older -Parent <ledger_id> -Set 'observation=...','action=...','nature=...'
- data_flag: a data error seen in the row's occurrences (RG-16): what is wrong in the stored data, in words, naming its verse, with the occurrences it is seen on; not a reading of the word, so those occurrences are still read in the row (LR-02). Fields: obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 12 -Item data_flag -Parent <ledger_id> -Set 'obs_text=...','basis=...','grounds=...'

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 12
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 12
Then: Collection-Build.ps1 -Action RecordStructure -Packet 12

The answer form the items fill (for reference; it is assembled from the items):

```json
