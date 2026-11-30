# ReadStructure -- harden / hardening -- step 2.1 -- packet 6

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

double-meaning

## made

2026-11-30T05:04:04Z

## batch

- rows: 1
- rows_left_after_this: 49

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

- ledger_id: 2801
  item: double-meaning
  subject: harden
  asks: Does this surface carry a different Strong's code or sense in different verses (the faces of the word)? State the codes and the verses.
  none_allowed: true
  verses: ["Exo 4:21", "Exo 7:3", "Exo 14:4", "Exo 14:17", "Deu 15:7", "Jos 11:20", "1Sa 6:6", "Psa 95:8", "Isa 63:17", "Heb 3:8", "Heb 3:15", "Heb 4:7"]
  occurrences:
    - {"occurrence": 1010079, "reference": "Exo 4:21", "surface": "harden", "strong": "H2388G", "as": "member", "position": 18}
    - {"occurrence": 1007384, "reference": "Exo 7:3", "surface": "harden", "strong": "H7185", "as": "member", "position": 1}
    - {"occurrence": 1007221, "reference": "Exo 14:4", "surface": "harden", "strong": "H2388G", "as": "member", "position": 0}
    - {"occurrence": 1007244, "reference": "Exo 14:17", "surface": "harden", "strong": "H2388G", "as": "member", "position": 1}
    - {"occurrence": 1007245, "reference": "Exo 14:17", "surface": "harden", "strong": "H0589", "as": "member", "position": 1}
    - {"occurrence": 1007247, "reference": "Exo 14:17", "surface": "harden", "strong": "H2005", "as": "member", "position": 1}
    - {"occurrence": 1078684, "reference": "Deu 15:7", "surface": "harden", "strong": "H0553", "as": "member", "position": 13}
    - {"occurrence": 1094524, "reference": "Jos 11:20", "surface": "harden", "strong": "H2388G", "as": "member", "position": 3}
    - {"occurrence": 1094525, "reference": "Jos 11:20", "surface": "harden", "strong": "H1961", "as": "member", "position": 3}
    - {"occurrence": 1128427, "reference": "1Sa 6:6", "surface": "harden", "strong": "H3513H", "as": "member", "position": 1}
    - {"occurrence": 1267398, "reference": "Psa 95:8", "surface": "harden", "strong": "H7185", "as": "member", "position": 1}
    - {"occurrence": 1297920, "reference": "Isa 63:17", "surface": "harden", "strong": "H7188", "as": "member", "position": 5}
    - {"occurrence": 1505519, "reference": "Heb 3:8", "surface": "harden", "strong": "G4645", "as": "member", "position": 1}
    - {"occurrence": 1502277, "reference": "Heb 3:15", "surface": "harden", "strong": "G4645", "as": "member", "position": 8}
    - {"occurrence": 1502301, "reference": "Heb 4:7", "surface": "harden", "strong": "G4645", "as": "member", "position": 18}
  older:
    - {"observation": 15932, "stage": "prior-capture", "kind": "statement", "nature": null, "text": "Wonders set against a hardened heart: \"I will harden Pharaoh's heart, and though I multiply my signs and wonders\" (Exo 7:3; 4:21; 11:10).", "verses": ["Exod.7.3", "Exod.4.21", "Exod.11.10", "Exod.10.1"]}
    - {"observation": 17277, "stage": "prior-capture", "kind": "statement", "nature": null, "text": "3.6 Cause and effect between inner seat, body and senses: *Appetite (soul) and heart:* \"They tested God in their heart by demanding the food they craved\" (Psa 78:18); the fool's heart \"busy with iniquity … to leave the craving of the hungry unsatisfied\" (Isa 32:6); \"you crave meat\" (Deu 12:20).; *Heart → mouth, hands, feet, deeds:* §2.1h. Also: \"clean hands and a pure heart\" (Psa 24:4); \"Let us lift up our hearts and hands to God\" (Lam 3:41); \"a heart that devises wicked plans, feet that make haste to run to evil\" (Pro 6:18); \"The heart of man plans his way, but the Lord establishes his steps\" (Pro 16:9); \"The law of his God is in his heart; his steps do not slip\" (Psa 37:31); *Heart ↔ ears / hearing* — link to the brief's hearing question: \"hear with their ears, and understand with their hearts\" (Isa 6:10; Mat 13:15; Act 28:27); \"making your ear attentive to wisdom and inclining your heart to understanding\" (Pro 2:2); \"Incline your ear … apply your heart\" (Pro 22:17; 23:12); \"receive in your heart, and hear with your ears\" (Eze 3:10); \"hear with your ears … set your heart upon all that I shall show you\" (Eze 40:4); \"uncircumcised in heart and ears\" (Act 7:51); \"The Lord opened her heart to pay attention\" (Act 16:14); \"They made their hearts diamond-hard lest they should hear the law\" (Zec 7:12); \"Incline your ear, and come to me; hear, that your soul may live\" (Isa 55:3) — soul + hearing; \"Today, if you hear his voice, do not harden your hearts\" (Heb 3:7–8, 15; 4:7; Psa 95:8); [Claude reading] Hearing and heart are joined repeatedly: the ear receives, the heart understands or refuses. Hardness of heart and failure to hear go together.", "verses": ["Ps.78.18", "Isa.32.6", "Deut.12.20", "Ps.24.4", "Lam.3.41", "Prov.6.18", "Prov.16.9", "Ps.37.31", "Isa.6.10", "Matt.13.15", "Acts.28.27", "Prov.2.2", "Prov.22.17", "Prov.23.12", "Ezek.3.10", "Ezek.40.4", "Acts.7.51", "Acts.16.14", "Zech.7.12", "Isa.55.3", "Heb.3.8", "Heb.3.15", "Heb.4.7", "Ps.95.8"]}
  the verses, with their stored structure:
    - Exo 4:21: And the Lord said to Moses, “ When you go back to Egypt, see that you do before Pharaoh all the miracles that I have put in your power. But I will harden his heart, so that he will not let the people go.
       0 lord H3068G HNpt | entity (divine); party divine
       1 said H0559 HVqw3ms
       2 to H0413 HR
       3 moses H4872 HNpm | entity (human); party human
       4 when H9003 HR
       5 go H1980G HVqcc
       6 back H7725G HVqcc
       6 to/for H9005 HR
       6 you H9041 HSp2ms
       7 egypt H4714G HNpl
       8 see H7200G HVqv2ms
       8 [to] H9011 HSd
       9 do H6213A HVqq2ms | word of another collection; collections serve
       9 your H9021 HSp2ms
       10 before H6440G HNcmpc
       10 to/for H9005 HR
       10 them H9038 HSp3mp
       11 pharaoh H6547J HNtmsa | entity (human); party human
       12 all H3605 HNcmsc
       13 miracles H4159 HNcmpa
       13 [the] H9009 HTd
       14 that H0834A HTr | connective
       15 put H7760H HVqp1cs
       16 power H3027H HNcbsc
       16 in/on/with H9003 HR
       17 i H0589 HPp1bs
      *18 harden H2388G HVpi1cs | member of this collection
       18 and H9002 HC
       19 heart H3820A HNcmsc | word of another collection; collections heart
       19 heart H0853 HTo | word of another collection; collections heart
       20 people H5971A HNcmsa
       20 [the] H9009 HTd
       20 people H0853 HTo
       21 go H7971H HVpi3ms
       21 his H9023 HSp3ms
       21 go H3808 HTn | negator; qualifier negator; negator
       21 and H9002 HC | connective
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
    - Exo 14:17: And I will harden the hearts of the Egyptians so that they shall go in after them, and I will get glory over Pharaoh and all his host, his chariots, and his horsemen.
       0 i H9040 HSp1bs
      *1 harden H2388G HVprmsa | member of this collection
      *1 harden H0589 HPp1bs | member of this collection
       1 and H9002 HC
      *1 harden H2005 HTj | member of this collection
       2 hearts H3820A HNcmsc | word of another collection; collections heart
       2 hearts H0853 HTo | word of another collection; collections heart
       3 egyptians H4713 HNpl
       4 go in H0935G HVqu3mp
       5 after H0310A HAcmpc | qualifier candidate; qualifier morph: adjective
       6 get glory H3513G HVNc1cs
       6 them H9038 HSp3mp
       7 pharaoh H6547J HNtmsa | entity (human); party human
       7 in/on/with H9003 HR
       8 all H3605 HNcmsc
       8 and H9002 HC | connective
       8 in/on/with H9003 HR
       9 host H2428A HNcmsc
       10 chariots H7393G HNcmsc
       10 in/on/with H9003 HR
       10 his H9023 HSp3ms
       11 his H9023 HSp3ms
       12 horsemen H6571B HNcmpc
       12 in/on/with H9003 HR
       12 and H9002 HC | connective
       12 his H9023 HSp3ms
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
    - Psa 95:8: do not harden your hearts, as at Meribah, as on the day at Massah in the wilderness,
       0 not H0408 HTn | negator; qualifier negator; negator
      *1 harden H7185 HVhi2mp | member of this collection
       2 hearts H3824 HNcmsc | word of another collection; collections heart
       3 meribah H4809G HNpl
       3 like/as H9004 HR
       3 your H9026 HSp2mp
       4 as H9004 HR
       5 day H3117G HNcmsc
       6 massah H4532 HNpl
       7 wilderness H4057B HNcmsa
       7 in/on/with H9003 HRd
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
    - Heb 3:8: do not harden your hearts as in the rebellion, on the day of testing in the wilderness,
       0 not G3361 PRT-N | negator; qualifier negator; negator
      *1 harden G4645 V-AAS-2P | member of this collection
       2 your G5216 P-2GP
       3 hearts G2588 N-APF | word of another collection; collections heart
       4 as G5613 PRT | connective
       5 in G1722 PREP
       6 rebellion G3894 N-DSM | word of another collection; collections submission
       7 on G2596 PREP
       8 day G2250 N-ASF
       9 testing G3986H N-GSM | word of another collection; collections trial
       10 in G1722 PREP
       11 wilderness G2048 A-DSF | qualifier candidate; qualifier morph: adjective
    - Heb 3:15: As it is said, “ Today, if you hear his voice, do not harden your hearts as in the rebellion.”
       0 as G1722 PREP
       1 said G3004G V-PPN
       2 today G4594 ADV | qualifier candidate; qualifier morph: adverb
       3 if G1437 COND | connective
       4 hear G0191 V-AAS-2P | word of another collection; collections hear
       5 his G0846 P-GSM
       6 voice G5456G N-GSF
       7 not G3361 PRT-N | negator; qualifier negator; negator
      *8 harden G4645 V-AAS-2P | member of this collection
       9 your G5216 P-2GP
       10 hearts G2588 N-APF | word of another collection; collections heart
       11 as G5613 PRT | connective
       12 in G1722 PREP
       13 rebellion G3894 N-DSM | word of another collection; collections submission
    - Heb 4:7: again he appoints a certain day, “ Today,” saying through David so long afterward, in the words already quoted, “ Today, if you hear his voice, do not harden your hearts.”
       0 again G3825 ADV | qualifier candidate; qualifier morph: adverb
       1 appoints G3724 V-PAI-3S
       2 certain G5100 X-ASF | word of another collection; collections firm
       3 day G2250 N-ASF
       4 today G4594 ADV | qualifier candidate; qualifier morph: adverb
       5 saying G3004G V-PAP-NSM
       6 through G1722 PREP
       7 david G1138 N-DSM-P | entity (human); party human
       8 so G5118 K-ASM
       9 long G5550 N-ASM
       10 afterward G3326 PREP
       11 quoted G2046 V-RPI-3S
       12 today G4594 ADV | qualifier candidate; qualifier morph: adverb
       13 if G1437 COND | connective
       14 hear G0191 V-AAS-2P | word of another collection; collections hear
       15 his G0846 P-GSM
       16 voice G5456G N-GSF
       17 not G3361 PRT-N | negator; qualifier negator; negator
      *18 harden G4645 V-AAS-2P | member of this collection
       19 your G5216 P-2GP
       20 hearts G2588 N-APF | word of another collection; collections heart

## measured

- package_chars: 46950
- seconds: 0.1

## How to answer (each item through the Answer command; nothing is written by hand)

- row: the disposition of one row: observed (with its findings), or none with its reason where the row allows none. Fields: ledger_id (int), disposition (str), reason (text).
  Collection-Build.ps1 -Action Answer -Packet 6 -Item row -Set 'ledger_id=...','disposition=...','reason=...'
- finding: one finding of a row that is observed. Fields: kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 6 -Item finding -Parent <ledger_id> -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 6 -Item older -Parent <ledger_id> -Set 'observation=...','action=...','nature=...'
- data_flag: a data error seen in the row's occurrences (RG-16): what is wrong in the stored data, in words, naming its verse, with the occurrences it is seen on; not a reading of the word, so those occurrences are still read in the row (LR-02). Fields: obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 6 -Item data_flag -Parent <ledger_id> -Set 'obs_text=...','basis=...','grounds=...'

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 6
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 6
Then: Collection-Build.ps1 -Action RecordStructure -Packet 6

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadStructure",
 "collection": "harden",
 "subgroup": "hardening",
 "rows": [
  {
   "ledger_id": 2801,
   "item": "double-meaning",
   "subject": "harden",
   "disposition": "observed | none",
   "findings": [
    {
     "kind": "face",
     "obs_text": "",
     "basis": "read | stated",
     "grounds": "",
     "occurrences": []
    }
   ],
   "reason": "",
   "older": [
    {
     "observation": 15932,
     "action": "keep | restate | merge | consume | delete_neither | defer | carry",
     "reason": ""
    },
    {
     "observation": 17277,
     "action": "keep | restate | merge | consume | delete_neither | defer | carry",
     "reason": ""
    }
   ],
   "data_flags": [
    {
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ]
  }
 ]
}
```
