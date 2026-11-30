# ReadEnrichment -- harden / hardening -- step 1.2 -- packet 5

## What to do

Step 1.2, the enrichment of one subgroup (stage 1, B2): for each sense of step 1.1, what the Strong's codes of its occurrences say. The lexicon is the point of this read. Nothing here says what a sense does for the inner being; that begins at step 3.1.

Read:
- Take one sense at a time (`senses`: its text from step 1.1, its codes, words and occurrences).
- Read the lexicon of each of its codes (`codes`: sense_head, meaning_range, lsj, mounce, related), the three meaning sources read together, none picked and the others dropped.
- Validate the sense against its codes: do the lexicon entries bear out the meaning the sense names? Where they do not, say so in the enrichment; the sense is not changed here.
- Where one surface carries several codes in the sense, read what each code adds.
- An older observation marked `class` matches one of the recurring classes (cfg_setting layer.read_types older_classes): the mark names the action the class usually takes; read it and confirm that action or answer otherwise, with its reason.

Write:
- The items of `enrichments`: one entry for each sense, named by `sense` (the id of its 1.1 observation); every sense has exactly one. The enrichment takes the sense's occurrences.
- kind: enrichment. obs_text: a short definition from the lexicon entries; names the codes that link the sense to its usage and what different codes of one surface add; names verses the sense holds in, as the package writes the references (for example Psa 77:6); concise; never the lexicon copied whole, never a verse restated, never what the sense does for the inner being.
- basis: read, with `grounds`: words copied exactly from the lexicon of a code of the sense (sense_head, meaning_range, lsj or mounce; the record checks them); or stated, where a verse says it.
- Where the lexicon does not bear out the sense, the enrichment says so with its grounds; a missing lexicon entry is named, never filled from memory (RW-11).
- `older`: answer each older observation shown, once: keep (with `nature`), restate (with `nature`, `new_text`, `checked`), merge (with `into`), consume (with `carriers` ["this"] for this answer's enrichments or observation ids, and `mapping`), delete_neither (with `reason`), carry (with `to` 2.1 and `reason`), defer (with `collection`, `nature`, `finding`).
- Where a reading, sense, enrichment or finding holds every occurrence of the row's subject, `occurrences` may be "all": the recorder names them.
- A text with a superlative or universal word (cfg_setting layer.read_types universal_words) is refused unless the item gives 'confirmed_universal=true' and the text says every case was checked (B:36); otherwise word it to what was read.
- Then: stage each answer item with Collection-Build.ps1 -Action Answer -Packet <packet> -Item <item> [-Parent <id>] -Set 'field=value',... (the items and their fields are listed at the end of the view; nothing is written by hand, and a text with ' doubles it: ''); -Action AnswerList -Packet <packet> shows what is still unanswered; -Action CheckAnswer -Packet <packet> lists every problem at once, each with its rule, nothing written; then -Action RecordEnrichment -Packet <packet>. The record refuses the whole answer on any fault and lists every fault.

## Refused when (by rule)

- B:127: (each item is read and said in its own words)
- B:36: a superlative or universal word stands only where every case was checked
- DA-02: belongs to collection; the nodes do not carry the collections
- IB-07: is not marked evidence: an inner-being observation traces to evidence; an observation does not trace itself
- LR-01: is not closed (every row answered
- LR-02: the text names none of them; names its grounds in the words of the verse; are not words of the lexicon entries; are not words of the verses; the data holds no occurrence for this aspect; names the occurrences it is about; names no occurrence (fill occurrences; are already in another sense; are in no sense; has no enrichment (one enrichment; is already enriched by enrichment; no occurrence to adopt for
- LR-03: cannot be recorded as none; none needs its reason
- PC-01: -File is not taken: an answer is written item by item; give the packet of this read; -Packet is the number of a packet; -Packet is required: the number of the packet the read printed; does not exist: give the number the read command printed; is not a step of the layered reading; is not a live subgroup of; no live collection; has no live subgroup; cannot read ;  are required;  is required
- PC-02: -Withdraw takes -AnswerId; the -Set values could not be read; -Set is required: the item's fields; -Item is required: the kind of answer item; a list of numbers separated by commas; a number is required, not; each value is given as 'field=value'; is a map: give each entry as; takes no '.; are not taken by this item; it takes; is not an item of a; give -Parent <; takes no -Parent; it answers: give '; each is required of this item; a replacement is the same item under the same parent; this is answered already (answer; answer (its `command` must be; is a list of {observation, action, reason; the answer holds no ; (fill.senses): at least one; this is not the answer of a read
- PC-03: is not a staged item of packet; is not one the packet offers; nothing written:
  ledger ; not a ledger row of; occurrences that are not occurrences of; is not an older live observation on the occurrences of this row; is not an open old observation of this subgroup; is not a 1.1 sense of subgroup; adopt names a live observation; a deferral names a live collection; has no matching live verse_lexical row; both must be different live observations;  is not an occurrence of ; is not a live observation; is not a live node; does not exist;  is not a ; merge names a live observation to keep; defer names a live collection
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
- RG-21 grain: A word is read per its lettered Strong's code (its grain), never the bare lemma (B:113). The occurrences of a word with several senses are related per grain and never aggregated across grains: related verses are same-grain occurrences.
- RO11 one-row-per-code: One observation per finding, never a duplicate description; a finding applying to several verses or words carries several nodes, each with the word's role in it.
- RW-03 no-duplicates-multi-node: One observation per finding: the same description is never written twice. Applied to another verse, word or scope it gains a node on the existing observation.
- RW-04 concise-verse-specific: Observation text is concise and tied to this verse's content, never a restatement of the word's dictionary sense. A transliteration is never given without its gloss.
- RW-09 reread-builds-on-prior: A re-read includes the observations already recorded for the verse, so the reading sees prior findings and builds on them.
- RW-11 missing-is-named: Missing data in the base extract is named as a gap, never substituted from memory or outside knowledge.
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

2026-11-30T05:03:27Z

## unit

- ledger_id: 2751
- senses: 3
- occurrences: 46
- codes: 16
- older: 0

## prompts


## senses

- sense: 24415
  text: Made unyielding: a heart, spirit or self made firm, heavy or hard so that it holds out against a demand or a person, told with the strength root (Exo 7:13, Exo 14:4, Jos 11:20, 2Ch 36:13, Deu 15:7, Dan 5:20), the weight root (Exo 8:15, Exo 9:7, Exo 7:14, 1Sa 6:6) and the hardness roots (Exo 7:3, Deu 2:30, Job 9:4, Psa 95:8, Isa 63:17, Rom 9:18, Heb 3:8, Heb 3:13); the Lord, the person or no named agent does it, and the verses set it beside refusing to listen, to let go or to turn.
  codes: ["G4645", "H0553", "H0589", "H0834A", "H1961", "H2005", "H2388G", "H3513H", "H3515", "H3588A", "H7185", "H7188", "H8631"]
  words: ["hardened|G4645", "hardened|H0553", "hardened|H0834A", "hardened|H2388G", "hardened|H3513H", "hardened|H3515", "hardened|H3588A", "hardened|H7185", "hardened|H8631", "hardens|G4645", "harden|G4645", "harden|H0553", "harden|H0589", "harden|H1961", "harden|H2005", "harden|H2388G", "harden|H3513H", "harden|H7185", "harden|H7188"]
  occurrences: ["Heb 3:15", "Heb 4:7", "Exo 7:13", "Exo 7:22", "Exo 8:15", "Exo 8:19", "Exo 9:12", "Exo 9:35", "Exo 14:4", "Exo 14:17", "Exo 14:17", "Exo 14:17", "Exo 7:3", "Exo 9:34", "Exo 10:1", "Exo 10:1", "Isa 63:17", "Heb 3:13", "Exo 4:21", "Exo 7:14", "Exo 9:7", "1Sa 6:6", "1Sa 6:6", "1Sa 6:6", "Rom 9:18", "Job 9:4", "Deu 2:30", "Deu 15:7", "2Ch 36:13", "Exo 10:20", "Exo 10:27", "Exo 11:10", "Exo 14:8", "Jos 11:20", "Jos 11:20", "Dan 5:20", "Psa 95:8", "Exo 8:32", "Heb 3:8"]
- sense: 24416
  text: Made dull: hearts or minds made callous and unperceiving, the Greek verb and its noun, set beside not understanding, not perceiving or not seeing (Mar 6:52, Mar 8:17, Joh 12:40, 2Cor 3:14), and said of Israel as a group in part and for a time (Rom 11:7, Rom 11:25); the image is of a callus, a covering that dulls, rather than a will set against a demand.
  codes: ["G4456", "G4457"]
  words: ["hardened|G4456", "hardening|G4457"]
  occurrences: ["2Cor 3:14", "Mar 8:17", "Rom 11:7", "Rom 11:25", "Joh 12:40", "Mar 6:52"]
- sense: 24417
  text: Hardened skin: a literal bodily hardening in Job 7:5, the skin of a sick man crusting and breaking open again, the one occurrence of the subgroup where the word names a physical surface and not a heart, spirit or person.
  codes: ["H7280C"]
  words: ["hardens|H7280C"]
  occurrences: ["Job 7:5"]

## occurrences_in_no_sense


## codes

- G4456: {"surfaces": ["hardened"], "sense_head": "to harden", "meaning_range": "to harden, deaden, make dull; <b>to petrify; to harden;</b>, in NT <b>to harden</b> the feelings, <ref='Jhn.12.40'>Jn. 12:40</ref>; <i>passive</i> <b>to become callous, unimpressible, dull</b> <ref='Mrk.6.52; 8:17'>Mk. 6:52; 8:17</ref>; <ref='Rom.11.7'>Rom. 11:7;</ref> <ref='2Co.3.14'>2Cor. 3:14</ref>*", "lsj": "<b> πωρ-όω</b>, <br /> (from {πῶρος}) <b>petrify</b>, λίθος πεπωρωμένος [<a href=\"javascript:void(0)\" title=\" 2nd-3rd c.AD: Aelianus “De Natura Animalium - Ar.Byzantine Epit.” 10.13. \">Refs 2nd c.AD+</a>]<br /><Level2><b>__II</b></Level2> <b>cause a stone</b> or <b>callus to form</b>:—<i>passive</i>, of <b>a stone forming</b> in the bladder, [<a href=\"javascript:void(0)\" title=\" 5th c.BC: Hippocrates Medicus “Aër.” 9. \">Refs 5th c.BC+</a>]<br /><Level3><b>__II.2</b></Level3> <b>unite fractured bones by a callus</b>, [<a href=\"javascript:void(0)\" title=\" [prev. author] “Fract.” 47 (_passive_), 1st c.AD: Dioscorides (Dioscurides) Medicus 1.70,84\">Refs 1st c.AD+</a>]:—<i>passive</i>, <b>become ", "mounce": "to harden, deaden, make dull", "related": ["G4457 πώρωσις hardening"]}
- G4457: {"surfaces": ["hardening"], "sense_head": "hardening", "meaning_range": "hardening, stubbornness; <b>a hardening;</b>, <i>metaphorically</i> <b>hardness</b> of heart, <b>callousness, insensibility, stubbornness</b> <ref='Mrk.3.5'>Mk. 3:5</ref>; <ref='Rom.11.25'>Rom. 11:25;</ref> <ref='Eph.4.18'>Eph. 4:18</ref>*", "lsj": "<b> πώρ-ωσις</b>, εως, ἡ, <br /> <b>process by which the extremities of fractured bones are reunited by a callus</b>, [<a href=\"javascript:void(0)\" title=\" 5th c.BC: Hippocrates Medicus “περὶ ἀγμῶν” 23 (_plural_), “Art.” 15, 2nd c.AD: Galenus Medicus 1.387. \">Refs 5th c.BC+</a>]<br /><Level2><b>__II</b></Level2> <i>metaphorically</i>, <b>obtuseness, blindness</b>, τῆς καρδίας [<a href=\"javascript:void(0)\" title=\" NT.Mark.3.5, NT.Eph.4.18: _absolutely_, NT.Rom.11.25. \">NT</a>]", "mounce": "hardening, stubbornness", "related": ["G4456 πωρόω to harden"]}
- G4645: {"surfaces": ["harden", "hardened", "hardens"], "sense_head": "to harden", "meaning_range": "to harden (the heart), make obstinate, make stubborn; (<i>passive</i>) to be hardened, become obstinate; <b>to harden;</b>, <i>metaphorically</i> <b>to harden</b> morally, <b>to make stubborn, obstinate</b> <ref='Heb.3.8, 15; 4.7'>Heb. 3:8, 15; 4:7</ref>; as a negation of <greek>ἐλεειν</greek>, <b>to leave to stubbornness and contumacy,</b> <ref='Rom.9.18'>Rom. 9:18;</ref> <i>middle</i> and <i>passive</i> <b>to put on a stubborn frame,</b> <ref='Act.19.9'>Acts 19:9;</ref> <ref='Heb.3.13'>Heb. 3:13</ref>*", "lsj": "<b> σκληρ-ύνω</b>, <br /> <b>harden</b>, opposed to μαλάσσω, [<a href=\"javascript:void(0)\" title=\" 5th c.BC: Hippocrates Medicus “περὶ διαίτης ὀξέων” 45, 4th c.BC: Aristoteles Philosophus “Historia Animalium” 548b23 \">Refs 5th c.BC+</a>]:—<i>passive</i>, with <i>perfect</i> ἐσκλήρυσμαι [<a href=\"javascript:void(0)\" title=\" 5th c.BC: Hippocrates Medicus “περὶ ὑγρῶν χρήσιος” 6, and -υμμαι\">Refs 5th c.BC+</a>], <b>to be hardened, grow hard</b>, [<a href=\"javascript:void(0)\" title=\" [prev. author] “VM” 22, 4th-3rd c.BC: Theophrastus Philosophus “de Lapidibus” 11. \">Refs 4th c.BC+</a>]<br /><Level3><b>__2</b></Level3> <i>metaphorically</i>, σ. τὴν καρδίαν τινός <b>harden</b> his heart, [<a href=\"", "mounce": "to harden (the heart), make obstinate, make stubborn; (<i>passive</i>) to be hardened, become obstinate", "related": ["G4641 σκληροκαρδία hardness of heart", "G4642 σκληρός hard", "G4644 σκληροτράχηλος stiff-necked"]}
- H0553: {"surfaces": ["harden", "hardened"], "sense_head": "to strengthen", "meaning_range": "1) to be strong, alert, courageous, brave, stout, bold, solid, hard; 1a) (Qal) to be strong, brave, bold; 1b) (Piel) to strengthen, secure (for oneself), harden (heart), make firm, make obstinate, assure; 1c) (Hithpael) to be determined, to make oneself alert, strengthen oneself, confirm oneself, persist in, prove superior to; 1d) (Hiphil) to exhibit strength, be strong, feel strong", "lsj": "", "mounce": "", "related": ["H0531 אָמוֹץ Amoz", "H0533 אַמִּיץ strong", "H0554 אָמֹץ strong", "H0555 אֹ֫מֶץ strength", "H0556 אַמְצָה strength", "H0557G אַמְצִי Amzi", "H0557H אַמְצִי Amzi", "H0558G אֲמַצְיָ֫הוּ Amaziah", "H0558H אֲמַצְיָ֫הוּ Amaziah", "H0558I אֲמַצְיָ֫הוּ Amaziah", "H0558J אֲמַצְיָ֫הוּ Amaziah", "H3981 מַאֲמָץ power"]}
- H0589: {"surfaces": ["harden"], "sense_head": "I", "meaning_range": "I (first pers. sing. -usually used for emphasis)", "lsj": "", "mounce": "", "related": ["H0576B אֲנָה me", "H0595 אָֽנֹכִ֫י I"]}
- H0834A: {"surfaces": ["hardened"], "sense_head": "which", "meaning_range": "A: 1) (relative part.); 1a) which, who; 1b) that which; 2) (conj); 2a) that (in obj clause); 2b) when; 2c) since; 2d) as; 2e) conditional if; B:  Beth+  1) in (that) which; 2) (adv); 2a) where; 3) (conj); 3a) in that, inasmuch as; 3b) on account of; C:  Mem+ 1) from (or than) that which; 2) from (the place) where; 3) from (the fact) that, since; D: Kaph+; 1) (conj.), according as, as, when; 1a) according to that which, according as, as; 1b) with a causal force: in so far as, since; 1c) with a temporal force: when", "lsj": "", "mounce": "", "related": [""]}
- H1961: {"surfaces": ["harden"], "sense_head": "to be", "meaning_range": "1) to be, become, come to pass, exist, happen, fall out; 1a) (Qal); 1a1) ---; 1a1a) to happen, fall out, occur, take place, come about, come to pass; 1a1b) to come about, come to pass; 1a2) to come into being, become; 1a2a) to arise, appear, come; 1a2b) to become; 1a2b1) to become; 1a2b2) to become like; 1a2b3) to be instituted, be established; 1a3) to be; 1a3a) to exist, be in existence; 1a3b) to abide, remain, continue (with word of place or time); 1a3c) to stand, lie, be in, be at, be situated (with word of locality); 1a3d) to accompany, be with; 1b) (Niphal); 1b1) to occur, come to pass, be done, be brought about; 1b2) to be done, be finished, be gone", "lsj": "", "mounce": "", "related": ["H1933A הָוָא to fall", "H1933B הָוָה to be"]}
- H2005: {"surfaces": ["harden"], "sense_head": "look!", "meaning_range": "interj; 1) behold, lo, though hypothetical part; 2) if; Aramaic equivalent: <i>hen</i> (הֵן \"look!\" H2006A)", "lsj": "", "mounce": "", "related": ["H2006A הֵן if", "H2006B לָהֵן therefore", "H2008 הֵ֫נָּה here/thus", "H2009 הִנֵּה behold", "H2011G הִנֹּם [Topheth of] Hinnom", "H2011H הִנֹּם [Topheth of son of] Hinnom", "H2012 הֵנַע Hena", "H3860 לָהֵן therefore"]}
- H2388G: {"surfaces": ["harden", "hardened"], "sense_head": "strengthen/support/encourage", "meaning_range": "1) to strengthen, prevail, harden, be strong, become strong, be courageous, be firm, grow firm, be resolute, be sore; 1a) (Qal); 1a1) to be strong, grow strong; 1a1a) to prevail, prevail upon; 1a1b) to be firm, be caught fast, be secure; 1a1c) to press, be urgent; 1a1d) to grow stout, grow rigid, grow hard (bad sense); 1a1e) to be severe, be grievous; 1a2) to strengthen; 1b) (Piel); 1b1) to make strong; 1b2) to restore to strength, give strength; 1b3) to strengthen, sustain, encourage; 1b4) to make strong, make bold, encourage; 1b5) to make firm; 1b6) to make rigid, make hard; 1c) (Hiphil); 1c1) to make strong, strengthen; 1c2) to make firm; 1c3) to display strength; 1c4) to make severe; 1c5", "lsj": "", "mounce": "", "related": ["H2388H חָזַק to strengthen: hold", "H2388I חָזַק to strengthen: ensure", "H2388J חָזַק to strengthen: prevail over", "H2388K חָזַק to strengthen: persevere", "H2389 חָזָק strong", "H2390 חָזֵק stronger", "H2391 חֵ֫זֶק strength", "H2392 חֹ֫זֶק strength", "H2393 חֶזְקָה strength", "H2394 חׇזְקָה force", "H2395 חִזְקִי Hizki", "H2396G חִזְקִיָּהוּ Hezekiah"]}
- H3513H: {"surfaces": ["harden", "hardened"], "sense_head": "heavy/severe", "meaning_range": "1) to be heavy, be weighty, be grievous, be hard, be rich, be honourable, be glorious, be burdensome, be honoured; 1a) (Qal); 1a1) to be heavy; 1a2) to be heavy, be insensible, be dull; 1a3) to be honoured; 1b) (Niphal); 1b1) to be made heavy, be honoured, enjoy honour, be made abundant; 1b2) to get oneself glory or honour, gain glory; 1c) (Piel); 1c1) to make heavy, make dull, make insensible; 1c2) to make honourable, honour, glorify; 1d) (Pual) to be made honourable, be honoured; 1e) (Hiphil); 1e1) to make heavy; 1e2) to make heavy, make dull, make unresponsive; 1e3) to cause to be honoured; 1f) (Hithpael); 1f1) to make oneself heavy, make oneself dense, make oneself numerous; 1f2) to hono", "lsj": "", "mounce": "", "related": ["H3513G כָּבֵד to honor: honour", "H3513I כָּבֵד to honor: many", "H3513J כָּבֵד to honor: dull", "H3514 כֹּ֫בֶד heaviness", "H3515 כָּבֵד heavy", "H3516 כָּבֵד liver", "H3517 כְּבֵדֻת heaviness", "H3519 כָּבוֹד glory", "H3520A כָּבוֹד glorious", "H3520B כְּבוּדָּ֯ה riches"]}
- H3515: {"surfaces": ["hardened"], "sense_head": "heavy", "meaning_range": "1) heavy, great; 1a) heavy; 1b) massive, abundant, numerous; 1c) heavy, dull; 1d) hard, difficult, burdensome; 1e) very oppressive, numerous, rich", "lsj": "", "mounce": "", "related": ["H3513G כָּבֵד to honor: honour", "H3513H כָּבֵד to honor: heavy", "H3513I כָּבֵד to honor: many", "H3513J כָּבֵד to honor: dull", "H3514 כֹּ֫בֶד heaviness", "H3516 כָּבֵד liver", "H3517 כְּבֵדֻת heaviness", "H3519 כָּבוֹד glory", "H3520A כָּבוֹד glorious", "H3520B כְּבוּדָּ֯ה riches"]}
- H3588A: {"surfaces": ["hardened"], "sense_head": "for", "meaning_range": "1) that, for, because, when, as though, as, because that, but, then, certainly, except, surely, since; 1a) that; 1a1) yea, indeed; 1b) when (of time); 1b1) when, if, though (with a concessive force); 1c) because, since (causal connection); 1d) but (after negative); 1e) that if, for if, indeed if, for though, but if; 1f) but rather, but; 1g) except that; 1h) only, nevertheless; 1i) surely; 1j) that is; 1k) but if; 1l) for though; 1m) forasmuch as, for therefore", "lsj": "", "mounce": "", "related": ["H0518A אִם if", "H0518H אִם if: surely no", "H0518I אִם if: surely yes", "H0518J אִם if: until", "H3588B כִּי [אם] that if: except", "H3588C כִּי [עַל כֵּן] for as that: since", "H3589 כִּיד ruin", "H3651A כֵּן right", "H3651C כֵּן so", "H5921A עַל upon", "H5921B [כִּי] עַל [כֵּן] as"]}
- H7185: {"surfaces": ["harden", "hardened"], "sense_head": "to harden", "meaning_range": "1) to be hard, be severe, be fierce, be harsh; 1a) (Qal); 1a1) to be hard, be difficult; 1a2) to be hard, be severe; 1b) (Niphal); 1b1) to be ill-treated; 1b2) to be hard pressed; 1c) (Piel) to have severe labour (of women); 1d) (Hiphil); 1d1) to make difficult, make difficulty; 1d2) to make severe, make burdensome; 1d3) to make hard, make stiff, make stubborn; 1d3a) of obstinacy (fig); 1d4) to show stubbornness", "lsj": "", "mounce": "", "related": ["H4748 מִקְשֶׁה hairstyle", "H7186 קָשֶׁה severe", "H7190 קְשִׁי stubbornness", "H7191 קִשְׁיוֹן Kishion"]}
- H7188: {"surfaces": ["harden"], "sense_head": "to harden", "meaning_range": "1) to make hard, treat hardly, treat severely; 1a) (Hiphil); 1a1) to make hard, make stubborn; 1a2) to treat hardly, treat roughly", "lsj": "", "mounce": "", "related": ["H7189A קֹ֫שֶׁט bow", "H7189B קֹשְׁטְ truth"]}
- H7280C: {"surfaces": ["hardens"], "sense_head": "to harden", "meaning_range": "to harden", "lsj": "", "mounce": "", "related": ["H4771 מַרְגּוֹעַ rest", "H4774 מַרְגֵּעָה repose", "H7280A רָגַע to disturb", "H7280B רָגַע to rest", "H7282 רָגֵעַ restful"]}
- H8631: {"surfaces": ["hardened"], "sense_head": "to grow strong", "meaning_range": "1) to grow strong, be hardened; 1a) (P'al); 1a1) to grow strong, be hardened; 1a2) to grow arrogant (fig); 1b) (Pael) to make strong, make firm, make stringent", "lsj": "", "mounce": "", "related": ["H8624 תַּקִּיף strong", "H8630 תָּקֵף to prevail", "H8632A תְּקָף might", "H8632B תְּקֹף might", "H8651 תְּרַע door", "H8652 תָּרָע doorkeeper", "H8674 תַּתְּנַי Tattenai"]}

## older


## measured

- package_chars: 39171
- seconds: 0.08

## How to answer (each item through the Answer command; nothing is written by hand)

- enrichment: the enrichment of one 1.1 sense, named by its sense. Fields: sense (str), kind (str), obs_text (text), basis (str), grounds (text), occurrences (ids).
  Collection-Build.ps1 -Action Answer -Packet 5 -Item enrichment -Set 'sense=...','kind=...','obs_text=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 5 -Item older -Set 'observation=...','action=...','nature=...'

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 5
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 5
Then: Collection-Build.ps1 -Action RecordEnrichment -Packet 5

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadEnrichment",
 "collection": "harden",
 "subgroup": "hardening",
 "ledger_id": 2751,
 "enrichments": [
  {
   "sense": 24415,
   "kind": "enrichment",
   "obs_text": "",
   "basis": "read | stated",
   "grounds": ""
  },
  {
   "sense": 24416,
   "kind": "enrichment",
   "obs_text": "",
   "basis": "read | stated",
   "grounds": ""
  },
  {
   "sense": 24417,
   "kind": "enrichment",
   "obs_text": "",
   "basis": "read | stated",
   "grounds": ""
  }
 ],
 "older": []
}
```
