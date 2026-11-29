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

2026-11-29T07:54:37Z

## batch

- observations: 26
- left_after_this: 0
- evidence_in_scope: 106
- observations_in_scope: 127

## code_checks

- passes: true
- findings: {"unmarked": [], "no_node": [], "word_missing": [], "traced_dead": [], "duplicate_text": [], "b1_not_traced_by_a_sense": [], "sense_not_traced_by_2_1": [], "older_open": []}

## observations

- observation: 24342
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 28:25 'enriched' (H1878) is the outcome for the one who trusts in the Lord, set against the greedy man who stirs up strife.
  basis: stated
  grounds: the one who trusts in the Lord will be enriched
  traces: [24278]
  verses: ["Pro 28:25"]
- observation: 24343
  step: 2.1
  item: pairing
  kind: pairing
  text: In 2Sa 22:44 and Psa 18:43 'delivered' (H6403) is God's act that takes the king out of strife with his people.
  basis: stated
  grounds: You delivered me from strife with my people
  traces: [24279]
  verses: ["2Sa 22:44", "Psa 18:43"]
- observation: 24344
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 22:10 'scoffer' (H3887) is the one whose driving out makes strife go out.
  basis: stated
  grounds: Drive out a scoffer, and strife will go out
  traces: [24278]
  verses: ["Pro 22:10"]
- observation: 24345
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 17:19 'seeks' (H1245) is what the one who makes his door high does toward destruction, in the saying on loving strife.
  basis: stated
  grounds: he who makes his door high seeks destruction
  traces: [24278]
  verses: ["Pro 17:19"]
- observation: 24346
  step: 2.1
  item: pairing
  kind: pairing
  text: In 2Sa 22:44 and Psa 18:43 'served' (H5647H) is what peoples not known do for the king delivered from strife.
  basis: stated
  grounds: people whom I had not known served me
  traces: [24279]
  verses: ["2Sa 22:44", "Psa 18:43"]
- observation: 24347
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 29:22 'given' (baal, H1167I, master of) names the one given to anger who causes much transgression, in the saying on the man of wrath who stirs up strife.
  basis: stated
  grounds: one given to anger causes much transgression
  traces: [24278]
  verses: ["Pro 29:22"]
- observation: 24348
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 17:14 'breaks out' (H1566) is what the quarrel does if one does not quit when strife begins.
  basis: stated
  grounds: quit before the quarrel breaks out
  traces: [24278]
  verses: ["Pro 17:14"]
- observation: 24349
  step: 2.1
  item: pairing
  kind: pairing
  text: In Psa 59:3 'sin' (H2403B) is denied of the speaker against whom strife is stirred.
  basis: stated
  grounds: no transgression or sin of mine
  traces: [24279]
  verses: ["Psa 59:3"]
- observation: 24350
  step: 2.1
  item: pairing
  kind: pairing
  text: In Hab 1:3 'iniquity' (H0205G) is the first thing the prophet is made to see, before strife and contention arise.
  basis: stated
  grounds: Why do you make me see iniquity
  traces: [24277]
  verses: ["Hab 1:3"]
- observation: 24351
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 15:18 'slow' (H0750, long) names the one slow to anger who quiets contention, set against the hot-tempered man who stirs up strife.
  basis: stated
  grounds: he who is slow to anger quiets contention
  traces: [24278]
  verses: ["Pro 15:18"]
- observation: 24352
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 13:10 'take advice' (H3289) names those with whom wisdom is, set against insolence, from which strife comes.
  basis: stated
  grounds: with those who take advice is wisdom
  traces: [24278]
  verses: ["Pro 13:10"]
- observation: 24353
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 23:29 woe and sorrow (H0188, H0017) open the list of the drinker's troubles in which strife stands.
  basis: stated
  grounds: Who has woe? Who has sorrow
  traces: [24277]
  verses: ["Pro 23:29"]
- observation: 24354
  step: 2.1
  item: pairing
  kind: pairing
  text: In Jer 15:10 'woe' (H0188) is the prophet's cry over his birth as a man of strife to the land.
  basis: stated
  grounds: Woe is me, my mother
  traces: [24279]
  verses: ["Jer 15:10"]
- observation: 24355
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 28:25 'trusts' (H0982) in the Lord names the one set against the greedy man who stirs up strife.
  basis: stated
  grounds: the one who trusts in the Lord
  traces: [24278]
  verses: ["Pro 28:25"]
- observation: 24356
  step: 2.1
  item: pairing
  kind: pairing
  text: In Psa 56:6 and Psa 59:3 waiting or lying in wait (H6960A, H0693) for the speaker's life goes with stirring up strife against him.
  basis: stated
  grounds: they lie in wait for my life
  traces: [24279]
  verses: ["Psa 56:6", "Psa 59:3"]
- observation: 24357
  step: 2.1
  item: pairing
  kind: pairing
  text: In Psa 56:6 'watch' (H8104I) names the enemies' watching of the speaker's steps, together with stirring up strife and lurking.
  basis: stated
  grounds: they watch my steps
  traces: [24279]
  verses: ["Psa 56:6"]
- observation: 24358
  step: 2.1
  item: pairing
  kind: pairing
  text: In Pro 13:10 'wisdom' (H2451) is with those who take advice, set against insolence, from which strife comes.
  basis: stated
  grounds: with those who take advice is wisdom
  traces: [24278]
  verses: ["Pro 13:10"]
- observation: 12912
  step: older (prior-capture)
  item: null
  kind: term
  text: eris, machē, Meribah: strife, fights, a place named for a quarrel (Gal 5:20; Jam 4:1; Exo 17:7; Psa 95:8). The quarrel stored in a place name, and read again as a hardened heart (S).
  basis: stated
  grounds: null
  traces: []
  verses: ["Exo 17:7", "Gal 5:20", "Jam 4:1", "Psa 95:8"]
- observation: 13731
  step: older (prior-capture)
  item: null
  kind: statement
  text: Gen 13:8: "Let there be no strife between you and me ... for we are kinsmen": strife refused on the ground of kinship.
  basis: stated
  grounds: null
  traces: []
  verses: ["Gen 13:8"]
- observation: 13987
  step: older (prior-capture)
  item: null
  kind: statement
  text: Scarcity: "the land could not support both of them" (Gen 13:6), and "strife between the herdsmen" (13:7).
  basis: stated
  grounds: null
  traces: []
  verses: ["Gen 13:7"]
- observation: 14178
  step: older (prior-capture)
  item: null
  kind: statement
  text: What it does: Abram refuses it: "Let there be no strife between you and me … for we are kinsmen" (Gen 13:8); God forbids it: "Do not harass Moab … because I have given Ar to the people of Lot" (Deu 2:9). Likewise Ammon, "the sons of Lot" (Deu 2:19); The men of Judah and Israel fight over the king with kinship as the weapon: "Because the king is our close relative. Why then are you angry over this matter?" (2Sa 19:42).
  basis: stated
  grounds: null
  traces: []
  verses: ["2Sa 19:42", "Deu 2:19", "Deu 2:9", "Gen 13:8"]
- observation: 14280
  step: older (prior-capture)
  item: null
  kind: statement
  text: How it co-exists: With envy, often (5 of the 11 verses). Envy is paired with strife in Gal 5:26; Phili 1:15; 1Ti 6:4; 1Cor 3:3 ("jealousy"); in Jam 4:2 it is "covet"; With its named opposites: "that there be no divisions among you, but that you be united in the same mind and the same judgment" (1Cor 1:10); "godliness with contentment is great gain" (1Ti 6:6); "the Lord's servant must not be quarrelsome but kind to everyone … correcting his opponents with gentleness" (2Ti 2:24–25); "keep in step with the Spirit" (Gal 5:25).
  basis: stated
  grounds: null
  traces: []
  verses: ["1Cor 1:10", "1Cor 3:3", "1Ti 6:4", "1Ti 6:6", "2Ti 2:24", "2Ti 2:25", "Gal 5:25", "Jam 4:2", "Phili 1:15"]
- observation: 15144
  step: older (prior-capture)
  item: null
  kind: statement
  text: "A greedy man stirs up strife, but the one who trusts in the Lord will be enriched" (Pro 28:25). The word's gloss is "broad: arrogant"; ESV has "greedy". It bears on M18.
  basis: stated
  grounds: null
  traces: []
  verses: ["Pro 28:25"]
- observation: 15720
  step: older (prior-capture)
  item: null
  kind: statement
  text: The Hebrew strife nouns (H4066, H4079, H4090, H4683, H4695) are genuine domestic and social discord, the family's only real match to the cluster's apparent theme, overwhelmingly Proverbs material: hot temper, wrath and greed are strife's stated causes (Prov 15:18, 29:22, 28:25).
  basis: read
  grounds: null
  traces: []
  verses: ["Pro 15:18", "Pro 29:22"]
- observation: 16698
  step: older (prior-capture)
  item: null
  kind: statement
  text: Wide soul = greed: "A greedy man [*wide of soul*] stirs up strife" (Pro 28:25); "an arrogant man … His greed is as wide as Sheol" (Hab 2:5) [lexical].
  basis: stated
  grounds: null
  traces: []
  verses: ["Hab 2:5", "Pro 28:25"]
- observation: 18338
  step: older (prior-capture)
  item: null
  kind: statement
  text: Toward what. The same verb rouses toward building (Ezr 1:5; Hag 1:14), toward destruction (Jer 51:1, 11), toward praise (Psa 57:8; Judg 5:12), toward hearing (Isa 50:4), and toward strife (Pro 10:12).
  basis: stated
  grounds: null
  traces: []
  verses: ["Pro 10:12"]

## verses

- reference: Hab 1:3
  text: Why do you make me see iniquity, and why do you idly look at wrong? Destruction and violence are before me; strife and contention arise.
- reference: Gal 5:20
  text: idolatry, sorcery, enmity, strife, jealousy, fits of anger, rivalries, dissensions, divisions,
- reference: Pro 15:18
  text: A hot-tempered man stirs up strife, but he who is slow to anger quiets contention.
- reference: Pro 29:22
  text: A man of wrath stirs up strife, and one given to anger causes much transgression.
- reference: 2Sa 19:42
  text: All the men of Judah answered the men of Israel, “ Because the king is our close relative. Why then are you angry over this matter? Have we eaten at all at the king’s expense? Or has he given us any gift?”
- reference: 1Cor 1:10
  text: I appeal to you, brothers, by the name of our Lord Jesus Christ, that all of you agree, and that there be no divisions among you, but that you be united in the same mind and the same judgment.
- reference: Phili 1:15
  text: Some indeed preach Christ from envy and rivalry, but others from good will.
- reference: Pro 28:25
  text: A greedy man stirs up strife, but the one who trusts in the Lord will be enriched.
- reference: Hab 2:5
  text: “ Moreover, wine is a traitor, an arrogant man who is never at rest. His greed is as wide as Sheol; like death he has never enough. He gathers for himself all nations and collects as his own all peoples.”
- reference: Gen 13:7
  text: and there was strife between the herdsmen of Abram’s livestock and the herdsmen of Lot’s livestock. At that time the Canaanites and the Perizzites were dwelling in the land.
- reference: Gen 13:8
  text: Then Abram said to Lot, “Let there be no strife between you and me, and between your herdsmen and my herdsmen, for we are kinsmen.
- reference: Pro 17:19
  text: Whoever loves transgression loves strife; he who makes his door high seeks destruction.
- reference: 1Ti 6:4
  text: he is puffed up with conceit and understands nothing. He has an unhealthy craving for controversy and for quarrels about words, which produce envy, dissension, slander, evil suspicions,
- reference: 2Ti 2:24
  text: And the Lord’s servant must not be quarrelsome but kind to everyone, able to teach, patiently enduring evil,
- reference: Exo 17:7
  text: And he called the name of the place Massah and Meribah, because of the quarreling of the people of Israel, and because they tested the Lord by saying, “ Is the Lord among us or not?”
- reference: Deu 2:9
  text: And the Lord said to me, ‘Do not harass Moab or contend with them in battle, for I will not give you any of their land for a possession, because I have given Ar to the people of Lot for a possession.’
- reference: Psa 18:43
  text: You delivered me from strife with the people; you made me the head of the nations; people whom I had not known served me.
- reference: 1Ti 6:6
  text: But godliness with contentment is great gain,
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
- reference: Pro 13:10
  text: By insolence comes nothing but strife, but with those who take advice is wisdom.
- reference: 2Sa 22:44
  text: “You delivered me from strife with my people; you kept me as the head of the nations; people whom I had not known served me.
- reference: Jam 4:2
  text: You desire and do not have, so you murder. You covet and cannot obtain, so you fight and quarrel. You do not have, because you do not ask.
- reference: Deu 2:19
  text: And when you approach the territory of the people of Ammon, do not harass them or contend with them, for I will not give you any of the land of the people of Ammon as a possession, because I have given it to the sons of Lot for a possession.’
- reference: Psa 56:6
  text: They stir up strife, they lurk; they watch my steps, as they have waited for my life.
- reference: Psa 95:8
  text: do not harden your hearts, as at Meribah, as on the day at Massah in the wilderness,
- reference: 2Ti 2:25
  text: correcting his opponents with gentleness. God may perhaps grant them repentance leading to a knowledge of the truth,
- reference: Pro 10:12
  text: Hatred stirs up strife, but love covers all offenses.
- reference: Gal 5:25
  text: If we live by the Spirit, let us also keep in step with the Spirit.
- reference: Jam 4:1
  text: What causes quarrels and what causes fights among you? Is it not this, that your passions are at war within you?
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

- package_chars: 34266
- seconds: 0.02

## The answer form (fill it in the JSON file, `answer`)

```json
{
 "command": "ReadEvidence",
 "collection": "strive",
 "subgroup": "contention",
 "observations": [
  {
   "observation": 24342,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24343,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24344,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24345,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24346,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24347,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24348,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24349,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24350,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24351,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24352,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24353,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24354,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24355,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24356,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24357,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 24358,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 12912,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 13731,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 13987,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 14178,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 14280,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 15144,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 15720,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 16698,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  },
  {
   "observation": 18338,
   "verdict": "true | repair",
   "why": "",
   "actions": []
  }
 ],
 "repairs": []
}
```
