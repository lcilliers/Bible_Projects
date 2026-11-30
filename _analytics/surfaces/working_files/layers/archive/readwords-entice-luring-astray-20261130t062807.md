# ReadWords -- entice / luring astray -- step S1 -- packet 41

## What to do

Step S1, the words of one subgroup (stage 1, the lexical analysis): each word -- a surface with its lettered Strong's code -- read in the verse of each of its occurrences, for what it is and how it is used there. Nothing here says what a word does for the inner being; that begins at step 3.1.

Read:
- Take one word at a time, and within it one occurrence at a time, in the verse of that occurrence.
- Read the evidence in this order: the verse text and the occurrence's stored structure (morph, unit, surface_kind, negator, party_kind, narrative); then the meaning sources for the code read together (sense_head, meaning_range, lsj, mounce), none picked and the others dropped; then the English rendering against the literal sense: does the English add or hide?
- Judge the meaning in context from the Strong's code and the verse, not from the English surface alone. Where occurrences show different stems or voices, say whether the subject does, undergoes or causes the act.
- The prompts are areas to explore; a prompt that does not apply is not answered.
- An older observation marked `class` matches one of the recurring classes (cfg_setting layer.read_types older_classes): the mark names the action the class usually takes; read it and confirm that action or answer otherwise, with its reason.

Write:
- The items of `rows`: for each word, its `readings`. One reading for each distinct way the word is used: the occurrences where it is used the same way are listed together in that reading's `occurrences` (occurrence ids or verse references); an occurrence used differently is its own reading.
- kind: term; face where the use in a verse departs from the word's usual sense.
- obs_text: concise; names the verse or verses; states what the word is and how it is used there (its object, setting, construction, what the morph shows); never the dictionary range, never the verse restated.
- basis: stated (the verse says it) or read (read from the structure or the context). grounds: what in the verse shows it.
- Every occurrence of the word is in exactly one reading; none is left out. A homonym or a name is recorded as such; a data error is named in grounds, not fixed.
- `older`: the older observations on the word's occurrences. Read each with the word (they are what was recorded before) and answer each in the row's `older`, once: keep (with `nature` evidence or inner_being: it stands as it is); restate (with `nature`, `new_text` and `checked`: what in the base data the new text was checked against); merge (with `into`: a live observation saying the same); consume (with `carriers`, ["this"] for this row's readings or observation ids, and `mapping`: what the old one says and which carrier states each part); delete_neither (with `reason`: it is neither evidence nor inner being); carry (with `to` a later step, 1.1 or 2.1, and `reason`: what that step is to consider); defer (with `collection`, `nature` and `finding`: another collection owns the rest). An older observation listed under another word is answered there.
- Where a reading, sense, enrichment or finding holds every occurrence of the row's subject, `occurrences` may be "all": the recorder names them.
- A text with a superlative or universal word (cfg_setting layer.read_types universal_words) is refused unless the item gives 'confirmed_universal=true' and the text says every case was checked (B:36); otherwise word it to what was read.
- A data error seen in the stored data of a row (a surface stored on the wrong code, a wrong morph) is not read into the row: stage it as item data_flag of the row (-Parent <ledger_id>), saying in words what is wrong and naming its verse, with the occurrences it is seen on. It is written with tag data-error (RG-16); those occurrences are still read in the row's own readings or findings (LR-02).
- Then: stage each answer item with Collection-Build.ps1 -Action Answer -Packet <packet> -Item <item> [-Parent <id>] -Set 'field=value',... (the items and their fields are listed at the end of the view; nothing is written by hand, and a text with ' doubles it: ''); -Action AnswerList -Packet <packet> shows what is still unanswered; -Action CheckAnswer -Packet <packet> lists every problem at once, each with its rule, nothing written; then -Action RecordWords -Packet <packet>. The record refuses the whole answer on any fault and lists every fault.

## Refused when (by rule)

- B:127: (each item is read and said in its own words)
- B:36: a superlative or universal word stands only where every case was checked
- DA-02: belongs to collection; the nodes do not carry the collections
- IB-07: is not marked evidence: an inner-being observation traces to evidence; an observation does not trace itself
- LR-01: is not closed (every row answered
- LR-02: the text names none of them; names its grounds in the words of the verse; are not words of the lexicon entries; are not words of the verses; the data holds no occurrence for this aspect; names the occurrences it is about; names no occurrence (fill occurrences; are already in another sense; are in no sense; no occurrence to adopt for
- LR-03: cannot be recorded as none; none needs its reason
- PC-01: -File is not taken: an answer is written item by item; give the packet of this read; -Packet is the number of a packet; -Packet is required: the number of the packet the read printed; does not exist: give the number the read command printed; is not a step of the layered reading; is not a live subgroup of; no live collection; has no live subgroup; cannot read ;  are required;  is required
- PC-02: -Withdraw takes -AnswerId; the -Set values could not be read; -Set is required: the item's fields; -Item is required: the kind of answer item; a list of numbers separated by commas; a number is required, not; each value is given as 'field=value'; is a map: give each entry as; takes no '.; are not taken by this item; it takes; is not an item of a; give -Parent <; takes no -Parent; it answers: give '; each is required of this item; a replacement is the same item under the same parent; this is answered already (answer; answer (its `command` must be; is a list of {observation, action, reason; the answer holds no ; (fill.senses): at least one; this is not the answer of a read
- PC-03: is not a staged item of packet; is not one the packet offers; not a ledger row of; is not a word of subgroup; occurrences that are not occurrences of; is not an older live observation on the occurrences of this row; is not an open old observation of this subgroup; adopt names a live observation; a deferral names a live collection; has no matching live verse_lexical row; both must be different live observations;  is not an occurrence of ; is not a live observation; is not a live node; does not exist;  is not a ; merge names a live observation to keep; defer names a live collection
- PC-04: true or false, not; action is one of the validation actions the packet lists; not a value the form allows; kind must be one of; basis must be one of; role must be one of; route must be one of; tag must be one of; stage must be one of; nature must be one of; disposition must be observed; is not a node role; cannot be modified (allowed:; not in live cfg_enum ib_observation; , the item takes ; action is one of; names its marker, nature one of
- PC-05: answer the packet the latest read printed; only an open or an unvalidated row is recorded;  row is answered by its own command; the evidence validation of ; has no open row; its group is retired or missing; carry names a LATER step of; the loop is for one subgroup at a time; partner collection 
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

- RG-08 the-original: For every word that names an inner or bodily act, look at the original: the root's range in all three meaning sources read together, never one picked and the others dropped; the ESV renderings across its verses; whether the English adds or hides; the literal sense beside the rendering. Where more than one reading is open, record each, and mark the choice 'I read'.
- RG-14 morph-read: Morph is read, not carried: where occurrences of a word show different stems or voices, record whether the subject does, undergoes or causes the act.
- RG-16 homonym-and-data-error: A word that is only a homonym or a name, with no meaningful context, is recorded as such (tag no-human-context) and left. Data errors found while reading are flagged (tag data-error), not fixed in the reading. At S1 and 2.1 the flag is the answer item data_flag of the row it is seen in (cfg_setting layer.reading data_flag); at 3.1 it is a flag finding.
- RG-17 catalogue-as-prompts: The question catalogue's questions are prompts for the areas to explore. A question that does not apply is not answered, and no answer is manufactured beyond what the verse shows.
- RG-21 grain: A word is read per its lettered Strong's code (its grain), never the bare lemma (B:113). The occurrences of a word with several senses are related per grain and never aggregated across grains: related verses are same-grain occurrences.
- RG-22 content-words-carry-impact: Content words carry the inner-being impact and are read even when no cluster tags them. Function words (particles, prepositions, conjunctions, suffixes, pronouns) get no observation of their own, except negators and connectives, which are read for what they do (RG-07). A T2 word never stands alone: it is read as the qualifier of what it binds to.
- RW-03 no-duplicates-multi-node: One observation per finding: the same description is never written twice. Applied to another verse, word or scope it gains a node on the existing observation.
- RW-04 concise-verse-specific: Observation text is concise and tied to this verse's content, never a restatement of the word's dictionary sense. A transliteration is never given without its gloss.
- RW-08 slants-own-rows: Where the evidence points to more than one reading, each is its own observation with its own evidence.
- RW-09 reread-builds-on-prior: A re-read includes the observations already recorded for the verse, so the reading sees prior findings and builds on them.
- RW-13 older-observations-answered-at-record: Every older live observation with a live node on an occurrence of the row (a stage that is not the build's own) is answered in fill.older when the row is recorded, once: keep or restate (each with its marker), merge into a named observation, consume (live observations carry its meaning, stated in words, verified before it is deleted), delete as neither (comment first), or defer to a named collection (marked now; only the finding is left to that collection). An observation already marked by the validation, answered in a build or deferred is not asked again. A new observation whose text equals that of another live observation of the collection is refused, the other named. LayerCheck re-derives both from the tables. The end state of a collection's build is that every observation of its scope is marked and fixed or deleted, every word node complete or with its reason, and each deferral owned by a named collection.
- RS-04 existing-checked-accept-modify-delete: When a verse is worked, every existing observation and node on it, of any stage, is checked against the verse by its wording. The stage is not an indication of the nature of an observation and is never used to filter. Each observation is accepted, modified (changed in place; the old value, the new value and the reason are kept in ib_observation_change), soft deleted (the `deleted` column, with the reason), merged (a duplicate description, into the observation that is kept) or, when its wording shows it is not verse understanding, left exactly as it is with the reason. The check's fixes are part of it and need no separate approval. Nothing is physically deleted.
- VA-03 consumption-is-verified-before-deletion: An older observation is deleted as consumed only when live observations carry its meaning: every word occurrence of it is on a live node of a carrier or named as not carried with its reason, the mapping is stated in words (what the old says, which carrier states each part), the traces to it are re-pointed or replaced, and the consumption is kept as `consumed_by`. An observation that holds more than one finding is split first.
- VA-04 neither-evidence-nor-inner-being-is-deleted: An observation that is neither evidence nor inner being contributes nothing to the purposes of the observations (researcher, 2026-11-22): it is commented with its reason and the word occurrences no other live observation holds, then deleted. An observation already marked, or one another observation traces, is not deleted this way.
- DA-02 a-node-per-occurrence-with-its-surfaces-collection: A node is on one occurrence (verse_lexical_id) and carries the collection of its surface (a supportive node, the collection of the surface it supports); a node already on the observation for the same occurrence is not written twice, and takes the role. A node with no collection to carry, or on a verse out of scope (B:130), is not written and is listed.
- IB-07 inner-being-observations-trace-to-evidence: Every live observation marked inner_being holds at least one live traced node on a live observation marked evidence, or on a live inner-being observation that itself traces to evidence (the trace chain of stage 4: a 3.2 behaviour traces the 3.1 elements it gathers, a 3.3 match the 3.1 and 3.2 observations it comes from; at most three links), unless it is recorded self-evidencing: it quotes its verse in full and holds a word node for every word it relies on. A traced node never points at a deleted observation. A trace points first at existing evidence; an evidence observation is created only when none states the fact and it states what the nodes and the quotation do not. An inner-being observation traced to evidence not yet marked is pending, not failed.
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
- RG-06 parties-and-route: Record the parties: who bears the act, who causes it, who is acted on (source, target, impact, purpose), and the route (cfg_enum observation_route), whose meaning is cfg_behaviour_rule 72 (route-verses-hib-other-beings-data-only): A another being in its own right, B another being with the human inner being, C no bearing, data only; a verse may take A and B. A non-human being is never itself a HIB; a collective stays one HIB; an implied party is named as referential, never asserted.
- RW-01 changed-only-by-reading: No observation is changed except by a reading, and every change is recorded with its reason. An observation no longer supported by the verse is soft-deleted, with the reason.
- RW-12 marker-and-node-columns-at-creation: An observation is created with its marker (ib_observation.nature, from the item answered, cfg_setting layer.reading items.<item>.nature; a finding file never sets it) and every word node with the columns of layer.reading node_required. A column the data cannot give (layer.reading node_gap_columns: an empty morph in the source row, a surface with no placement in the collection index) is left empty and its reason is kept on the node (disposition_note); any other missing column refuses the whole file and nothing is written. A trace to a deleted observation is refused (IB-07).
- RW-14 every-lookup-is-pinpointed: A lookup of related data in the build or the validation is by an indexed column and takes a chunk of ids (cfg_setting layer.scan chunk); none runs once for each item of a list, and a statement that uses more work than layer.scan max_vm_ops is stopped and named, nothing written (lib/scanguard.py). The tests refuse a statement of the build whose query plan scans a table (layer.scan scan_ok lists the temporary tables a statement may scan).
- VA-05 the-marker-follows-content-not-stage: Evidence states what the data are or show, tied to a verse. Inner being states how something works in the inner being, based on evidence, a building block of the stage 5 claims. The marker (ib_observation.nature) follows the content and purpose of the observation, never its stage (RS-04): an observation of any stage may be inner being when it traces to evidence. One that states both is split. The marker is set when the observation is created, by the item that is answered (cfg_setting layer.reading items.<item>.nature); a finding file never sets it; the validation changes it only where the content shows the item's nature does not hold.
- B:127 collection-taken-through-whole-path-with-researcher: The unit of study is the collection. Each collection taken up in the study goes through the whole path: observations, claims, narration (the narrative's chapter 10 is built by collection). Claude reads the evidence and decides in the majority of cases, the researcher scrutinises Claude's judgement and decides what the evidence cannot settle (collection-reading-runs-in-layers); Claude prepares and presents the aspects of the synergy and analysis in a form the researcher can digest, and records everything faithfully and completely in the database so that every step is traceable. No bulk or one-shot analysis, by Claude or by a model on the Ollama server, is used to produce the study result: the nuances of the base data are too varied and interwoven to be reduced to a narrow band. Item-by-item roles written in one pass, templated observation text and sense groups assigned by pattern are not a substitute for reading and articulating each discovery (for example what is sought, what is found or not found, why and when). Engagement of a collection (Engagement.ps1) is a preparatory step inside this path, not the result.
- B:36 no-unsubstantiated-superlatives: A superlative claim ('most', 'clearest', 'strongest', and similar) is not written unless every candidate was actually checked against it — an unverified superlative is exactly the kind of unearned-confidence claim `inferential-not-confirmed` already forbids, made concrete.

## made

2026-11-30T06:28:07Z

## batch

- words: 12
- words_left_after_this: 1

## prompts

- code: M0.1.1
  question: In this verse, looking at this specific occurrence (its surface form and morph_code), what does this term's name/form show about its essential nature here?
- code: M0.1.2
  question: In this verse, drawing on this term's lexicon entries but grounded in how it is actually used in this occurrence, what does it mean at the definitional level?
- code: M0.1.3
  question: In this verse, what directional, relational, or constitutional implication does this term's name carry as it functions in this specific occurrence?
- code: M0.4.1
  question: What is the grammatical/stem form of this term in this verse?
- code: M0.5.1
  question: In this verse, what does this term's root meaning show about how it operates in this specific occurrence?
- code: M0.5.2
  question: In this verse, what does this occurrence's own grammatical form (per its morph_code — e.g. noun, verb, adjective, participle) show about how the term operates here?
- code: M0.5.3
  question: In this verse, given this term's known semantic range — the breadth of meaning it can carry, including idiomatic, analogical, or combinatorial senses — where does this occurrence sit within that range, and what does that show about how the term operates here?
- code: M0.5.4
  question: In this verse, does this occurrence express a specific aspect — disposition versus act, received versus given, condition versus quality? Record which, or none.
- code: M0.5.5
  question: In this verse, among this term's own related terms, is there one that functions as this occurrence's structural opposite? Record it, or none.
- code: M0.5.6
  question: In this verse, among this term's own related terms, is there a person-type term relevant to this occurrence — one for a person who habitually possesses or exercises it? Record it, or none.
- code: M0.5.7
  question: In this verse, among this term's own related terms, is there a supplication or seeking term relevant to this occurrence — one for the act of seeking it from another? Record it, or none.
- code: M0.5.8
  question: In this verse, does this term's Testament context (OT Hebrew vs. NT Greek) affect how this specific occurrence should be interpreted, and if so, how? Record none if the Testament context makes no interpretive difference here.
- code: M0.5.9
  question: In this verse, if this term is newly coined in the NT period, what does that coinage show about how it functions in this occurrence? Record none if not applicable or not relevant to this occurrence.
- code: M0.5.11
  question: In this verse, where this occurrence's meaning diverges from the term's usual sense elsewhere, what nuance does that divergence carry here, and how does it compare to the word's other occurrences? Pay particular attention to this occurrence's own surface form/rendering — a marked or atypical surface form is often the visible trace of the divergence itself, not a separate fact. Record none if this occurrence matches the term's usual sense.

## words

- ledger_id: 2907
  word: beguiled
  strong: H5230
  lexicon: {"sense_head": "to plot", "meaning_range": "1) to be deceitful, be crafty, be knavish; 1a) (Qal); 1a1) to be knavish; 1a2) deceiver (participle); 1b) (Piel) to beguile; 1c) (Hithpael) to act craftily, act knavishly, deal knavishly", "lsj": "", "mounce": "", "related": ["H3596 כִּילַי rogue", "H5231 נֵ֫כֶל trick", "H5233 נֶ֫כֶס wealth"]}
  occurrences:
    - {"occurrence": 1055831, "reference": "Num 25:18", "morph": "HVpp3cp", "unit": "beguiled", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "for they have harassed you with their wiles, with which they beguiled you in the matter of Peor, and in the matter of Cozbi, the daughter of the chief of Midian, their sister, who was killed on the day of the plague on account of Peor.”"}
  older: []
- ledger_id: 2908
  word: ensnare
  strong: H3920
  lexicon: {"sense_head": "to capture", "meaning_range": "1) to capture, take, seize; 1a) (Qal); 1a1) to capture, seize; 1a2) to capture (of men) (fig.); 1a3) to take (by lot); 1b) (Niphal); 1b1) to be captured; 1b2) to be caught (of men in trap, snare) (fig.); 1c) (Hithpael) to grasp each other", "lsj": "", "mounce": "", "related": ["H3921 לֶ֫כֶד capture", "H3922 לֵכָה Lecah", "H3923 לָכִישׁ Lachish", "H4434 מַלְכֹּ֫דֶת snare"]}
  occurrences:
    - {"occurrence": 1278597, "reference": "Pro 5:22", "morph": "HVqi3mp", "unit": "ensnare", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "The iniquities of the wicked ensnare him, and he is held fast in the cords of his sin."}
  older: []
- ledger_id: 2909
  word: ensnare
  strong: H4170
  lexicon: {"sense_head": "snare", "meaning_range": "bait, lure, snare", "lsj": "", "mounce": "", "related": ["H3352 יָקוֹשׁ fowler", "H3353 יָקוּשׁ fowler", "H3369 יָקֹשׁ to snare", "H3370 יׇקְשָׁן Jokshan", "H3371G יׇקְתְאֵל Joktheel", "H3371H יׇקְתְאֵל Joktheel"]}
  occurrences:
    - {"occurrence": 1245987, "reference": "Job 34:30", "morph": "HNcmpc", "unit": "ensnare", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "that a godless man should not reign, that he should not ensnare the people."}
  older: []
- ledger_id: 2910
  word: ensnare
  strong: H5749A
  lexicon: {"sense_head": "to return", "meaning_range": "1) to return, repeat, go about, do again; 1a) (Piel) to surround, go round and round; 1b) (Pilel) to restore, relieve; 1c) (Hithpalel) to be restored", "lsj": "", "mounce": "", "related": ["H5707 עֵד witness", "H5713A עֵדָה witness", "H5713B עֵדָה testimony", "H5715 עֵדוּת testimony", "H5749B עוּד to testify", "H5750 עוֹד still", "H5752G עֹדֵד Oded", "H5752H עֹדֵד Oded", "H8584 תְּעוּדָה testimony"]}
  occurrences:
    - {"occurrence": 1260259, "reference": "Psa 119:61", "morph": "HVpp3cp", "unit": "ensnare", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "Though the cords of the wicked ensnare me, I do not forget your law."}
  older: []
- ledger_id: 2911
  word: enticed
  strong: G1185
  lexicon: {"sense_head": "to entice", "meaning_range": "to entice, seduce, lure; <i>primarily</i> <b>to entrap, take</b> or <b>catch</b> with a bait; <i>metaphorically</i> <b>allure, entice, seduce, lure</b> <ref='Jas.1.14'>Jas. 1:14;</ref> <ref='2Pe.2.14, 18'>2Pet. 2:14, 18</ref>*", "lsj": "<b> δελε-άζω</b>, <br /> (δέλεαρ) <b>entice</b> or <b>catch by a bait,</b> τὴν γραῦν δ. λεπαστῇ [<a href=\"javascript:void(0)\" title=\" 4th c.BC: Antiphanes Comicus 45, compare 2nd c.AD: Herodianus Grammaticus 2.15.3; δ. τινὰς ἐπὶ πλεονεξίαν 1st c.AD: Onosander (Onasander) Tacticus 6.10 \">Refs 4th c.BC+</a>]:— <i>passive</i>, γαστρὶ δελεάζεσθαι [<a href=\"javascript:void(0)\" title=\" 5th-6th c.BC: Xenophon Historicus “Memorabilia” 2.1.4, compare 5th-6th c.BC: Isocrates Orator 8.34, 4th-3rd c.BC: Epicurus Philosophus “Sent. Vat.” 16, 1st c.BC: Philodemus Philosophus “περὶ παρρησίας” p.14O.; ῥᾳστώνῃ καὶ σχολῇ 4th c.BC: Demosthenes Orator 18.45 \">Refs 5th c.BC+</a>]; ὑπὸ χρημάτων, ὑπὸ τῆς ἡδονῆς, [", "mounce": "to entice, seduce, lure", "related": ["G1388 δόλος deceit"]}
  occurrences:
    - {"occurrence": 1506393, "reference": "Jam 1:14", "morph": "V-PPP-NSM", "unit": "enticed", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "But each person is tempted when he is lured and enticed by his own desire."}
  older: []
- ledger_id: 2912
  word: enticed
  strong: H6601B
  lexicon: {"sense_head": "to entice", "meaning_range": "1) to be simple, entice, deceive, persuade; 1a) (Qal); 1a1) to be open-minded, be simple, be naive; 1a2) to be enticed, be deceived; 1b) (Niphal) to be deceived, be gullible; 1c) (Piel); 1c) (Piel); 1c1) to persuade, seduce; 1c2) to deceive; 1d) (Pual); 1d1) to be persuaded; 1d2) to be deceived", "lsj": "", "mounce": "", "related": ["H3315 יֶ֫פֶת Japheth", "H6601A פָּתָה to open wide", "H6602 פְּתוּאֵל Pethuel", "H6604 פְּתוֹר Pethor", "H6612A פֶּ֫תִי simple", "H6612B פְּתִי simplicity", "H6613 פְּתָי breadth", "H6615 פְּתַיּוּת naivite"]}
  occurrences:
    - {"occurrence": 1244598, "reference": "Job 31:9", "morph": "HVNp3ms", "unit": "enticed", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "“ If my heart has been enticed toward a woman, and I have lain in wait at my neighbor’s door,"}
    - {"occurrence": 1244611, "reference": "Job 31:27", "morph": "HVqw3ms", "unit": "enticed", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": "wayyiqtol", "verse": "and my heart has been secretly enticed, and my mouth has kissed my hand,"}
  older:
    - {"observation": 15740, "stage": "prior-capture", "kind": "use", "nature": null, "text": "The bridge case and the most consequential finding: H6601B (pathah) is morally bidirectional in its own verse set. Its 19 verses include straightforwardly negative enticement to sin: if sinners entice you (Prov 1:10), Job 31:9 and 27's self-indictment for a heart enticed toward a woman, and the plot against Samson (Judg 14:15).", "verses": ["Prov.1.10", "Job.31.9", "Judg.14.15"], "class": "count note (usually delete_neither: a count is a fact of the data the tables already hold)"}
    - {"observation": 16130, "stage": "prior-capture", "kind": "statement", "nature": null, "text": "A woman / desire | \"If my heart has been enticed toward a woman\" (Job 31:9); \"my heart has been secretly enticed, and my mouth has kissed my hand\" (Job 31:27)", "verses": ["Job.31.9", "Job.31.27"]}
    - {"observation": 17810, "stage": "prior-capture", "kind": "statement", "nature": null, "text": "Entices: Job 31:24–28. The moon's splendour, a heart \"secretly enticed\", a kiss of the hand, counted as falseness to God. I read eye, heart and mouth in one sentence.", "verses": ["Job.31.27"]}
- ledger_id: 2913
  word: entices
  strong: H5496
  lexicon: {"sense_head": "to incite", "meaning_range": "1) to incite, allure, instigate, entice; 1a) (Hiphil); 1a1) to incite (to a request); 1a2) to allure, lure; 1a3) to instigate (bad sense)", "lsj": "", "mounce": "", "related": ["H7898 שַׁ֫יִת thornbush"]}
  occurrences:
    - {"occurrence": 1073613, "reference": "Deu 13:6", "morph": "HVhi3ms", "unit": "entices", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "“ If your brother, the son of your mother, or your son or your daughter or the wife you embrace or your friend who is as your own soul entices you secretly, saying, ‘Let us go and serve other gods,’ which neither you nor your fathers have known,"}
  older: []
- ledger_id: 2914
  word: entices
  strong: H6601B
  lexicon: {"sense_head": "to entice", "meaning_range": "1) to be simple, entice, deceive, persuade; 1a) (Qal); 1a1) to be open-minded, be simple, be naive; 1a2) to be enticed, be deceived; 1b) (Niphal) to be deceived, be gullible; 1c) (Piel); 1c) (Piel); 1c1) to persuade, seduce; 1c2) to deceive; 1d) (Pual); 1d1) to be persuaded; 1d2) to be deceived", "lsj": "", "mounce": "", "related": ["H3315 יֶ֫פֶת Japheth", "H6601A פָּתָה to open wide", "H6602 פְּתוּאֵל Pethuel", "H6604 פְּתוֹר Pethor", "H6612A פֶּ֫תִי simple", "H6612B פְּתִי simplicity", "H6613 פְּתָי breadth", "H6615 פְּתַיּוּת naivite"]}
  occurrences:
    - {"occurrence": 1280728, "reference": "Pro 16:29", "morph": "HVpi3ms", "unit": "entices", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "A man of violence entices his neighbor and leads him in a way that is not good."}
  older:
    - {"observation": 19684, "stage": "prior-capture", "kind": "statement", "nature": null, "text": "Proverbs 3:31 — \"Do not envy a man of violence and do not choose any of his ways\": The chapter is a father's teaching to a son, and it is about the heart: *\"let your heart keep my commandments\"* (v1); *\"Trust in the Lord with all your heart, and do not lean on your own understanding\"* (v5); *\"Be not wise in your own eyes; fear the Lord, and turn away from evil\"* (v7); The father's ground is love: *\"the Lord reproves him whom he loves, as a father the son in whom he delights\"* (v12).; The verse forbids two things, and they are in order: *\"Do not envy a man of violence\"*: the pull, inside. Envy (H7065) is wanting what he has.; *\"and do not choose any of his ways\"*: the choice that would follow from it.; The command reaches back past the choice to the envy that would draw it. Proverbs describes the same man elsewhere, in a separate saying: *\"A man of violence entices his neighbor and leads him in a way that is not good\"* (16:29). The violent man draws others into his way.; The reason given is the Lord’s own stance: *\"for the devious person is an abomination to the Lord, but the upright are in his confidence\"* (v32). \"Confidence\" is H5475, the same word as *\"The friendship of the Lord is for those who fear him\"* (Psa 25:14). The one who does not choose the violent man's ways is brought into the Lord’s confidence. The sayings that follow set the outcomes side by side: *\"The Lord’s curse is on the house of the wicked, but he blesses the dwelling of the righteous\"* (v33); *\"The wise will inherit honor, but fools get disgrace\"* (v35).", "verses": ["Prov.3.1", "Prov.3.5", "Prov.3.7", "Prov.3.12", "Prov.16.29", "Ps.25.14"]}
- ledger_id: 2915
  word: entice
  strong: G1185
  lexicon: {"sense_head": "to entice", "meaning_range": "to entice, seduce, lure; <i>primarily</i> <b>to entrap, take</b> or <b>catch</b> with a bait; <i>metaphorically</i> <b>allure, entice, seduce, lure</b> <ref='Jas.1.14'>Jas. 1:14;</ref> <ref='2Pe.2.14, 18'>2Pet. 2:14, 18</ref>*", "lsj": "<b> δελε-άζω</b>, <br /> (δέλεαρ) <b>entice</b> or <b>catch by a bait,</b> τὴν γραῦν δ. λεπαστῇ [<a href=\"javascript:void(0)\" title=\" 4th c.BC: Antiphanes Comicus 45, compare 2nd c.AD: Herodianus Grammaticus 2.15.3; δ. τινὰς ἐπὶ πλεονεξίαν 1st c.AD: Onosander (Onasander) Tacticus 6.10 \">Refs 4th c.BC+</a>]:— <i>passive</i>, γαστρὶ δελεάζεσθαι [<a href=\"javascript:void(0)\" title=\" 5th-6th c.BC: Xenophon Historicus “Memorabilia” 2.1.4, compare 5th-6th c.BC: Isocrates Orator 8.34, 4th-3rd c.BC: Epicurus Philosophus “Sent. Vat.” 16, 1st c.BC: Philodemus Philosophus “περὶ παρρησίας” p.14O.; ῥᾳστώνῃ καὶ σχολῇ 4th c.BC: Demosthenes Orator 18.45 \">Refs 5th c.BC+</a>]; ὑπὸ χρημάτων, ὑπὸ τῆς ἡδονῆς, [", "mounce": "to entice, seduce, lure", "related": ["G1388 δόλος deceit"]}
  occurrences:
    - {"occurrence": 1509581, "reference": "2Pe 2:14", "morph": "V-PAP-NPM", "unit": "entice", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "They have eyes full of adultery, insatiable for sin. They entice unsteady souls. They have hearts trained in greed. Accursed children!"}
    - {"occurrence": 1509169, "reference": "2Pe 2:18", "morph": "V-PAI-3P", "unit": "entice", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "For, speaking loud boasts of folly, they entice by sensual passions of the flesh those who are barely escaping from those who live in error."}
  older:
    - {"observation": 17257, "stage": "prior-capture", "kind": "statement", "nature": null, "text": "c. What is done to the soul: *Hunted, pursued, torn:* Eze 13:18–20 (\"hunt the souls like birds\"); Psa 7:2, 5; 143:3; 57:4.; *Delivered, redeemed, ransomed, kept:* Psa 116:4, 8; 49:15; 55:18; 86:13; 1Ki 1:29; Psa 25:20; 121:7.; *Restored, revived:* \"He restores my soul\" (Psa 23:3); \"The law of the Lord is perfect, reviving the soul\" (Psa 19:7).; *Nourished by words:*; \"Gracious words … sweetness to the soul and health to the body\" (Pro 16:24); \"Like cold water to a thirsty soul, so is good news\" (Pro 25:25); a faithful messenger \"refreshes the soul\" (Pro 25:13); wisdom \"life for your soul\" (Pro 3:22; 24:14); *NT:*; \"passions of the flesh, which wage war against your soul\" (1Pe 2:11); \"Having purified your souls by your obedience to the truth\" (1Pe 1:22); \"the implanted word, which is able to save your souls\" (Jam 1:21); \"anchor of the soul\" (Heb 6:19); \"they entice unsteady souls\" (2Pe 2:14); \"unsettling your minds / poisoned their minds\" (psychē, Act 15:24; 14:2)", "verses": ["Ezek.13.18", "Ezek.13.19", "Ezek.13.20", "Ps.116.8", "Ps.86.13", "1Kgs.1.29", "Ps.23.3", "Ps.19.7", "Prov.16.24", "Prov.25.25", "Prov.25.13", "Prov.24.14", "1Pet.2.11", "1Pet.1.22", "Jas.1.21", "Heb.6.19", "2Pet.2.14", "Acts.15.24", "Acts.14.2"]}
- ledger_id: 2916
  word: entice
  strong: H5496
  lexicon: {"sense_head": "to incite", "meaning_range": "1) to incite, allure, instigate, entice; 1a) (Hiphil); 1a1) to incite (to a request); 1a2) to allure, lure; 1a3) to instigate (bad sense)", "lsj": "", "mounce": "", "related": ["H7898 שַׁ֫יִת thornbush"]}
  occurrences:
    - {"occurrence": 1235337, "reference": "Job 36:18", "morph": "HVhi3ms", "unit": "entice", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "Beware lest wrath entice you into scoffing, and let not the greatness of the ransom turn you aside."}
  older: []
- ledger_id: 2917
  word: entice
  strong: H6601B
  lexicon: {"sense_head": "to entice", "meaning_range": "1) to be simple, entice, deceive, persuade; 1a) (Qal); 1a1) to be open-minded, be simple, be naive; 1a2) to be enticed, be deceived; 1b) (Niphal) to be deceived, be gullible; 1c) (Piel); 1c) (Piel); 1c1) to persuade, seduce; 1c2) to deceive; 1d) (Pual); 1d1) to be persuaded; 1d2) to be deceived", "lsj": "", "mounce": "", "related": ["H3315 יֶ֫פֶת Japheth", "H6601A פָּתָה to open wide", "H6602 פְּתוּאֵל Pethuel", "H6604 פְּתוֹר Pethor", "H6612A פֶּ֫תִי simple", "H6612B פְּתִי simplicity", "H6613 פְּתָי breadth", "H6615 פְּתַיּוּת naivite"]}
  occurrences:
    - {"occurrence": 1106246, "reference": "Judg 14:15", "morph": "HVpv2fs", "unit": "Entice", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "On the fourth day they said to Samson’s wife, “ Entice your husband to tell us what the riddle is, lest we burn you and your father’s house with fire. Have you invited us here to impoverish us?”"}
    - {"occurrence": 1159865, "reference": "1Ki 22:20", "morph": "HVpi3ms", "unit": "entice", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "and the Lord said, ‘ Who will entice Ahab, that he may go up and fall at Ramoth-gilead?’ And one said one thing, and another said another."}
    - {"occurrence": 1159891, "reference": "1Ki 22:21", "morph": "HVpi1cs", "unit": "entice", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "Then a spirit came forward and stood before the Lord, saying, ‘ I will entice him.’"}
    - {"occurrence": 1159910, "reference": "1Ki 22:22", "morph": "HVpi2ms", "unit": "entice", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "And the Lord said to him, ‘ By what means?’ And he said, ‘I will go out, and will be a lying spirit in the mouth of all his prophets.’ And he said, ‘You are to entice him, and you shall succeed; go out and do so.’"}
    - {"occurrence": 1204264, "reference": "2Ch 18:19", "morph": "HVpi3ms", "unit": "entice", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "And the Lord said, ‘ Who will entice Ahab the king of Israel, that he may go up and fall at Ramoth-gilead?’ And one said one thing, and another said another."}
    - {"occurrence": 1204291, "reference": "2Ch 18:20", "morph": "HVpi1cs", "unit": "entice", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "Then a spirit came forward and stood before the Lord, saying, ‘ I will entice him.’ And the Lord said to him, ‘ By what means?’"}
    - {"occurrence": 1204311, "reference": "2Ch 18:21", "morph": "HVpi2ms", "unit": "entice", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "And he said, ‘I will go out, and will be a lying spirit in the mouth of all his prophets.’ And he said, ‘You are to entice him, and you shall succeed; go out and do so.’"}
    - {"occurrence": 1284147, "reference": "Pro 1:10", "morph": "HVpi3mp", "unit": "entice", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "My son, if sinners entice you, do not consent."}
  older:
    - {"observation": 15742, "stage": "prior-capture", "kind": "use", "nature": null, "text": "H6601B (pathah) also appears in the heavenly-court scene where a spirit volunteers to entice Ahab to his death with God's own authorization (1 Kgs 22:20-22, repeated 2 Chr 18:19-21).", "verses": ["1Kgs.22.20", "1Kgs.22.21", "1Kgs.22.22", "2Chr.18.19", "2Chr.18.20", "2Chr.18.21"]}
    - {"observation": 16596, "stage": "prior-capture", "kind": "statement", "nature": null, "text": "Put by the Lord: \"I will go out, and will be a lying spirit in the mouth of all his prophets … You are to entice him\" (1Ki 22:22; 2Ch 18:21); \"the Lord has put a lying spirit in the mouth of all these your prophets\" (1Ki 22:23; 2Ch 18:22)", "verses": ["1Kgs.22.22", "2Chr.18.21", "1Kgs.22.23", "2Chr.18.22"]}
    - {"observation": 20147, "stage": "prior-capture", "kind": "statement", "nature": null, "text": "An enticement: *\"If your brother … or your friend who is as your own soul entices you secretly … you shall not yield to him\"* (Deu 13:6–8). *\"My son, if sinners entice you, do not consent\"* (Pro 1:10).", "verses": ["Deut.13.6", "Deut.13.8", "Prov.1.10"]}
  older_answered_under_another_word:
    - {"observation": 15740, "answered_under": "enticed|H6601B"}
- ledger_id: 2918
  word: seduce
  strong: H2610
  lexicon: {"sense_head": "to pollute", "meaning_range": "1) to be profaned, be defiled, be polluted, be corrupt; 1a) (Qal); 1a1) to be polluted; 1a2) to be profane, be godless; 1b) (Hiphil); 1b1) to pollute; 1b2) to make profane, make godless, cause to be defiled", "lsj": "", "mounce": "", "related": ["H2611 חָנֵף profane", "H2612 חֹ֫נֶף profaneness", "H2613 חֲנֻפָּה profaneness"]}
  occurrences:
    - {"occurrence": 1379979, "reference": "Dan 11:32", "morph": "HVhi3ms", "unit": "seduce", "surface_kind": "own", "negator": false, "party_kind": null, "narrative": null, "verse": "He shall seduce with flattery those who violate the covenant, but the people who know their God shall stand firm and take action."}
  older: []

## measured

- package_chars: 52582
- seconds: 0.12

## How to answer (each item through the Answer command; nothing is written by hand)

- reading: one way the word is used, with the occurrences used that way. Fields: kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 41 -Item reading -Parent <ledger_id> -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 41 -Item older -Parent <ledger_id> -Set 'observation=...','action=...','nature=...'
- data_flag: a data error seen in the row's occurrences (RG-16): what is wrong in the stored data, in words, naming its verse, with the occurrences it is seen on; not a reading of the word, so those occurrences are still read in the row (LR-02). Fields: obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 41 -Item data_flag -Parent <ledger_id> -Set 'obs_text=...','basis=...','grounds=...'

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 41
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 41
Then: Collection-Build.ps1 -Action RecordWords -Packet 41

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadWords",
 "collection": "entice",
 "subgroup": "luring astray",
 "rows": [
  {
   "ledger_id": 2907,
   "word": "beguiled|H5230",
   "readings": [
    {
     "kind": "term | face",
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ],
   "older": [],
   "data_flags": [
    {
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ]
  },
  {
   "ledger_id": 2908,
   "word": "ensnare|H3920",
   "readings": [
    {
     "kind": "term | face",
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ],
   "older": [],
   "data_flags": [
    {
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ]
  },
  {
   "ledger_id": 2909,
   "word": "ensnare|H4170",
   "readings": [
    {
     "kind": "term | face",
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ],
   "older": [],
   "data_flags": [
    {
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ]
  },
  {
   "ledger_id": 2910,
   "word": "ensnare|H5749A",
   "readings": [
    {
     "kind": "term | face",
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ],
   "older": [],
   "data_flags": [
    {
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ]
  },
  {
   "ledger_id": 2911,
   "word": "enticed|G1185",
   "readings": [
    {
     "kind": "term | face",
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ],
   "older": [],
   "data_flags": [
    {
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ]
  },
  {
   "ledger_id": 2912,
   "word": "enticed|H6601B",
   "readings": [
    {
     "kind": "term | face",
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ],
   "older": [
    {
     "observation": 15740,
     "action": "keep | restate | merge | consume | delete_neither | defer | carry",
     "reason": ""
    },
    {
     "observation": 16130,
     "action": "keep | restate | merge | consume | delete_neither | defer | carry",
     "reason": ""
    },
    {
     "observation": 17810,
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
  },
  {
   "ledger_id": 2913,
   "word": "entices|H5496",
   "readings": [
    {
     "kind": "term | face",
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ],
   "older": [],
   "data_flags": [
    {
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ]
  },
  {
   "ledger_id": 2914,
   "word": "entices|H6601B",
   "readings": [
    {
     "kind": "term | face",
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ],
   "older": [
    {
     "observation": 19684,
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
  },
  {
   "ledger_id": 2915,
   "word": "entice|G1185",
   "readings": [
    {
     "kind": "term | face",
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ],
   "older": [
    {
     "observation": 17257,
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
  },
  {
   "ledger_id": 2916,
   "word": "entice|H5496",
   "readings": [
    {
     "kind": "term | face",
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ],
   "older": [],
   "data_flags": [
    {
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ]
  },
  {
   "ledger_id": 2917,
   "word": "entice|H6601B",
   "readings": [
    {
     "kind": "term | face",
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ],
   "older": [
    {
     "observation": 15742,
     "action": "keep | restate | merge | consume | delete_neither | defer | carry",
     "reason": ""
    },
    {
     "observation": 16596,
     "action": "keep | restate | merge | consume | delete_neither | defer | carry",
     "reason": ""
    },
    {
     "observation": 20147,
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
  },
  {
   "ledger_id": 2918,
   "word": "seduce|H2610",
   "readings": [
    {
     "kind": "term | face",
     "obs_text": "",
     "basis": "stated | read",
     "grounds": "",
     "occurrences": []
    }
   ],
   "older": [],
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
