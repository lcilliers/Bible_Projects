# read2 packet: desire / desire; desired; desires; desiring; desirous -- step 3.1 (the elements of the subgroup: what the evidence shows of the working of the inner being) -- part 3 of 3


The input is the subgroup's evidence observations (EVIDENCE, the senses first, then the 2.1 findings, then older evidence); the verses are for an occasional read-back.
What do they show of the elements of a behaviour of the inner being: what is done and its mode (operation: done, foreseen, commanded, negated, reported), whether a refusal or a
pursuit (polarity), what it is directed at (object), the outward act (enactment), the other party with its route (party: A other beings in their own right, B another being with
the inner being, C no bearing), the circumstance, the chain of operations the verse links (link), and what a qualifier or variation of the word gives the working (role)? Never the
meaning of the word (that is stage 1). A finding is a building block and never a claim about the behaviour as a whole (stage 5).
Each finding is one observation: {"action":"new","key":"..","tag":"statement|link|party|qualification","text":"..","basis":"stated|read","grounds":"..",
 "parts":{"item":"operation|polarity|object|enactment|party|circumstance|chain|role|flag","mode":"..","polarity":"refusal|pursuit","route":"A|B|C"},
 "rests_on":[evidence ids], "role":"characteristic|qualifier|object|relational_target|enactment|standalone", "roles":{"#id":"role or empty to leave out"}}.
The recorder writes a traced node on each observation it rests on and an occurrence node on each occurrence they cover. mode is required for operation, polarity for polarity,
route for a party. An older inner-being observation (OLDER) is answered keep / update / delete; update with "rests_on":[evidence ids] to trace it to evidence and "drop_traces":[ids] to remove a trace to an observation that is deleted or is not evidence.

TERMS (exact; never mix them):
- surface: verse_lexical.surface, the English rendering of THIS lettered code in THIS verse (the sub gloss). It is the lens; quote it as shown.
- grain: the lettered code (H0430G, G0603). The unit a word is read by. Never aggregate across lettered codes.
- lemma: the code without its letters (H0430). Never the unit of study.
- gloss: strong.stepGloss, a label for the code. Never used in place of the surface or of the sense.
- multi-term unit: the whole rendering of a unit is shown as unit "..." . Its meaning is never put in place of the surface of one code, nor the reverse.
- Where one code carries different surfaces in this subgroup the packet flags it (DIFFERING SURFACES) and gives that code's lexicon: state why the surfaces differ.

OBSERVATION FORM: one observation per distinct thing; it is tied to its occurrences by nodes (#ids of the words below). It states what the verses or the data
show, in your own words: never a restatement of the verse (no run of more than 7 consecutive verse words), never what the data do not show. A text with
all/every/never/always/most/no verse is refused unless the item has "confirmed_universal":true and the text says every case was checked. Name verses as Psa 77:6.
basis "stated": the verse says it. basis "read": you read it from the data; "grounds" must be words copied exactly from the verses (or, for 1.2, from the lexicon lines shown).

NATURE: evidence = an observation about the data, tied to a verse. inner_being = how the inner being works, resting on evidence (step 3.1 on; never in 1.1, 1.2, 2.1).

ANSWER: one JSON file {"items":[...]} (write it, then run the Record command at the end). Each item has "action":
  keep    {"id":N, "nature":"evidence"}                      an existing observation stands as it is
  update  {"id":N, "text":"..", "nature":"..", "reason":"..", "add_nodes":[#ids], "drop_nodes":[#ids]}   change an existing one (any field optional)
  delete  {"id":N, "reason":".."}                             an existing one that is wrong or not evidence; deleted with its nodes here
  new     {"key":"k1", "tag":"..", "text":"..", "basis":"stated|read", "grounds":"..", "nodes":[#ids]}
Existing observations are listed with their #id; nodes are the #ids of the words. A malformed item is refused with its reason and the rest is recorded.

SUBGROUP 'desire; desired; desires; desiring; desirous'
CODES (lettered code | surfaces here | gloss (a label) | sense head):
- G0515 | desire | to deem worthy | to deem worthy
- G1014 | desire, desired, desiring | to plan | to plan
- G1937 | desire, desired, desires | to long for | to long for
- G1938 | desire | one who desires | one who desires
- G1939 | desire, desires, sinful desire | desire | desire
- G2107 | desire | goodwill | goodwill
- G2206 | earnestly desire | be eager | be eager
- G2307 | desire, desires | will/desire | will/desire
- G2309 | desire, desired, desires, desires to, desiring | to will/desire | to will/desire
- G2442 | desirous | to desire | to desire
- G2532 | desiring | and | and
- G3713 | desire | to aspire | to aspire
- G4561 | desire | flesh | flesh
- H0035 | desire | desire | desire
- H0183 | desire, desired, desires, who desire | to desire | to desire
- H0185 | desire, desires | desire | desire
- H0413 | desire | to[wards] | to[wards]
- H0559 | desired | to say | to say
- H0834A | desired, desires | which | which
- H0853 | desire | [Obj.] | [Obj.]
- H0977 | desire | to choose | to choose
- H1571 | Desire | also | also
- H2530A | desire, desired | to desire | to desire
- H2654A | desire, desired | to delight in | to delight in
- H2655 | desires | delighting | delighting
- H2656 | desire, desired, desires | pleasure | pleasure
- H2836A | desire, desired | to desire | to desire
- H2837 | desired | desire | desire
- H3605 | desired, desires | all | all
- H3808 | desire | not | not
- H3824 | heart’s desire | heart | heart
- H3970 | desires | desire | desire
- H4180 | desires | possession | possession
- H4853A | desire | burden | burden
- H4862 | desires | petition | petition
- H5315G | heart’s desire | soul | soul
- H5315J | Desire | soul: person | soul: person
- H5315L | desire, desires | soul: appetite | soul: appetite
- H5921A | desires | upon | upon
- H7522 | desire, desired | acceptance | acceptance
- H7592 | desired | to ask | to ask
- H8378 | desire, desired, desires | desire | desire
- H8669 | desire | desire | desire

DIFFERING SURFACES: these codes carry different surfaces within the subgroup; the lexicon is given for them only. State why the surfaces differ.
- G1014 surfaces ['desire', 'desired', 'desiring']; meaning tree: to wish, will, desire; to choose, determine, plan / <b>to be willing, disposed,</b> <ref='Mrk.15.15'>Mk. 15:15</ref>; <ref='Act.25.20'>Acts 25:20;</ref> 28:18; <b>to intend,</b> <ref='Mat.1.19'>Mt. 1:19</ref>; <ref='Act.5.28'>Acts 5:28;</ref> 12:4; <ref='2Co.1.15'>2Cor. 1:15;</ref> <b>to desire,</b> <ref='1Ti.6.9'>1Tim. 6:9;</ref> <b>to choose, be pleased,</b> <ref='Jhn.18.39'>Jn. 18:39</ref>; <ref='Act.18.15'>Acts 18:15;</ref> <ref='Jas.3.4'>Jas. 3:4;</ref> <b>to will, decree, appoint,</b> <ref='Luk.22.42'>Lk. 22:42</ref>; <ref='Jas.1.18'>Jas. 1:18;</ref> <ref='1Co.12.11'>1Cor. 12:11;</ref> <ref='1Ti.2.8'>1Tim. 2:8;</ref> 5:14; <greek>ἐβουλόμην</greek>, <b>I could wish,</b> <ref='Act.25.22'>Acts 25:22</ref>
- G1937 surfaces ['desire', 'desired', 'desires']; meaning tree: to long for, desire; covet, lust / with the <i>genitive</i> or <i>accusative</i>, <b>to set the heart upon; to desire, long for, have earnest desire,</b> <ref='Mat.13.17'>Mt. 13:17</ref>; <ref='Luk.15.16'>Lk. 15:16</ref>; <b>to lust after,</b> <ref='Mat.5.28'>Mt. 5:28</ref>; specifically <b>to covet,</b> <ref='Rom.13.9'>Rom. 13:9</ref>
- G1939 surfaces ['desire', 'desires', 'sinful desire']; meaning tree: desire, longing (in contexts where the desire is positive and proper); coveting, craving, lusting (in contexts where the desire is immoral and sinful) / <b>earnest desire,</b> <ref='Luk.22.15'>Lk. 22:15</ref>; <b>irregular</b> or <b>violent desire,</b> <ref='Mrk.4.19'>Mk. 4:19</ref>; specifically impure <b>desire, lust,</b> <ref='Rom.1.24'>Rom. 1:24;</ref> <i>metaphorically</i> <b>the object of desire, what enkindles desire,</b> <ref='1Jn.2.16, 17'>1Jn. 2:16, 17</ref>
- G2307 surfaces ['desire', 'desires']; meaning tree: will, decision, desire / <b>will, bent, inclination,</b> <ref='1Co.16.12'>1Cor. 16:12;</ref> <ref='Eph.2.3'>Eph. 2:3;</ref> <ref='1Pe.4.3'>1Pet. 4:3;</ref> <b>resolve, decision</b> <ref='1Co.7.37'>1Cor. 7:37;</ref> <b>will, purpose, design,</b> <ref='2Ti.2.26'>2Tim. 2:26;</ref> <ref='2Pe.1.21'>2Pet. 1:21;</ref> <b>will, sovereign pleasure, behest,</b> <ref='Mat.18.14'>Mt. 18:14</ref>; <ref='Luk.12.47'>Lk. 12:47</ref>; <ref='Act.13.22'>Acts 13:22</ref>, and frequently ; <greek>ἐν τῶ θελήματι θεοῦ</greek>, <b>Deo permittente, if God please</b> or <b>permit,</b> <ref='Rom.1.10'>Rom. 1:10</ref>
- G2309 surfaces ['desire', 'desired', 'desires', 'desires to', 'desiring']; meaning tree: to will, decide, want to; wish, desire / <b>to exercise the will,</b> properly by an unimpassioned operation; <b>to be willing, wish</b> <ref='Mat.17.4'>Mt. 17:4</ref>; <b>to be inclined, disposed,</b> <ref='Rom.13.3'>Rom. 13:3;</ref> <b>to choose, decide</b> <ref='Luk.1.62'>Lk. 1:62</ref>; <b>to intend, design,</b> <ref='Luk.14.28'>Lk. 14:28</ref>; <b>to will,</b> <ref='Jhn.5.21; 21:22'>Jn. 5:21; 21:22</ref>; <greek>ἤθελον</greek>, <b>I could wish,</b> <ref='Gal.4.20'>Gal. 4:20</ref>
- H0183 surfaces ['desire', 'desired', 'desires', 'who desire']; meaning tree: desire, incline, covet, wait longingly, wish, sigh, want, be greedy, prefer / (Piel) to desire, crave (food and drink) / (Hithpael) to desire, long for, lust after (of bodily appetites)
- H0185 surfaces ['desire', 'desires']; meaning tree: desire, lust, will (not necessarily evil)
- H0834A surfaces ['desired', 'desires']; meaning tree: A: 1) (relative part.) / which, who / that which / (conj) / that (in obj clause) / when / since / as / conditional if / B:  Beth+  1) in (that) which / (adv) / where / (conj) / in that, inasmuch as / on account of / C:  Mem+ 1) from (or than) that which / from (the place) where / from (the fact) that, since / D: Kaph+ / (conj.), according as, as, when / according to that which, according as, as / with a causal force: in so far as, since / with a temporal force: when
- H2530A surfaces ['desire', 'desired']; meaning tree: v / to desire, covet, take pleasure in, delight in / (Qal) to desire / (Niphal) to be desirable / (Piel) to delight greatly, desire greatly
- H2654A surfaces ['desire', 'desired']; meaning tree: to delight in, take pleasure in, desire, be pleased with / (Qal) / of men / 1a1a) to take pleasure in, delight in / 1a1b) to delight, desire, be pleased to do / of God / 1a2a) to delight in, have pleasure in / 1a2b) to be pleased to do
- H2656 surfaces ['desire', 'desired', 'desires']; meaning tree: delight, pleasure / delight / desire, longing / the good pleasure / that in which one takes delight
- H2836A surfaces ['desire', 'desired']; meaning tree: (Qal) to love, be attached to, long for
- H3605 surfaces ['desired', 'desires']; meaning tree: all, the whole / all, the whole of / any, each, every, anything / totality, everything / Aramaic equivalent: <i>kol</i> (כֹּל "all" H3606)
- H5315L surfaces ['desire', 'desires']; meaning tree: soul, self, life, creature, person, appetite, mind, living being, desire, emotion, passion / that which breathes, the breathing substance or being, soul, the inner being of man / living being / living being (with life in the blood) / the man himself, self, person or individual / seat of the appetites / seat of emotions and passions / activity of mind / uncertain / activity of the will / uncertain / activity of the character / uncertain
- H7522 surfaces ['desire', 'desired']; meaning tree: pleasure, delight, favour, goodwill, acceptance, will / goodwill, favour / acceptance / will, desire, pleasure, self-will
- H8378 surfaces ['desire', 'desired', 'desires']; meaning tree: desire / desire, wish, longings of one's heart / lust, appetite, covetousness (bad sense) / thing desired, object of desire

EVIDENCE (the observations to take up, in order):
#25601 [layer-2/pairing/evidence, this run] Woe stands before the desire word: directly before those who desire the day of the Lord at Amo 5:18, and opening the lament eleven words before the desire of the soul for fruit at Mic 7:1.
    nodes here: #1389644 #1393833 #1389643 #1393815; traces #25214 #25218
    verses: Amo 5:18, Mic 7:1
#25602 [layer-2/pairing/evidence, this run] At Phili 1:23 hard pressed stands four words before desire: Paul is pressed between two goods, of which the desire to depart is one.
    nodes here: #1494055 #1494051; traces #25213
    verses: Phili 1:23
#25603 [layer-2/pairing/evidence, this run] At Mat 27:43 trusts stands seven words before desires: the trust of Jesus in God is set beside the question whether God desires him.
    nodes here: #1411906 #1411899; traces #25209
    verses: Mat 27:43
#25604 [layer-2/pairing/evidence, this run] Turned stands eight words after desired: after receiving what she desired, the queen turned back to her own land, at 1Ki 10:13 and 2Ch 9:12.
    nodes here: #1155309 #1202270 #1155325 #1202282; traces #25219
    verses: 1Ki 10:13, 2Ch 9:12
#25605 [layer-2/pairing/evidence, this run] At Job 23:13 turn stands two words before desires, in the question who can turn him back: the one whose soul desires is not turned.
    nodes here: #1240746 #1240742; traces #25209
    verses: Job 23:13
#25606 [layer-2/pairing/evidence, this run] At Pro 13:19 turn away stands four words after desire, in the second half: turning from evil is set against the desire fulfilled.
    nodes here: #1275755 #1275760; traces #25211
    verses: Pro 13:19
#25607 [layer-2/pairing/evidence, this run] At Rev 11:6 turn stands eleven words before desire, among the powers the witnesses use as often as they desire.
    nodes here: #1516640 #1516629; traces #25216
    verses: Rev 11:6
#25608 [layer-2/pairing/evidence, this run] Corruption stands three or four words before the desire word, as what the desires work or bring: the old self corrupt through deceitful desires at Eph 4:22, and the corruption in the world because of sinful desire at 2Pe 1:4.
    nodes here: #1492999 #1509559 #1492996 #1509555; traces #25210
    verses: 2Pe 1:4, Eph 4:22
#25609 [layer-2/pairing/evidence, this run] At Col 3:5 impurity stands three words before desire, in the same list of what is earthly to be put to death.
    nodes here: #1495871 #1495868; traces #25210
    verses: Col 3:5
#25610 [layer-2/pairing/evidence, this run] At Deu 12:15 unclean and clean stand seven and eight words after desire: the meat eaten as one desires may be eaten by both.
    nodes here: #1079468 #1079476 #1079479; traces #25218
    verses: Deu 12:15
#25611 [layer-2/pairing/evidence, this run] At Mic 7:3 utters stands two words before desire: the evil desire of the soul is spoken out by the great man.
    nodes here: #1393530 #1393528; traces #25210
    verses: Mic 7:3
#25612 [layer-2/pairing/evidence, this run] At Isa 26:8 wait stands three words before desire: the waiting for the Lord in the path of his judgments comes before the desire for his name.
    nodes here: #1304303 #1304295; traces #25217
    verses: Isa 26:8
#25613 [layer-2/pairing/evidence, this run] At Pro 11:23 expectation stands four words after desire, in the second half: the expectation of the wicked is set against the desire of the righteous.
    nodes here: #1276165 #1276169; traces #25211
    verses: Pro 11:23
#25614 [layer-2/pairing/evidence, this run] At Gen 3:6 one wise stands directly after desired: making one wise is what the tree is desired for.
    nodes here: #994221 #994222; traces #25212
    verses: Gen 3:6
#25615 [layer-2/pairing/evidence, this run] At Pro 8:11 wisdom stands five words before desire: what one may desire is weighed against wisdom and does not compare.
    nodes here: #1280584 #1280578; traces #25212
    verses: Pro 8:11
#25616 [layer-2/pairing/evidence, this run] At 1Ti 1:7 understanding stands four words after desiring and is denied: the wish to be teachers is without understanding.
    nodes here: #1498825 #1498829; traces #25208
    verses: 1Ti 1:7
#25617 [layer-2/pairing/evidence, this run] At 2Cor 8:10 judgment stands thirteen words before desire, as the counsel Paul gives on the gift the readers began to desire.
    nodes here: #1488155 #1488142; traces #25215
    verses: 2Cor 8:10
#26064 [layer-2/pairing/evidence, this run] In Col 3:5 passion (G3806) stands between impurity (G0167) and evil desire (G1939) in a list of what is earthly in the readers, to be put to death; it is one named item among sexual sins and desire.
    nodes here: #1495869 #1495867 #1495868 #1495870 #1495871
    verses: Col 3:5
#26118 [layer-2/pairing/evidence, this run] WordNet pairs want with desires, and the verses show the pair only here: desires (G1937) stands at the opening of the verse, as the desires of the flesh set against the Spirit, and the want verb stands at its close, fifteen places on, as what the hearers want to do.
    nodes here: #1491023 #1491039
    verses: Gal 5:17
#26373 [layer-2/pairing/evidence, this run] In Song 7:10 the beloved (H1730G) stands two places before the desire and the owner his stands directly before it; the desire is the beloved's and the preposition for after it turns it toward the speaker, so the desire runs from the beloved to her.
    nodes here: #1290185 #1290186 #1290188 #1290189
    verses: Song 7:10
#26374 [layer-2/pairing/evidence, this run] In Psa 73:25 the unit rendered desire holds the verb of delight (H2654A) and a negator (H3808), with earth (H0776G) one place before and besides (H5973A) one place after; the negator reaches the desiring of anything on earth, so the desire is denied of everything but the one addressed.
    nodes here: #1264012 #1264014 #1264016 #1264017
    verses: Psa 73:25

OLDER inner-being observations on these occurrences:
#9907 [verse-reading/answered-no-flag/inner_being, this run] The desire engages volition and affect, urging the readers' will toward sustained effort.
    nodes here: #1503926
#9916 [verse-reading/not-related-to-meaningful-word/inner_being, this run] The desire calls for a change in disposition -- from lesser to full earnestness -- intended as lasting, sustained until the end.
    nodes here: #1503926
#9920 [verse-reading/not-related-to-meaningful-word/inner_being, this run] Located at the level of will/volition, not a specifically named body part or soul-subset.
    nodes here: #1503926
#12523 [strand-reading/key-statement/inner_being, this run] The will turned toward harm: "those who desire to be rich fall into temptation, into a snare, into many senseless and harmful desires" (1Ti 6:9); "whoever wishes to be a friend of the world makes himself an enemy of God" (Jam 4:4). An intention is imputed: "you intend to bring this man's blood upon us" (Act 5:28).
    nodes here: #1499203; 2 elsewhere
#13124 [prior-capture/link/inner_being, this run] Sequence in Jam 4:1–3: passions at war within → desire unmet → murder, covet → fight and quarrel → not asking → asking wrongly.
    nodes here: #1506775 #1506780; 2 elsewhere; traces #26056 #26062
#14051 [prior-capture/statement/inner_being, this run] The enemy's own appetite. In the song, the enemy boasts, "my desire [nephesh] shall have its fill of them" (Exo 15:9), and is answered by the wind of God (15:10). The enemy's appetite and God's fury meet over the same people. Already read in F v4 §8.4 ("the enemy's soul and the pursued soul").
    nodes here: #1005414 #1005420 #1005414; 1 elsewhere
#14276 [prior-capture/statement/inner_being, this run] Part 2 verses: what they add: The body's end of rivalrous anger: "The wicked man sees it and is angry; he gnashes his teeth and melts away; the desire of the wicked will perish!" (Psa 112:10). What he sees is the righteous man, whose "horn is exalted in honor" (112:9). Seeing the rival's rise ends in the angry one dissolving, not in the spear of 1Sa 18; Contrast seat: "His heart is steady; he will not be afraid" (112:8), said of the righteous one, two verses before. The seat is again named in the one the anger is aimed at (see Neh 4:6 above). Genuine; Rivalry among the disciples: "when the ten heard it, they were indignant at the two brothers" (Mat 20:24 = Mar 10:41). What they heard was Jesus's answer about the two brothers' place: "to sit at my right hand and at my left is not mine to grant" (Mat 20:23; Mar 10:40); Jesus answers by redefining greatness: "You know that the rulers of the Gentiles lord it over them … It shall not be so among you. But whoever would be great among you must be your servant" (Mat 20:25–26; Mar 10:42–43); The anger at a rival's rise is not rebuked directly. The standing it is about is re-defined, so the rise it resented no longer counts. This is a reframing, the §9 and §6 move used on rivalry; Seat : none in-verse.
    nodes here: #1248432 #1248434 #1248439 #1248440; 9 elsewhere
#14279 [prior-capture/statement/inner_being, this run] Where it comes from. Every verse, or the one next to it, names a source, and the sources are inner: Passions at war within: "What causes quarrels and what causes fights among you? Is it not this, that your passions are at war within you? You desire and do not have, so you murder. You covet and cannot obtain, so you fight and quarrel" (Jam 4:1–2). The outer fight is the inner war carried outward; The flesh: "for you are still of the flesh. For while there is jealousy and strife among you, are you not of the flesh and behaving only in a human way?" (1Cor 3:3), after "I could not address you as spiritual people, but as people of the flesh" (3:1); Conceit: "Let us not become conceited, provoking one another, envying one another" (Gal 5:26). "He is puffed up with conceit and understands nothing. He has an unhealthy craving for controversy" (1Ti 6:4); Appetite: the dividers "do not serve our Lord Christ, but their own appetites [belly]" (Rom 16:18); Envy and selfish ambition behind a good act: "Some indeed preach Christ from envy and rivalry, but others from good will … The former proclaim Christ out of selfish ambition, not sincerely but thinking to afflict me" (Phili 1:15–17). The same outward act, preaching, has opposite inner sources; A depraved mind: "constant friction among people who are depraved in mind and deprived of the truth, imagining that godliness is a means of gain" (1Ti 6:5); Controversies themselves: "foolish, ignorant controversies … breed quarrels" (2Ti 2:23); "avoid foolish controversies, genealogies, dissensions, and quarrels about the law" (Tit 3:9).
    nodes here: #1506775 #1506780; 32 elsewhere
#15589 [prior-capture/statement/inner_being, this run] The poor appealing to others: "The poor use entreaties, but the rich answer roughly" (Pro 18:23); "you hear the desire of the afflicted" (Psa 10:17); "he cry to the Lord against you" (Deu 15:9).
    nodes here: #1261609 #1261610 #1261611; 9 elsewhere
#15959 [prior-capture/statement/inner_being, this run] 1.8 Flesh as a way of knowing: "we regard no one according to the flesh. Even though we once regarded Christ according to the flesh" (2Co 5:16); "set their minds on the things of the flesh … the Spirit" (Rom 8:5) [D3]; "the desires of the flesh and the mind" (Eph 2:3); "his sensuous mind [mind of flesh]" (Col 2:18); "I myself serve the law of God with my mind, but with my flesh …" (Rom 7:25)
    nodes here: #1491911 #1491913 #1491916 #1491914 #1491911 #1491914; 18 elsewhere
#16749 [prior-capture/statement/inner_being, this run] Jeroboam — the promise, then the fear.; Before: "you shall reign over all that your soul desires" (1Ki 11:37), on the condition of 11:38, "if you will … walk in my ways".; "Jeroboam said in his heart, 'Now the kingdom will turn back …' the heart of this people will turn again to their lord … and they will kill me" (12:26–27).; After: "So the king took counsel and made two calves of gold" (12:28).; [Claude reading] The king fears the people's heart turning, so he turns their worship. His own heart's fear overrides the promise he was given. See Batch C §1.1 (soul-desire as the scope of rule).
    nodes here: #1163395 #1163398 #1163399 #1163398; 5 elsewhere
#16755 [prior-capture/statement/inner_being, this run] 1.5 Rule turned inward: "he who rules his spirit [is better] than he who takes a city" (Pro 16:32) [H1]; "If the anger [*spirit*] of the ruler rises against you, do not leave your place, for calmness will lay great offenses to rest" (Ecc 10:4) → Batch F §9.5 ("holding the spirit back"); "let the peace of Christ rule [*umpire*] in your hearts" (Col 3:15); "having his desire under control [*authority over his own will*] … determined this in his heart" (1Co 7:37); "after it was sold, was it not at your disposal [*authority*]? Why is it that you have contrived this deed in your heart?" (Act 5:4); "while applying my heart … when man had power over man to his hurt" (Ecc 8:9); God "does not give him power to enjoy them" (Ecc 6:2); "Let every soul be subject to the governing authorities" (Rom 13:1); [Claude reading] Words for rule and authority are applied to the self's own components: a man rules his spirit, peace rules the heart, a person has authority over his own will. Ananias shows the reverse: authority over what he owned, with the heart left unruled.
    nodes here: #1482990 #1482997 #1482998 #1287512 #1483004; 24 elsewhere
#17075 [prior-capture/statement/inner_being, this run] 3.4 Flesh and passion: "the works of the flesh are evident: sexual immorality, impurity, sensuality" (Gal 5:19); "abstain from the passions of the flesh, which wage war against your soul" (1Pe 2:11); "indulged in sexual immorality and pursued unnatural desire [*other flesh*]" (Jude 7); "do not get drunk with wine, for that is debauchery, but be filled with the Spirit" (Eph 5:18) [D3] — filled with wine vs filled with the Spirit; [lexical] Flesh = genitals in Eze 16:26 ("lustful [*great of flesh*] neighbors") and Eze 23:20.; Ezekiel: "defiled her with their whoring lust … she turned from them in disgust [*her nephesh*]" (Eze 23:17–18). The soul turns away in revulsion from what it lusted after.
    nodes here: #1512347 #1512352; 16 elsewhere
#17174 [prior-capture/statement/inner_being, this run] 11. Cross-cutting observations for Batch C [Claude reading]: The soul is the desiring self. In the OT, *nephesh* is the ordinary subject of "want / crave / long / thirst", from appetite for meat (Deu 12:20) to thirst for God (Psa 42:1–2). The same *nephesh* is the life that enemies seek (§7.5) and the life that is precious (§1.7). Desire and vitality are one word.; The heart is where orientation is set, held, divided or hardened. It plans, forms intentions, resolves, seeks, turns, is whole or not whole, and is stubborn or hardened. Many of these are expressed as setting / directing / inclining the heart (1Sa 7:3; Jos 24:23; 2Ch 19:3; 30:19). This extends Batch B's "attention = setting the heart" into will.; The human spirit carries energy and disposition, more than choice. It is "moved" to give (Exo 35:21), "fervent" (Rom 12:11), "willing" against weak flesh (Mat 26:41), patient or proud (Ecc 7:8), ruled (Pro 16:32), hardened with the heart (Deu 2:30), not faithful (Psa 78:8), and crushed or contrite (Psa 34:18; 51:17). Planning and choosing are rarely predicated of the human spirit [observation, not a count].; Heart and spirit are paired in the orientation verses (Exo 35:21; Deu 2:30; Psa 51:17; 78:8; Isa 57:15; Eze 11:19; 36:26). Heart and soul are paired in the "all your heart and all your soul" formula for seeking and returning (Deu 4:29; 1Ki 8:48; 2Ch 15:12).; Flesh changes role across the corpus.; OT: flesh longs and faints for God with the soul (Psa 63:1; 84:2). The "heart of flesh" is God's gift (Eze 36:26).; NT: flesh is the main subject of wrong desire (Gal 5:16–17; 1Jo 2:16), set against the Spirit and the soul (1Pe 2:11) and weak beside a willing spirit (Mat 26:41).; 2Co 3:3 ("tablets of fleshly hearts") keeps the OT positive use inside the NT.; God's Spirit relates to orientation as giver and as the one resisted.; Giver: good Spirit leading (Psa 143:10), patience (Gal 5:22), hope (Rom 5:5; 15:13), received on repentance (Act 2:38).; Resisted: rebelled against and grieved (Isa 63:10), disregarded (1Th 4:8), bypassed in plans (Isa 30:1).; The Spirit also desires against the flesh (Gal 5:17) and wills (1Co 12:11).
    nodes here: #1490607 #1490613 #1491024 #1491026 #1510190 #1491023; 60 elsewhere
#17267 [prior-capture/statement/inner_being, this run] b. Greek *sarx*: *Neutral uses continue:* one flesh; all flesh; "the Word became flesh" (Joh 1:14); "in the days of his flesh" (Heb 5:7); "flesh and blood" (Heb 2:14; Mat 16:17); "a thorn … in the flesh" (2Co 12:7); "our bodies had no rest … fighting without and fear within" (2Co 7:5).; *Pauline and Petrine ethical flesh — flesh as an inner orientation:*; "the desires of the flesh and the desires of the eyes" (1Jo 2:16); "the passions of our flesh, carrying out the desires of the flesh and the mind" (Eph 2:3); "the works of the flesh" (Gal 5:19); "crucified the flesh with its passions and desires" (Gal 5:24); "nothing good dwells in me, that is, in my flesh. For I have the desire to do what is right, but not the ability to carry it out" (Rom 7:18); "I myself serve the law of God with my mind, but with my flesh I serve the law of sin" (Rom 7:25); "the mind that is set on the flesh is hostile to God" (Rom 8:7); "sensuous mind" = mind of the flesh (Col 2:18) [lexical]; "confidence in the flesh" (Phili 3:3–4); "boast according to the flesh" (2Co 11:18); "judge according to the flesh" (Joh 8:15); "regard no one according to the flesh" (2Co 5:16); "plans according to the flesh" (2Co 1:17); [Claude reading] Flesh here is no longer just the body. It is a way the inner person is *oriented*, with its own desires and "mind".
    nodes here: #1510189 #1510190 #1491909 #1491911 #1491913 #1491916 #1490409 #1490411 #1490413 #1478327 #1478334 #1478338 #1478339 #1510192 #1491914 #1491911 #1491914; 47 elsewhere
#17410 [prior-capture/statement/inner_being, this run] Seeing, coveting, taking.: Achan, in his own words: *"when I saw among the spoil a beautiful cloak … then I coveted them and took them. And see, they are hidden"* (Jos 7:21).; The woman: *"saw … to be desired … took"* (Gen 3:6).; The same three acts stand in both verses, and the second adds hiding (10.11).; Micah adds the night and the power: *"Woe to those who devise wickedness and work evil on their beds! When the morning dawns, they perform it, because it is in the power of their hand. They covet fields and seize them"* (Mic 2:1–2). The covetous wish is planned in bed and carried out when there is power to do it.
    nodes here: #994221; 8 elsewhere
#17419 [prior-capture/statement/inner_being, this run] Lures: *"each person is tempted when he is lured and enticed by his own desire"* (Jam 1:14). The bait comes before the conceiving of 1:15
    nodes here: #1506390 #1506393 #1506396
#17441 [prior-capture/statement/inner_being, this run] Nothing to desire. *"he had no form or majesty that we should look at him, and no beauty that we should desire him. He was despised and rejected by men"* (Isa 53:2–3).; Compare the woman's look at the tree. That look found something "to be desired" and took it. Here the look found nothing to desire and turned away.; I read that the one who *"has borne our griefs"* (53:4) is the one the desiring eye passed over.
    nodes here: #1307387 #1307393; 3 elsewhere
#17443 [prior-capture/statement/inner_being, this run] 7. The craving named in a place (10.6 *Unmet, and wanting against God*): *"the name of that place was called Kibroth-hattaavah, because there they buried the people who had the craving"* (Num 11:34). The place is named "graves of craving".; *"they ate and were well filled, for he gave them what they craved. But before they had satisfied their craving"* (Psa 78:29–30). They were filled, and the craving was not satisfied. I read that the craving was not the hunger. Filling the stomach did not end it.; *"they soon forgot his works; they did not wait for his counsel. But they had a wanton craving in the wilderness, and put God to the test"* (Psa 106:13–14). The verses put forgetting and not waiting first. *"he gave them what they asked, but sent a wasting disease among them"* (106:15).; Paul: *"these things took place as examples for us, that we might not desire evil as they did"* (1Co 10:6).
    nodes here: #1483259 #1483260 #1483263 #1483263; 6 elsewhere
#17444 [prior-capture/statement/inner_being, this run] Two hungers at a gate.; Lazarus *"desired to be fed with what fell from the rich man's table"* (Luk 16:21).; The younger son was *"longing to be fed with the pods that the pigs ate, and no one gave him anything. But when he came to himself"* (Luk 15:16–17).; In both, the want goes unanswered by the one who could answer it. For the younger son, the unmet want is where he comes to himself.
    nodes here: #1434191; 1 elsewhere
#17467 [prior-capture/statement/inner_being, this run] 12. Desire at the end (10.6 *Wanting and death*; Ch 2): *"desire fails, because man is going to his eternal home"* (Ecc 12:5). Wanting itself grows old.; *"they desire a better country, that is, a heavenly one … If they had been thinking of that land from which they had gone out, they would have had opportunity to return"* (Heb 11:15–16). The desire is shown by not going back.; *"Do not long for the night, when peoples vanish in their place"* (Job 36:20). This goes to Ch 2, *Wanting to die*.; *"he departed with no one's regret"* (2Ch 21:20). A death that no one desired back goes to Ch 2, *What death is*.
    nodes here: #1284867 #1502956 #1502957; 2 elsewhere
#17641 [prior-capture/statement/inner_being, this run] To contend with God: "If one wished to contend with him, one could not answer him once in a thousand times" (Job 9:3). Four chapters later he says "I desire to argue my case with God", and turns from the friends: "worthless physicians are you all" (13:3–4). Change of character: the wish first judged hopeless is later declared. 10.5 has Job 9:34–35.
    nodes here: #1236506; 3 elsewhere
#17856 [prior-capture/statement/inner_being, this run] 4. Jealousy as not yet grown (10.6 *Jealousy and envy*): *"But I, brothers, could not address you as spiritual people, but as people of the flesh, as infants in Christ. I fed you with milk … for while there is jealousy and strife among you, are you not of the flesh and behaving only in a human way? For when one says, 'I follow Paul,' and another, 'I follow Apollos'"* (1Co 3:1–4).; The figure is infancy. Jealousy is named as the sign of not having grown. It shows in attaching oneself to a favourite teacher.; Compare 1Pe 2:2, already in 10.6: *"Like newborn infants, long for the pure spiritual milk, that by it you may grow up"*. One infancy longs for milk in order to grow. The other stays on milk and quarrels.; *"The night is far gone … Let us walk properly as in the daytime … not in quarreling and jealousy. But put on the Lord Jesus Christ, and make no provision for the flesh, to gratify its desires"* (Rom 13:12–14). Before it: *"the hour has come for you to wake from sleep"* (13:11).; The figure is waking at daybreak. Jealousy belongs to the night.; The answer is a garment, "put on", not a stronger will. It goes with refusing to make "provision" for the flesh's desires.
    nodes here: #1475362 #1475363 #1475365; 12 elsewhere
#17857 [prior-capture/statement/inner_being, this run] 5. Where a desire ends (10.6 *Evil desire*): *"The desire of the righteous ends only in good, the expectation of the wicked in wrath"* (Pro 11:23). With Psa 112:10, "the desire of the wicked will perish!". I read the proverbs judging a desire by where it ends.
    nodes here: #1276165 #1276166 #1276168 #1276169 #1276170 #1276171 #1248439 #1248440 #1276168 #1276168 #1276168 #1276168
#17903 [prior-capture/statement/inner_being, this run] Compare: the eye again. 10.6 already has desire entering by the eye toward wrong (Mat 5:28; Pro 6:25), and the woman who "saw that the tree … was a delight to the eyes" (Gen 3:6; §6). In Psa 27 the act is the same, looking with desire, and it is turned to the Lord. I read that Scripture does not cure desiring by looking away. It changes what is looked at. The verses set these looks side by side by their words. The reading of them together is mine.
    nodes here: #1280182 #994214
#17964 [prior-capture/statement/inner_being, this run] I read the creatures' thirst as the picture Scripture uses for the soul's. In Psalm 104 both are met by one open hand. Psa 145:16, in 10.6, says the same: "you satisfy the desire of every living thing".
    nodes here: #1261571 #1261572 #1261575 #1261575
#18594 [prior-capture/statement/inner_being, this run] What they add: Lost and perishing are one word. The lost sheep, coin and son of Luk 15 (15:4, 8, 24, 32), "to seek and to save the lost" (Luk 19:10), "should not perish" (Joh 3:16), and the lost sheep of Israel (Psa 119:176; Jer 50:6; Eze 34:4, 16; Mat 10:6; 15:24). In Luk 15:24 the father sets "dead" beside "lost". Woven in *Death spoken of in more than one way*.; Perishing as a present state, set against being saved. 1Co 1:18; 2Co 2:15; 4:3; 2Th 2:10, with its stated cause: "because they refused to love the truth". Set against it is eternal life (Joh 3:16; 10:28). Woven in the same subsection.; Inner things perish. Hope (Job 8:13; Pro 10:28; Lam 3:18; Eze 19:5; 37:11), courage, literally the heart (Jer 4:9), wisdom and counsel (Isa 29:14; Jer 49:7; Eze 7:26), truth (Jer 7:28), and the heart corrupted by a bribe (Ecc 7:7). Woven in *Death in the living*.; One person destroying another. 1Co 8:11; Rom 14:15. Woven in *Death in the living*, with a pointer to 10.10.; Stated causes of perishing. Forgetting God and serving other gods (Deu 8:19–20; 30:18; Jos 23:16); not repenting (Luk 13:3, 5); not believing (Jude 5); desires to be rich (1Ti 6:9); "those who are far from you shall perish" (Psa 73:27); taking the sword (Mat 26:52); false witness (Pro 19:9; 21:28). Luk 13:3 and 2Th 2:10 are woven. The rest are carried by the death-in-the-living causes and stay here as sources for when those strands are read.; Readiness. "if I perish, I perish" (Est 4:16), woven in *Dying to the Lord*. "The righteous man perishes, and no one lays it to heart" (Isa 57:1), woven in *Those left behind*.; Not woven, for their strands: losing one's life to find it (Mat 10:39; 16:25; Mar 8:35; 17:33), which is Ch 5's; Luk 9:25 is pointed to from *Dying to the Lord*; "Teacher, do you not care that we are perishing?" (Mar 4:38; Mat 8:25; Luk 8:24), cited in 10.12; Jon 1:6, 14; 3:9, which are 10.13's and 13.1's
    nodes here: #1499204 #1499215; 54 elsewhere
#19680 [prior-capture/statement/inner_being, this run] 2 Corinthians 8:17 — "being himself very earnest he is going to you of his own accord": The chapter is about giving to the poor saints. It opens with the Macedonians: *"in a severe test of affliction, their abundance of joy and their extreme poverty have overflowed in a wealth of generosity"* (v2). They gave *"according to their means … and beyond their means, of their own accord"* (v3). That is the same word as in v17 (G0830, *authairetos*, "self-chosen"). The order of their giving is set out: *"they gave themselves first to the Lord and then by the will of God to us"* (v5). Their own accord and the will of God stand side by side in one sentence.; Paul will not command the Corinthians: *"I say this not as a command, but to prove by the earnestness of others that your love also is genuine"* (v8). He presses them on the gap between wanting and doing: *"finish doing it as well, so that your readiness in desiring it may be matched by your completing it"* (v11); *"if the readiness is there, it is acceptable according to what a person has"* (v12). The readiness (G4288) and the desiring (G2309) have to be matched by completing.; Titus is described the same way: *"thanks be to God, who put into the heart of Titus the same earnest care I have for you. For he not only accepted our appeal, but being himself very earnest he is going to you of his own accord"* (v16–17). The verse holds three things together: God put the care into his heart (G1325, G2588); he accepted the appeal; he goes of his own accord, out of his own earnestness (G4705); The text does not set them against each other or explain how they fit. I read it as saying that what God put into the heart became Titus's own, so that he goes because he wants to.; The outcome is stated only as his going. Another brother is sent who is *"more earnest than ever because of his great confidence in you"* (v22). The aim is that the giving be honourable *"not only in the Lord’s sight but also in the sight of man"* (v21).
    nodes here: #1488744 #1488745; 21 elsewhere
#20124 [prior-capture/statement/inner_being, this run] A will turned toward ruin. *"those who desire to be rich fall into temptation, into a snare"* (1Ti 6:9). *"whoever wishes to be a friend of the world makes himself an enemy of God"* (Jam 4:4).
    nodes here: #1499203 #1499204 #1499207; 3 elsewhere
#25618 [layer-3.1/statement/inner_being, this run] A person wills to carry out an act of their own, the desire aimed at a deed that follows it: Solomon to build (1Ki 9:1, 1Ki 9:19, 2Ch 8:6), Job to argue his case (Job 13:3), Elihu to justify Job (Job 33:32), the remnant to go to Egypt (Jer 42:22), the tower builder (Luk 14:28), Pilate to release Jesus (Luk 23:20), the tribune to know the charge (Act 22:30, Act 23:28), Felix to do the Jews a favour (Act 24:27), the leaders to hear Paul (Act 28:22) and Paul that men pray (1Ti 2:8).
    nodes here: #1163424 #1163425 #1163884 #1163885 #1211828 #1211829 #1236506 #1236674 #1335685 #1431099 #1435785 #1438515 #1439743 #1462070 #1467659 #1467877 #1468247 #1483510 #1490488 #1490579 #1498571 #1498753 #1498825; traces #25208 #25220 #25261 #25262 #25254 #23187
#25619 [layer-3.1/link/inner_being, this run] At Gal 6:13 the wish to have the readers circumcised is linked to a further aim, that those who wish it may boast in their flesh: the willed act serves a boast.
    nodes here: #1490488; traces #23751
#25620 [layer-3.1/party/inner_being, this run] God, or Christ, is the one who desires: he chooses Zion for his dwelling (Psa 132:13, Psa 132:14, Psa 68:16), wills people to be saved (1Ti 2:4), wills to show his purpose or his wrath (Heb 6:17, Rom 9:22), does what he desires (Job 23:13), and Christ asks that his own be with him (Joh 17:24); here desire is a deciding will that is carried out.
    nodes here: #1240746 #1263505 #1263518 #1263571 #1386335 #1410189 #1411906 #1412801 #1454895 #1474616 #1499236 #1502533 #1502541 #1503824; traces #25209 #25221 #25265 #25258
#25621 [layer-3.1/statement/inner_being, this run] What God desires is set against an alternative he does not desire: steadfast love and mercy rather than sacrifice (Hos 6:6, Mat 9:13, Mat 12:7), and a prepared body rather than sacrifices and offerings (Heb 10:5, Heb 10:8); the object is a relational good preferred to a ritual act.
    nodes here: #1386335 #1410189 #1412801 #1502533 #1502541; traces #25221
#25622 [layer-3.1/statement/inner_being, this run] Desire is refused by command, the refusal laid on the one who would desire: not to desire the house of the neighbour (Deu 5:21), the delicacies of a ruler or of a stingy man (Pro 23:3, Pro 23:6), to be with evil men (Pro 24:1) or the beauty of a woman in the heart (Pro 6:25), and at 1Cor 10:6 the past is an example so that we might not desire evil.
    nodes here: #1071309 #1280139 #1280155 #1280166 #1280182 #1483259; traces #25233 #25241 #25251
#25623 [layer-3.1/party/inner_being, this run] Desire is given an owner other than the will of the person: the flesh (Gal 5:16, Gal 5:17, Gal 5:24, Rom 13:14, Eph 2:3), the eyes and the world (1Jo 2:16, 1Jo 2:17), the devil whose desires the hearers do (Joh 8:44), and other things that enter and choke the word (Mar 4:19); the person carries out desires that belong to another source.
    nodes here: #1420476 #1454286 #1475365 #1490413 #1490612 #1491023 #1491913 #1510189 #1510192 #1510699; traces #25210
#25624 [layer-3.1/statement/inner_being, this run] Desire of the flesh is met by a counter-act of the believer: walking by the Spirit so as not to gratify it (Gal 5:16), crucifying the flesh with its desires (Gal 5:24), making no provision for it (Rom 13:14), putting off the old self corrupt through deceitful desires (Eph 4:22) and putting evil desire to death (Col 3:5); at Gal 5:17 the desires of the flesh and of the Spirit oppose each other.
    nodes here: #1475365 #1490413 #1490612 #1491023 #1492999 #1495871; traces #25210
#25625 [layer-3.1/statement/inner_being, this run] Desire is acted out in conduct: the grumblers of Jude 16 follow their own sinful desires beside loud boasting, the cities of Jude 7 pursued other flesh, and at Jam 4:2 desire that does not have turns to murder, fighting and quarrelling.
    nodes here: #1506775 #1512255 #1512352; traces #23752 #24166 #25256 #25249
#25626 [layer-3.1/party/inner_being, this run] The desire of a person is granted, satisfied, heard or cut off by another: the Lord gives the desires of the heart (Psa 37:4, Psa 21:2, Psa 20:4), hears the desire of the afflicted (Psa 10:17), fulfils and satisfies it (Psa 145:16, Psa 145:19, Isa 58:11, Jer 50:19), and David or Jeroboam is to reign over what his heart desires (2Sa 3:21, 1Ki 11:37); it is taken away at Eze 24:25, broken off at Job 17:11, denied enjoyment at Ecc 6:2 and, for the wicked, not granted (Psa 140:8, Psa 112:10).
    nodes here: #1141085 #1141086 #1145078 #1163399 #1163400 #1237406 #1248439 #1260798 #1261572 #1261610 #1262107 #1264119 #1264347 #1264373 #1275755 #1276165 #1278508 #1278654 #1281282 #1287506 #1294111 #1294130 #1319488 #1351947 #1351949; traces #25211 #25223 #25240 #25245
#25627 [layer-3.1/statement/inner_being, this run] Desire is drawn by a quality of its object: the tree seen as good for food and to be desired to make one wise (Gen 3:6), the rules of the Lord more to be desired than gold (Psa 19:10), steadfast love as what is desired in a man (Pro 19:22); wisdom outweighs what one may desire (Pro 3:15, Pro 8:11), and the servant has no beauty to draw desire (Isa 53:2).
    nodes here: #994221 #1263531 #1278399 #1280572 #1280584 #1307393; traces #25212 #25224 #25257 #25266 #25238
#25628 [layer-3.1/link/inner_being, this run] Seeing comes before desiring and desiring before taking: at Gen 3:6 the woman saw the tree as desirable, took of its fruit, ate and gave to her husband, and at Deu 21:11 a man sees a beautiful captive and desires to take her as wife.
    nodes here: #994221 #1081735; traces #25257 #25242
#25629 [layer-3.1/party/inner_being, this run] Desire is directed at another person: the woman toward her husband, who rules over her (Gen 3:16), the beloved toward her (Song 7:10), the king toward the beauty of the bride (Psa 45:11), a man toward a captive woman (Deu 21:11), Paul toward the Thessalonians with great desire to see them (1Th 2:8, 1Th 2:17) and toward Christ, to depart and be with him (Phili 1:23); at Gen 4:7 sin is the one whose desire is for Cain, and he must rule over it.
    nodes here: #979796 #993065 #993066 #1081735 #1263482 #1290189 #1494055 #1497039 #1497263; traces #25213 #25225 #25232 #24011
#25630 [layer-3.1/statement/inner_being, this run] The longing for a good to come stands in a circumstance of lack or delay: prophets and kings did not see it (Luk 10:24), the disciples will not see it (Luk 17:22), Esau was rejected though he sought it with tears (Heb 12:17), Herod had long desired to see Jesus (Luk 23:8), and the prophet did not desire the day of sickness (Jer 17:16).
    nodes here: #1264078 #1325406 #1389644 #1431409 #1433964 #1436673 #1437267 #1502956 #1504011 #1508411 #1514898; traces #25214
#25631 [layer-3.1/link/inner_being, this run] The willing of the good stands beside its doing: at Rom 7:18 the desire to do right is present without the ability to carry it out, at 2Cor 8:10 and 2Cor 8:11 the desire begun a year earlier is to be matched by completing, at Heb 13:18 the desire is to act honourably, and at 2Ti 3:12 the desire to live a godly life is followed by persecution.
    nodes here: #1478213 #1478338 #1483265 #1483278 #1483286 #1488155 #1488745 #1488746 #1499199 #1500128 #1503566 #1503926; traces #25215
#25632 [layer-3.1/statement/inner_being, this run] A person acts by their own will, free of compulsion: each drank as he desired under the edict (Est 1:8), the Levite comes when he desires (Deu 18:6), Jesus called those he desired (Mar 3:13), the witnesses strike as often as they desire (Rev 11:6), slaves were freed according to their desire (Jer 34:16), and the remnant desire to return to Judah (Jer 44:14).
    nodes here: #1068319 #1068321 #1068322 #1233824 #1280750 #1280751 #1289201 #1319422 #1319460 #1319461 #1425251 #1482997 #1516640; traces #25216 #25228 #25263
#25633 [layer-3.1/statement/inner_being, this run] The working of the will is given a measure by what stands with it: at 1Cor 7:37 the desire is held under control by one firmly established in his heart, and at Pro 19:2 desire without knowledge is not good, set beside haste that misses the way.
    nodes here: #1280751 #1482997; traces #25252 #25236
#25634 [layer-3.1/statement/inner_being, this run] The desiring is located in the soul: at Exo 15:9, Pro 13:2, Song 6:12, Isa 58:10, Isa 58:11, Jer 34:16, Jer 44:14, Jer 50:19 and Mic 7:3 the word rendered desire is nephesh, the soul, so the soul itself is the one that reaches out, and at Pro 19:2 the soul stands for the person who desires.
    nodes here: #1005420 #1276606 #1280751 #1289201 #1294111 #1294130 #1319422 #1319460 #1319488 #1393530; traces #25235 #25236
#25635 [layer-3.1/statement/inner_being, this run] Desire is set on food, drink and the goods of the body: meat eaten in the towns as much as one desires (Deu 12:15, Deu 12:20, Deu 12:21), whatever the appetite craves (Deu 14:26), the first-ripe fig (Mic 7:1), what fell from the table of the rich man (Luk 16:21), old wine over new (Luk 5:39) and what the eyes desired (Ecc 2:10); at Ecc 12:5 desire fails as a man goes to his eternal home.
    nodes here: #1068261 #1068269 #1075497 #1079468 #1280139 #1280155 #1284867 #1284979 #1393833 #1430741 #1434191; traces #25218 #25230 #25234 #25259 #25244
#25636 [layer-3.1/party/inner_being, this run] The desire of one person is met by another who sets its measure: Hiram supplied timber as Solomon desired (1Ki 5:8, 1Ki 5:10, 1Ki 9:11), Solomon gave the queen of Sheba what she desired (1Ki 10:13, 2Ch 9:12), the young woman was given what she desired (Est 2:13), the king promises Barzillai what he desires (2Sa 19:38), the Ziphites offer to meet the desire of the king (1Sa 23:20) and Jesus grants the woman as she desires (Mat 15:28); Job did not withhold what the poor desired (Job 31:16).
    nodes here: #1131776 #1144046 #1155309 #1157247 #1163439 #1163441 #1163460 #1202270 #1231771 #1231772 #1240892 #1407335; traces #25219 #25231 #25260 #25243 #25264
#25637 [layer-3.1/statement/inner_being, this run] At 1Sa 18:25 a stated desire covers a hidden plan: Saul has David told that the king desires no bride-price but foreskins of the Philistines, while his thought is to make David fall by their hand.
    nodes here: #1125661; traces #23453
#25638 [layer-3.1/statement/inner_being, this run] Desire is set on what is forbidden or harmful: the wife and goods of the neighbour (Deu 5:21), the beauty of the adulteress (Pro 6:25), evil (Pro 21:10, 1Cor 10:6), violence (Pro 13:2), the company of evil men (Pro 24:1), the fill of plunder (Exo 15:9) and the evil wish uttered by the great man (Mic 7:3); at Psa 10:3 the craving of the wicked is itself what he boasts of.
    nodes here: #1005420 #1071309 #1248502 #1248503 #1255199 #1260330 #1276606 #1278340 #1280166 #1280182 #1281289 #1307342 #1393530 #1420476 #1454286 #1475365 #1483259 #1490413 #1490612 #1491023 #1491913 #1492999 #1495871 #1499203 #1499215 #1506396 #1506775 #1506795 #1509559 #1509573 #1510189 #1510192 #1510699 #1512255 #1512352; traces #25222 #23749 #24163
#25639 [layer-3.1/link/inner_being, this run] The outcome of desire follows the one who desires: the desire of the righteous is granted and ends in good (Pro 10:24, Pro 11:23), a fulfilled desire brings sweetness and is called a tree of life (Pro 13:12, Pro 13:19), the desire of the wicked perishes (Psa 112:10), and the desire of the sluggard kills him because his hands refuse to labour (Pro 21:25).
    nodes here: #1248439 #1275755 #1276165 #1278508 #1278654 #1281282; traces #25237
#25640 [layer-3.1/statement/inner_being, this run] Desire reaches toward a good not yet had: to see what the disciples see (Luk 10:24), a day of the Son of Man (Luk 17:22), the Passover before suffering (Luk 22:15), a sight of Jesus (Luk 23:8), the blessing (Heb 12:17), a better, heavenly country (Heb 11:16), life and good days (Psa 34:12, 1Pe 3:10), the water of life (Rev 22:17) and, under a woe, the day of the Lord (Amo 5:18).
    nodes here: #1264078 #1325406 #1389644 #1431409 #1433964 #1436673 #1437267 #1502956 #1504011 #1508411 #1514898; traces #25214 #25226 #25255
#25641 [layer-3.1/statement/inner_being, this run] Desire for the good is a pursuit urged on the hearer: to earnestly desire the higher gifts (1Cor 12:31), to seek the spiritual gifts after love (1Cor 14:1), to desire to prophesy (1Cor 14:39), to aspire to oversight (1Ti 3:1) and to show the same earnestness (Heb 6:11); the heart desire of Paul is joined to prayer (Rom 10:1).
    nodes here: #1478213 #1478338 #1483265 #1483278 #1483286 #1488155 #1488745 #1488746 #1499199 #1500128 #1503566 #1503926; traces #25215 #25227 #24164 #25253
#25642 [layer-3.1/statement/inner_being, this run] Desire is set on God himself, his name and his remembrance: no one on earth is desired besides him (Psa 73:25), his name is the desire of the soul (Isa 26:8), Judah, having sworn with the whole heart, sought him with the whole of their will and found him (2Ch 15:15); at Job 21:14 the wicked say they do not desire the knowledge of his ways.
    nodes here: #1207899 #1238012 #1264014 #1264016 #1304303; traces #25217 #25229
#25643 [layer-3.1/link/inner_being, this run] Desire works in a sequence that ends in harm: at Jam 1:14 and Jam 1:15 a person is drawn and baited by a desire that is his own, which conceives and gives birth to sin, and sin grown brings death; at 1Ti 6:9 the wish to be rich leads into temptation, a snare and further harmful desires whose end is ruin and destruction.
    nodes here: #1499203 #1499215 #1506396 #1506795; traces #24594 #24595 #24731 #25248 #25250
#25644 [layer-3.1/statement/inner_being, this run] The desiring is stopped by a negator that reaches it: forbidden by command at Deu 5:21, Pro 6:25, Pro 23:3, Pro 23:6, Pro 24:1 and 1Cor 10:6; denied as a fact by the speaker at Job 21:14, Jer 17:16, Heb 10:5, Heb 10:8 and Luk 5:39; the gratifying of the flesh refused at Rom 13:14 and Gal 5:16; and the enemies are not to voice their desire, nor the wicked be granted theirs, at Psa 35:25 and Psa 140:8.
    nodes here: #1071309 #1238012 #1255199 #1260330 #1280139 #1280155 #1280166 #1280182 #1325406 #1430741 #1475365 #1483259 #1490612 #1502533 #1502541; traces #25290 #25291 #25298 #25310
#25645 [layer-3.1/statement/inner_being, this run] What is desired is ranked against another thing or named by its quality: steadfast love and mercy over sacrifice (Hos 6:6, Mat 9:13, Mat 12:7), the rules of the Lord over gold (Psa 19:10), wisdom over the things desired (Pro 3:15, Pro 8:11), being with Christ as far better (Phili 1:23), a better country (Heb 11:16), the higher and spiritual gifts (1Cor 12:31, 1Cor 14:1), and an object called beautiful, good, evil, other, new, right, noble or godly (Deu 21:11, Psa 34:12, Pro 21:10, Mar 4:19, Luk 5:39, Rom 7:18, 1Ti 3:1, 2Ti 3:12).
    nodes here: #1081735 #1263531 #1264078 #1278340 #1280572 #1280584 #1386335 #1410189 #1412801 #1420476 #1462070 #1483265 #1483278 #1494055 #1499199 #1500128 #1502956 #1503566 #1508411; traces #25292 #25296 #25299 #25294
#25646 [layer-3.1/statement/inner_being, this run] The desire is stated as unmet by a negated sequel: the seeing does not come (Luk 10:24, Luk 17:22), the blessing is refused to Esau (Heb 12:17), the right is not carried out (Rom 7:18), the remnant do not return (Jer 44:14), goods are held without the power to enjoy them (Ecc 6:2), those who desire do not have (Jam 4:2), and at Isa 53:2 no form or beauty is there to draw desire to the servant.
    nodes here: #1307393 #1319460 #1319461 #1431409 #1436673 #1478338 #1504011 #1506775; traces #25293 #25305 #25351 #25344
#25647 [layer-3.1/party/inner_being, this run] God is the one toward whom human desire is turned and from whom its answer comes: he hears, grants, allows by his blessing and his chosen place, makes it prosper or takes it away (Deu 12:15, Deu 12:20, Deu 12:21, Deu 14:26, Deu 18:6, 2Sa 23:5, Psa 10:17, Psa 37:4, Isa 58:11, Jer 50:19, Eze 24:25), the request of the lips is not withheld (Psa 21:2), the rich man lacks nothing he desires (Ecc 6:2), and desire is put to him as a request at Horeb, against the wicked and for Israel (Deu 18:16, Psa 140:8, Rom 10:1).
    nodes here: #1068261 #1068269 #1068319 #1068321 #1068322 #1073826 #1075497 #1079468 #1145078 #1260330 #1261610 #1264347 #1264373 #1287506 #1294130 #1319488 #1351947 #1351949 #1478213; traces #25328 #25327 #25297 #25317 #25303 #25280
#25648 [layer-3.1/link/inner_being, this run] Desire is carried into asking: the queen receives what she desired and asked (1Ki 10:13, 2Ch 9:12), the desire to learn is to be met by asking husbands at home (1Cor 14:35), not asking is why they do not have (Jam 4:2), and at Mic 7:3 the rulers ask for a bribe while the great man utters his desire, the two joined in one work.
    nodes here: #1155309 #1202270 #1393530 #1483510 #1506775; traces #25338 #25339 #25340 #25341
#25649 [layer-3.1/statement/inner_being, this run] The desire is measured by knowing and control: at Pro 19:2 desire lacking knowledge is judged not good, at 1Ti 1:7 the desire to teach the law lacks understanding, at Song 6:12 the soul acts before awareness, and at 1Cor 7:37 the will is held under control with no necessity pressing on it.
    nodes here: #1280750 #1280751 #1289201 #1482997 #1498825; traces #25301 #25302 #25304 #25311
#25650 [layer-3.1/statement/inner_being, this run] The desire is given a degree, a duration or a moral quality: an affectionate and great longing pressed into eager effort (1Th 2:8, 1Th 2:17), a desire held long (Luk 23:8) or begun a year earlier (2Cor 8:10), and desire named evil, senseless, harmful or unnatural (Col 3:5, 1Ti 6:9, Jude 7).
    nodes here: #1433964 #1495871 #1497039 #1497263 #1499203 #1499215 #1512352; traces #25309 #25314 #25313
#25651 [layer-3.1/link/inner_being, this run] At Jer 34:16 the slaves were set free according to their own desire, and taking them back into subjection is called profaning the name of the Lord: overriding the will of another person is set against God.
    nodes here: #1319422; traces #25306 #25348
#25652 [layer-3.1/statement/inner_being, this run] The desire is held by the soul or the heart as its owner: the soul desires at Deu 18:6, 2Sa 3:21, 1Ki 11:37, Pro 21:10, Mic 7:1 and Ecc 6:2, the heart holds its desires, plans and petitions at Job 17:11, Psa 20:4 and Psa 37:4, the enemies speak of their soul at Psa 35:25, the wicked boasts of what his soul desires at Psa 10:3, and at Eph 2:3 the wills of flesh and mind are carried out.
    nodes here: #1068321 #1068322 #1141085 #1163399 #1237406 #1248502 #1255199 #1260798 #1264373 #1278340 #1287506 #1393833 #1491913; traces #25271 #25272 #25273 #25276 #25279 #25288 #25289 #25277 #25284
#25653 [layer-3.1/party/inner_being, this run] God is the subject of the willing, moving from himself toward what he chooses: a place to dwell (Psa 68:16, Psa 132:13), steadfast love (Hos 6:6), the one he delights in (Mat 27:43), the saving of people (1Ti 2:4), the showing of his wrath and power (Rom 9:22) and of his unchanging purpose (Heb 6:17).
    nodes here: #1263505 #1263571 #1386335 #1411906 #1474616 #1499236 #1503824; traces #25320 #25325 #25269 #25333 #25281
#25654 [layer-3.1/party/inner_being, this run] Human desire is turned toward God, Christ or his day, or away from him: Job would argue his case with God (Job 13:3), the wicked do not desire his ways (Job 21:14) and renounce him (Psa 10:3), Judah seeks him (2Ch 15:15), his name is desired (Isa 26:8), the day of the Lord is desired under a woe (Amo 5:18), people seek to see Jesus (Luk 8:20, Luk 23:8), Paul desires to be with Christ (Phili 1:23), and the fathers reach for a heavenly country (Heb 11:16).
    nodes here: #1068261 #1068269 #1068319 #1068321 #1068322 #1073826 #1075497 #1079468 #1145078 #1207899 #1236506 #1238012 #1248502 #1248503 #1260330 #1261610 #1264373 #1287506 #1294130 #1304303 #1389644 #1431099 #1433964 #1435785 #1436673 #1438515 #1475365 #1478213 #1490413 #1494055 #1497039 #1498753 #1500128 #1502956 #1510699; traces #25326 #25321
#25655 [layer-3.1/statement/inner_being, this run] Desire is directed at another person or at what belongs to another: the woman at the tree and at her husband (Gen 3:6, Gen 3:16), the goods of a neighbour (Deu 5:21), a captive seen as beautiful (Deu 21:11), the beauty of the bride or of the adulteress (Psa 45:11, Pro 6:25), the fall of David (1Sa 18:25), evil men (Pro 24:1), and the readers Paul longs to see (1Th 2:8, 1Th 2:17).
    nodes here: #979796 #994221 #1071309 #1081735 #1125661 #1263482 #1276606 #1278340 #1278399 #1280166 #1280182 #1284867 #1289201 #1351947 #1351949 #1483286 #1497039 #1497263 #1498571; traces #25330 #25324 #25342 #25343
#25656 [layer-3.1/statement/inner_being, this run] Desire aims at an act, a state or a life of the one who desires: to build (1Ki 9:1, 1Ki 9:19, 2Ch 8:6), life (Psa 34:12), freedom (Jer 34:16), a place to live or return to (Jer 42:22, Jer 44:14), to justify oneself (Luk 10:29), to learn (1Cor 14:35), riches (1Ti 6:9), marriage (1Ti 5:11), a godly life (2Ti 3:12), to know the charge (Act 22:30, Act 23:28), to be fed or to eat the Passover (Luk 16:21, Luk 22:15), and to see Jesus (Luk 8:20, Luk 23:8).
    nodes here: #979796 #994221 #1125661 #1163424 #1163425 #1163884 #1163885 #1211828 #1211829 #1233824 #1264078 #1276606 #1284867 #1289201 #1319422 #1319488 #1335685 #1425251 #1431099 #1431409 #1433964 #1434191 #1435785 #1436673 #1437267 #1438515 #1439743 #1462070 #1467659 #1467877 #1475365 #1483510 #1488745 #1490413 #1492999 #1498753 #1498825 #1499203 #1499215 #1500128 #1503566 #1504011 #1510699; traces #25329 #25355 #25322 #25286 #25285 #25268 #25267 #25278 #25307
#25657 [layer-3.1/party/inner_being, this run] One person meets or measures the desire of another: Hiram and Solomon (1Ki 5:8, 1Ki 5:10, 1Ki 9:11), Solomon and the queen (1Ki 10:13, 2Ch 9:12), Abner and David (2Sa 3:21), the king and Chimham (2Sa 19:38), the keepers and the young woman (Est 2:13), Saul and the one thing he names as wanted (1Sa 18:25), and Jesus and the woman (Mat 15:28).
    nodes here: #1125661 #1141085 #1141086 #1144046 #1155309 #1157247 #1163439 #1163441 #1163460 #1202270 #1231771 #1231772 #1407335; traces #25323 #25331 #25275
#25658 [layer-3.1/link/inner_being, this run] At Mat 15:28 the great faith of the Canaanite woman stands before the granting of what she desires: faith precedes the meeting of her desire and her daughter is healed.
    nodes here: #1407335; traces #25345
#25659 [layer-3.1/link/inner_being, this run] The end of desire is set beside wrath or good: carrying out the desires of flesh and mind goes with being by nature children of wrath (Eph 2:3), the expectation of the wicked ends in wrath while the desire of the righteous ends in good (Pro 11:23), the wicked man is angry and his desire perishes (Psa 112:10), and fools count turning from evil an abomination where a fulfilled desire is sweet (Pro 13:19).
    nodes here: #1248439 #1275755 #1276165 #1491913; traces #25334 #25335 #25336 #25332 #25300
#25660 [layer-3.1/statement/inner_being, this run] Desire issues in speech and gain-seeking: the wicked boasts of his desires while the one greedy for gain curses the Lord (Psa 10:3), those who follow their own desires are loud-mouthed and flatter for advantage (Jude 16), and the wish to have the readers circumcised serves a boast in their flesh (Gal 6:13).
    nodes here: #1248502 #1248503 #1490488 #1512255; traces #25346 #25347 #25352 #25353 #25354
#25661 [layer-3.1/statement/inner_being, this run] At Deu 12:15 the eating of meat as one desires is measured by the blessing the Lord has given: the desire is free within a measure that God sets.
    nodes here: #1079468; traces #25350
#25662 [layer-3.1/statement/inner_being, this run] The willing has a scope of persons: the people God wills to be saved (1Ti 2:4), those who desire to live a godly life (2Ti 3:12) and each one of the readers whose earnestness is desired (Heb 6:11).
    nodes here: #1499236 #1503926; traces #25315
#25663 [layer-3.1/party/inner_being, this run] The desire is named by its owner, and the owner gives it its character: the poor, the afflicted, those who fear him, the righteous and the sluggard (Job 31:16, Psa 10:17, Isa 58:10, Psa 145:19, Pro 10:24, Pro 21:25), the great man and the devil (Mic 7:3, Joh 8:44), the flesh, the eyes and the world (Rom 13:14, Gal 5:16, Gal 5:17, Gal 5:24, 1Jo 2:16, 1Jo 2:17), and the person whose own desire it is (Jam 1:14, 2Pe 3:3, Jude 16); at 1Jo 2:16 these desires are denied an origin in the Father.
    nodes here: #1240892 #1261572 #1261610 #1262107 #1278508 #1278654 #1294111 #1393530 #1420476 #1454286 #1475365 #1490413 #1490612 #1491023 #1492999 #1498753 #1499199 #1499215 #1506396 #1509573 #1510189 #1510192 #1510699 #1512255; traces #25282 #25283 #25295 #25316
#25664 [layer-3.1/link/inner_being, this run] Wishing is set beside its completion: at 2Cor 8:10 the readers began not only to do the work but also to desire it, and at Luk 14:28 the one wishing to build first sits down to count the cost before acting.
    nodes here: #1439743 #1488155; traces #25312 #25308
#25665 [layer-3.1/statement/inner_being, this run] At 1Ti 2:8 the prayer Paul desires of the men is set in a circumstance that excludes anger and quarrelling, with holy hands lifted wherever they pray.
    nodes here: #1498571; traces #25337
#25666 [layer-3.1/link/inner_being, this run] The wish to build is weighed before it is acted on and measured by its finish: at Luk 14:28 the one desiring a tower first counts the cost to see whether he can complete it, at 1Ki 9:1 Solomon finished what he desired to build, and at 1Cor 7:37 the man with his desire under control has also determined it in his heart.
    nodes here: #1163424 #1163425 #1439743 #1482997; traces #25356 #25379 #25435 #25366
#25667 [layer-3.1/party/inner_being, this run] The willing of God or of Christ goes with choosing and calling: the Lord chose Zion and desired it (Psa 132:13), Jesus called to him those he desired (Mar 3:13), and after the saying that God desires mercy Jesus says he came to call sinners (Mat 9:13).
    nodes here: #1263505 #1410189 #1425251; traces #25365 #25358 #25357
#25668 [layer-3.1/statement/inner_being, this run] The desire of the soul to eat or to come is set within what the Lord chooses and commands: the herd is slaughtered as he commanded and the meat then eaten as one desires (Deu 12:21), and the Levite comes when he desires to the place the Lord will choose (Deu 18:6).
    nodes here: #1068319 #1068321 #1068322 #1075497; traces #25364 #25370 #25475
#25669 [layer-3.1/link/inner_being, this run] At Isa 1:29 the people desired the oaks and chose the gardens, and shame and blushing are the outcome set around that desiring: the desire for what replaces God ends in shame.
    nodes here: #1307342; traces #25459
#25670 [layer-3.1/link/inner_being, this run] At Heb 11:16 those who reach for a better, heavenly country are those God is not ashamed to be called the God of, and he has a city prepared for them: their desire is answered by his owning them.
    nodes here: #1502956; traces #25359 #25460
#25671 [layer-3.1/party/inner_being, this run] The wicked are named as owners of desire, and its course is set against the righteous: the plea is that their desires not be granted lest they be exalted (Psa 140:8), their desire perishes (Psa 112:10), the soul of the wicked desires evil and his neighbour finds no mercy (Pro 21:10), the treacherous desire violence (Pro 13:2), the one who isolates himself seeks his own desire against sound judgment (Pro 18:1), and the dread of the wicked comes upon him where the desire of the righteous is granted (Pro 10:24, Pro 11:23, Pro 13:19).
    nodes here: #1248439 #1248502 #1248503 #1260330 #1275755 #1276165 #1276606 #1278340 #1278654 #1281289; traces #25363 #25414 #25399 #25415 #25424 #25431 #25422 #25403
#25672 [layer-3.1/statement/inner_being, this run] The willing passes into an outward act of office or speech: desiring to know the charge, the tribune commands the council to meet and brings Paul before it (Act 22:30, Act 23:28), desiring to do the Jews a favour Felix leaves Paul in prison (Act 24:27), desiring to justify himself the lawyer asks who his neighbour is (Luk 10:29), and Elihu desires to justify Job (Job 33:32).
    nodes here: #1236674 #1435785 #1462070 #1467659 #1467877; traces #25372 #25376 #25390 #25471 #25472
#25673 [layer-3.1/statement/inner_being, this run] The meeting of desire rests on a lasting ground on the side of God: the everlasting covenant, ordered and secure, on which David rests the prospering of his desire (2Sa 23:5), and the continual guiding of the Lord before he satisfies the desire in scorched places (Isa 58:11).
    nodes here: #1145078 #1294130; traces #25371 #25377 #25443
#25674 [layer-3.1/link/inner_being, this run] Desire set on wrong ends is linked to what follows it: enticing by desire leads to sin and then death (Jam 1:14, Jam 1:15), the desire to be rich leads into temptation, senseless desires, ruin and destruction (1Ti 6:9), corruption in the world comes because of sinful desire (2Pe 1:4), and the pursuit of other flesh ends in eternal fire (Jude 7).
    nodes here: #1499203 #1499215 #1506396 #1506795 #1509559 #1512352; traces #25396 #25402 #25410 #25411 #25427 #25378 #25413
#25675 [layer-3.1/statement/inner_being, this run] At Ecc 12:5 desire fails in the picture of old age, among fears of what is high and terrors in the way, as man goes to his eternal home.
    nodes here: #1284867; traces #25394 #25425 #25378
#25676 [layer-3.1/statement/inner_being, this run] Evil desire is named among the earthly things to be put to death (Col 3:5), and at Mic 7:3 the evil desire the great man utters stands with hands set on evil and with the judge who asks a bribe: the evil quality of the desire calls for its death.
    nodes here: #1393530 #1495871; traces #25401 #25417 #25374
#25677 [layer-3.1/statement/inner_being, this run] Desire stands with delight, pleasure and gladness: the tree is a delight to the eyes as well as desirable (Gen 3:6), delight in the Lord comes first and the desires of the heart are given (Psa 37:4), pleasure in toil follows what the eyes desired (Ecc 2:10) while the power to enjoy is withheld at Ecc 6:2, the delight of the eyes stands beside the desire of the soul (Eze 24:25), Herod and the sailors are glad (Luk 23:8, Psa 107:30), Judah rejoices (2Ch 15:15), the meal eaten as one desires ends in rejoicing (Deu 14:26), and at Heb 10:8 desire and pleasure in sacrifices are denied together.
    nodes here: #994221 #1068269 #1207899 #1264119 #1264373 #1284979 #1287506 #1304303 #1351947 #1351949 #1433964 #1502541; traces #25386 #25387 #25388 #25389 #25429 #25436 #25437
#25678 [layer-3.1/statement/inner_being, this run] At Job 21:14 the wicked tell God to depart from them and refuse to desire the knowledge of his ways in one saying: the refusal of God and the refusal of his ways go together.
    nodes here: #1238012; traces #25393
#25679 [layer-3.1/statement/inner_being, this run] The desire is set on a named good: to depart and be with Christ (Phili 1:23), to hear the views of Paul or what the disciples hear (Act 28:22, Luk 10:24), earnestness toward the full assurance of hope (Heb 6:11), holy hands in prayer and a godly life (1Ti 2:8, 2Ti 3:12), a noble task (1Ti 3:1), mercy (Mat 9:13, Mat 12:7), and the name of the Lord, waited for in the path of his judgments (Isa 26:8).
    nodes here: #1304303 #1410189 #1412801 #1431409 #1468247 #1494055 #1498571 #1499199 #1500128 #1503926; traces #25395 #25447 #25407 #25465 #25438 #25461 #25430 #25373
#25680 [layer-3.1/statement/inner_being, this run] The desire is set on harm, evil or what belongs to another: to destroy (Exo 15:9), violence (Pro 13:2), evil (1Cor 10:6), the company of evil men, forbidden together with envy of them (Pro 24:1), and the goods of another, where desire stands in parallel with coveting and greed (Deu 5:21, Jam 4:2, Psa 10:3, Col 3:5); at Pro 6:25 the forbidden desire is placed in the heart.
    nodes here: #1005420 #1071309 #1248502 #1248503 #1276606 #1280166 #1280182 #1483259 #1495871 #1506775; traces #25397 #25416 #25418 #25470 #25441 #25442 #25453
#25681 [layer-3.1/link/inner_being, this run] At Jam 4:2 desire that does not have is followed by murder, and coveting that cannot obtain by fighting and quarrelling: unmet desire passes into violence against others.
    nodes here: #1506775; traces #25369 #25474
#25682 [layer-3.1/statement/inner_being, this run] At Jer 17:16 the prophet denies having desired the day of sickness he must announce: the desire is refused toward the harm that falls on others.
    nodes here: #1325406; traces #25404
#25683 [layer-3.1/statement/inner_being, this run] At Deu 18:16 the people asked of the Lord not to hear his voice again or see the great fire, lest they die: the desire is a refusal of hearing that is driven by fear of death.
    nodes here: #1073826; traces #25398 #25448
#25684 [layer-3.1/statement/inner_being, this run] The remnant desire to go to Egypt and later to return to Judah, and the circumstance set around that desire is death by sword, famine and pestilence in the place they go to and no escape to return (Jer 42:22, Jer 44:14).
    nodes here: #1319460 #1319461 #1335685; traces #25400 #25412
#25685 [layer-3.1/statement/inner_being, this run] At Isa 53:2 the servant grows like a root out of dry ground, the circumstance in which no form or beauty draws desire to him.
    nodes here: #1307393; traces #25405
#25686 [layer-3.1/statement/inner_being, this run] The desire is given strength or a settled ground: Jesus desires with desire, rendered earnestly, to eat the Passover (Luk 22:15), the man firm in his heart holds his desire under control (1Cor 7:37), and the writers desire to act honourably with a clear conscience (Heb 13:18).
    nodes here: #1437267 #1482997 #1503566; traces #25406 #25426 #25456 #25367
#25687 [layer-3.1/party/inner_being, this run] God who wills to show his wrath and power bears with great patience the vessels of wrath made ready for destruction (Rom 9:22), and his willing to show the heirs his unchangeable purpose is sealed with an oath (Heb 6:17): the willing of God is held with patience and made sure by an oath.
    nodes here: #1474616 #1503824; traces #25408 #25469 #25396
#25688 [layer-3.1/link/inner_being, this run] At Mat 12:7 not knowing that God desires mercy and not sacrifice is given as the reason the guiltless were condemned: ignorance of what God desires leads to wrong judgment of others.
    nodes here: #1412801; traces #25375 #25467
#25689 [layer-3.1/statement/inner_being, this run] At 2Pe 3:3 following their own sinful desires is set in a circumstance: scoffers come in the last days, scoffing as they follow them.
    nodes here: #1509573; traces #25409
#25690 [layer-3.1/statement/inner_being, this run] Desire is enacted outwardly: those who follow their own desires flatter faces to gain advantage (Jude 16), and the witnesses strike the earth with plagues as often as they desire (Rev 11:6).
    nodes here: #1512255 #1516640; traces #25466 #25380
#25691 [layer-3.1/party/inner_being, this run] Another meets or ends the desire: God with an open hand satisfies it (Psa 145:16), the Lord satisfies it in scorched places and Israel is satisfied on the hills (Isa 58:11, Jer 50:19), the hearer who pours himself out satisfies the desire of the afflicted (Isa 58:10), the Lord hears it and fulfils it for those who fear him (Psa 10:17, Psa 145:19), a blessing asks that the plans be fulfilled with the heart desire (Psa 20:4), and reign is offered over what the heart desires (2Sa 3:21, 1Ki 11:37); God takes away the stronghold and the desire of the soul (Eze 24:25), and the plans of Job are broken off (Job 17:11).
    nodes here: #1141085 #1141086 #1163399 #1163400 #1237406 #1260798 #1261572 #1261610 #1262107 #1294111 #1294130 #1319488 #1351947 #1351949; traces #25432 #25434 #25446 #25423 #25440 #25444 #25468
#25692 [layer-3.1/party/inner_being, this run] Desire is answered by rule: the husband rules over the woman whose desire is for him (Gen 3:16), and Cain must rule over sin whose desire is for him (Gen 4:7).
    nodes here: #979796 #993065 #993066; traces #25439
#25693 [layer-3.1/statement/inner_being, this run] The heart is named as the owner of the desire (Psa 21:2, Rom 10:1, Psa 37:4, Job 17:11, 1Sa 23:20, 2Sa 3:21), and elsewhere stands beside it as the seat of oath, strength, sickness, pleasure, firmness and presence (2Ch 15:15, Psa 10:17, Pro 13:12, Ecc 2:10, 1Cor 7:37, 1Th 2:17, Psa 35:25); at Eph 2:3 the mind stands beside the flesh as an owner of the desires carried out.
    nodes here: #1131776 #1141085 #1141086 #1207899 #1237406 #1255199 #1261610 #1264347 #1264373 #1281282 #1284979 #1478213 #1482997 #1491913 #1497263; traces #25452 #25454 #25455
#25694 [layer-3.1/link/inner_being, this run] Hearing stands beside desire: Hiram heard the message before offering what Solomon desires (1Ki 5:8), Herod had heard about Jesus, long desired to see him and hoped to see a sign (Luk 23:8), those who desire to be under the law are asked whether they listen to it (Gal 4:21), and the one who hears and the one who desires are invited to come and take the water of life (Rev 22:17).
    nodes here: #1157247 #1433964 #1490579 #1514898; traces #25449 #25450 #25451 #25464
#25695 [layer-3.1/statement/inner_being, this run] At 1Cor 14:35 the desire to learn is set in the circumstance of the church gathering, where speaking is called shameful and asking at home is given in its place.
    nodes here: #1483510; traces #25462
#25696 [layer-3.1/statement/inner_being, this run] At Ecc 6:2 God gives a man wealth, possessions and honour so that he lacks nothing he desires, yet he is not given power to enjoy them, and this is judged a grievous evil.
    nodes here: #1287506; traces #25458 #25419
#25697 [layer-3.1/link/inner_being, this run] At Mar 4:19 the desires for other things are listed with worldly cares and the deceit that riches work as what enters in and chokes the word, so that it bears no fruit.
    nodes here: #1420476; traces #25362 #25383
#25698 [layer-3.1/link/inner_being, this run] The course of desire works on the one who desires: hope deferred makes the heart sick where a fulfilled desire is called a tree of life (Pro 13:12), a fulfilled desire is sweet while fools refuse to turn from evil (Pro 13:19), and the desire of the sluggard kills him (Pro 21:25).
    nodes here: #1275755 #1278508 #1281282; traces #25421 #25463 #25433 #25473 #25428
#25699 [layer-3.1/statement/inner_being, this run] Desire is joined to deceit: the desires of the old self are deceitful (Eph 4:22), the delicacies desired are deceptive food (Pro 23:3), the one whose desires the hearers will to do is called a liar who fathers lies (Joh 8:44), and the one who desires good days must guard tongue and lips from evil and deceit (1Pe 3:10); at Pro 19:22 the poor man is set above the liar.
    nodes here: #1278399 #1280139 #1454286 #1492999 #1508411; traces #25381 #25382 #25384 #25385 #25420
#25700 [layer-3.1/statement/inner_being, this run] Desire can act without knowing: desire lacking knowledge is judged not good beside haste (Pro 19:2), and at Song 6:12 the soul sets the speaker among the chariots before she is aware of it.
    nodes here: #1280750 #1280751 #1289201; traces #25477
#25701 [layer-3.1/link/inner_being, this run] At Pro 21:25 the sluggard owns a desire whose hands refuse to labour, and that refusal is why the desire kills him; at Psa 10:3 the wicked who boasts of his desires goes on to renounce the Lord.
    nodes here: #1248502 #1248503 #1278508; traces #25481 #25537 #25582
#25702 [layer-3.1/link/inner_being, this run] At Ecc 2:10 the eyes were given what they desired and pleasure in toil followed, named as the reward of the toil: the granted desire leads into pleasure in the work.
    nodes here: #1284979; traces #25482 #25540 #25546
#25703 [layer-3.1/statement/inner_being, this run] The judgment on desire met but not enjoyed is given its weight: at Ecc 6:2 it is named vanity and called a grievous evil.
    nodes here: #1287506; traces #25483 #25522
#25704 [layer-3.1/statement/inner_being, this run] At Ecc 12:5 desire is the subject that fails, and mourners go about the streets in the scene that follows its failing.
    nodes here: #1284867; traces #25484 #25590
#25705 [layer-3.1/party/inner_being, this run] The Lord acts on the desire as giver: he gives it or withholds it (Psa 20:4, Psa 21:2, Psa 37:4, Psa 140:8), hears the cry and saves those whose desire he fulfils (Psa 145:19), strengthens the heart of the afflicted whose desire he hears (Psa 10:17), opens his hand to satisfy it (Psa 145:16), makes the bones strong (Isa 58:11), restores Israel to his pasture (Jer 50:19), and is asked to make the help and desire of David prosper (2Sa 23:5); Paul prays for the saving of Israel (Rom 10:1) and God wills people saved (1Ti 2:4).
    nodes here: #1145078 #1260330 #1260798 #1261572 #1261610 #1262107 #1264347 #1264373 #1294130 #1319488 #1478213 #1499236; traces #25570 #25485 #25586 #25556 #25510 #25505 #25533 #25551 #25559
#25706 [layer-3.1/statement/inner_being, this run] The desire is set on a ground God has already laid or takes away: his blessing and the herd he gave (Deu 12:15, Deu 12:21), territory enlarged as he promised (Deu 12:20), wealth given (Ecc 6:2), rest given (2Ch 15:15), the precious promises (2Pe 1:4), the promise to the heirs (Heb 6:17), those given to the Son (Joh 17:24), and the reign over what the soul desires into which God takes Jeroboam (1Ki 11:37); at Eze 24:25 God takes away their glory and the desire of their soul.
    nodes here: #1068261 #1075497 #1079468 #1163399 #1163400 #1207899 #1287506 #1351947 #1351949 #1454895 #1503824 #1509559; traces #25572 #25525 #25500 #25526 #25585 #25502
#25707 [layer-3.1/link/inner_being, this run] Acceptance or rejection falls on the one who desires: at Heb 12:17 Esau desired to inherit the blessing, was rejected, found no chance to repent and sought it with tears, and at Gen 4:7 Cain is asked whether he will be accepted before sin is said to desire him.
    nodes here: #993065 #993066 #1504011; traces #25486 #25536 #25544 #25563
#25708 [layer-3.1/statement/inner_being, this run] The desire is bound to a place of dwelling: the Levite leaves the town where he sojourns when he desires (Deu 18:6), the remnant desire to go to Egypt to sojourn there (Jer 42:22), and having come to live in Egypt they desire to return to Judah, which is denied them (Jer 44:14).
    nodes here: #1068319 #1068321 #1068322 #1319460 #1319461 #1335685; traces #25487 #25545
#25709 [layer-3.1/statement/inner_being, this run] The desire reaches a settled place: the desired haven comes after the waters are made quiet (Psa 107:30), and Zion is the resting place the Lord desired for his dwelling (Psa 132:14).
    nodes here: #1263518 #1264119; traces #25507
#25710 [layer-3.1/statement/inner_being, this run] Following desire is set in a former manner of life: the readers once lived in the passions of the flesh and carried out its desires (Eph 2:3), the old self to be put off is corrupt through deceitful desires (Eph 4:22), and the desires of flesh and eyes stand with pride in possessions as what is from the world (1Jo 2:16).
    nodes here: #1491913 #1492999 #1510189 #1510192; traces #25488 #25535 #25521
#25711 [layer-3.1/statement/inner_being, this run] A ruler wills a course toward a prisoner: Pilate desires to release Jesus (Luk 23:20), and Felix desires to do the Jews a favour and leaves Paul bound (Act 24:27), where the wish to please others decides the course.
    nodes here: #1438515 #1467877; traces #25490 #25567
#25712 [layer-3.1/statement/inner_being, this run] Love stands with the desire as its parallel, its ground or its object: desiring life goes with loving many days (Psa 34:12, 1Pe 3:10), the love of the Father is the ground of what Jesus desires, that his own see his glory (Joh 17:24), the readers had become dear to those desirous of them (1Th 2:8), and steadfast love is what God desires above sacrifice and what is desired in a man (Hos 6:6, Pro 19:22).
    nodes here: #1264078 #1278399 #1386335 #1454895 #1497039 #1508411; traces #25492 #25494 #25497 #25503
#25713 [layer-3.1/party/inner_being, this run] Another party acts on what the one who desires wants: the king will do what Barzillai desires (2Sa 19:38), Hiram does what Solomon desires (1Ki 5:8), the guests do as they desire (Est 1:8), Solomon gives to the queen (1Ki 10:13, 2Ch 9:12), the young woman is given what she names (Est 2:13), Job denies withholding from the poor (Job 31:16), Jesus answers and the daughter is healed as the woman desires (Mat 15:28), Elihu asks Job to answer before stating his desire to justify him (Job 33:32), and slaves were set free according to their desire (Jer 34:16).
    nodes here: #1144046 #1155309 #1157247 #1202270 #1231771 #1231772 #1233824 #1236674 #1240892 #1319422 #1407335; traces #25565 #25571 #25523 #25558 #25524 #25512
#25714 [layer-3.1/statement/inner_being, this run] Value is set beside the desire: wisdom is more precious than jewels and outweighs what one desires (Pro 3:15), the promises through which the corruption of sinful desire is escaped are precious (2Pe 1:4), and at Isa 53:2 form, majesty and beauty, the grounds of desiring, are denied to the servant.
    nodes here: #1280572 #1307393 #1509559; traces #25495 #25501
#25715 [layer-3.1/party/inner_being, this run] At Psa 68:16 the many-peaked mountain looks with hatred at the mount God desired for his abode: the choice of God draws the hostile look of what was not chosen.
    nodes here: #1263571; traces #25496
#25716 [layer-3.1/party/inner_being, this run] Preparing stands with what God desires and does not desire: he does not desire the sacrifices offered according to the law and prepares a body in their place (Heb 10:5, Heb 10:8), he prepares a city for those who desire a better country (Heb 11:16), and the vessels of wrath are prepared for destruction (Rom 9:22).
    nodes here: #1474616 #1502533 #1502541 #1502956; traces #25509 #25532
#25717 [layer-3.1/statement/inner_being, this run] At Rev 11:6 the witnesses use their power to shut the sky and turn the waters to blood as often as they desire, during the days of their prophesying.
    nodes here: #1516640; traces #25511 #25520
#25718 [layer-3.1/statement/inner_being, this run] Desire is paired with bodily lack: the hungry beside the desire of the afflicted (Isa 58:10), and the one who is thirsty beside the one who desires the water of life (Rev 22:17).
    nodes here: #1294111 #1514898; traces #25513
#25719 [layer-3.1/statement/inner_being, this run] At Gen 3:16 the desire of the woman for her husband follows the surely multiplied pain of childbearing in the words spoken to her.
    nodes here: #979796; traces #25514 #25499
#25720 [layer-3.1/statement/inner_being, this run] The one who desires acts it out: scoffers follow their own desires (2Pe 3:3), the hearers will to do the desires of their father (Joh 8:44), and the one who seeks his own desire breaks out against sound judgment (Pro 18:1).
    nodes here: #1281289 #1454286 #1509573; traces #25560 #25569 #25577
#25721 [layer-3.1/statement/inner_being, this run] At Luk 22:15 the longing of Jesus to eat the Passover with his disciples is set before his suffering.
    nodes here: #1437267; traces #25515
#25722 [layer-3.1/link/inner_being, this run] At Psa 140:8 granting the desires of the wicked is paired with furthering their evil plot, and both would end in their being exalted.
    nodes here: #1260330; traces #25518
#25723 [layer-3.1/link/inner_being, this run] At Jam 4:2 the coveting that cannot obtain ends in quarrelling, and the lack is traced back to not asking.
    nodes here: #1506775; traces #25528 #25584
#25724 [layer-3.1/statement/inner_being, this run] At 1Ti 2:8 quarrelling, with anger, is set outside the prayer Paul desires: the desired act is marked by what it leaves out.
    nodes here: #1498571; traces #25529
#25725 [layer-3.1/statement/inner_being, this run] At 2Sa 3:21 Abner, who offers David reign over what his heart desires, is sent away in peace.
    nodes here: #1141085 #1141086; traces #25530
#25726 [layer-3.1/statement/inner_being, this run] Readiness stands with the desiring: the readiness in desiring is to be matched by completing (2Cor 8:11), and being desirous of the readers makes the apostles ready to share their own selves (1Th 2:8).
    nodes here: #1488745 #1488746 #1497039; traces #25531 #25574
#25727 [layer-3.1/statement/inner_being, this run] At Luk 5:39 the drinking of old wine shapes the desire so that new is not desired: what is already had sets what is wanted.
    nodes here: #1430741; traces #25534
#25728 [layer-3.1/link/inner_being, this run] Desiring is set beside doing as its completion or its hindrance: the doing begun with the desiring is to be finished (2Cor 8:10, 2Cor 8:11), the opposed desires of flesh and Spirit keep the readers from doing what they want (Gal 5:17), and the man whose will is under control does well (1Cor 7:37).
    nodes here: #1482997 #1488155 #1488745 #1488746 #1491023; traces #25538 #25566
#25729 [layer-3.1/link/inner_being, this run] At 1Ti 5:11 the younger widows are refused enrolment because their passions draw them away from Christ and they desire to marry: the desire is the ground of a refusal by others.
    nodes here: #1498753; traces #25539
#25730 [layer-3.1/link/inner_being, this run] Keeping stands with desire: the man with authority over his own will determines to keep his betrothed (1Cor 7:37), those who desire the circumcision of others do not keep the law themselves (Gal 6:13), and the one who desires life is to keep his tongue from evil (1Pe 3:10).
    nodes here: #1482997 #1490488 #1508411; traces #25541 #25542 #25543 #25564
#25731 [layer-3.1/link/inner_being, this run] At Jude 7 the pursuit of other flesh stands beside sexual immorality and is followed by the punishment of eternal fire, and at Col 3:5 evil desire stands in one list with sexual immorality.
    nodes here: #1495871 #1512352; traces #25547 #25555
#25732 [layer-3.1/statement/inner_being, this run] Wealth stands with the desire: to be rich is what is wanted at 1Ti 6:9, wealth is what God gives the man whose desires are met at Ecc 6:2, and riches stand in the list of what chokes the word at Mar 4:19.
    nodes here: #1287506 #1420476 #1499203 #1499215; traces #25549
#25733 [layer-3.1/party/inner_being, this run] The owner of the desire is named by station or standing: the poor (Job 31:16), the righteous whose desire is granted and ends in good (Pro 10:24, Pro 11:23), and the poor man set above the liar where steadfast love is what is desired (Pro 19:22).
    nodes here: #1240892 #1276165 #1278399 #1278654; traces #25550 #25552
#25734 [layer-3.1/party/inner_being, this run] At Mat 9:13 the saying on what God desires is followed by whom Jesus calls, sinners and not the righteous: the desire of God for mercy is carried out in calling sinners.
    nodes here: #1410189; traces #25553 #25580
#25735 [layer-3.1/party/inner_being, this run] At Mat 27:43 the mockers make deliverance by God hang on whether God desires the one on the cross: the desire of God is invoked in a taunt.
    nodes here: #1411906; traces #25557
#25736 [layer-3.1/statement/inner_being, this run] At Act 28:22 the wish of the Jews in Rome to hear Paul is set in the circumstance of a sect spoken against everywhere.
    nodes here: #1468247; traces #25561
#25737 [layer-3.1/statement/inner_being, this run] Seeking is the act joined to desire: Judah, having sworn with the whole heart, sought the Lord with their whole desire (2Ch 15:15), and the one who isolates himself seeks his own desire (Pro 18:1).
    nodes here: #1207899 #1281289; traces #25562 #25527
#25738 [layer-3.1/party/inner_being, this run] Sin is named in relation to desire: at Gen 4:7 sin owns the desire and crouches at the door, and at Jam 1:15 desire gives birth to sin.
    nodes here: #993065 #993066 #1506795; traces #25578 #25579
#25739 [layer-3.1/statement/inner_being, this run] At Pro 13:19 a fulfilled desire is sweet to the soul: the fulfilment is tasted by the soul that desired.
    nodes here: #1275755; traces #25581
#25740 [layer-3.1/link/inner_being, this run] Taking is the act that follows desire: the woman took the fruit and gave some to her husband (Gen 3:6), the man would take the captive as wife (Deu 21:11), the young woman took what she named (Est 2:13), and the one who desires is invited to take the water of life (Rev 22:17).
    nodes here: #994221 #1081735 #1231771 #1231772 #1514898; traces #25583 #25573
#25741 [layer-3.1/statement/inner_being, this run] The desire drives a pursuit: the enemy will pursue and destroy (Exo 15:9), the cities pursued other flesh (Jude 7), and the apostles endeavoured the more eagerly with great desire to see the readers (1Th 2:17).
    nodes here: #1005420 #1497263 #1512352; traces #25588
#25742 [layer-3.1/statement/inner_being, this run] Knowing is what the desire is set on: the tribune wants to know the charge (Act 22:30, Act 23:28), women desire to learn (1Cor 14:35), God wills people to come to know the truth (1Ti 2:4) and to make his power known (Rom 9:22), the knowledge of God is ranked above burnt offerings (Hos 6:6) and hearers are sent to learn what God desires (Mat 9:13, Mat 12:7), while the wicked refuse knowledge of his ways (Job 21:14) and the one whose desires they do has no truth in him (Joh 8:44).
    nodes here: #1238012 #1386335 #1410189 #1412801 #1454286 #1462070 #1467659 #1474616 #1483510 #1499236; traces #25476 #25478 #25479 #25554
#25743 [layer-3.1/statement/inner_being, this run] The desire is set on right conduct and gifts: a godly life lived in Christ Jesus (2Ti 3:12), to act honourably, said by writers sure of a clear conscience (Heb 13:18), a noble task, by a saying called trustworthy (1Ti 3:1), and to prophesy, after love is pursued first (1Cor 14:1, 1Cor 14:39).
    nodes here: #1483278 #1483286 #1499199 #1500128 #1503566; traces #25489 #25517 #25498 #25519 #25493 #25589
#25744 [layer-3.1/statement/inner_being, this run] Data flag: at 1Ki 5:10, Deu 18:6, Pro 19:2, Psa 73:25 and 2Cor 8:11 the English desire word is stored on a function word (kol, gam, lo, kai) while the content word of desire stands elsewhere in the clause; the surface sits on a code that does not carry it.
    nodes here: #1068319 #1163441 #1264016 #1280750 #1488746; traces #25096 #25123 #25164 #25191 #25207
#25745 [layer-3.1/statement/inner_being, this run] Failing stands near the desire with another subject: Job denies causing the eyes of the widow to fail beside not withholding what the poor desired (Job 31:16), and the one whose desire the Lord satisfies is like a spring whose waters do not fail (Isa 58:11).
    nodes here: #1240892 #1294130; traces #25591
#25746 [layer-3.1/link/inner_being, this run] At Jer 34:16 the slaves freed according to their desire are brought back into subjection as slaves: the freedom their desire was given is reversed by force.
    nodes here: #1319422; traces #25592
#25747 [layer-3.1/statement/inner_being, this run] Desire is joined to request and prayer: the heart desire stands with the request of the lips (Psa 21:2) and with prayer to God for the saving of Israel (Rom 10:1), the petitions of the heart are what the Lord gives (Psa 37:4), Paul desires the men to pray (1Ti 2:8), and the writers who desire to act honourably ask for prayer (Heb 13:18).
    nodes here: #1264347 #1264373 #1478213 #1498571 #1503566; traces #25593 #25594 #25595 #16241 #16450
#25748 [layer-3.1/party/inner_being, this run] Supplying is measured by the desire of the receiver: Hiram supplied timber and gold as much as Solomon desired (1Ki 5:10, 1Ki 9:11), and the queen, having received what she desired, turned back to her own land (1Ki 10:13, 2Ch 9:12).
    nodes here: #1155309 #1163439 #1163441 #1163460 #1202270; traces #25596 #25604
#25749 [layer-3.1/party/inner_being, this run] The Lord who guides continually is the one who satisfies the desire in scorched places (Isa 58:11), and at Isa 58:10 the one who pours out his own soul for the hungry satisfies the soul-desire of the afflicted, whose desire the Lord also hears (Psa 10:17): one soul is given out to meet the desire of another.
    nodes here: #1261610 #1294111 #1294130; traces #25597 #16473 #16620 #15928 #25600
#25750 [layer-3.1/statement/inner_being, this run] At 1Sa 18:25 the desire Saul states for the bride-price is set over what he thought: the spoken wish conceals the plan that David should fall.
    nodes here: #1125661; traces #25598
#25751 [layer-3.1/statement/inner_being, this run] Woe stands over the desire: over those who desire the day of the Lord, which is darkness (Amo 5:18), and over the speaker whose soul desires the first-ripe fig where none is left, a soul that desires what it lacks (Mic 7:1).
    nodes here: #1389644 #1393833; traces #25601 #17000
#25752 [layer-3.1/statement/inner_being, this run] At Phili 1:23 Paul is hard pressed between two goods, and his desire to depart and be with Christ is one of them.
    nodes here: #1494055; traces #25602
#25753 [layer-3.1/party/inner_being, this run] At Mat 27:43 the trust of Jesus in God is set beside the mocking question whether God desires him, within the mockery that he saved others and cannot save himself.
    nodes here: #1411906; traces #25603 #15225
#25754 [layer-3.1/party/inner_being, this run] At Job 23:13 God, whom no one can turn back, does what his soul desires: his desire passes into his deed without hindrance.
    nodes here: #1240746; traces #25605
#25755 [layer-3.1/link/inner_being, this run] At Pro 13:19 a fulfilled desire is sweet to the soul and is set against fools, for whom turning from evil is an abomination, and at Pro 11:23 the expectation of the wicked is set against the desire of the righteous.
    nodes here: #1275755 #1276165; traces #25606 #25613 #15882
#25756 [layer-3.1/statement/inner_being, this run] At Rev 11:6 turning the waters into blood is among the powers the two witnesses use as often as they desire: their desire sets when the power is used.
    nodes here: #1516640; traces #25607
#25757 [layer-3.1/statement/inner_being, this run] At Deu 12:15 meat eaten as one desires may be eaten by clean and unclean alike, so the permitted appetite is not limited by ritual standing, and at Deu 12:20, Deu 12:21 and Deu 14:26 the soul that craves meat may eat whenever it desires.
    nodes here: #1068261 #1068269 #1075497 #1079468; traces #25610 #16997
#25758 [layer-3.1/statement/inner_being, this run] The evil desire of the soul is spoken out: the great man utters it (Mic 7:3), the wicked boasts of it (Psa 10:3), and the soul of the wicked desires evil (Pro 21:10), where boasting of evil is answered by the steadfast love of God.
    nodes here: #1248502 #1278340 #1393530; traces #25611 #17038 #16544 #15179
#25759 [layer-3.1/link/inner_being, this run] At Isa 26:8 waiting for the Lord in the path of his judgments comes before the desire of the soul for his name and remembrance, a soul that longs for God.
    nodes here: #1304303; traces #25612 #17003
#25760 [layer-3.1/statement/inner_being, this run] Wisdom is what the desire is weighed by: the tree is desired to make one wise (Gen 3:6), and what one may desire does not compare with wisdom (Pro 8:11).
    nodes here: #994221 #1280584; traces #25614 #25615
#25761 [layer-3.1/statement/inner_being, this run] Desire is set beside a want of knowing: the wish to be teachers of the law is without understanding (1Ti 1:7), the soul-desire without knowledge is not good (Pro 19:2), and at Song 6:12 the desire acted before the speaker was aware.
    nodes here: #1280751 #1289201 #1498825; traces #25616 #15948 #17041
#25762 [layer-3.1/statement/inner_being, this run] At 2Cor 8:10 Paul gives his judgment on the gift the readers began to desire a year before: their desire is the subject of his counsel.
    nodes here: #1488155; traces #25617
#25763 [layer-3.1/statement/inner_being, this run] At 2Sa 19:38 the word rendered desire is the choosing of Barzillai: the king promises to do what he chooses, so the desire is a person own decision.
    nodes here: #1144046; traces #12489
#25764 [layer-3.1/statement/inner_being, this run] The will word carries a wish to know and a wish stated in teaching: the tribune wants to know the charge against Paul (Act 22:30, Act 23:28), and Paul states his wish that the men pray (1Ti 2:8).
    nodes here: #1462070 #1467659 #1498571; traces #12521
#25765 [layer-3.1/party/inner_being, this run] At Psa 145:19 fulfilling the desire of those who fear him stands among the acts of God toward those who fear him, beside hearing their cry and saving them.
    nodes here: #1262107; traces #12583
#25766 [layer-3.1/link/inner_being, this run] At Jam 4:2 unmet desire stands in a sequence of passions at war within, murder and coveting, fighting and quarrelling, and not asking, and coveting is named with jealousy and anger.
    nodes here: #1506775; traces #13124 #13162
#25767 [layer-3.1/statement/inner_being, this run] At Job 21:14 refusing to desire the knowledge of the ways of God is an outright rejection of God by the wicked, set in the contest of Job over whether the anger of God is seen.
    nodes here: #1238012; traces #14605
#25768 [layer-3.1/link/inner_being, this run] Desire is linked to the wrath of God: those who carried out the desires of flesh and mind were children of wrath until God, rich in mercy, acted (Eph 2:3), the wrath of God comes on account of evil desire and the other earthly things (Col 3:5), and God who wills to show his wrath bears with vessels of wrath to make known his glory to vessels of mercy (Rom 9:22).
    nodes here: #1474616 #1491913 #1495871; traces #14784 #14798 #14790
#25769 [layer-3.1/statement/inner_being, this run] At Exo 15:9 the desire of the enemy to have his fill of Israel is quoted inside the song of the Lord triumphing over him: the desire is told in the circumstance of its defeat.
    nodes here: #1005420; traces #15093
#25770 [layer-3.1/party/inner_being, this run] The desires of the flesh and the eyes are not from the Father but from the world, which passes away with them (1Jo 2:16, 1Jo 2:17); they stand with boasting in the flesh, and at Gal 5:17 the desires of the flesh and of the Spirit are enemies.
    nodes here: #1491023 #1510189 #1510192 #1510699; traces #15161 #16701 #16950
#25771 [layer-3.1/statement/inner_being, this run] At Luk 16:21 Lazarus, laid at the gate covered with sores, longs to be fed from what falls from the table of the rich man while the rich man feasts, and after death their places are reversed.
    nodes here: #1434191; traces #15546
#25772 [layer-3.1/statement/inner_being, this run] At Jam 1:14 enticing works like baiting a hook: it succeeds through the own desire of the one enticed, not by force.
    nodes here: #1506396; traces #15738
#25773 [layer-3.1/link/inner_being, this run] At Pro 13:12 the heart made sick by deferred hope is set beside the desire fulfilled as a tree of life: delay of what is desired works sickness, its fulfilment life.
    nodes here: #1281282; traces #16113 #17007
#25774 [layer-3.1/statement/inner_being, this run] At Eze 24:25 the desire of the soul is the lifting up of the soul, the noun for a load also naming what the soul longs toward, and it stands last among the things God takes away.
    nodes here: #1351947; traces #16363 #16798
#25775 [layer-3.1/link/inner_being, this run] At Pro 21:10 the soul of the wicked desires evil and his neighbour finds no mercy in his eyes: the evil desire goes with mercy withheld from the neighbour.
    nodes here: #1278340; traces #16428
#25776 [layer-3.1/statement/inner_being, this run] At Pro 13:2 the soul-desire of the treacherous is for violence, set against the good a man eats from the fruit of his mouth.
    nodes here: #1276606; traces #16610
#25777 [layer-3.1/link/inner_being, this run] At Rom 7:18 the desire to do right is present while no good dwells in the flesh: the good desire stands without the ability that the flesh lacks.
    nodes here: #1478338; traces #16979
#25778 [layer-3.1/statement/inner_being, this run] Rule is offered over the scope of the soul-desire: reign over what the soul desires (1Ki 11:37, 2Sa 3:21), and the king invited to come down according to his soul-desire (1Sa 23:20).
    nodes here: #1131776 #1141085 #1163399; traces #17001
#25779 [layer-3.1/party/inner_being, this run] The heart desire is granted by the Lord: given (Psa 21:2), given to the one who delights in him (Psa 37:4), and heard, with the heart of the afflicted strengthened (Psa 10:17).
    nodes here: #1261610 #1264347 #1264373; traces #17006 #15989 #16713
#25780 [layer-3.1/statement/inner_being, this run] At Pro 6:25 the command against desiring her beauty reaches the heart itself: the refusal is laid on the desire within, not only on the deed.
    nodes here: #1280182; traces #17008
#25781 [layer-3.1/statement/inner_being, this run] Desire is governed by a settled heart and conscience: the man firmly established in his heart has his desire under control and has determined in his heart (1Cor 7:37), and the writers with a clear conscience desire to act honourably, as one disposed to go without question of conscience (Heb 13:18).
    nodes here: #1482997 #1503566; traces #17009 #17013
#25782 [layer-3.1/statement/inner_being, this run] At 1Th 2:17 the great desire to see the readers is set in a circumstance of being torn away from them in person but not in heart.
    nodes here: #1497263; traces #17010
#25783 [layer-3.1/statement/inner_being, this run] At Ecc 6:2 the soul has whatever it desires yet is not given the power to enjoy it: having the desired goods and being satisfied are set apart.
    nodes here: #1287506; traces #17039
#25784 [layer-3.1/link/inner_being, this run] Desire works corruption: the old self is corrupt through deceitful desires (Eph 4:22), the world holds a corruption that sinful desire brings (2Pe 1:4), and evil desire stands beside impurity among the earthly things (Col 3:5).
    nodes here: #1492999 #1495871 #1509559; traces #25608 #25609
#25785 [layer-3.1/party/inner_being, this run] At Heb 6:11 the desire belongs to the writer and the earnestness and hope to the readers: the desire is put to them as an exhortation to show earnestness toward a hope made fully sure to the end.
    nodes here: #1503926; traces #375 #9918
#25786 [layer-3.1/party/inner_being, this run] The desires of the flesh are what the Spirit opposes and what those in Christ have crucified (Gal 5:16, Gal 5:17, Gal 5:24), the desire the hearers carry out is inherited from their father the devil (Joh 8:44), and grumblers and scoffers follow their own desires while asking where his coming is (Jude 16, 2Pe 3:3).
    nodes here: #1454286 #1475365 #1490413 #1490612 #1491023 #1491913 #1509573 #1510189 #1510192 #1512255; traces #17042 #17422 #17415
#25787 [layer-3.1/link/inner_being, this run] At Rom 7:18 the desire to do right stands without the ability to carry it out, within a passage where the speaker does what he does not want and names the sin dwelling within him as the doer.
    nodes here: #1478338; traces #17043 #17673
#25788 [layer-3.1/party/inner_being, this run] God desires and carries out: what his soul desires he does (Job 23:13), his willing to show the heirs is joined to his purpose that cannot change (Heb 6:17), and his will to show his wrath stands with his long patience in one question (Rom 9:22), beside his having mercy on whom he wills.
    nodes here: #1240746 #1474616 #1503824; traces #17046 #20126 #20201 #20210 #17863
#25789 [layer-3.1/statement/inner_being, this run] Longing is set on the spiritual: earnestly desiring the spiritual gifts (1Cor 14:1), with eagerness for the unity of the Spirit beside it, and the one who desires taking the water of life at the call of the Spirit and the Bride (Rev 22:17).
    nodes here: #1483278 #1514898; traces #17052 #17080
#25790 [layer-3.1/link/inner_being, this run] At Isa 26:8 the desire of the soul for the name of the Lord belongs to a soul that waits and hopes for him: waiting and desiring are one movement toward God.
    nodes here: #1304303; traces #17096
#25791 [layer-3.1/statement/inner_being, this run] At 2Ch 15:15 Judah seeks the Lord with their whole desire after a covenant to seek him with heart and soul, and he is found by them: a whole-souled seeking is followed by finding.
    nodes here: #1207899; traces #17106
#25792 [layer-3.1/statement/inner_being, this run] At Pro 13:19 turning from evil is abhorrent to fools, and that refusal is set against the sweetness a fulfilled desire gives the soul.
    nodes here: #1275755; traces #17144
#25793 [layer-3.1/statement/inner_being, this run] At Deu 5:21 desire is the verb for the house, field and goods of the neighbour, with covet kept for his wife: the commandment names what belongs to another as the forbidden object.
    nodes here: #1071309; traces #17408
#25794 [layer-3.1/statement/inner_being, this run] At Eph 4:22 the desires are named as deceiving: they work corruption in the old self by deceit, which is why the old self is put off.
    nodes here: #1492999; traces #17418
#25795 [layer-3.1/party/inner_being, this run] One word for desire stands in three settings: the woman toward her husband after the fall, with rule beside it (Gen 3:16), sin crouching with its desire aimed at Cain, who must rule it (Gen 4:7), and the beloved whose desire is for the bride (Song 7:10).
    nodes here: #979796 #993065 #1290189; traces #17421 #17427
#25796 [layer-3.1/link/inner_being, this run] At 1Jo 2:17 the world passes away with its desires while the one who does the will of God abides: the desires pass, and the doing of his will lasts.
    nodes here: #1510699; traces #17425
#25797 [layer-3.1/link/inner_being, this run] At 2Pe 1:4 escaping the corruption that sinful desire brings into the world goes with becoming partakers of the divine nature through his promises.
    nodes here: #1509559; traces #17426
#25798 [layer-3.1/party/inner_being, this run] At Psa 45:11 the desire of the king for the beauty of the bride follows the call to her to forget her people and her father house, and she is to bow to him.
    nodes here: #1263482; traces #17437
#25799 [layer-3.1/statement/inner_being, this run] At Pro 19:22 what is wanted in a person is steadfast love, an inner quality named as the object of desire.
    nodes here: #1278399; traces #17438
#25800 [layer-3.1/link/inner_being, this run] At Deu 21:11 the case of the captive begins with seeing and attachment, and the law goes on to the case where he no longer delights in her (Deu 21:14): the attachment begun by sight can end.
    nodes here: #1081735; traces #17439
#25801 [layer-3.1/statement/inner_being, this run] At Psa 19:10 the rules of the Lord are given worth and taste beside the desire: above much fine gold in worth and sweeter than honey in taste.
    nodes here: #1263531; traces #17446
#25802 [layer-3.1/link/inner_being, this run] At Luk 17:22 the desire to see a day of the Son of Man will not be met, and the disciples are told not to go out after those who point here or there: an unmet longing is not to be met by following others.
    nodes here: #1436673; traces #17449
#25803 [layer-3.1/statement/inner_being, this run] The day of the Lord is desired by people who do not know it is darkness (Amo 5:18), while the prophet disowns wanting the day of disaster he must announce (Jer 17:16): the same object is wanted wrongly and refused rightly.
    nodes here: #1325406 #1389644; traces #17450
#25804 [layer-3.1/link/inner_being, this run] In Proverbs the desire of the righteous is granted where the wicked meets what he dreads (Pro 10:24), and the one who isolates himself seeks his own desire and breaks out against sound judgment (Pro 18:1).
    nodes here: #1278654 #1281289; traces #17451
#25805 [layer-3.1/statement/inner_being, this run] At Pro 23:3 and Pro 23:6 the desire for delicacies is set at the table of a ruler or of a stingy man whose heart is not with the guest, and the food is called deceptive.
    nodes here: #1280139 #1280155; traces #17458
#25806 [layer-3.1/party/inner_being, this run] The place God desired is Zion, his resting place, and the mountains are pictured looking at it with hatred (Psa 132:13, Psa 132:14, Psa 68:16); his desire stands as the ground of his choosing.
    nodes here: #1263505 #1263518 #1263571; traces #17469 #19479
#25807 [layer-3.1/statement/inner_being, this run] At 1Ti 3:1 the aspiring is set on the task of overseer, which the verse calls noble: an aim of service rather than of honour-seeking.
    nodes here: #1499199; traces #17480
#25808 [layer-3.1/link/inner_being, this run] At Jam 4:2 desire that does not have, with passions at war within, stands before the saying that friendship with the world is enmity with God: the warring desire is tied to a choice of the world against God.
    nodes here: #1506775; traces #17533 #20188
#25809 [layer-3.1/statement/inner_being, this run] Wisdom is weighed against what the person desires: the wants of the person stand on the other side of the scale and do not compare (Pro 3:15, Pro 8:11), and choosing understanding is preferring it above silver.
    nodes here: #1280572 #1280584; traces #17550 #17800 #19594 #19686 #19848
#25810 [layer-3.1/party/inner_being, this run] Giving or serving is measured by the wish of another: the queen is given what she desired (1Ki 10:13, 2Ch 9:12), and the king hands the choice to Barzillai, who chooses that Chimham go in his place (2Sa 19:38), the verb being the ordinary one of choosing; the choice of another is honoured.
    nodes here: #1144046 #1155309 #1202270; traces #17555 #19547 #19835 #19858
#25811 [layer-3.1/statement/inner_being, this run] At Psa 73:25 the speaker who had envied the arrogant desires no one on earth besides God, though flesh and heart may fail.
    nodes here: #1264014; traces #17626
#25812 [layer-3.1/statement/inner_being, this run] At Job 21:14 those who spend their days in prosperity refuse the knowledge of the ways of God by reckoning that there is no profit in serving or praying to him.
    nodes here: #1238012; traces #17634
#25813 [layer-3.1/statement/inner_being, this run] At Job 33:32 Elihu desires to justify Job, to bring his soul back from the pit: the desire aims at the good of another.
    nodes here: #1236674; traces #17642
#25814 [layer-3.1/party/inner_being, this run] At 1Th 2:17 the eager desire to come back to the readers is blocked again and again, and Satan is named as the one who blocked it.
    nodes here: #1497263; traces #17691
#25815 [layer-3.1/party/inner_being, this run] Jesus speaks his will to the Father that those given him be with him and see his glory, resting on the love of the Father (Joh 17:24), and he calls those he wills, who come and are appointed to be with him (Mar 3:13).
    nodes here: #1425251 #1454895; traces #17696 #17697
#25816 [layer-3.1/statement/inner_being, this run] At Psa 112:10 the wicked man sees the honour of the righteous, gnashes his teeth and melts away while his desire perishes; the verse names no envy.
    nodes here: #1248439; traces #17855
#25817 [layer-3.1/statement/inner_being, this run] At Psa 34:12 the want of life is assumed and asked as a question, and it has an aim: days are wanted for the good that can be seen in them.
    nodes here: #1264078; traces #17871
#25818 [layer-3.1/link/inner_being, this run] At Gen 3:6 the seeing of the woman follows the seeing of God, who saw that what he made was good: she sees the tree as good and desirable, and then takes.
    nodes here: #994221; traces #17912
#25819 [layer-3.1/link/inner_being, this run] At Jer 42:22 the remnant first promise to do what the Lord says, then want the opposite, Egypt, where they expect no war or hunger, and the sword they fear overtakes them there.
    nodes here: #1335685; traces #17924
#25820 [layer-3.1/link/inner_being, this run] Wanting godliness leads into persecution (2Ti 3:12) as wanting riches leads into temptation and a snare (1Ti 6:9), the same verb of wanting with opposite aims; beside the second stand contentment and the call to flee and pursue righteousness.
    nodes here: #1499203 #1499215 #1500128; traces #17939 #20187
#25821 [layer-3.1/statement/inner_being, this run] The person rules over what would rule him: Cain must rule over sin whose desire is for him (Gen 4:7), and the man has his desire under control (1Cor 7:37).
    nodes here: #993065 #1482997; traces #18993
#25822 [layer-3.1/link/inner_being, this run] Choosing is paired with desiring: the oaks were desired and the gardens chosen (Isa 1:29), as the soul delights in what it has chosen, and shame falls on the thing chosen.
    nodes here: #1307342; traces #19472 #19659 #19845 #19873
#25823 [layer-3.1/statement/inner_being, this run] The desire of the soul is set by the place the Lord chooses: ordinary meat is allowed in the towns whenever the soul desires when the place is far (Deu 12:20, Deu 12:21), the whole desire of the soul draws the Levite to the chosen place (Deu 18:6), and at the place appetite, the fear of the Lord and rejoicing are held together (Deu 14:26).
    nodes here: #1068261 #1068269 #1068321 #1068322 #1075497; traces #19476 #19937 #19938 #19958 #20258 #20266 #19933
#25824 [layer-3.1/link/inner_being, this run] At 2Cor 8:11 the readiness in desiring has to be completed by doing: the desire is the start and the completing its end.
    nodes here: #1488745; traces #19865
#25825 [layer-3.1/statement/inner_being, this run] At Phili 1:23 the choice between departing and remaining stays open: Paul cannot tell which he would choose, his desire set on the one and necessity on the other.
    nodes here: #1494055; traces #19923
#25826 [layer-3.1/statement/inner_being, this run] The desire to know is a wish to understand the real reason: the tribune at Act 22:30 and Act 23:28 wants to know why Paul is accused, and acts to find out.
    nodes here: #1462070 #1467659; traces #20184
#25827 [layer-3.1/statement/inner_being, this run] At Eph 2:3 the mind has wills of its own beside those of the flesh, and the former life carried out both.
    nodes here: #1491913; traces #20476
#25828 [layer-3.1/link/inner_being, this run] At Deu 18:16 the asking at Horeb, recalled when the prophet to come is promised, runs in sequence: the people asked of the Lord, pleaded not to hear his voice or see the great fire again, and gave their dying as the reason, his presence being too much for them.
    nodes here: #1073826; traces #21119 #21124 #21125 #25097
#25829 [layer-3.1/statement/inner_being, this run] The soul as appetite is turned two ways in these senses: toward harm, where the enemy would have his fill of Israel, the treacherous want violence and the great man voices an evil craving (Exo 15:9, Pro 13:2, Mic 7:3), and toward being met, where the afflicted, the hearer and Israel have their appetite satisfied (Isa 58:10, Isa 58:11, Jer 50:19).
    nodes here: #1005420 #1276606 #1294111 #1294130 #1319488 #1393530; traces #25176 #25177
#25830 [layer-3.1/link/inner_being, this run] At Deu 21:11 the attachment of the man to the captive follows his sight of her beauty, and the wish to take her as wife follows the attachment: sight, then attachment, then the intended act.
    nodes here: #1081735; traces #25172
#26077 [layer-3.1/statement/inner_being, this run] Sexual passion is named as a sin to be put to death (Col 3:5) and is the thing God gives people up to in Rom 1:26-27, where it consumes them for one another; the working is a desire that takes hold of the person and has persons as its object.
    nodes here: #1495869 #1495867 #1495868 #1495870 #1495871; 7 elsewhere; traces #26057 #26058 #26063 #26064
#26152 [layer-3.1/party/inner_being, this run] The flesh and the Spirit stand as parties to the want in Gal 5:17: the desires of each are set against the other, and the readers are kept from doing what they want; the want sits between two beings working with the inner being.
    nodes here: #1491023 #1491039; 9 elsewhere; traces #26118 #26091

VERSE TEXT (for read-back):
Mic 7:3: Their hands are on what is evil, to do it well; the prince and the judge ask for a bribe, and the great man utters the evil desire of his soul; thus they weave it together.
Pro 13:19: A desire fulfilled is sweet to the soul, but to turn away from evil is an abomination to fools.
Rom 9:22: What if God, desiring to show his wrath and to make known his power, has endured with much patience vessels of wrath prepared for destruction,
Eph 2:3: among whom we all once lived in the passions of our flesh, carrying out the desires of the flesh and the mind, and were by nature children of wrath, like the rest of mankind.
1Ti 2:8: I desire then that in every place the men should pray, lifting holy hands without anger or quarreling;
Psa 112:10: The wicked man sees it and is angry; he gnashes his teeth and melts away; the desire of the wicked will perish!
Psa 10:3: For the wicked boasts of the desires of his soul, and the one greedy for gain curses and renounces the Lord.
Ecc 12:5: they are afraid also of what is high, and terrors are in the way; the almond tree blossoms, the grasshopper drags itself along, and desire fails, because man is going to his eternal home, and the mourners go about the streets —
Pro 11:23: The desire of the righteous ends only in good, the expectation of the wicked in wrath.
Ecc 2:10: And whatever my eyes desired I did not keep from them. I kept my heart from no pleasure, for my heart found pleasure in all my toil, and this was my reward for all my toil.
Rom 13:14: But put on the Lord Jesus Christ, and make no provision for the flesh, to gratify its desires.
Gal 5:24: And those who belong to Christ Jesus have crucified the flesh with its passions and desires.
Phili 1:23: I am hard pressed between the two. My desire is to depart and be with Christ, for that is far better.
1Ti 5:11: But refuse to enroll younger widows, for when their passions draw them away from Christ, they desire to marry
2Ti 3:12: Indeed, all who desire to live a godly life in Christ Jesus will be persecuted,
Mar 4:19: but the cares of the world and the deceitfulness of riches and the desires for other things enter in and choke the word, and it proves unfruitful.
Exo 15:9: The enemy said, ‘I will pursue, I will overtake, I will divide the spoil, my desire shall have its fill of them. I will draw my sword; my hand shall destroy them.’
Deu 12:20: “ When the Lord your God enlarges your territory, as he has promised you, and you say, ‘I will eat meat,’ because you crave meat, you may eat meat whenever you desire.
Deu 14:26: and spend the money for whatever you desire — oxen or sheep or wine or strong drink, whatever your appetite craves. And you shall eat there before the Lord your God and rejoice, you and your household.
Deu 18:6: “And if a Levite comes from any of your towns out of all Israel, where he lives —and he may come when he desires — to the place that the Lord will choose,
Pro 13:2: From the fruit of his mouth a man eats what is good, but the desire of the treacherous is for violence.
Song 6:12: Before I was aware, my desire set me among the chariots of my kinsman, a prince.
Isa 58:10: if you pour yourself out for the hungry and satisfy the desire of the afflicted, then shall your light rise in the darkness and your gloom be as the noonday.
Isa 58:11: And the Lord will guide you continually and satisfy your desire in scorched places and make your bones strong; and you shall be like a watered garden, like a spring of water, whose waters do not fail.
Jer 34:16: but then you turned around and profaned my name when each of you took back his male and female slaves, whom you had set free according to their desire, and you brought them into subjection to be your slaves.
Jer 44:14: so that none of the remnant of Judah who have come to live in the land of Egypt shall escape or survive or return to the land of Judah, to which they desire to return to dwell there. For they shall not return, except some fugitives.”
Jer 50:19: I will restore Israel to his pasture, and he shall feed on Carmel and in Bashan, and his desire shall be satisfied on the hills of Ephraim and in Gilead.
Eze 24:25: “As for you, son of man, surely on the day when I take from them their stronghold, their joy and glory, the delight of their eyes and their soul’s desire, and also their sons and daughters,
Mic 7:1: Woe is me! For I have become as when the summer fruit has been gathered, as when the grapes have been gleaned: there is no cluster to eat, no first-ripe fig that my soul desires.
Amo 5:18: Woe to you who desire the day of the Lord! Why would you have the day of the Lord? It is darkness, and not light,
1Jo 2:16: For all that is in the world — the desires of the flesh and the desires of the eyes and pride of life — is not from the Father but is from the world.
Gal 6:13: For even those who are circumcised do not themselves keep the law, but they desire to have you circumcised that they may boast in your flesh.
Mat 15:28: Then Jesus answered her, “ O woman, great is your faith! Let it be done for you as you desire.” And her daughter was healed instantly.
Luk 5:39: And no one after drinking old wine desires new, for he says, ‘The old is good.’”
Luk 8:20: And he was told, “ Your mother and your brothers are standing outside, desiring to see you.”
Luk 10:24: For I tell you that many prophets and kings desired to see what you see, and did not see it, and to hear what you hear, and did not hear it.”
Gal 4:21: Tell me, you who desire to be under the law, do you not listen to the law?
Gal 5:16: But I say, walk by the Spirit, and you will not gratify the desires of the flesh.
1Ti 1:7: desiring to be teachers of the law, without understanding either what they are saying or the things about which they make confident assertions.
Heb 10:5: Consequently, when Christ came into the world, he said, “ Sacrifices and offerings you have not desired, but a body have you prepared for me;
Heb 10:8: When he said above, “You have neither desired nor taken pleasure in sacrifices and offerings and burnt offerings and sin offerings ” ( these are offered according to the law ),
Rev 22:17: The Spirit and the Bride say, “ Come.” And let the one who hears say, “ Come.” And let the one who is thirsty come; let the one who desires take the water of life without price.
Jude 16: These are grumblers, malcontents, following their own sinful desires; they are loud-mouthed boasters, showing favoritism to gain advantage.
Job 13:3: But I would speak to the Almighty, and I desire to argue my case with God.
Job 33:32: If you have any words, answer me; speak, for I desire to justify you.
Gen 3:16: To the woman he said, “I will surely multiply your pain in childbearing; in pain you shall bring forth children. Your desire shall be for your husband, and he shall rule over you.”
Deu 5:21: “‘And you shall not covet your neighbor’s wife. And you shall not desire your neighbor’s house, his field, or his male servant, or his female servant, his ox, or his donkey, or anything that is your neighbor’s.’
1Ki 10:13: And King Solomon gave to the queen of Sheba all that she desired, whatever she asked besides what was given her by the bounty of King Solomon. So she turned and went back to her own land with her servants.
2Ch 9:12: And King Solomon gave to the queen of Sheba all that she desired, whatever she asked besides what she had brought to the king. So she turned and went back to her own land with her servants.
Act 22:30: But on the next day, desiring to know the real reason why he was being accused by the Jews, he unbound him and commanded the chief priests and all the council to meet, and he brought Paul down and set him before them.
Luk 23:8: When Herod saw Jesus, he was very glad, for he had long desired to see him, because he had heard about him, and he was hoping to see some sign done by him.
Jam 1:14: But each person is tempted when he is lured and enticed by his own desire.
Job 17:11: My days are past; my plans are broken off, the desires of my heart.
Jer 17:16: I have not run away from being your shepherd, nor have I desired the day of sickness. You know what came out of my lips; it was before your face.
Mat 9:13: Go and learn what this means: ‘I desire mercy, and not sacrifice.’ For I came not to call the righteous, but sinners.”
Luk 16:21: who desired to be fed with what fell from the rich man’s table. Moreover, even the dogs came and licked his sores.
2Cor 8:10: And in this matter I give my judgment: this benefits you, who a year ago started not only to do this work but also to desire to do it.
1Th 2:8: So, being affectionately desirous of you, we were ready to share with you not only the gospel of God but also our own selves, because you had become very dear to us.
Heb 11:16: But as it is, they desire a better country, that is, a heavenly one. Therefore God is not ashamed to be called their God, for he has prepared for them a city.
Mat 27:43: He trusts in God; let God deliver him now, if he desires him. For he said, ‘I am the Son of God.’”
Luk 10:29: But he, desiring to justify himself, said to Jesus, “ And who is my neighbor?”
Luk 17:22: And he said to the disciples, “The days are coming when you will desire to see one of the days of the Son of Man, and you will not see it.
Luk 22:15: And he said to them, “I have earnestly desired to eat this Passover with you before I suffer.
Mar 3:13: And he went up on the mountain and called to him those whom he desired, and they came to him.
Luk 23:20: Pilate addressed them once more, desiring to release Jesus,
Deu 18:16: just as you desired of the Lord your God at Horeb on the day of the assembly, when you said, ‘Let me not hear again the voice of the Lord my God or see this great fire any more, lest I die.’
1Sa 18:25: Then Saul said, “ Thus shall you say to David, ‘The king desires no bride-price except a hundred foreskins of the Philistines, that he may be avenged of the king’s enemies.’” Now Saul thought to make David fall by the hand of the Philistines.
2Sa 3:21: And Abner said to David, “I will arise and go and will gather all Israel to my lord the king, that they may make a covenant with you, and that you may reign over all that your heart desires.” So David sent Abner away, and he went in peace.
2Sa 19:38: And the king answered, “ Chimham shall go over with me, and I will do for him whatever seems good to you, and all that you desire of me I will do for you.”
1Ki 5:8: And Hiram sent to Solomon, saying, “I have heard the message that you have sent to me. I am ready to do all you desire in the matter of cedar and cypress timber.
Est 2:13: when the young woman went in to the king in this way, she was given whatever she desired to take with her from the harem to the king’s palace.
Job 21:14: They say to God, ‘ Depart from us! We do not desire the knowledge of your ways.
Psa 35:25: Let them not say in their hearts, “ Aha, our heart’s desire!” Let them not say, “We have swallowed him up.”
2Sa 23:5: “ For does not my house stand so with God? For he has made with me an everlasting covenant, ordered in all things and secure. For will he not cause to prosper all my help and my desire?
Deu 12:21: If the place that the Lord your God will choose to put his name there is too far from you, then you may kill any of your herd or your flock, which the Lord has given you, as I have commanded you, and you may eat within your towns whenever you desire.
Isa 26:8: In the path of your judgments, O Lord, we wait for you; your name and remembrance are the desire of our soul.
Mat 12:7: And if you had known what this means, ‘I desire mercy, and not sacrifice,’ you would not have condemned the guiltless.
Pro 21:10: The soul of the wicked desires evil; his neighbor finds no mercy in his eyes.
Pro 19:22: What is desired in a man is steadfast love, and a poor man is better than a liar.
Hos 6:6: For I desire steadfast love and not sacrifice, the knowledge of God rather than burnt offerings.
2Ch 15:15: And all Judah rejoiced over the oath, for they had sworn with all their heart and had sought him with their whole desire, and he was found by them, and the Lord gave them rest all around.
Jude 7: just as Sodom and Gomorrah and the surrounding cities, which likewise indulged in sexual immorality and pursued unnatural desire, serve as an example by undergoing a punishment of eternal fire.
1Cor 7:37: But whoever is firmly established in his heart, being under no necessity but having his desire under control, and has determined this in his heart, to keep her as his betrothed, he will do well.
Pro 21:25: The desire of the sluggard kills him, for his hands refuse to labor.
Jer 42:22: Now therefore know for a certainty that you shall die by the sword, by famine, and by pestilence in the place where you desire to go to live.”
Psa 140:8: Grant not, O Lord, the desires of the wicked; do not further their evil plot, or they will be exalted! Selah
Pro 10:24: What the wicked dreads will come upon him, but the desire of the righteous will be granted.
Heb 13:18: Pray for us, for we are sure that we have a clear conscience, desiring to act honorably in all things.
Psa 20:4: May he grant you your heart’s desire and fulfill all your plans!
Gen 4:7: If you do well, will you not be accepted? And if you do not do well, sin is crouching at the door. Its desire is for you, and you must rule over it.”
Psa 145:16: You open your hand; you satisfy the desire of every living thing.
Psa 10:17: O Lord, you hear the desire of the afflicted; you will strengthen their heart; you will incline your ear
Psa 145:19: He fulfills the desire of those who fear him; he also hears their cry and saves them.
Eph 4:22: to put off your old self, which belongs to your former manner of life and is corrupt through deceitful desires,
2Pe 1:4: by which he has granted to us his precious and very great promises, so that through them you may become partakers of the divine nature, having escaped from the corruption that is in the world because of sinful desire.
Heb 6:17: So when God desired to show more convincingly to the heirs of the promise the unchangeable character of his purpose, he guaranteed it with an oath,
1Cor 10:6: Now these things took place as examples for us, that we might not desire evil as they did.
Gal 5:17: For the desires of the flesh are against the Spirit, and the desires of the Spirit are against the flesh, for these are opposed to each other, to keep you from doing the things you want to do.
1Ti 3:1: The saying is trustworthy: If anyone aspires to the office of overseer, he desires a noble task.
Heb 6:11: And we desire each one of you to show the same earnestness to have the full assurance of hope until the end,
Jam 4:2: You desire and do not have, so you murder. You covet and cannot obtain, so you fight and quarrel. You do not have, because you do not ask.
Joh 8:44: You are of your father the devil, and your will is to do your father’s desires. He was a murderer from the beginning, and does not stand in the truth, because there is no truth in him. When he lies, he speaks out of his own character, for he is a liar and the father of lies.
Col 3:5: Put to death therefore what is earthly in you: sexual immorality, impurity, passion, evil desire, and covetousness, which is idolatry.
1Th 2:17: But since we were torn away from you, brothers, for a short time, in person not in heart, we endeavored the more eagerly and with great desire to see you face to face,
1Ti 6:9: But those who desire to be rich fall into temptation, into a snare, into many senseless and harmful desires that plunge people into ruin and destruction.
Jam 1:15: Then desire when it has conceived gives birth to sin, and sin when it is fully grown brings forth death.
2Pe 3:3: knowing this first of all, that scoffers will come in the last days with scoffing, following their own sinful desires.
1Jo 2:17: And the world is passing away along with its desires, but whoever does the will of God abides forever.
1Cor 12:31: But earnestly desire the higher gifts. And I will show you a still more excellent way.
1Cor 14:1: Pursue love, and earnestly desire the spiritual gifts, especially that you may prophesy.
1Cor 14:39: So, my brothers, earnestly desire to prophesy, and do not forbid speaking in tongues.
1Ki 11:37: And I will take you, and you shall reign over all that your soul desires, and you shall be king over Israel.
Job 23:13: But he is unchangeable, and who can turn him back? What he desires, that he does.
Psa 45:11: and the king will desire your beauty. Since he is your lord, bow to him.
Psa 132:13: For the Lord has chosen Zion; he has desired it for his dwelling place:
Psa 132:14: “ This is my resting place forever; here I will dwell, for I have desired it.
Pro 23:3: Do not desire his delicacies, for they are deceptive food.
Pro 23:6: Do not eat the bread of a man who is stingy; do not desire his delicacies,
Pro 24:1: Be not envious of evil men, nor desire to be with them,
Ecc 6:2: a man to whom God gives wealth, possessions, and honor, so that he lacks nothing of all that he desires, yet God does not give him power to enjoy them, but a stranger enjoys them. This is vanity; it is a grievous evil.
Gen 3:6: So when the woman saw that the tree was good for food, and that it was a delight to the eyes, and that the tree was to be desired to make one wise, she took of its fruit and ate, and she also gave some to her husband who was with her, and he ate.
Psa 19:10: More to be desired are they than gold, even much fine gold; sweeter also than honey and drippings of the honeycomb.
Psa 68:16: Why do you look with hatred, O many-peaked mountain, at the mount that God desired for his abode, yes, where the Lord will dwell forever?
Pro 6:25: Do not desire her beauty in your heart, and do not let her capture you with her eyelashes;
Isa 1:29: For they shall be ashamed of the oaks that you desired; and you shall blush for the gardens that you have chosen.
Isa 53:2: For he grew up before him like a young plant, and like a root out of dry ground; he had no form or majesty that we should look at him, and no beauty that we should desire him.
1Pe 3:10: For “Whoever desires to love life and see good days, let him keep his tongue from evil and his lips from speaking deceit;
Deu 12:15: “ However, you may slaughter and eat meat within any of your towns, as much as you desire, according to the blessing of the Lord your God that he has given you. The unclean and the clean may eat of it, as of the gazelle and as of the deer.
1Ki 9:1: As soon as Solomon had finished building the house of the Lord and the king’s house and all that Solomon desired to build,
Psa 73:25: Whom have I in heaven but you? And there is nothing on earth that I desire besides you.
Psa 34:12: What man is there who desires life and loves many days, that he may see good?
1Ki 5:10: So Hiram supplied Solomon with all the timber of cedar and cypress that he desired,
1Ki 9:11: and Hiram king of Tyre had supplied Solomon with cedar and cypress timber and gold, as much as he desired, King Solomon gave to Hiram twenty cities in the land of Galilee.
Job 31:16: “ If I have withheld anything that the poor desired, or have caused the eyes of the widow to fail,
Psa 107:30: Then they were glad that the waters were quiet, and he brought them to their desired haven.
Pro 3:15: She is more precious than jewels, and nothing you desire can compare with her.
Pro 8:11: for wisdom is better than jewels, and all that you may desire cannot compare with her.
Pro 19:2: Desire without knowledge is not good, and whoever makes haste with his feet misses his way.
Psa 21:2: You have given him his heart’s desire and have not withheld the request of his lips. Selah
Psa 37:4: Delight yourself in the Lord, and he will give you the desires of your heart.
Est 1:8: And drinking was according to this edict: “There is no compulsion.” For the king had given orders to all the staff of his palace to do as each man desired.
Pro 13:12: Hope deferred makes the heart sick, but a desire fulfilled is a tree of life.
Pro 18:1: Whoever isolates himself seeks his own desire; he breaks out against all sound judgment.
Act 23:28: And desiring to know the charge for which they were accusing him, I brought him down to their council.
Rom 10:1: Brothers, my heart’s desire and prayer to God for them is that they may be saved.
Luk 14:28: For which of you, desiring to build a tower, does not first sit down and count the cost, whether he has enough to complete it?
Joh 17:24: Father, I desire that they also, whom you have given me, may be with me where I am, to see my glory that you have given me because you loved me before the foundation of the world.
Act 24:27: When two years had elapsed, Felix was succeeded by Porcius Festus. And desiring to do the Jews a favor, Felix left Paul in prison.
Rom 7:18: For I know that nothing good dwells in me, that is, in my flesh. For I have the desire to do what is right, but not the ability to carry it out.
1Cor 14:35: If there is anything they desire to learn, let them ask their husbands at home. For it is shameful for a woman to speak in church.
2Cor 8:11: So now finish doing it as well, so that your readiness in desiring it may be matched by your completing it out of what you have.
1Ti 2:4: who desires all people to be saved and to come to the knowledge of the truth.
Heb 12:17: For you know that afterward, when he desired to inherit the blessing, he was rejected, for he found no chance to repent, though he sought it with tears.
Rev 11:6: They have the power to shut the sky, that no rain may fall during the days of their prophesying, and they have power over the waters to turn them into blood and to strike the earth with every kind of plague, as often as they desire.
1Sa 23:20: Now come down, O king, according to all your heart’s desire to come down, and our part shall be to surrender him into the king’s hand.”
Deu 21:11: and you see among the captives a beautiful woman, and you desire to take her to be your wife,
1Ki 9:19: and all the store cities that Solomon had, and the cities for his chariots, and the cities for his horsemen, and whatever Solomon desired to build in Jerusalem, in Lebanon, and in all the land of his dominion.
2Ch 8:6: and Baalath, and all the store cities that Solomon had and all the cities for his chariots and the cities for his horsemen, and whatever Solomon desired to build in Jerusalem, in Lebanon, and in all the land of his dominion.
Song 7:10: I am my beloved’s, and his desire is for me.
Act 28:22: But we desire to hear from you what your views are, for with regard to this sect we know that everywhere it is spoken against.”
