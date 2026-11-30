# ReadStructure -- entice / luring astray -- step 2.1 -- packet 51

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

2026-11-30T06:40:09Z

## batch

- rows: 11
- rows_left_after_this: 2

## senses

- sense: 24664
  text: Taking with a bait: deleazo, a person caught as by a lure, by his own desire in Jam 1:14 and by false teachers using sensual passions in 2Pe 2:14 and 2:18.
  verses: ["Jas.1.14", "2Pet.2.18", "2Pet.2.14"]
- sense: 24665
  text: Persuading another to go along: patah in the Piel and sut in the Hiphil, one party coaxing or inciting another to an act, a secret or a way, in Deu 13:6, Pro 16:29, Pro 1:10, Judg 14:15, Judg 16:5 and, with wrath as the inciter, Job 36:18.
  verses: ["Deut.13.6", "Prov.16.29", "Job.36.18", "Judg.14.15", "Prov.1.10", "Judg.16.5"]
- sense: 24666
  text: Deceiving to bring down: crafty or lying means used on a person or people so that they fall or are corrupted, in Num 25:18 (wiles at Peor), 1Ki 22:20-22 and 2Ch 18:19-21 (a lying spirit for Ahab) and Dan 11:32 (flattery that makes godless).
  verses: ["Num.25.18", "1Kgs.22.20", "1Kgs.22.21", "1Kgs.22.22", "2Chr.18.19", "2Chr.18.20", "2Chr.18.21", "Dan.11.32"]
- sense: 24667
  text: The heart drawn away: patah in the passive with the heart as subject, drawn toward a woman and drawn in secret, in Job 31:9 and 31:27, each followed by an outward act.
  verses: ["Job.31.9", "Job.31.27"]
- sense: 24668
  text: Being caught or hemmed in: ensnare over three codes, captured by one's own iniquities in Pro 5:22, a godless ruler as a snare in Job 34:30, and surrounded by the cords of the wicked in Psa 119:61.
  verses: ["Prov.5.22", "Job.34.30", "Ps.119.61"]

## rows

- ledger_id: 2954
  item: pairing
  subject: know
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Deu 13:6", "Dan 11:32"]
  occurrences:
    - {"occurrence": 1073613, "reference": "Deu 13:6", "surface": "entices", "strong": "H5496", "as": "member", "position": 15}
    - {"occurrence": 1379979, "reference": "Dan 11:32", "surface": "seduce", "strong": "H2610", "as": "member", "position": 0}
    - {"occurrence": 1073629, "reference": "Deu 13:6", "surface": "known", "strong": "H3045", "as": "partner", "position": 26, "side": "after", "distance": 11}
    - {"occurrence": 1379986, "reference": "Dan 11:32", "surface": "know", "strong": "H3045", "as": "partner", "position": 5, "side": "after", "distance": 5}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Deu 13:6: “ If your brother, the son of your mother, or your son or your daughter or the wife you embrace or your friend who is as your own soul entices you secretly, saying, ‘Let us go and serve other gods,’ which neither you nor your fathers have known,
       0 if H3588A HTc | connective
       1 brother H0251G HNcmsc
       1 you H9031 HSp2ms
       2 son H1121A HNcmsc
       2 your H9021 HSp2ms
       3 mother H0517 HNcfsc
       4 or H0176A HC | connective
       4 your H9021 HSp2ms
       5 son H1121A HNcmsc
       6 or H0176A HC | connective
       6 your H9021 HSp2ms
       7 daughter H1323G HNcfsc
       8 or H0176A HC | connective
       8 your H9021 HSp2ms
       9 wife H0802H HNcfsc | entity (human); party human
       10 embrace H2436G HNcmsc | word of another collection; collections love
       11 or H0176A HC | connective
       11 your H9021 HSp2ms
       12 friend H7453 HNcmsc | entity (human); party human
       13 who H0834A HTr | connective
       13 your H9021 HSp2ms
       14 soul H5315G HNcfsc
       14 like/as H9004 HR
      *15 entices H5496 HVhi3ms | member of this collection
       16 secretly H5643A HNcmsa | word of another collection; collections conceal
       16 in/on/with H9003 HRd
       16 your H9021 HSp2ms
       17 saying H0559 HVqcc
       17 to/for H9005 HR
       18 go H1980G HVqc1cp
       19 serve H5647H HVqc1cp | word of another collection; collections serve
       20 other H0312 HAampa | qualifier candidate; qualifier morph: adjective
       21 gods H0430J HNcmpa
       22 which H0834A HTr | connective
       23 neither H3808 HTn | negator; qualifier negator; negator
       24 your H9021 HSp2ms
       25 fathers H0001G HNcfpc
       25 and H9002 HC | connective
       25 fathers H0859A HPp2ms
       26 known H3045 HVqp2ms | word of another collection; collections know
    - Dan 11:32: He shall seduce with flattery those who violate the covenant, but the people who know their God shall stand firm and take action.
      *0 seduce H2610 HVhi3ms | member of this collection
       1 flattery H2514 HAafpa | qualifier candidate; qualifier morph: adjective
       1 in/on/with H9003 HR
       2 violate H7561 HVhrmpc | word of another collection; collections evildoer
       3 covenant H1285 HNcfsa
       4 people H5971A HNcmsc
       4 and H9002 HC | connective
       5 know H3045 HVqrmpc | word of another collection; collections know
       6 god H0430G HNcmpc | entity (divine); party divine
       7 stand firm H2388K HVhi3mp | word of another collection; collections firm
       7 his H9023 HSp3ms
       8 take action H6213A HVqq3cp
- ledger_id: 2955
  item: pairing
  subject: live
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["2Pe 2:18"]
  occurrences:
    - {"occurrence": 1509169, "reference": "2Pe 2:18", "surface": "entice", "strong": "G1185", "as": "member", "position": 4}
    - {"occurrence": 1509176, "reference": "2Pe 2:18", "surface": "live", "strong": "G0390", "as": "partner", "position": 10, "side": "after", "distance": 6}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - 2Pe 2:18: For, speaking loud boasts of folly, they entice by sensual passions of the flesh those who are barely escaping from those who live in error.
       0 for G1063 CONJ | connective
       1 speaking G5350 V-PDP-NPM
       2 loud boasts G5246 A-APN | word of another collection; qualifier morph: adjective; collections boast
       3 folly G3153 N-GSF | word of another collection; collections folly
      *4 entice G1185 V-PAI-3P | member of this collection
       5 by G1722 PREP
       6 passions G1939 N-DPF | word of another collection; collections desire
       7 flesh G4561 N-GSF
       7 flesh G0766 N-DPF
       8 those G3689 ADV | qualifier candidate; qualifier morph: adverb
       9 barely escaping G0668 V-PAP-APM
       10 live G0390 V-PPP-APM | word of another collection; collections live
       11 in G1722 PREP
       12 error G4106 N-DSF | word of another collection; collections astray
- ledger_id: 2956
  item: pairing
  subject: love
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Deu 13:6", "Job 31:27"]
  occurrences:
    - {"occurrence": 1073613, "reference": "Deu 13:6", "surface": "entices", "strong": "H5496", "as": "member", "position": 15}
    - {"occurrence": 1244611, "reference": "Job 31:27", "surface": "enticed", "strong": "H6601B", "as": "member", "position": 2}
    - {"occurrence": 1073605, "reference": "Deu 13:6", "surface": "embrace", "strong": "H2436G", "as": "partner", "position": 10, "side": "before", "distance": 5}
    - {"occurrence": 1244616, "reference": "Job 31:27", "surface": "kissed", "strong": "H5401A", "as": "partner", "position": 4, "side": "after", "distance": 2}
  older:
    - {"observation": 17269, "stage": "prior-capture", "kind": "statement", "nature": null, "text": "2.6 Bosom / embrace — *ḥêq* (H2436G) ◆ mostly fringe, but relevant: *Holding loved ones:* in her arms, at her breast, on her lap (1Ki 3:20; 17:19; Rut 4:16); \"carry them in your bosom, as a nurse carries a nursing child\" (Num 11:12); \"he will carry them in his bosom\" (Isa 40:11); \"the wife you embrace\" (Deu 13:6; 28:54, 56).; *As an inner seat:*; \"anger lodges in the heart [bosom] of fools\" (Ecc 7:9); \"how I bear in my heart [bosom] the insults of all the many nations\" (Psa 89:50); \"My heart faints within me!\" (Job 19:27; tagged on \"within\"); \"I prayed with head bowed on my chest\" (Psa 35:13); *Life poured out on the bosom:* \"their life is poured out on their mothers' bosom\" (Lam 2:12).; [Claude reading] The bosom is where one holds *others* and where one holds *feelings* (anger, insults). The same place carries both.", "verses": ["1Kgs.3.20", "1Kgs.17.19", "Ruth.4.16", "Num.11.12", "Deut.13.6", "Eccl.7.9", "Ps.89.50", "Job.19.27", "Ps.35.13", "Lam.2.12"]}
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Deu 13:6: “ If your brother, the son of your mother, or your son or your daughter or the wife you embrace or your friend who is as your own soul entices you secretly, saying, ‘Let us go and serve other gods,’ which neither you nor your fathers have known,
       0 if H3588A HTc | connective
       1 brother H0251G HNcmsc
       1 you H9031 HSp2ms
       2 son H1121A HNcmsc
       2 your H9021 HSp2ms
       3 mother H0517 HNcfsc
       4 or H0176A HC | connective
       4 your H9021 HSp2ms
       5 son H1121A HNcmsc
       6 or H0176A HC | connective
       6 your H9021 HSp2ms
       7 daughter H1323G HNcfsc
       8 or H0176A HC | connective
       8 your H9021 HSp2ms
       9 wife H0802H HNcfsc | entity (human); party human
       10 embrace H2436G HNcmsc | word of another collection; collections love
       11 or H0176A HC | connective
       11 your H9021 HSp2ms
       12 friend H7453 HNcmsc | entity (human); party human
       13 who H0834A HTr | connective
       13 your H9021 HSp2ms
       14 soul H5315G HNcfsc
       14 like/as H9004 HR
      *15 entices H5496 HVhi3ms | member of this collection
       16 secretly H5643A HNcmsa | word of another collection; collections conceal
       16 in/on/with H9003 HRd
       16 your H9021 HSp2ms
       17 saying H0559 HVqcc
       17 to/for H9005 HR
       18 go H1980G HVqc1cp
       19 serve H5647H HVqc1cp | word of another collection; collections serve
       20 other H0312 HAampa | qualifier candidate; qualifier morph: adjective
       21 gods H0430J HNcmpa
       22 which H0834A HTr | connective
       23 neither H3808 HTn | negator; qualifier negator; negator
       24 your H9021 HSp2ms
       25 fathers H0001G HNcfpc
       25 and H9002 HC | connective
       25 fathers H0859A HPp2ms
       26 known H3045 HVqp2ms | word of another collection; collections know
    - Job 31:27: and my heart has been secretly enticed, and my mouth has kissed my hand,
       0 heart H3820A HNcmsc | word of another collection; collections heart
       1 secretly H5643A HNcmsa | word of another collection; collections conceal
       1 in/on/with H9003 HRd
      *2 enticed H6601B HVqw3ms | member of this collection
       3 mouth H6310G HNcmsc
       3 to/for H9005 HR
       3 my H9020 HSp1bs
       3 my H9020 HSp1bs
       4 kissed H5401A HVqw3fs | word of another collection; collections love
       4 my H9020 HSp1bs
       5 hand H3027G HNcbsc
- ledger_id: 2957
  item: pairing
  subject: majesty
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Job 36:18"]
  occurrences:
    - {"occurrence": 1235337, "reference": "Job 36:18", "surface": "entice", "strong": "H5496", "as": "member", "position": 3}
    - {"occurrence": 1235342, "reference": "Job 36:18", "surface": "greatness", "strong": "H7227A", "as": "partner", "position": 6, "side": "after", "distance": 3}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Job 36:18: Beware lest wrath entice you into scoffing, and let not the greatness of the ransom turn you aside.
       0 beware H3588A HTc | word of another collection; collections warn
       1 lest H6435 HTc | connective
       2 wrath H2534 HNcfsa | word of another collection; collections anger
      *3 entice H5496 HVhi3ms | member of this collection
       4 scoffing H5607A HNcmsa | word of another collection; collections scoff
       4 in/on/with H9003 HR
       4 you H9031 HSp2ms
       5 not H0408 HTn | negator; qualifier negator; negator
       6 greatness H7227A HNcmsc | word of another collection; collections majesty
       6 and H9002 HC | connective
       7 ransom H3724A HNcmsa
       8 turn you aside H5186 HVhi3ms
       8 you H9031 HSp2ms
- ledger_id: 2958
  item: pairing
  subject: mighty
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Judg 16:5"]
  occurrences:
    - {"occurrence": 1102740, "reference": "Judg 16:5", "surface": "seduce", "strong": "H6601B", "as": "member", "position": 4}
    - {"occurrence": 1102748, "reference": "Judg 16:5", "surface": "strength", "strong": "H3581B", "as": "partner", "position": 7, "side": "after", "distance": 3}
    - {"occurrence": 1102749, "reference": "Judg 16:5", "surface": "strength", "strong": "H4100", "as": "partner", "position": 7, "side": "after", "distance": 3}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Judg 16:5: And the lords of the Philistines came up to her and said to her, “ Seduce him, and see where his great strength lies, and by what means we may overpower him, that we may bind him to humble him. And we will each give you 1,100 pieces of silver.”
       0 lords H5633A HNcmpc
       0 lords H0413 HRd
       0 her H9034 HSp3fs
       1 philistines H6430G HNgmpa
       2 came up H5927G HVqw3mp
       3 said H0559 HVqw3mp
      *4 seduce H6601B HVpv2fs | member of this collection
       4 to/for H9005 HRd
       4 her H9034 HSp3fs
       5 see H7200G HVqv2fs
       5 see H0853 HTo
       5 him H9033 HSp3ms
       6 great H1419A HAamsa | qualifier candidate; qualifier morph: adjective
       6 his H9023 HSp3ms
       7 strength H3581B HNcmsc | word of another collection; collections mighty
       7 strength H4100 HPi | word of another collection; collections mighty
       7 in/on/with H9003 HR
       8 overpower H3201 HVqi1cp
       8 what H4100 HPi
       8 in/on/with H9003 HR
       8 and H9002 HC | connective
       9 bind H0631 HVqq1cp
       9 to/for H9005 HRd
       9 him H9033 HSp3ms
       10 humble H6031B HVpcc | word of another collection; collections abase
       10 to/for H9005 HR
       10 him H9033 HSp3ms
       11 each H0376I HNcmsa
       11 to/for H9005 HRd
       11 you H9032 HSp2fs
       12 give H5414G HVqi1cp | word of another collection; collections share
       12 him H9033 HSp3ms
       12 give H0587 HPp1bp | word of another collection; collections share
       12 and H9002 HC | connective
       13 1,100 H0505G HNcbsa
       13 1,100 H3967 HNcfsa
       14 pieces of silver H3701G HNcmsa
       14 and H9002 HC | connective
- ledger_id: 2959
  item: pairing
  subject: oppress
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Num 25:18"]
  occurrences:
    - {"occurrence": 1055831, "reference": "Num 25:18", "surface": "beguiled", "strong": "H5230", "as": "member", "position": 3}
    - {"occurrence": 1055822, "reference": "Num 25:18", "surface": "harassed", "strong": "H6887D", "as": "partner", "position": 0, "side": "before", "distance": 3}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Num 25:18: for they have harassed you with their wiles, with which they beguiled you in the matter of Peor, and in the matter of Cozbi, the daughter of the chief of Midian, their sister, who was killed on the day of the plague on account of Peor.”
       0 harassed H6887D HVqrmpa | word of another collection; collections oppress
       0 for H3588A HTc | connective
       1 wiles H5231 HNcmpc
       1 in/on/with H9003 HR
       1 wiles H1992 HPp3mp
       1 to/for H9005 HRd
       1 you H9036 HSp2mp
       2 which H0834A HTr | connective
       2 their H9028 HSp3mp
      *3 beguiled H5230 HVpp3cp | member of this collection
       4 matter H1697I HNcmsc
       4 to/for H9005 HRd
       4 you H9036 HSp2mp
       4 matter H5921A HR
       5 peor H6465 HNpl
       6 matter H1697I HNcmsc
       6 matter H5921A HR
       6 and H9002 HC | connective
       7 cozbi H3579 HNpf | entity (human); party human
       8 daughter H1323G HNcfsc
       9 chief H5387A HNcmsc | word of another collection; collections chief
       10 midian H4080H HNpl
       11 sister H0269 HNcfsc | entity (human); party human
       12 killed H5221 HVHsfsa | word of another collection; collections kill
       12 [the] H9009 HTd
       12 their H9028 HSp3mp
       13 day H3117G HNcmsc
       13 in/on/with H9003 HR
       14 plague H4046 HNcfsa
       14 [the] H9009 HTd
       15 on H5921A HR
       16 account H1697I HNcmsc | word of another collection; collections count
       17 peor H6465 HNpl
- ledger_id: 2960
  item: pairing
  subject: scoff
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Job 36:18"]
  occurrences:
    - {"occurrence": 1235337, "reference": "Job 36:18", "surface": "entice", "strong": "H5496", "as": "member", "position": 3}
    - {"occurrence": 1235338, "reference": "Job 36:18", "surface": "scoffing", "strong": "H5607A", "as": "partner", "position": 4, "side": "after", "distance": 1}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Job 36:18: Beware lest wrath entice you into scoffing, and let not the greatness of the ransom turn you aside.
       0 beware H3588A HTc | word of another collection; collections warn
       1 lest H6435 HTc | connective
       2 wrath H2534 HNcfsa | word of another collection; collections anger
      *3 entice H5496 HVhi3ms | member of this collection
       4 scoffing H5607A HNcmsa | word of another collection; collections scoff
       4 in/on/with H9003 HR
       4 you H9031 HSp2ms
       5 not H0408 HTn | negator; qualifier negator; negator
       6 greatness H7227A HNcmsc | word of another collection; collections majesty
       6 and H9002 HC | connective
       7 ransom H3724A HNcmsa
       8 turn you aside H5186 HVhi3ms
       8 you H9031 HSp2ms
- ledger_id: 2961
  item: pairing
  subject: serve
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Deu 13:6", "1Ki 22:22", "2Ch 18:21"]
  occurrences:
    - {"occurrence": 1073613, "reference": "Deu 13:6", "surface": "entices", "strong": "H5496", "as": "member", "position": 15}
    - {"occurrence": 1159910, "reference": "1Ki 22:22", "surface": "entice", "strong": "H6601B", "as": "member", "position": 12}
    - {"occurrence": 1204311, "reference": "2Ch 18:21", "surface": "entice", "strong": "H6601B", "as": "member", "position": 8}
    - {"occurrence": 1073620, "reference": "Deu 13:6", "surface": "serve", "strong": "H5647H", "as": "partner", "position": 19, "side": "after", "distance": 4}
    - {"occurrence": 1159915, "reference": "1Ki 22:22", "surface": "do", "strong": "H6213A", "as": "partner", "position": 15, "side": "after", "distance": 3}
    - {"occurrence": 1204316, "reference": "2Ch 18:21", "surface": "do", "strong": "H6213A", "as": "partner", "position": 11, "side": "after", "distance": 3}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Deu 13:6: “ If your brother, the son of your mother, or your son or your daughter or the wife you embrace or your friend who is as your own soul entices you secretly, saying, ‘Let us go and serve other gods,’ which neither you nor your fathers have known,
       0 if H3588A HTc | connective
       1 brother H0251G HNcmsc
       1 you H9031 HSp2ms
       2 son H1121A HNcmsc
       2 your H9021 HSp2ms
       3 mother H0517 HNcfsc
       4 or H0176A HC | connective
       4 your H9021 HSp2ms
       5 son H1121A HNcmsc
       6 or H0176A HC | connective
       6 your H9021 HSp2ms
       7 daughter H1323G HNcfsc
       8 or H0176A HC | connective
       8 your H9021 HSp2ms
       9 wife H0802H HNcfsc | entity (human); party human
       10 embrace H2436G HNcmsc | word of another collection; collections love
       11 or H0176A HC | connective
       11 your H9021 HSp2ms
       12 friend H7453 HNcmsc | entity (human); party human
       13 who H0834A HTr | connective
       13 your H9021 HSp2ms
       14 soul H5315G HNcfsc
       14 like/as H9004 HR
      *15 entices H5496 HVhi3ms | member of this collection
       16 secretly H5643A HNcmsa | word of another collection; collections conceal
       16 in/on/with H9003 HRd
       16 your H9021 HSp2ms
       17 saying H0559 HVqcc
       17 to/for H9005 HR
       18 go H1980G HVqc1cp
       19 serve H5647H HVqc1cp | word of another collection; collections serve
       20 other H0312 HAampa | qualifier candidate; qualifier morph: adjective
       21 gods H0430J HNcmpa
       22 which H0834A HTr | connective
       23 neither H3808 HTn | negator; qualifier negator; negator
       24 your H9021 HSp2ms
       25 fathers H0001G HNcfpc
       25 and H9002 HC | connective
       25 fathers H0859A HPp2ms
       26 known H3045 HVqp2ms | word of another collection; collections know
    - 1Ki 22:22: And the Lord said to him, ‘ By what means?’ And he said, ‘I will go out, and will be a lying spirit in the mouth of all his prophets.’ And he said, ‘You are to entice him, and you shall succeed; go out and do so.’
       0 lord H3068G HNpt | entity (divine); party divine
       1 said H0559 HVqw3ms
       2 by H9003 HR
       3 what H4100 HPi
       3 means H0413 HR
       3 him H9033 HSp3ms
       4 said H0559 HVqw3ms
       5 go out H3318G HVqi1cs
       6 lying H8267 HNcmsa | word of another collection; collections deceive
       7 spirit H7307G HNcfsc
       7 spirit H1961 HVqq1cs
       8 mouth H6310G HNcmsc
       8 in/on/with H9003 HR
       9 all H3605 HNcmsc
       10 prophets H5030 HNcmpc
       11 said H0559 HVqw3ms
       11 his H9023 HSp3ms
      *12 entice H6601B HVpi2ms | member of this collection
       13 succeed H3201 HVqi2ms
       13 succeed H1571 HD | qualifier candidate; qualifier morph: adverb
       13 and H9002 HC | connective
       14 go out H3318G HVqv2ms
       15 do H6213A HVqv2ms | word of another collection; collections serve
       16 so H3651C HD | qualifier candidate; qualifier morph: adverb
    - 2Ch 18:21: And he said, ‘I will go out, and will be a lying spirit in the mouth of all his prophets.’ And he said, ‘You are to entice him, and you shall succeed; go out and do so.’
       0 said H0559 HVqw3ms
       1 go out H3318G HVqi1cs
       2 lying H8267 HNcmsa | word of another collection; collections deceive
       3 spirit H7307G HNcfsc
       3 to/for H9005 HR
       3 spirit H1961 HVqq1cs
       4 mouth H6310G HNcmsc
       4 in/on/with H9003 HR
       5 all H3605 HNcmsc
       6 prophets H5030 HNcmpc
       7 said H0559 HVqw3ms
       7 his H9023 HSp3ms
      *8 entice H6601B HVpi2ms | member of this collection
       9 succeed H3201 HVqi2ms
       9 succeed H1571 HD | qualifier candidate; qualifier morph: adverb
       9 and H9002 HC | connective
       10 go out H3318G HVqv2ms
       11 do H6213A HVqv2ms | word of another collection; collections serve
       12 so H3651C HD | qualifier candidate; qualifier morph: adverb
- ledger_id: 2962
  item: pairing
  subject: share
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Judg 16:5"]
  occurrences:
    - {"occurrence": 1102740, "reference": "Judg 16:5", "surface": "seduce", "strong": "H6601B", "as": "member", "position": 4}
    - {"occurrence": 1102764, "reference": "Judg 16:5", "surface": "give", "strong": "H5414G", "as": "partner", "position": 12, "side": "after", "distance": 8}
    - {"occurrence": 1102766, "reference": "Judg 16:5", "surface": "give", "strong": "H0587", "as": "partner", "position": 12, "side": "after", "distance": 8}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Judg 16:5: And the lords of the Philistines came up to her and said to her, “ Seduce him, and see where his great strength lies, and by what means we may overpower him, that we may bind him to humble him. And we will each give you 1,100 pieces of silver.”
       0 lords H5633A HNcmpc
       0 lords H0413 HRd
       0 her H9034 HSp3fs
       1 philistines H6430G HNgmpa
       2 came up H5927G HVqw3mp
       3 said H0559 HVqw3mp
      *4 seduce H6601B HVpv2fs | member of this collection
       4 to/for H9005 HRd
       4 her H9034 HSp3fs
       5 see H7200G HVqv2fs
       5 see H0853 HTo
       5 him H9033 HSp3ms
       6 great H1419A HAamsa | qualifier candidate; qualifier morph: adjective
       6 his H9023 HSp3ms
       7 strength H3581B HNcmsc | word of another collection; collections mighty
       7 strength H4100 HPi | word of another collection; collections mighty
       7 in/on/with H9003 HR
       8 overpower H3201 HVqi1cp
       8 what H4100 HPi
       8 in/on/with H9003 HR
       8 and H9002 HC | connective
       9 bind H0631 HVqq1cp
       9 to/for H9005 HRd
       9 him H9033 HSp3ms
       10 humble H6031B HVpcc | word of another collection; collections abase
       10 to/for H9005 HR
       10 him H9033 HSp3ms
       11 each H0376I HNcmsa
       11 to/for H9005 HRd
       11 you H9032 HSp2fs
       12 give H5414G HVqi1cp | word of another collection; collections share
       12 him H9033 HSp3ms
       12 give H0587 HPp1bp | word of another collection; collections share
       12 and H9002 HC | connective
       13 1,100 H0505G HNcbsa
       13 1,100 H3967 HNcfsa
       14 pieces of silver H3701G HNcmsa
       14 and H9002 HC | connective
- ledger_id: 2963
  item: pairing
  subject: sin
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["Pro 1:10", "Pro 5:22", "2Pe 2:14"]
  occurrences:
    - {"occurrence": 1284147, "reference": "Pro 1:10", "surface": "entice", "strong": "H6601B", "as": "member", "position": 3}
    - {"occurrence": 1278597, "reference": "Pro 5:22", "surface": "ensnare", "strong": "H3920", "as": "member", "position": 2}
    - {"occurrence": 1509581, "reference": "2Pe 2:14", "surface": "entice", "strong": "G1185", "as": "member", "position": 6}
    - {"occurrence": 1284145, "reference": "Pro 1:10", "surface": "sinners", "strong": "H2400", "as": "partner", "position": 2, "side": "before", "distance": 1}
    - {"occurrence": 1278592, "reference": "Pro 5:22", "surface": "iniquities", "strong": "H5771G", "as": "partner", "position": 0, "side": "before", "distance": 2}
    - {"occurrence": 1278604, "reference": "Pro 5:22", "surface": "sin", "strong": "H2403B", "as": "partner", "position": 5, "side": "after", "distance": 3}
    - {"occurrence": 1509580, "reference": "2Pe 2:14", "surface": "sin", "strong": "G0266", "as": "partner", "position": 5, "side": "before", "distance": 1}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - Pro 1:10: My son, if sinners entice you, do not consent.
       0 son H1121A HNcmsc
       1 if H0518A HTc | connective
       1 my H9020 HSp1bs
       2 sinners H2400 HAampa | word of another collection; qualifier morph: adjective; collections sin
       2 you H9031 HSp2ms
      *3 entice H6601B HVpi3mp | member of this collection
       4 not H0408 HTn | negator; qualifier negator; negator
       5 consent H0014 HVqj2ms | word of another collection; collections consent
    - Pro 5:22: The iniquities of the wicked ensnare him, and he is held fast in the cords of his sin.
       0 iniquities H5771G HNcfpc | word of another collection; collections sin
       1 wicked H7563 HNcmsa | word of another collection; collections evildoer
       1 [the] H9009 HTd
       1 him H9033 HSp3ms
       1 wicked H0853 HTo | word of another collection; collections evildoer
      *2 ensnare H3920 HVqi3mp | member of this collection
       2 his H9023 HSp3ms
       3 held fast H8551 HVNi3ms
       3 his H9023 HSp3ms
       4 cords H2256M HNcbpc
       4 and H9002 HC | connective
       4 in/on/with H9003 HR
       5 sin H2403B HNcfsc | word of another collection; collections sin
    - 2Pe 2:14: They have eyes full of adultery, insatiable for sin. They entice unsteady souls. They have hearts trained in greed. Accursed children!
       0 have G2192 V-PAP-NPM
       1 eyes G3788 N-APM
       2 full G3324 A-APM | qualifier candidate; qualifier morph: adjective
       3 adultery G3428 A-GSF | word of another collection; qualifier morph: adjective; collections adultery
       3 adultery G2532 CONJ | word of another collection; collections adultery
       4 insatiable for G0180 A-APM | qualifier candidate; qualifier morph: adjective
       5 sin G0266 N-GSF | word of another collection; collections sin
      *6 entice G1185 V-PAP-NPM | member of this collection
       7 unsteady G0793 A-APF | qualifier candidate; qualifier morph: adjective
       8 souls G5590G N-APF
       9 have G2192 V-PAP-NPM
       10 hearts G2588 N-ASF | word of another collection; collections heart
       11 trained G1128 V-RPP-ASF | word of another collection; collections teach
       12 greed G4124 N-GSF | word of another collection; collections greed
       13 accursed G2671 N-GSF | word of another collection; collections abominable
       14 children G5043 N-NPN
- ledger_id: 2964
  item: pairing
  subject: teach
  asks: Which words of this partner collection stand with the subgroup's surfaces in the verses they share, where does each stand (side and distance, from the stored structure), and which stand out? The WordNet control for this collection is shown. Write one finding for each distinct thing the structure shows; a finding holds the verses it holds in as its nodes.
  none_allowed: true
  verses: ["2Pe 2:14"]
  occurrences:
    - {"occurrence": 1509581, "reference": "2Pe 2:14", "surface": "entice", "strong": "G1185", "as": "member", "position": 6}
    - {"occurrence": 1509586, "reference": "2Pe 2:14", "surface": "trained", "strong": "G1128", "as": "partner", "position": 11, "side": "after", "distance": 5}
  older: []
  wordnet_control: WordNet relates no surface of the subgroup to this collection (a verse-only pairing: no control)
  the verses, with their stored structure:
    - 2Pe 2:14: They have eyes full of adultery, insatiable for sin. They entice unsteady souls. They have hearts trained in greed. Accursed children!
       0 have G2192 V-PAP-NPM
       1 eyes G3788 N-APM
       2 full G3324 A-APM | qualifier candidate; qualifier morph: adjective
       3 adultery G3428 A-GSF | word of another collection; qualifier morph: adjective; collections adultery
       3 adultery G2532 CONJ | word of another collection; collections adultery
       4 insatiable for G0180 A-APM | qualifier candidate; qualifier morph: adjective
       5 sin G0266 N-GSF | word of another collection; collections sin
      *6 entice G1185 V-PAP-NPM | member of this collection
       7 unsteady G0793 A-APF | qualifier candidate; qualifier morph: adjective
       8 souls G5590G N-APF
       9 have G2192 V-PAP-NPM
       10 hearts G2588 N-ASF | word of another collection; collections heart
       11 trained G1128 V-RPP-ASF | word of another collection; collections teach
       12 greed G4124 N-GSF | word of another collection; collections greed
       13 accursed G2671 N-GSF | word of another collection; collections abominable
       14 children G5043 N-NPN

## measured

- package_chars: 56891
- seconds: 0.02
