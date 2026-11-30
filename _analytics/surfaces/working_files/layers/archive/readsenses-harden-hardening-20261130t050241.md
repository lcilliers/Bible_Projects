# ReadSenses -- harden / hardening -- step 1.1 -- packet 4

## What to do

Step 1.1, the senses of one subgroup (stage 1, B2): the word readings of step S1 gathered into senses by meaning in context. A sense is one meaning, of one or several surfaces and codes. Nothing here says what a sense does for the inner being; that begins at step 3.1.

Read:
- Read every B1 observation of the subgroup (`readings`: what each word is and how it is used in its verses, with the occurrences it holds), with the sense head and meaning range of each code (`codes`).
- Gather by meaning in context: the readings, of any surface and any Strong's code of the subgroup, whose meaning in context is the same are one sense. The same surface may carry different senses; different surfaces may carry one. The grouping rests on the Strong's code, the lexicon and the verse, not on the English surface alone.
- The subgroup shows words that may relate to each other and differentiate or accentuate senses. Each sense is named for its meaning.
- Read the older observations (`older`) with the readings: one carried here from S1, or one that states what a sense is, is considered first, for correction rather than a new observation.
- An older observation marked `class` matches one of the recurring classes (cfg_setting layer.read_types older_classes): the mark names the action the class usually takes; read it and confirm that action or answer otherwise, with its reason.

Write:
- The items of `senses`, one entry for each sense. `carries`: the ids of the B1 observations it gathers; each B1 observation is carried by one sense. Where one B1 observation holds occurrences of two senses, leave it out of `carries` and name its occurrences (occurrence ids) in each sense's `occurrences`. Together every occurrence of the subgroup is in exactly one sense; an occurrence no reading holds (`occurrences_in_no_reading`) is named in a sense's `occurrences`.
- kind: group. obs_text: names the sense and its meaning and names verses it holds in, as the package writes the references (for example Psa 77:6); concise; never the dictionary range copied, never a verse restated, never what the sense does for the inner being.
- basis: read, with `grounds`: words copied exactly from the sense_head or the meaning_range of a code of the sense (the record checks them against the lexicon); or stated, where a verse says it.
- A surface that fits no sense is not forced into one: stop and raise it; it goes back to the grouping (Step 2) with its reason.
- `older`: answer each older observation shown, once: keep (with `nature`), restate (with `nature`, `new_text`, `checked`), merge (with `into`), consume (with `carriers` ["this"] for this answer's senses or observation ids, and `mapping`), delete_neither (with `reason`), carry (with `to` 2.1 and `reason`), defer (with `collection`, `nature`, `finding`).
- Where a reading, sense, enrichment or finding holds every occurrence of the row's subject, `occurrences` may be "all": the recorder names them.
- A text with a superlative or universal word (cfg_setting layer.read_types universal_words) is refused unless the item gives 'confirmed_universal=true' and the text says every case was checked (B:36); otherwise word it to what was read.
- Then: stage each answer item with Collection-Build.ps1 -Action Answer -Packet <packet> -Item <item> [-Parent <id>] -Set 'field=value',... (the items and their fields are listed at the end of the view; nothing is written by hand, and a text with ' doubles it: ''); -Action AnswerList -Packet <packet> shows what is still unanswered; -Action CheckAnswer -Packet <packet> lists every problem at once, each with its rule, nothing written; then -Action RecordSenses -Packet <packet>. The record refuses the whole answer on any fault and lists every fault.

## Refused when (by rule)

- B:127: (each item is read and said in its own words)
- B:36: a superlative or universal word stands only where every case was checked
- DA-02: belongs to collection; the nodes do not carry the collections
- IB-07: is not marked evidence: an inner-being observation traces to evidence; an observation does not trace itself
- LR-01: is not closed (every row answered
- LR-02: the text names none of them; names its grounds in the words of the verse; are not words of the lexicon entries; are not words of the verses; the data holds no occurrence for this aspect; names the occurrences it is about; names no occurrence (fill occurrences; are already in another sense; are in no sense; is carried by no sense and none of its occurrences; is already carried by sense; no occurrence to adopt for
- LR-03: cannot be recorded as none; none needs its reason
- PC-01: -File is not taken: an answer is written item by item; give the packet of this read; -Packet is the number of a packet; -Packet is required: the number of the packet the read printed; does not exist: give the number the read command printed; is not a step of the layered reading; is not a live subgroup of; no live collection; has no live subgroup; cannot read ;  are required;  is required
- PC-02: -Withdraw takes -AnswerId; the -Set values could not be read; -Set is required: the item's fields; -Item is required: the kind of answer item; a list of numbers separated by commas; a number is required, not; each value is given as 'field=value'; is a map: give each entry as; takes no '.; are not taken by this item; it takes; is not an item of a; give -Parent <; takes no -Parent; it answers: give '; each is required of this item; a replacement is the same item under the same parent; this is answered already (answer; answer (its `command` must be; is a list of {observation, action, reason; the answer holds no ; (fill.senses): at least one; this is not the answer of a read
- PC-03: is not a staged item of packet; is not one the packet offers; nothing written:
  ledger ; not a ledger row of; occurrences that are not occurrences of; is not an older live observation on the occurrences of this row; is not an open old observation of this subgroup; which is not a B1 observation of subgroup; adopt names a live observation; a deferral names a live collection; has no matching live verse_lexical row; both must be different live observations;  is not an occurrence of ; is not a live observation; is not a live node; does not exist;  is not a ; merge names a live observation to keep; defer names a live collection
- PC-04: true or false, not; action is one of the validation actions the packet lists; not a value the form allows; kind must be one of; basis must be one of; role must be one of; route must be one of; tag must be one of; stage must be one of; nature must be one of; disposition must be observed; is not a node role; cannot be modified (allowed:; not in live cfg_enum ib_observation; , the item takes ; action is one of; names its marker, nature one of
- PC-05: answer the packet the latest read printed; only an open or an unvalidated row is recorded;  row is answered by its own command; the evidence validation of ; has no open row; its group is retired or missing; carry names a LATER step of; the loop is for one subgroup at a time; partner collection 
- PC-06: is held by another process;  s, more than ;  characters, more than 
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
- RG-15 difference-own-observation: A difference, or a specific inference, is its own observation, never folded into another.
- RG-21 grain: A word is read per its lettered Strong's code (its grain), never the bare lemma (B:113). The occurrences of a word with several senses are related per grain and never aggregated across grains: related verses are same-grain occurrences.
- RO11 one-row-per-code: One observation per finding, never a duplicate description; a finding applying to several verses or words carries several nodes, each with the word's role in it.
- RW-03 no-duplicates-multi-node: One observation per finding: the same description is never written twice. Applied to another verse, word or scope it gains a node on the existing observation.
- RW-04 concise-verse-specific: Observation text is concise and tied to this verse's content, never a restatement of the word's dictionary sense. A transliteration is never given without its gloss.
- RW-08 slants-own-rows: Where the evidence points to more than one reading, each is its own observation with its own evidence.
- RW-09 reread-builds-on-prior: A re-read includes the observations already recorded for the verse, so the reading sees prior findings and builds on them.
- RW-13 older-observations-answered-at-record: Every older live observation with a live node on an occurrence of the row (a stage that is not the build's own) is answered in fill.older when the row is recorded, once: keep or restate (each with its marker), merge into a named observation, consume (live observations carry its meaning, stated in words, verified before it is deleted), delete as neither (comment first), or defer to a named collection (marked now; only the finding is left to that collection). An observation already marked by the validation, answered in a build or deferred is not asked again. A new observation whose text equals that of another live observation of the collection is refused, the other named. LayerCheck re-derives both from the tables. The end state of a collection's build is that every observation of its scope is marked and fixed or deleted, every word node complete or with its reason, and each deferral owned by a named collection.
- RS-04 existing-checked-accept-modify-delete: When a verse is worked, every existing observation and node on it, of any stage, is checked against the verse by its wording. The stage is not an indication of the nature of an observation and is never used to filter. Each observation is accepted, modified (changed in place; the old value, the new value and the reason are kept in ib_observation_change), soft deleted (the `deleted` column, with the reason), merged (a duplicate description, into the observation that is kept) or, when its wording shows it is not verse understanding, left exactly as it is with the reason. The check's fixes are part of it and need no separate approval. Nothing is physically deleted.
- LR-02 nodes-are-built-from-the-data: The nodes of a layer observation are the occurrences the aspect demands (a word's occurrences, the group's occurrences, the partner's occurrences in the verses they share), written by the recorder with the collection and the subgroup of each surface; they are never typed. An item answered by senses (word-sense) names, for each sense, the occurrences it holds for, and together the senses cover every occurrence; the recorder checks them against the data. The interpretation is the observation text, founded in what the evidence shows (basis stated or read, B:131) and tied to its verses (the text names them and does not restate them): the items of every step (S1, 1.1, 1.2, 2.1) state what the dictionary, the verses and the stored structure show of a word and never what a word does for the inner being; their nodes carry the role lexical and no route. The whole file is checked and written in one transaction; any problem refuses all of it. A row answered again withdraws its earlier observations with the reason. The one exception is a data flag (item data_flag at S1 and 2.1, tag data-error, RG-16): it states an error in the stored data, not a reading of the word, so its occurrences also stand in the row's readings and it is not counted among them (#2637 C8, researcher 2026-11-30).
- VA-03 consumption-is-verified-before-deletion: An older observation is deleted as consumed only when live observations carry its meaning: every word occurrence of it is on a live node of a carrier or named as not carried with its reason, the mapping is stated in words (what the old says, which carrier states each part), the traces to it are re-pointed or replaced, and the consumption is kept as `consumed_by`. An observation that holds more than one finding is split first.
- VA-04 neither-evidence-nor-inner-being-is-deleted: An observation that is neither evidence nor inner being contributes nothing to the purposes of the observations (researcher, 2026-11-22): it is commented with its reason and the word occurrences no other live observation holds, then deleted. An observation already marked, or one another observation traces, is not deleted this way.
- DA-02 a-node-per-occurrence-with-its-surfaces-collection: A node is on one occurrence (verse_lexical_id) and carries the collection of its surface (a supportive node, the collection of the surface it supports); a node already on the observation for the same occurrence is not written twice, and takes the role. A node with no collection to carry, or on a verse out of scope (B:130), is not written and is listed.
- IB-07 inner-being-observations-trace-to-evidence: Every live observation marked inner_being holds at least one live traced node on a live observation marked evidence, or on a live inner-being observation that itself traces to evidence (the trace chain of stage 4: a 3.2 behaviour traces the 3.1 elements it gathers, a 3.3 match the 3.1 and 3.2 observations it comes from; at most three links), unless it is recorded self-evidencing: it quotes its verse in full and holds a word node for every word it relies on. A traced node never points at a deleted observation. A trace points first at existing evidence; an evidence observation is created only when none states the fact and it states what the nodes and the quotation do not. An inner-being observation traced to evidence not yet marked is pending, not failed.
- LR-01 a-step-opens-on-gates-and-derives-its-ledger: A step of the layered reading opens only when the grouping is finished (every surface placed in a subgroup or isolated with its reason, every subgroup holding a surface) and the previous step is closed; with -Subgroup the needs and gates are judged for that subgroup alone (#2538). Step S1 is read after the grouping; step 1.1 needs step S1 closed: every word of the subgroup (surface and lettered Strong's code) answered and validated. Opening derives one ledger row for each aspect the data demands (cfg_setting layer.reading); an aspect the data no longer demands is retired, a new one is added, and a second open changes nothing.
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
- RG-16 homonym-and-data-error: A word that is only a homonym or a name, with no meaningful context, is recorded as such (tag no-human-context) and left. Data errors found while reading are flagged (tag data-error), not fixed in the reading. At S1 and 2.1 the flag is the answer item data_flag of the row it is seen in (cfg_setting layer.reading data_flag); at 3.1 it is a flag finding.

## made

2026-11-30T05:02:41Z

## unit

- ledger_id: 2750
- occurrences: 46
- readings: 27
- codes: 16
- older: 0

## prompts


## readings

- observation: 24387
  words: ["hardened|G4456"]
  kind: term
  text: In Mar 6:52 and Mar 8:17 the perfect passive participle names a settled state of the hearts of the disciples, made dull and unresponsive, with no agent named; Mar 6:52 sets it after not understanding about the loaves, Mar 8:17 asks it as a question beside not yet perceiving or understanding.
  basis: stated
  grounds: Mar 6:52 their hearts were hardened beside did not understand about the loaves; Mar 8:17 Are your hearts hardened after Do you not yet perceive
  occurrences:
    - {"occurrence": 1421739, "reference": "Mar 8:17"}
    - {"occurrence": 1427118, "reference": "Mar 6:52"}
- observation: 24388
  words: ["hardened|G4456"]
  kind: term
  text: In Rom 11:7 and 2Cor 3:14 the aorist passive says a group was made dull as an event that befell it, the agent left unnamed: in Rom 11:7 the rest of Israel, set against the elect who obtained what was sought; in 2Cor 3:14 their minds, tied to the veil that stays when the old covenant is read.
  basis: stated
  grounds: Rom 11:7 the rest were hardened after The elect obtained it; 2Cor 3:14 their minds were hardened, that same veil remains unlifted
  occurrences:
    - {"occurrence": 1486535, "reference": "2Cor 3:14"}
    - {"occurrence": 1478179, "reference": "Rom 11:7"}
- observation: 24389
  words: ["hardened|G4456"]
  kind: term
  text: In Joh 12:40 the aorist active has He as subject and their heart as object: the hardening is something done to the heart by another, paired with blinding their eyes, and followed by a purpose clause that keeps them from seeing, understanding with the heart and turning; the evangelist cites it from Isaiah.
  basis: stated
  grounds: Joh 12:40 He has blinded their eyes and hardened their heart, lest they see with their eyes
  occurrences:
    - {"occurrence": 1455577, "reference": "Joh 12:40"}
- observation: 24390
  words: ["hardened|G4645"]
  kind: term
  text: In Heb 3:13 the aorist passive subjunctive stands in a purpose clause after a call to exhort one another daily: the hardening is a thing that may happen to any of you, and its means is named, the deceitfulness of sin; the setting is the today of Psalm 95 that Hebrews reapplies.
  basis: stated
  grounds: Heb 3:13 exhort one another every day, that none of you may be hardened by the deceitfulness of sin
  occurrences:
    - {"occurrence": 1502795, "reference": "Heb 3:13"}
- observation: 24391
  words: ["hardened|H0553"]
  kind: term
  text: In 2Ch 36:13 the Piel wayyiqtol has Zedekiah as subject and his own heart as object: he made it firm against turning to the Lord, paired with stiffening his neck and following his rebellion against Nebuchadnezzar; the root means to be strong, so the English hardened renders a making strong turned against a return.
  basis: stated
  grounds: 2Ch 36:13 He stiffened his neck and hardened his heart against turning to the Lord
  occurrences:
    - {"occurrence": 1210134, "reference": "2Ch 36:13"}
- observation: 24392
  words: ["hardened|H2388G"]
  kind: term
  text: In Exo 7:13, Exo 7:22, Exo 8:19 and Exo 9:35 the Qal wayyiqtol has the heart of Pharaoh as its own subject: the heart grew firm or held fast, an intransitive state with no agent in the clause, each time followed by his not listening or not letting Israel go, and closed by the formula as the Lord had said.
  basis: stated
  grounds: Exo 7:13 Pharaoh heart was hardened, and he would not listen; Exo 9:35 he did not let the people
  occurrences:
    - {"occurrence": 1006156, "reference": "Exo 7:13"}
    - {"occurrence": 1006174, "reference": "Exo 7:22"}
    - {"occurrence": 1006214, "reference": "Exo 8:19"}
    - {"occurrence": 1006264, "reference": "Exo 9:35"}
- observation: 24393
  words: ["hardened|H2388G"]
  kind: term
  text: In Exo 9:12, Exo 10:20, Exo 10:27, Exo 11:10 and Exo 14:8 the Piel wayyiqtol makes the Lord the subject who makes the heart of Pharaoh firm: a causative act on the heart, followed by his not listening or not letting the people go, and in Exo 14:8 by his pursuit of Israel as they went out.
  basis: stated
  grounds: Exo 9:12 the Lord hardened the heart of Pharaoh; Exo 14:8 he pursued the people of Israel
  occurrences:
    - {"occurrence": 1006247, "reference": "Exo 9:12"}
    - {"occurrence": 1017162, "reference": "Exo 10:20"}
    - {"occurrence": 1017173, "reference": "Exo 10:27"}
    - {"occurrence": 1017198, "reference": "Exo 11:10"}
    - {"occurrence": 1017212, "reference": "Exo 14:8"}
- observation: 24394
  words: ["hardened|H3513H"]
  kind: term
  text: In Exo 8:15, Exo 8:32 and Exo 9:34 the Hiphil has Pharaoh as the one who makes his own heart heavy, each time after a relief he saw (a respite, the plague lifted, rain and hail ceased); in Exo 9:34 his servants share the act and it is joined to his sinning again. The Hebrew says made heavy; the English hardened hides the weight image.
  basis: stated
  grounds: Exo 8:15 when Pharaoh saw that there was a respite, he hardened his heart; Exo 9:34 he sinned yet again
  occurrences:
    - {"occurrence": 1006191, "reference": "Exo 8:15"}
    - {"occurrence": 1008028, "reference": "Exo 9:34"}
    - {"occurrence": 1022212, "reference": "Exo 8:32"}
- observation: 24395
  words: ["hardened|H3513H"]
  kind: term
  text: In Exo 9:7 the Qal wayyiqtol makes the heart of Pharaoh itself the subject that became heavy, right after he sent and learned that the livestock of Israel had not died; the clause gives no agent and ends with his not letting the people go.
  basis: stated
  grounds: Exo 9:7 not one of the livestock of Israel was dead. But the heart of Pharaoh was hardened
  occurrences:
    - {"occurrence": 1013864, "reference": "Exo 9:7"}
- observation: 24396
  words: ["hardened|H3513H"]
  kind: face
  text: In 1Sa 6:6 the word is used outside the Exodus narrative, in the counsel of the Philistine priests: the Egyptians and Pharaoh making their hearts heavy is recalled as a past example, set beside a question to the Philistines not to do the same, and followed by the reminder that they sent the people away in the end.
  basis: stated
  grounds: 1Sa 6:6 Why should you harden your hearts as the Egyptians and Pharaoh
  occurrences:
    - {"occurrence": 1128433, "reference": "1Sa 6:6"}
- observation: 24397
  words: ["hardened|H3513H"]
  kind: term
  text: In Exo 10:1 the Hiphil perfect first person is the Lord speaking of his own act: he has made heavy the hearts of Pharaoh and of the servants, and gives the purpose of it, to show his signs among them; the act is told to Moses before he goes in to Pharaoh.
  basis: stated
  grounds: Exo 10:1 for I have hardened; that I may show these signs
  occurrences:
    - {"occurrence": 1008043, "reference": "Exo 10:1"}
- observation: 24398
  words: ["hardened|H3515"]
  kind: term
  text: In Exo 7:14 the word is an adjective in a verbless clause, spoken by the Lord to Moses: the heart of Pharaoh is heavy, a present state, and the next clause gives what goes with it, his refusal to let the people go.
  basis: stated
  grounds: Exo 7:14 heart is hardened; he refuses to let the people go
  occurrences:
    - {"occurrence": 1010537, "reference": "Exo 7:14"}
- observation: 24399
  words: ["hardened|H7185"]
  kind: term
  text: In Deu 2:30 the Hiphil has the Lord your God as subject and the spirit of Sihon as object: he made it hard, beside making his heart obstinate, given as the reason Sihon would not let Israel pass, with the purpose of giving him into their hand.
  basis: stated
  grounds: Deu 2:30 the Lord your God hardened his spirit and made his heart obstinate
  occurrences:
    - {"occurrence": 1078616, "reference": "Deu 2:30"}
- observation: 24400
  words: ["hardened|H7185"]
  kind: face
  text: In Job 9:4 the Hiphil is reflexive in use, with no organ named: who has made himself hard against him, a rhetorical question by Job about standing stiffly against God, whose expected answer is that such a one did not succeed; it follows the praise of God as wise in heart and mighty in strength.
  basis: read
  grounds: who has hardened himself against him
  occurrences:
    - {"occurrence": 1240604, "reference": "Job 9:4"}
- observation: 24401
  words: ["hardened|H8631"]
  kind: term
  text: In Dan 5:20 the Aramaic verb is a Peal perfect with his spirit as subject: the spirit of Nebuchadnezzar grew strong or firm, set beside his heart being lifted up and leading to his acting proudly; the root means to grow strong, and the English hardened renders a strengthening that turned to arrogance.
  basis: stated
  grounds: his heart was lifted up and his spirit was hardened; so that he dealt proudly
  occurrences:
    - {"occurrence": 1381238, "reference": "Dan 5:20"}
- observation: 24402
  words: ["hardening|G4457"]
  kind: term
  text: In Rom 11:25 the noun names a hardening that has come upon Israel, qualified as partial and bounded in time, lasting till the full number of the nations is gathered in; Paul calls it a mystery he tells the brothers so that they are not wise in their own sight.
  basis: stated
  grounds: a partial hardening has come upon Israel; this mystery
  occurrences:
    - {"occurrence": 1478367, "reference": "Rom 11:25"}
- observation: 24403
  words: ["hardens|G4645"]
  kind: term
  text: In Rom 9:18 the present active indicative has God as subject with an open object, whomever he wills, and the clause stands in balance with his having mercy on whomever he wills; the verse draws the conclusion of the argument from Pharaoh before it.
  basis: stated
  grounds: he has mercy on whomever he wills, and he hardens whomever he wills
  occurrences:
    - {"occurrence": 1477454, "reference": "Rom 9:18"}
- observation: 24404
  words: ["hardens|H7280C"]
  kind: face
  text: In Job 7:5 the Qal perfect is said of the skin of Job in his sickness: it crusts over and then breaks open again, a bodily condition described in literal terms beside flesh clothed with worms and dirt; no heart or spirit is in view.
  basis: stated
  grounds: my skin hardens, then breaks out afresh
  occurrences:
    - {"occurrence": 1237555, "reference": "Job 7:5"}
- observation: 24405
  words: ["harden|G4645"]
  kind: term
  text: In Heb 3:8, Heb 3:15 and Heb 4:7 the aorist active subjunctive with the negative is a prohibition to the hearers, citing Psalm 95: do not make your hearts hard, tied to the today in which his voice is heard and to the rebellion in the wilderness as the example not to repeat.
  basis: stated
  grounds: do not harden your hearts as in the rebellion; Today, if you hear his voice
  occurrences:
    - {"occurrence": 1502277, "reference": "Heb 3:15"}
    - {"occurrence": 1502301, "reference": "Heb 4:7"}
    - {"occurrence": 1505519, "reference": "Heb 3:8"}
- observation: 24406
  words: ["harden|H0553"]
  kind: term
  text: In Deu 15:7 the Piel imperfect with the negative is a command in the law for the poor: you shall not make your heart firm, paired with not shutting your hand against a brother who has become poor; the strengthening is turned against a person in need.
  basis: stated
  grounds: you shall not harden your heart or shut your hand against your poor brother
  occurrences:
    - {"occurrence": 1078684, "reference": "Deu 15:7"}
- observation: 24407
  words: ["harden|H1961"]
  kind: face
  text: In Jos 11:20 the code H1961, to be, stands for the Qal perfect of it was the Lord doing, which opens the clause; the hardening itself is the Piel infinitive of the strength verb read under H2388G, so this occurrence carries the being of the clause and not the act of making hard.
  basis: read
  grounds: For it was; to harden their hearts
  occurrences:
    - {"occurrence": 1094525, "reference": "Jos 11:20"}
- observation: 24408
  words: ["harden|H2388G"]
  kind: term
  text: In Exo 4:21, Exo 14:4 and Exo 14:17 the Lord announces in the first person that he will make firm the heart of Pharaoh or of the Egyptians, each with a result clause (he will not let the people go; he or they will pursue and go in after Israel) and in Exo 14:4 and 14:17 a purpose, that the Lord gets glory over Pharaoh.
  basis: stated
  grounds: But I will harden his heart; I will get glory over Pharaoh
  occurrences:
    - {"occurrence": 1007221, "reference": "Exo 14:4"}
    - {"occurrence": 1007244, "reference": "Exo 14:17"}
    - {"occurrence": 1010079, "reference": "Exo 4:21"}
- observation: 24409
  words: ["harden|H2388G"]
  kind: term
  text: In Jos 11:20 the Piel infinitive is told after the event by the narrator: the hearts of the kings of Canaan were made firm by the Lord so that they came against Israel in battle, with the stated end that they be devoted to destruction and receive no mercy, as commanded to Moses.
  basis: stated
  grounds: to harden their hearts that they should come against Israel in battle
  occurrences:
    - {"occurrence": 1094524, "reference": "Jos 11:20"}
- observation: 24410
  words: ["harden|H3513H"]
  kind: term
  text: In 1Sa 6:6 the Piel imperfect second person plural is a question from the Philistine priests to their own people: why make your hearts heavy, the Egyptians and Pharaoh serving as the example, and the verse recalls that the Egyptians did send Israel away after being dealt with severely.
  basis: stated
  grounds: Why should you harden your hearts as the Egyptians and Pharaoh
  occurrences:
    - {"occurrence": 1128427, "reference": "1Sa 6:6"}
- observation: 24411
  words: ["harden|H7185"]
  kind: term
  text: In Exo 7:3 the Hiphil imperfect first person is the Lord announcing he will make the heart of Pharaoh hard, set together with multiplying his signs and wonders in Egypt, the two named in one sentence before the plagues begin.
  basis: stated
  grounds: But I will harden; though I multiply my signs and wonders
  occurrences:
    - {"occurrence": 1007384, "reference": "Exo 7:3"}
- observation: 24412
  words: ["harden|H7185"]
  kind: term
  text: In Psa 95:8 the Hiphil with the negative is a prohibition to the worshippers in the second person plural: do not make your hearts hard, anchored to two named places of the wilderness story, Meribah and the day at Massah; it is the text Hebrews later cites.
  basis: stated
  grounds: do not harden your hearts, as at Meribah; the day at Massah in the wilderness
  occurrences:
    - {"occurrence": 1267398, "reference": "Psa 95:8"}
- observation: 24413
  words: ["harden|H7188"]
  kind: term
  text: In Isa 63:17 the Hiphil imperfect second person is addressed to the Lord in a complaint of the people: why do you make our heart hard, paired with making us wander from your ways, and its result named, so that we do not fear you; a plea to return follows.
  basis: stated
  grounds: why do you make us wander from your ways and harden our heart; so that we fear you not
  occurrences:
    - {"occurrence": 1297920, "reference": "Isa 63:17"}

## occurrences_in_no_reading

- occurrence: 1007245
  reference: Exo 14:17
  word: harden|H0589
  readings_in_the_verse: [24408]
- occurrence: 1007247
  reference: Exo 14:17
  word: harden|H2005
  readings_in_the_verse: [24408]
- occurrence: 1008044
  reference: Exo 10:1
  word: hardened|H3588A
  readings_in_the_verse: [24397]
- occurrence: 1128435
  reference: 1Sa 6:6
  word: hardened|H0834A
  readings_in_the_verse: [24396, 24410]

## codes

- G4456: {"surfaces": ["hardened"], "sense_head": "to harden", "meaning_range": "to harden, deaden, make dull; <b>to petrify; to harden;</b>, in NT <b>to harden</b> the feelings, <ref='Jhn.12.40'>Jn. 12:40</ref>; <i>passive</i> <b>to become callous, unimpressible, dull</b> <ref='Mrk.6.52; 8:17'>Mk. 6:52; 8:17</ref>; <ref='Rom.11.7'>Rom. 11:7;</ref> <ref='2Co.3.14'>2Cor. 3:14</ref>*"}
- G4457: {"surfaces": ["hardening"], "sense_head": "hardening", "meaning_range": "hardening, stubbornness; <b>a hardening;</b>, <i>metaphorically</i> <b>hardness</b> of heart, <b>callousness, insensibility, stubbornness</b> <ref='Mrk.3.5'>Mk. 3:5</ref>; <ref='Rom.11.25'>Rom. 11:25;</ref> <ref='Eph.4.18'>Eph. 4:18</ref>*"}
- G4645: {"surfaces": ["harden", "hardened", "hardens"], "sense_head": "to harden", "meaning_range": "to harden (the heart), make obstinate, make stubborn; (<i>passive</i>) to be hardened, become obstinate; <b>to harden;</b>, <i>metaphorically</i> <b>to harden</b> morally, <b>to make stubborn, obstinate</b> <ref='Heb.3.8, 15; 4.7'>Heb. 3:8, 15; 4:7</ref>; as a negation of <greek>ἐλεειν</greek>, <b>to leave to stubbornness and contumacy,</b> <ref='Rom.9.18'>Rom. 9:18;</ref> <i>middle</i> and <i>passive</i> <b>to put on a stubborn frame,</b> <ref='Act.19.9'>Acts 19:9;</ref> <ref='Heb.3.13'>Heb. 3:"}
- H0553: {"surfaces": ["harden", "hardened"], "sense_head": "to strengthen", "meaning_range": "1) to be strong, alert, courageous, brave, stout, bold, solid, hard; 1a) (Qal) to be strong, brave, bold; 1b) (Piel) to strengthen, secure (for oneself), harden (heart), make firm, make obstinate, assure; 1c) (Hithpael) to be determined, to make oneself alert, strengthen oneself, confirm oneself, persist in, prove superior to; 1d) (Hiphil) to exhibit strength, be strong, feel strong"}
- H0589: {"surfaces": ["harden"], "sense_head": "I", "meaning_range": "I (first pers. sing. -usually used for emphasis)"}
- H0834A: {"surfaces": ["hardened"], "sense_head": "which", "meaning_range": "A: 1) (relative part.); 1a) which, who; 1b) that which; 2) (conj); 2a) that (in obj clause); 2b) when; 2c) since; 2d) as; 2e) conditional if; B:  Beth+  1) in (that) which; 2) (adv); 2a) where; 3) (conj); 3a) in that, inasmuch as; 3b) on account of; C:  Mem+ 1) from (or than) that which; 2) from (the place) where; 3) from (the fact) that, since; D: Kaph+; 1) (conj.), according as, as, when; 1a) according to that which, according as, as; 1b) with a causal force: in so far as, since; 1c) with a te"}
- H1961: {"surfaces": ["harden"], "sense_head": "to be", "meaning_range": "1) to be, become, come to pass, exist, happen, fall out; 1a) (Qal); 1a1) ---; 1a1a) to happen, fall out, occur, take place, come about, come to pass; 1a1b) to come about, come to pass; 1a2) to come into being, become; 1a2a) to arise, appear, come; 1a2b) to become; 1a2b1) to become; 1a2b2) to become like; 1a2b3) to be instituted, be established; 1a3) to be; 1a3a) to exist, be in existence; 1a3b) to abide, remain, continue (with word of place or time); 1a3c) to stand, lie, be in, be at, be situate"}
- H2005: {"surfaces": ["harden"], "sense_head": "look!", "meaning_range": "interj; 1) behold, lo, though hypothetical part; 2) if; Aramaic equivalent: <i>hen</i> (הֵן \"look!\" H2006A)"}
- H2388G: {"surfaces": ["harden", "hardened"], "sense_head": "strengthen/support/encourage", "meaning_range": "1) to strengthen, prevail, harden, be strong, become strong, be courageous, be firm, grow firm, be resolute, be sore; 1a) (Qal); 1a1) to be strong, grow strong; 1a1a) to prevail, prevail upon; 1a1b) to be firm, be caught fast, be secure; 1a1c) to press, be urgent; 1a1d) to grow stout, grow rigid, grow hard (bad sense); 1a1e) to be severe, be grievous; 1a2) to strengthen; 1b) (Piel); 1b1) to make strong; 1b2) to restore to strength, give strength; 1b3) to strengthen, sustain, encourage; 1b4) to m"}
- H3513H: {"surfaces": ["harden", "hardened"], "sense_head": "heavy/severe", "meaning_range": "1) to be heavy, be weighty, be grievous, be hard, be rich, be honourable, be glorious, be burdensome, be honoured; 1a) (Qal); 1a1) to be heavy; 1a2) to be heavy, be insensible, be dull; 1a3) to be honoured; 1b) (Niphal); 1b1) to be made heavy, be honoured, enjoy honour, be made abundant; 1b2) to get oneself glory or honour, gain glory; 1c) (Piel); 1c1) to make heavy, make dull, make insensible; 1c2) to make honourable, honour, glorify; 1d) (Pual) to be made honourable, be honoured; 1e) (Hiphil);"}
- H3515: {"surfaces": ["hardened"], "sense_head": "heavy", "meaning_range": "1) heavy, great; 1a) heavy; 1b) massive, abundant, numerous; 1c) heavy, dull; 1d) hard, difficult, burdensome; 1e) very oppressive, numerous, rich"}
- H3588A: {"surfaces": ["hardened"], "sense_head": "for", "meaning_range": "1) that, for, because, when, as though, as, because that, but, then, certainly, except, surely, since; 1a) that; 1a1) yea, indeed; 1b) when (of time); 1b1) when, if, though (with a concessive force); 1c) because, since (causal connection); 1d) but (after negative); 1e) that if, for if, indeed if, for though, but if; 1f) but rather, but; 1g) except that; 1h) only, nevertheless; 1i) surely; 1j) that is; 1k) but if; 1l) for though; 1m) forasmuch as, for therefore"}
- H7185: {"surfaces": ["harden", "hardened"], "sense_head": "to harden", "meaning_range": "1) to be hard, be severe, be fierce, be harsh; 1a) (Qal); 1a1) to be hard, be difficult; 1a2) to be hard, be severe; 1b) (Niphal); 1b1) to be ill-treated; 1b2) to be hard pressed; 1c) (Piel) to have severe labour (of women); 1d) (Hiphil); 1d1) to make difficult, make difficulty; 1d2) to make severe, make burdensome; 1d3) to make hard, make stiff, make stubborn; 1d3a) of obstinacy (fig); 1d4) to show stubbornness"}
- H7188: {"surfaces": ["harden"], "sense_head": "to harden", "meaning_range": "1) to make hard, treat hardly, treat severely; 1a) (Hiphil); 1a1) to make hard, make stubborn; 1a2) to treat hardly, treat roughly"}
- H7280C: {"surfaces": ["hardens"], "sense_head": "to harden", "meaning_range": "to harden"}
- H8631: {"surfaces": ["hardened"], "sense_head": "to grow strong", "meaning_range": "1) to grow strong, be hardened; 1a) (P'al); 1a1) to grow strong, be hardened; 1a2) to grow arrogant (fig); 1b) (Pael) to make strong, make firm, make stringent"}

## older


## measured

- package_chars: 47168
- seconds: 0.08

## How to answer (each item through the Answer command; nothing is written by hand)

- sense: one sense of the subgroup, with the B1 observations it carries. Fields: kind (str), obs_text (text), basis (str), grounds (text), carries (ints), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 4 -Item sense -Set 'kind=...','obs_text=...','basis=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 4 -Item older -Set 'observation=...','action=...','nature=...'

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 4
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 4
Then: Collection-Build.ps1 -Action RecordSenses -Packet 4

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadSenses",
 "collection": "harden",
 "subgroup": "hardening",
 "ledger_id": 2750,
 "senses": [
  {
   "kind": "group",
   "obs_text": "",
   "basis": "read | stated",
   "grounds": "",
   "carries": [],
   "occurrences": []
  }
 ],
 "older": []
}
```
