# ReadEvidence -- harden / hardening -- step 2.1 -- packet 21

## What to do

The evidence validation (B5) of one subgroup, after its sweep, the gate before 3.1: the code checks of its observations (shown in `code_checks`), and the reading of every evidence observation of the subgroup (its own of S1 to 2.1, and the older ones on its occurrences kept as evidence) for whether it is true, founded and coherent with the others. Inner being is not judged here; the two validations are never run together.

Read:
- Read the code checks first: a failing check names observations to repair (unmarked, no node, a word node missing a column without its reason, a trace to a deleted observation, two of one text, a B1 observation no sense traces, a sense the 2.1 observations on its occurrences do not trace, an older observation left open).
- Take one observation at a time (`observations`, in the order of the steps): its text, basis and grounds against its verses (`verses`) and the observations it traces. Is it true of those verses? Does it say more than they show? Does it contradict another observation of the subgroup?

Write:
- The items of `observations`, one entry for each observation of the package: verdict true, with `why` (what in the verses and the data bears it out); or verdict repair, with `why` (what is wrong) and `actions`: the actions of the validation that repair it (cfg_setting validate.reading actions, each with its parameters, for example {"action": "restate", "oid": id, "new_text": ..., "checked": ..., "reason": ...}, or delete_neither, complete_node, add_trace).
- A repair is checked as it is written; an observation that cannot be made true is deleted with its reason.
- A text with a superlative or universal word (cfg_setting layer.read_types universal_words) is refused unless the item gives 'confirmed_universal=true' and the text says every case was checked (B:36); otherwise word it to what was read.
- Then: stage each answer item with Collection-Build.ps1 -Action Answer -Packet <packet> -Item <item> [-Parent <id>] -Set 'field=value',... (the items and their fields are listed at the end of the view; nothing is written by hand, and a text with ' doubles it: ''); -Action AnswerList -Packet <packet> shows what is still unanswered; -Action CheckAnswer -Packet <packet> lists every problem at once, each with its rule, nothing written; then -Action RecordEvidence -Packet <packet>. The record refuses the whole answer on any fault and lists every fault.

## Refused when (by rule)

- B:127: (each item is read and said in its own words)
- B:36: a superlative or universal word stands only where every case was checked
- DA-02: belongs to collection; the nodes do not carry the collections
- IB-07: is not marked evidence: an inner-being observation traces to evidence; an observation does not trace itself
- LR-01: is not closed (every row answered
- LR-02: names no occurrence (fill occurrences
- PC-01: -File is not taken: an answer is written item by item; give the packet of this read; -Packet is the number of a packet; -Packet is required: the number of the packet the read printed; does not exist: give the number the read command printed; is not a step of the layered reading; is not a live subgroup of; no live collection; has no live subgroup; cannot read ;  are required;  is required
- PC-02: -Withdraw takes -AnswerId; the -Set values could not be read; -Set is required: the item's fields; -Item is required: the kind of answer item; a list of numbers separated by commas; a number is required, not; each value is given as 'field=value'; is a map: give each entry as; takes no '.; are not taken by this item; it takes; is not an item of a; give -Parent <; takes no -Parent; it answers: give '; each is required of this item; a replacement is the same item under the same parent; this is answered already (answer; answer (its `command` must be; is a list of {observation, action, reason; the answer holds no ; answered twice; a true observation takes no action; unknown parameter(s); a sheet is an object; missing parameter(s); this is not the answer of a read
- PC-03: is not a staged item of packet; is not one the packet offers; is not an older live observation on the occurrences of this row; is not an open old observation of this subgroup; not an evidence observation of; a deferral names a live collection; has no matching live verse_lexical row; both must be different live observations;  is not an occurrence of ; is not a live observation; is not a live node; does not exist;  is not a ; merge names a live observation to keep; defer names a live collection
- PC-04: true or false, not; action is one of the validation actions the packet lists; not a value the form allows; basis must be one of; role must be one of; route must be one of; tag must be one of; stage must be one of; nature must be one of; verdict is true or repair; cannot be modified (allowed:; not in live cfg_enum ib_observation; action is one of; names its marker, nature one of; is not an action of the validation
- PC-05: answer the packet the latest read printed; the evidence validation of ; has no open row; its group is retired or missing; has no evidence-validation row; carry names a LATER step of; the loop is for one subgroup at a time; partner collection 
- PC-06: is held by another process;  s, more than 
- PC-07: have no answer items configured; the answer items of the reads are not configured; cfg_setting layer.reading is missing; cfg_setting layer.scan; layer.reading step ; (apply iba/app/migration/archive/; the code is ahead of the config; have no nature in cfg_setting layer.reading; the read names rule(s) not active; is empty: run install_nature; are not ib_observation.tag values;  is missing
- RG-16: a data flag is recorded only at the steps; data_flags is a list of flags
- RW-01: say it in words; needs its reason, in words; say in words what was checked; say what it states that the existing record does not; state the finding the collection is to close; say in words which words it relies on; say in words why the word supports no finding; is the last word node of observation; already holds that occurrence: drop the node instead; its occurrence is on no live node of; carry gives its reason in words
- RW-03: is already live as observation; the same text as; a merge is for the same description
- RW-04: the text says what was found in words; the observation text is missing or under; is a bare negation with no actual content
- RW-13: are still open in the ledger; have no answer in fill.older; its fate is not recorded; is not in the change log of observation; the change log does not show it
- RW-14: the statement used more than
- VA-02: why says, in words,; a repair names the actions
- VA-03: name the carrying observations; the mapping is stated in words; occurrence(s) are on no node of; not carried needs its reason
- VA-04: only an observation that is neither is deleted here; repair those traces first
- VA-05: a deferred observation is marked now

## Limits

- grounds and every reason: characters at least: 10
- observation text: characters at least: 40
- consecutive verse words a text may copy, at most: 7

## The rules

- VA-01 a-sheet-is-one-checked-transaction: A sheet of validation actions is checked whole (every action named, its parameters complete) and written in one transaction: any action the tables refuse refuses the whole sheet and nothing is kept. -Check runs every action and rolls back. Every change is kept in ib_observation_change with its reason (RW-01); nothing is physically deleted.
- VA-02 repair-first-and-every-finding-acted-on: A finding of the validation is repaired first: a wording that is untrue or stronger than its verse is restated and the restatement checked against the base data; a node missing a column is completed, or the reason the data cannot give it is recorded; a duplicate is consolidated; a node is deleted only when another live node carries its occurrence or it supports no finding of its observation. A finding is left open only when a named collection's validation will touch the observation: the deferral to that collection and the finding are recorded, and the check accepts it as deferred. A finding with no named owner is closed in the validation.
- VA-03 consumption-is-verified-before-deletion: An older observation is deleted as consumed only when live observations carry its meaning: every word occurrence of it is on a live node of a carrier or named as not carried with its reason, the mapping is stated in words (what the old says, which carrier states each part), the traces to it are re-pointed or replaced, and the consumption is kept as `consumed_by`. An observation that holds more than one finding is split first.
- VA-04 neither-evidence-nor-inner-being-is-deleted: An observation that is neither evidence nor inner being contributes nothing to the purposes of the observations (researcher, 2026-11-22): it is commented with its reason and the word occurrences no other live observation holds, then deleted. An observation already marked, or one another observation traces, is not deleted this way.
- VA-05 the-marker-follows-content-not-stage: Evidence states what the data are or show, tied to a verse. Inner being states how something works in the inner being, based on evidence, a building block of the stage 5 claims. The marker (ib_observation.nature) follows the content and purpose of the observation, never its stage (RS-04): an observation of any stage may be inner being when it traces to evidence. One that states both is split. The marker is set when the observation is created, by the item that is answered (cfg_setting layer.reading items.<item>.nature); a finding file never sets it; the validation changes it only where the content shows the item's nature does not hold.
- VA-06 evidence-validation-gates-inner-being-validation: The validation runs in two layers, never concurrently: evidence first, then inner being. The inner-being layer is judged only when the evidence layer passes (every in-scope observation marked, none without a live node, no word node missing a required column without its reason, no live trace to a deleted observation, no two of one meaning). A later evidence change reopens only the inner-being rows it touches. In the build this gate is: step 3.1 does not open before the evidence layer passes, and step 3.3 does not close before both layers pass (cfg_setting layer.reading open_gate and closing_gate).
- RW-01 changed-only-by-reading: No observation is changed except by a reading, and every change is recorded with its reason. An observation no longer supported by the verse is soft-deleted, with the reason.
- RW-03 no-duplicates-multi-node: One observation per finding: the same description is never written twice. Applied to another verse, word or scope it gains a node on the existing observation.
- RW-04 concise-verse-specific: Observation text is concise and tied to this verse's content, never a restatement of the word's dictionary sense. A transliteration is never given without its gloss.
- RW-06 resolved-fresh-on-evidence: Verse references are resolved fresh at write time, never taken from the text written. Relations are recorded only on evidence.
- RW-11 missing-is-named: Missing data in the base extract is named as a gap, never substituted from memory or outside knowledge.
- DA-02 a-node-per-occurrence-with-its-surfaces-collection: A node is on one occurrence (verse_lexical_id) and carries the collection of its surface (a supportive node, the collection of the surface it supports); a node already on the observation for the same occurrence is not written twice, and takes the role. A node with no collection to carry, or on a verse out of scope (B:130), is not written and is listed.
- IB-07 inner-being-observations-trace-to-evidence: Every live observation marked inner_being holds at least one live traced node on a live observation marked evidence, or on a live inner-being observation that itself traces to evidence (the trace chain of stage 4: a 3.2 behaviour traces the 3.1 elements it gathers, a 3.3 match the 3.1 and 3.2 observations it comes from; at most three links), unless it is recorded self-evidencing: it quotes its verse in full and holds a word node for every word it relies on. A traced node never points at a deleted observation. A trace points first at existing evidence; an evidence observation is created only when none states the fact and it states what the nodes and the quotation do not. An inner-being observation traced to evidence not yet marked is pending, not failed.
- LR-01 a-step-opens-on-gates-and-derives-its-ledger: A step of the layered reading opens only when the grouping is finished (every surface placed in a subgroup or isolated with its reason, every subgroup holding a surface) and the previous step is closed; with -Subgroup the needs and gates are judged for that subgroup alone (#2538). Step S1 is read after the grouping; step 1.1 needs step S1 closed: every word of the subgroup (surface and lettered Strong's code) answered and validated. Opening derives one ledger row for each aspect the data demands (cfg_setting layer.reading); an aspect the data no longer demands is retired, a new one is added, and a second open changes nothing.
- PC-01 the-command-names-a-live-unit: A read or record command names a live collection, a live subgroup of it where the read is by subgroup, and a step or item the layered reading knows. A command that names one that does not exist is refused and writes nothing.
- PC-02 the-answer-is-the-packet-form: An answer is the output form its read wrote: the `command` of that read; every entry an object, or a list, where the form has one; each field in its place with its type (a key unique in the answer, a text, a reason in words); each item answered once; and at least one entry where the form asks for entries. A file in another shape is refused whole and nothing is written.
- PC-03 names-are-those-the-packet-offers: Every ledger row, occurrence, observation, sense, node, verse and collection an answer names is one the packet offered for this unit, or a key the answer itself defines, and is live in the database. A name outside them is refused.
- PC-04 values-from-the-allowed-lists: Every coded value of an answer (kind, basis, item, part, role, route, mode, polarity, flag type, disposition, verdict, action, nature, stage, status) is one of the values the configuration allows for it (cfg_enum, cfg_setting layer.reading, reading.observation_items, validate.reading), as the packet lists them. Any other value is refused.
- PC-05 the-unit-is-at-its-step: A read or record runs only where the ledger has its unit at that step: the row open, or answered and not yet validated, and the steps before it closed (S1 before 1.1; the 2.1 rows before the sweep; the sweep before the evidence validation; its gate before 3.1; every subgroup through 3.1 before 3.2). Out of order it is refused, and the message names what comes first.
- PC-06 within-the-configured-limits: A read writes its packet within the time and size the configuration sets (cfg_setting layer.read_types: limits, package_max_chars, read_max_seconds). A read that would exceed them is refused, nothing is written, and the limit is named.
- PC-07 the-config-the-code-needs-is-present: The code of the reading runs only where the configuration it reads is in place (the settings, steps, items, natures, enums and rules it names). Where the code is ahead of the configuration, the command is refused and names what is missing.
- RW-13 older-observations-answered-at-record: Every older live observation with a live node on an occurrence of the row (a stage that is not the build's own) is answered in fill.older when the row is recorded, once: keep or restate (each with its marker), merge into a named observation, consume (live observations carry its meaning, stated in words, verified before it is deleted), delete as neither (comment first), or defer to a named collection (marked now; only the finding is left to that collection). An observation already marked by the validation, answered in a build or deferred is not asked again. A new observation whose text equals that of another live observation of the collection is refused, the other named. LayerCheck re-derives both from the tables. The end state of a collection's build is that every observation of its scope is marked and fixed or deleted, every word node complete or with its reason, and each deferral owned by a named collection.
- RW-14 every-lookup-is-pinpointed: A lookup of related data in the build or the validation is by an indexed column and takes a chunk of ids (cfg_setting layer.scan chunk); none runs once for each item of a list, and a statement that uses more work than layer.scan max_vm_ops is stopped and named, nothing written (lib/scanguard.py). The tests refuse a statement of the build whose query plan scans a table (layer.scan scan_ok lists the temporary tables a statement may scan).
- B:127 collection-taken-through-whole-path-with-researcher: The unit of study is the collection. Each collection taken up in the study goes through the whole path: observations, claims, narration (the narrative's chapter 10 is built by collection). Claude reads the evidence and decides in the majority of cases, the researcher scrutinises Claude's judgement and decides what the evidence cannot settle (collection-reading-runs-in-layers); Claude prepares and presents the aspects of the synergy and analysis in a form the researcher can digest, and records everything faithfully and completely in the database so that every step is traceable. No bulk or one-shot analysis, by Claude or by a model on the Ollama server, is used to produce the study result: the nuances of the base data are too varied and interwoven to be reduced to a narrow band. Item-by-item roles written in one pass, templated observation text and sense groups assigned by pattern are not a substitute for reading and articulating each discovery (for example what is sought, what is found or not found, why and when). Engagement of a collection (Engagement.ps1) is a preparatory step inside this path, not the result.
- B:36 no-unsubstantiated-superlatives: A superlative claim ('most', 'clearest', 'strongest', and similar) is not written unless every candidate was actually checked against it — an unverified superlative is exactly the kind of unearned-confidence claim `inferential-not-confirmed` already forbids, made concrete.
- LR-02 nodes-are-built-from-the-data: The nodes of a layer observation are the occurrences the aspect demands (a word's occurrences, the group's occurrences, the partner's occurrences in the verses they share), written by the recorder with the collection and the subgroup of each surface; they are never typed. An item answered by senses (word-sense) names, for each sense, the occurrences it holds for, and together the senses cover every occurrence; the recorder checks them against the data. The interpretation is the observation text, founded in what the evidence shows (basis stated or read, B:131) and tied to its verses (the text names them and does not restate them): the items of every step (S1, 1.1, 1.2, 2.1) state what the dictionary, the verses and the stored structure show of a word and never what a word does for the inner being; their nodes carry the role lexical and no route. The whole file is checked and written in one transaction; any problem refuses all of it. A row answered again withdraws its earlier observations with the reason. The one exception is a data flag (item data_flag at S1 and 2.1, tag data-error, RG-16): it states an error in the stored data, not a reading of the word, so its occurrences also stand in the row's readings and it is not counted among them (#2637 C8, researcher 2026-11-30).
- RG-16 homonym-and-data-error: A word that is only a homonym or a name, with no meaningful context, is recorded as such (tag no-human-context) and left. Data errors found while reading are flagged (tag data-error), not fixed in the reading. At S1 and 2.1 the flag is the answer item data_flag of the row it is seen in (cfg_setting layer.reading data_flag); at 3.1 it is a flag finding.

## item

evidence-validation

## made

2026-11-30T05:28:06Z

## batch

- observations: 40
- left_after_this: 38
- evidence_in_scope: 160
- observations_in_scope: 166

## code_checks

- passes: true
- findings: {"unmarked": [], "no_node": [], "word_missing": [], "traced_dead": [], "duplicate_text": [], "b1_not_traced_by_a_sense": [], "sense_not_traced_by_2_1": [], "older_open": []}

## observations

- observation: 24468
  step: 2.1
  item: pairing
  kind: pairing
  text: In Rom 9:18 has mercy (G1653) stands four places before hardens as the first half of a balanced sentence, joined by and, each with the same object, whomever he wills: having mercy and hardening are set as the two things God does.
  basis: read
  grounds: So then he has mercy on whomever he wills
  traces: [24415]
  verses: ["Rom 9:18"]
  the verses, with their stored structure:
    - Rom 9:18: So then he has mercy on whomever he wills, and he hardens whomever he wills.
- observation: 24469
  step: 2.1
  item: pairing
  kind: pairing
  text: In Exo 7:13, Exo 7:22, Exo 8:15, Exo 8:19 and Exo 9:12 listen (H8085G) stands two to four places after the hardening, negated in each of the five, in the next clause joined by and: the heart is hardened and he would not listen. The pair recurs across these plague verses in the same order. WordNet gives no control for this pairing.
  basis: read
  grounds: and he would not listen to them; and he did not listen to them
  traces: [24415]
  verses: ["Exo 7:13", "Exo 7:22", "Exo 8:15", "Exo 8:19", "Exo 9:12"]
  the verses, with their stored structure:
    - Exo 7:13: Still Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 7:22: But the magicians of Egypt did the same by their secret arts. So Pharaoh’s heart remained hardened, and he would not listen to them, as the Lord had said.
    - Exo 8:15: But when Pharaoh saw that there was a respite, he hardened his heart and would not listen to them, as the Lord had said.
    - Exo 8:19: Then the magicians said to Pharaoh, “ This is the finger of God.” But Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 9:12: But the Lord hardened the heart of Pharaoh, and he did not listen to them, as the Lord had spoken to Moses.
- observation: 24470
  step: 2.1
  item: pairing
  kind: pairing
  text: In Heb 3:15 and Heb 4:7 hear (G0191) stands four places before harden, in a condition, if you hear his voice: hearing comes first and the prohibition against hardening follows it, the reverse of the Exodus order where not listening follows the hardening.
  basis: read
  grounds: if you hear his voice, do not harden your hearts
  traces: [24415]
  verses: ["Heb 3:15", "Heb 4:7"]
  the verses, with their stored structure:
    - Heb 3:15: As it is said, “ Today, if you hear his voice, do not harden your hearts as in the rebellion.”
    - Heb 4:7: again he appoints a certain day, “ Today,” saying through David so long afterward, in the words already quoted, “ Today, if you hear his voice, do not harden your hearts.”
- observation: 24471
  step: 2.1
  item: pairing
  kind: pairing
  text: Heart as the object of the hardening verb, one or two places after it and often carrying the object marker H0853 on the same surface: in the Exodus verses where the Lord or Pharaoh is the hardener (Exo 4:21 to Exo 14:17), with two hearts in Exo 10:1 (his and his servants), and in Deu 15:7, Jos 11:20, 1Sa 6:6, 2Ch 36:13, Psa 95:8, Isa 63:17, Heb 3:8, Heb 3:15 and Heb 4:7. The Hebrew codes are H3820A and H3824, the Greek G2588.
  basis: read
  grounds: But I will harden his heart; do not harden your hearts
  traces: [24415]
  verses: ["1Sa 6:6", "2Ch 36:13", "Deu 15:7", "Exo 10:1", "Exo 10:20", "Exo 10:27", "Exo 11:10", "Exo 14:17", "Exo 14:4", "Exo 14:8", "Exo 4:21", "Exo 7:3", "Exo 8:15", "Exo 8:32", "Exo 9:12", "Exo 9:34", "Heb 3:15", "Heb 3:8", "Heb 4:7", "Isa 63:17", "Jos 11:20", "Psa 95:8"]
  the verses, with their stored structure:
    - 1Sa 6:6: Why should you harden your hearts as the Egyptians and Pharaoh hardened their hearts? After he had dealt severely with them, did they not send the people away, and they departed?
    - 2Ch 36:13: He also rebelled against King Nebuchadnezzar, who had made him swear by God. He stiffened his neck and hardened his heart against turning to the Lord, the God of Israel.
    - Deu 15:7: “ If among you, one of your brothers should become poor, in any of your towns within your land that the Lord your God is giving you, you shall not harden your heart or shut your hand against your poor brother,
    - Exo 10:1: Then the Lord said to Moses, “ Go in to Pharaoh, for I have hardened his heart and the heart of his servants, that I may show these signs of mine among them,
    - Exo 10:20: But the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go.
    - Exo 10:27: But the Lord hardened Pharaoh’s heart, and he would not let them go.
    - Exo 11:10: Moses and Aaron did all these wonders before Pharaoh, and the Lord hardened Pharaoh’s heart, and he did not let the people of Israel go out of his land.
    - Exo 14:17: And I will harden the hearts of the Egyptians so that they shall go in after them, and I will get glory over Pharaoh and all his host, his chariots, and his horsemen.
    - Exo 14:4: And I will harden Pharaoh’s heart, and he will pursue them, and I will get glory over Pharaoh and all his host, and the Egyptians shall know that I am the Lord.” And they did so.
    - Exo 14:8: And the Lord hardened the heart of Pharaoh king of Egypt, and he pursued the people of Israel while the people of Israel were going out defiantly.
    - Exo 4:21: And the Lord said to Moses, “ When you go back to Egypt, see that you do before Pharaoh all the miracles that I have put in your power. But I will harden his heart, so that he will not let the people go.
    - Exo 7:3: But I will harden Pharaoh’s heart, and though I multiply my signs and wonders in the land of Egypt,
    - Exo 8:15: But when Pharaoh saw that there was a respite, he hardened his heart and would not listen to them, as the Lord had said.
    - Exo 8:32: But Pharaoh hardened his heart this time also, and did not let the people go.
    - Exo 9:12: But the Lord hardened the heart of Pharaoh, and he did not listen to them, as the Lord had spoken to Moses.
    - Exo 9:34: But when Pharaoh saw that the rain and the hail and the thunder had ceased, he sinned yet again and hardened his heart, he and his servants.
    - Heb 3:15: As it is said, “ Today, if you hear his voice, do not harden your hearts as in the rebellion.”
    - Heb 3:8: do not harden your hearts as in the rebellion, on the day of testing in the wilderness,
    - Heb 4:7: again he appoints a certain day, “ Today,” saying through David so long afterward, in the words already quoted, “ Today, if you hear his voice, do not harden your hearts.”
    - Isa 63:17: O Lord, why do you make us wander from your ways and harden our heart, so that we fear you not? Return for the sake of your servants, the tribes of your heritage.
    - Jos 11:20: For it was the Lord’s doing to harden their hearts that they should come against Israel in battle, in order that they should be devoted to destruction and should receive no mercy but be destroyed, just as the Lord commanded Moses.
    - Psa 95:8: do not harden your hearts, as at Meribah, as on the day at Massah in the wilderness,
- observation: 24472
  step: 2.1
  item: pairing
  kind: pairing
  text: Heart as the subject, standing one or two places before the hardening: in Exo 7:13, Exo 7:14, Exo 7:22, Exo 8:19, Exo 9:7 and Exo 9:35 the heart of Pharaoh is the subject of an intransitive verb or a predicate adjective; in Mar 6:52 and Mar 8:17 the hearts of the disciples, and in 2Cor 3:14 their minds (G3540), are the subject of the passive.
  basis: read
  grounds: So the heart of Pharaoh was hardened; but their hearts were hardened
  traces: [24415, 24416]
  verses: ["2Cor 3:14", "Exo 7:13", "Exo 7:14", "Exo 7:22", "Exo 8:19", "Exo 9:35", "Exo 9:7", "Mar 6:52", "Mar 8:17"]
  the verses, with their stored structure:
    - 2Cor 3:14: But their minds were hardened. For to this day, when they read the old covenant, that same veil remains unlifted, because only through Christ is it taken away.
    - Exo 7:13: Still Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 7:14: Then the Lord said to Moses, “ Pharaoh’s heart is hardened; he refuses to let the people go.
    - Exo 7:22: But the magicians of Egypt did the same by their secret arts. So Pharaoh’s heart remained hardened, and he would not listen to them, as the Lord had said.
    - Exo 8:19: Then the magicians said to Pharaoh, “ This is the finger of God.” But Pharaoh’s heart was hardened, and he would not listen to them, as the Lord had said.
    - Exo 9:35: So the heart of Pharaoh was hardened, and he did not let the people of Israel go, just as the Lord had spoken through Moses.
    - Exo 9:7: And Pharaoh sent, and behold, not one of the livestock of Israel was dead. But the heart of Pharaoh was hardened, and he did not let the people go.
    - Mar 6:52: for they did not understand about the loaves, but their hearts were hardened.
    - Mar 8:17: And Jesus, aware of this, said to them, “ Why are you discussing the fact that you have no bread? Do you not yet perceive or understand? Are your hearts hardened?
- observation: 24473
  step: 2.1
  item: pairing
  kind: pairing
  text: Heart paired with spirit, the hardening falling on the spirit: in Deu 2:30 the spirit is the object of hardened and the heart (H3824), two places after, is the object of the companion verb made obstinate; in Dan 5:20 the heart (Aramaic H3825), three places before, is the subject of lifted up and the spirit the subject of hardened.
  basis: read
  grounds: hardened his spirit and made his heart obstinate; his heart was lifted up and his spirit was hardened
  traces: [24415]
  verses: ["Dan 5:20", "Deu 2:30"]
  the verses, with their stored structure:
    - Dan 5:20: But when his heart was lifted up and his spirit was hardened so that he dealt proudly, he was brought down from his kingly throne, and his glory was taken from him.
    - Deu 2:30: But Sihon the king of Heshbon would not let us pass by him, for the Lord your God hardened his spirit and made his heart obstinate, that he might give him into your hand, as he is this day.
- observation: 24474
  step: 2.1
  item: pairing
  kind: pairing
  text: In Job 9:4 the heart (H3824) stands three places before hardened but belongs to God, wise in heart; the one who hardened himself has no organ named, so the heart in the verse is not the object of the hardening.
  basis: read
  grounds: He is wise in heart and mighty in strength
  traces: [24415]
  verses: ["Job 9:4"]
  the verses, with their stored structure:
    - Job 9:4: He is wise in heart and mighty in strength — who has hardened himself against him, and succeeded?—
- observation: 24475
  step: 2.1
  item: pairing
  kind: pairing
  text: In Joh 12:40 heart (G2588) stands twice: two places after hardened as its object, and eight places after it in the purpose clause as the organ of understanding, lest they understand with their heart; the same heart is what is hardened and what would understand.
  basis: read
  grounds: and hardened their heart; and understand with their heart
  traces: [24416]
  verses: ["Joh 12:40"]
  the verses, with their stored structure:
    - Joh 12:40: “He has blinded their eyes and hardened their heart, lest they see with their eyes, and understand with their heart, and turn, and I would heal them.”
- observation: 24476
  step: 2.1
  item: pairing
  kind: pairing
  text: In Isa 63:17 heritage (H5159) closes the verse nine places after harden, in the plea that follows the complaint: the Lord is asked to return for his servants, the tribes that belong to him as his heritage. It names the bond the people appeal to against the hardening they lament. WordNet gives no control for this pairing.
  basis: read
  grounds: the tribes of your heritage
  traces: [24415]
  verses: ["Isa 63:17"]
  the verses, with their stored structure:
    - Isa 63:17: O Lord, why do you make us wander from your ways and harden our heart, so that we fear you not? Return for the sake of your servants, the tribes of your heritage.
- observation: 24477
  step: 2.1
  item: pairing
  kind: pairing
  text: In Rom 11:25 the word stored as partial (G3313, part, in a genitive phrase) stands right before the noun hardening and limits it: the hardening has come on Israel in part. The partner collection gathers it under impartial, but here it is the noun part, not a word of fairness. WordNet gives no control for this pairing.
  basis: read
  grounds: a partial hardening has come upon Israel
  traces: [24416]
  verses: ["Rom 11:25"]
  the verses, with their stored structure:
    - Rom 11:25: Lest you be wise in your own sight, I do not want you to be unaware of this mystery, brothers: a partial hardening has come upon Israel, until the fullness of the Gentiles has come in.
- observation: 24478
  step: 2.1
  item: pairing
  kind: pairing
  text: In Mar 8:17 and Rom 11:25 the knowing word belongs to the speaker or the readers and not to the hardened: in Mar 8:17 aware (G1097) is Jesus perceiving the discussion, sixteen places before; in Rom 11:25 be unaware (G0050, negated) is what Paul does not want for the brothers, five places before the noun.
  basis: read
  grounds: And Jesus, aware of this, said to them; I do not want you to be unaware
  traces: [24416]
  verses: ["Mar 8:17", "Rom 11:25"]
  the verses, with their stored structure:
    - Mar 8:17: And Jesus, aware of this, said to them, “ Why are you discussing the fact that you have no bread? Do you not yet perceive or understand? Are your hearts hardened?
    - Rom 11:25: Lest you be wise in your own sight, I do not want you to be unaware of this mystery, brothers: a partial hardening has come upon Israel, until the fullness of the Gentiles has come in.
- observation: 24479
  step: 2.1
  item: pairing
  kind: pairing
  text: In Exo 14:4 know (H3045) stands nine places after harden, at the end of the chain the Lord announces: harden, pursue, get glory, and then the Egyptians coming to know who he is. The knowing belongs to the Egyptians and is set as the outcome of the hardening.
  basis: read
  grounds: and the Egyptians shall know that I am the Lord
  traces: [24415]
  verses: ["Exo 14:4"]
  the verses, with their stored structure:
    - Exo 14:4: And I will harden Pharaoh’s heart, and he will pursue them, and I will get glory over Pharaoh and all his host, and the Egyptians shall know that I am the Lord.” And they did so.
- observation: 24480
  step: 2.1
  item: pairing
  kind: pairing
  text: In Exo 9:7 dead (H4191, negated by not one) stands three places before hardened: what Pharaoh learned when he sent, that none of the livestock of Israel had died, is told just before his heart became heavy. WordNet gives no control for this pairing.
  basis: read
  grounds: not one of the livestock of Israel was dead
  traces: [24415]
  verses: ["Exo 9:7"]
  the verses, with their stored structure:
    - Exo 9:7: And Pharaoh sent, and behold, not one of the livestock of Israel was dead. But the heart of Pharaoh was hardened, and he did not let the people go.
- observation: 24481
  step: 2.1
  item: pairing
  kind: pairing
  text: In Dan 5:20 glory (H3367) stands six places after hardened, as the object of taken from him in the last clause: the glory of the king is what is removed at the end of the sequence that the hardened spirit begins. WordNet gives no control for this pairing.
  basis: read
  grounds: and his glory was taken from him
  traces: [24415]
  verses: ["Dan 5:20"]
  the verses, with their stored structure:
    - Dan 5:20: But when his heart was lifted up and his spirit was hardened so that he dealt proudly, he was brought down from his kingly throne, and his glory was taken from him.
- observation: 24482
  step: 2.1
  item: pairing
  kind: pairing
  text: In Job 9:4 mighty (H0533) and strength (H3581B) stand two and one places before hardened and describe God, mighty in strength; the one who hardened himself against him is set against that strength in the rhetorical question. WordNet gives no control for this pairing.
  basis: read
  grounds: and mighty in strength; who has hardened himself against him
  traces: [24415]
  verses: ["Job 9:4"]
  the verses, with their stored structure:
    - Job 9:4: He is wise in heart and mighty in strength — who has hardened himself against him, and succeeded?—
- observation: 24483
  step: 2.1
  item: pairing
  kind: pairing
  text: In Exo 9:34 ceased (H2308, with the connective stored on it) stands three places before hardened, in what Pharaoh saw: the rain, hail and thunder had stopped; the stopping of the plague is told just before he sinned again and made his heart heavy.
  basis: read
  grounds: the rain and the hail and the thunder had ceased
  traces: [24415]
  verses: ["Exo 9:34"]
  the verses, with their stored structure:
    - Exo 9:34: But when Pharaoh saw that the rain and the hail and the thunder had ceased, he sinned yet again and hardened his heart, he and his servants.
- observation: 24484
  step: 2.1
  item: pairing
  kind: pairing
  text: In Rom 11:7 the partner word is rest (G3062), right before hardened as its subject, meaning the remainder, those of Israel who were not the elect; it is not a word of quiet or stopping, though the partner collection gathers it.
  basis: read
  grounds: but the rest were hardened
  traces: [24416]
  verses: ["Rom 11:7"]
  the verses, with their stored structure:
    - Rom 11:7: What then? Israel failed to obtain what it was seeking. The elect obtained it, but the rest were hardened,
- observation: 24485
  step: 2.1
  item: pairing
  kind: pairing
  text: In 2Cor 3:14 remains (G3306) stands eleven places after hardened, said of the veil that stays in place when the old covenant is read; the hardened minds and the veil that remains are set side by side, the first explained by the second with for.
  basis: read
  grounds: that same veil remains unlifted
  traces: [24416]
  verses: ["2Cor 3:14"]
  the verses, with their stored structure:
    - 2Cor 3:14: But their minds were hardened. For to this day, when they read the old covenant, that same veil remains unlifted, because only through Christ is it taken away.
- observation: 24486
  step: 2.1
  item: pairing
  kind: pairing
  text: In Exo 7:14 refuses (H3985, Piel) stands right after the adjective hardened with no connective between the clauses: the heavy heart is stated, then he refuses to let the people go; the two clauses stand side by side in the speech of the Lord. WordNet gives no control for this pairing.
  basis: read
  grounds: he refuses to let the people go
  traces: [24415]
  verses: ["Exo 7:14"]
  the verses, with their stored structure:
    - Exo 7:14: Then the Lord said to Moses, “ Pharaoh’s heart is hardened; he refuses to let the people go.
- observation: 24487
  step: 2.1
  item: pairing
  kind: pairing
  text: In Deu 15:7 shut (H7092) stands two places after harden, joined by or and under the same negation: making the heart firm and closing the hand are forbidden together; heart and hand are paired, the inner refusal and the outward one, toward the same poor brother. WordNet gives no control for this pairing.
  basis: read
  grounds: or shut your hand against your poor brother
  traces: [24415]
  verses: ["Deu 15:7"]
  the verses, with their stored structure:
    - Deu 15:7: “ If among you, one of your brothers should become poor, in any of your towns within your land that the Lord your God is giving you, you shall not harden your heart or shut your hand against your poor brother,
- observation: 24488
  step: 2.1
  item: pairing
  kind: pairing
  text: In Dan 5:20 dealt proudly (H2103, Aphel infinitive with to) stands right after hardened and gives its result: his spirit grew hard so as to act with arrogance. It is the one verse of the subgroup where a word of pride follows the hardening directly. WordNet gives no control for this pairing.
  basis: read
  grounds: his spirit was hardened so that he dealt proudly
  traces: [24415]
  verses: ["Dan 5:20"]
  the verses, with their stored structure:
    - Dan 5:20: But when his heart was lifted up and his spirit was hardened so that he dealt proudly, he was brought down from his kingly throne, and his glory was taken from him.
- observation: 24489
  step: 2.1
  item: pairing
  kind: pairing
  text: In 2Ch 36:13 rebelled (H4775) opens the verse, eight places before hardened: the revolt against the Babylonian king, to whom he had sworn an oath by God, comes first, and then the stiffened neck and the hardened heart against turning to the Lord. WordNet gives no control for this pairing.
  basis: read
  grounds: He also rebelled against King Nebuchadnezzar
  traces: [24415]
  verses: ["2Ch 36:13"]
  the verses, with their stored structure:
    - 2Ch 36:13: He also rebelled against King Nebuchadnezzar, who had made him swear by God. He stiffened his neck and hardened his heart against turning to the Lord, the God of Israel.
- observation: 24490
  step: 2.1
  item: pairing
  kind: pairing
  text: In 2Cor 3:14 old (G3820) stands seven places after hardened and qualifies covenant, the old covenant that is read with the veil still over it; the partner collection gathers it under refresh, but here it is the adjective of age, not of renewal. WordNet gives no control for this pairing.
  basis: read
  grounds: when they read the old covenant
  traces: [24416]
  verses: ["2Cor 3:14"]
  the verses, with their stored structure:
    - 2Cor 3:14: But their minds were hardened. For to this day, when they read the old covenant, that same veil remains unlifted, because only through Christ is it taken away.
- observation: 24491
  step: 2.1
  item: pairing
  kind: pairing
  text: In Isa 63:17 return (H7725G, Qal imperative) stands four places after harden and opens the plea: having asked why the Lord hardens, the people ask him to turn back for the sake of his servants. The return asked is the Lord turning, not the people. WordNet gives no control for this pairing.
  basis: read
  grounds: Return for the sake of your servants
  traces: [24415]
  verses: ["Isa 63:17"]
  the verses, with their stored structure:
    - Isa 63:17: O Lord, why do you make us wander from your ways and harden our heart, so that we fear you not? Return for the sake of your servants, the tribes of your heritage.
- observation: 24492
  step: 2.1
  item: pairing
  kind: pairing
  text: In Deu 15:7 poor (H0034) stands twice: nine places before harden, in the condition of the brother who becomes poor, and five places after, qualifying the brother against whom the heart is not to be made firm. The poverty of the brother frames the command on both sides. WordNet gives no control for this pairing.
  basis: read
  grounds: one of your brothers should become poor; against your poor brother
  traces: [24415]
  verses: ["Deu 15:7"]
  the verses, with their stored structure:
    - Deu 15:7: “ If among you, one of your brothers should become poor, in any of your towns within your land that the Lord your God is giving you, you shall not harden your heart or shut your hand against your poor brother,
- observation: 24493
  step: 2.1
  item: pairing
  kind: pairing
  text: In Joh 12:40 heal (G2390, future, first person) closes the verse twelve places after hardened: it is the last link of the chain the hardening prevents, see, understand, turn, and I would heal them; the healing is the speaker's, cut off with the rest by the purpose clause. WordNet gives no control for this pairing.
  basis: read
  grounds: and turn, and I would heal them
  traces: [24416]
  verses: ["Joh 12:40"]
  the verses, with their stored structure:
    - Joh 12:40: “He has blinded their eyes and hardened their heart, lest they see with their eyes, and understand with their heart, and turn, and I would heal them.”
- observation: 24494
  step: 2.1
  item: pairing
  kind: pairing
  text: In Rom 11:7 seeking (G1934, present) stands six places before hardened, in the first sentence, as what Israel pursued without reaching it; then the elect reach it and the rest are hardened. The seeking belongs to Israel as a whole, the hardening to the rest. WordNet gives no control for this pairing.
  basis: read
  grounds: Israel failed to obtain what it was seeking
  traces: [24416]
  verses: ["Rom 11:7"]
  the verses, with their stored structure:
    - Rom 11:7: What then? Israel failed to obtain what it was seeking. The elect obtained it, but the rest were hardened,
- observation: 24495
  step: 2.1
  item: pairing
  kind: pairing
  text: In Exo 4:21 do (H6213A) stands nine places before harden, in the charge to Moses to perform the miracles before Pharaoh; the hardening follows, opened by the Lord as I, so the wonders Moses does and the heart the Lord hardens are set in one speech. WordNet gives no control for this pairing.
  basis: read
  grounds: see that you do before Pharaoh all the miracles
  traces: [24415]
  verses: ["Exo 4:21"]
  the verses, with their stored structure:
    - Exo 4:21: And the Lord said to Moses, “ When you go back to Egypt, see that you do before Pharaoh all the miracles that I have put in your power. But I will harden his heart, so that he will not let the people go.
- observation: 24496
  step: 2.1
  item: pairing
  kind: pairing
  text: In Deu 2:30 give (H5414G) stands five places after hardened, in the purpose clause: the hardening was so that the Lord might give Sihon into the hand of Israel. In Deu 15:7 giving stands two places before harden, said of the land the Lord is giving. The same verb frames the hardening as its purpose in one verse and as the setting of the command in the other.
  basis: read
  grounds: that he might give him into your hand; that the Lord your God is giving you
  traces: [24415]
  verses: ["Deu 15:7", "Deu 2:30"]
  the verses, with their stored structure:
    - Deu 15:7: “ If among you, one of your brothers should become poor, in any of your towns within your land that the Lord your God is giving you, you shall not harden your heart or shut your hand against your poor brother,
    - Deu 2:30: But Sihon the king of Heshbon would not let us pass by him, for the Lord your God hardened his spirit and made his heart obstinate, that he might give him into your hand, as he is this day.
- observation: 24497
  step: 2.1
  item: pairing
  kind: pairing
  text: In Job 7:5 breaks out (H3988B) stands right after hardens, both said of the skin of Job: it crusts over and then runs again. The two verbs give one bodily cycle of the sore. WordNet gives no control for this pairing.
  basis: read
  grounds: my skin hardens, then breaks out afresh
  traces: [24417]
  verses: ["Job 7:5"]
  the verses, with their stored structure:
    - Job 7:5: My flesh is clothed with worms and dirt; my skin hardens, then breaks out afresh.
- observation: 24498
  step: 2.1
  item: pairing
  kind: pairing
  text: Sin stands beside the hardening on either side in two verses: in Exo 9:34 sinned (H2398, infinitive with to and again) comes two places before hardened, the two joined as one renewed act of Pharaoh; in Heb 3:13 sin (G0266) comes two places after hardened, as the genitive of the deceitfulness that is its means. WordNet gives no control for this pairing.
  basis: read
  grounds: he sinned yet again and hardened his heart; by the deceitfulness of sin
  traces: [24415]
  verses: ["Exo 9:34", "Heb 3:13"]
  the verses, with their stored structure:
    - Exo 9:34: But when Pharaoh saw that the rain and the hail and the thunder had ceased, he sinned yet again and hardened his heart, he and his servants.
    - Heb 3:13: But exhort one another every day, as long as it is called “ today,” that none of you may be hardened by the deceitfulness of sin.
- observation: 24499
  step: 2.1
  item: pairing
  kind: pairing
  text: In Dan 5:20 taken (H5709) stands seven places after hardened, his glory removed from him at the end of the fall; in Rom 11:7 obtain (G2013) stands eight places before, negated, Israel not obtaining what it sought. One verse ends with something taken away, the other begins with something not gained. WordNet gives no control for this pairing.
  basis: read
  grounds: and his glory was taken from him; Israel failed to obtain what it was seeking
  traces: [24415, 24416]
  verses: ["Dan 5:20", "Rom 11:7"]
  the verses, with their stored structure:
    - Dan 5:20: But when his heart was lifted up and his spirit was hardened so that he dealt proudly, he was brought down from his kingly throne, and his glory was taken from him.
    - Rom 11:7: What then? Israel failed to obtain what it was seeking. The elect obtained it, but the rest were hardened,
- observation: 24500
  step: 2.1
  item: pairing
  kind: pairing
  text: In Exo 14:4 and Exo 14:8 pursue (H7291, with the preposition after stored on the same surface) stands three and five places after the hardening, as its next act: the Lord hardens the heart, and Pharaoh pursues Israel. In Exo 14:4 it is announced, in Exo 14:8 told as done. WordNet gives no control for this pairing.
  basis: read
  grounds: and he will pursue them; and he pursued the people of Israel
  traces: [24415]
  verses: ["Exo 14:4", "Exo 14:8"]
  the verses, with their stored structure:
    - Exo 14:4: And I will harden Pharaoh’s heart, and he will pursue them, and I will get glory over Pharaoh and all his host, and the Egyptians shall know that I am the Lord.” And they did so.
    - Exo 14:8: And the Lord hardened the heart of Pharaoh king of Egypt, and he pursued the people of Israel while the people of Israel were going out defiantly.
- observation: 24501
  step: 2.1
  item: pairing
  kind: pairing
  text: In Heb 3:8 and Heb 3:15 rebellion (G3894) stands five places after harden, in the comparison with as in: the hearers are not to harden their hearts as was done in the rebellion of the wilderness, the past event set as the pattern to avoid. WordNet gives no control for this pairing.
  basis: read
  grounds: do not harden your hearts as in the rebellion
  traces: [24415]
  verses: ["Heb 3:15", "Heb 3:8"]
  the verses, with their stored structure:
    - Heb 3:15: As it is said, “ Today, if you hear his voice, do not harden your hearts as in the rebellion.”
    - Heb 3:8: do not harden your hearts as in the rebellion, on the day of testing in the wilderness,
- observation: 24502
  step: 2.1
  item: pairing
  kind: pairing
  text: In Heb 3:8 testing (G3986H) stands eight places after harden, naming the day of the rebellion, the day of testing in the wilderness, the time the hardening is compared with. The WordNet control pairs hardened and hardening with set as synonyms; that is not what the verse shows.
  basis: read
  grounds: on the day of testing in the wilderness
  traces: [24415]
  verses: ["Heb 3:8"]
  the verses, with their stored structure:
    - Heb 3:8: do not harden your hearts as in the rebellion, on the day of testing in the wilderness,
- observation: 24503
  step: 2.1
  item: pairing
  kind: pairing
  text: Turning stands after the hardening in two verses, as what it keeps from happening: in 2Ch 36:13 turning (H7725I, infinitive with from) comes two places after hardened, the heart made firm against turning to the Lord; in Joh 12:40 turn (G1994) comes ten places after, in the chain the hardening prevents, see, understand, turn. WordNet gives no control for this pairing.
  basis: read
  grounds: hardened his heart against turning to the Lord; and understand with their heart, and turn
  traces: [24415, 24416]
  verses: ["2Ch 36:13", "Joh 12:40"]
  the verses, with their stored structure:
    - 2Ch 36:13: He also rebelled against King Nebuchadnezzar, who had made him swear by God. He stiffened his neck and hardened his heart against turning to the Lord, the God of Israel.
    - Joh 12:40: “He has blinded their eyes and hardened their heart, lest they see with their eyes, and understand with their heart, and turn, and I would heal them.”
- observation: 24504
  step: 2.1
  item: pairing
  kind: pairing
  text: In Deu 2:30 obstinate (H0553, Piel) stands three places after hardened as its companion verb, joined by and: the Lord hardened the spirit and made the heart obstinate, the two verbs with two organs as one act on Sihon. The code H0553 is the same that is a member word of this subgroup in Deu 15:7 and 2Ch 36:13. WordNet gives no control for this pairing.
  basis: read
  grounds: hardened his spirit and made his heart obstinate
  traces: [24415]
  verses: ["Deu 2:30"]
  the verses, with their stored structure:
    - Deu 2:30: But Sihon the king of Heshbon would not let us pass by him, for the Lord your God hardened his spirit and made his heart obstinate, that he might give him into your hand, as he is this day.
- observation: 24505
  step: 2.1
  item: pairing
  kind: pairing
  text: Words of understanding stand with the made-dull hardening in three verses: in Mar 6:52 understand (G4920, negated) comes seven places before hardened; in Mar 8:17 perceive (G3539) and understand (G4920), negated, six and four places before; in Joh 12:40 understand (G3539) seven places after, in the purpose clause, with the heart as its organ. In each the understanding is what is missing or prevented. WordNet gives no control for this pairing.
  basis: read
  grounds: for they did not understand about the loaves; Do you not yet perceive or understand; and understand with their heart
  traces: [24416]
  verses: ["Joh 12:40", "Mar 6:52", "Mar 8:17"]
  the verses, with their stored structure:
    - Joh 12:40: “He has blinded their eyes and hardened their heart, lest they see with their eyes, and understand with their heart, and turn, and I would heal them.”
    - Mar 6:52: for they did not understand about the loaves, but their hearts were hardened.
    - Mar 8:17: And Jesus, aware of this, said to them, “ Why are you discussing the fact that you have no bread? Do you not yet perceive or understand? Are your hearts hardened?
- observation: 24506
  step: 2.1
  item: pairing
  kind: pairing
  text: In Job 9:4 and Rom 11:25 the word wise does not reach the hardened: in Job 9:4 wise (H2450) qualifies God, four places before the one who hardened himself against him; in Rom 11:25 wise (G5429) is the self-conceit Paul warns the readers against, nine places before the noun hardening of Israel.
  basis: read
  grounds: He is wise in heart; Lest you be wise in your own sight
  traces: [24415, 24416]
  verses: ["Job 9:4", "Rom 11:25"]
  the verses, with their stored structure:
    - Job 9:4: He is wise in heart and mighty in strength — who has hardened himself against him, and succeeded?—
    - Rom 11:25: Lest you be wise in your own sight, I do not want you to be unaware of this mystery, brothers: a partial hardening has come upon Israel, until the fullness of the Gentiles has come in.
- observation: 13167
  step: older (prior-capture)
  item: null
  kind: link
  text: Anger and Rebellion (M30): "because you rebelled against my command at the waters of Meribah"; "do not harden your hearts as in the rebellion".
  basis: stated
  grounds: null
  traces: []
  verses: ["Heb 3:8", "Num 20:24"]
  the verses, with their stored structure:
    - Heb 3:8: do not harden your hearts as in the rebellion, on the day of testing in the wilderness,
    - Num 20:24: “Let Aaron be gathered to his people, for he shall not enter the land that I have given to the people of Israel, because you rebelled against my command at the waters of Meribah.

## validation_actions

- add_trace: ["oid", "target", "reason", "moved"]
- add_word_node: ["oid", "occurrence", "strong", "role", "reason"]
- annotate: ["oid", "note"]
- close_deferral: ["oid", "collection_id", "reason"]
- complete_node: ["node_id", "role", "collection_id", "reason"]
- consume: ["old_id", "carriers", "mapping", "uncarried"]
- create_observation: ["spec", "nature", "reason", "serves", "traces"]
- defer: ["oid", "collection_id", "finding"]
- delete_neither: ["oid", "reason", "node_ids"]
- drop_node: ["node_id", "carried_by", "reason"]
- drop_unrelated_node: ["node_id", "reason"]
- mark_self_evidencing: ["oid", "reason"]
- move_node: ["node_id", "to_obs", "reason"]
- note_node: ["node_id", "note"]
- restate: ["oid", "new_text", "checked", "reason", "more"]
- set_nature: ["oid", "nature", "reason"]

## measured

- package_chars: 53942
- seconds: 0.03

## How to answer (each item through the Answer command; nothing is written by hand)

- verdict: one observation read for truth: true with why, or repair with why and its actions. Fields: observation (int), verdict (str), why (text).
  Collection-Build.ps1 -Action Answer -Packet 21 -Item verdict -Set 'observation=...','verdict=...','why=...'
- action: one validation action of a repair, under the observation it repairs. Fields: action, and the parameters the packet lists for that action (validation_actions).
  Collection-Build.ps1 -Action Answer -Packet 21 -Item action -Parent <observation> -Set 'action=...','observation=...'
- repair: a repair the code checks ask for on an observation outside the package. Fields: action, and the parameters the packet lists for that action (validation_actions).
  Collection-Build.ps1 -Action Answer -Packet 21 -Item repair -Set 'action=...','observation=...'

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 21
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 21
Then: Collection-Build.ps1 -Action RecordEvidence -Packet 21

The answer form the items fill (for reference; it is assembled from the items):

```json
