# ReadEvidence -- strive / contention -- step 2.1

## What to do

The evidence validation (B5) of one subgroup, after its sweep, the gate before 3.1: the code checks of its observations (shown in `code_checks`), and the reading of every evidence observation of the subgroup (its own of S1 to 2.1, and the older ones on its occurrences kept as evidence) for whether it is true, founded and coherent with the others. Inner being is not judged here; the two validations are never run together.

Read:
- Read the code checks first: a failing check names observations to repair (unmarked, no node, a word node missing a column without its reason, a trace to a deleted observation, two of one text, a B1 observation no sense traces, a sense the 2.1 observations on its occurrences do not trace, an older observation left open).
- Take one observation at a time (`observations`, in the order of the steps): its text, basis and grounds against its verses (`verses`) and the observations it traces. Is it true of those verses? Does it say more than they show? Does it contradict another observation of the subgroup?

Write:
- Fill `answer.observations`, one entry for each observation of the package: verdict true, with `why` (what in the verses and the data bears it out); or verdict repair, with `why` (what is wrong) and `actions`: the actions of the validation that repair it (cfg_setting validate.reading actions, each with its parameters, for example {"action": "restate", "oid": id, "new_text": ..., "checked": ..., "reason": ...}, or delete_neither, complete_node, add_trace).
- A repair is checked as it is written; an observation that cannot be made true is deleted with its reason.
- Then: Collection-Build.ps1 -Action CheckAnswer -File <the answer file>: every problem at once, each with its rule, nothing written; correct the answer until it finds none, then -Action RecordEvidence -File <the answer file>, and ReadEvidence again until every evidence observation is read; the gate passes when all are read and the code checks pass.

## Refused when (by rule)

- DA-02: belongs to collection; the nodes do not carry the collections
- IB-07: is not marked evidence: an inner-being observation traces to evidence; an observation does not trace itself
- LR-01: is not closed (every row answered
- PC-01: is not a step of the layered reading; is not a live subgroup of; no live collection; has no live subgroup; cannot read ;  are required;  is required
- PC-02: answer (its `command` must be; is a list of {observation, action, reason; the answer holds no ; answered twice; a true observation takes no action; unknown parameter(s); a sheet is an object; missing parameter(s); this is not the answer of a read
- PC-03: is not an older live observation on the occurrences of this row; is not an open old observation of this subgroup; not an evidence observation of; a deferral names a live collection; has no matching live verse_lexical row; both must be different live observations;  is not an occurrence of ; is not a live observation; is not a live node; does not exist;  is not a ; merge names a live observation to keep; defer names a live collection
- PC-04: basis must be one of; role must be one of; route must be one of; tag must be one of; stage must be one of; nature must be one of; verdict is true or repair; cannot be modified (allowed:; not in live cfg_enum ib_observation; action is one of; names its marker, nature one of; is not an action of the validation
- PC-05: the evidence validation of ; has no open row; its group is retired or missing; has no evidence-validation row; carry names a LATER step of; the loop is for one subgroup at a time; partner collection 
- PC-06:  s, more than 
- PC-07: cfg_setting layer.reading is missing; cfg_setting layer.scan; layer.reading step ; (apply iba/app/migration/archive/; the code is ahead of the config; have no nature in cfg_setting layer.reading; the read names rule(s) not active; is empty: run install_nature; are not ib_observation.tag values;  is missing
- RW-01: needs its reason, in words; say in words what was checked; say what it states that the existing record does not; state the finding the collection is to close; say in words which words it relies on; say in words why the word supports no finding; is the last word node of observation; already holds that occurrence: drop the node instead; its occurrence is on no live node of; carry gives its reason in words
- RW-03: is already live as observation; the same text as; a merge is for the same description
- RW-04: is a bare negation with no actual content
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

## item

evidence-validation

## made

2026-11-29T07:54:30Z

## batch

- observations: 40
- left_after_this: 26
- evidence_in_scope: 106
- observations_in_scope: 127

## code_checks

- passes: true
- findings: {"unmarked": [], "no_node": [], "word_missing": [], "traced_dead": [], "duplicate_text": [], "b1_not_traced_by_a_sense": [], "sense_not_traced_by_2_1": [], "older_open": []}

## observations

- observation: 24302
  step: 2.1
  item: direction
  kind: relation
  text: In Psa 59:3, Psa 31:20 and Jer 15:10 the strife is directed against one person by many: fierce men against the speaker, the strife of tongues against the faithful, the whole land against the prophet.
  basis: read
  grounds: fierce men stir up strife against me
  traces: [24279]
  verses: ["Jer 15:10", "Psa 31:20", "Psa 59:3"]
- observation: 24303
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 15:18, Pro 29:22 and Pro 30:33 anger or wrath (H2534, H0639G) is the source of the strife: the hot-tempered man and the man of wrath stir it up, and pressing anger produces it; in Pro 15:18 slowness to anger quiets it.
  basis: stated
  grounds: A man of wrath stirs up strife
  traces: [24278]
  verses: ["Pro 15:18", "Pro 29:22", "Pro 30:33"]
- observation: 24304
  step: 2.1
  item: pairing
  kind: pairing
  text: In Gal 5:20 'fits of anger' (thumos, G2372) stand in the same list as strife among the works of the flesh.
  basis: stated
  grounds: strife, jealousy, fits of anger
  traces: [24277]
  verses: ["Gal 5:20"]
- observation: 24305
  step: 2.1
  item: pairing
  kind: pairing
  text: In Job 33:19 'rebuked' (H3198) names what the pain on the bed is: the man is rebuked by it, and the strife in his bones goes with it.
  basis: stated
  grounds: Man is also rebuked with pain on his bed
  traces: [24280]
  verses: ["Job 33:19"]
- observation: 24306
  step: 2.1
  item: pairing
  kind: pairing
  text: In Psa 31:20 'hide' (H5641) is God's sheltering of his own from the plots of men and the strife of tongues.
  basis: stated
  grounds: you hide them from the plots of men
  traces: [24279]
  verses: ["Psa 31:20"]
- observation: 24307
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 10:12 'covers' (H3680) is what love does, set against hatred, which stirs up strife.
  basis: stated
  grounds: love covers all offenses
  traces: [24278]
  verses: ["Pro 10:12"]
- observation: 24308
  step: 2.1
  item: pairing
  kind: pairing
  text: In Job 33:19 'continual' (eythan, H0386) qualifies the strife in the bones: it does not let up.
  basis: stated
  grounds: continual strife in his bones
  traces: [24280]
  verses: ["Job 33:19"]
- observation: 24309
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 10:12, Pro 17:19 and Pro 29:22 transgression or offense (pesha, H6588) stands with strife: love covers offenses, who loves transgression loves strife, and the man given to anger causes much transgression.
  basis: stated
  grounds: Whoever loves transgression loves strife
  traces: [24278]
  verses: ["Pro 10:12", "Pro 17:19", "Pro 29:22"]
- observation: 24310
  step: 2.1
  item: pairing
  kind: pairing
  text: In Psa 59:3 'transgression' (H6588) is denied: the strife is stirred up against the speaker for no transgression of his.
  basis: stated
  grounds: For no transgression or sin of mine
  traces: [24279]
  verses: ["Psa 59:3"]
- observation: 24311
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 16:28 'dishonest' (H8419) names the man who spreads strife, and in Rom 1:29 'deceit' (G1388) stands next to strife in the list.
  basis: stated
  grounds: A dishonest man spreads strife
  traces: [24277, 24278]
  verses: ["Pro 16:28", "Rom 1:29"]
- observation: 24312
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 16:28 'separates' (H6504) is what the whisperer does to close friends, in the saying on the man who spreads strife.
  basis: stated
  grounds: a whisperer separates close friends
  traces: [24278]
  verses: ["Pro 16:28"]
- observation: 24313
  step: 2.1
  item: pairing
  kind: pairing
  text: In Psa 55:9 and Hab 1:3 violence and destruction (H2555, H1104, H7701) stand beside strife in the city and before the prophet.
  basis: stated
  grounds: Destruction and violence are before me
  traces: [24277]
  verses: ["Hab 1:3", "Psa 55:9"]
- observation: 24314
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 17:19 'destruction' (H7667) is what the one who makes his door high seeks, in the saying on loving strife.
  basis: stated
  grounds: he who makes his door high seeks destruction
  traces: [24278]
  verses: ["Pro 17:19"]
- observation: 24315
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 17:1 'dry' (H2720A) qualifies the morsel eaten in quiet, judged better than a house of feasting with strife.
  basis: stated
  grounds: Better is a dry morsel with quiet
  traces: [24277]
  verses: ["Pro 17:1"]
- observation: 24316
  step: 2.1
  item: pairing
  kind: pairing
  text: In Deu 1:12 'burden' (H4853A) is the weight Moses cannot bear alone, together with the people's strife.
  basis: stated
  grounds: the weight and burden of you and your strife
  traces: [24277]
  verses: ["Deu 1:12"]
- observation: 24317
  step: 2.1
  item: pairing
  kind: pairing
  text: In Rom 1:29 unrighteousness, evil, malice and maliciousness (G0093, G4202, G4189, G2549, G2550) fill the people of whom strife is also said.
  basis: stated
  grounds: full of envy, murder, strife
  traces: [24277]
  verses: ["Rom 1:29"]
- observation: 24318
  step: 2.1
  item: pairing
  kind: pairing
  text: In Hab 1:3 'wrong' (H5999) is what the prophet is made to look at, beside strife and contention arising.
  basis: stated
  grounds: why do you idly look at wrong
  traces: [24277]
  verses: ["Hab 1:3"]
- observation: 24319
  step: 2.1
  item: pairing
  kind: pairing
  text: In Rom 1:29 'filled' (G4137) governs the whole list: the people are filled with unrighteousness and full of envy, murder and strife.
  basis: stated
  grounds: They were filled with all manner
  traces: [24277]
  verses: ["Rom 1:29"]
- observation: 24320
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 20:3 'fool' (H0191) names the one who is always quarreling, set against the man who keeps aloof from strife.
  basis: stated
  grounds: every fool will be quarreling
  traces: [24278]
  verses: ["Pro 20:3"]
- observation: 24321
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 28:25 'greedy' (H7342I, wide of soul) names the man who stirs up strife, set against the one who trusts in the Lord.
  basis: stated
  grounds: A greedy man stirs up strife
  traces: [24278]
  verses: ["Pro 28:25"]
- observation: 24322
  step: 2.1
  item: pairing
  kind: pairing
  text: In Rom 1:29 'covetousness' (G4124) stands in the same list as strife.
  basis: stated
  grounds: covetousness, malice
  traces: [24277]
  verses: ["Rom 1:29"]
- observation: 24323
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 20:3 'honor' (H3519) belongs to the man who keeps aloof from strife.
  basis: stated
  grounds: It is an honor for a man to keep aloof
  traces: [24278]
  verses: ["Pro 20:3"]
- observation: 24324
  step: 2.1
  item: pairing
  kind: pairing
  text: In Rom 1:29, 1Cor 3:3 and Gal 5:20 envy or jealousy (G5355, G2205) stands next to strife each time, and in 1Cor 3:3 the pair marks the believers as of the flesh.
  basis: stated
  grounds: jealousy and strife among you
  traces: [24277]
  verses: ["1Cor 3:3", "Gal 5:20", "Rom 1:29"]
- observation: 24325
  step: 2.1
  item: pairing
  kind: pairing
  text: In Rom 1:29 'murder' (G5408) stands just before strife in the list of what the people are full of.
  basis: stated
  grounds: full of envy, murder, strife
  traces: [24277]
  verses: ["Rom 1:29"]
- observation: 24326
  step: 2.1
  item: pairing
  kind: pairing
  text: In 2Sa 22:44 and Psa 18:43 'known' (H3045) is negated: peoples the king had not known serve him after he is delivered from strife.
  basis: stated
  grounds: people whom I had not known served me
  traces: [24279]
  verses: ["2Sa 22:44", "Psa 18:43"]
- observation: 24327
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 10:12 'hatred' (H8135) stirs up strife and 'love' (H0160) covers offenses, the two set against each other.
  basis: stated
  grounds: Hatred stirs up strife, but love covers
  traces: [24278]
  verses: ["Pro 10:12"]
- observation: 24328
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 17:19 'loves' (H0157G) is used twice: who loves transgression loves strife.
  basis: stated
  grounds: Whoever loves transgression loves strife
  traces: [24278]
  verses: ["Pro 17:19"]
- observation: 24329
  step: 2.1
  item: pairing
  kind: pairing
  text: In Gal 5:20 'enmity' (G2189) stands next to strife among the works of the flesh.
  basis: stated
  grounds: idolatry, sorcery, enmity, strife
  traces: [24277]
  verses: ["Gal 5:20"]
- observation: 24330
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 17:1 'quiet' (H7962) and in Pro 22:10 'cease' (H7673A) are what strife is set against or ends in: a dry morsel with quiet, and quarreling ceasing when the scoffer is driven out.
  basis: stated
  grounds: quarreling and abuse will cease
  traces: [24277, 24278]
  verses: ["Pro 17:1", "Pro 22:10"]
- observation: 24331
  step: 2.1
  item: pairing
  kind: pairing
  text: In 1Cor 3:3 'still' (G2089) says the believers remain of the flesh while jealousy and strife are among them.
  basis: stated
  grounds: you are still of the flesh
  traces: [24277]
  verses: ["1Cor 3:3"]
- observation: 24332
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 23:29 'complaining' (H7879) is asked about beside strife among the woes of the one who tarries over wine.
  basis: stated
  grounds: Who has complaining
  traces: [24277]
  verses: ["Pro 23:29"]
- observation: 24333
  step: 2.1
  item: pairing
  kind: pairing
  text: In Psa 31:20 'presence' (H6440H) is the cover in which God hides his own from the strife of tongues.
  basis: stated
  grounds: In the cover of your presence
  traces: [24279]
  verses: ["Psa 31:20"]
- observation: 24334
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 22:10 'abuse' (H7036) ceases with quarreling and strife when the scoffer is driven out.
  basis: stated
  grounds: quarreling and abuse will cease
  traces: [24278]
  verses: ["Pro 22:10"]
- observation: 24335
  step: 2.1
  item: pairing
  kind: pairing
  text: In Job 33:19 'pain' (H4341) on the bed is the means of the rebuke that goes with the strife in the bones.
  basis: stated
  grounds: rebuked with pain on his bed
  traces: [24280]
  verses: ["Job 33:19"]
- observation: 24336
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 23:29 'wounds' (H6482) without cause are asked about beside strife among the woes of the drinker.
  basis: stated
  grounds: wounds without cause
  traces: [24277]
  verses: ["Pro 23:29"]
- observation: 24337
  step: 2.1
  item: pairing
  kind: pairing
  text: In Psa 31:20 'plots' (H7407) of men stand parallel to the strife of tongues, both what God hides his own from.
  basis: stated
  grounds: from the plots of men
  traces: [24279]
  verses: ["Psa 31:20"]
- observation: 24338
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 13:10 'insolence' (H2087) is the source from which nothing but strife comes, set against wisdom with those who take advice.
  basis: stated
  grounds: By insolence comes nothing but strife
  traces: [24278]
  verses: ["Pro 13:10"]
- observation: 24339
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 15:18, Pro 17:14, Pro 20:3, Pro 22:10, Pro 26:21, Jer 15:10 and Hab 1:3 a second word of quarrel or contention (H7379, H1566, H1779, H4079, H4066) stands beside strife in the same saying, as its pair or echo.
  basis: stated
  grounds: strife and contention arise
  traces: [24277, 24278, 24279]
  verses: ["Hab 1:3", "Jer 15:10", "Pro 15:18", "Pro 17:14", "Pro 20:3", "Pro 22:10", "Pro 26:21"]
- observation: 24340
  step: 2.1
  item: pairing
  kind: pairing
  text: In Gal 5:20 'dissensions' (G1370) stands with strife among the works of the flesh.
  basis: stated
  grounds: rivalries, dissensions, divisions
  traces: [24277]
  verses: ["Gal 5:20"]
- observation: 24341
  step: 2.1
  item: pairing
  kind: pairing
  text: In 2Sa 22:44 'kept' (H8104H) is God keeping the king as head of the nations after delivering him from strife.
  basis: stated
  grounds: you kept me as the head of the nations
  traces: [24279]
  verses: ["2Sa 22:44"]

## verses

- reference: Rom 1:29
  text: They were filled with all manner of unrighteousness, evil, covetousness, malice. They are full of envy, murder, strife, deceit, maliciousness. They are gossips,
- reference: Hab 1:3
  text: Why do you make me see iniquity, and why do you idly look at wrong? Destruction and violence are before me; strife and contention arise.
- reference: Gal 5:20
  text: idolatry, sorcery, enmity, strife, jealousy, fits of anger, rivalries, dissensions, divisions,
- reference: Pro 15:18
  text: A hot-tempered man stirs up strife, but he who is slow to anger quiets contention.
- reference: Pro 29:22
  text: A man of wrath stirs up strife, and one given to anger causes much transgression.
- reference: Pro 30:33
  text: For pressing milk produces curds, pressing the nose produces blood, and pressing anger produces strife.
- reference: Pro 28:25
  text: A greedy man stirs up strife, but the one who trusts in the Lord will be enriched.
- reference: Pro 17:19
  text: Whoever loves transgression loves strife; he who makes his door high seeks destruction.
- reference: Psa 18:43
  text: You delivered me from strife with the people; you made me the head of the nations; people whom I had not known served me.
- reference: Pro 16:28
  text: A dishonest man spreads strife, and a whisperer separates close friends.
- reference: 1Cor 3:3
  text: for you are still of the flesh. For while there is jealousy and strife among you, are you not of the flesh and behaving only in a human way?
- reference: Pro 17:14
  text: The beginning of strife is like letting out water, so quit before the quarrel breaks out.
- reference: Pro 22:10
  text: Drive out a scoffer, and strife will go out, and quarreling and abuse will cease.
- reference: Jer 15:10
  text: Woe is me, my mother, that you bore me, a man of strife and contention to the whole land! I have not lent, nor have I borrowed, yet all of them curse me.
- reference: Pro 23:29
  text: Who has woe? Who has sorrow? Who has strife? Who has complaining? Who has wounds without cause? Who has redness of eyes?
- reference: Pro 26:21
  text: As charcoal to hot embers and wood to fire, so is a quarrelsome man for kindling strife.
- reference: Pro 13:10
  text: By insolence comes nothing but strife, but with those who take advice is wisdom.
- reference: Deu 1:12
  text: How can I bear by myself the weight and burden of you and your strife?
- reference: 2Sa 22:44
  text: “You delivered me from strife with my people; you kept me as the head of the nations; people whom I had not known served me.
- reference: Psa 31:20
  text: In the cover of your presence you hide them from the plots of men; you store them in your shelter from the strife of tongues.
- reference: Psa 55:9
  text: Destroy, O Lord, divide their tongues; for I see violence and strife in the city.
- reference: Pro 17:1
  text: Better is a dry morsel with quiet than a house full of feasting with strife.
- reference: Pro 20:3
  text: It is an honor for a man to keep aloof from strife, but every fool will be quarreling.
- reference: Job 33:19
  text: “Man is also rebuked with pain on his bed and with continual strife in his bones,
- reference: Pro 10:12
  text: Hatred stirs up strife, but love covers all offenses.
- reference: Psa 59:3
  text: For behold, they lie in wait for my life; fierce men stir up strife against me. For no transgression or sin of mine, O Lord,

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

- package_chars: 37146
- seconds: 0.02

## The answer form (fill it in the JSON file, `answer`)

```json
{
 "command": "ReadEvidence",
 "collection": "strive",
 "subgroup": "contention",
 "observations": [
  {
   "observation": 24302,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24303,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24304,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24305,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24306,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24307,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24308,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24309,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24310,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24311,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24312,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24313,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24314,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24315,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24316,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24317,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24318,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24319,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24320,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24321,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24322,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24323,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24324,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24325,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24326,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24327,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24328,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24329,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24330,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24331,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24332,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24333,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24334,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24335,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24336,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24337,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24338,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24339,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24340,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24341,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  }
 ],
 "repairs": []
}
```
