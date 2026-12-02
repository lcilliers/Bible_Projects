# read2 packet: desire / will; willing; willingly; wills -- step 3.1 (the elements of the subgroup: what the evidence shows of the working of the inner being) -- part 1 of 1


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

SUBGROUP 'will; willing; willingly; wills'
CODES (lettered code | surfaces here | gloss (a label) | sense head):
- G0846 | will | it/s/he | it/s/he
- G1013 | will | plan | plan
- G1014 | will, willing, wills | to plan | to plan
- G1096 | will | to be | to be
- G1242 | will | covenant | covenant
- G1437 | will | if | if
- G1487I | will | if: is[question] | if: is[question]
- G1510 | will | to be | to be
- G1587 | will | to fail | to fail
- G1596 | willingly | voluntarily | voluntarily
- G1635 | willingly | voluntarily | voluntarily
- G1715 | will | before | before
- G2106 | willing | to delight | to delight
- G2192 | will | to have/be | to have/be
- G2307 | will | will/desire | will/desire
- G2308 | will | will | will
- G2309 | will, willing, willing to, wills | to will/desire | to will/desire
- G2532 | will | and | and
- G3195 | will | to ensue | to ensue
- G3303 | will | on the other hand | on the other hand
- G3333 | will | to summon | to summon
- G3361 | Will, will | not | not
- G3385 | Will, will | surely not | surely not
- G3739 | will | which | which
- G4160G | will | to do/make: do | to do/make: do
- G4218 | will | once/when | once/when
- G4289 | willing | eager | eager
- G4459 | will | how?! | how?!
- H0014 | will, willing | be willing | be willing
- H0227A | will | then | then
- H0310A | will | after | after
- H0413 | wills | to[wards] | to[wards]
- H0518A | willing | if | if/whether or/though
- H0518I | Will, will | if: surely yes | surely yes
- H0854 | willing | with | with
- H1288 | will | to bless | to bless
- H1644G | will | to drive out: drive out | drive out
- H1934 | will | to be | to be
- H1961 | will | to be | to be
- H2009 | will | behold | behold
- H2654A | will, willing | to delight in | to delight in
- H2655 | willing | delighting | delighting
- H2656 | will, willing | pleasure | pleasure
- H3254G | will | to add: again | again/continue/more[instances]
- H3318P | will | to come out: surrender | surrender/failed(heart)
- H3426 | will | there | there
- H3588A | will | for | for
- H3644G | will | like | like
- H3808 | will | not | not
- H3820A | will | heart | heart
- H4994 | will | please | please
- H5068 | willingly | be willing | be willing
- H5071 | willingly | freewill offering | freewill offering
- H5081G | willing | noble: willing | willing
- H5315L | will, willing | soul: appetite | soul: appetite
- H5352 | will | to clear | to clear
- H5414G | will, willingly | to give: give | give/deliver/send/produce
- H5414I | will | to give: make | make
- H5921A | will | upon | upon
- H5927G | will | to ascend: rise | rise/go
- H5927H | will | to ascend: establish | establish/raise/bring
- H6213A | will | to make: do | do/perform
- H6310I | will | lip: word | word/command
- H6485I | will | to reckon: visit | visit/inspect
- H7470 | will | pleasure | pleasure
- H7522 | will, wills | acceptance | acceptance
- H7592 | will | to ask | to ask
- H7725G | will | to return: return | return
- H7725J | will | to return: again | again/constantly

DIFFERING SURFACES: these codes carry different surfaces within the subgroup; the lexicon is given for them only. State why the surfaces differ.
- G1014 surfaces ['will', 'willing', 'wills']; meaning tree: to wish, will, desire; to choose, determine, plan / <b>to be willing, disposed,</b> <ref='Mrk.15.15'>Mk. 15:15</ref>; <ref='Act.25.20'>Acts 25:20;</ref> 28:18; <b>to intend,</b> <ref='Mat.1.19'>Mt. 1:19</ref>; <ref='Act.5.28'>Acts 5:28;</ref> 12:4; <ref='2Co.1.15'>2Cor. 1:15;</ref> <b>to desire,</b> <ref='1Ti.6.9'>1Tim. 6:9;</ref> <b>to choose, be pleased,</b> <ref='Jhn.18.39'>Jn. 18:39</ref>; <ref='Act.18.15'>Acts 18:15;</ref> <ref='Jas.3.4'>Jas. 3:4;</ref> <b>to will, decree, appoint,</b> <ref='Luk.22.42'>Lk. 22:42</ref>; <ref='Jas.1.18'>Jas. 1:18;</ref> <ref='1Co.12.11'>1Cor. 12:11;</ref> <ref='1Ti.2.8'>1Tim. 2:8;</ref> 5:14; <greek>ἐβουλόμην</greek>, <b>I could wish,</b> <ref='Act.25.22'>Acts 25:22</ref>
- G2309 surfaces ['will', 'willing', 'willing to', 'wills']; meaning tree: to will, decide, want to; wish, desire / <b>to exercise the will,</b> properly by an unimpassioned operation; <b>to be willing, wish</b> <ref='Mat.17.4'>Mt. 17:4</ref>; <b>to be inclined, disposed,</b> <ref='Rom.13.3'>Rom. 13:3;</ref> <b>to choose, decide</b> <ref='Luk.1.62'>Lk. 1:62</ref>; <b>to intend, design,</b> <ref='Luk.14.28'>Lk. 14:28</ref>; <b>to will,</b> <ref='Jhn.5.21; 21:22'>Jn. 5:21; 21:22</ref>; <greek>ἤθελον</greek>, <b>I could wish,</b> <ref='Gal.4.20'>Gal. 4:20</ref>
- H0014 surfaces ['will', 'willing']; meaning tree: to be willing, consent / (Qal) / to be willing / to consent, yield to, accept / to desire
- H2654A surfaces ['will', 'willing']; meaning tree: to delight in, take pleasure in, desire, be pleased with / (Qal) / of men / 1a1a) to take pleasure in, delight in / 1a1b) to delight, desire, be pleased to do / of God / 1a2a) to delight in, have pleasure in / 1a2b) to be pleased to do
- H2656 surfaces ['will', 'willing']; meaning tree: delight, pleasure / delight / desire, longing / the good pleasure / that in which one takes delight
- H5315L surfaces ['will', 'willing']; meaning tree: soul, self, life, creature, person, appetite, mind, living being, desire, emotion, passion / that which breathes, the breathing substance or being, soul, the inner being of man / living being / living being (with life in the blood) / the man himself, self, person or individual / seat of the appetites / seat of emotions and passions / activity of mind / uncertain / activity of the will / uncertain / activity of the character / uncertain
- H5414G surfaces ['will', 'willingly']; meaning tree: to give, put, set / (Qal) / to give, bestow, grant, permit, ascribe, employ, devote, consecrate, dedicate, pay wages, sell, exchange, lend, commit, entrust, give over, deliver up, yield produce, occasion, produce, requite to, report, mention, utter, stretch out, extend / to put, set, put on, put upon, set, appoint, assign, designate / to make, constitute / (Niphal) / to be given, be bestowed, be provided, be entrusted to, be granted to, be permitted, be issued, be published, be uttered, be assigned / to be set, be put, be made, be inflicted / (Hophal) / to be given, be bestowed, be given up, be delivered up / to be put upon
- H7522 surfaces ['will', 'wills']; meaning tree: pleasure, delight, favour, goodwill, acceptance, will / goodwill, favour / acceptance / will, desire, pleasure, self-will

EVIDENCE (the observations to take up, in order):
#26214 [layer-1/group/evidence, this run] The will of God as the ground of Paul's apostleship: in the opening of 1Co 1:1, 2Co 1:1, Eph 1:1, Col 1:1 and 2Ti 1:1 the commission is said to come by God's will, and the will here is a noun that names the source of the calling, not an act of the writer.
    nodes here: #1480422 #1486324 #1491981 #1495303 #1499995
    verses: 1Cor 1:1, 2Cor 1:1, 2Ti 1:1, Col 1:1, Eph 1:1
#26215 [layer-1/group/evidence, this run] A will that is done, stood in or lived by: bondservants do the will of God (Eph 6:6), Epaphras prays that the Colossians stand in it (Col 4:12), it is what thanks is given in (1Th 5:18), God equips for it (Heb 13:21), the one who does it enters (Mat 7:21), the son who did it (Mat 21:31), the food of the Son (Joh 4:34); in 2Ti 2:26 the will done is the devil's, so the noun names whoever holds the captives, not only God.
    nodes here: #1492526 #1495647 #1496822 #1502121 #1406098 #1408442 #1447157 #1500214
    verses: 1Th 5:18, 2Ti 2:26, Col 4:12, Eph 6:6, Heb 13:21, Joh 4:34, Mat 21:31, Mat 7:21
#26216 [layer-1/group/evidence, this run] A will as the source or measure that settles an outcome: adoption follows the purpose of God's will (Eph 1:5), sanctification comes by that will (Heb 10:10), asking is heard when it is by his will (1Jo 5:14), and prophecy was not produced by the will of man (2Pe 1:21), where the will of man is the source set against the Spirit.
    nodes here: #1492033 #1502084 #1510336 #1509287 #1503641 #1492987
    verses: 1Jo 5:14, 2Pe 1:21, Eph 1:11, Eph 1:5, Heb 10:10, Heb 2:4
#26217 [layer-1/group/evidence, this run] Gethsemane: the will of the one who prays is set beside the Father's, as a verb of willing and as the noun, in Mat 26:39, Mar 14:36 and Luk 22:42, with if you are willing in Luk 22:42 and the prayer your will be done in Mat 26:42; both wills are named in one verse and the speaker yields.
    nodes here: #1409244 #1422833 #1433064 #1433073 #1409284
    verses: Luk 22:42, Mar 14:36, Mat 26:39, Mat 26:42
#26218 [layer-1/group/evidence, this run] Willing as consent to a request: the leper asks in Mat 8:2 and Mar 1:40 if Jesus will, and Jesus answers with the same word as his own consent in Mat 8:3 and Mar 1:41; the verb is the answer to the request and the act follows at once.
    nodes here: #1406112 #1406123 #1420738 #1420749 #1434890 #1439672
    verses: Luk 5:12, Luk 5:13, Mar 1:40, Mar 1:41, Mat 8:2, Mat 8:3
#26219 [layer-1/group/evidence, this run] The will of a speaker as the condition that decides an outcome: what Jesus wills for the other disciple in Joh 21:22, and the will of the Lord as the condition of any plan to live and act in Jas 4:15.
    nodes here: #1449933 #1506334 #1451517 #1462801 #1482004
    verses: 1Cor 4:19, Act 18:21, Jam 4:15, Joh 21:22, Joh 21:23
#26220 [layer-1/group/evidence, this run] The Hebrew willing as consent that is refused or withheld: Israel will not listen (Eze 20:8), the Lord declines to forgive (Deu 29:20) and declines to destroy Judah (2Ki 8:19), the Syrians decline to help the Ammonites (1Ch 19:19), the ox will not serve (Job 39:9), the woman might decline to follow (Gen 24:5), Jehoshaphat declines the offer (1Ki 22:49); the verb of willing sits in a negation or a question that expects a refusal.
    nodes here: #1348483 #1066940 #1188224 #1236978 #980801 #1155996 #1173361 #1030583 #1030584 #1073976 #1204629 #1364631 #1364638 #1000362 #1000363 #1149406
    verses: 1Ch 19:19, 1Ki 22:49, 2Ch 21:7, 2Ki 8:19, 2Sa 6:10, Deu 25:7, Deu 29:20, Eze 20:8, Eze 3:7, Gen 24:5, Gen 24:8, Job 39:9, Lev 26:21
#26221 [layer-1/group/evidence, this run] Willing as a condition put to another: Abraham asks if the Hittites are willing that he bury his dead (Gen 23:8) and Paul says the Jews know him if they are willing to testify (Act 26:5); the consent of another party is asked for, not refused.
    nodes here: #977760 #977761 #1461869 #1116288 #1311923
    verses: Act 26:5, Gen 23:8, Isa 1:19, Rut 3:13
#26222 [layer-1/group/evidence, this run] The will of a person that sets his own course: the king does as he wills (Dan 11:36), Balaam cannot go beyond the word of the Lord of his own will (Num 24:13), and the will of the pilot directs the ship (Jas 3:4); the will is the source of the person's own choosing and direction.
    nodes here: #1375793 #1048145 #1506422 #1434760 #1477452 #1477456 #1380047 #1483396 #1506885 #1380709 #1380715 #1380717 #1280564 #1454840 #1341001
    verses: 1Cor 12:11, Dan 11:16, Dan 11:28, Dan 11:3, Dan 11:36, Jam 1:18, Jam 3:4, Jer 16:12, Joh 5:21, Luk 4:6, Num 24:13, Pro 21:1, Rom 9:18
#26223 [layer-1/group/evidence, this run] The will of enemies as what a person may be given up to: the psalmist prays not to be given up to the will of his adversaries (Psa 27:12), and the one the Lord protects is not given up to the will of his enemies (Psa 41:2); the will here is the wish of hostile persons over him.
    nodes here: #1249110 #1250046 #1439283
    verses: Luk 23:25, Psa 27:12, Psa 41:2
#26224 [layer-1/group/evidence, this run] The future will of the speaker's own declared act: the people state what they will do (Jer 44:17), David (2Sa 9:7), the Lord (Eze 30:12, Isa 62:8), the king (2Ki 7:12) and the horseman of Egypt (Jer 46:8) say what they will do; the surface will is the sign of a resolve or promise, not a verb of willing.
    nodes here: #1318596 #1318597 #1137172 #1353224 #1173256 #1324345 #1297339 #1030588 #1465387 #1483746 #1504898 #1002007 #1245376 #1519254
    verses: 1Cor 16:3, 2Ki 7:12, 2Sa 9:7, Act 24:25, Eze 30:12, Gen 46:4, Heb 2:13, Isa 62:8, Jer 44:17, Jer 46:8, Job 35:4, Lev 26:21, Rev 3:16
#26225 [layer-1/group/evidence, this run] The future will of what is said to happen to or through another: the prophet shown greater abominations (Eze 8:13, Eze 8:15), what God will do to Job (Job 9:31), the guilty not cleared (Num 14:18), what will happen to the disciples (Mat 10:22, Mat 20:23, Luk 21:17), the boast in 2Co 1:14, creation set free (Rom 8:21), the manifestation in Joh 14:22 and justice given (Luk 18:8); the surface will marks the tense of the verb, not willing.
    nodes here: #1348841 #1348858 #1234907 #1044587 #1487403 #1410020 #1408114 #1433914 #1476330 #1448962 #1432426 #1410416 #1424557 #1434881 #1435924 #1482912 #1509412 #989952 #1011214 #1466446 #1159718 #1142420 #1142422 #1508282 #1503506 #1425478 #1080392 #1131347 #1413540 #1413549 #1439219 #1454556 #1266507 #1368393 #1440162 #1506974 #1019950 #1019952 #1456165 #1517462 #1479712 #1489409 #1416319 #1244738 #1244741 #1443655 #1506017 #1458734 #1429134 #1384168
    verses: 1Cor 4:5, 1Ki 22:6, 1Pe 4:5, 1Sa 10:4, 2Cor 11:15, 2Cor 1:14, 2Pe 1:10, 2Sa 14:17, Act 17:31, Dan 2:43, Deu 15:4, Exo 10:14, Exo 11:1, Eze 33:33, Eze 8:13, Eze 8:15, Gen 50:24, Heb 10:27, Heb 1:12, Jam 1:12, Job 1:11, Job 9:31, Joh 12:26, Joh 14:22, Joh 6:45, Joh 9:21, Luk 11:11, Luk 11:5, Luk 13:30, Luk 17:24, Luk 18:8, Luk 21:17, Luk 5:10, Mar 10:39, Mar 16:18, Mar 8:38, Mat 10:22, Mat 20:23, Mat 24:39, Mat 24:6, Mat 7:10, Mat 7:9, Num 14:18, Psa 37:18, Rev 22:5, Rom 8:13, Rom 8:21
#26226 [layer-1/group/evidence, this run] Will as the opening of a question about what someone will do: will he be angry (Jer 3:5), will the Christ do more signs (Joh 7:31), will he kill himself (Joh 8:22) and will he make pleas (Job 41:3); the surface will is the question's future form, with the particle of the question on the Hebrew and Greek codes.
    nodes here: #1316978 #1446336 #1447796 #1236715 #1436273 #1238677 #1488805 #1479169
    verses: 2Cor 3:8, Jer 3:5, Job 27:10, Job 41:3, Joh 7:31, Joh 8:22, Luk 13:23, Rom 9:20
#26227 [layer-1/group/evidence, this run] If you will before a future act of the one addressed: Jeremiah tells Zedekiah what follows if he will surrender (Jer 38:17), and Gideon asks if God will save Israel (Judg 6:36); the conditional rests on the hearer's act, so it sits near willing but the surface is a future form.
    nodes here: #1319331 #1101944 #1105656 #991437
    verses: Gen 43:4, Jer 38:17, Judg 11:30, Judg 6:36
#26243 [layer-1/group/evidence, this run] The will of the Lord as what pleases him and then prospers: in Isa 53:10 the Lord's pleasure is to crush his servant and the same will goes on to prosper in the servant's hand; a verb of pleasure and a noun of pleasure carry it, so the will is the Lord's own purpose bringing the outcome, not a wish of the servant.
    nodes here: #1298234 #1298249 #1129527 #1413684
    verses: 1Sa 2:25, Isa 53:10, Mat 11:26
#26244 [layer-1/group/evidence, this run] The will of the Father as what the Son seeks and does, set against a will of his own: in Joh 5:30 and Joh 6:38 the Son names the sender's will and sets aside his own, and in Joh 6:39 the sender's will is given as the task he carries out; the will of the sender is stated in contrast to a will of his own.
    nodes here: #1450446 #1450448 #1450558 #1450560 #1450566 #1454791
    verses: Joh 5:30, Joh 6:38, Joh 6:39, Joh 6:40
#26245 [layer-1/group/evidence, this run] Human will as a source that does not give birth to the children of God: in Joh 1:13 the will of the flesh and the will of man stand beside blood as origins from which they are not born, so the will names a human source of origin, set against God.
    nodes here: #1450278 #1450282
    verses: Joh 1:13
#26246 [layer-1/group/evidence, this run] The will of God as what is known, tested and done: a worshiper does it (Joh 9:31), the renewed mind discerns it (Rom 12:2), it is to be understood (Eph 5:17), a Christian lives for it (1Pe 4:2), David is to carry out the whole of it (Act 13:22), Paul is appointed to know it (Act 22:14), the Son has come to do it (Heb 10:7, Heb 10:9) and the hearers of Ezra are to do it (Ezr 10:11); the noun is God's will as an object of knowing and doing.
    nodes here: #1450837 #1477050 #1492765 #1508112 #1464189 #1464593 #1503030 #1503101 #1219414 #1263294 #1263935 #1264799 #1510702 #1495909 #1493049 #1413796 #1413808 #1425749 #1439642 #1439650 #1504002 #1497379 #1508482 #1478281 #1454816 #1508503
    verses: 1Jo 2:17, 1Pe 2:15, 1Pe 4:19, 1Pe 4:2, 1Th 4:3, Act 13:22, Act 22:14, Col 1:9, Eph 1:9, Eph 5:17, Ezr 10:11, Heb 10:36, Heb 10:7, Heb 10:9, Joh 7:17, Joh 9:31, Luk 12:47, Mar 3:35, Mat 12:50, Mat 6:10, Psa 103:21, Psa 143:10, Psa 40:8, Rom 12:2, Rom 2:18
#26247 [layer-1/group/evidence, this run] The will of God as the ground or measure of what happens among people: the friends of Paul stop pleading and let the Lord's will stand (Act 21:14), and the Macedonians give themselves to Paul under God's will (2Co 8:5); the will is named as what the event falls under.
    nodes here: #1464485 #1488114 #1478147 #1478166 #1478272 #1491097 #1516585 #1508494 #1508495 #1413824 #1221731
    verses: 1Pe 3:17, 2Cor 8:5, Act 21:14, Ezr 7:18, Gal 1:4, Mat 18:14, Rev 4:11, Rom 15:32, Rom 1:10, Rom 9:19
#26248 [layer-1/group/evidence, this run] A person's own wish not to do something: Paul reports that going to Corinth was not Apollos's will for the present (1Co 16:12), the will being the man's own preference, which Paul states without overriding it.
    nodes here: #1482795 #1454283 #1454813 #1425858
    verses: 1Cor 16:12, Joh 7:17, Joh 8:44, Mar 14:7
#26249 [layer-1/group/evidence, this run] Willingly as acting freely and without compulsion: the Israelites give the earrings freely (Judg 8:25), the creation was subjected unwillingly (Rom 8:20), elders are to shepherd freely and not under compulsion (1Pe 5:2) and those of a willing heart bring offerings (2Ch 29:31); the word marks the act as the person's own choice, carried by different codes on different words.
    nodes here: #1105104 #1476860 #1508123 #1205253 #1191731 #1193492 #1211445 #1193637 #1263225 #1193125 #1280594 #1113454 #1113558 #1024826
    verses: 1Ch 28:9, 1Ch 29:14, 1Ch 29:5, 1Ch 29:9, 1Pe 5:2, 2Ch 29:31, 2Ch 35:8, Exo 35:22, Judg 5:2, Judg 5:9, Judg 8:25, Pro 31:13, Psa 51:12, Rom 8:20
#26250 [layer-1/group/evidence, this run] A refusal stated with the will that does not stand: in Mat 21:29 the son answers that he will not, and later he changes his mind and goes; the will is voiced as a refusal and then reversed.
    nodes here: #1411495
    verses: Mat 21:29
#26259 [layer-1/group/evidence, this run] Willing as a chosen course accepted at a cost: in 1Th 3:1 the writers accept being left alone at Athens because the not-knowing could be borne no longer; the verb of delight carries a consent given under pressure.
    nodes here: #1497242
    verses: 1Th 3:1
#26260 [layer-1/group/evidence, this run] The will of the Lord as what a verdict waits for: in Lev 24:12 the man is held in custody until the Lord's will is made clear to them, and the English will rests on a unit of the Hebrew word for lip or word with the preposition upon, so the will is the Lord's own word.
    nodes here: #1034869 #1034872
    verses: Lev 24:12
#26261 [layer-1/group/evidence, this run] A will as a testament: in Heb 9:16 and Heb 9:17 the will is the document of one who has died, in force only after his death; the code is the covenant noun, so the English will is a legal instrument and not a wish or a faculty.
    nodes here: #1503881 #1503887
    verses: Heb 9:16, Heb 9:17
#26265 [layer-1/group/evidence, this run] The will as what God works in a person: in Phi 2:13 God works in the readers both the willing and the working, so the willing is named as something God effects and not only as the person's own.
    nodes here: #1494819
    verses: Phili 2:13
#26266 [layer-1/group/evidence, this run] The Greek willing as consent that is refused: the scribes are not willing to move the burdens (Mat 23:4), Jerusalem is not willing to be gathered (Mat 23:37, Luk 13:34) and the one not willing to work is not to eat (2Th 3:10); the verb of willing is placed in a negation, as the Hebrew willing is in the Old Testament verses.
    nodes here: #1413981 #1414010 #1439738 #1498254
    verses: 2Th 3:10, Luk 13:34, Mat 23:37, Mat 23:4
#26267 [layer-1/group/evidence, this run] Willing to receive John: in Mat 11:14 the hearers are asked whether they are willing to accept that John is Elijah, and in Joh 5:35 they were willing to rejoice in his light for a time; the willing is directed at receiving a witness.
    nodes here: #1413856 #1454849
    verses: Joh 5:35, Mat 11:14
#26268 [layer-1/group/evidence, this run] Willing as the readiness of the spirit set against the weakness of the flesh: in Mat 26:41 and Mar 14:38 the adjective is said of the spirit after the warning to watch and pray; it is a state of readiness and not an act of consent.
    nodes here: #1415875 #1427198
    verses: Mar 14:38, Mat 26:41
#26229 [layer-1/enrichment/evidence, this run] G2307, head will/desire, is the noun and bears the sense; each greeting uses the same code in the genitive, so the code links the sense to its usage in the opening of the letters.
    nodes here: #1480422 #1486324 #1491981 #1495303 #1499995; traces #26214
    verses: 1Cor 1:1, 2Cor 1:1, 2Ti 1:1, Col 1:1, Eph 1:1
#26230 [layer-1/enrichment/evidence, this run] G2307, head will/desire, bears the sense in each verse; the head names willing in general, and whose will it is (God, the Father, the devil in 2Ti 2:26) comes from the verse, not the code.
    nodes here: #1492526 #1495647 #1496822 #1502121 #1406098 #1408442 #1447157 #1500214; traces #26215
    verses: 1Th 5:18, 2Ti 2:26, Col 4:12, Eph 6:6, Heb 13:21, Joh 4:34, Mat 21:31, Mat 7:21
#26231 [layer-1/enrichment/evidence, this run] G2307, head will/desire, bears the noun in Eph 1:5, Heb 10:10, 1Jo 5:14 and 2Pe 1:21; the head gives the will and the verses give it as source or measure.
    nodes here: #1492033 #1502084 #1510336 #1509287 #1503641 #1492987; traces #26216
    verses: 1Jo 5:14, 2Pe 1:21, Eph 1:11, Eph 1:5, Heb 10:10, Heb 2:4
#26232 [layer-1/enrichment/evidence, this run] G2309, head to will/desire, carries the verb of Mat 26:39 and Mar 14:36, G2307, head will/desire, the noun of Luk 22:42 and Mat 26:42, and G1014, head to plan, the if you are willing of Luk 22:42; the two codes of one prayer differ in part of speech, and the plan head is weaker than the will heads for a prayer of yielding.
    nodes here: #1409244 #1422833 #1433064 #1433073 #1409284; traces #26217
    verses: Luk 22:42, Mar 14:36, Mat 26:39, Mat 26:42
#26233 [layer-1/enrichment/evidence, this run] G2309, head to will/desire, bears the sense in both the request and the answer; the same code on both sides links the leper's question to Jesus's reply.
    nodes here: #1406112 #1406123 #1420738 #1420749 #1434890 #1439672; traces #26218
    verses: Luk 5:12, Luk 5:13, Mar 1:40, Mar 1:41, Mat 8:2, Mat 8:3
#26234 [layer-1/enrichment/evidence, this run] G2309, head to will/desire, bears both verses; in Joh 21:22 it is the subjunctive of the speaker's wish and in Jas 4:15 the Lord's willing, and the head does not show the condition, which the if of each verse gives.
    nodes here: #1449933 #1506334 #1451517 #1462801 #1482004; traces #26219
    verses: 1Cor 4:19, Act 18:21, Jam 4:15, Joh 21:22, Joh 21:23
#26235 [layer-1/enrichment/evidence, this run] H0014, head be willing, bears the sense in each verse; the head is positive while the verses place it in a negation or a question, so the refusal comes from the clause and not from the code.
    nodes here: #1348483 #1066940 #1188224 #1236978 #980801 #1155996 #1173361 #1030583 #1030584 #1073976 #1204629 #1364631 #1364638 #1000362 #1000363 #1149406; traces #26220
    verses: 1Ch 19:19, 1Ki 22:49, 2Ch 21:7, 2Ki 8:19, 2Sa 6:10, Deu 25:7, Deu 29:20, Eze 20:8, Eze 3:7, Gen 24:5, Gen 24:8, Job 39:9, Lev 26:21
#26236 [layer-1/enrichment/evidence, this run] In Gen 23:8 the unit is H5315L, head soul: appetite, with H0854, head with, so willing is the soul with the hearers and the head only partly bears the sense; in Act 26:5 G2309, head to will/desire, bears the sense.
    nodes here: #977760 #977761 #1461869 #1116288 #1311923; traces #26221
    verses: Act 26:5, Gen 23:8, Isa 1:19, Rut 3:13
#26237 [layer-1/enrichment/evidence, this run] H7522, head acceptance, bears wills in Dan 11:36, Dan 11:3 and Dan 11:16, H3820A, head heart, gives of my own will in Num 24:13 where the will is the heart, G1014, head to plan, gives the will of the pilot in Jas 3:4 and the wills of 1Co 12:11 and Jas 1:18, H2654A, head to delight in, gives wherever he will in Pro 21:1, H6213A, head to make: do, gives work his will in Dan 11:28, and G2309, head to will/desire, bears the verb in Luk 4:6 and Rom 9:18; the codes differ by language and part of speech and share the sense of self-directed choice.
    nodes here: #1375793 #1048145 #1506422 #1434760 #1477452 #1477456 #1380047 #1483396 #1506885 #1380709 #1380715 #1380717 #1280564 #1454840 #1341001; traces #26222
    verses: 1Cor 12:11, Dan 11:16, Dan 11:28, Dan 11:3, Dan 11:36, Jam 1:18, Jam 3:4, Jer 16:12, Joh 5:21, Luk 4:6, Num 24:13, Pro 21:1, Rom 9:18
#26238 [layer-1/enrichment/evidence, this run] H5315L, head soul: appetite, bears the will of the enemy in both psalms; the head names the appetite of the soul, so the will is the desire of the enemy as a seat of appetite and not a decision.
    nodes here: #1249110 #1250046 #1439283; traces #26223
    verses: Luk 23:25, Psa 27:12, Psa 41:2
#26239 [layer-1/enrichment/evidence, this run] The codes here, such as H6213A (to make: do), H5414I (to give: make), H5927G (to ascend: rise), H3254G (to add: again) and G3333 (to summon), are the verb of the act, so the will is the sign of the future on the verb and the head does not bear willing; the lexicon gives these a different sense.
    nodes here: #1318596 #1318597 #1137172 #1353224 #1173256 #1324345 #1297339 #1030588 #1465387 #1483746 #1504898 #1002007 #1245376 #1519254; traces #26224
    verses: 1Cor 16:3, 2Ki 7:12, 2Sa 9:7, Act 24:25, Eze 30:12, Gen 46:4, Heb 2:13, Isa 62:8, Jer 44:17, Jer 46:8, Job 35:4, Lev 26:21, Rev 3:16
#26240 [layer-1/enrichment/evidence, this run] The heads, including to be (G1510, H1961, G1096), to ensue (G3195), then (H0227A), once/when (G4218), visit/inspect (H6485I), drive out (H1644G), which (G3739), to bless (H1288), to ask (H7592), it/s/he (G0846), behold (H2009), after (H0310A), like (H3644G), to have/be (G2192) and not (H3808), are not will heads; the surface will is the sign of the future on the verb and the senses of the codes are those of their own words, so the lexicon does not bear a sense of willing here.
    nodes here: #1348841 #1348858 #1234907 #1044587 #1487403 #1410020 #1408114 #1433914 #1476330 #1448962 #1432426 #1410416 #1424557 #1434881 #1435924 #1482912 #1509412 #989952 #1011214 #1466446 #1159718 #1142420 #1142422 #1508282 #1503506 #1425478 #1080392 #1131347 #1413540 #1413549 #1439219 #1454556 #1266507 #1368393 #1440162 #1506974 #1019950 #1019952 #1456165 #1517462 #1479712 #1489409 #1416319 #1244738 #1244741 #1443655 #1506017 #1458734 #1429134 #1384168; traces #26225
    verses: 1Cor 4:5, 1Ki 22:6, 1Pe 4:5, 1Sa 10:4, 2Cor 11:15, 2Cor 1:14, 2Pe 1:10, 2Sa 14:17, Act 17:31, Dan 2:43, Deu 15:4, Exo 10:14, Exo 11:1, Eze 33:33, Eze 8:13, Eze 8:15, Gen 50:24, Heb 10:27, Heb 1:12, Jam 1:12, Job 1:11, Job 9:31, Joh 12:26, Joh 14:22, Joh 6:45, Joh 9:21, Luk 11:11, Luk 11:5, Luk 13:30, Luk 17:24, Luk 18:8, Luk 21:17, Luk 5:10, Mar 10:39, Mar 16:18, Mar 8:38, Mat 10:22, Mat 20:23, Mat 24:39, Mat 24:6, Mat 7:10, Mat 7:9, Num 14:18, Psa 37:18, Rev 22:5, Rom 8:13, Rom 8:21
#26241 [layer-1/enrichment/evidence, this run] H0518I, head if: surely yes, and G3385, head surely not, are the particles of the question; the heads name a particle, and the will in the surface is the future of the question's verb, not a verb of willing.
    nodes here: #1316978 #1446336 #1447796 #1236715 #1436273 #1238677 #1488805 #1479169; traces #26226
    verses: 2Cor 3:8, Jer 3:5, Job 27:10, Job 41:3, Joh 7:31, Joh 8:22, Luk 13:23, Rom 9:20
#26242 [layer-1/enrichment/evidence, this run] H3318P, head surrender/failed(heart), bears the surrender of Jer 38:17, and H3426, head there, is the particle of if in Judg 6:36; the will in the surface is the sign of the future, so neither head bears willing.
    nodes here: #1319331 #1101944 #1105656 #991437; traces #26227
    verses: Gen 43:4, Jer 38:17, Judg 11:30, Judg 6:36
#26251 [layer-1/enrichment/evidence, this run] H2654A, head to delight in, and H2656, head pleasure, bear the will of Isa 53:10 and 1Sa 2:25 as the Lord's pleasure, a sense nearer delight than a decision; the English will renders both codes; in Mat 11:26 G1715, head before, carries the surface will for the Father's gracious will, so the sense there rests on the verse.
    nodes here: #1298234 #1298249 #1129527 #1413684; traces #26243
    verses: 1Sa 2:25, Isa 53:10, Mat 11:26
#26252 [layer-1/enrichment/evidence, this run] G2307, head will/desire, bears the noun in Joh 5:30, Joh 6:38 and Joh 6:39; the head names the will, and whose it is (the sender's or the Son's own) comes from the verse.
    nodes here: #1450446 #1450448 #1450558 #1450560 #1450566 #1454791; traces #26244
    verses: Joh 5:30, Joh 6:38, Joh 6:39, Joh 6:40
#26253 [layer-1/enrichment/evidence, this run] G2307, head will/desire, bears the noun in Joh 1:13; the head gives the will and the verse gives it as the flesh's and man's.
    nodes here: #1450278 #1450282; traces #26245
    verses: Joh 1:13
#26254 [layer-1/enrichment/evidence, this run] G2307, head will/desire, bears the noun in eight verses, and in Ezr 10:11 H7522, head acceptance, renders the same do his will; the Hebrew head names acceptance more than willing, so the sense in Ezr 10:11 rests on the verse.
    nodes here: #1450837 #1477050 #1492765 #1508112 #1464189 #1464593 #1503030 #1503101 #1219414 #1263294 #1263935 #1264799 #1510702 #1495909 #1493049 #1413796 #1413808 #1425749 #1439642 #1439650 #1504002 #1497379 #1508482 #1478281 #1454816 #1508503; traces #26246
    verses: 1Jo 2:17, 1Pe 2:15, 1Pe 4:19, 1Pe 4:2, 1Th 4:3, Act 13:22, Act 22:14, Col 1:9, Eph 1:9, Eph 5:17, Ezr 10:11, Heb 10:36, Heb 10:7, Heb 10:9, Joh 7:17, Joh 9:31, Luk 12:47, Mar 3:35, Mat 12:50, Mat 6:10, Psa 103:21, Psa 143:10, Psa 40:8, Rom 12:2, Rom 2:18
#26255 [layer-1/enrichment/evidence, this run] G2307, head will/desire, bears the noun in Act 21:14, 2Co 8:5, Rom 15:32, Rom 1:10, Gal 1:4, Rev 4:11, 1Pe 3:17 and Mat 18:14, G2309, head to will/desire, the verb beside it in 1Pe 3:17, G1013, head plan, the will of Rom 9:19, and H7470, head pleasure, the will of Ezr 7:18; the head names willing, planning or pleasure and the ground of events is read from the verse.
    nodes here: #1464485 #1488114 #1478147 #1478166 #1478272 #1491097 #1516585 #1508494 #1508495 #1413824 #1221731; traces #26247
    verses: 1Pe 3:17, 2Cor 8:5, Act 21:14, Ezr 7:18, Gal 1:4, Mat 18:14, Rev 4:11, Rom 15:32, Rom 1:10, Rom 9:19
#26256 [layer-1/enrichment/evidence, this run] G2307, head will/desire, bears the noun in 1Co 16:12 and G2309, head to will/desire, the verb of Joh 8:44 and Joh 7:17; in Mar 14:7 G2192, head to have/be, carries the surface will for whenever you want; the head names the will, and the wish to refuse or to do is read from the clause.
    nodes here: #1482795 #1454283 #1454813 #1425858; traces #26248
    verses: 1Cor 16:12, Joh 7:17, Joh 8:44, Mar 14:7
#26257 [layer-1/enrichment/evidence, this run] G1635 and G1596, head voluntarily, bear the sense in Rom 8:20 and 1Pe 5:2; H5081G, head willing, the willing heart of 2Ch 29:31 and the willing spirit of Psa 51:12; H5068, head be willing, and H5071, head freewill offering, the willing offering of the chronicler; H2655, head delighting, and H2656, head pleasure, the willing mind and hands; H5414G, head give/deliver/send/produce, is a verb of giving, so willingly in Judg 8:25 is the English rendering and not the head's sense.
    nodes here: #1105104 #1476860 #1508123 #1205253 #1191731 #1193492 #1211445 #1193637 #1263225 #1193125 #1280594 #1113454 #1113558 #1024826; traces #26249
    verses: 1Ch 28:9, 1Ch 29:14, 1Ch 29:5, 1Ch 29:9, 1Pe 5:2, 2Ch 29:31, 2Ch 35:8, Exo 35:22, Judg 5:2, Judg 5:9, Judg 8:25, Pro 31:13, Psa 51:12, Rom 8:20
#26258 [layer-1/enrichment/evidence, this run] G2309, head to will/desire, bears the verb in Mat 21:29; the head names willing and the refusal is read from the negation.
    nodes here: #1411495; traces #26250
    verses: Mat 21:29
#26262 [layer-1/enrichment/evidence, this run] G2106, head to delight, is a verb of pleasure; in 1Th 3:1 the pleasure is a consent given at a cost, so the head bears the sense only in part and the cost is read from the clause.
    nodes here: #1497242; traces #26259
    verses: 1Th 3:1
#26263 [layer-1/enrichment/evidence, this run] H6310I, head word/command, with H5921A, head upon, is the unit that the English renders will; the head names the command, so the will of the Lord is his word and not a faculty of willing.
    nodes here: #1034869 #1034872; traces #26260
    verses: Lev 24:12
#26264 [layer-1/enrichment/evidence, this run] G1242, head covenant, bears the noun in Heb 9:16 and Heb 9:17; the head names a covenant and the context of death gives the sense of a testament, so the English will translates a different sense of the code.
    nodes here: #1503881 #1503887; traces #26261
    verses: Heb 9:16, Heb 9:17
#26269 [layer-1/enrichment/evidence, this run] G2309, head to will/desire, bears the infinitive of Phi 2:13; the head names the willing and the verse gives God as the one who works it.
    nodes here: #1494819; traces #26265
    verses: Phili 2:13
#26270 [layer-1/enrichment/evidence, this run] G2309, head to will/desire, bears the verb in each verse; the head is positive and the refusal comes from the negation and the clause.
    nodes here: #1413981 #1414010 #1439738 #1498254; traces #26266
    verses: 2Th 3:10, Luk 13:34, Mat 23:37, Mat 23:4
#26271 [layer-1/enrichment/evidence, this run] G2309, head to will/desire, bears the verb in Mat 11:14 and Joh 5:35; the head names willing, and its direction toward a witness is read from the verse.
    nodes here: #1413856 #1454849; traces #26267
    verses: Joh 5:35, Mat 11:14
#26272 [layer-1/enrichment/evidence, this run] G4289, head eager, bears the adjective of Mat 26:41 and Mar 14:38; the head names eagerness, a readiness, so willing here is a different word from the verb of willing and the codes differ.
    nodes here: #1415875 #1427198; traces #26268
    verses: Mar 14:38, Mat 26:41
#13756 [prior-capture/statement/evidence, this run] God's own seat in resolve and purpose, none of it hardened: he "said in his heart, 'I will never again curse the ground'" (Gen 8:21); "what is in my heart" (1Sa 2:35); "a man after his own heart" (1Sa 13:14; Act 13:22); "my eyes and my heart will be there" (1Ki 9:3; 2Ch 7:16); 2Ki 10:30; 1Ch 17:19; Psa 33:11; "the day of vengeance was in my heart" (Isa 63:4); "the intents of his heart" (Jer 23:20; 30:24); "with all my heart and all my soul" (Jer 32:41); Job 7:17; 10:13; 34:14.
    nodes here: #1464184 #1464189; 18 elsewhere
    verses: Act 13:22
#13870 [prior-capture/statement/evidence, this run] Deu 29:20 (A God angry with his people as a whole): not willing to forgive; anger and jealousy smoke.
    nodes here: #1066940 #1066941 #1066946 #1066948 #1066950 #1066950 #1066950 #1066950
    verses: Deu 29:20
#13871 [prior-capture/statement/evidence, this run] Eze 20:8 (2F God's wrath held back, not stirred, not poured): not willing to listen; wrath said, and held back.
    nodes here: #1348483 #1348484 #1348504
    verses: Eze 20:8
#16021 [prior-capture/statement/evidence, this run] God's Spirit as the true source: "the Spirit of God rushed upon him, and he prophesied" (1Sa 10:10; 19:20, 23); "as soon as the Spirit rested on them, they prophesied" (Num 11:25–26); "that the Lord would put his Spirit on them!" (Num 11:29); Revisit 2026-09-28 (context Num 11:24–29, Batch F §9.5): they prophesied "but they did not continue" (25). Joshua: "stop them" (28). Moses: "Are you jealous for my sake?" (29). The resting Spirit is resisted and then defended, and it is recognised by others.; "I will pour out my Spirit on all flesh; your sons and your daughters shall prophesy" (Joe 2:28; Act 2:17–18); "carried along by the Holy Spirit" — "not by the will of man" (2Pe 1:21)
    nodes here: #1509287 #1509296 #1509297 #1509297; 27 elsewhere
    verses: 2Pe 1:21
#16154 [prior-capture/statement/evidence, this run] 13.1 Spirit and the laying on of hands: "Take Joshua … a man in whom is the Spirit, and lay your hand on him" (Num 27:18) [U]; "Joshua … was full of the spirit of wisdom, for Moses had laid his hands on him. So the people of Israel obeyed him" (Deu 34:9) [X]; [Claude reading] The sequence across two books: Joshua already has "the Spirit" (Num 27:18).; The hands are laid on him.; He is "full of the spirit of wisdom" (Deu 34:9).; The people obey.; As in Num 11 and 2Ki 2 (Batch F §9.5), the spirit's presence is confirmed by others' response — here, obedience.; "men spoke from God as they were carried along by the Holy Spirit" (2Pe 1:21) [D1]; "uphold me with a willing spirit" (Psa 51:12) — Batch F §5; "Pour out your heart like water before the presence of the Lord! Lift your hands to him for the lives of your children, who faint for hunger" (Lam 2:19)
    nodes here: #1509296 #1509297 #1263223 #1263225 #1263226 #1263226; 15 elsewhere
    verses: Psa 51:12
#17019 [prior-capture/statement/evidence, this run] Good Spirit [D1]: "You gave your good Spirit to instruct them" (Neh 9:20); "Teach me to do your will … Let your good Spirit lead me" (Psa 143:10).
    nodes here: #1263294 #1263299 #1263301; 3 elsewhere
    verses: Psa 143:10
#17141 [prior-capture/statement/evidence, this run] Revisit 2026-09-28: Read in context, Psa 51:17 ends a sequence of four spirits: right (v10), Holy (v11), willing (v12), broken (v17).; Isa 57:15 continues: "I will not contend forever … for the spirit would grow faint before me" (57:16).; See Batch F §5 for the full crushing vocabulary by agent.
    nodes here: #1263225; 8 elsewhere
    verses: Psa 51:12
#17237 [prior-capture/statement/evidence, this run] e. Willing, deciding, purposing, being moved: *Deciding:*; "Daniel resolved" (Dan 1:8); "Joash decided" (2Ch 24:4); "has determined this in his heart" (1Co 7:37); "Each one must give as he has decided in his heart" (2Co 9:7); "of my own will / accord" (Num 24:13; 16:28, lēv); "It is in my heart to make a covenant" (2Ch 29:10); "I had it in my heart to build a house" (1Ch 22:7; 28:2; 1Ki 8:17–18); *Being moved to give:* "everyone whose heart stirred him … and everyone whose spirit moved him" (Exo 35:21); also Exo 25:2; 35:5, 22, 26, 29; 36:2; 2Ki 12:4 ("the money that a man's heart prompts him to bring").; *Intention as depth:* "The purpose in a man's heart is like deep water, but a man of understanding will draw it out" (Pro 20:5); "the inward mind and heart of a man are deep" (Psa 64:6).
    nodes here: #1048145 #1024827; 23 elsewhere
    verses: Num 24:13
#17270 [prior-capture/statement/evidence, this run] 3.1 Parallel and interchangeable (poetic pairing): *Heart // spirit:*; "Create in me a clean heart … renew a right spirit within me" (Psa 51:10); "a broken spirit; a broken and contrite heart" (Psa 51:17); "brokenhearted … crushed in spirit" (Psa 34:18); "revive the spirit of the lowly … the heart of the contrite" (Isa 57:15); "my spirit faints within me; my heart within me is appalled" (Psa 143:4); "Every heart will melt … every spirit will faint" (Eze 21:7); "heart was not steadfast … spirit was not faithful" (Psa 78:8); "meditate in my heart … my spirit made a diligent search" (Psa 77:6); "whose heart stirred him … whose spirit moved him" (Exo 35:21); "gladness of heart … pain of heart … breaking of spirit" (Isa 65:14); Aramaic: "his heart was lifted up and his spirit was hardened" (Dan 5:20); *Soul // spirit:*; "My soul yearns for you in the night; my spirit within me earnestly seeks you" (Isa 26:9); "the anguish of my spirit … the bitterness of my soul" (Job 7:11); Hannah: "troubled in spirit … pouring out my soul" (1Sa 1:15); "My soul magnifies the Lord, and my spirit rejoices in God my Savior" (Luk 1:46–47); *Heart // soul:*; "wisdom will come into your heart, and knowledge will be pleasant to your soul" (Pro 2:10); "take counsel in my soul and have sorrow in my heart" (Psa 13:2); "he who weighs the heart … he who keeps watch over your soul" (Pro 24:12); English-only parallels, not supported by the tags [verify]: "When the cares of my heart are many, your consolations cheer my soul" (Psa 94:19). Only *nephesh* is tagged; the ESV "heart" there is not an M47 word.; "When my soul was embittered, when I was pricked in heart" (Psa 73:21). The tag is H3824 on "soul". [lexical] The Hebrew is probably *lēvāv* // kidneys, with the ESV swapping them.; *Heart // mind:* "a whole heart … a willing mind" (1Ch 28:9, where "mind" = nephesh); "whole heart … single mind" (1Ch 12:38); Heb 8:10 vs 10:16 (heart and mind swap places).; *Cross-rendering in the ESV:*; nephesh → "heart" (Exo 23:9; Jer 15:1; Pro 19:18; 29:17; Lev 26:16; 1Sa 2:33; 2Sa 3:21; 1Sa 23:20; Psa 35:25); nephesh → "spirit" (Lam 1:16); nephesh → "mind" (1Sa 2:35; 1Ch 28:9); psychē → "heart / heartily / fainthearted" (Eph 6:6; Col 3:23; Heb 12:3) and → "minds" (Act 14:2; 15:24); rûaḥ → "mind" (1Ch 28:12; Eze 11:5; 20:32)
    nodes here: #1193121 #1193122 #1193125 #1193126 #1492529 #1193121; 127 elsewhere
    verses: 1Ch 28:9
#17281 [prior-capture/statement/evidence, this run] 3.10 God, animals and things — the vocabulary is not limited to humans ◆ fringe: *God has a heart:* grieved (Gen 6:6); speaks in it (Gen 8:21); "a man after my own heart" (1Sa 13:14; Act 13:22); "My heart recoils within me; my compassion grows warm and tender" (Hos 11:8); "he does not afflict from his heart" (Lam 3:33); "my eyes and my heart will be there" (1Ki 9:3); "the intents of his heart" (Jer 23:20); "with all my heart and all my soul" (Jer 32:41).; *God has a soul:* "my soul hates" (Isa 1:14); "my soul delights" (Isa 42:1; Mat 12:18); "my soul shall not abhor you" (Lev 26:11); "Does your soul loathe Zion?" (Jer 14:19); "my soul has no pleasure in him" (Heb 10:38); "The Lord God has sworn by himself [nephesh]" (Amo 6:8; Jer 51:14); "shall I not avenge myself [nephesh]" (Jer 5:9, 29; 9:9).; *God's spirit and breath:* "the breath of his mouth" (Psa 33:6); "the breath of his lips" (Isa 11:4); "God is spirit" (Joh 4:24).; *Animals:*; "living creatures" (nephesh, Gen 1); "They all have the same breath" (Ecc 3:19); "the spirit of the beast" (Ecc 3:21); a beast's mind given to a man (Dan 4:16); "the spirit of the living creatures was in the wheels" (Eze 1:20–21; 10:17); "all flesh" includes animals (Gen 6–9); *Places and things:* heart of the sea, earth and heaven (§2.1a); Sheol's appetite (Isa 5:14); idols with no breath (§2.3e).
    nodes here: #1464184 #1464189; 45 elsewhere
    verses: Act 13:22
#17422 [prior-capture/statement/evidence, this run] Is inherited: *"your will is to do your father's desires"* (Joh 8:44)
    nodes here: #1454283 #1454286
    verses: Joh 8:44
#17513 [prior-capture/statement/evidence, this run] Reading: God's not delighting in sacrifice (40:6) and the speaker's delight to do God's will (40:8) use the same root, with God first and the man second. The delight is in doing, and the law is "within my heart".
    nodes here: #1263932 #1263935 #1263938 #1263944 #1263938 #1263938
    verses: Psa 40:8
#17653 [prior-capture/statement/evidence, this run] willing at a cost | 1Th 3:1 | willing to be alone because the not-knowing could not be borne
    nodes here: #1497242
    verses: 1Th 3:1
#17668 [prior-capture/statement/evidence, this run] Hebrews 10:5–10. Psalm 40 is read as the words of Christ: "a body have you prepared for me", "by that will we have been sanctified". It sits after *Not the offering itself*.
    nodes here: #1503030 #1503101 #1502084 #1502086 #1502089 #1502089; 1 elsewhere
    verses: Heb 10:10, Heb 10:7, Heb 10:9
#18306 [prior-capture/face/evidence, this run] Face: L31. Bound by law while living; Hits / verses: 6 / 6; What differs: Marriage law; a will; Example verses: Rom 7:1–3; 1Cor 7:39; Heb 9:17
    nodes here: #1503887; 4 elsewhere
    verses: Heb 9:17
#19217 [prior-capture/statement/evidence, this run] Psa 51:9 → 51:10 "Create in me a clean heart, O God, and renew a right spirit within me". New in v3: when God is asked to hide his face *from the sin*, the next request places the remedy in the heart and spirit. The seat is where the cleansing is to happen. The requests go on: "Cast me not away from your presence, and take not your Holy Spirit from me" (51:11), then "uphold me with a willing spirit" (51:12). The face hidden from the sin (51:9) is set against the presence not withdrawn from the person (51:11). Between them stand two spirits: God's, which is not to be taken away, and the human's, which is to be renewed and made willing.; New in v3: Psa 102:2 ("Do not hide your face from me in the day of my distress") → 102:4 "My heart is struck down like grass and has withered; I forget to eat my bread". The distress of 102:2 is a withered heart, and it reaches the body: the sufferer forgets to eat. It is the same movement as Psa 44:25 ("our belly clings to the ground").; New in v3: Psa 27:9 ← 27:8 "You have said, 'Seek my face.' My heart says to you, 'Your face, Lord, do I seek.'" The heart seeks the face one verse before it asks that the face not be hidden. The petition "Hide not your face" (27:9) is the voice of a heart already turned toward the face. What hiddenness would cut off is the heart's own seeking.; New in v3: Psa 69:17 → 69:20 "Reproaches have broken my heart, so that I am in despair. I looked for pity, but there was none". The "distress" of 69:17 is named three verses later as a broken heart that finds no comforter. The hidden face of 69:17 and the absent human pity of 69:20 are the same lack, felt from God and from people. In between, the petition names the soul: "Draw near to my soul, redeem me" (69:18). The opposite of the hidden face is God drawing near to the soul.; New in v3, the resolution in the heart: Psa 22:24 ("he has not hidden his face from him, but has heard") → 22:26 "The afflicted shall eat and be satisfied; those who seek him shall praise the Lord! May your hearts live forever!" When the face is not hidden, the outcome lands in hearts that live. It is the reverse of the withered heart that forgets to eat (Psa 102:4): here the afflicted eat, and the hearts live.
    nodes here: #1263223 #1263225 #1263226 #1263226; 12 elsewhere
    verses: Psa 51:12
#20116 [prior-capture/statement/evidence, this run] G1013 | *boulēma* | plan | plan (Act 27:43), will (Rom 9:19)
    nodes here: #1478166; 1 elsewhere
    verses: Rom 9:19
#20211 [prior-capture/statement/evidence, this run] The heart and spirit are named with planning (Pro 16:9, Psa 140:2) and with willing: hardened, stubborn or lifted up (Exo 10:27, Deu 2:30, Eze 3:7, Psa 81:12, Deu 29:19, Dan 5:20), or willing (Exo 35:21 to 35:22, 2Ch 29:31, Psa 51:12).
    nodes here: #1364631 #1364651 #1364653 #1024826 #1024827 #1205253 #1205254 #1263225 #1263226; 19 elsewhere
    verses: 2Ch 29:31, Exo 35:22, Eze 3:7, Psa 51:12
#20329 [prior-capture/statement/evidence, this run] Psa 51:12: Ch 6 takes "a willing spirit" as the human spirit; the verse does not say whose.
    nodes here: #1263225 #1263226
    verses: Psa 51:12
#22967 [layer-2/pairing/evidence, this run] In Act 24:25 will (G3333, summon) stands seventeen words after reasoned, in Felix's reply: the reasoning ends with Felix sending Paul away and promising to call him later; the words are not joined.
    nodes here: #1465369 #1465387; traces #22861
    verses: Act 24:25
#23405 [layer-2/pairing/evidence, this run] Qualifiers give the moral quality of the thoughts: evil in Gen 6:5, Psa 56:5, Psa 64:5, Isa 59:7, Eze 38:10, Mat 9:4, Mat 15:19 and Mar 7:21; righteous against wicked in Pro 12:5 and Pro 15:26, upright in Pro 21:29, prudent in Pro 14:15, proud in Luk 1:51, futile in 1Cor 3:20, at ease in Job 12:5; in Phili 4:8 what is true, honorable, just and pure is what to think on, and in Heb 4:12 the word discerns the thoughts.
    nodes here: #1193138 #1193121 #1193125 #1193150 #1142414 #1142427 #1142437 #1142439; 55 elsewhere; traces #22905 #22907 #22910 #22911
    verses: 1Ch 28:9
#23453 [layer-2/pairing/evidence, this run] In 1Sa 18:25 Saul says the king desires only a bride-price of foreskins, while he thinks to make David fall by the Philistines: the stated desire covers the thought. In 1Ch 28:9 Solomon is to serve with a willing mind, for the Lord understands every plan and thought. In 2Sa 14:17 and 2Ki 7:12 will is the future of the quoted thought.
    nodes here: #1142414 #1173279 #1193138 #1142420 #1142422 #1173256 #1193125; 2 elsewhere; traces #22905 #22906 #22910
    verses: 1Ch 28:9, 2Ki 7:12, 2Sa 14:17
#23750 [layer-2/pairing/evidence, this run] In 2Cor 1:14 will (desire) stands three words after boast as the future of the verb to be, you will be our boast: a word of the desire collection that here gives only tense, a pairing of form.
    nodes here: #1487399 #1487403; traces #23684
    verses: 2Cor 1:14
#24462 [layer-2/pairing/evidence, this run] In Rom 9:18 wills (G2309) stands twice, two places before and two after hardens, closing each half of the balanced sentence: the mercy and the hardening are each tied to whomever he wills. The WordNet control pairs hardened with soft as antonyms; no word of softness stands in the verse.
    nodes here: #1477454 #1477452 #1477456; traces #24415
    verses: Rom 9:18
#24562 [layer-2/pairing/evidence, this run] In Mat 26:41 and Mar 14:38 the negation sits in the conjunction hina me (G3363, that not) and reaches enter; the adjectives willing and weak that follow are predicates of spirit and flesh in the next clause and do not qualify temptation.
    nodes here: #1415872 #1427195 #1415875 #1415878 #1427198 #1427201; traces #24551
    verses: Mar 14:38, Mat 26:41
#24593 [layer-2/pairing/evidence, this run] In Mat 26:41 and Mar 14:38 willing (prothumos), three words after temptation, is predicated of the spirit in the clause that follows the warning, set against the weak flesh by but; it does not qualify temptation.
    nodes here: #1415872 #1427195 #1415875 #1427198; traces #24551
    verses: Mar 14:38, Mat 26:41
#26060 [layer-2/pairing/evidence, this run] The passions are the thing to leave: flee (G5343) them and pursue righteousness instead (2Ti 2:22), abstain (G0568I) from them (1Pe 2:11), no longer live for them but for the will (G2307) of God (1Pe 4:2), not be conformed (G4964) to them (1Pe 1:14), and renounce them while living self-controlled (Tit 2:12).
    nodes here: #1508110 #1508108 #1508112; 11 elsewhere
    verses: 1Pe 4:2
#26228 [layer-1/data-error/evidence, this run] The surface will stands on a code that is not a verb of willing or the future: conjunctions and particles such as G2532 (and), G3361 (not), G3303 (on the other hand), G4459 (how?!), G1437 (if), H2009 (behold), H3808 (not), H0227A (then), H3588A (for), H4994 (please) and H3426 (there), a pronoun G0846 (it/s/he), a relative G3739 (which), a preposition G1715 (before), the verb G2192 (to have/be) and H0310A (after) with H3644G (like), in verses from Job 9:31 to Rev 22:5; the English will belongs to the verb of the clause and the other code received it in the alignment; each is still read in its sense.
    nodes here: #1433914 #1476330 #1408114 #1234907 #1318597 #1173256 #1101944 #1424557 #1435924 #1482912 #1142420 #1509412 #1508282 #1425478 #1413540 #1413549 #1439219 #1454556 #1413684 #1425858 #1488805 #1483746 #1368393 #1440162 #1019950 #1019952 #1479169 #1517462 #1244738 #1443655 #1458734 #1429134
    verses: 1Cor 16:3, 1Cor 4:5, 1Pe 4:5, 2Cor 3:8, 2Ki 7:12, 2Pe 1:10, 2Sa 14:17, Exo 10:14, Eze 33:33, Jer 44:17, Job 1:11, Job 9:31, Joh 12:26, Joh 9:21, Judg 6:36, Luk 11:11, Luk 11:5, Luk 13:30, Luk 17:24, Luk 21:17, Mar 10:39, Mar 14:7, Mar 16:18, Mar 8:38, Mat 11:26, Mat 20:23, Mat 7:10, Mat 7:9, Rev 22:5, Rom 8:21, Rom 9:20
#26273 [layer-2/pairing/evidence, this run] A negator (H3808) stands one place before the Hebrew willing in Eze 20:8 and Deu 29:20, and the negation reaches the willing itself, so the consent is what is denied; the subject is the people in Eze 20:8 and the Lord in Deu 29:20.
    nodes here: #1348479 #1348483 #1066939 #1066940
    verses: Deu 29:20, Eze 20:8
#26274 [layer-2/pairing/evidence, this run] In the openings of 1Co 1:1, 2Co 1:1, Eph 1:1, Col 1:1 and 2Ti 1:1 God (G2316) stands one place after the will, in the genitive, and Christ Jesus stands before the will in four of the five; the will is attached to God and the apostle is set under it.
    nodes here: #1480422 #1480423 #1486324 #1486325 #1491981 #1491982 #1495303 #1495304 #1499995 #1499996
    verses: 1Cor 1:1, 2Cor 1:1, 2Ti 1:1, Col 1:1, Eph 1:1
#26275 [layer-2/pairing/evidence, this run] God (G2316) stands one place after the will in Eph 6:6, Col 4:12 and 1Th 5:18, in the genitive; Eph 6:6 has a negator (G3361) at its start that reaches eye-service, not the will, so the will of God is what is done.
    nodes here: #1492526 #1492527 #1495647 #1495648 #1496822 #1496823
    verses: 1Th 5:18, Col 4:12, Eph 6:6
#26276 [layer-2/pairing/evidence, this run] In Mat 7:21 the Father (G3962) stands two places after the will and in Mat 21:31 the father stands one place after it, both in the genitive; the will is the father's, and what is asked is who does it.
    nodes here: #1406098 #1406100 #1408442 #1408443
    verses: Mat 21:31, Mat 7:21
#26277 [layer-2/relation/evidence, this run] In Luk 22:42, Mat 26:39 and Mar 14:36 the Son addresses the Father in the vocative and a negator (G3361 or G3756) stands before his own will, which is set aside for the Father's; the direction runs from the Son to the Father and the negation reaches the Son's will.
    nodes here: #1433062 #1433071 #1433073 #1409231 #1409241 #1409244 #1422820 #1422830 #1422833
    verses: Luk 22:42, Mar 14:36, Mat 26:39
#26278 [layer-2/relation/evidence, this run] In Mat 8:2 the leper addresses Lord (G2962G) in the vocative with if you will, and in Mat 8:3 Jesus is the subject of I will; the will is asked by the petitioner and given by the one asked, so the direction runs from the leper to Jesus and back.
    nodes here: #1406110 #1406112 #1406117 #1406123
    verses: Mat 8:2, Mat 8:3
#26279 [layer-2/pairing/evidence, this run] In Num 14:18 the Lord (H3068G) is the subject and the negator (H3808) stands one place after the will-surface, so the negation follows the verb and reaches the clearing of the guilty.
    nodes here: #1044577 #1044587 #1044588
    verses: Num 14:18
#26280 [layer-2/pairing/evidence, this run] In Psa 27:12 and Psa 41:2 a negator (H0408) stands before give up and the will of the adversaries or the enemies is what the person is not given to; in Psa 41:2 the Lord (H3068G) is the one who protects and does not give him up.
    nodes here: #1249109 #1249110 #1250035 #1250044 #1250046
    verses: Psa 27:12, Psa 41:2
#26281 [layer-2/pairing/evidence, this run] A negator (H3808) stands one place before the Hebrew willing in 1Ch 19:19, Gen 24:5, 1Ki 22:49 and 2Ki 8:19, and the negation reaches the willing itself; the one who withholds consent is the Syrians, the woman (as a possibility), Jehoshaphat and the Lord, and in 2Ki 8:19 the Lord (H3068G) stands at the start as the subject.
    nodes here: #1188221 #1188224 #980800 #980801 #1155994 #1155996 #1173358 #1173359 #1173361
    verses: 1Ch 19:19, 1Ki 22:49, 2Ki 8:19, Gen 24:5
#26282 [layer-2/pairing/evidence, this run] In Num 24:13 the Lord (H3068G) is named twice in the verse, before the heart-will in the word of the Lord and after it in what the Lord speaks, and a negator (H3808) before able reaches the going beyond; the own will stands between the two mentions of the Lord's word.
    nodes here: #1048132 #1048138 #1048145 #1048148
    verses: Num 24:13
#26283 [layer-2/pairing/evidence, this run] In 2Pe 1:21 a negator (G3756) stands at the start and reaches prophecy, which is denied to come from the will of man, and God (G2316) appears later in the verse as the one men spoke from; the will of man and God are set at the two ends of the sentence.
    nodes here: #1509283 #1509287 #1509293
    verses: 2Pe 1:21
#26284 [layer-2/relation/evidence, this run] The one who says I will is the Lord: in Eze 30:12 he is named at the end of the verse (H3068G, I am the Lord) and in Isa 62:8 at the start (the Lord has sworn); the declared act is attached to the Lord and the direction runs from the Lord to the land and to the enemies named.
    nodes here: #1353224 #1353243 #1297330 #1297339
    verses: Eze 30:12, Isa 62:8
#26285 [layer-2/pairing/evidence, this run] The one whose will decides is named beside the will: the Lord (G2962G) stands immediately before wills in Jas 4:15 and Jesus (G2424G) is the speaker at the start of Joh 21:22 where the will is his; each time the condition is placed in the person named.
    nodes here: #1506333 #1506334 #1449929 #1449933
    verses: Jam 4:15, Joh 21:22
#26286 [layer-2/relation/evidence, this run] The will is put to the one addressed: Gideon speaks to God (H0430G) with if you will save (Judg 6:36) and Judas addresses the Lord (G2962G, vocative) with how will you manifest yourself (Joh 14:22); the direction runs from the speaker to the one who acts.
    nodes here: #1101941 #1101944 #1448958 #1448962
    verses: Joh 14:22, Judg 6:36
#26287 [layer-2/pairing/evidence, this run] A negator (H3808) is joined to the Hebrew willing: in Lev 26:21 the negator and the willing are one unit rendered will not, in Deu 25:7 the negator follows the refusing at once, and in 2Ch 21:7 it stands between the Lord (H3068G, at the start) and the willing; each time the negation reaches the willing itself.
    nodes here: #1030583 #1030584 #1073976 #1073977 #1204626 #1204627 #1204629
    verses: 2Ch 21:7, Deu 25:7, Lev 26:21
#26288 [layer-2/pairing/evidence, this run] Willingly is set against a negation: in Rom 8:20 a negator (G3756) stands before it and denies it, and in 1Pe 5:2 a negator (G3361) denies compulsion and willingly follows after but; the word is the positive pole of a contrast in both verses.
    nodes here: #1476859 #1476860 #1508120 #1508123
    verses: 1Pe 5:2, Rom 8:20
#26289 [layer-2/pairing/evidence, this run] In Mat 21:29 the negator (G3756) stands one place after the will, so the answer I will not is the will followed by its denial, and the verb afterward is not withdrawn by the grammar but by the later change of mind.
    nodes here: #1411495 #1411496
    verses: Mat 21:29
#26290 [layer-2/pairing/evidence, this run] In Joh 1:13 a negator (G3756) and two nor (G3761) lead into the two wills, each a negated source of birth, and God (G2316) stands at the end after but; the will of the flesh and the will of man are set on the negated side and God on the other.
    nodes here: #1450273 #1450276 #1450278 #1450280 #1450282 #1450286
    verses: Joh 1:13
#26291 [layer-2/pairing/evidence, this run] In Joh 5:30 and Joh 6:38 a negator (G3756) stands before the Son's own will and but introduces the sender's will, so the negation reaches the own will in each verse and the sender's will stands on the positive side.
    nodes here: #1450444 #1450446 #1450448 #1450554 #1450558 #1450560
    verses: Joh 5:30, Joh 6:38
#26292 [layer-2/pairing/evidence, this run] God or the Lord stands directly after the will, in the genitive, in Rom 12:2, 2Co 8:5, 1Pe 4:2, Eph 5:17 and Act 21:14, and in Heb 10:7 God stands in the vocative one place after it as the one addressed; the will is attached to God or the Lord in each verse.
    nodes here: #1477050 #1477051 #1488114 #1488115 #1508112 #1508113 #1503030 #1503031 #1492765 #1492766 #1464485 #1464486
    verses: 1Pe 4:2, 2Cor 8:5, Act 21:14, Eph 5:17, Heb 10:7, Rom 12:2
#26293 [layer-2/pairing/evidence, this run] In Act 18:21 God (G2316) and in 1Co 4:19 the Lord (G2962G) stand directly before wills, as the subject of the verb; the speaker's plan is made to depend on the one named.
    nodes here: #1462800 #1462801 #1482003 #1482004
    verses: 1Cor 4:19, Act 18:21
#26294 [layer-2/pairing/evidence, this run] In Joh 9:31 God (G2316) is the subject at the start and a negator (G3756) before listen reaches the listening; does his will stands later in the verse as the condition on which God listens.
    nodes here: #1450825 #1450826 #1450837
    verses: Joh 9:31
#26295 [layer-2/pairing/evidence, this run] The subject of the future will is named: God (H0430G) stands directly before it in Gen 50:24 and the Lord (H3068G) opens Exo 11:1 as the speaker of I will bring and he will let you go; the future is attached to God or to the Lord.
    nodes here: #989950 #989952 #1011192 #1011214
    verses: Exo 11:1, Gen 50:24
#26296 [layer-2/relation/evidence, this run] In Ezr 10:11 the Lord and the God of your fathers (H3068G, H0430G) are named before do his will, and the direction runs from the speaker to the hearers, who are to confess to the Lord and do his will.
    nodes here: #1219408 #1219410 #1219414
    verses: Ezr 10:11
#26297 [layer-2/pairing/evidence, this run] In 2Ch 29:31 the Lord (H3068G) is named twice, in consecrated to the Lord and in the house of the Lord, and the willing heart is named after both, so the willing offerings are brought to the Lord's house.
    nodes here: #1205234 #1205244 #1205253
    verses: 2Ch 29:31
#26298 [layer-2/pairing/evidence, this run] In Isa 53:10 the Lord (H3068G) stands directly after the will both times, in the genitive; the first will is the Lord's pleasure to crush and the second the Lord's will that prospers.
    nodes here: #1298234 #1298235 #1298249 #1298251
    verses: Isa 53:10
#26299 [layer-2/relation/evidence, this run] A question or a condition with will is addressed to the Lord (G2962G, H3068G): someone asks in Luk 13:23 whether the saved will be few, and Jephthah vows to the Lord in Judg 11:30 if you will give; the direction runs from the speaker to the Lord.
    nodes here: #1436272 #1436273 #1105652 #1105656
    verses: Judg 11:30, Luk 13:23
#26300 [layer-2/pairing/evidence, this run] In Rom 9:18 each wills follows its verb with whomever between them: has mercy (G1653) and the relative whomever (G3739) precede the first wills, and hardens (G4645) and whomever precede the second; the two halves are built alike and the willing is the same word in both.
    nodes here: #1477450 #1477451 #1477452 #1477454 #1477455 #1477456
    verses: Rom 9:18
#26301 [layer-2/pairing/evidence, this run] In 1Co 4:5 the Lord (G2962G) is the subject who comes and the will-surface stands three places after him on the verb of bringing to light; God (G2316) is named at the end of the verse as the one from whom each receives commendation, so the future acts are attached to the Lord and to God.
    nodes here: #1482909 #1482912 #1482926
    verses: 1Cor 4:5
#26302 [layer-2/pairing/evidence, this run] A negator (H3808) stands one place before the Hebrew willing in Eze 3:7 and Rut 3:13, and the negation reaches the willing itself; in Rut 3:13 the Lord (H3068G) is named later in the verse in the oath that follows the refusal.
    nodes here: #1364630 #1364631 #1364638 #1116287 #1116288 #1116291
    verses: Eze 3:7, Rut 3:13
#26303 [layer-2/pairing/evidence, this run] The will is tied to God or the Lord by an adjacent word: the Lord stands one place after it in 1Sa 2:25 and in Lev 24:12, God stands one place after it in 1Jo 2:17, and God is the possessive before it in Rom 15:32; in Psa 143:10 and Psa 40:8 the will to be done is followed by you are my God and O my God, and in Psa 103:21 the Lord stands at the start before do his will.
    nodes here: #1129527 #1129530 #1034869 #1034872 #1034873 #1510702 #1510703 #1263294 #1263298 #1263935 #1263936 #1478146 #1478147 #1264791 #1264799
    verses: 1Jo 2:17, 1Sa 2:25, Lev 24:12, Psa 103:21, Psa 143:10, Psa 40:8, Rom 15:32
#26304 [layer-2/relation/evidence, this run] In Joh 8:44 father (G3962) is named three times around the will, as your father the devil, your father's desires and the father of lies; the will is set on the side of the devil and what the hearers do follows from it.
    nodes here: #1454279 #1454283 #1454285 #1454313
    verses: Joh 8:44
#26305 [layer-2/pairing/evidence, this run] The willing of the chronicler is placed beside God or the Lord in the same verse: the Lord (H3068G) follows the willing offering in 1Ch 29:5 and 1Ch 29:9, God and the Lord stand before and after the willing mind in 1Ch 28:9, and God is named after the willing contribution in 2Ch 35:8; the willing is directed toward God.
    nodes here: #1191731 #1191740 #1193637 #1193643 #1193116 #1193125 #1193129 #1211445 #1211462
    verses: 1Ch 28:9, 1Ch 29:5, 1Ch 29:9, 2Ch 35:8
#26306 [layer-2/pairing/evidence, this run] In Pro 21:1 the Lord (H3068G) stands four places before the will and is the one in whose hand the king's heart is, so the will of the last clause is read with the Lord as the one who turns it.
    nodes here: #1280558 #1280564
    verses: Pro 21:1
#26307 [layer-2/pairing/evidence, this run] In Deu 15:4 the Lord (H3068G) stands one place before the will on the verb of blessing and is named again after it; a negator (H3808) at the start reaches the poor, not the blessing.
    nodes here: #1080384 #1080390 #1080392 #1080397
    verses: Deu 15:4
#26308 [layer-2/pairing/evidence, this run] In Heb 2:4 God (G2316) is the subject at the start of the verse and the will stands fifteen places later in according to his will, so the distribution of gifts is attached to God's will by the pronoun.
    nodes here: #1503626 #1503641
    verses: Heb 2:4
#26309 [layer-2/relation/evidence, this run] In Luk 23:25 Jesus (G2424G) is the object of delivered and the will is that of those who asked, two places after him; the direction runs from the one who delivers to the will of the others, with Jesus handed over.
    nodes here: #1439281 #1439283
    verses: Luk 23:25
#26310 [layer-2/pairing/evidence, this run] In Jas 1:18 the will (G1014, a participle) opens the verse and the verb brought forth (G0616) follows two places later with us (G2248) between them, then the word (G3056) and truth (G0225); the will is the first word and the act it governs is the bringing forth of us by the word of truth.
    nodes here: #1506885 #1506886 #1506887 #1506888 #1506889
    verses: Jam 1:18
#26311 [layer-2/pairing/evidence, this run] A negator (G3756) stands directly before the Greek willing in Mat 23:4, Mat 23:37, Luk 13:34 and 2Th 3:10, and the negation reaches the willing itself; in 2Th 3:10 a second negator (G3366) follows and reaches eating, so the unwilling worker is the one who is not to eat.
    nodes here: #1413980 #1413981 #1414009 #1414010 #1439737 #1439738 #1498253 #1498254
    verses: 2Th 3:10, Luk 13:34, Mat 23:37, Mat 23:4
#26312 [layer-2/pairing/evidence, this run] A negator (H3808) stands before the Hebrew willing in Gen 24:8 and 2Sa 6:10, reaching the willing itself; in Gen 24:8 the willing sits in a unit with if (H0518A) and in 2Sa 6:10 the Lord (H3068G) is named four places later as the owner of the ark that David is not willing to take.
    nodes here: #1000361 #1000362 #1000363 #1149405 #1149406 #1149414
    verses: 2Sa 6:10, Gen 24:8
#26313 [layer-2/pairing/evidence, this run] God or the Father stands directly after the will, in the genitive, in Mat 12:50, Mar 3:35, Joh 6:40, 1Th 4:3, Heb 10:36 and 1Pe 2:15, and in Gal 1:4 God and Father follow the will two and four places later; the will is attached to God or the Father in each verse, and in several of them it is what is done.
    nodes here: #1413808 #1413810 #1425749 #1425750 #1454791 #1454792 #1497379 #1497380 #1504002 #1504003 #1508482 #1508483 #1491097 #1491099 #1491101
    verses: 1Pe 2:15, 1Th 4:3, Gal 1:4, Heb 10:36, Joh 6:40, Mar 3:35, Mat 12:50
#26314 [layer-2/pairing/evidence, this run] In Mat 18:14 a negator (G3756) stands directly before the will and the negation reaches it, so what is denied is that the perishing is the Father's (G3962) will; the Father stands three places after the will.
    nodes here: #1413823 #1413824 #1413827
    verses: Mat 18:14
#26315 [layer-2/pairing/evidence, this run] God (G2316) stands as the possessive directly before the will in Rom 1:10 and 1Pe 4:19, both in the genitive after a preposition; the will is God's by position and the verbs around it are asking and suffering.
    nodes here: #1478271 #1478272 #1508502 #1508503
    verses: 1Pe 4:19, Rom 1:10
#26316 [layer-2/pairing/evidence, this run] In Joh 7:17 two will-words stand three places apart, the verb of a person's willing (G2309) first and the will of God (G2307) second, and God (G2316) is named again later as the source of the teaching; the person's willing is set toward God's will.
    nodes here: #1454813 #1454816 #1454822
    verses: Joh 7:17
#26317 [layer-2/pairing/evidence, this run] In Luk 12:47 the master (G2962H) stands directly before the first will and the same noun returns in according to his will eight places later; a negator (G3361) before get ready reaches the preparing, so the servant knew the will and did not act on it.
    nodes here: #1439641 #1439642 #1439644 #1439650
    verses: Luk 12:47
#26318 [layer-2/relation/evidence, this run] In Phi 2:13 God (G2316) is the subject at the start, with works in you, and the infinitive to will (G2309) stands six places later; the willing is what God works in the readers, so the direction runs from God to them.
    nodes here: #1494813 #1494819
    verses: Phili 2:13
#26319 [layer-2/relation/evidence, this run] In Rev 4:11 Lord and God (G2962G, G2316) stand in the vocative at the start and the will stands fourteen places later in by your will; the one addressed is God and the creation is said to exist by his will.
    nodes here: #1516570 #1516571 #1516585
    verses: Rev 4:11
#26320 [layer-2/relation/evidence, this run] In Luk 5:12 Jesus (G2424G) is the one the leper sees and Lord (G2962G, vocative) is how he addresses him two places before if you will; the request runs from the leper to Jesus, as in Mat 8:2.
    nodes here: #1439664 #1439670 #1439672
    verses: Luk 5:12
#26321 [layer-2/relation/evidence, this run] In Joh 5:21 the Father (G3962) is the subject at the start and the will stands ten places later on the Son's giving of life; the Son's will is set beside the Father's raising of the dead.
    nodes here: #1454830 #1454840
    verses: Joh 5:21
#26322 [layer-2/pairing/evidence, this run] The Lord (H3068G) is named in the same verse as the willing: two places after willingly in Judg 5:2 and Judg 5:9, and fifteen places after the willing heart in Exo 35:22; the willing offering is placed toward the Lord.
    nodes here: #1113454 #1113457 #1113558 #1113563 #1024826 #1024846
    verses: Exo 35:22, Judg 5:2, Judg 5:9
#26323 [layer-2/relation/evidence, this run] In Joh 6:45 the future will stands on the verb to be taught and God (G2316) is named three places later as the one who teaches; the Father (G3962) is named again later as the one learned from.
    nodes here: #1456165 #1456168 #1456174
    verses: Joh 6:45
#26324 [layer-2/relation/evidence, this run] In Rom 9:20 God (G2316) is the one answered back to, in the dative, and the question opens with will (G3361) one place later; the question put to the man is whether the molded thing will answer the molder.
    nodes here: #1479168 #1479169
    verses: Rom 9:20
#26325 [layer-2/pairing/evidence, this run] In Job 1:11 the unit rendered will holds a negator (H3808) together with if (H0518I, if: surely yes), and the curse (H1288) follows one place later; the two particles form one oath formula, so the negator is part of an affirmation and does not deny the curse.
    nodes here: #1244738 #1244741 #1244742
    verses: Job 1:11
#26326 [layer-2/pairing/evidence, this run] The speaker stands directly before the will as I (H0595, H0589) in Gen 46:4 and Job 35:4, so the future act is the speaker's own; in Gen 46:4 God speaks to Jacob and in Job 35:4 Elihu to Job and his friends.
    nodes here: #1002006 #1002007 #1245375 #1245376
    verses: Gen 46:4, Job 35:4
#26327 [layer-2/pairing/evidence, this run] In Luk 17:24 the Son of Man (G5207, G0444) stands directly after the will-surface as the subject of the coming one, and so (G3779) before it links the lightning to him as a comparison.
    nodes here: #1443655 #1443656 #1443657
    verses: Luk 17:24
#26328 [layer-2/pairing/evidence, this run] In Rev 3:16 lukewarm (G5513) is followed by neither (G3777) before hot and nor (G3777) before cold, both negators reaching the adjectives, and the will to spit follows directly after cold; the future act is the consequence of the state named before it.
    nodes here: #1519248 #1519250 #1519251 #1519252 #1519253 #1519254
    verses: Rev 3:16
#26329 [layer-2/pairing/evidence, this run] In Heb 1:12 the years of the one addressed stand directly before the will-surface, and a negator (G3756) follows it and reaches the end (G1587), so the years are said not to end.
    nodes here: #1506016 #1506017 #1506018 #1506019
    verses: Heb 1:12
#26330 [layer-2/pairing/evidence, this run] In Joh 12:26 where I am (G3699, G1473, G1510) leads to there and the will-surface, then my servant and be; the servant's place is given by the speaker's, and in the second clause the Father (G3962) honors the one who serves.
    nodes here: #1458731 #1458732 #1458733 #1458734 #1458736 #1458737 #1458742 #1458743
    verses: Joh 12:26
#26331 [layer-2/pairing/evidence, this run] In Mar 16:18 a negator unit (G3756 with G3361) stands directly before hurt (G0984) and reaches it, so the poison does not harm, and the will-surface stands later on the verb to have with recover (G2573) following directly.
    nodes here: #1429118 #1429125 #1429126 #1429127 #1429134 #1429135
    verses: Mar 16:18
#26332 [layer-2/pairing/evidence, this run] In Dan 2:43 the Aramaic verb to be (H1934) carries the will-surface and a negator (H3809) follows after mix and reaches the holding together (H1693); the first half says they will mix and the second says they will not hold, with the negator on the second.
    nodes here: #1384165 #1384168 #1384169 #1384175
    verses: Dan 2:43

OLDER inner-being observations on these occurrences:
#15869 [prior-capture/statement/inner_being, older] Soul: "my soul will weep in secret for your pride; my eyes will weep bitterly" (Jer 13:17) — inner weeping paired with the eyes'; "Was not my soul grieved for the needy?" (Job 30:25); "My soul melts away for sorrow" (Psa 119:28); "My soul is very sorrowful, even to death" (Mat 26:38; Mar 14:34); "Now is my soul troubled" (Joh 12:27); Revisit 2026-09-28: Joh 12:27 comes straight after "whoever hates his life … will keep it" (12:25). The speaker's own soul enacts the teaching (Batch F §3.2).; Mat 26:38 frames "the spirit is willing, but the flesh is weak" (26:41). See Batch G §7.3.
    nodes here: #1415873 #1415875 #1415877 #1415878 #1415873 #1415877; 31 elsewhere
#16829 [prior-capture/statement/inner_being, older] 5.4 Watching and waiting: "my soul waits for the Lord more than watchmen for the morning" (Psa 130:6); "The watchmen found me … 'Have you seen him whom my soul loves?'" (Song 3:3); Gethsemane: "My soul is very sorrowful … remain here, and watch with me" (Mat 26:38; Mar 14:34); "Watch and pray … the spirit indeed is willing, but the flesh is weak" (Mat 26:41) → Batch G §7.3; "The Lord opened her heart to pay attention" (Act 16:14); "pay attention … until the day dawns and the morning star rises in your hearts" (2Pe 1:19); "devoting themselves to deceitful spirits" (1Ti 4:1) [D2+O]; "He who observes the wind will not sow" (Ecc 11:4) — watching as a failure to act
    nodes here: #1415865 #1415867 #1415873 #1415875 #1415877 #1415878 #1415873 #1415873 #1415873 #1415877 #1415877 #1415877; 21 elsewhere
#17077 [prior-capture/statement/inner_being, older] Spirit willing, flesh weak [H1]: "The spirit indeed is willing, but the flesh is weak" (Mat 26:41; Mar 14:38). This is the clearest statement in the batch of the human spirit and the flesh pulling in different directions within one person.
    nodes here: #1415873 #1415875 #1415877 #1415878 #1427196 #1427198 #1427200 #1427201 #1415873 #1415877 #1427196 #1427200
#17146 [prior-capture/statement/inner_being, this run] 9.1 The stubbornness of the heart (*šerîrût lēv*): "I shall be safe, though I walk in the stubbornness of my heart" (Deu 29:19) — the heart blessing itself; "So I gave them over to their stubborn hearts, to follow their own counsels" (Psa 81:12); "everyone walked in the stubbornness of his evil heart" (Jer 11:8); "walked in their own counsels and the stubbornness of their evil hearts, and went backward and not forward" (Jer 7:24); "who … stubbornly follow their own heart and have gone after other gods" (Jer 13:10; 9:14); "every one of you follows his stubborn, evil will [*heart*], refusing to listen to me" (Jer 16:12); "We will follow our own plans, and will every one act according to the stubbornness of his evil heart" (Jer 18:12); "to everyone who stubbornly follows his own heart, they say, 'No disaster shall come upon you'" (Jer 23:17)
    nodes here: #1340997 #1340998 #1341001 #1341002; 25 elsewhere
#17174 [prior-capture/statement/inner_being, older] 11. Cross-cutting observations for Batch C [Claude reading]: The soul is the desiring self. In the OT, *nephesh* is the ordinary subject of "want / crave / long / thirst", from appetite for meat (Deu 12:20) to thirst for God (Psa 42:1–2). The same *nephesh* is the life that enemies seek (§7.5) and the life that is precious (§1.7). Desire and vitality are one word.; The heart is where orientation is set, held, divided or hardened. It plans, forms intentions, resolves, seeks, turns, is whole or not whole, and is stubborn or hardened. Many of these are expressed as setting / directing / inclining the heart (1Sa 7:3; Jos 24:23; 2Ch 19:3; 30:19). This extends Batch B's "attention = setting the heart" into will.; The human spirit carries energy and disposition, more than choice. It is "moved" to give (Exo 35:21), "fervent" (Rom 12:11), "willing" against weak flesh (Mat 26:41), patient or proud (Ecc 7:8), ruled (Pro 16:32), hardened with the heart (Deu 2:30), not faithful (Psa 78:8), and crushed or contrite (Psa 34:18; 51:17). Planning and choosing are rarely predicated of the human spirit [observation, not a count].; Heart and spirit are paired in the orientation verses (Exo 35:21; Deu 2:30; Psa 51:17; 78:8; Isa 57:15; Eze 11:19; 36:26). Heart and soul are paired in the "all your heart and all your soul" formula for seeking and returning (Deu 4:29; 1Ki 8:48; 2Ch 15:12).; Flesh changes role across the corpus.; OT: flesh longs and faints for God with the soul (Psa 63:1; 84:2). The "heart of flesh" is God's gift (Eze 36:26).; NT: flesh is the main subject of wrong desire (Gal 5:16–17; 1Jo 2:16), set against the Spirit and the soul (1Pe 2:11) and weak beside a willing spirit (Mat 26:41).; 2Co 3:3 ("tablets of fleshly hearts") keeps the OT positive use inside the NT.; God's Spirit relates to orientation as giver and as the one resisted.; Giver: good Spirit leading (Psa 143:10), patience (Gal 5:22), hope (Rom 5:5; 15:13), received on repentance (Act 2:38).; Resisted: rebelled against and grieved (Isa 63:10), disregarded (1Th 4:8), bypassed in plans (Isa 30:1).; The Spirit also desires against the flesh (Gal 5:17) and wills (1Co 12:11).
    nodes here: #1415873 #1415875 #1415877 #1415878 #1263299 #1263301 #1483391 #1483396 #1415873 #1415877; 66 elsewhere
#17271 [prior-capture/statement/inner_being, older] Parallel and interchangeable (poetic pairing): [Claude reading] The translators move between heart, soul, spirit and mind when rendering the same Hebrew or Greek word. That movement is itself evidence that the words' ranges overlap.
    nodes here: #1193121 #1193122 #1193125 #1193126 #1492529 #1193121; 131 elsewhere; traces #17270
#17273 [prior-capture/statement/inner_being, older] 3.3 Unity and division: *Unity:*; "unite my heart" (Psa 86:11); "one heart" (Jer 32:39; Eze 11:19; 2Ch 30:12); "one heart and soul" (Act 4:32); "one spirit, with one mind" (Phili 1:27); "one flesh" (Gen 2:24); "he who is joined to the Lord becomes one spirit with him" (1Co 6:17); *Division:*; "double heart" (Psa 12:2); "double-minded" (Jam 4:8); "his heart was not wholly true" (1Ki 11:4; 15:3); "not with a whole heart" (2Ch 25:2); "The spirit indeed is willing, but the flesh is weak" (Mat 26:41); "the desires of the flesh are against the Spirit … to keep you from doing the things you want to do" (Gal 5:17); [Claude reading] Division *within* a person is described as a split heart or as spirit against flesh. Union *between* persons uses the same terms (one heart, one soul, one flesh, one spirit).
    nodes here: #1415873 #1415875 #1415877 #1415878 #1415873 #1415877; 22 elsewhere
#17676 [prior-capture/statement/inner_being, older] Praying it.: *"Your kingdom come, your will be done, on earth as it is in heaven"* (Mat 6:10). It is the prayer taught, before bread and forgiveness (6:11–12).; At Gethsemane, the second time: *"My Father, if this cannot pass unless I drink it, your will be done"* (26:42). It comes after *"The spirit indeed is willing, but the flesh is weak"* (26:41). The words he taught are the words he prays.; Asking within it: *"if we ask anything according to his will he hears us"* (1Jo 5:14). The other side: *"If you abide in me, and my words abide in you, ask whatever you wish, and it will be done for you"* (Joh 15:7). The second verse leaves the wish open, but only for one in whom his words abide.; I read the two together. The asking is free where the asker's will has been shaped by his words.
    nodes here: #1413793 #1413796 #1409284 #1415873 #1415875 #1415877 #1415878 #1510332 #1510336 #1415873 #1415877; 2 elsewhere
#19501 [prior-capture/statement/inner_being, older] Know and serve with the whole inner being. *"know the God of your father and serve him with a whole heart and with a willing mind, for the Lord searches all hearts and understands every plan and thought"* (1Ch 28:9).
    nodes here: #1193114 #1193119 #1193121 #1193122 #1193125 #1193126 #1193130 #1193133 #1193134 #1193137 #1193138 #1193121 #1193121 #1193121 #1193121 #1193121 #1193121 #1193121
#19660 [prior-capture/statement/inner_being, this run] The choice is laid out as an offer, with both outcomes (Isa 1:16–20). *"cease to do evil, learn to do good"*; *"willing"* or *"refuse"*; eat, or be eaten. In Isa 7:15 the right choice also ends in eating.
    nodes here: #1311923; 8 elsewhere
#19680 [prior-capture/statement/inner_being, older] 2 Corinthians 8:17 — "being himself very earnest he is going to you of his own accord": The chapter is about giving to the poor saints. It opens with the Macedonians: *"in a severe test of affliction, their abundance of joy and their extreme poverty have overflowed in a wealth of generosity"* (v2). They gave *"according to their means … and beyond their means, of their own accord"* (v3). That is the same word as in v17 (G0830, *authairetos*, "self-chosen"). The order of their giving is set out: *"they gave themselves first to the Lord and then by the will of God to us"* (v5). Their own accord and the will of God stand side by side in one sentence.; Paul will not command the Corinthians: *"I say this not as a command, but to prove by the earnestness of others that your love also is genuine"* (v8). He presses them on the gap between wanting and doing: *"finish doing it as well, so that your readiness in desiring it may be matched by your completing it"* (v11); *"if the readiness is there, it is acceptable according to what a person has"* (v12). The readiness (G4288) and the desiring (G2309) have to be matched by completing.; Titus is described the same way: *"thanks be to God, who put into the heart of Titus the same earnest care I have for you. For he not only accepted our appeal, but being himself very earnest he is going to you of his own accord"* (v16–17). The verse holds three things together: God put the care into his heart (G1325, G2588); he accepted the appeal; he goes of his own accord, out of his own earnestness (G4705); The text does not set them against each other or explain how they fit. I read it as saying that what God put into the heart became Titus's own, so that he goes because he wants to.; The outcome is stated only as his going. Another brother is sent who is *"more earnest than ever because of his great confidence in you"* (v22). The aim is that the giving be honourable *"not only in the Lord’s sight but also in the sight of man"* (v21).
    nodes here: #1488114; 23 elsewhere
#19681 [prior-capture/statement/inner_being, this run] What this verse shows of choosing: A choice of one's own accord stands alongside God putting the care into the heart, and alongside his will (v5).; Both are named; neither cancels the other.; Its inner ground is earnestness.; It is not commanded, and it is meant to prove that love is genuine.; Desire and readiness have to be completed in the doing.
    nodes here: #1488114
#19839 [prior-capture/statement/inner_being, this run] Choosing has two sides: Refusing is itself choosing. The child *"knows how to refuse the evil and choose the good"* (Isa 7:15). The oracle around that verse shows refusing going both ways. Ahaz refuses the Lord's offer of a sign with pious words: *"I will not ask, and I will not put the Lord to the test"* (Isa 7:12). The people *"refused the waters of Shiloah that flow gently"* (8:6). The right refusing and the wrong refusing are set in one oracle, each with its own consequence.; Not answering is already choosing. *"when I called, you did not answer; when I spoke, you did not listen, but you did what was evil in my eyes and chose what I did not delight in"* (Isa 65:12; repeated in 66:4). The choosing of what the Lord does not delight in is where the not-listening ends up.; The choice is laid out with both its sides and both its ends: *"cease to do evil, learn to do good"*; *"If you are willing and obedient, you shall eat the good of the land"*; *"but if you refuse and rebel, you shall be eaten by the sword"* (Isa 1:16–20).
    nodes here: #1311923 #1311924; 26 elsewhere
#19856 [prior-capture/statement/inner_being, this run] Own accord, and God at work: Two things are named side by side and not set against each other: *"thanks be to God, who put into the heart of Titus the same earnest care I have for you"*; *"being himself very earnest he is going to you of his own accord"* (2Cor 8:16–17); The Macedonians gave *"of their own accord"*, and the order of their giving is set out: *"they gave themselves first to the Lord and then by the will of God to us"* (8:3, 5). The church's choice is joined to the Spirit's in the same verb: *"it has seemed good to the Holy Spirit and to us"* (Act 15:28). The psalmist chooses, and asks God to give the room to carry it out: *"I will run in the way of your commandments when you enlarge my heart!"* (Psa 119:32). I read these verses as saying that what God puts into the heart becomes the person's own. The verses name both and do not explain how they fit.
    nodes here: #1488114; 12 elsewhere
#19872 [prior-capture/statement/inner_being, this run] When the choice is right, the outcome reaches the inner being: *"His soul shall abide in well-being"* (Psa 25:13). "Well-being" is the same word as *"the good"* in *"choose the good"* (Isa 7:15). I read this as the good that is chosen becoming the place the soul lives.; *"The friendship of the Lord is for those who fear him"* (Psa 25:14). The upright are *"in his confidence"* (Pro 3:32), which is the same word.; *"I will … make them joyful in my house of prayer"* (Isa 56:7).; *"they rejoiced because of its encouragement"*, and Judas and Silas were *"sent off in peace"* (Act 15:31, 33).; Barzillai: *"the king kissed Barzillai and blessed him"* (2Sa 19:39).; The child who refuses the evil and chooses the good eats *"curds and honey"*, the food of *"everyone who is left in the land"* (Isa 7:15, 22). In the other oracle, *"If you are willing and obedient, you shall eat the good of the land"* (Isa 1:19).
    nodes here: #1311923 #1311924; 22 elsewhere
#20207 [prior-capture/statement/inner_being, older] 2.2 Passages where Scripture itself puts them together: Pro 1:29–31. Did not choose the fear of the Lord, would have none of my counsel, are filled with their own devices: choosing, willing and devising in one sentence. Earlier in the same chapter, *"if sinners entice you, do not consent. If they say, 'Come with us, let us lie in wait for blood'"* (1:10–11) puts the will's "no" right against a group plot. That is plotting as written in 10.10.; Psa 81:11–12. Would not submit, given over to stubborn hearts, to follow their own counsels.; Isa 30:1, 9, 15–16. A plan *"but not mine"*; unwilling to hear; unwilling, and *"No! We will flee upon horses."* The refusal and the people's own plan are in their own mouth together.; 1Ch 28:19–21. The plan from the hand of the Lord, and *"every willing man who has skill"*. This is the positive pairing: a plan given, and the willing who carry it out.; Gen 24:5–8. Planning ahead allows for another person's will (*"Perhaps the woman may not be willing"*).; 2Sa 13:24–28. A planner presses another's will until it gives way, and the plan goes on to murder.; Mat 1:19–20. Unwilling, then resolved, while still considering, then redirected by God.; Act 12:3–5. Herod's intending is set beside the church's prayer.; 2Co 1:15–17. Wanting, then plans, then the question of a divided word.; Act 27:42–43. One man's wish against a group's plan.; Dan 4:27–35. Counsel offered and not taken; the human will made absolute; the Most High *"does according to his will"*; reason returned.
    nodes here: #980801 #1000362; 34 elsewhere
#26076 [layer-3.1/statement/inner_being, this run] Passions rule the person who follows them and are to be left: slaves to them (Tit 3:3), led astray and enticed by them (2Ti 3:6, 2Pe 2:18), obeying them in the body (Rom 6:12), and the verses call to flee, abstain, renounce and live for the will of God instead (2Ti 2:22, 1Pe 2:11, 1Pe 4:2); the working is a mastery that stands against the will of God.
    nodes here: #1508110 #1508108 #1508112; 24 elsewhere; traces #26055 #26072 #26061 #26060

VERSE TEXT (for read-back):
Eze 20:8: But they rebelled against me and were not willing to listen to me. None of them cast away the detestable things their eyes feasted on, nor did they forsake the idols of Egypt. “Then I said I would pour out my wrath upon them and spend my anger against them in the midst of the land of Egypt.
Eze 8:13: He said also to me, “You will see still greater abominations that they commit.”
Eze 8:15: Then he said to me, “Have you seen this, O son of man? You will see still greater abominations than these.”
Job 9:31: yet you will plunge me into a pit, and my own clothes will abhor me.
Num 14:18: ‘The Lord is slow to anger and abounding in steadfast love, forgiving iniquity and transgression, but he will by no means clear the guilty, visiting the iniquity of the fathers on the children, to the third and the fourth generation.’
Deu 29:20: The Lord will not be willing to forgive him, but rather the anger of the Lord and his jealousy will smoke against that man, and the curses written in this book will settle upon him, and the Lord will blot out his name from under heaven.
Dan 11:36: “And the king shall do as he wills. He shall exalt himself and magnify himself above every god, and shall speak astonishing things against the God of gods. He shall prosper till the indignation is accomplished; for what is decreed shall be done.
Jer 3:5: will he be angry forever, will he be indignant to the end?’ Behold, you have spoken, but you have done all the evil that you could.”
Psa 27:12: Give me not up to the will of my adversaries; for false witnesses have risen against me, and they breathe out violence.
Jer 44:17: But we will do everything that we have vowed, make offerings to the queen of heaven and pour out drink offerings to her, as we did, both we and our fathers, our kings and our officials, in the cities of Judah and in the streets of Jerusalem. For then we had plenty of food, and prospered, and saw no disaster.
Joh 7:31: Yet many of the people believed in him. They said, “ When the Christ appears, will he do more signs than this man has done?”
1Cor 1:1: Paul, called by the will of God to be an apostle of Christ Jesus, and our brother Sosthenes,
2Cor 1:1: Paul, an apostle of Christ Jesus by the will of God, and Timothy our brother, To the church of God that is at Corinth, with all the saints who are in the whole of Achaia:
Eph 1:1: Paul, an apostle of Christ Jesus by the will of God, To the saints who are in Ephesus, and are faithful in Christ Jesus:
Eph 1:5: he predestined us for adoption to himself as sons through Jesus Christ, according to the purpose of his will,
Eph 6:6: not by the way of eye-service, as people-pleasers, but as bondservants of Christ, doing the will of God from the heart,
Col 1:1: Paul, an apostle of Christ Jesus by the will of God, and Timothy our brother,
Col 4:12: Epaphras, who is one of you, a servant of Christ Jesus, greets you, always struggling on your behalf in his prayers, that you may stand mature and fully assured in all the will of God.
1Th 5:18: give thanks in all circumstances; for this is the will of God in Christ Jesus for you.
2Ti 1:1: Paul, an apostle of Christ Jesus by the will of God according to the promise of the life that is in Christ Jesus,
Heb 10:10: And by that will we have been sanctified through the offering of the body of Jesus Christ once for all.
Heb 13:21: equip you with everything good that you may do his will, working in us that which is pleasing in his sight, through Jesus Christ, to whom be glory forever and ever. Amen.
Psa 41:2: the Lord protects him and keeps him alive; he is called blessed in the land; you do not give him up to the will of his enemies.
Jer 38:17: Then Jeremiah said to Zedekiah, “ Thus says the Lord, the God of hosts, the God of Israel: If you will surrender to the officials of the king of Babylon, then your life shall be spared, and this city shall not be burned with fire, and you and your house shall live.
Gen 23:8: And he said to them, “If you are willing that I should bury my dead out of my sight, hear me and entreat for me Ephron the son of Zohar,
2Sa 9:7: And David said to him, “Do not fear, for I will show you kindness for the sake of your father Jonathan, and I will restore to you all the land of Saul your father, and you shall eat at my table always.”
2Cor 1:14: just as you did partially understand us — that on the day of our Lord Jesus you will boast of us as we will boast of you.
Mat 7:21: “ Not everyone who says to me, ‘ Lord, Lord,’ will enter the kingdom of heaven, but the one who does the will of my Father who is in heaven.
Mat 8:2: And behold, a leper came to him and knelt before him, saying, “ Lord, if you will, you can make me clean.”
Mat 8:3: And Jesus stretched out his hand and touched him, saying, “I will; be clean.” And immediately his leprosy was cleansed.
Mat 20:23: He said to them, “You will drink my cup, but to sit at my right hand and at my left is not mine to grant, but it is for those for whom it has been prepared by my Father.”
Mat 21:31: Which of the two did the will of his father?” They said, “The first.” Jesus said to them, “ Truly, I say to you, the tax collectors and the prostitutes go into the kingdom of God before you.
Mat 26:39: And going a little farther he fell on his face and prayed, saying, “ My Father, if it be possible, let this cup pass from me; nevertheless, not as I will, but as you will.”
Mat 26:42: Again, for the second time, he went away and prayed, “ My Father, if this cannot pass unless I drink it, your will be done.”
Mar 1:40: And a leper came to him, imploring him, and kneeling said to him, “ If you will, you can make me clean.”
Mar 1:41: Moved with pity, he stretched out his hand and touched him and said to him, “I will; be clean.”
Mar 14:36: And he said, “ Abba, Father, all things are possible for you. Remove this cup from me. Yet not what I will, but what you will.”
Luk 18:8: I tell you, he will give justice to them speedily. Nevertheless, when the Son of Man comes, will he find faith on earth? ”
Luk 22:42: saying, “ Father, if you are willing, remove this cup from me. Nevertheless, not my will, but yours, be done.”
Joh 4:34: Jesus said to them, “ My food is to do the will of him who sent me and to accomplish his work.
Joh 8:22: So the Jews said, “ Will he kill himself, since he says, ‘ Where I am going, you cannot come ’?”
Joh 14:22: Judas ( not Iscariot ) said to him, “ Lord, how is it that you will manifest yourself to us, and not to the world?”
Joh 21:22: Jesus said to him, “ If it is my will that he remain until I come, what is that to you? You follow me!”
Jam 4:15: Instead you ought to say, “ If the Lord wills, we will live and do this or that.”
Num 24:13: ‘ If Balak should give me his house full of silver and gold, I would not be able to go beyond the word of the Lord, to do either good or bad of my own will. What the Lord speaks, that will I speak ’?
Judg 6:36: Then Gideon said to God, “ If you will save Israel by my hand, as you have said,
Job 41:3: Will he make many pleas to you? Will he speak to you soft words?
Eze 30:12: And I will dry up the Nile and will sell the land into the hand of evildoers; I will bring desolation upon the land and everything in it, by the hand of foreigners; I am the Lord; I have spoken.
1Jo 5:14: And this is the confidence that we have toward him, that if we ask anything according to his will he hears us.
Isa 62:8: The Lord has sworn by his right hand and by his mighty arm: “I will not again give your grain to be food for your enemies, and foreigners shall not drink your wine for which you have labored;
Act 26:5: They have known for a long time, if they are willing to testify, that according to the strictest party of our religion I have lived as a Pharisee.
Rom 8:21: that the creation itself will be set free from its bondage to corruption and obtain the freedom of the glory of the children of God.
1Ch 19:19: And when the servants of Hadadezer saw that they had been defeated by Israel, they made peace with David and became subject to him. So the Syrians were not willing to save the Ammonites anymore.
Job 39:9: “Is the wild ox willing to serve you? Will he spend the night at your manger?
Gen 24:5: The servant said to him, “ Perhaps the woman may not be willing to follow me to this land. Must I then take your son back to the land from which you came?”
1Ki 22:49: Then Ahaziah the son of Ahab said to Jehoshaphat, “Let my servants go with your servants in the ships,” but Jehoshaphat was not willing.
2Ki 7:12: And the king rose in the night and said to his servants, “I will tell you what the Syrians have done to us. They know that we are hungry. Therefore they have gone out of the camp to hide themselves in the open country, thinking, ‘When they come out of the city, we shall take them alive and get into the city.’”
2Ki 8:19: Yet the Lord was not willing to destroy Judah, for the sake of David his servant, since he promised to give a lamp to him and to his sons forever.
Mat 10:22: and you will be hated by all for my name’s sake. But the one who endures to the end will be saved.
Luk 21:17: You will be hated by all for my name’s sake.
2Ti 2:26: and they may come to their senses and escape from the snare of the devil, after being captured by him to do his will.
Jam 3:4: Look at the ships also: though they are so large and are driven by strong winds, they are guided by a very small rudder wherever the will of the pilot directs.
2Pe 1:21: For no prophecy was ever produced by the will of man, but men spoke from God as they were carried along by the Holy Spirit.
Jer 46:8: Egypt rises like the Nile, like rivers whose waters surge. He said, ‘I will rise, I will cover the earth, I will destroy cities and their inhabitants.’
Isa 53:10: Yet it was the will of the Lord to crush him; he has put him to grief; when his soul makes an offering for guilt, he shall see his offspring; he shall prolong his days; the will of the Lord shall prosper in his hand.
Lev 26:21: “Then if you walk contrary to me and will not listen to me, I will continue striking you, sevenfold for your sins.
Mat 24:6: And you will hear of wars and rumors of wars. See that you are not alarmed, for this must take place, but the end is not yet.
Joh 1:13: who were born, not of blood nor of the will of the flesh nor of the will of man, but of God.
Joh 5:30: “ I can do nothing on my own. As I hear, I judge, and my judgment is just, because I seek not my own will but the will of him who sent me.
Joh 6:38: For I have come down from heaven, not to do my own will but the will of him who sent me.
Joh 6:39: And this is the will of him who sent me, that I should lose nothing of all that he has given me, but raise it up on the last day.
Joh 9:31: We know that God does not listen to sinners, but if anyone is a worshiper of God and does his will, God listens to him.
Joh 21:23: So the saying spread abroad among the brothers that this disciple was not to die; yet Jesus did not say to him that he was not to die, but, “ If it is my will that he remain until I come, what is that to you?”
Act 18:21: But on taking leave of them he said, “I will return to you if God wills,” and he set sail from Ephesus.
Rom 8:20: For the creation was subjected to futility, not willingly, but because of him who subjected it, in hope
Rom 12:2: Do not be conformed to this world, but be transformed by the renewal of your mind, that by testing you may discern what is the will of God, what is good and acceptable and perfect.
1Cor 4:19: But I will come to you soon, if the Lord wills, and I will find out not the talk of these arrogant people but their power.
2Cor 8:5: and this, not as we expected, but they gave themselves first to the Lord and then by the will of God to us.
Eph 5:17: Therefore do not be foolish, but understand what the will of the Lord is.
1Pe 4:2: so as to live for the rest of the time in the flesh no longer for human passions but for the will of God.
1Pe 5:2: shepherd the flock of God that is among you, exercising oversight, not under compulsion, but willingly, as God would have you; not for shameful gain, but eagerly;
Mat 21:29: And he answered, ‘I will not,’ but afterward he changed his mind and went.
Mar 10:39: And they said to him, “We are able.” And Jesus said to them, “The cup that I drink you will drink, and with the baptism with which I am baptized, you will be baptized,
Luk 4:6: and said to him, “To you I will give all this authority and their glory, for it has been delivered to me, and I give it to whom I will.
Luk 5:10: and so also were James and John, sons of Zebedee, who were partners with Simon. And Jesus said to Simon, “Do not be afraid; from now on you will be catching men.”
Luk 5:13: And Jesus stretched out his hand and touched him, saying, “I will; be clean.” And immediately the leprosy left him.
Luk 11:5: And he said to them, “ Which of you who has a friend will go to him at midnight and say to him, ‘ Friend, lend me three loaves,
Luk 13:23: And someone said to him, “ Lord, will those who are saved be few?” And he said to them,
Act 13:22: And when he had removed him, he raised up David to be their king, of whom he testified and said, ‘I have found in David the son of Jesse a man after my heart, who will do all my will.’
Act 21:14: And since he would not be persuaded, we ceased and said, “Let the will of the Lord be done.”
Act 22:14: And he said, ‘The God of our fathers appointed you to know his will, to see the Righteous One and to hear a voice from his mouth;
Heb 10:7: Then I said, ‘ Behold, I have come to do your will, O God, as it is written of me in the scroll of the book.’”
Heb 10:9: then he added, “ Behold, I have come to do your will.” He does away with the first in order to establish the second.
2Pe 1:10: Therefore, brothers, be all the more diligent to confirm your calling and election, for if you practice these qualities you will never fall.
Act 24:25: And as he reasoned about righteousness and self-control and the coming judgment, Felix was alarmed and said, “ Go away for the present. When I get an opportunity I will summon you.”
1Cor 16:12: Now concerning our brother Apollos, I strongly urged him to visit you with the other brothers, but it was not at all his will to come now. He will come when he has opportunity.
Gen 50:24: And Joseph said to his brothers, “ I am about to die, but God will visit you and bring you up out of this land to the land that he swore to Abraham, to Isaac, and to Jacob.”
Exo 11:1: The Lord said to Moses, “Yet one plague more I will bring upon Pharaoh and upon Egypt. Afterward he will let you go from here. When he lets you go, he will drive you away completely.
Deu 25:7: And if the man does not wish to take his brother’s wife, then his brother’s wife shall go up to the gate to the elders and say, ‘My husband’s brother refuses to perpetuate his brother’s name in Israel; he will not perform the duty of a husband’s brother to me.’
Judg 8:25: And they answered, “We will willingly give them.” And they spread a cloak, and every man threw in it the earrings of his spoil.
Judg 11:30: And Jephthah made a vow to the Lord and said, “ If you will give the Ammonites into my hand,
2Sa 14:17: And your servant thought, ‘The word of my lord the king will set me at rest,’ for my lord the king is like the angel of God to discern good and evil. The Lord your God be with you!”
1Ki 22:6: Then the king of Israel gathered the prophets together, about four hundred men, and said to them, “Shall I go to battle against Ramoth-gilead, or shall I refrain?” And they said, “Go up, for the Lord will give it into the hand of the king.”
2Ch 21:7: Yet the Lord was not willing to destroy the house of David, because of the covenant that he had made with David, and since he had promised to give a lamp to him and to his sons forever.
2Ch 29:31: Then Hezekiah said, “You have now consecrated yourselves to the Lord. Come near; bring sacrifices and thank offerings to the house of the Lord.” And the assembly brought sacrifices and thank offerings, and all who were of a willing heart brought burnt offerings.
Ezr 10:11: Now then make confession to the Lord, the God of your fathers and do his will. Separate yourselves from the peoples of the land and from the foreign wives.”
Job 27:10: Will he take delight in the Almighty? Will he call upon God at all times?
Gen 43:4: If you will send our brother with us, we will go down and buy you food.
Rom 9:18: So then he has mercy on whomever he wills, and he hardens whomever he wills.
Act 17:31: because he has fixed a day on which he will judge the world in righteousness by a man whom he has appointed; and of this he has given assurance to all by raising him from the dead.”
1Cor 4:5: Therefore do not pronounce judgment before the time, before the Lord comes, who will bring to light the things now hidden in darkness and will disclose the purposes of the heart. Then each one will receive his commendation from God.
1Pe 4:5: but they will give account to him who is ready to judge the living and the dead.
Heb 10:27: but a fearful expectation of judgment, and a fury of fire that will consume the adversaries.
1Sa 2:25: If someone sins against a man, God will mediate for him, but if someone sins against the Lord, who can intercede for him?” But they would not listen to the voice of their father, for it was the will of the Lord to put them to death.
Mar 8:38: For whoever is ashamed of me and of my words in this adulterous and sinful generation, of him will the Son of Man also be ashamed when he comes in the glory of his Father with the holy angels.”
Heb 2:4: while God also bore witness by signs and wonders and various miracles and by gifts of the Holy Spirit distributed according to his will.
Eph 1:11: In him we have obtained an inheritance, having been predestined according to the purpose of him who works all things according to the counsel of his will,
1Ch 29:5: and for all the work to be done by craftsmen, gold for the things of gold and silver for the things of silver. Who then will offer willingly, consecrating himself today to the Lord?”
Dan 11:28: And he shall return to his land with great wealth, but his heart shall be set against the holy covenant. And he shall work his will and return to his own land.
1Th 3:1: Therefore when we could bear it no longer, we were willing to be left behind at Athens alone,
Eze 3:7: But the house of Israel will not be willing to listen to you, for they are not willing to listen to me: because all the house of Israel have a hard forehead and a stubborn heart.
Lev 24:12: And they put him in custody, till the will of the Lord should be clear to them.
Psa 51:12: Restore to me the joy of your salvation, and uphold me with a willing spirit.
Psa 143:10: Teach me to do your will, for you are my God! Let your good Spirit lead me on level ground!
Heb 9:16: For where a will is involved, the death of the one who made it must be established.
Heb 9:17: For a will takes effect only at death, since it is not in force as long as the one who made it is alive.
Joh 8:44: You are of your father the devil, and your will is to do your father’s desires. He was a murderer from the beginning, and does not stand in the truth, because there is no truth in him. When he lies, he speaks out of his own character, for he is a liar and the father of lies.
1Jo 2:17: And the world is passing away along with its desires, but whoever does the will of God abides forever.
Rom 15:32: so that by God’s will I may come to you with joy and be refreshed in your company.
Rut 3:13: Remain tonight, and in the morning, if he will redeem you, good; let him do it. But if he is not willing to redeem you, then, as the Lord lives, I will redeem you. Lie down until the morning.”
Psa 40:8: I delight to do your will, O my God; your law is within my heart.”
Pro 21:1: The king’s heart is a stream of water in the hand of the Lord; he turns it wherever he will.
1Ch 28:9: “And you, Solomon my son, know the God of your father and serve him with a whole heart and with a willing mind, for the Lord searches all hearts and understands every plan and thought. If you seek him, he will be found by you, but if you forsake him, he will cast you off forever.
Pro 31:13: She seeks wool and flax, and works with willing hands.
Deu 15:4: But there will be no poor among you; for the Lord will bless you in the land that the Lord your God is giving you for an inheritance to possess —
1Sa 10:4: And they will greet you and give you two loaves of bread, which you shall accept from their hand.
1Ch 29:14: “But who am I, and what is my people, that we should be able thus to offer willingly? For all things come from you, and of your own have we given you.
2Ch 35:8: And his officials contributed willingly to the people, to the priests, and to the Levites. Hilkiah, Zechariah, and Jehiel, the chief officers of the house of God, gave to the priests for the Passover offerings 2,600 Passover lambs and 300 bulls.
Psa 103:21: Bless the Lord, all his hosts, his ministers, who do his will!
Dan 11:3: Then a mighty king shall arise, who shall rule with great dominion and do as he wills.
Dan 11:16: But he who comes against him shall do as he wills, and none shall stand before him. And he shall stand in the glorious land, with destruction in his hand.
1Ch 29:9: Then the people rejoiced because they had given willingly, for with a whole heart they had offered freely to the Lord. David the king also rejoiced greatly.
Mat 7:9: Or which one of you, if his son asks him for bread, will give him a stone?
Mat 7:10: Or if he asks for a fish, will give him a serpent?
Luk 11:11: What father among you, if his son asks for a fish, will instead of a fish give him a serpent;
Luk 23:25: He released the man who had been thrown into prison for insurrection and murder, for whom they asked, but he delivered Jesus over to their will.
Col 1:9: And so, from the day we heard, we have not ceased to pray for you, asking that you may be filled with the knowledge of his will in all spiritual wisdom and understanding,
Rom 9:19: You will say to me then, “ Why does he still find fault? For who can resist his will?”
1Cor 12:11: All these are empowered by one and the same Spirit, who apportions to each one individually as he wills.
Jam 1:18: Of his own will he brought us forth by the word of truth, that we should be a kind of firstfruits of his creatures.
Joh 9:21: But how he now sees we do not know, nor do we know who opened his eyes. Ask him; he is of age. He will speak for himself.”
Mat 11:26: yes, Father, for such was your gracious will.
Eph 1:9: making known to us the mystery of his will, according to his purpose, which he set forth in Christ
Phili 2:13: for it is God who works in you, both to will and to work for his good pleasure.
Mat 6:10: Your kingdom come, your will be done, on earth as it is in heaven.
Mat 12:50: For whoever does the will of my Father in heaven is my brother and sister and mother.”
Mat 18:14: So it is not the will of my Father who is in heaven that one of these little ones should perish.
Mar 3:35: For whoever does the will of God, he is my brother and sister and mother.”
Luk 12:47: And that servant who knew his master’s will but did not get ready or act according to his will, will receive a severe beating.
Joh 6:40: For this is the will of my Father, that everyone who looks on the Son and believes in him should have eternal life, and I will raise him up on the last day.”
Joh 7:17: If anyone’s will is to do God’s will, he will know whether the teaching is from God or whether I am speaking on my own authority.
Rom 1:10: always in my prayers, asking that somehow by God’s will I may now at last succeed in coming to you.
Rom 2:18: and know his will and approve what is excellent, because you are instructed from the law;
Gal 1:4: who gave himself for our sins to deliver us from the present evil age, according to the will of our God and Father,
1Th 4:3: For this is the will of God, your sanctification: that you abstain from sexual immorality;
Heb 10:36: For you have need of endurance, so that when you have done the will of God you may receive what is promised.
1Pe 2:15: For this is the will of God, that by doing good you should put to silence the ignorance of foolish people.
1Pe 3:17: For it is better to suffer for doing good, if that should be God’s will, than for doing evil.
1Pe 4:19: Therefore let those who suffer according to God’s will entrust their souls to a faithful Creator while doing good.
Rev 4:11: “ Worthy are you, our Lord and God, to receive glory and honor and power, for you created all things, and by your will they existed and were created.”
Mat 11:14: and if you are willing to accept it, he is Elijah who is to come.
Mat 23:4: They tie up heavy burdens, hard to bear, and lay them on people’s shoulders, but they themselves are not willing to move them with their finger.
Mat 23:37: “O Jerusalem, Jerusalem, the city that kills the prophets and stones those who are sent to it! How often would I have gathered your children together as a hen gathers her brood under her wings, and you were not willing!
Mar 14:7: For you always have the poor with you, and whenever you want, you can do good for them. But you will not always have me.
Luk 5:12: While he was in one of the cities, there came a man full of leprosy. And when he saw Jesus, he fell on his face and begged him, “ Lord, if you will, you can make me clean.”
Luk 13:34: O Jerusalem, Jerusalem, the city that kills the prophets and stones those who are sent to it! How often would I have gathered your children together as a hen gathers her brood under her wings, and you were not willing!
Joh 5:21: For as the Father raises the dead and gives them life, so also the Son gives life to whom he will.
Joh 5:35: He was a burning and shining lamp, and you were willing to rejoice for a while in his light.
2Th 3:10: For even when we were with you, we would give you this command: If anyone is not willing to work, let him not eat.
2Cor 3:8: will not the ministry of the Spirit have even more glory?
1Cor 16:3: And when I arrive, I will send those whom you accredit by letter to carry your gift to Jerusalem.
Psa 37:18: The Lord knows the days of the blameless, and their heritage will remain forever;
Eze 33:33: When this comes —and come it will!— then they will know that a prophet has been among them.”
Jer 16:12: and because you have done worse than your fathers, for behold, every one of you follows his stubborn, evil will, refusing to listen to me.
Luk 13:30: And behold, some are last who will be first, and some are first who will be last.”
Jam 1:12: Blessed is the man who remains steadfast under trial, for when he has stood the test he will receive the crown of life, which God has promised to those who love him.
Exo 10:14: The locusts came up over all the land of Egypt and settled on the whole country of Egypt, such a dense swarm of locusts as had never been before, nor ever will be again.
Joh 6:45: It is written in the Prophets, ‘ And they will all be taught by God.’ Everyone who has heard and learned from the Father comes to me —
Rom 9:20: But who are you, O man, to answer back to God? Will what is molded say to its molder, “ Why have you made me like this?”
Heb 2:13: And again, “ I will put my trust in him.” And again, “ Behold, I and the children God has given me.”
Rev 22:5: And night will be no more. They will need no light of lamp or sun, for the Lord God will be their light, and they will reign forever and ever.
Isa 1:19: If you are willing and obedient, you shall eat the good of the land;
Ezr 7:18: Whatever seems good to you and your brothers to do with the rest of the silver and gold, you may do, according to the will of your God.
Mat 26:41: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
Mar 14:38: Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
Rom 8:13: For if you live according to the flesh you will die, but if by the Spirit you put to death the deeds of the body, you will live.
Gen 24:8: But if the woman is not willing to follow you, then you will be free from this oath of mine; only you must not take my son back there.”
2Cor 11:15: So it is no surprise if his servants, also, disguise themselves as servants of righteousness. Their end will correspond to their deeds.
2Sa 6:10: So David was not willing to take the ark of the Lord into the city of David. But David took it aside to the house of Obed-edom the Gittite.
Mat 24:39: and they were unaware until the flood came and swept them all away, so will be the coming of the Son of Man.
Judg 5:2: “That the leaders took the lead in Israel, that the people offered themselves willingly, bless the Lord!
Exo 35:22: So they came, both men and women. All who were of a willing heart brought brooches and earrings and signet rings and armlets, all sorts of gold objects, every man dedicating an offering of gold to the Lord.
Judg 5:9: My heart goes out to the commanders of Israel who offered themselves willingly among the people. Bless the Lord.
Job 1:11: But stretch out your hand and touch all that he has, and he will curse you to your face.”
Luk 17:24: For as the lightning flashes and lights up the sky from one side to the other, so will the Son of Man be in his day.
Gen 46:4: I myself will go down with you to Egypt, and I will also bring you up again, and Joseph’s hand shall close your eyes.”
Job 35:4: I will answer you and your friends with you.
Rev 3:16: So, because you are lukewarm, and neither hot nor cold, I will spit you out of my mouth.
Heb 1:12: like a robe you will roll them up, like a garment they will be changed. But you are the same, and your years will have no end.”
Joh 12:26: If anyone serves me, he must follow me; and where I am, there will my servant be also. If anyone serves me, the Father will honor him.
Mar 16:18: they will pick up serpents with their hands; and if they drink any deadly poison, it will not hurt them; they will lay their hands on the sick, and they will recover.”
Dan 2:43: As you saw the iron mixed with soft clay, so they will mix with one another in marriage, but they will not hold together, just as iron does not mix with clay.
