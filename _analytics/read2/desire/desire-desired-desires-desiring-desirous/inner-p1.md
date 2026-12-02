# read2 packet: desire / desire; desired; desires; desiring; desirous -- step 3.1 (the elements of the subgroup: what the evidence shows of the working of the inner being) -- part 1 of 3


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
#25208 [layer-1/group/evidence, this run] Wanting to do: desire as a wish or intention of a person to carry out an act, given by a verb of willing with an infinitive or an aim; it holds in 1Ki 9:1, 1Ki 9:19, Job 13:3, Jer 42:22, Luk 14:28, Act 22:30, Luk 23:20, Gal 4:21 and 1Ti 2:8.
    nodes here: #1163885 #1163425 #1163884 #1211828 #1163424 #1211829 #1468247 #1498571 #1490488 #1490579 #1483510 #1498753 #1236506 #1236674 #1335685 #1462070 #1467659 #1431099 #1438515 #1467877 #1435785 #1498825 #1439743; traces #25088 #25092 #25093 #25129 #25130 #25145 #25146 #25149 #25165 #25192 #25193 #25194 #25195 #25196
    verses: 1Cor 14:35, 1Ki 9:1, 1Ki 9:19, 1Ti 1:7, 1Ti 2:8, 1Ti 5:11, 2Ch 8:6, Act 22:30, Act 23:28, Act 24:27, Act 28:22, Gal 4:21, Gal 6:13, Jer 42:22, Job 13:3, Job 33:32, Luk 10:29, Luk 14:28, Luk 23:20, Luk 8:20
#25209 [layer-1/group/evidence, this run] The willing of God or of Christ: desire as what God chooses, approves or intends, a dwelling, an offering, a deliverance or a salvation; it holds in Psa 132:13, Psa 68:16, Job 23:13, Hos 6:6, Mat 9:13, Heb 10:5, 1Ti 2:4, Rom 9:22, Heb 6:17 and Joh 17:24.
    nodes here: #1503824 #1502533 #1502541 #1263505 #1263518 #1263571 #1411906 #1499236 #1240746 #1410189 #1412801 #1454895 #1386335 #1474616; traces #25076 #25081 #25082 #25086 #25110 #25112 #25115 #25141 #25142 #25168 #25197
    verses: 1Ti 2:4, Heb 10:5, Heb 10:8, Heb 6:17, Hos 6:6, Job 23:13, Joh 17:24, Mat 12:7, Mat 27:43, Mat 9:13, Psa 132:13, Psa 132:14, Psa 68:16, Rom 9:22
#25210 [layer-1/group/evidence, this run] Wrong craving: desire set on what is forbidden or harmful, or desire named as belonging to the flesh, the eyes or the world; it holds in Deu 5:21, Pro 6:25, Pro 21:10, Psa 10:3, Exo 15:9, Gal 5:16, Jam 1:14, 1Jo 2:16, Col 3:5 and Jude 7.
    nodes here: #1248503 #1307342 #1491023 #1475365 #1490413 #1490612 #1510189 #1510192 #1510699 #1420476 #1454286 #1492999 #1499215 #1509573 #1512255 #1491913 #1278340 #1260330 #1248502 #1499203 #1506775 #1483259 #1495871 #1506396 #1506795 #1512352 #1071309 #1280166 #1280182 #1005420 #1276606 #1393530 #1281289 #1255199 #1509559; traces #25087 #25101 #25103 #25104 #25105 #25106 #25107 #25108 #25109 #25116 #25124 #25128 #25131 #25133 #25135 #25137 #25138 #25151 #25153 #25157 #25162 #25176 #25185 #25204 #25205
    verses: 1Cor 10:6, 1Jo 2:16, 1Jo 2:17, 1Ti 6:9, 2Pe 1:4, 2Pe 3:3, Col 3:5, Deu 5:21, Eph 2:3, Eph 4:22, Exo 15:9, Gal 5:16, Gal 5:17, Gal 5:24, Isa 1:29, Jam 1:14, Jam 1:15, Jam 4:2, Joh 8:44, Jude 16, Jude 7, Mar 4:19, Mic 7:3, Pro 13:2, Pro 18:1, Pro 21:10, Pro 24:1, Pro 6:25, Psa 10:3, Psa 140:8, Psa 35:25, Rom 13:14
#25211 [layer-1/group/evidence, this run] Desire met or withheld: the longing of the heart or soul seen in its outcome, granted, satisfied, fulfilled, cut off or left unmet; it holds in Psa 21:2, Psa 37:4, Psa 145:19, Pro 13:12, Pro 21:25, Isa 58:10, Job 17:11, Eze 24:25 and Ecc 6:2.
    nodes here: #1351949 #1141086 #1163400 #1264119 #1141085 #1163399 #1287506 #1237406 #1264373 #1145078 #1351947 #1294111 #1294130 #1319488 #1261572 #1262107 #1261610 #1264347 #1278654 #1275755 #1281282 #1248439 #1276165 #1278508 #1260798; traces #25091 #25114 #25118 #25125 #25126 #25169 #25174 #25177 #25181 #25182 #25183 #25184 #25186 #25203
    verses: 1Ki 11:37, 2Sa 23:5, 2Sa 3:21, Ecc 6:2, Eze 24:25, Isa 58:10, Isa 58:11, Jer 50:19, Job 17:11, Pro 10:24, Pro 11:23, Pro 13:12, Pro 13:19, Pro 21:25, Psa 107:30, Psa 10:17, Psa 112:10, Psa 145:16, Psa 145:19, Psa 20:4, Psa 21:2, Psa 37:4
#25212 [layer-1/group/evidence, this run] Desirable: desire as a quality of an object that draws desire toward it, or the things desired set beside wisdom; it holds in Gen 3:6, Psa 19:10, Pro 3:15, Pro 8:11, Pro 19:22 and Isa 53:2.
    nodes here: #994221 #1263531 #1278399 #1307393 #1280572 #1280584; traces #25085 #25099 #25163 #25171
    verses: Gen 3:6, Isa 53:2, Pro 19:22, Pro 3:15, Pro 8:11, Psa 19:10
#25213 [layer-1/group/evidence, this run] Longing for a person: desire directed at another person, a spouse, a beloved, a captive woman or friends far off, and at Gen 4:7 the desire of sin for Cain; it holds in Gen 3:16, Song 7:10, Psa 45:11, Deu 21:11, Phili 1:23, 1Th 2:17 and 1Th 2:8.
    nodes here: #993066 #1494055 #1497263 #1263482 #1081735 #979796 #993065 #1290189 #1497039; traces #25136 #25155 #25172 #25188 #25189 #25190 #25201
    verses: 1Th 2:17, 1Th 2:8, Deu 21:11, Gen 3:16, Gen 4:7, Phili 1:23, Psa 45:11, Song 7:10
#25214 [layer-1/group/evidence, this run] Longing for a good yet to come: desire reaching toward a good not yet had, a sight, a day, a country, life or the water of life, met or denied; it holds in Luk 10:24, Heb 12:17, Luk 17:22, Luk 22:15, Amo 5:18, Jer 17:16, Heb 11:16, Psa 34:12 and Rev 22:17.
    nodes here: #1437267 #1431409 #1433964 #1504011 #1325406 #1508411 #1514898 #1264078 #1436673 #1502956 #1389644; traces #25078 #25080 #25083 #25100 #25113 #25120 #25134 #25150 #25206
    verses: 1Pe 3:10, Amo 5:18, Heb 11:16, Heb 12:17, Jer 17:16, Luk 10:24, Luk 17:22, Luk 22:15, Luk 23:8, Psa 34:12, Rev 22:17
#25215 [layer-1/group/evidence, this run] Zeal for the good: desire as an earnest willing of what is right or of a good work, set beside doing it; it holds in 1Cor 12:31, 1Cor 14:1, 1Ti 3:1, Heb 6:11, Rom 10:1, Rom 7:18, 2Cor 8:10, 2Cor 8:11, Heb 13:18 and 2Ti 3:12.
    nodes here: #1499199 #1503926 #1478213 #1478338 #1488155 #1500128 #1488745 #1503566 #1488746 #1483265 #1483278 #1483286; traces #25102 #25132 #25139 #25144 #25147 #25198 #25199 #25200 #25202
    verses: 1Cor 12:31, 1Cor 14:1, 1Cor 14:39, 1Ti 3:1, 2Cor 8:10, 2Cor 8:11, 2Ti 3:12, Heb 13:18, Heb 6:11, Rom 10:1, Rom 7:18
#25216 [layer-1/group/evidence, this run] Own will: desire as the free choice or impulse of a person, acting as they wish and not under compulsion; it holds in Est 1:8, Deu 18:6, Jer 34:16, Jer 44:14, 1Cor 7:37, Rev 11:6, Mar 3:13, Song 6:12 and Pro 19:2.
    nodes here: #1319461 #1425251 #1233824 #1068321 #1068319 #1068322 #1482997 #1516640 #1280750 #1280751 #1319422 #1319460 #1289201; traces #25079 #25095 #25119 #25122 #25127 #25140 #25148 #25161 #25175 #25178 #25179
    verses: 1Cor 7:37, Deu 18:6, Est 1:8, Jer 34:16, Jer 44:14, Mar 3:13, Pro 19:2, Rev 11:6, Song 6:12
#25217 [layer-1/group/evidence, this run] Delight in God: desire as delight in God, his name or his ways, held or refused; it holds in Psa 73:25, Isa 26:8, 2Ch 15:15 and Job 21:14.
    nodes here: #1238012 #1264014 #1264016 #1207899 #1304303; traces #25166 #25167 #25173 #25180 #25187
    verses: 2Ch 15:15, Isa 26:8, Job 21:14, Psa 73:25
#25218 [layer-1/group/evidence, this run] Appetite: desire as a craving for food, drink or another bodily good, held by the soul, the eyes or the hungry body; it holds in Deu 12:15, Deu 14:26, Pro 23:3, Mic 7:1, Luk 16:21, Luk 5:39, Ecc 2:10 and Ecc 12:5.
    nodes here: #1434191 #1284979 #1430741 #1393833 #1284867 #1068269 #1280139 #1280155 #1068261 #1075497 #1079468; traces #25077 #25098 #25111 #25117 #25152 #25154 #25156 #25158
    verses: Deu 12:15, Deu 12:20, Deu 12:21, Deu 14:26, Ecc 12:5, Ecc 2:10, Luk 16:21, Luk 5:39, Mic 7:1, Pro 23:3, Pro 23:6
#25219 [layer-1/group/evidence, this run] A wish another supplies: desire as what one person asks or wants of another, who meets it or sets its measure; it holds in 1Ki 5:8, 1Ki 5:10, 1Ki 10:13, Est 2:13, 2Sa 19:38, Deu 18:16, Job 31:16, 1Sa 18:25, 1Sa 23:20 and Mat 15:28.
    nodes here: #1231772 #1231771 #1155309 #1163439 #1163460 #1202270 #1240892 #1163441 #1073826 #1125661 #1407335 #1131776 #1144046 #1157247; traces #25084 #25089 #25090 #25094 #25097 #25121 #25143 #25159 #25160 #25170
    verses: 1Ki 10:13, 1Ki 5:10, 1Ki 5:8, 1Ki 9:11, 1Sa 18:25, 1Sa 23:20, 2Ch 9:12, 2Sa 19:38, Deu 18:16, Est 2:13, Job 31:16, Mat 15:28
#25220 [layer-1/enrichment/evidence, this run] Wanting to do is borne out by G2309 thelo (to will, want to) and G1014 boulomai (to wish, intend) with an infinitive, as at Luk 14:28 and Act 22:30, and by H2654A chaphets (to be pleased to do) at Job 13:3 and Jer 42:22. At 1Ki 9:1 and 2Ch 8:6 the verb H2836A or H2654A stands with the noun H2837 chesheq (thing desired), so one surface carries both the act and its object. G0515 axioo (to deem fitting) at Act 28:22 adds a judgement, not a desire, and H0834A (which) at 1Ki 9:19 is a relative particle with no sense of wanting.
    nodes here: #1163424 #1163425 #1163884 #1163885 #1211828 #1211829 #1236506 #1236674 #1335685 #1431099 #1435785 #1438515 #1439743 #1462070 #1467659 #1467877 #1468247 #1483510 #1490488 #1490579 #1498571 #1498753 #1498825; traces #25208
    verses: 1Cor 14:35, 1Ki 9:1, 1Ki 9:19, 1Ti 1:7, 1Ti 2:8, 1Ti 5:11, 2Ch 8:6, Act 22:30, Act 23:28, Act 24:27, Act 28:22, Gal 4:21, Gal 6:13, Jer 42:22, Job 13:3, Job 33:32, Luk 10:29, Luk 14:28, Luk 23:20, Luk 8:20
#25221 [layer-1/enrichment/evidence, this run] The willing of God is borne out by H2654A chaphets, whose range names a sub-sense of God, at Hos 6:6, by G2309 thelo at Mat 9:13, Heb 10:5 and 1Ti 2:4, and by G1014 boulomai at Heb 6:17. At Psa 132:13 and Psa 68:16 the Hebrew verbs H0183 avah and H2530A chamad, whose ranges name craving and coveting, are used of God choosing a dwelling; the lexicon gives them no separate divine sense, so there the sense rests on the verse.
    nodes here: #1240746 #1263505 #1263518 #1263571 #1386335 #1410189 #1411906 #1412801 #1454895 #1474616 #1499236 #1502533 #1502541 #1503824; traces #25209
    verses: 1Ti 2:4, Heb 10:5, Heb 10:8, Heb 6:17, Hos 6:6, Job 23:13, Joh 17:24, Mat 12:7, Mat 27:43, Mat 9:13, Psa 132:13, Psa 132:14, Psa 68:16, Rom 9:22
#25222 [layer-1/enrichment/evidence, this run] Wrong craving is borne out by G1939 epithymia, whose range sets coveting and lusting apart for contexts of sin, at Gal 5:16, Jam 1:14 and Col 3:5, by G1937 epithymeo at Gal 5:17 and Jam 4:2, by G1938 (one who desires) at 1Cor 10:6, and by H8378 taavah, whose range has a bad sense, at Psa 10:3. The Hebrew H0183 avah at Deu 5:21 and Pro 24:1 and H2530A chamad at Pro 6:25 are neutral in the lexicon and take their wrongness from the verse. G2307 thelema at Eph 2:3 and H5315L, H5315G nephesh at Exo 15:9 and Psa 35:25 give the bearer of the craving; G4561 sarx (flesh) at Jude 7 and H5921A (upon) at Psa 10:3 carry no sense of desiring in the lexicon.
    nodes here: #1005420 #1071309 #1248502 #1248503 #1255199 #1260330 #1276606 #1278340 #1280166 #1280182 #1281289 #1307342 #1393530 #1420476 #1454286 #1475365 #1483259 #1490413 #1490612 #1491023 #1491913 #1492999 #1495871 #1499203 #1499215 #1506396 #1506775 #1506795 #1509559 #1509573 #1510189 #1510192 #1510699 #1512255 #1512352; traces #25210
    verses: 1Cor 10:6, 1Jo 2:16, 1Jo 2:17, 1Ti 6:9, 2Pe 1:4, 2Pe 3:3, Col 3:5, Deu 5:21, Eph 2:3, Eph 4:22, Exo 15:9, Gal 5:16, Gal 5:17, Gal 5:24, Isa 1:29, Jam 1:14, Jam 1:15, Jam 4:2, Joh 8:44, Jude 16, Jude 7, Mar 4:19, Mic 7:3, Pro 13:2, Pro 18:1, Pro 21:10, Pro 24:1, Pro 6:25, Psa 10:3, Psa 140:8, Psa 35:25, Rom 13:14
#25223 [layer-1/enrichment/evidence, this run] Desire met or withheld is borne out by H8378 taavah (desire, thing desired) at Psa 21:2, Pro 13:12 and Pro 21:25, H7522 ratson at Psa 145:19, H2656 chephets (desire, longing) at 2Sa 23:5 and Psa 107:30, and H5315L nephesh as appetite at Isa 58:10. Several codes reach desire by figure: H4862 mishalah (request, petition) at Psa 37:4, H4180 morash (possession) at Job 17:11, H4853A massa (that toward which the soul lifts itself) at Eze 24:25 and H3824 levav (heart, with inclination of will in its range) at Psa 20:4. H0834A and H0853 are particles with no sense of desire.
    nodes here: #1141085 #1141086 #1145078 #1163399 #1163400 #1237406 #1248439 #1260798 #1261572 #1261610 #1262107 #1264119 #1264347 #1264373 #1275755 #1276165 #1278508 #1278654 #1281282 #1287506 #1294111 #1294130 #1319488 #1351947 #1351949; traces #25211
    verses: 1Ki 11:37, 2Sa 23:5, 2Sa 3:21, Ecc 6:2, Eze 24:25, Isa 58:10, Isa 58:11, Jer 50:19, Job 17:11, Pro 10:24, Pro 11:23, Pro 13:12, Pro 13:19, Pro 21:25, Psa 107:30, Psa 10:17, Psa 112:10, Psa 145:16, Psa 145:19, Psa 20:4, Psa 21:2, Psa 37:4
#25224 [layer-1/enrichment/evidence, this run] Desirable is borne out by H2530A chamad in the Niphal, to be desirable, at Gen 3:6 and Psa 19:10, with the Qal at Isa 53:2 for a desire denied; by H2656 chephets in its sub-sense of what one takes delight in at Pro 3:15 and Pro 8:11; and by H8378 taavah as the thing desired at Pro 19:22. The three codes name the object desired, not the one who desires.
    nodes here: #994221 #1263531 #1278399 #1280572 #1280584 #1307393; traces #25212
    verses: Gen 3:6, Isa 53:2, Pro 19:22, Pro 3:15, Pro 8:11, Psa 19:10
#25225 [layer-1/enrichment/evidence, this run] Longing for a person is borne out by H8669 teshuqah, whose range names the desire of man for woman and of woman for man, at Gen 3:16 and Song 7:10, and the desire of a beast to devour, which fits sin at Gen 4:7; by H2836A chashaq (to be attached to) at Deu 21:11; H0183 avah at Psa 45:11; G2442 homeiromai (to long for) at 1Th 2:8; and G1939 epithymia in its proper sense at Phili 1:23 and 1Th 2:17. H0413 (toward) at Gen 4:7 marks the direction and has no sense of desire.
    nodes here: #979796 #993065 #993066 #1081735 #1263482 #1290189 #1494055 #1497039 #1497263; traces #25213
    verses: 1Th 2:17, 1Th 2:8, Deu 21:11, Gen 3:16, Gen 4:7, Phili 1:23, Psa 45:11, Song 7:10
#25226 [layer-1/enrichment/evidence, this run] Longing for a good yet to come is borne out by G1937 epithymeo (to long for) at Luk 17:22 and Luk 22:15, G3713 orego in the middle (to stretch oneself toward) at Heb 11:16, H0183 avah (wait longingly) at Amo 5:18 and Jer 17:16, and H2655 chaphets (desiring) at Psa 34:12. G2309 thelo at Luk 10:24, Heb 12:17 and Rev 22:17 gives a plain wish, which its range calls an unimpassioned act of the will; the longing there comes from the verse.
    nodes here: #1264078 #1325406 #1389644 #1431409 #1433964 #1436673 #1437267 #1502956 #1504011 #1508411 #1514898; traces #25214
    verses: 1Pe 3:10, Amo 5:18, Heb 11:16, Heb 12:17, Jer 17:16, Luk 10:24, Luk 17:22, Luk 22:15, Luk 23:8, Psa 34:12, Rev 22:17
#25227 [layer-1/enrichment/evidence, this run] Zeal for the good is borne out by G2206 zeloo (to be earnest, eager) at 1Cor 12:31 and 1Cor 14:1, G2107 eudokia (goodwill, good purpose) at Rom 10:1, G1937 epithymeo at 1Ti 3:1 and Heb 6:11, where its range of earnest desire applies, and G2309 thelo as the willing beside the doing at Rom 7:18 and 2Cor 8:10. G2532 kai (and) at 2Cor 8:11 is a connective with no sense of desire.
    nodes here: #1478213 #1478338 #1483265 #1483278 #1483286 #1488155 #1488745 #1488746 #1499199 #1500128 #1503566 #1503926; traces #25215
    verses: 1Cor 12:31, 1Cor 14:1, 1Cor 14:39, 1Ti 3:1, 2Cor 8:10, 2Cor 8:11, 2Ti 3:12, Heb 13:18, Heb 6:11, Rom 10:1, Rom 7:18
#25228 [layer-1/enrichment/evidence, this run] Own will is borne out by H7522 ratson, whose range names self-will, at Est 1:8, G2307 thelema (resolve, decision) at 1Cor 7:37, H0185 avvah (will, not necessarily evil) at Deu 18:6 and G2309 thelo at Mar 3:13 and Rev 11:6. H5315L and H5315J nephesh, with activity of the will in their range, give the soul as the one who wills at Jer 34:16, Song 6:12 and Pro 19:2. H0853, H1571 and H3605 are particles or quantifiers with no sense of willing.
    nodes here: #1068319 #1068321 #1068322 #1233824 #1280750 #1280751 #1289201 #1319422 #1319460 #1319461 #1425251 #1482997 #1516640; traces #25216
    verses: 1Cor 7:37, Deu 18:6, Est 1:8, Jer 34:16, Jer 44:14, Mar 3:13, Pro 19:2, Rev 11:6, Song 6:12
#25229 [layer-1/enrichment/evidence, this run] Delight in God is borne out by H2654A chaphets (to delight in, take pleasure in) at Psa 73:25 and Job 21:14, H8378 taavah, whose range names the longings of the heart, at Isa 26:8, and H7522 ratson (goodwill, desire) at 2Ch 15:15. H3808 lo (not) at Psa 73:25 is a negator with no sense of delight; it limits the delight to God.
    nodes here: #1207899 #1238012 #1264014 #1264016 #1304303; traces #25217
    verses: 2Ch 15:15, Isa 26:8, Job 21:14, Psa 73:25
#25230 [layer-1/enrichment/evidence, this run] Appetite is borne out by H0183 avah, whose Piel range names craving food and drink, at Deu 14:26, Mic 7:1 and Pro 23:3, by H0185 avvah at Deu 12:15, G1937 epithymeo at Luk 16:21, and H0035 aviyonah, a caper-berry that stimulates desire, at Ecc 12:5, where the lexicon names a plant and the ESV its effect. H7592 shaal (to ask) at Ecc 2:10 and G2309 thelo at Luk 5:39 reach appetite through the verse, not the lexicon.
    nodes here: #1068261 #1068269 #1075497 #1079468 #1280139 #1280155 #1284867 #1284979 #1393833 #1430741 #1434191; traces #25218
    verses: Deu 12:15, Deu 12:20, Deu 12:21, Deu 14:26, Ecc 12:5, Ecc 2:10, Luk 16:21, Luk 5:39, Mic 7:1, Pro 23:3, Pro 23:6
#25231 [layer-1/enrichment/evidence, this run] A wish another supplies is borne out by H2656 chephets (desire, longing) at 1Ki 5:8, 1Ki 10:13 and Job 31:16, H0185 avvah at 1Sa 23:20 and G2309 thelo at Mat 15:28. Other codes name the asking or choosing rather than desire: H7592 shaal (to ask) at Deu 18:16, H0559 amar (to say) at Est 2:13 and H0977 bachar (to choose) at 2Sa 19:38, while H0834A and H3605 are a particle and a quantifier with no sense of desire.
    nodes here: #1073826 #1125661 #1131776 #1144046 #1155309 #1157247 #1163439 #1163441 #1163460 #1202270 #1231771 #1231772 #1240892 #1407335; traces #25219
    verses: 1Ki 10:13, 1Ki 5:10, 1Ki 5:8, 1Ki 9:11, 1Sa 18:25, 1Sa 23:20, 2Ch 9:12, 2Sa 19:38, Deu 18:16, Est 2:13, Job 31:16, Mat 15:28
#375 [verse-reading/tightly-related/evidence, this run] In Heb 6:11 hope (G1680) is the end toward which the earnestness (G4710) is directed, the earnestness the writer desires (G1937) the readers to show; the desire belongs to the writer, and the earnestness and hope to the readers.
    nodes here: #1503931 #1503926 #1503929 #1503934 #1503929 #1503929; traces #370
    verses: Heb 6:11
#9918 [verse-reading/not-related-to-meaningful-word/evidence, this run] In Heb 6:11 the writer states his desire that each reader show the same earnestness until the end; the desire is put to the readers as an exhortation.
    nodes here: #1503926
    verses: Heb 6:11
#12521 [strand-reading/key-statement/evidence, this run] The will word also carries wanting to know and stated wishes: desiring to know the real reason or the charge (Act 22:30; 23:28), wishing to know what things mean (Act 17:20), wanting to hear the man (Act 25:22), and refusing to be judge (Act 18:15). Paul states wishes in teaching: that the men pray without anger (1Ti 2:8), that younger widows marry, as some have strayed after Satan (1Ti 5:14-15), that Titus insist so believers devote themselves to good works (Tit 3:8), that the readers know (Phili 1:12), to come so that joy is complete (2Jo 12), and to remind (Jude 5); some of these wishes carry their reason.
    nodes here: #1462070 #1467659 #1498571 #1498571 #1498577 #1498579 #1498582 #1498584; 22 elsewhere
    verses: 1Ti 2:8, Act 22:30, Act 23:28
#12583 [prior-capture/party/evidence, this run] What God does toward those who fear him, by verse: steadfast love (Psa 103:11, 17); compassion as a father (Psa 103:13); his friendship (Psa 25:14); instruction (Psa 25:12); his eye on them (Psa 33:18); his angel encamping around them (Psa 34:7); no lack (Psa 34:9); food (Psa 111:5); fulfilling their desire and hearing their cry (Psa 145:19); taking pleasure in them (Psa 147:11); goodness stored up (Psa 31:19); salvation near (Psa 85:9); a banner (Psa 60:4); a heritage (Psa 61:5); a book of remembrance (Mal 3:16); the sun of righteousness rising (Mal 4:2).
    nodes here: #1262107 #1262108 #1262110 #1262111; 25 elsewhere
    verses: Psa 145:19
#15546 [prior-capture/statement/evidence, this run] Lazarus is laid at the gate of the rich man, covered with sores, and longs to be fed from what drops from his table (Luk 16:20-21), while the rich man feasts in luxury day by day (16:19); after death their places are reversed (16:22-26).
    nodes here: #1434191; 5 elsewhere
    verses: Luk 16:21
#15738 [prior-capture/use/evidence, this run] G1185 (deleazō) supplies the operative image for the deliberate pole: baiting a hook. Enticement works by appeal to his own desire (Jas 1:14) or sensual passions (2 Pet 2:18), that is, it succeeds through the target's own appetite, not force.
    nodes here: #1506393 #1506396
    verses: Jam 1:14
#15948 [prior-capture/statement/evidence, this run] In Pro 19:2, Isa 56:11 and Song 6:12 the nephesh word stands beside a want of knowing: desire said to be without knowledge, an appetite in shepherds said to have no understanding, and a desire that acted before the speaker was aware.
    nodes here: #1280751 #1280754 #1280756 #1289200 #1289201 #1280756; 9 elsewhere
    verses: Pro 19:2, Song 6:12
#16241 [prior-capture/statement/evidence, this run] Petition = the heart's desire: "he will give you the desires [*petitions*] of your heart" (Psa 37:4); "my heart's desire and prayer to God" (Rom 10:1).
    nodes here: #1264373 #1264377 #1478213 #1478215
    verses: Psa 37:4, Rom 10:1
#16450 [prior-capture/statement/evidence, this run] Heart: "my heart shall rejoice in your salvation" (Psa 13:5; 1Sa 2:1); "with the heart one believes … and is saved" (Rom 10:10); "my heart's desire … that they may be saved" (Rom 10:1).
    nodes here: #1478213 #1478222; 9 elsewhere
    verses: Rom 10:1
#16610 [prior-capture/statement/evidence, this run] Soul: "who does not lift up his soul to what is false" (Psa 24:4); "whoever guards his soul will keep far from them [the crooked]" (Pro 22:5); "putting to death souls who should not die and keeping alive souls who should not live, by your lying" (Eze 13:19) — lies that kill and keep alive souls; "A truthful witness saves lives" (Pro 14:25); "the desire [*nephesh*] of the treacherous is for violence" (Pro 13:2)
    nodes here: #1276606 #1276608 #1276609; 21 elsewhere
    verses: Pro 13:2
#16798 [prior-capture/statement/evidence, this run] The soul's "burden" is its desire. "the delight of their eyes and their soul's desire [*the lifting up of their soul*]" (Eze 24:25). [lexical] *maśśāʾ* H4853 is both "burden" and "that to which the soul lifts itself". The noun for a load is the noun for longing.
    nodes here: #1351942 #1351947
    verses: Eze 24:25
#16842 [prior-capture/statement/evidence, this run] 6.3 Flesh and justification: "by works of the law no human being [*flesh*] will be justified" (Rom 3:20; Gal 2:16); "God has done what the law, weakened by the flesh, could not do … in the likeness of sinful flesh … he condemned sin in the flesh" (Rom 8:3); "manifested in the flesh, vindicated by the Spirit" (1Ti 3:16) [U]; "you were justified in the name of the Lord Jesus Christ and by the Spirit of our God" (1Co 6:11) [D1]; "unnatural desire [*other flesh*] … undergoing a punishment of eternal fire" (Jude 7); [Claude reading] Within this cluster *flesh* means three things: all humanity, which cannot be justified; the place where sin is condemned; and Christ's own flesh, which is vindicated by the Spirit. This extends Batch G §7 (flesh valued by circumstance).
    nodes here: #1512352 #1512356; 26 elsewhere
    verses: Jude 7
#16996 [prior-capture/statement/evidence, this run] Data notes: Jer 4:19 I writhe in pain is tagged H3176G to wait (M68); the Kethiv and Qere allow yahal, wait, or hul, writhe [lexical; verify], and the ESV follows hul. 2Sa 18:14 waste time and heart of Absalom (literal heart; M68). Psa 58:2 deal out and Psa 78:50 made a path are tagged to envy (H6424 palas, weigh or level; M28). Pro 9:4, 16 turn in here (M11); Luk 4:1, 14 returned (travel, M11). High places taken away beside heart wholly true (1Ki 15:14; 2Ch 15:17; 20:33; 17:6; M11). Jon 1:4 the ship threatened, thought, to break up (H2803 devise, M64), a lexical curiosity. Lev 7:18 credited; Exo 35:35 and 36:8 designer and skillfully (M64), which tie back to wise of heart as skill (Batch B 2.1). Col 2:1 face and Gal 1:16 anyone (G4561 flesh behind idioms). Job 7:5 my skin hardens (literal body; M75). Flesh is meat and nephesh is appetite in the Deuteronomy meat laws (Deu 12:15, 20-21; 14:26): because you crave meat renders your nephesh desires (d0/d1); here nephesh is plainly appetite, kept in 1.1. Distance note: positions are in original-language word order [verify]; d0 means one token carries both tags (Deu 12:20 crave as nephesh and desire; 2Pe 2:10 lust as flesh and desire).
    nodes here: #1079459 #1079467 #1068247 #1068260 #1075495 #1068268 #1068261 #1068251 #1068255; 26 elsewhere
    verses: Deu 12:20
#16997 [prior-capture/statement/evidence, this run] Plain appetite: "because you crave meat [*your soul desires*], you may eat meat whenever you desire" (Deu 12:20, d0); "whatever your appetite craves" (Deu 14:26); "as much as you desire" (Deu 12:15, 21); "if the man said … take as much as you wish [*your soul desires*]" (1Sa 2:16)
    nodes here: #1079467 #1079468 #1075495 #1075497; 2 elsewhere
    verses: Deu 12:15, Deu 12:21
#17001 [prior-capture/statement/evidence, this run] Soul-desire as rule and scope: "reign over all that your soul desires" (1Ki 11:37; 2Sa 3:21 "all that your heart [*nephesh*] desires"); "according to all your heart's [*nephesh*] desire" (1Sa 23:20).
    nodes here: #1163395 #1163398 #1163399 #1141081 #1141084 #1141085 #1131776 #1163398
    verses: 1Ki 11:37, 1Sa 23:20, 2Sa 3:21
#17009 [prior-capture/statement/evidence, this run] Desire governed in the heart: "firmly established in his heart … having his desire under control … determined this in his heart" (1Co 7:37).
    nodes here: #1482988 #1482990 #1482997 #1482998 #1483004
    verses: 1Cor 7:37
#17010 [prior-capture/statement/evidence, this run] Heart present, body absent: "torn away from you … in person not in heart, we endeavored … with great desire to see you" (1Th 2:17).
    nodes here: #1497249 #1497258 #1497259 #1497263 #1497249 #1497249 #1497259
    verses: 1Th 2:17
#17013 [prior-capture/statement/evidence, this run] Conscience as disposed: "you are disposed [*willing*] to go … without raising any question on the ground of conscience" (1Co 10:27); "a clear conscience, desiring to act honorably" (Heb 13:18).
    nodes here: #1503564 #1503565 #1503566; 2 elsewhere
    verses: Heb 13:18
#17041 [prior-capture/statement/evidence, this run] Desire without knowledge: "Desire [*nephesh*] without knowledge is not good" (Pro 19:2; Batch B §1.5).
    nodes here: #1280751 #1280754 #1280756 #1280756
    verses: Pro 19:2
#17046 [prior-capture/statement/evidence, this run] God desires and does: "What he [*his nephesh*] desires, that he does" (Job 23:13).
    nodes here: #1240743 #1240746
    verses: Job 23:13
#17080 [prior-capture/statement/evidence, this run] Toward the Spirit: "eager to maintain the unity of the Spirit" (Eph 4:3) [D2]; "earnestly desire the spiritual gifts" (1Co 14:1).
    nodes here: #1483278 #1483279
    verses: 1Cor 14:1
#17096 [prior-capture/statement/evidence, this run] 6.1 The soul waits and hopes: "I wait for the Lord, my soul waits, and in his word I hope" (Psa 130:5); "Our soul waits for the Lord" (Psa 33:20); "For God alone, O my soul, wait in silence, for my hope is from him" (Psa 62:5); "My soul longs for your salvation; I hope in your word" (Psa 119:81); "we wait for you; your name … the desire of our soul" (Isa 26:8); "The Lord is good to those who wait for him, to the soul who seeks him" (Lam 3:25); "your hope will not be cut off" — wisdom "to your soul" (Pro 24:14)
    nodes here: #1304295 #1304303 #1304305 #1304305; 29 elsewhere
    verses: Isa 26:8
#17106 [prior-capture/statement/evidence, this run] 7.1 Seeking the Lord with heart and soul: "you will find him, if you search after him with all your heart and with all your soul" (Deu 4:29); "a covenant to seek the Lord … with all their heart and with all their soul" (2Ch 15:12); "sworn with all their heart … sought him with their whole desire" (2Ch 15:15); "You will seek me and find me, when you seek me with all your heart" (Jer 29:13); "With my whole heart I seek you" (Psa 119:10); "who seek him with their whole heart" (Psa 119:2); "he sought the Lord with all his heart" (2Ch 22:9); "seeking his God, he did with all his heart" (2Ch 31:21)
    nodes here: #1207893 #1207894 #1207899; 21 elsewhere
    verses: 2Ch 15:15
#17238 [prior-capture/statement/evidence, this run] f. Feeling: *Joy and gladness:* 1Ki 8:66; Pro 15:13, 15; 27:9, 11; Psa 4:7; 13:5; 16:9; 19:8; 28:7; 33:21; Zep 3:14; Joh 16:22.; *Merriment with wine:* Est 1:10; 2Sa 13:28; Rut 3:7; Judg 16:25; 19:6, 22.; *Sorrow and anguish:* Neh 2:2; Rom 9:2; 2Co 2:4; Joh 16:6; Psa 13:2; 55:4; Lam 1:20; 5:15.; *Fear and melting:* Gen 42:28; 1Sa 28:5; Deu 20:3, 8; Jos 7:5; Isa 7:2; 13:7; 21:4; 35:4; Jer 4:9; Nah 2:10.; *Courage:* Psa 27:14; 31:24; 2Sa 7:27; 17:10; Eze 22:14; Amo 2:16; Psa 76:5; plus the NT compounds "take heart" (Mat 9:2, 22; 14:27; Mar 6:50; 10:49; Joh 16:33; Act 23:11) and "lose heart" (Luk 18:1; 2Co 4:1, 16; Eph 3:13; Gal 6:9; 2Th 3:13).; *Desire:* "the desires of your heart" (Psa 37:4); "heart's desire" (Psa 21:2; 20:4; Rom 10:1).; *Love, attachment, contempt, hate:*; "the king's heart went out to Absalom" (2Sa 14:1); "my heart goes out to the commanders" (Judg 5:9); "your heart is not with me" (Judg 16:15); "I hold you in my heart" (Phili 1:7); "you are in our hearts, to die together and to live together" (2Co 7:3); "despised him in her heart" (2Sa 6:16); "You shall not hate your brother in your heart" (Lev 19:17); *Grief felt in the heart as physical pain:* "My anguish, my anguish! I writhe in pain! Oh the walls of my heart! My heart is beating wildly" (Jer 4:19); "My heart throbs" (Psa 38:10); "my heart is like wax; it is melted within my breast" (Psa 22:14).
    nodes here: #1264373 #1264377 #1264347 #1478213; 50 elsewhere
    verses: Psa 21:2, Psa 37:4, Rom 10:1
#17408 [prior-capture/statement/evidence, this run] The commandment names what belongs to the neighbour: house, wife and anything else of his (Exo 20:17). Deuteronomy uses two verbs, covet for the wife and desire for the house and the rest (Deu 5:21).
    nodes here: #1071303 #1071309; 2 elsewhere
    verses: Deu 5:21
#17415 [prior-capture/statement/evidence, this run] Is followed: *"grumblers, malcontents, following their own sinful desires"* (Jude 16); *"scoffers … following their own sinful desires"*, who ask *"Where is the promise of his coming?"* (2Pe 3:3–4)
    nodes here: #1512255 #1509573
    verses: 2Pe 3:3, Jude 16
#17418 [prior-capture/statement/evidence, this run] Deceives: *"your old self … corrupt through deceitful desires"* (Eph 4:22)
    nodes here: #1492996 #1492998 #1492999
    verses: Eph 4:22
#17422 [prior-capture/statement/evidence, this run] Is inherited: *"your will is to do your father's desires"* (Joh 8:44)
    nodes here: #1454283 #1454286
    verses: Joh 8:44
#17437 [prior-capture/statement/evidence, this run] In Song 2:3 the bride sits with great delight in the shade of the beloved and finds his fruit sweet to her taste, in Song 5:16 she calls him desirable and names him beloved and friend, and in Psa 45:10-11 the desire of the king for the beauty of the bride follows the call to forget her people and her father house. In these verses the one desired is pictured through shade and taste, and the desire of the king comes after a house is left.
    nodes here: #1263480 #1263482; 2 elsewhere
    verses: Psa 45:11
#17439 [prior-capture/statement/evidence, this run] The case of the captive woman begins with seeing: the man sees a beautiful woman among the captives and becomes attached to her, to take her as wife (Deu 21:11); its end is the case where he no longer delights in her (21:14).
    nodes here: #1081735; 1 elsewhere
    verses: Deu 21:11
#17451 [prior-capture/statement/evidence, this run] Desire set against its counterparts in Proverbs: the dread of the wicked against the granted desire of the righteous (Pro 10:24); the man who isolates himself seeks his own desire against sound judgment (Pro 18:1); the desiring that fills the day against the righteous who gives without holding back (Pro 21:26); and scoffers delighting in their scoffing (Pro 1:22).
    nodes here: #1278650 #1278651 #1278654 #1278657 #1281288 #1281289 #1281294; 3 elsewhere
    verses: Pro 10:24, Pro 18:1
#17480 [prior-capture/statement/evidence, this run] Across Rom 15:20, 1Th 4:11 and 1Ti 3:1 the aspiring the verses name is set on aims that run against what a love of honour would seek: in Rom 15:20 preaching where Christ has not yet been named, in 1Th 4:11 a quiet life given to one's own affairs and the work of one's hands, in 1Ti 3:1 the task of overseer, which the verse calls noble. I read these aims as unexpected for ambition.
    nodes here: #1499197 #1499199 #1499200 #1499197; 4 elsewhere
    verses: 1Ti 3:1
#17550 [prior-capture/statement/evidence, this run] Pro 8:11 has the same shape as Pro 3:15, which group F placed in 10.6 *Precious*: what you desire measures wisdom's worth. Under the guide, both belong to the M16 read-back.
    nodes here: #1280578 #1280584 #1280565 #1280572
    verses: Pro 3:15, Pro 8:11
#17555 [prior-capture/statement/evidence, this run] Giving freely, or serving, measured by another's wish: Gen 20:15 (Abimelech's land); 2Sa 19:18 (doing the king's pleasure); 1Ki 10:13 and 2Ch 9:12 (all that she desired; 1Ki 10:13 is already in 10.6 *Precious*, placed by the queen's giving)
    nodes here: #1155299 #1155309 #1202260 #1202270 #1202280 #1155322; 2 elsewhere
    verses: 1Ki 10:13, 2Ch 9:12
#17642 [prior-capture/statement/evidence, this run] To justify another: "speak, for I desire to justify you" (Job 33:32), Elihu, "to bring back his soul from the pit" (33:30).
    nodes here: #1236672 #1236674 #1236676 #1236672
    verses: Job 33:32
#17691 [prior-capture/statement/evidence, this run] In 1Th 2:17-18 the eager effort to come back to the Thessalonians is said to have been blocked again and again, and the one who blocked it is named as Satan.
    nodes here: #1497259 #1497263
    verses: 1Th 2:17
#17696 [prior-capture/statement/evidence, this run] Jesus speaks his will to the Father, that those given him be with him where he is and see his glory (Joh 17:24); the will rests on the love of the Father before the foundation of the world.
    nodes here: #1454895 #1454910 #1454915 #1454918 #1454918 #1454918
    verses: Joh 17:24
#17697 [prior-capture/statement/evidence, this run] Jesus goes up on the mountain and calls to him the ones he wills; they come, and he appoints twelve to be with him (Mar 3:13-14): his willing is the ground of the call.
    nodes here: #1425248 #1425251
    verses: Mar 3:13
#17800 [prior-capture/statement/evidence, this run] At Pro 3:15 wisdom is weighed against the things a person desires, not against jewels alone: the scale holds the wants of the person on its other side.
    nodes here: #1280572
    verses: Pro 3:15
#17855 [prior-capture/statement/evidence, this run] At Psa 112:10 the wicked man sees the honour given the righteous, is angry, gnashes his teeth and melts away, and his desire perishes; the verse names no envy.
    nodes here: #1248432 #1248434 #1248439 #1248440
    verses: Psa 112:10
#17863 [prior-capture/statement/evidence, this run] At Rom 9:22-23 the will of God to show his wrath and make his power known stands with his long patience toward vessels of wrath, together in one question that begins What if.
    nodes here: #1474616 #1474618 #1474622 #1474626 #1474631 #1474622 #1474622 #1474622; 3 elsewhere
    verses: Rom 9:22
#18267 [prior-capture/statement/evidence, this run] "Die" and "death" (H4191, H4194, G0599, G2288) move between: the body's end ("and he died", Gen 5); a sentence passed by people ("shall surely be put to death", Lev 20); a judgement from God (Gen 38:7; 2Sa 6:7); the end of a way taken ("its end is the way to death", Pro 14:12); something that happens inside a living person ("sin came alive and I died", Rom 7:9; "abides in death", 1Jo 3:14; Nabal's heart, 1Sa 25:37); a power that reigns, holds and is destroyed (Rom 5:14; Act 2:24; 1Cor 15:26); a death undergone on purpose ("died to sin", Rom 6:2; "I died to the law", Gal 2:19); a death that belongs to the Lord ("if we die, we die to the Lord", Rom 14:8); What differs is what produces the death and who acts in it. The verses name sin (Rom 5:12; Jam 1:15), vexation and jealousy (Job 5:2), the sluggard's desire (Pro 21:25), God (Deu 32:39) and Christ, who "tastes death for everyone" (Heb 2:9). The word stays the same. *(R: the grouping is mine; each verse names its own cause.)*
    nodes here: #1506795 #1506798 #1506803 #1278508 #1278509; 21 elsewhere
    verses: Jam 1:15, Pro 21:25
#18993 [prior-capture/statement/evidence, this run] The person rules. *"he who rules his spirit"* (Pro 16:32); *"you must rule over it"* (Gen 4:7); *"having his desire under control"* (1Cor 7:37); *"I will not be dominated by anything"* (1Cor 6:12).
    nodes here: #993065 #993070 #1482997 #1482998; 3 elsewhere
    verses: 1Cor 7:37, Gen 4:7
#19472 [prior-capture/statement/evidence, this run] Paired: named alongside the choosing as a parallel act (10): Refuse: Isa 7:15, Isa 7:16; Reject: Job 34:33; Know: Job 34:4 (*"Let us choose what is right; let us know among ourselves what is good"*), Job 34:33; Envy: Pro 3:31 (*"Do not envy … and do not choose"*); Desire: Isa 1:29 (*"the oaks that you desired … the gardens that you have chosen"*); The soul's delight: Isa 66:3 (*"These have chosen their own ways, and their soul delights in their abominations"*); Hold fast: Isa 56:4 (*"who choose the things that please me and hold fast my covenant"*); Take care: Job 36:21
    nodes here: #1307342 #1307348; 28 elsewhere
    verses: Isa 1:29
#19476 [prior-capture/statement/evidence, this run] Setting: happens at the chosen place (6): Rejoice: Deu 12:18, Deu 16:11, Deu 16:15; Desire: Deu 12:21; *"Be careful to do"*: Deu 17:10
    nodes here: #1075497; 4 elsewhere
    verses: Deu 12:21
#19659 [prior-capture/statement/evidence, this run] Choosing goes with desire and delight. It is paired with *"desired"* (1:29) and with the soul’s delight (66:3). In Isa 66 the delight word is the same on both sides, so the choice is a question of whose delight governs it.
    nodes here: #1307342; 1 elsewhere
    verses: Isa 1:29
#19835 [prior-capture/statement/evidence, this run] H0977 bachar (to choose) is the ordinary verb of choosing, and the ESV renders it in several ways: choose; desire at 2Sa 19:38; to be chosen in the sense of preferred at Pro 16:16. The same verb is used of the Lord choosing the place for his name (Deu 12:5, 14) and of his answering choice at Isa 66:4.
    nodes here: #1144046; 5 elsewhere
    verses: 2Sa 19:38
#19845 [prior-capture/statement/evidence, this run] Desire and delight. Choosing comes paired with desire: *"the oaks that you desired … the gardens that you have chosen"* (Isa 1:29). It comes with the soul's delight: *"These have chosen their own ways, and their soul delights in their abominations"* (Isa 66:3).
    nodes here: #1307342 #1307348 #1307348; 8 elsewhere
    verses: Isa 1:29
#19848 [prior-capture/statement/evidence, this run] Preferring. To choose can be to weigh one good against another and set it above: *"How much better to get wisdom than gold! To get understanding is to be chosen rather than silver"* (Pro 16:16). Proverbs 3 sets the weighing against all desire: *"nothing you desire can compare with her"* (3:15).
    nodes here: #1280572; 6 elsewhere
    verses: Pro 3:15
#19958 [prior-capture/statement/evidence, this run] Desire.; The soul's desire for food is given room away from the chosen place (Deu 12:21).; The soul's whole desire draws a Levite to the chosen place (Deu 18:6).; The soul delights in its own abominations, beside a wrong choice (Isa 66:3, §2a).; *Why:* what the desire is turned toward. The same words for the soul's desire are used for meat in the towns and for the Levite's coming. The verses allow both. What the soul delights in decides the third.
    nodes here: #1075497; 3 elsewhere
    verses: Deu 12:21
#20126 [prior-capture/statement/evidence, this run] God's will (route A, for 13.1): *"Of his own will he brought us forth"* (Jam 1:18); *"not wishing that any should perish"* (2Pe 3:9); *"when God desired to show more convincingly … the unchangeable character of his purpose"* (Heb 6:17), where will and purpose stand in one sentence; *"who can resist his will?"* (Rom 9:19); the Spirit *"apportions to each one individually as he wills"* (1Co 12:11)
    nodes here: #1503824 #1503831
    verses: Heb 6:17
#20184 [prior-capture/statement/evidence, this run] Wanting to know. *"desiring to know the real reason"* (Act 22:30; 23:28); *"We wish to know therefore what these things mean"* (Act 17:20); *"I would like to hear the man myself"* (Act 25:22); Daniel, *"I desired to know the truth about the fourth beast"* (Dan 7:19).
    nodes here: #1462070 #1462071 #1462072 #1467659 #1467660 #1462072; 6 elsewhere
    verses: Act 22:30, Act 23:28
#20210 [prior-capture/statement/evidence, this run] At Heb 6:17 the desiring of God (boulomai, to will) is joined to his purpose (boule, plan): he wills to show the heirs that this purpose cannot change.
    nodes here: #1503824 #1503831
    verses: Heb 6:17
#20258 [prior-capture/statement/evidence, this run] Deuteronomy 18:6: "and he may come when he desires": Two choosings stand in the passage. First the tribe: *"For the Lord your God has chosen him out of all your tribes to stand and minister in the name of the Lord, him and his sons for all time"* (v5). Then the place: a Levite living in any town *"may come when he desires—to the place that the Lord will choose, and ministers in the name of the Lord his God, like all his fellow Levites"* (v6–7).; "When he desires" is literally "with all the desire of his soul": *kol* (all; H3605) with *ʾawwāh* (desire; H0185) and *nepeš* (*soul: appetite*; H5315L). It is the same desire of the soul that is given room for meat in Deu 12:20–21. Here it is turned toward the chosen place.; The Levite has no land: *"They shall have no inheritance among their brothers; the Lord is their inheritance, as he promised them"* (v2). The law secures his share when he comes: *"then he may have equal portions to eat"* (v8).
    nodes here: #1068247 #1068261 #1075497 #1068251 #1068255; 2 elsewhere
    verses: Deu 12:20, Deu 12:21
#20266 [prior-capture/statement/evidence, this run] Away from the place: the soul's desire for food, given room because the place is far (Deu 12:20–21)
    nodes here: #1068261 #1075497
    verses: Deu 12:20, Deu 12:21
#20476 [prior-capture/statement/evidence, this run] At Eph 2:3 the mind has wills of its own beside those of the flesh: the former life carried out what flesh and mind willed.
    nodes here: #1491911 #1491913 #1491916 #1491914 #1491911 #1491914
    verses: Eph 2:3
#20566 [prior-capture/statement/evidence, this run] *dianoia* | The mind given wholly to love God · the mind hostile · the mind darkened because of hardness of heart · the mind's desires, "children of wrath" · proud in the thoughts of their hearts · laws written on minds · minds prepared · a sincere mind stirred · understanding given | Mat 22:37; Mar 12:30; Luk 10:27 · Col 1:21 · Eph 4:18 · Eph 2:3 · Luk 1:51 · Heb 8:10; 10:16 · 1Pe 1:13 · 2Pe 3:1 · 1Jo 5:20 | Eph 4:18 states the causal direction: "darkened in their understanding … due to their hardness of heart." The heart's state changes the mind's character (S). Eph 2:3 links the mind's desires to wrath (anger strand)
    nodes here: #1491913 #1491916 #1491921; 27 elsewhere
    verses: Eph 2:3
#21119 [Analysis_phase_1/statement/evidence, this run] The speaker recalls the assembly at Horeb while speaking of the prophet to come (Deu 18:15-16).
    nodes here: #1073826 #1073841 #1073848 #1073860 #1073848 #1073848
    verses: Deu 18:16
#21124 [Analysis_phase_1/link/evidence, this run] They asked at Horeb; they said let us not hear or see; they gave their dying as the reason.
    nodes here: #1073826 #1073841 #1073848 #1073860 #1073848 #1073848
    verses: Deu 18:16
#21125 [Analysis_phase_1/link/evidence, this run] The voice and the fire are what they fear will bring death: his presence is too much for them.
    nodes here: #1073826 #1073841 #1073848 #1073860 #1073848 #1073848
    verses: Deu 18:16
#23187 [layer-2/pairing/evidence, this run] In Act 28:22 desire (G0515) stands seven words before with regard to: the leaders desire to hear Paul's views, and the link names the sect spoken against.
    nodes here: #1468254 #1468247; traces #22889
    verses: Act 28:22
#23453 [layer-2/pairing/evidence, this run] In 1Sa 18:25 Saul says the king desires only a bride-price of foreskins, while he thinks to make David fall by the Philistines: the stated desire covers the thought. In 1Ch 28:9 Solomon is to serve with a willing mind, for the Lord understands every plan and thought. In 2Sa 14:17 and 2Ki 7:12 will is the future of the quoted thought.
    nodes here: #1125678 #1125661; 7 elsewhere; traces #22905 #22906 #22910
    verses: 1Sa 18:25
#23749 [layer-2/pairing/evidence, this run] In Psa 10:3 desires (desire) stands right after boasts and is its object, the desires of his soul: what the wicked boasts of is his own craving.
    nodes here: #1248500 #1248501 #1248502 #1248503; traces #23683
    verses: Psa 10:3
#23751 [layer-2/pairing/evidence, this run] In Gal 6:13 desire (desire) stands four words before boast: the circumcision of others is what they want, and the boast in their flesh is its purpose.
    nodes here: #1490492 #1490488; traces #23683
    verses: Gal 6:13
#23752 [layer-2/pairing/evidence, this run] In Jude 16 desires (desire) stands three words before boasters, in the preceding clause: following their own sinful desires is listed with the inflated speech.
    nodes here: #1512258 #1512259 #1512255; traces #23686
    verses: Jude 16
#24011 [layer-2/pairing/evidence, this run] In 1Th 2:17 'desire' (epithymia, G1939) qualified by 'great' goes with endeavored in a prepositional phrase, naming what went with the effort to see the readers.
    nodes here: #1497259 #1497263; traces #23951
    verses: 1Th 2:17
#24163 [layer-2/pairing/evidence, this run] In Exo 15:9 'desire' (nephesh, H5315L) is the enemy's, which is to have its fill of them: it stands in the same boast as I will pursue and overtake.
    nodes here: #1005416 #1005420; traces #24108
    verses: Exo 15:9
#24164 [layer-2/pairing/evidence, this run] In 1Cor 14:1 'earnestly desire' (zeloo, G2206) is the second command after 'Pursue love', with the spiritual gifts as its object.
    nodes here: #1483275 #1483278; traces #24110
    verses: 1Cor 14:1
#24166 [layer-2/pairing/evidence, this run] In Jude 7 'desire' (sarx, G4561, flesh) is what the cities went after, flesh that is other, rendered unnatural desire.
    nodes here: #1512349 #1512350 #1512352; traces #24111
    verses: Jude 7
#24594 [layer-2/pairing/evidence, this run] In 1Ti 6:9 two desire words frame temptation: boulomai (wish), four words before, is the participle naming who falls, and epithumia (desires), eight words after, stands third in the row of things fallen into and is the subject of plunge.
    nodes here: #1499207 #1499203 #1499215; traces #24551
    verses: 1Ti 6:9
#24595 [layer-2/pairing/evidence, this run] In Jam 1:14 desire (epithumia), six words after tempted, is the agent by hupo of lured and enticed, qualified by own. The WordNet control for this row pairs tempt with entice and its forms, a pairing inside this collection, which this verse shows beside desire.
    nodes here: #1506390 #1506396; traces #24553
    verses: Jam 1:14
#24731 [layer-2/pairing/evidence, this run] In Jam 1:14 desire (epithumia), three words after enticed, is the agent by hupo: the bait that takes the person is his own desire. The WordNet control pairs entice with tempt, a pairing inside this collection, which this verse shows.
    nodes here: #1506393 #1506396; traces #24664
    verses: Jam 1:14
#25076 [lexical/term/evidence, this run] Heb 6:17: boulomai (to will, purpose) as a present deponent participle with an infinitive, God as the one who wills: he intends to show the heirs that his purpose cannot change; the willing and the purpose (boule, plan) stand in one clause.
    nodes here: #1503824
    verses: Heb 6:17
#25077 [lexical/term/evidence, this run] Luk 16:21: epithymeo (to long for) as a present participle with an infinitive of being fed: Lazarus, laid at the gate, longs for the scraps from the table of the rich man; a bodily hunger directed at food.
    nodes here: #1434191
    verses: Luk 16:21
#25078 [lexical/term/evidence, this run] Luk 22:15: epithymeo (to long for) in the aorist, first person, with an infinitive: Jesus speaks of his own longing to eat the Passover with the disciples before he suffers; the ESV renders it earnestly desired, marking the longing as intense.
    nodes here: #1437267
    verses: Luk 22:15
#25079 [lexical/term/evidence, this run] Mar 3:13: thelo (to will) in the imperfect with persons as its object: Jesus calls to himself the ones he wills, and they come; the willing here is a choosing of persons.
    nodes here: #1425251
    verses: Mar 3:13
#25080 [lexical/term/evidence, this run] Luk 10:24, Luk 23:8 and Heb 12:17: thelo (to wish) with an infinitive of seeing or inheriting, a wish for what is not yet had: the prophets and kings did not see, Herod had wished for a long time to see Jesus, and Esau, wishing to inherit the blessing, was rejected.
    nodes here: #1431409 #1433964 #1504011
    verses: Heb 12:17, Luk 10:24, Luk 23:8
#25081 [lexical/term/evidence, this run] Heb 10:5 and Heb 10:8: thelo (to will, take pleasure in) in the aorist, second person, negated, said to God of sacrifices and offerings; at 10:8 it is paired with taking pleasure, so the willing is the approval of an offering.
    nodes here: #1502533 #1502541
    verses: Heb 10:5, Heb 10:8
#25082 [lexical/term/evidence, this run] Psa 132:13-14: avah (to desire) in the Piel perfect with God as subject and Zion as object: God desires Zion as his dwelling, set in parallel with chosen at 132:13 and with resting and dwelling at 132:14.
    nodes here: #1263505 #1263518
    verses: Psa 132:13, Psa 132:14
#25083 [lexical/term/evidence, this run] Jer 17:16: avah (to long for) in the Hithpael perfect, negated: the prophet states before God that he has not longed for the day of sickness; the reflexive stem presents the act as a longing of the self.
    nodes here: #1325406
    verses: Jer 17:16
#25084 [lexical/face/evidence, this run] Est 2:13: amar (to say) in the Qal imperfect, third person feminine: what the young woman named or asked for was given her to take to the king; the ESV renders the verb of saying as desired, so the English hides that her desire is a spoken request.
    nodes here: #1231771
    verses: Est 2:13
#25085 [lexical/term/evidence, this run] Gen 3:6 and Psa 19:10: chamad (to desire) as a Niphal participle: the object is described as desirable, the tree for making one wise and what the psalm praises above gold; no subject does the desiring in the clause.
    nodes here: #994221 #1263531
    verses: Gen 3:6, Psa 19:10
#25086 [lexical/term/evidence, this run] Psa 68:16: chamad (to desire) in the Qal perfect with God as subject: God desires the mount for his abode, and the many-peaked mountain looks on it with hatred.
    nodes here: #1263571
    verses: Psa 68:16
#25087 [lexical/term/evidence, this run] Isa 1:29: chamad (to desire) in the Qal perfect, second person plural: the people desired the oaks, set in parallel with the gardens they chose; the desire ends in shame and blushing.
    nodes here: #1307342
    verses: Isa 1:29
#25088 [lexical/term/evidence, this run] 1Ki 9:1: chaphets (to delight in, be pleased to do) in the Qal perfect with Solomon as subject and building as its aim; the ESV folds this verb and the noun chesheq (desire) into the one English word desired.
    nodes here: #1163425
    verses: 1Ki 9:1
#25089 [lexical/term/evidence, this run] 1Ki 5:10, 1Ki 9:11, 1Ki 10:13 and 2Ch 9:12: chephets (delight, desire) as a noun in construct with a suffix: the desire of the receiver sets the measure of what is supplied, Hiram to Solomon and Solomon to the queen of Sheba; the ESV renders the noun as a verb.
    nodes here: #1163439 #1163460 #1155309 #1202270
    verses: 1Ki 10:13, 1Ki 5:10, 1Ki 9:11, 2Ch 9:12
#25090 [lexical/term/evidence, this run] Job 31:16: chephets (desire) in construct with the poor: in his oath Job denies withholding what the poor desired, so their desire is what he owes to supply.
    nodes here: #1240892
    verses: Job 31:16
#25091 [lexical/term/evidence, this run] Psa 107:30: chephets (desire) in construct with haven: the haven of their desire is the harbour the sailors long for, to which he brings them; the ESV renders the noun as the adjective desired.
    nodes here: #1264119
    verses: Psa 107:30
#25092 [lexical/term/evidence, this run] 1Ki 9:19 and 2Ch 8:6: chashaq (to be attached to, long for) in the Qal perfect with Solomon as subject and building as its aim; at 2Ch 8:6 it stands with its own noun chesheq (desire) under the one English word desired.
    nodes here: #1163884 #1211828
    verses: 1Ki 9:19, 2Ch 8:6
#25093 [lexical/term/evidence, this run] 1Ki 9:1 and 2Ch 8:6: chesheq (desire, thing desired) as a noun in construct with Solomon: his desire names the building he set out to do; its verb is chaphets at 1Ki 9:1 and chashaq at 2Ch 8:6, and the ESV renders noun and verb together as desired.
    nodes here: #1163424 #1211829
    verses: 1Ki 9:1, 2Ch 8:6
#25094 [lexical/face/evidence, this run] 1Ki 5:10: kol (the sum, entirety) in construct before chephets (desire): it gives the extent of the desire Hiram met; it is a quantifier with no sense of desiring of its own.
    nodes here: #1163441
    verses: 1Ki 5:10
#25095 [lexical/term/evidence, this run] Est 1:8: ratson (pleasure, will) as a noun in construct with man: the guests drink according to their own will under an edict of no compulsion; the ESV renders the noun as the verb desired.
    nodes here: #1233824
    verses: Est 1:8
#25096 [lexical/data-error/evidence, this run] 1Ki 5:10: the English word desired is stored on kol (H3605, the sum), a quantifier, while the noun of desire in the clause is chephets (H2656); the surface is placed on a code that does not carry it.
    nodes here: #1163441
    verses: 1Ki 5:10
#25097 [lexical/term/evidence, this run] Deu 18:16: shaal (to ask) in the Qal perfect, second person: the people asked of the Lord at Horeb, and the request is the plea quoted after it, not to hear his voice or see the fire again; the ESV renders the asking as desired.
    nodes here: #1073826
    verses: Deu 18:16
#25098 [lexical/face/evidence, this run] Ecc 2:10: shaal (to ask) in the Qal perfect with eyes as its subject: what the eyes asked for the speaker did not keep from them; the asking is given to the eyes as the seat of craving, and the ESV renders it as desired.
    nodes here: #1284979
    verses: Ecc 2:10
#25099 [lexical/term/evidence, this run] Pro 19:22: taavah (desire) as a noun in construct with man: the ESV reads it as what is looked for in a man, steadfast love; the construct can also be read as the desire a man himself has. I read the ESV sense, since the second half sets the poor man above the liar.
    nodes here: #1278399
    verses: Pro 19:22
#25100 [lexical/term/evidence, this run] 1Pe 3:10: thelo (to wish) as a present participle with an infinitive of loving life: the one who wants to love life and see good days is told to keep his tongue from evil; the wish is the condition the command answers.
    nodes here: #1508411
    verses: 1Pe 3:10
#25101 [lexical/term/evidence, this run] Gal 5:17: epithymeo (to long for) in the present, third person, with the flesh as subject and the Spirit as what it longs against; the ESV renders the verb as a noun, desires, and the clause sets the two as opposed.
    nodes here: #1491023
    verses: Gal 5:17
#25102 [lexical/term/evidence, this run] 1Ti 3:1: epithymeo (to long for) in the present, third person, with a noble task as object: the man who reaches for the office of overseer longs for good work; the longing is approved.
    nodes here: #1499199
    verses: 1Ti 3:1
#25103 [lexical/term/evidence, this run] Rom 13:14, Gal 5:16, Gal 5:24 and 1Jo 2:16: epithymia (desire) as the desires belonging to the flesh: they are not to be gratified or provided for, and for those of Christ they are crucified with the passions.
    nodes here: #1475365 #1490612 #1490413 #1510189
    verses: 1Jo 2:16, Gal 5:16, Gal 5:24, Rom 13:14
#25104 [lexical/term/evidence, this run] 1Jo 2:16 and 1Jo 2:17: epithymia (desire) as the desire of the eyes and the desire of the world: it is from the world and not from the Father, and passes away with the world.
    nodes here: #1510192 #1510699
    verses: 1Jo 2:16, 1Jo 2:17
#25105 [lexical/term/evidence, this run] Mar 4:19: epithymia (desire) in the plural, desires for other things, set beside the cares of the world and the deceit of riches: they enter in and choke the word, so it bears no fruit.
    nodes here: #1420476
    verses: Mar 4:19
#25106 [lexical/term/evidence, this run] Joh 8:44: epithymia (desire) as the desires of the devil, named the father of the hearers: their will is to do his desires, so the desire of another is taken up as what they will.
    nodes here: #1454286
    verses: Joh 8:44
#25107 [lexical/term/evidence, this run] Eph 4:22 and 1Ti 6:9: epithymia (desire) qualified as deceitful, or as senseless and harmful: the old self is corrupt through such desires, and those who want to be rich fall into them and are plunged into ruin.
    nodes here: #1492999 #1499215
    verses: 1Ti 6:9, Eph 4:22
#25108 [lexical/term/evidence, this run] 2Pe 3:3 and Jude 16: epithymia (desire) as the own desires that scoffers and grumblers follow: the desires are the path they walk by, and the English sinful marks them as wrong.
    nodes here: #1509573 #1512255
    verses: 2Pe 3:3, Jude 16
#25109 [lexical/term/evidence, this run] Eph 2:3: thelema (will) in the plural as what was carried out, belonging to the flesh and to the mind: the former life was the doing of what flesh and mind willed; the ESV renders the plural of will as desires.
    nodes here: #1491913
    verses: Eph 2:3
#25110 [lexical/term/evidence, this run] Mat 27:43: thelo (to want, take pleasure in) in the present with a person as object, in the words of the mockers: let God deliver him if God wants him; the willing is favour toward the one trusted.
    nodes here: #1411906
    verses: Mat 27:43
#25111 [lexical/term/evidence, this run] Luk 5:39: thelo (to want) in the present: the one who has drunk the old wine does not want the new, and says the old is good; the wanting is a preference formed by taste.
    nodes here: #1430741
    verses: Luk 5:39
#25112 [lexical/term/evidence, this run] 1Ti 2:4: thelo (to will) in the present with God as subject and an infinitive of being saved: God wills that people be saved and come to knowledge of the truth.
    nodes here: #1499236
    verses: 1Ti 2:4
#25113 [lexical/term/evidence, this run] Rev 22:17: thelo (to wish) as a present participle: the one who wishes is invited to take the water of life without price; the wish is the condition of the taking, beside thirst.
    nodes here: #1514898
    verses: Rev 22:17
#25114 [lexical/term/evidence, this run] 2Sa 3:21 and 1Ki 11:37: avah (to desire) in the Piel imperfect, third person feminine, its subject the soul: the reign promised reaches as far as the soul desires; at 2Sa 3:21 the ESV renders the soul as heart.
    nodes here: #1141085 #1163399
    verses: 1Ki 11:37, 2Sa 3:21
#25115 [lexical/term/evidence, this run] Job 23:13: avah (to desire) in the Piel perfect, third person feminine, the soul of God as subject: what he desires he does, and no one turns him back.
    nodes here: #1240746
    verses: Job 23:13
#25116 [lexical/term/evidence, this run] Pro 21:10: avah (to desire) in the Piel perfect with the soul of the wicked as subject and evil as object; the neighbour finds no mercy in his eyes.
    nodes here: #1278340
    verses: Pro 21:10
#25117 [lexical/term/evidence, this run] Mic 7:1: avah (to desire) in the Piel perfect, third person feminine, my soul as subject: the soul desires the first-ripe fig, and there is no cluster to eat; the desire is for food that is not there.
    nodes here: #1393833
    verses: Mic 7:1
#25118 [lexical/term/evidence, this run] Ecc 6:2: avah (to desire) in the Hithpael imperfect: the man given wealth and honour lacks nothing he desires, and still the power to enjoy it is withheld and a stranger enjoys it; the desire is met in goods and not in enjoyment.
    nodes here: #1287506
    verses: Ecc 6:2
#25119 [lexical/term/evidence, this run] Deu 18:6: avvah (desire) as a noun in construct with the soul: the Levite may come to the chosen place with the desire of his soul; his coming is left to his own wish, which the ESV renders when he desires.
    nodes here: #1068321
    verses: Deu 18:6
#25120 [lexical/term/evidence, this run] Psa 34:12: chaphets (delighting in) as an adjective with life as its object, in parallel with loving many days: the psalm asks who wants life, and the want aims at seeing good.
    nodes here: #1264078
    verses: Psa 34:12
#25121 [lexical/term/evidence, this run] 1Sa 18:25: chephets (delight, desire) as a noun in a clause of no desire save one: the king wants no bride-price but a hundred foreskins; the stated wish covers the plan to make David fall.
    nodes here: #1125661
    verses: 1Sa 18:25
#25122 [lexical/face/evidence, this run] Deu 18:6: kol (the sum, entirety) in construct before avvah (desire): it gives the extent of the desire with which the Levite comes; it is a quantifier with no sense of desiring of its own.
    nodes here: #1068319
    verses: Deu 18:6
#25123 [lexical/data-error/evidence, this run] Deu 18:6: the English word desires is stored on kol (H3605, the sum), a quantifier, while the noun of desire in the clause is avvah (H0185); the surface is placed on a code that does not carry it.
    nodes here: #1068319
    verses: Deu 18:6
#25124 [lexical/term/evidence, this run] Psa 140:8: maavay (desire) as a plural noun in construct with the wicked: the psalmist asks the Lord not to grant their desires, set in parallel with not furthering their evil plot.
    nodes here: #1260330
    verses: Psa 140:8
#25125 [lexical/face/evidence, this run] Job 17:11: morash (possession) as a plural noun in construct with my heart: what the heart holds as its own is broken off with the plans as the days pass; the ESV renders the possessions as desires, so the English hides the sense of holding.
    nodes here: #1237406
    verses: Job 17:11
#25126 [lexical/term/evidence, this run] Psa 37:4: mishalah (request, petition) as a plural noun in construct with your heart: the Lord gives the petitions of the heart to the one who delights in him; the ESV renders the petitions as desires.
    nodes here: #1264373
    verses: Psa 37:4
#25127 [lexical/term/evidence, this run] Deu 18:6: nephesh (soul: appetite) in construct after avvah (desire): the desire is that of his soul, the seat of the wish with which the Levite comes; the ESV folds soul and desire into the one word desires.
    nodes here: #1068322
    verses: Deu 18:6
#25128 [lexical/term/evidence, this run] Psa 10:3: taavah (desire) as a noun in construct with his soul: the wicked boasts of the desire of his soul, and the greedy man curses the Lord; the desire is a thing to boast of.
    nodes here: #1248502
    verses: Psa 10:3
#25129 [lexical/face/evidence, this run] Act 28:22: axioo (to deem fitting) in the present, first person plural, with an infinitive of hearing: the Jews of Rome think it right to hear the views of Paul; the ESV renders the judging as desire, so the English hides that the wish is a judgement of what is fitting.
    nodes here: #1468247
    verses: Act 28:22
#25130 [lexical/term/evidence, this run] 1Ti 2:8: boulomai (to will) in the present, first person, Paul as subject: his willed direction is that the men pray with holy hands lifted, free of anger and quarrelling.
    nodes here: #1498571
    verses: 1Ti 2:8
#25131 [lexical/term/evidence, this run] 1Ti 6:9: boulomai (to want) as a present participle with an infinitive of being rich: those who want to be rich fall into temptation and a snare; the wanting is the first step of their fall.
    nodes here: #1499203
    verses: 1Ti 6:9
#25132 [lexical/term/evidence, this run] Heb 6:11: epithymeo (to long for) in the present, first person plural, the writer as subject, with an infinitive clause: the writer longs that the readers show the same earnestness toward full assurance of hope to the end; the present gives it as a held stance toward the good of others, not a single act.
    nodes here: #1503926
    verses: Heb 6:11
#25133 [lexical/term/evidence, this run] Jam 4:2: epithymeo (to long for) in the present, second person plural, with no object named: the readers desire and do not have, and so they murder; the unmet desire is set beside coveting that cannot obtain and leads to fighting.
    nodes here: #1506775
    verses: Jam 4:2
#25134 [lexical/term/evidence, this run] Luk 17:22: epithymeo (to long for) in the future, second person plural, with an infinitive of seeing: Jesus foretells that the disciples will long for a day of the Son of Man and not be given the sight; the longing is foretold as unmet.
    nodes here: #1436673
    verses: Luk 17:22
#25135 [lexical/term/evidence, this run] 1Cor 10:6: epithymetes (one who desires) as a plural noun with evil as its object: the readers are not to be desirers of evil as Israel was; the ESV renders the person-noun as a verb.
    nodes here: #1483259
    verses: 1Cor 10:6
#25136 [lexical/term/evidence, this run] Phili 1:23 and 1Th 2:17: epithymia (desire) as a longing for the presence of another, to depart and be with Christ, or to see the church face to face; the longing is approved, and at 1Th 2:17 it is great.
    nodes here: #1494055 #1497263
    verses: 1Th 2:17, Phili 1:23
#25137 [lexical/term/evidence, this run] Col 3:5: epithymia (desire) qualified as evil, in a list with sexual immorality, impurity, passion and covetousness: it is of what is earthly in the readers and is to be put to death.
    nodes here: #1495871
    verses: Col 3:5
#25138 [lexical/term/evidence, this run] Jam 1:14-15: epithymia (desire) as the own desire of a person: it lures and entices him, and when it has conceived it gives birth to sin, and sin brings forth death; the desire is pictured as a mother.
    nodes here: #1506396 #1506795
    verses: Jam 1:14, Jam 1:15
#25139 [lexical/term/evidence, this run] Rom 10:1: eudokia (goodwill, good pleasure) as a noun joined to prayer: the goodwill of the heart of Paul for Israel is that they be saved; the ESV renders the goodwill as desire.
    nodes here: #1478213
    verses: Rom 10:1
#25140 [lexical/term/evidence, this run] 1Cor 7:37: thelema (will) in the genitive after authority: the man has authority over his own will and has decided in his heart to keep his betrothed; the ESV renders it as having his desire under control.
    nodes here: #1482997
    verses: 1Cor 7:37
#25141 [lexical/term/evidence, this run] Mat 9:13 and Mat 12:7: thelo (to will, take pleasure in) in the present, first person, God speaking in the quoted word: he wills mercy and not sacrifice; Jesus sends the hearers to learn it, and lacking it they condemned the guiltless.
    nodes here: #1410189 #1412801
    verses: Mat 12:7, Mat 9:13
#25142 [lexical/term/evidence, this run] Joh 17:24: thelo (to will) in the present, first person, Jesus speaking to the Father: he wills that those given him be with him and see his glory; the will is spoken as a request grounded in the love of the Father.
    nodes here: #1454895
    verses: Joh 17:24
#25143 [lexical/term/evidence, this run] Mat 15:28: thelo (to want) in the present, second person: Jesus grants the woman what she wants because her faith is great, and her daughter is healed.
    nodes here: #1407335
    verses: Mat 15:28
#25144 [lexical/term/evidence, this run] Rom 7:18 and 2Cor 8:10: thelo (to will) as an infinitive used as a noun, the willing, set beside doing: at Rom 7:18 the willing of the right is present without the power to carry it out; at 2Cor 8:10 the readers began the willing a year ago together with the doing.
    nodes here: #1478338 #1488155
    verses: 2Cor 8:10, Rom 7:18
#25145 [lexical/term/evidence, this run] Gal 4:21 and Gal 6:13: thelo (to want) with an infinitive bound to the law: some want to be under the law, and others want the readers circumcised so as to boast; Paul answers each wanting with a rebuke.
    nodes here: #1490579 #1490488
    verses: Gal 4:21, Gal 6:13
#25146 [lexical/term/evidence, this run] 1Cor 14:35: thelo (to want) in the present with an infinitive of learning: what the women want to learn they are to ask at home; the wish to learn is given its place.
    nodes here: #1483510
    verses: 1Cor 14:35
#25147 [lexical/term/evidence, this run] 2Ti 3:12: thelo (to want) as a present participle with an infinitive of living a godly life in Christ: those who want this will be persecuted; the wanting meets opposition.
    nodes here: #1500128
    verses: 2Ti 3:12
#25148 [lexical/term/evidence, this run] Rev 11:6: thelo (to will) in the aorist subjunctive after as often as: the two witnesses strike the earth with plagues when they will; the willing is the free use of power given them for the days of their prophesying.
    nodes here: #1516640
    verses: Rev 11:6
#25149 [lexical/term/evidence, this run] 1Ti 5:11: thelo (to want) in the present with an infinitive of marrying: the younger widows come to want marriage once their passions pull them from Christ; the wanting follows the pull of the passions.
    nodes here: #1498753
    verses: 1Ti 5:11
#25150 [lexical/term/evidence, this run] Heb 11:16: orego (to reach for, aspire) in the present middle, third person plural: the faithful reach out for a better, heavenly country, and God owns them as theirs for it; the middle shows the subjects stretching themselves toward it.
    nodes here: #1502956
    verses: Heb 11:16
#25151 [lexical/face/evidence, this run] Jude 7: sarx (flesh) in the genitive, the other flesh that Sodom and Gomorrah went after: the ESV renders the pursuit of flesh as pursuing unnatural desire, so the English hides the bodily word.
    nodes here: #1512352
    verses: Jude 7
#25152 [lexical/face/evidence, this run] Ecc 12:5: aviyonah (caper-berry, a stimulant of appetite) as a noun in a picture of old age: the caper-berry fails as man goes to his eternal home; the ESV renders the plant by its effect, desire, so the English hides the figure.
    nodes here: #1284867
    verses: Ecc 12:5
#25153 [lexical/term/evidence, this run] Deu 5:21: avah (to desire) in the Hithpael imperfect, negated, in the commandment: the hearer is not to crave the house, field, servants or animals of his neighbour; the verb stands beside covet, which is used for the wife.
    nodes here: #1071309
    verses: Deu 5:21
#25154 [lexical/term/evidence, this run] Deu 14:26: avah (to desire) in the Piel imperfect, third person feminine, the soul as subject: the money of the tithe may buy what the soul desires, oxen, sheep, wine or strong drink, to be eaten with rejoicing before the Lord; the desire is allowed.
    nodes here: #1068269
    verses: Deu 14:26
#25155 [lexical/term/evidence, this run] Psa 45:11: avah (to desire) in the Hithpael imperfect with the king as subject and the beauty of the bride as object; she is told to bow to him as her lord.
    nodes here: #1263482
    verses: Psa 45:11
#25156 [lexical/term/evidence, this run] Pro 23:3 and Pro 23:6: avah (to desire) in the Hithpael, negated, with the delicacies of a ruler or a stingy man as object: the hearer is not to crave them, for they are deceptive food.
    nodes here: #1280139 #1280155
    verses: Pro 23:3, Pro 23:6
#25157 [lexical/term/evidence, this run] Pro 24:1: avah (to desire) in the Hithpael, negated, with an infinitive of being with evil men, in parallel with not envying them: the craving is for their company.
    nodes here: #1280166
    verses: Pro 24:1
#25158 [lexical/term/evidence, this run] Deu 12:15, Deu 12:20 and Deu 12:21: avvah (desire) as a noun in construct with the soul: meat may be killed and eaten in the towns as the desire of the soul asks, away from the chosen place; the desire is allowed within the blessing given.
    nodes here: #1079468 #1068261 #1075497
    verses: Deu 12:15, Deu 12:20, Deu 12:21
#25159 [lexical/term/evidence, this run] 1Sa 23:20: avvah (desire) as a noun in construct with the soul of the king: the Ziphites invite Saul to come down as his soul desires, and offer to hand David over; the desire is the wish of Saul to seize him.
    nodes here: #1131776
    verses: 1Sa 23:20
#25160 [lexical/term/evidence, this run] 2Sa 19:38: bachar (to choose) in the Qal imperfect, second person: the king lets Barzillai choose what he will ask and promises to do it; the ESV renders the choosing as desire.
    nodes here: #1144046
    verses: 2Sa 19:38
#25161 [lexical/face/evidence, this run] Pro 19:2: gam (also, even) as a particle opening the proverb; it carries no sense of desiring of its own, and the ESV word Desire stands for the soul that lacks knowledge.
    nodes here: #1280750
    verses: Pro 19:2
#25162 [lexical/term/evidence, this run] Pro 6:25: chamad (to desire) in the Qal jussive, negated, with the beauty of the adulteress as object and the heart as its seat: the son is not to desire her, nor be captured by her eyelashes.
    nodes here: #1280182
    verses: Pro 6:25
#25163 [lexical/term/evidence, this run] Isa 53:2: chamad (to desire) in the Qal, first person plural, with the servant as object: he had no form, majesty or beauty that would draw the onlookers to desire him; the desire is denied for lack of anything to see.
    nodes here: #1307393
    verses: Isa 53:2
#25164 [lexical/data-error/evidence, this run] Pro 19:2: the English word Desire is stored on gam (H1571, also), a particle, while the word the ESV renders Desire is the soul of the clause; the surface is placed on a code that does not carry it.
    nodes here: #1280750
    verses: Pro 19:2
#25165 [lexical/term/evidence, this run] Job 13:3, Job 33:32 and Jer 42:22: chaphets (to be pleased to do) in the Qal with an infinitive: Job wants to argue his case with God, Elihu wants to justify Job, and the remnant want to go and live in Egypt; the verb names a set wish to act.
    nodes here: #1236506 #1236674 #1335685
    verses: Jer 42:22, Job 13:3, Job 33:32
#25166 [lexical/term/evidence, this run] Job 21:14: chaphets (to delight in) in the Qal perfect, first person plural, negated, with the knowledge of the ways of God as object: the wicked tell God to depart and refuse delight in knowing his ways.
    nodes here: #1238012
    verses: Job 21:14
#25167 [lexical/term/evidence, this run] Psa 73:25: chaphets (to delight in) in the Qal perfect, first person, negated, with God as the one beside whom it seeks no other: the psalmist finds no delight on earth beside God, as he has no one in heaven but him.
    nodes here: #1264014
    verses: Psa 73:25
#25168 [lexical/term/evidence, this run] Hos 6:6: chaphets (to delight in) in the Qal perfect, first person, God speaking: he delights in steadfast love and the knowledge of God rather than sacrifice and burnt offerings; the verb ranks one offering above another.
    nodes here: #1386335
    verses: Hos 6:6
#25169 [lexical/term/evidence, this run] 2Sa 23:5: chephets (delight, desire) as a noun with help or salvation, in the last words of David: he trusts God to make his desire grow under the everlasting covenant.
    nodes here: #1145078
    verses: 2Sa 23:5
#25170 [lexical/term/evidence, this run] 1Ki 5:8: chephets (desire) as a noun in construct with a suffix: Hiram is ready to do what Solomon desires in cedar and cypress; the desire of the asker sets the measure of the service.
    nodes here: #1157247
    verses: 1Ki 5:8
#25171 [lexical/term/evidence, this run] Pro 3:15 and Pro 8:11: chephets (thing desired) as a plural noun: the things a person desires cannot be weighed against wisdom; the noun names the objects of desire set on the scale.
    nodes here: #1280572 #1280584
    verses: Pro 3:15, Pro 8:11
#25172 [lexical/term/evidence, this run] Deu 21:11: chashaq (to be attached to) in the Qal perfect with a consecutive sense, second person, after seeing: the man who sees a beautiful captive becomes attached to her and would take her as wife; the attachment follows the sight.
    nodes here: #1081735
    verses: Deu 21:11
#25173 [lexical/face/evidence, this run] Psa 73:25: lo (not) as the negator of chaphets (delight): it denies delight in anything on earth beside God, so the negation makes the desire of the psalmist exclusive.
    nodes here: #1264016
    verses: Psa 73:25
#25174 [lexical/face/evidence, this run] Eze 24:25: massa (burden, lifting) as a noun in construct with their soul: what the soul lifts itself toward is named beside the delight of the eyes, and is taken from them with their sons and daughters; the ESV renders the lifting as desire, so the English hides the image.
    nodes here: #1351947
    verses: Eze 24:25
#25175 [lexical/face/evidence, this run] Pro 19:2: nephesh (soul, person) as the subject of the proverb: a soul without knowledge is not good, and haste misses the way; the ESV renders the soul as Desire, reading it as the appetite of the person.
    nodes here: #1280751
    verses: Pro 19:2
#25176 [lexical/term/evidence, this run] Exo 15:9, Pro 13:2 and Mic 7:3: nephesh (soul: appetite) as an appetite for harm: the enemy says his appetite will have its fill of Israel, the appetite of the treacherous is for violence, and the great man speaks out the evil craving of his soul.
    nodes here: #1005420 #1276606 #1393530
    verses: Exo 15:9, Mic 7:3, Pro 13:2
#25177 [lexical/term/evidence, this run] Isa 58:10, Isa 58:11 and Jer 50:19: nephesh (soul: appetite) as an appetite that is satisfied: the hearer is to satisfy the appetite of the afflicted, the Lord will satisfy the appetite of the hearer in scorched places, and the appetite of Israel will be satisfied in its pasture.
    nodes here: #1294111 #1294130 #1319488
    verses: Isa 58:10, Isa 58:11, Jer 50:19
#25178 [lexical/term/evidence, this run] Jer 34:16 and Jer 44:14: nephesh (soul: appetite) as the will of persons: the slaves were set free according to their own will and then taken back, and the remnant in Egypt long to return to Judah and will not.
    nodes here: #1319422 #1319460
    verses: Jer 34:16, Jer 44:14
#25179 [lexical/term/evidence, this run] Song 6:12: nephesh (soul: appetite) as the subject that places the speaker among the chariots before she knew it; the soul acts ahead of awareness. I read the line as obscure, and the ESV desire as one reading of it.
    nodes here: #1289201
    verses: Song 6:12
#25180 [lexical/term/evidence, this run] 2Ch 15:15: ratson (will, goodwill) as a noun with a suffix, set in parallel with the heart: Judah sought the Lord with their entire will after the oath, and he was found by them.
    nodes here: #1207899
    verses: 2Ch 15:15
#25181 [lexical/term/evidence, this run] Psa 145:16 and Psa 145:19: ratson (favour, desire) as what God satisfies or fulfils: his open hand satisfies the living with favour, and he fulfils the desire of those who fear him, hears their cry and saves them.
    nodes here: #1261572 #1262107
    verses: Psa 145:16, Psa 145:19
#25182 [lexical/term/evidence, this run] Psa 10:17, Psa 21:2 and Pro 10:24: taavah (desire) in construct as a desire that the Lord hears or grants: the desire of the afflicted is heard and their heart strengthened, the king is given the desire of his heart, and the desire of the righteous is granted.
    nodes here: #1261610 #1264347 #1278654
    verses: Pro 10:24, Psa 10:17, Psa 21:2
#25183 [lexical/term/evidence, this run] Pro 13:12 and Pro 13:19: taavah (desire) as a desire that comes to pass: it is a tree of life against the sickness of deferred hope, and it is sweet to the soul.
    nodes here: #1281282 #1275755
    verses: Pro 13:12, Pro 13:19
#25184 [lexical/term/evidence, this run] Pro 11:23 and Psa 112:10: taavah (desire) judged by where it ends: the desire of the righteous ends in good, and the desire of the wicked perishes as he melts away in anger.
    nodes here: #1276165 #1248439
    verses: Pro 11:23, Psa 112:10
#25185 [lexical/term/evidence, this run] Pro 18:1: taavah (desire) as what the man who isolates himself seeks for his own sake; the seeking breaks out against sound judgment.
    nodes here: #1281289
    verses: Pro 18:1
#25186 [lexical/term/evidence, this run] Pro 21:25: taavah (desire) in construct with the sluggard: his desire kills him because his hands refuse to work; the desire without labour is deadly.
    nodes here: #1278508
    verses: Pro 21:25
#25187 [lexical/term/evidence, this run] Isa 26:8: taavah (desire) in construct with our soul: the name and remembrance of the Lord are what the soul desires, as the people wait for him in the path of his judgments.
    nodes here: #1304303
    verses: Isa 26:8
#25188 [lexical/term/evidence, this run] Gen 3:16: teshuqah (desire, longing) in construct with a suffix, the desire of the woman turned toward her husband, followed by his rule over her, in the words spoken after the fall.
    nodes here: #979796
    verses: Gen 3:16
#25189 [lexical/term/evidence, this run] Gen 4:7: teshuqah (desire, longing) with sin as its owner, pictured crouching at the door: its desire is aimed at Cain, and he is told he must rule over it.
    nodes here: #993065
    verses: Gen 4:7
#25190 [lexical/term/evidence, this run] Song 7:10: teshuqah (desire, longing) with the beloved as its owner and the speaker as its aim: she belongs to him and his desire is for her; no rule is named beside it.
    nodes here: #1290189
    verses: Song 7:10
#25191 [lexical/data-error/evidence, this run] Psa 73:25: the English word desire is stored on lo (H3808, not), the negator, while the verb of desire in the clause is chaphets (H2654A); the surface is placed on a code that does not carry it.
    nodes here: #1264016
    verses: Psa 73:25
#25192 [lexical/term/evidence, this run] Act 22:30 and Act 23:28: boulomai (to want) as a present deponent participle with an infinitive of knowing: the tribune wants to learn the charge against Paul and so brings him before the council; the wish drives the inquiry.
    nodes here: #1462070 #1467659
    verses: Act 22:30, Act 23:28
#25193 [lexical/term/evidence, this run] Luk 8:20: thelo (to want) as a present participle with an infinitive of seeing: the mother and brothers of Jesus stand outside wanting to see him, and the wish is reported to him.
    nodes here: #1431099
    verses: Luk 8:20
#25194 [lexical/term/evidence, this run] Luk 23:20 and Act 24:27: thelo (to want) as a present participle in the wish of a governor over a prisoner: Pilate wants to release Jesus, and Felix, wanting to do the Jews a favour, leaves Paul in prison; the wish of the ruler bears on the fate of the accused.
    nodes here: #1438515 #1467877
    verses: Act 24:27, Luk 23:20
#25195 [lexical/term/evidence, this run] Luk 10:29 and 1Ti 1:7: thelo (to want) as a present participle with an infinitive of standing, to justify oneself or to be teachers of the law; the wanting of a standing is shown as lacking, by a deflecting question or by want of understanding.
    nodes here: #1435785 #1498825
    verses: 1Ti 1:7, Luk 10:29
#25196 [lexical/term/evidence, this run] Luk 14:28: thelo (to want) as a present participle with an infinitive of building: the one who wants to build a tower first sits down and counts the cost; the wish is weighed before it is acted on.
    nodes here: #1439743
    verses: Luk 14:28
#25197 [lexical/term/evidence, this run] Rom 9:22: thelo (to will) as a present participle with God as subject and infinitives of showing wrath and making power known; the willing stands beside his long patience with the vessels of wrath, in a question.
    nodes here: #1474616
    verses: Rom 9:22
#25198 [lexical/term/evidence, this run] 2Cor 8:11: thelo (to will) as an articular infinitive, the willing, after readiness: the readiness of the readers in willing the gift is to be matched by completing it from what they have.
    nodes here: #1488745
    verses: 2Cor 8:11
#25199 [lexical/term/evidence, this run] Heb 13:18: thelo (to want) as a present participle with an infinitive of acting honourably, beside a clear conscience: the writers ask for prayer as men who want to live honourably in their conduct.
    nodes here: #1503566
    verses: Heb 13:18
#25200 [lexical/face/evidence, this run] 2Cor 8:11: kai (and, also) as the connective of the matching clause: it ties the completing to the willing, so also the completing; it carries no sense of desiring of its own.
    nodes here: #1488746
    verses: 2Cor 8:11
#25201 [lexical/term/evidence, this run] 1Th 2:8: homeiromai (to yearn for) as a present participle with the readers as object: the apostles, yearning for them, were ready to share the gospel and their own selves, for the readers had become dear to them; the longing is for persons.
    nodes here: #1497039
    verses: 1Th 2:8
#25202 [lexical/term/evidence, this run] 1Cor 12:31, 1Cor 14:1 and 1Cor 14:39: zeloo (to be zealous for) in the present imperative, second person plural, with the higher or spiritual gifts and prophecy as object: the readers are commanded to set their zeal on them, beside pursuing love.
    nodes here: #1483265 #1483278 #1483286
    verses: 1Cor 12:31, 1Cor 14:1, 1Cor 14:39
#25203 [lexical/face/evidence, this run] Psa 20:4: levav (heart) as a noun in construct with a suffix: the blessing asks that God grant the king according to his heart, in parallel with fulfilling his plans; the ESV renders the heart as desire, reading it as its intent.
    nodes here: #1260798
    verses: Psa 20:4
#25204 [lexical/face/evidence, this run] Psa 35:25: nephesh (soul) in an exclamation of the enemies, our soul: they would gloat that their appetite is met when they have swallowed the psalmist up; the ESV renders the soul as desire.
    nodes here: #1255199
    verses: Psa 35:25
#25205 [lexical/term/evidence, this run] 2Pe 1:4: epithymia (desire) in the dative as the cause of the corruption in the world, which the readers have escaped by the promises, to share the divine nature; the ESV adds sinful to mark it.
    nodes here: #1509559
    verses: 2Pe 1:4
#25206 [lexical/term/evidence, this run] Amo 5:18: avah (to long for) as a Hithpael participle, plural, those who long for the day of the Lord: a woe is spoken on them, for the day they want is darkness and not light.
    nodes here: #1389644
    verses: Amo 5:18
#25207 [lexical/data-error/evidence, this run] 2Cor 8:11: the English word desiring is stored on kai (G2532, and), a connective, while the verb of willing in the clause is thelo (G2309); the surface is placed on a code that does not carry it.
    nodes here: #1488746
    verses: 2Cor 8:11
#25232 [layer-2/face/evidence, this run] desire on H8669 teshuqah, a noun in construct with a suffix naming whose desire it is: the woman at Gen 3:16, sin at Gen 4:7 and the beloved at Song 7:10; in each the noun is followed by a preposition toward the one desired.
    nodes here: #979796 #993065 #1290189; traces #25213
    verses: Gen 3:16, Gen 4:7, Song 7:10
#25233 [layer-2/face/evidence, this run] desire on H0183 avah, a verb in the Piel or Hithpael: negated as a command at Deu 5:21, Pro 23:3, Pro 23:6 and Pro 24:1, allowed with the soul as subject at Deu 14:26, and with the king as subject at Psa 45:11.
    nodes here: #1071309 #1068269 #1263482 #1280139 #1280155 #1280166; traces #25210 #25213 #25218
    verses: Deu 14:26, Deu 5:21, Pro 23:3, Pro 23:6, Pro 24:1, Psa 45:11
#25234 [layer-2/face/evidence, this run] desire on H0185 avvah, a noun standing in construct with the soul, at Deu 12:15, Deu 12:20 and Deu 12:21 for eating meat in the towns and at 1Sa 23:20 for the wish of the king; the ESV renders the noun as a verb.
    nodes here: #1079468 #1068261 #1075497 #1131776; traces #25218 #25219
    verses: 1Sa 23:20, Deu 12:15, Deu 12:20, Deu 12:21
#25235 [layer-2/face/evidence, this run] desire on H5315L nephesh (soul: appetite), the soul itself rendered as its desire, at Exo 15:9, Pro 13:2, Song 6:12, Isa 58:10, Isa 58:11, Jer 34:16, Jer 44:14 and Jer 50:19, where the English hides the noun soul; at Mic 7:3 the ESV keeps soul beside desire, so there the link of desire to nephesh hides nothing.
    nodes here: #1005420 #1276606 #1289201 #1294111 #1294130 #1319422 #1319460 #1319488 #1393530; traces #25210 #25211 #25216
    verses: Exo 15:9, Isa 58:10, Isa 58:11, Jer 34:16, Jer 44:14, Jer 50:19, Mic 7:3, Pro 13:2, Song 6:12
#25236 [layer-2/face/evidence, this run] desire on H5315J nephesh (soul: person) at Pro 19:2, opening the proverb; the ESV renders the soul as Desire, where the code names the person.
    nodes here: #1280751; traces #25216
    verses: Pro 19:2
#25237 [layer-2/face/evidence, this run] desire on H8378 taavah, a noun: with its owner named (the afflicted, the heart of the king, the righteous, the wicked, the one who isolates himself, the sluggard, the soul) at Psa 10:17, Psa 21:2, Psa 112:10, Pro 10:24, Pro 11:23, Pro 18:1, Pro 21:25 and Isa 26:8, and with no owner named, a desire fulfilled, at Pro 13:12 and Pro 13:19.
    nodes here: #1261610 #1264347 #1248439 #1278654 #1276165 #1281282 #1275755 #1281289 #1278508 #1304303; traces #25210 #25211 #25217
    verses: Isa 26:8, Pro 10:24, Pro 11:23, Pro 13:12, Pro 13:19, Pro 18:1, Pro 21:25, Psa 10:17, Psa 112:10, Psa 21:2
#25238 [layer-2/face/evidence, this run] desire on H2656 chephets, a noun of delight: with its owner at 2Sa 23:5 and 1Ki 5:8, and as the things desired set against wisdom at Pro 3:15 and Pro 8:11; the ESV renders the noun as a verb at 1Ki 5:8, Pro 3:15 and Pro 8:11, and keeps it a noun, my desire, at 2Sa 23:5.
    nodes here: #1145078 #1157247 #1280572 #1280584; traces #25211 #25212 #25219
    verses: 1Ki 5:8, 2Sa 23:5, Pro 3:15, Pro 8:11
#25239 [layer-2/face/evidence, this run] desire on H2654A chaphets, a Qal verb of delight: with an infinitive of acting at Job 13:3, Job 33:32 and Jer 42:22, with an object of knowing or of God at Job 21:14 and Psa 73:25, and with God as subject at Hos 6:6.
    nodes here: #1236506 #1238012 #1236674 #1264014 #1335685 #1386335; traces #25208 #25209 #25217
    verses: Hos 6:6, Jer 42:22, Job 13:3, Job 21:14, Job 33:32, Psa 73:25
#25240 [layer-2/face/evidence, this run] desire on H7522 ratson, a noun of favour or will: the will of Judah at 2Ch 15:15 and what God satisfies or fulfils at Psa 145:16 and Psa 145:19.
    nodes here: #1207899 #1261572 #1262107; traces #25211 #25217
    verses: 2Ch 15:15, Psa 145:16, Psa 145:19
#25241 [layer-2/face/evidence, this run] desire on H2530A chamad in the Qal with a person or a beauty as object, negated at Pro 6:25 and denied for lack of beauty at Isa 53:2.
    nodes here: #1280182 #1307393; traces #25210 #25212
    verses: Isa 53:2, Pro 6:25
#25242 [layer-2/face/evidence, this run] desire on H2836A chashaq at Deu 21:11, a verb of attachment following the seeing of the captive and followed by an infinitive of taking her as wife.
    nodes here: #1081735; traces #25213
    verses: Deu 21:11
#25243 [layer-2/face/evidence, this run] desire on H0977 bachar (to choose) at 2Sa 19:38, an imperfect of choosing in the promise of the king; the ESV renders choosing as desire.
    nodes here: #1144046; traces #25219
    verses: 2Sa 19:38
#25244 [layer-2/face/evidence, this run] desire on H0035 aviyonah (caper-berry) at Ecc 12:5, the subject of a verb of failing in the picture of old age; the ESV renders the plant by its effect.
    nodes here: #1284867; traces #25218
    verses: Ecc 12:5
#25245 [layer-2/face/evidence, this run] desire on H4853A massa (lifting) at Eze 24:25, in construct with their soul beside the delight of their eyes; the ESV renders the lifting of the soul as desire.
    nodes here: #1351947; traces #25211
    verses: Eze 24:25
#25246 [layer-2/face/evidence, this run] desire is also stored on a function word in the same verse as its content code: H0413 (toward) at Gen 4:7, H3808 (not) at Psa 73:25, H1571 (also) at Pro 19:2 and H0853 (object marker) at Jer 44:14 and Eze 24:25; these codes carry no meaning of desire.
    nodes here: #993066 #1264016 #1280750 #1319461 #1351949; traces #25211 #25213 #25216 #25217
    verses: Eze 24:25, Gen 4:7, Jer 44:14, Pro 19:2, Psa 73:25
#25247 [layer-2/face/evidence, this run] desire on G2309 thelo, a verb of willing: with an object of mercy at Mat 9:13 and Mat 12:7, of what is asked at Mat 15:28, as the request of Jesus at Joh 17:24, and with an infinitive at Rom 7:18, 1Cor 14:35, 2Cor 8:10, Gal 4:21, Gal 6:13, 1Ti 5:11, 2Ti 3:12 and Rev 11:6.
    nodes here: #1410189 #1412801 #1407335 #1454895 #1478338 #1483510 #1488155 #1490579 #1490488 #1498753 #1500128 #1516640; traces #25208 #25209 #25215 #25216 #25219
    verses: 1Cor 14:35, 1Ti 5:11, 2Cor 8:10, 2Ti 3:12, Gal 4:21, Gal 6:13, Joh 17:24, Mat 12:7, Mat 15:28, Mat 9:13, Rev 11:6, Rom 7:18
#25248 [layer-2/face/evidence, this run] desire on G1014 boulomai, a verb of intending: the first person of Paul at 1Ti 2:8 and a participle with an infinitive of being rich at 1Ti 6:9.
    nodes here: #1498571 #1499203; traces #25208 #25210
    verses: 1Ti 2:8, 1Ti 6:9
#25249 [layer-2/face/evidence, this run] desire on G1937 epithymeo, a verb of longing: with an infinitive of seeing at Luk 17:22, with an infinitive clause at Heb 6:11, and with no object at Jam 4:2.
    nodes here: #1436673 #1503926 #1506775; traces #25210 #25214 #25215
    verses: Heb 6:11, Jam 4:2, Luk 17:22
#25250 [layer-2/face/evidence, this run] desire on G1939 epithymia, a noun: a longing for presence at Phili 1:23 and 1Th 2:17, qualified as evil at Col 3:5, and the own desire that conceives at Jam 1:14 and Jam 1:15.
    nodes here: #1494055 #1495871 #1497263 #1506396 #1506795; traces #25210 #25213
    verses: 1Th 2:17, Col 3:5, Jam 1:14, Jam 1:15, Phili 1:23
#25251 [layer-2/face/evidence, this run] desire on G1938 epithymetes (one who desires) at 1Cor 10:6, a person-noun with evil as its object rendered by the ESV as a verb.
    nodes here: #1483259; traces #25210
    verses: 1Cor 10:6
#25252 [layer-2/face/evidence, this run] desire on G2307 thelema (will) at 1Cor 7:37, in the genitive after authority; the ESV renders the will as desire under control.
    nodes here: #1482997; traces #25216
    verses: 1Cor 7:37
#25253 [layer-2/face/evidence, this run] desire on G2107 eudokia (goodwill) at Rom 10:1, a noun joined to prayer and qualified by the heart.
    nodes here: #1478213; traces #25215
    verses: Rom 10:1
#25254 [layer-2/face/evidence, this run] desire on G0515 axioo (to deem fitting) at Act 28:22, a first person plural verb with an infinitive of hearing; the ESV renders the judgement as desire.
    nodes here: #1468247; traces #25208
    verses: Act 28:22
#25255 [layer-2/face/evidence, this run] desire on G3713 orego (to reach for) at Heb 11:16, a middle verb with a better country as its object.
    nodes here: #1502956; traces #25214
    verses: Heb 11:16
#25256 [layer-2/face/evidence, this run] desire on G4561 sarx (flesh) at Jude 7, the other flesh pursued; the ESV renders the noun flesh as unnatural desire.
    nodes here: #1512352; traces #25210
    verses: Jude 7
#25257 [layer-2/face/evidence, this run] desired on H2530A chamad as a Niphal participle at Gen 3:6 and Psa 19:10: the word describes the object as desirable, with no one doing the desiring in the clause.
    nodes here: #994221 #1263531; traces #25212
    verses: Gen 3:6, Psa 19:10
#25258 [layer-2/face/evidence, this run] desired on H2530A chamad in the Qal perfect with a subject who desires: God and the mount at Psa 68:16, the people and the oaks at Isa 1:29.
    nodes here: #1263571 #1307342; traces #25209 #25210
    verses: Isa 1:29, Psa 68:16
#25259 [layer-2/face/evidence, this run] desired on H7592 shaal (to ask) in the Qal perfect: the people asking of the Lord at Deu 18:16, and the eyes as subject at Ecc 2:10; the ESV renders asking as desiring.
    nodes here: #1073826 #1284979; traces #25218 #25219
    verses: Deu 18:16, Ecc 2:10
#25260 [layer-2/face/evidence, this run] desired on H2656 chephets, a noun in construct with a suffix, rendered by the ESV as a verb or adjective: the measure of supply at 1Ki 5:10, 1Ki 9:11, 1Ki 10:13 and 2Ch 9:12, what the poor desired at Job 31:16, and the haven at Psa 107:30.
    nodes here: #1163439 #1163460 #1155309 #1202270 #1240892 #1264119; traces #25211 #25219
    verses: 1Ki 10:13, 1Ki 5:10, 1Ki 9:11, 2Ch 9:12, Job 31:16, Psa 107:30
#25261 [layer-2/face/evidence, this run] desired on a verb with Solomon as subject and building as its aim: H2654A chaphets at 1Ki 9:1 and H2836A chashaq at 1Ki 9:19 and 2Ch 8:6.
    nodes here: #1163425 #1163884 #1211828; traces #25208
    verses: 1Ki 9:1, 1Ki 9:19, 2Ch 8:6
#25262 [layer-2/face/evidence, this run] desired also on H2837 chesheq, the noun of the thing desired, in construct with Solomon at 1Ki 9:1 and 2Ch 8:6, stored at the same position as the verb; one English word stands for verb and noun.
    nodes here: #1163424 #1211829; traces #25208
    verses: 1Ki 9:1, 2Ch 8:6
#25263 [layer-2/face/evidence, this run] desired on H7522 ratson, a noun of will in construct with man at Est 1:8, after an edict of no compulsion; the ESV renders the noun as a verb.
    nodes here: #1233824; traces #25216
    verses: Est 1:8
#25264 [layer-2/face/evidence, this run] desired on H0559 amar (to say) in the Qal imperfect at Est 2:13, what the young woman would name; the ESV renders the saying as desiring.
    nodes here: #1231771; traces #25219
    verses: Est 2:13
#25265 [layer-2/face/evidence, this run] desired on H0183 avah: in the Piel with God as subject and Zion as object at Psa 132:13 and Psa 132:14, and in the Hithpael, negated, with the prophet as subject at Jer 17:16.
    nodes here: #1263505 #1263518 #1325406; traces #25209 #25214
    verses: Jer 17:16, Psa 132:13, Psa 132:14
#25266 [layer-2/face/evidence, this run] desired on H8378 taavah at Pro 19:22, a noun in construct with man opening the proverb; the ESV renders the noun as what is desired in him.
    nodes here: #1278399; traces #25212
    verses: Pro 19:22
#25267 [layer-2/face/evidence, this run] desired on G2309 thelo: with persons as object at Mar 3:13, with an infinitive of seeing at Luk 10:24 and Luk 23:8 or of inheriting at Heb 12:17, and negated with sacrifices as object, said to God, at Heb 10:5 and Heb 10:8.
    nodes here: #1425251 #1431409 #1433964 #1502533 #1502541 #1504011; traces #25209 #25214 #25216
    verses: Heb 10:5, Heb 10:8, Heb 12:17, Luk 10:24, Luk 23:8, Mar 3:13
#25268 [layer-2/face/evidence, this run] desired on G1937 epithymeo with an infinitive of eating or being fed: Lazarus at Luk 16:21 and Jesus at Luk 22:15, where the ESV has earnestly desired.
    nodes here: #1434191 #1437267; traces #25214 #25218
    verses: Luk 16:21, Luk 22:15
#25269 [layer-2/face/evidence, this run] desired on G1014 boulomai at Heb 6:17, a participle with God as the one who wills and an infinitive of showing.
    nodes here: #1503824; traces #25209
    verses: Heb 6:17
#25270 [layer-2/face/evidence, this run] desired is also stored on a function word at the position of its content code: the quantifier H3605 kol at 1Ki 5:10 and the relative particle H0834A at 1Ki 9:19 and Est 2:13; these codes carry no meaning of desire.
    nodes here: #1163441 #1163885 #1231772; traces #25208 #25219
    verses: 1Ki 5:10, 1Ki 9:19, Est 2:13

OLDER inner-being observations on these occurrences:
#9907 [verse-reading/answered-no-flag/inner_being, older] The desire engages volition and affect, urging the readers' will toward sustained effort.
    nodes here: #1503926
#9916 [verse-reading/not-related-to-meaningful-word/inner_being, older] The desire calls for a change in disposition -- from lesser to full earnestness -- intended as lasting, sustained until the end.
    nodes here: #1503926
#9920 [verse-reading/not-related-to-meaningful-word/inner_being, older] Located at the level of will/volition, not a specifically named body part or soul-subset.
    nodes here: #1503926
#12523 [strand-reading/key-statement/inner_being, older] The will turned toward harm: "those who desire to be rich fall into temptation, into a snare, into many senseless and harmful desires" (1Ti 6:9); "whoever wishes to be a friend of the world makes himself an enemy of God" (Jam 4:4). An intention is imputed: "you intend to bring this man's blood upon us" (Act 5:28).
    nodes here: #1499203; 2 elsewhere
#13124 [prior-capture/link/inner_being, this run] Sequence in Jam 4:1–3: passions at war within → desire unmet → murder, covet → fight and quarrel → not asking → asking wrongly.
    nodes here: #1506775 #1506780; 2 elsewhere; traces #26056 #26062
#14051 [prior-capture/statement/inner_being, older] The enemy's own appetite. In the song, the enemy boasts, "my desire [nephesh] shall have its fill of them" (Exo 15:9), and is answered by the wind of God (15:10). The enemy's appetite and God's fury meet over the same people. Already read in F v4 §8.4 ("the enemy's soul and the pursued soul").
    nodes here: #1005414 #1005420 #1005414; 1 elsewhere
#14276 [prior-capture/statement/inner_being, older] Part 2 verses: what they add: The body's end of rivalrous anger: "The wicked man sees it and is angry; he gnashes his teeth and melts away; the desire of the wicked will perish!" (Psa 112:10). What he sees is the righteous man, whose "horn is exalted in honor" (112:9). Seeing the rival's rise ends in the angry one dissolving, not in the spear of 1Sa 18; Contrast seat: "His heart is steady; he will not be afraid" (112:8), said of the righteous one, two verses before. The seat is again named in the one the anger is aimed at (see Neh 4:6 above). Genuine; Rivalry among the disciples: "when the ten heard it, they were indignant at the two brothers" (Mat 20:24 = Mar 10:41). What they heard was Jesus's answer about the two brothers' place: "to sit at my right hand and at my left is not mine to grant" (Mat 20:23; Mar 10:40); Jesus answers by redefining greatness: "You know that the rulers of the Gentiles lord it over them … It shall not be so among you. But whoever would be great among you must be your servant" (Mat 20:25–26; Mar 10:42–43); The anger at a rival's rise is not rebuked directly. The standing it is about is re-defined, so the rise it resented no longer counts. This is a reframing, the §9 and §6 move used on rivalry; Seat : none in-verse.
    nodes here: #1248432 #1248434 #1248439 #1248440; 9 elsewhere
#14279 [prior-capture/statement/inner_being, older] Where it comes from. Every verse, or the one next to it, names a source, and the sources are inner: Passions at war within: "What causes quarrels and what causes fights among you? Is it not this, that your passions are at war within you? You desire and do not have, so you murder. You covet and cannot obtain, so you fight and quarrel" (Jam 4:1–2). The outer fight is the inner war carried outward; The flesh: "for you are still of the flesh. For while there is jealousy and strife among you, are you not of the flesh and behaving only in a human way?" (1Cor 3:3), after "I could not address you as spiritual people, but as people of the flesh" (3:1); Conceit: "Let us not become conceited, provoking one another, envying one another" (Gal 5:26). "He is puffed up with conceit and understands nothing. He has an unhealthy craving for controversy" (1Ti 6:4); Appetite: the dividers "do not serve our Lord Christ, but their own appetites [belly]" (Rom 16:18); Envy and selfish ambition behind a good act: "Some indeed preach Christ from envy and rivalry, but others from good will … The former proclaim Christ out of selfish ambition, not sincerely but thinking to afflict me" (Phili 1:15–17). The same outward act, preaching, has opposite inner sources; A depraved mind: "constant friction among people who are depraved in mind and deprived of the truth, imagining that godliness is a means of gain" (1Ti 6:5); Controversies themselves: "foolish, ignorant controversies … breed quarrels" (2Ti 2:23); "avoid foolish controversies, genealogies, dissensions, and quarrels about the law" (Tit 3:9).
    nodes here: #1506775 #1506780; 32 elsewhere
#15589 [prior-capture/statement/inner_being, older] The poor appealing to others: "The poor use entreaties, but the rich answer roughly" (Pro 18:23); "you hear the desire of the afflicted" (Psa 10:17); "he cry to the Lord against you" (Deu 15:9).
    nodes here: #1261609 #1261610 #1261611; 9 elsewhere
#15959 [prior-capture/statement/inner_being, older] 1.8 Flesh as a way of knowing: "we regard no one according to the flesh. Even though we once regarded Christ according to the flesh" (2Co 5:16); "set their minds on the things of the flesh … the Spirit" (Rom 8:5) [D3]; "the desires of the flesh and the mind" (Eph 2:3); "his sensuous mind [mind of flesh]" (Col 2:18); "I myself serve the law of God with my mind, but with my flesh …" (Rom 7:25)
    nodes here: #1491911 #1491913 #1491916 #1491914 #1491911 #1491914; 18 elsewhere
#16749 [prior-capture/statement/inner_being, older] Jeroboam — the promise, then the fear.; Before: "you shall reign over all that your soul desires" (1Ki 11:37), on the condition of 11:38, "if you will … walk in my ways".; "Jeroboam said in his heart, 'Now the kingdom will turn back …' the heart of this people will turn again to their lord … and they will kill me" (12:26–27).; After: "So the king took counsel and made two calves of gold" (12:28).; [Claude reading] The king fears the people's heart turning, so he turns their worship. His own heart's fear overrides the promise he was given. See Batch C §1.1 (soul-desire as the scope of rule).
    nodes here: #1163395 #1163398 #1163399 #1163398; 5 elsewhere
#16755 [prior-capture/statement/inner_being, older] 1.5 Rule turned inward: "he who rules his spirit [is better] than he who takes a city" (Pro 16:32) [H1]; "If the anger [*spirit*] of the ruler rises against you, do not leave your place, for calmness will lay great offenses to rest" (Ecc 10:4) → Batch F §9.5 ("holding the spirit back"); "let the peace of Christ rule [*umpire*] in your hearts" (Col 3:15); "having his desire under control [*authority over his own will*] … determined this in his heart" (1Co 7:37); "after it was sold, was it not at your disposal [*authority*]? Why is it that you have contrived this deed in your heart?" (Act 5:4); "while applying my heart … when man had power over man to his hurt" (Ecc 8:9); God "does not give him power to enjoy them" (Ecc 6:2); "Let every soul be subject to the governing authorities" (Rom 13:1); [Claude reading] Words for rule and authority are applied to the self's own components: a man rules his spirit, peace rules the heart, a person has authority over his own will. Ananias shows the reverse: authority over what he owned, with the heart left unruled.
    nodes here: #1482990 #1482997 #1482998 #1287512 #1483004; 24 elsewhere
#17075 [prior-capture/statement/inner_being, older] 3.4 Flesh and passion: "the works of the flesh are evident: sexual immorality, impurity, sensuality" (Gal 5:19); "abstain from the passions of the flesh, which wage war against your soul" (1Pe 2:11); "indulged in sexual immorality and pursued unnatural desire [*other flesh*]" (Jude 7); "do not get drunk with wine, for that is debauchery, but be filled with the Spirit" (Eph 5:18) [D3] — filled with wine vs filled with the Spirit; [lexical] Flesh = genitals in Eze 16:26 ("lustful [*great of flesh*] neighbors") and Eze 23:20.; Ezekiel: "defiled her with their whoring lust … she turned from them in disgust [*her nephesh*]" (Eze 23:17–18). The soul turns away in revulsion from what it lusted after.
    nodes here: #1512347 #1512352; 16 elsewhere
#17174 [prior-capture/statement/inner_being, older] 11. Cross-cutting observations for Batch C [Claude reading]: The soul is the desiring self. In the OT, *nephesh* is the ordinary subject of "want / crave / long / thirst", from appetite for meat (Deu 12:20) to thirst for God (Psa 42:1–2). The same *nephesh* is the life that enemies seek (§7.5) and the life that is precious (§1.7). Desire and vitality are one word.; The heart is where orientation is set, held, divided or hardened. It plans, forms intentions, resolves, seeks, turns, is whole or not whole, and is stubborn or hardened. Many of these are expressed as setting / directing / inclining the heart (1Sa 7:3; Jos 24:23; 2Ch 19:3; 30:19). This extends Batch B's "attention = setting the heart" into will.; The human spirit carries energy and disposition, more than choice. It is "moved" to give (Exo 35:21), "fervent" (Rom 12:11), "willing" against weak flesh (Mat 26:41), patient or proud (Ecc 7:8), ruled (Pro 16:32), hardened with the heart (Deu 2:30), not faithful (Psa 78:8), and crushed or contrite (Psa 34:18; 51:17). Planning and choosing are rarely predicated of the human spirit [observation, not a count].; Heart and spirit are paired in the orientation verses (Exo 35:21; Deu 2:30; Psa 51:17; 78:8; Isa 57:15; Eze 11:19; 36:26). Heart and soul are paired in the "all your heart and all your soul" formula for seeking and returning (Deu 4:29; 1Ki 8:48; 2Ch 15:12).; Flesh changes role across the corpus.; OT: flesh longs and faints for God with the soul (Psa 63:1; 84:2). The "heart of flesh" is God's gift (Eze 36:26).; NT: flesh is the main subject of wrong desire (Gal 5:16–17; 1Jo 2:16), set against the Spirit and the soul (1Pe 2:11) and weak beside a willing spirit (Mat 26:41).; 2Co 3:3 ("tablets of fleshly hearts") keeps the OT positive use inside the NT.; God's Spirit relates to orientation as giver and as the one resisted.; Giver: good Spirit leading (Psa 143:10), patience (Gal 5:22), hope (Rom 5:5; 15:13), received on repentance (Act 2:38).; Resisted: rebelled against and grieved (Isa 63:10), disregarded (1Th 4:8), bypassed in plans (Isa 30:1).; The Spirit also desires against the flesh (Gal 5:17) and wills (1Co 12:11).
    nodes here: #1490607 #1490613 #1491024 #1491026 #1510190 #1491023; 60 elsewhere
#17267 [prior-capture/statement/inner_being, older] b. Greek *sarx*: *Neutral uses continue:* one flesh; all flesh; "the Word became flesh" (Joh 1:14); "in the days of his flesh" (Heb 5:7); "flesh and blood" (Heb 2:14; Mat 16:17); "a thorn … in the flesh" (2Co 12:7); "our bodies had no rest … fighting without and fear within" (2Co 7:5).; *Pauline and Petrine ethical flesh — flesh as an inner orientation:*; "the desires of the flesh and the desires of the eyes" (1Jo 2:16); "the passions of our flesh, carrying out the desires of the flesh and the mind" (Eph 2:3); "the works of the flesh" (Gal 5:19); "crucified the flesh with its passions and desires" (Gal 5:24); "nothing good dwells in me, that is, in my flesh. For I have the desire to do what is right, but not the ability to carry it out" (Rom 7:18); "I myself serve the law of God with my mind, but with my flesh I serve the law of sin" (Rom 7:25); "the mind that is set on the flesh is hostile to God" (Rom 8:7); "sensuous mind" = mind of the flesh (Col 2:18) [lexical]; "confidence in the flesh" (Phili 3:3–4); "boast according to the flesh" (2Co 11:18); "judge according to the flesh" (Joh 8:15); "regard no one according to the flesh" (2Co 5:16); "plans according to the flesh" (2Co 1:17); [Claude reading] Flesh here is no longer just the body. It is a way the inner person is *oriented*, with its own desires and "mind".
    nodes here: #1510189 #1510190 #1491909 #1491911 #1491913 #1491916 #1490409 #1490411 #1490413 #1478327 #1478334 #1478338 #1478339 #1510192 #1491914 #1491911 #1491914; 47 elsewhere
#17410 [prior-capture/statement/inner_being, older] Seeing, coveting, taking.: Achan, in his own words: *"when I saw among the spoil a beautiful cloak … then I coveted them and took them. And see, they are hidden"* (Jos 7:21).; The woman: *"saw … to be desired … took"* (Gen 3:6).; The same three acts stand in both verses, and the second adds hiding (10.11).; Micah adds the night and the power: *"Woe to those who devise wickedness and work evil on their beds! When the morning dawns, they perform it, because it is in the power of their hand. They covet fields and seize them"* (Mic 2:1–2). The covetous wish is planned in bed and carried out when there is power to do it.
    nodes here: #994221; 8 elsewhere
#17419 [prior-capture/statement/inner_being, older] Lures: *"each person is tempted when he is lured and enticed by his own desire"* (Jam 1:14). The bait comes before the conceiving of 1:15
    nodes here: #1506390 #1506393 #1506396
#17441 [prior-capture/statement/inner_being, older] Nothing to desire. *"he had no form or majesty that we should look at him, and no beauty that we should desire him. He was despised and rejected by men"* (Isa 53:2–3).; Compare the woman's look at the tree. That look found something "to be desired" and took it. Here the look found nothing to desire and turned away.; I read that the one who *"has borne our griefs"* (53:4) is the one the desiring eye passed over.
    nodes here: #1307387 #1307393; 3 elsewhere
#17443 [prior-capture/statement/inner_being, older] 7. The craving named in a place (10.6 *Unmet, and wanting against God*): *"the name of that place was called Kibroth-hattaavah, because there they buried the people who had the craving"* (Num 11:34). The place is named "graves of craving".; *"they ate and were well filled, for he gave them what they craved. But before they had satisfied their craving"* (Psa 78:29–30). They were filled, and the craving was not satisfied. I read that the craving was not the hunger. Filling the stomach did not end it.; *"they soon forgot his works; they did not wait for his counsel. But they had a wanton craving in the wilderness, and put God to the test"* (Psa 106:13–14). The verses put forgetting and not waiting first. *"he gave them what they asked, but sent a wasting disease among them"* (106:15).; Paul: *"these things took place as examples for us, that we might not desire evil as they did"* (1Co 10:6).
    nodes here: #1483259 #1483260 #1483263 #1483263; 6 elsewhere
#17444 [prior-capture/statement/inner_being, older] Two hungers at a gate.; Lazarus *"desired to be fed with what fell from the rich man's table"* (Luk 16:21).; The younger son was *"longing to be fed with the pods that the pigs ate, and no one gave him anything. But when he came to himself"* (Luk 15:16–17).; In both, the want goes unanswered by the one who could answer it. For the younger son, the unmet want is where he comes to himself.
    nodes here: #1434191; 1 elsewhere
#17467 [prior-capture/statement/inner_being, older] 12. Desire at the end (10.6 *Wanting and death*; Ch 2): *"desire fails, because man is going to his eternal home"* (Ecc 12:5). Wanting itself grows old.; *"they desire a better country, that is, a heavenly one … If they had been thinking of that land from which they had gone out, they would have had opportunity to return"* (Heb 11:15–16). The desire is shown by not going back.; *"Do not long for the night, when peoples vanish in their place"* (Job 36:20). This goes to Ch 2, *Wanting to die*.; *"he departed with no one's regret"* (2Ch 21:20). A death that no one desired back goes to Ch 2, *What death is*.
    nodes here: #1284867 #1502956 #1502957; 2 elsewhere
#17641 [prior-capture/statement/inner_being, older] To contend with God: "If one wished to contend with him, one could not answer him once in a thousand times" (Job 9:3). Four chapters later he says "I desire to argue my case with God", and turns from the friends: "worthless physicians are you all" (13:3–4). Change of character: the wish first judged hopeless is later declared. 10.5 has Job 9:34–35.
    nodes here: #1236506; 3 elsewhere
#17856 [prior-capture/statement/inner_being, older] 4. Jealousy as not yet grown (10.6 *Jealousy and envy*): *"But I, brothers, could not address you as spiritual people, but as people of the flesh, as infants in Christ. I fed you with milk … for while there is jealousy and strife among you, are you not of the flesh and behaving only in a human way? For when one says, 'I follow Paul,' and another, 'I follow Apollos'"* (1Co 3:1–4).; The figure is infancy. Jealousy is named as the sign of not having grown. It shows in attaching oneself to a favourite teacher.; Compare 1Pe 2:2, already in 10.6: *"Like newborn infants, long for the pure spiritual milk, that by it you may grow up"*. One infancy longs for milk in order to grow. The other stays on milk and quarrels.; *"The night is far gone … Let us walk properly as in the daytime … not in quarreling and jealousy. But put on the Lord Jesus Christ, and make no provision for the flesh, to gratify its desires"* (Rom 13:12–14). Before it: *"the hour has come for you to wake from sleep"* (13:11).; The figure is waking at daybreak. Jealousy belongs to the night.; The answer is a garment, "put on", not a stronger will. It goes with refusing to make "provision" for the flesh's desires.
    nodes here: #1475362 #1475363 #1475365; 12 elsewhere
#17857 [prior-capture/statement/inner_being, older] 5. Where a desire ends (10.6 *Evil desire*): *"The desire of the righteous ends only in good, the expectation of the wicked in wrath"* (Pro 11:23). With Psa 112:10, "the desire of the wicked will perish!". I read the proverbs judging a desire by where it ends.
    nodes here: #1276165 #1276166 #1276168 #1276169 #1276170 #1276171 #1248439 #1248440 #1276168 #1276168 #1276168 #1276168
#17903 [prior-capture/statement/inner_being, older] Compare: the eye again. 10.6 already has desire entering by the eye toward wrong (Mat 5:28; Pro 6:25), and the woman who "saw that the tree … was a delight to the eyes" (Gen 3:6; §6). In Psa 27 the act is the same, looking with desire, and it is turned to the Lord. I read that Scripture does not cure desiring by looking away. It changes what is looked at. The verses set these looks side by side by their words. The reading of them together is mine.
    nodes here: #1280182 #994214
#17964 [prior-capture/statement/inner_being, older] I read the creatures' thirst as the picture Scripture uses for the soul's. In Psalm 104 both are met by one open hand. Psa 145:16, in 10.6, says the same: "you satisfy the desire of every living thing".
    nodes here: #1261571 #1261572 #1261575 #1261575
#18594 [prior-capture/statement/inner_being, older] What they add: Lost and perishing are one word. The lost sheep, coin and son of Luk 15 (15:4, 8, 24, 32), "to seek and to save the lost" (Luk 19:10), "should not perish" (Joh 3:16), and the lost sheep of Israel (Psa 119:176; Jer 50:6; Eze 34:4, 16; Mat 10:6; 15:24). In Luk 15:24 the father sets "dead" beside "lost". Woven in *Death spoken of in more than one way*.; Perishing as a present state, set against being saved. 1Co 1:18; 2Co 2:15; 4:3; 2Th 2:10, with its stated cause: "because they refused to love the truth". Set against it is eternal life (Joh 3:16; 10:28). Woven in the same subsection.; Inner things perish. Hope (Job 8:13; Pro 10:28; Lam 3:18; Eze 19:5; 37:11), courage, literally the heart (Jer 4:9), wisdom and counsel (Isa 29:14; Jer 49:7; Eze 7:26), truth (Jer 7:28), and the heart corrupted by a bribe (Ecc 7:7). Woven in *Death in the living*.; One person destroying another. 1Co 8:11; Rom 14:15. Woven in *Death in the living*, with a pointer to 10.10.; Stated causes of perishing. Forgetting God and serving other gods (Deu 8:19–20; 30:18; Jos 23:16); not repenting (Luk 13:3, 5); not believing (Jude 5); desires to be rich (1Ti 6:9); "those who are far from you shall perish" (Psa 73:27); taking the sword (Mat 26:52); false witness (Pro 19:9; 21:28). Luk 13:3 and 2Th 2:10 are woven. The rest are carried by the death-in-the-living causes and stay here as sources for when those strands are read.; Readiness. "if I perish, I perish" (Est 4:16), woven in *Dying to the Lord*. "The righteous man perishes, and no one lays it to heart" (Isa 57:1), woven in *Those left behind*.; Not woven, for their strands: losing one's life to find it (Mat 10:39; 16:25; Mar 8:35; 17:33), which is Ch 5's; Luk 9:25 is pointed to from *Dying to the Lord*; "Teacher, do you not care that we are perishing?" (Mar 4:38; Mat 8:25; Luk 8:24), cited in 10.12; Jon 1:6, 14; 3:9, which are 10.13's and 13.1's
    nodes here: #1499204 #1499215; 54 elsewhere
#19680 [prior-capture/statement/inner_being, older] 2 Corinthians 8:17 — "being himself very earnest he is going to you of his own accord": The chapter is about giving to the poor saints. It opens with the Macedonians: *"in a severe test of affliction, their abundance of joy and their extreme poverty have overflowed in a wealth of generosity"* (v2). They gave *"according to their means … and beyond their means, of their own accord"* (v3). That is the same word as in v17 (G0830, *authairetos*, "self-chosen"). The order of their giving is set out: *"they gave themselves first to the Lord and then by the will of God to us"* (v5). Their own accord and the will of God stand side by side in one sentence.; Paul will not command the Corinthians: *"I say this not as a command, but to prove by the earnestness of others that your love also is genuine"* (v8). He presses them on the gap between wanting and doing: *"finish doing it as well, so that your readiness in desiring it may be matched by your completing it"* (v11); *"if the readiness is there, it is acceptable according to what a person has"* (v12). The readiness (G4288) and the desiring (G2309) have to be matched by completing.; Titus is described the same way: *"thanks be to God, who put into the heart of Titus the same earnest care I have for you. For he not only accepted our appeal, but being himself very earnest he is going to you of his own accord"* (v16–17). The verse holds three things together: God put the care into his heart (G1325, G2588); he accepted the appeal; he goes of his own accord, out of his own earnestness (G4705); The text does not set them against each other or explain how they fit. I read it as saying that what God put into the heart became Titus's own, so that he goes because he wants to.; The outcome is stated only as his going. Another brother is sent who is *"more earnest than ever because of his great confidence in you"* (v22). The aim is that the giving be honourable *"not only in the Lord’s sight but also in the sight of man"* (v21).
    nodes here: #1488744 #1488745; 21 elsewhere
#20124 [prior-capture/statement/inner_being, older] A will turned toward ruin. *"those who desire to be rich fall into temptation, into a snare"* (1Ti 6:9). *"whoever wishes to be a friend of the world makes himself an enemy of God"* (Jam 4:4).
    nodes here: #1499203 #1499204 #1499207; 3 elsewhere
#25618 [layer-3.1/statement/inner_being, older] A person wills to carry out an act of their own, the desire aimed at a deed that follows it: Solomon to build (1Ki 9:1, 1Ki 9:19, 2Ch 8:6), Job to argue his case (Job 13:3), Elihu to justify Job (Job 33:32), the remnant to go to Egypt (Jer 42:22), the tower builder (Luk 14:28), Pilate to release Jesus (Luk 23:20), the tribune to know the charge (Act 22:30, Act 23:28), Felix to do the Jews a favour (Act 24:27), the leaders to hear Paul (Act 28:22) and Paul that men pray (1Ti 2:8).
    nodes here: #1163424 #1163425 #1163884 #1163885 #1211828 #1211829 #1236506 #1236674 #1335685 #1431099 #1435785 #1438515 #1439743 #1462070 #1467659 #1467877 #1468247 #1483510 #1490488 #1490579 #1498571 #1498753 #1498825; traces #25208 #25220 #25261 #25262 #25254 #23187
#25619 [layer-3.1/link/inner_being, older] At Gal 6:13 the wish to have the readers circumcised is linked to a further aim, that those who wish it may boast in their flesh: the willed act serves a boast.
    nodes here: #1490488; traces #23751
#25620 [layer-3.1/party/inner_being, older] God, or Christ, is the one who desires: he chooses Zion for his dwelling (Psa 132:13, Psa 132:14, Psa 68:16), wills people to be saved (1Ti 2:4), wills to show his purpose or his wrath (Heb 6:17, Rom 9:22), does what he desires (Job 23:13), and Christ asks that his own be with him (Joh 17:24); here desire is a deciding will that is carried out.
    nodes here: #1240746 #1263505 #1263518 #1263571 #1386335 #1410189 #1411906 #1412801 #1454895 #1474616 #1499236 #1502533 #1502541 #1503824; traces #25209 #25221 #25265 #25258
#25621 [layer-3.1/statement/inner_being, older] What God desires is set against an alternative he does not desire: steadfast love and mercy rather than sacrifice (Hos 6:6, Mat 9:13, Mat 12:7), and a prepared body rather than sacrifices and offerings (Heb 10:5, Heb 10:8); the object is a relational good preferred to a ritual act.
    nodes here: #1386335 #1410189 #1412801 #1502533 #1502541; traces #25221
#25622 [layer-3.1/statement/inner_being, older] Desire is refused by command, the refusal laid on the one who would desire: not to desire the house of the neighbour (Deu 5:21), the delicacies of a ruler or of a stingy man (Pro 23:3, Pro 23:6), to be with evil men (Pro 24:1) or the beauty of a woman in the heart (Pro 6:25), and at 1Cor 10:6 the past is an example so that we might not desire evil.
    nodes here: #1071309 #1280139 #1280155 #1280166 #1280182 #1483259; traces #25233 #25241 #25251
#25623 [layer-3.1/party/inner_being, older] Desire is given an owner other than the will of the person: the flesh (Gal 5:16, Gal 5:17, Gal 5:24, Rom 13:14, Eph 2:3), the eyes and the world (1Jo 2:16, 1Jo 2:17), the devil whose desires the hearers do (Joh 8:44), and other things that enter and choke the word (Mar 4:19); the person carries out desires that belong to another source.
    nodes here: #1420476 #1454286 #1475365 #1490413 #1490612 #1491023 #1491913 #1510189 #1510192 #1510699; traces #25210
#25624 [layer-3.1/statement/inner_being, older] Desire of the flesh is met by a counter-act of the believer: walking by the Spirit so as not to gratify it (Gal 5:16), crucifying the flesh with its desires (Gal 5:24), making no provision for it (Rom 13:14), putting off the old self corrupt through deceitful desires (Eph 4:22) and putting evil desire to death (Col 3:5); at Gal 5:17 the desires of the flesh and of the Spirit oppose each other.
    nodes here: #1475365 #1490413 #1490612 #1491023 #1492999 #1495871; traces #25210
#25625 [layer-3.1/statement/inner_being, older] Desire is acted out in conduct: the grumblers of Jude 16 follow their own sinful desires beside loud boasting, the cities of Jude 7 pursued other flesh, and at Jam 4:2 desire that does not have turns to murder, fighting and quarrelling.
    nodes here: #1506775 #1512255 #1512352; traces #23752 #24166 #25256 #25249
#25626 [layer-3.1/party/inner_being, older] The desire of a person is granted, satisfied, heard or cut off by another: the Lord gives the desires of the heart (Psa 37:4, Psa 21:2, Psa 20:4), hears the desire of the afflicted (Psa 10:17), fulfils and satisfies it (Psa 145:16, Psa 145:19, Isa 58:11, Jer 50:19), and David or Jeroboam is to reign over what his heart desires (2Sa 3:21, 1Ki 11:37); it is taken away at Eze 24:25, broken off at Job 17:11, denied enjoyment at Ecc 6:2 and, for the wicked, not granted (Psa 140:8, Psa 112:10).
    nodes here: #1141085 #1141086 #1145078 #1163399 #1163400 #1237406 #1248439 #1260798 #1261572 #1261610 #1262107 #1264119 #1264347 #1264373 #1275755 #1276165 #1278508 #1278654 #1281282 #1287506 #1294111 #1294130 #1319488 #1351947 #1351949; traces #25211 #25223 #25240 #25245
#25627 [layer-3.1/statement/inner_being, older] Desire is drawn by a quality of its object: the tree seen as good for food and to be desired to make one wise (Gen 3:6), the rules of the Lord more to be desired than gold (Psa 19:10), steadfast love as what is desired in a man (Pro 19:22); wisdom outweighs what one may desire (Pro 3:15, Pro 8:11), and the servant has no beauty to draw desire (Isa 53:2).
    nodes here: #994221 #1263531 #1278399 #1280572 #1280584 #1307393; traces #25212 #25224 #25257 #25266 #25238
#25628 [layer-3.1/link/inner_being, older] Seeing comes before desiring and desiring before taking: at Gen 3:6 the woman saw the tree as desirable, took of its fruit, ate and gave to her husband, and at Deu 21:11 a man sees a beautiful captive and desires to take her as wife.
    nodes here: #994221 #1081735; traces #25257 #25242
#25629 [layer-3.1/party/inner_being, older] Desire is directed at another person: the woman toward her husband, who rules over her (Gen 3:16), the beloved toward her (Song 7:10), the king toward the beauty of the bride (Psa 45:11), a man toward a captive woman (Deu 21:11), Paul toward the Thessalonians with great desire to see them (1Th 2:8, 1Th 2:17) and toward Christ, to depart and be with him (Phili 1:23); at Gen 4:7 sin is the one whose desire is for Cain, and he must rule over it.
    nodes here: #979796 #993065 #993066 #1081735 #1263482 #1290189 #1494055 #1497039 #1497263; traces #25213 #25225 #25232 #24011
#25630 [layer-3.1/statement/inner_being, older] The longing for a good to come stands in a circumstance of lack or delay: prophets and kings did not see it (Luk 10:24), the disciples will not see it (Luk 17:22), Esau was rejected though he sought it with tears (Heb 12:17), Herod had long desired to see Jesus (Luk 23:8), and the prophet did not desire the day of sickness (Jer 17:16).
    nodes here: #1264078 #1325406 #1389644 #1431409 #1433964 #1436673 #1437267 #1502956 #1504011 #1508411 #1514898; traces #25214
#25631 [layer-3.1/link/inner_being, older] The willing of the good stands beside its doing: at Rom 7:18 the desire to do right is present without the ability to carry it out, at 2Cor 8:10 and 2Cor 8:11 the desire begun a year earlier is to be matched by completing, at Heb 13:18 the desire is to act honourably, and at 2Ti 3:12 the desire to live a godly life is followed by persecution.
    nodes here: #1478213 #1478338 #1483265 #1483278 #1483286 #1488155 #1488745 #1488746 #1499199 #1500128 #1503566 #1503926; traces #25215
#25632 [layer-3.1/statement/inner_being, older] A person acts by their own will, free of compulsion: each drank as he desired under the edict (Est 1:8), the Levite comes when he desires (Deu 18:6), Jesus called those he desired (Mar 3:13), the witnesses strike as often as they desire (Rev 11:6), slaves were freed according to their desire (Jer 34:16), and the remnant desire to return to Judah (Jer 44:14).
    nodes here: #1068319 #1068321 #1068322 #1233824 #1280750 #1280751 #1289201 #1319422 #1319460 #1319461 #1425251 #1482997 #1516640; traces #25216 #25228 #25263
#25633 [layer-3.1/statement/inner_being, older] The working of the will is given a measure by what stands with it: at 1Cor 7:37 the desire is held under control by one firmly established in his heart, and at Pro 19:2 desire without knowledge is not good, set beside haste that misses the way.
    nodes here: #1280751 #1482997; traces #25252 #25236
#25634 [layer-3.1/statement/inner_being, older] The desiring is located in the soul: at Exo 15:9, Pro 13:2, Song 6:12, Isa 58:10, Isa 58:11, Jer 34:16, Jer 44:14, Jer 50:19 and Mic 7:3 the word rendered desire is nephesh, the soul, so the soul itself is the one that reaches out, and at Pro 19:2 the soul stands for the person who desires.
    nodes here: #1005420 #1276606 #1280751 #1289201 #1294111 #1294130 #1319422 #1319460 #1319488 #1393530; traces #25235 #25236
#25635 [layer-3.1/statement/inner_being, older] Desire is set on food, drink and the goods of the body: meat eaten in the towns as much as one desires (Deu 12:15, Deu 12:20, Deu 12:21), whatever the appetite craves (Deu 14:26), the first-ripe fig (Mic 7:1), what fell from the table of the rich man (Luk 16:21), old wine over new (Luk 5:39) and what the eyes desired (Ecc 2:10); at Ecc 12:5 desire fails as a man goes to his eternal home.
    nodes here: #1068261 #1068269 #1075497 #1079468 #1280139 #1280155 #1284867 #1284979 #1393833 #1430741 #1434191; traces #25218 #25230 #25234 #25259 #25244
#25636 [layer-3.1/party/inner_being, older] The desire of one person is met by another who sets its measure: Hiram supplied timber as Solomon desired (1Ki 5:8, 1Ki 5:10, 1Ki 9:11), Solomon gave the queen of Sheba what she desired (1Ki 10:13, 2Ch 9:12), the young woman was given what she desired (Est 2:13), the king promises Barzillai what he desires (2Sa 19:38), the Ziphites offer to meet the desire of the king (1Sa 23:20) and Jesus grants the woman as she desires (Mat 15:28); Job did not withhold what the poor desired (Job 31:16).
    nodes here: #1131776 #1144046 #1155309 #1157247 #1163439 #1163441 #1163460 #1202270 #1231771 #1231772 #1240892 #1407335; traces #25219 #25231 #25260 #25243 #25264
#25637 [layer-3.1/statement/inner_being, older] At 1Sa 18:25 a stated desire covers a hidden plan: Saul has David told that the king desires no bride-price but foreskins of the Philistines, while his thought is to make David fall by their hand.
    nodes here: #1125661; traces #23453
#25638 [layer-3.1/statement/inner_being, older] Desire is set on what is forbidden or harmful: the wife and goods of the neighbour (Deu 5:21), the beauty of the adulteress (Pro 6:25), evil (Pro 21:10, 1Cor 10:6), violence (Pro 13:2), the company of evil men (Pro 24:1), the fill of plunder (Exo 15:9) and the evil wish uttered by the great man (Mic 7:3); at Psa 10:3 the craving of the wicked is itself what he boasts of.
    nodes here: #1005420 #1071309 #1248502 #1248503 #1255199 #1260330 #1276606 #1278340 #1280166 #1280182 #1281289 #1307342 #1393530 #1420476 #1454286 #1475365 #1483259 #1490413 #1490612 #1491023 #1491913 #1492999 #1495871 #1499203 #1499215 #1506396 #1506775 #1506795 #1509559 #1509573 #1510189 #1510192 #1510699 #1512255 #1512352; traces #25222 #23749 #24163
#25639 [layer-3.1/link/inner_being, older] The outcome of desire follows the one who desires: the desire of the righteous is granted and ends in good (Pro 10:24, Pro 11:23), a fulfilled desire brings sweetness and is called a tree of life (Pro 13:12, Pro 13:19), the desire of the wicked perishes (Psa 112:10), and the desire of the sluggard kills him because his hands refuse to labour (Pro 21:25).
    nodes here: #1248439 #1275755 #1276165 #1278508 #1278654 #1281282; traces #25237
#25640 [layer-3.1/statement/inner_being, older] Desire reaches toward a good not yet had: to see what the disciples see (Luk 10:24), a day of the Son of Man (Luk 17:22), the Passover before suffering (Luk 22:15), a sight of Jesus (Luk 23:8), the blessing (Heb 12:17), a better, heavenly country (Heb 11:16), life and good days (Psa 34:12, 1Pe 3:10), the water of life (Rev 22:17) and, under a woe, the day of the Lord (Amo 5:18).
    nodes here: #1264078 #1325406 #1389644 #1431409 #1433964 #1436673 #1437267 #1502956 #1504011 #1508411 #1514898; traces #25214 #25226 #25255
#25641 [layer-3.1/statement/inner_being, older] Desire for the good is a pursuit urged on the hearer: to earnestly desire the higher gifts (1Cor 12:31), to seek the spiritual gifts after love (1Cor 14:1), to desire to prophesy (1Cor 14:39), to aspire to oversight (1Ti 3:1) and to show the same earnestness (Heb 6:11); the heart desire of Paul is joined to prayer (Rom 10:1).
    nodes here: #1478213 #1478338 #1483265 #1483278 #1483286 #1488155 #1488745 #1488746 #1499199 #1500128 #1503566 #1503926; traces #25215 #25227 #24164 #25253
#25642 [layer-3.1/statement/inner_being, older] Desire is set on God himself, his name and his remembrance: no one on earth is desired besides him (Psa 73:25), his name is the desire of the soul (Isa 26:8), Judah, having sworn with the whole heart, sought him with the whole of their will and found him (2Ch 15:15); at Job 21:14 the wicked say they do not desire the knowledge of his ways.
    nodes here: #1207899 #1238012 #1264014 #1264016 #1304303; traces #25217 #25229
#25643 [layer-3.1/link/inner_being, older] Desire works in a sequence that ends in harm: at Jam 1:14 and Jam 1:15 a person is drawn and baited by a desire that is his own, which conceives and gives birth to sin, and sin grown brings death; at 1Ti 6:9 the wish to be rich leads into temptation, a snare and further harmful desires whose end is ruin and destruction.
    nodes here: #1499203 #1499215 #1506396 #1506795; traces #24594 #24595 #24731 #25248 #25250
#25644 [layer-3.1/statement/inner_being, older] The desiring is stopped by a negator that reaches it: forbidden by command at Deu 5:21, Pro 6:25, Pro 23:3, Pro 23:6, Pro 24:1 and 1Cor 10:6; denied as a fact by the speaker at Job 21:14, Jer 17:16, Heb 10:5, Heb 10:8 and Luk 5:39; the gratifying of the flesh refused at Rom 13:14 and Gal 5:16; and the enemies are not to voice their desire, nor the wicked be granted theirs, at Psa 35:25 and Psa 140:8.
    nodes here: #1071309 #1238012 #1255199 #1260330 #1280139 #1280155 #1280166 #1280182 #1325406 #1430741 #1475365 #1483259 #1490612 #1502533 #1502541; traces #25290 #25291 #25298 #25310
#25645 [layer-3.1/statement/inner_being, older] What is desired is ranked against another thing or named by its quality: steadfast love and mercy over sacrifice (Hos 6:6, Mat 9:13, Mat 12:7), the rules of the Lord over gold (Psa 19:10), wisdom over the things desired (Pro 3:15, Pro 8:11), being with Christ as far better (Phili 1:23), a better country (Heb 11:16), the higher and spiritual gifts (1Cor 12:31, 1Cor 14:1), and an object called beautiful, good, evil, other, new, right, noble or godly (Deu 21:11, Psa 34:12, Pro 21:10, Mar 4:19, Luk 5:39, Rom 7:18, 1Ti 3:1, 2Ti 3:12).
    nodes here: #1081735 #1263531 #1264078 #1278340 #1280572 #1280584 #1386335 #1410189 #1412801 #1420476 #1462070 #1483265 #1483278 #1494055 #1499199 #1500128 #1502956 #1503566 #1508411; traces #25292 #25296 #25299 #25294
#25646 [layer-3.1/statement/inner_being, older] The desire is stated as unmet by a negated sequel: the seeing does not come (Luk 10:24, Luk 17:22), the blessing is refused to Esau (Heb 12:17), the right is not carried out (Rom 7:18), the remnant do not return (Jer 44:14), goods are held without the power to enjoy them (Ecc 6:2), those who desire do not have (Jam 4:2), and at Isa 53:2 no form or beauty is there to draw desire to the servant.
    nodes here: #1307393 #1319460 #1319461 #1431409 #1436673 #1478338 #1504011 #1506775; traces #25293 #25305 #25351 #25344
#25647 [layer-3.1/party/inner_being, older] God is the one toward whom human desire is turned and from whom its answer comes: he hears, grants, allows by his blessing and his chosen place, makes it prosper or takes it away (Deu 12:15, Deu 12:20, Deu 12:21, Deu 14:26, Deu 18:6, 2Sa 23:5, Psa 10:17, Psa 37:4, Isa 58:11, Jer 50:19, Eze 24:25), the request of the lips is not withheld (Psa 21:2), the rich man lacks nothing he desires (Ecc 6:2), and desire is put to him as a request at Horeb, against the wicked and for Israel (Deu 18:16, Psa 140:8, Rom 10:1).
    nodes here: #1068261 #1068269 #1068319 #1068321 #1068322 #1073826 #1075497 #1079468 #1145078 #1260330 #1261610 #1264347 #1264373 #1287506 #1294130 #1319488 #1351947 #1351949 #1478213; traces #25328 #25327 #25297 #25317 #25303 #25280
#25648 [layer-3.1/link/inner_being, older] Desire is carried into asking: the queen receives what she desired and asked (1Ki 10:13, 2Ch 9:12), the desire to learn is to be met by asking husbands at home (1Cor 14:35), not asking is why they do not have (Jam 4:2), and at Mic 7:3 the rulers ask for a bribe while the great man utters his desire, the two joined in one work.
    nodes here: #1155309 #1202270 #1393530 #1483510 #1506775; traces #25338 #25339 #25340 #25341
#25649 [layer-3.1/statement/inner_being, older] The desire is measured by knowing and control: at Pro 19:2 desire lacking knowledge is judged not good, at 1Ti 1:7 the desire to teach the law lacks understanding, at Song 6:12 the soul acts before awareness, and at 1Cor 7:37 the will is held under control with no necessity pressing on it.
    nodes here: #1280750 #1280751 #1289201 #1482997 #1498825; traces #25301 #25302 #25304 #25311
#25650 [layer-3.1/statement/inner_being, older] The desire is given a degree, a duration or a moral quality: an affectionate and great longing pressed into eager effort (1Th 2:8, 1Th 2:17), a desire held long (Luk 23:8) or begun a year earlier (2Cor 8:10), and desire named evil, senseless, harmful or unnatural (Col 3:5, 1Ti 6:9, Jude 7).
    nodes here: #1433964 #1495871 #1497039 #1497263 #1499203 #1499215 #1512352; traces #25309 #25314 #25313
#25651 [layer-3.1/link/inner_being, older] At Jer 34:16 the slaves were set free according to their own desire, and taking them back into subjection is called profaning the name of the Lord: overriding the will of another person is set against God.
    nodes here: #1319422; traces #25306 #25348
#25652 [layer-3.1/statement/inner_being, older] The desire is held by the soul or the heart as its owner: the soul desires at Deu 18:6, 2Sa 3:21, 1Ki 11:37, Pro 21:10, Mic 7:1 and Ecc 6:2, the heart holds its desires, plans and petitions at Job 17:11, Psa 20:4 and Psa 37:4, the enemies speak of their soul at Psa 35:25, the wicked boasts of what his soul desires at Psa 10:3, and at Eph 2:3 the wills of flesh and mind are carried out.
    nodes here: #1068321 #1068322 #1141085 #1163399 #1237406 #1248502 #1255199 #1260798 #1264373 #1278340 #1287506 #1393833 #1491913; traces #25271 #25272 #25273 #25276 #25279 #25288 #25289 #25277 #25284
#25653 [layer-3.1/party/inner_being, older] God is the subject of the willing, moving from himself toward what he chooses: a place to dwell (Psa 68:16, Psa 132:13), steadfast love (Hos 6:6), the one he delights in (Mat 27:43), the saving of people (1Ti 2:4), the showing of his wrath and power (Rom 9:22) and of his unchanging purpose (Heb 6:17).
    nodes here: #1263505 #1263571 #1386335 #1411906 #1474616 #1499236 #1503824; traces #25320 #25325 #25269 #25333 #25281
#25654 [layer-3.1/party/inner_being, older] Human desire is turned toward God, Christ or his day, or away from him: Job would argue his case with God (Job 13:3), the wicked do not desire his ways (Job 21:14) and renounce him (Psa 10:3), Judah seeks him (2Ch 15:15), his name is desired (Isa 26:8), the day of the Lord is desired under a woe (Amo 5:18), people seek to see Jesus (Luk 8:20, Luk 23:8), Paul desires to be with Christ (Phili 1:23), and the fathers reach for a heavenly country (Heb 11:16).
    nodes here: #1068261 #1068269 #1068319 #1068321 #1068322 #1073826 #1075497 #1079468 #1145078 #1207899 #1236506 #1238012 #1248502 #1248503 #1260330 #1261610 #1264373 #1287506 #1294130 #1304303 #1389644 #1431099 #1433964 #1435785 #1436673 #1438515 #1475365 #1478213 #1490413 #1494055 #1497039 #1498753 #1500128 #1502956 #1510699; traces #25326 #25321
#25655 [layer-3.1/statement/inner_being, older] Desire is directed at another person or at what belongs to another: the woman at the tree and at her husband (Gen 3:6, Gen 3:16), the goods of a neighbour (Deu 5:21), a captive seen as beautiful (Deu 21:11), the beauty of the bride or of the adulteress (Psa 45:11, Pro 6:25), the fall of David (1Sa 18:25), evil men (Pro 24:1), and the readers Paul longs to see (1Th 2:8, 1Th 2:17).
    nodes here: #979796 #994221 #1071309 #1081735 #1125661 #1263482 #1276606 #1278340 #1278399 #1280166 #1280182 #1284867 #1289201 #1351947 #1351949 #1483286 #1497039 #1497263 #1498571; traces #25330 #25324 #25342 #25343
#25656 [layer-3.1/statement/inner_being, older] Desire aims at an act, a state or a life of the one who desires: to build (1Ki 9:1, 1Ki 9:19, 2Ch 8:6), life (Psa 34:12), freedom (Jer 34:16), a place to live or return to (Jer 42:22, Jer 44:14), to justify oneself (Luk 10:29), to learn (1Cor 14:35), riches (1Ti 6:9), marriage (1Ti 5:11), a godly life (2Ti 3:12), to know the charge (Act 22:30, Act 23:28), to be fed or to eat the Passover (Luk 16:21, Luk 22:15), and to see Jesus (Luk 8:20, Luk 23:8).
    nodes here: #979796 #994221 #1125661 #1163424 #1163425 #1163884 #1163885 #1211828 #1211829 #1233824 #1264078 #1276606 #1284867 #1289201 #1319422 #1319488 #1335685 #1425251 #1431099 #1431409 #1433964 #1434191 #1435785 #1436673 #1437267 #1438515 #1439743 #1462070 #1467659 #1467877 #1475365 #1483510 #1488745 #1490413 #1492999 #1498753 #1498825 #1499203 #1499215 #1500128 #1503566 #1504011 #1510699; traces #25329 #25355 #25322 #25286 #25285 #25268 #25267 #25278 #25307
#25657 [layer-3.1/party/inner_being, older] One person meets or measures the desire of another: Hiram and Solomon (1Ki 5:8, 1Ki 5:10, 1Ki 9:11), Solomon and the queen (1Ki 10:13, 2Ch 9:12), Abner and David (2Sa 3:21), the king and Chimham (2Sa 19:38), the keepers and the young woman (Est 2:13), Saul and the one thing he names as wanted (1Sa 18:25), and Jesus and the woman (Mat 15:28).
    nodes here: #1125661 #1141085 #1141086 #1144046 #1155309 #1157247 #1163439 #1163441 #1163460 #1202270 #1231771 #1231772 #1407335; traces #25323 #25331 #25275
#25658 [layer-3.1/link/inner_being, older] At Mat 15:28 the great faith of the Canaanite woman stands before the granting of what she desires: faith precedes the meeting of her desire and her daughter is healed.
    nodes here: #1407335; traces #25345
#25659 [layer-3.1/link/inner_being, older] The end of desire is set beside wrath or good: carrying out the desires of flesh and mind goes with being by nature children of wrath (Eph 2:3), the expectation of the wicked ends in wrath while the desire of the righteous ends in good (Pro 11:23), the wicked man is angry and his desire perishes (Psa 112:10), and fools count turning from evil an abomination where a fulfilled desire is sweet (Pro 13:19).
    nodes here: #1248439 #1275755 #1276165 #1491913; traces #25334 #25335 #25336 #25332 #25300
#25660 [layer-3.1/statement/inner_being, older] Desire issues in speech and gain-seeking: the wicked boasts of his desires while the one greedy for gain curses the Lord (Psa 10:3), those who follow their own desires are loud-mouthed and flatter for advantage (Jude 16), and the wish to have the readers circumcised serves a boast in their flesh (Gal 6:13).
    nodes here: #1248502 #1248503 #1490488 #1512255; traces #25346 #25347 #25352 #25353 #25354
#25661 [layer-3.1/statement/inner_being, older] At Deu 12:15 the eating of meat as one desires is measured by the blessing the Lord has given: the desire is free within a measure that God sets.
    nodes here: #1079468; traces #25350
#25662 [layer-3.1/statement/inner_being, older] The willing has a scope of persons: the people God wills to be saved (1Ti 2:4), those who desire to live a godly life (2Ti 3:12) and each one of the readers whose earnestness is desired (Heb 6:11).
    nodes here: #1499236 #1503926; traces #25315
#25663 [layer-3.1/party/inner_being, older] The desire is named by its owner, and the owner gives it its character: the poor, the afflicted, those who fear him, the righteous and the sluggard (Job 31:16, Psa 10:17, Isa 58:10, Psa 145:19, Pro 10:24, Pro 21:25), the great man and the devil (Mic 7:3, Joh 8:44), the flesh, the eyes and the world (Rom 13:14, Gal 5:16, Gal 5:17, Gal 5:24, 1Jo 2:16, 1Jo 2:17), and the person whose own desire it is (Jam 1:14, 2Pe 3:3, Jude 16); at 1Jo 2:16 these desires are denied an origin in the Father.
    nodes here: #1240892 #1261572 #1261610 #1262107 #1278508 #1278654 #1294111 #1393530 #1420476 #1454286 #1475365 #1490413 #1490612 #1491023 #1492999 #1498753 #1499199 #1499215 #1506396 #1509573 #1510189 #1510192 #1510699 #1512255; traces #25282 #25283 #25295 #25316
#25664 [layer-3.1/link/inner_being, older] Wishing is set beside its completion: at 2Cor 8:10 the readers began not only to do the work but also to desire it, and at Luk 14:28 the one wishing to build first sits down to count the cost before acting.
    nodes here: #1439743 #1488155; traces #25312 #25308
#25665 [layer-3.1/statement/inner_being, older] At 1Ti 2:8 the prayer Paul desires of the men is set in a circumstance that excludes anger and quarrelling, with holy hands lifted wherever they pray.
    nodes here: #1498571; traces #25337
#25666 [layer-3.1/link/inner_being, older] The wish to build is weighed before it is acted on and measured by its finish: at Luk 14:28 the one desiring a tower first counts the cost to see whether he can complete it, at 1Ki 9:1 Solomon finished what he desired to build, and at 1Cor 7:37 the man with his desire under control has also determined it in his heart.
    nodes here: #1163424 #1163425 #1439743 #1482997; traces #25356 #25379 #25435 #25366
#25667 [layer-3.1/party/inner_being, older] The willing of God or of Christ goes with choosing and calling: the Lord chose Zion and desired it (Psa 132:13), Jesus called to him those he desired (Mar 3:13), and after the saying that God desires mercy Jesus says he came to call sinners (Mat 9:13).
    nodes here: #1263505 #1410189 #1425251; traces #25365 #25358 #25357
#25668 [layer-3.1/statement/inner_being, older] The desire of the soul to eat or to come is set within what the Lord chooses and commands: the herd is slaughtered as he commanded and the meat then eaten as one desires (Deu 12:21), and the Levite comes when he desires to the place the Lord will choose (Deu 18:6).
    nodes here: #1068319 #1068321 #1068322 #1075497; traces #25364 #25370 #25475
#25669 [layer-3.1/link/inner_being, older] At Isa 1:29 the people desired the oaks and chose the gardens, and shame and blushing are the outcome set around that desiring: the desire for what replaces God ends in shame.
    nodes here: #1307342; traces #25459
#25670 [layer-3.1/link/inner_being, older] At Heb 11:16 those who reach for a better, heavenly country are those God is not ashamed to be called the God of, and he has a city prepared for them: their desire is answered by his owning them.
    nodes here: #1502956; traces #25359 #25460
#25671 [layer-3.1/party/inner_being, older] The wicked are named as owners of desire, and its course is set against the righteous: the plea is that their desires not be granted lest they be exalted (Psa 140:8), their desire perishes (Psa 112:10), the soul of the wicked desires evil and his neighbour finds no mercy (Pro 21:10), the treacherous desire violence (Pro 13:2), the one who isolates himself seeks his own desire against sound judgment (Pro 18:1), and the dread of the wicked comes upon him where the desire of the righteous is granted (Pro 10:24, Pro 11:23, Pro 13:19).
    nodes here: #1248439 #1248502 #1248503 #1260330 #1275755 #1276165 #1276606 #1278340 #1278654 #1281289; traces #25363 #25414 #25399 #25415 #25424 #25431 #25422 #25403
#25672 [layer-3.1/statement/inner_being, older] The willing passes into an outward act of office or speech: desiring to know the charge, the tribune commands the council to meet and brings Paul before it (Act 22:30, Act 23:28), desiring to do the Jews a favour Felix leaves Paul in prison (Act 24:27), desiring to justify himself the lawyer asks who his neighbour is (Luk 10:29), and Elihu desires to justify Job (Job 33:32).
    nodes here: #1236674 #1435785 #1462070 #1467659 #1467877; traces #25372 #25376 #25390 #25471 #25472
#25673 [layer-3.1/statement/inner_being, older] The meeting of desire rests on a lasting ground on the side of God: the everlasting covenant, ordered and secure, on which David rests the prospering of his desire (2Sa 23:5), and the continual guiding of the Lord before he satisfies the desire in scorched places (Isa 58:11).
    nodes here: #1145078 #1294130; traces #25371 #25377 #25443
#25674 [layer-3.1/link/inner_being, older] Desire set on wrong ends is linked to what follows it: enticing by desire leads to sin and then death (Jam 1:14, Jam 1:15), the desire to be rich leads into temptation, senseless desires, ruin and destruction (1Ti 6:9), corruption in the world comes because of sinful desire (2Pe 1:4), and the pursuit of other flesh ends in eternal fire (Jude 7).
    nodes here: #1499203 #1499215 #1506396 #1506795 #1509559 #1512352; traces #25396 #25402 #25410 #25411 #25427 #25378 #25413
#25675 [layer-3.1/statement/inner_being, older] At Ecc 12:5 desire fails in the picture of old age, among fears of what is high and terrors in the way, as man goes to his eternal home.
    nodes here: #1284867; traces #25394 #25425 #25378
#25676 [layer-3.1/statement/inner_being, older] Evil desire is named among the earthly things to be put to death (Col 3:5), and at Mic 7:3 the evil desire the great man utters stands with hands set on evil and with the judge who asks a bribe: the evil quality of the desire calls for its death.
    nodes here: #1393530 #1495871; traces #25401 #25417 #25374
#25677 [layer-3.1/statement/inner_being, older] Desire stands with delight, pleasure and gladness: the tree is a delight to the eyes as well as desirable (Gen 3:6), delight in the Lord comes first and the desires of the heart are given (Psa 37:4), pleasure in toil follows what the eyes desired (Ecc 2:10) while the power to enjoy is withheld at Ecc 6:2, the delight of the eyes stands beside the desire of the soul (Eze 24:25), Herod and the sailors are glad (Luk 23:8, Psa 107:30), Judah rejoices (2Ch 15:15), the meal eaten as one desires ends in rejoicing (Deu 14:26), and at Heb 10:8 desire and pleasure in sacrifices are denied together.
    nodes here: #994221 #1068269 #1207899 #1264119 #1264373 #1284979 #1287506 #1304303 #1351947 #1351949 #1433964 #1502541; traces #25386 #25387 #25388 #25389 #25429 #25436 #25437
#25678 [layer-3.1/statement/inner_being, older] At Job 21:14 the wicked tell God to depart from them and refuse to desire the knowledge of his ways in one saying: the refusal of God and the refusal of his ways go together.
    nodes here: #1238012; traces #25393
#25679 [layer-3.1/statement/inner_being, older] The desire is set on a named good: to depart and be with Christ (Phili 1:23), to hear the views of Paul or what the disciples hear (Act 28:22, Luk 10:24), earnestness toward the full assurance of hope (Heb 6:11), holy hands in prayer and a godly life (1Ti 2:8, 2Ti 3:12), a noble task (1Ti 3:1), mercy (Mat 9:13, Mat 12:7), and the name of the Lord, waited for in the path of his judgments (Isa 26:8).
    nodes here: #1304303 #1410189 #1412801 #1431409 #1468247 #1494055 #1498571 #1499199 #1500128 #1503926; traces #25395 #25447 #25407 #25465 #25438 #25461 #25430 #25373
#25680 [layer-3.1/statement/inner_being, older] The desire is set on harm, evil or what belongs to another: to destroy (Exo 15:9), violence (Pro 13:2), evil (1Cor 10:6), the company of evil men, forbidden together with envy of them (Pro 24:1), and the goods of another, where desire stands in parallel with coveting and greed (Deu 5:21, Jam 4:2, Psa 10:3, Col 3:5); at Pro 6:25 the forbidden desire is placed in the heart.
    nodes here: #1005420 #1071309 #1248502 #1248503 #1276606 #1280166 #1280182 #1483259 #1495871 #1506775; traces #25397 #25416 #25418 #25470 #25441 #25442 #25453
#25681 [layer-3.1/link/inner_being, older] At Jam 4:2 desire that does not have is followed by murder, and coveting that cannot obtain by fighting and quarrelling: unmet desire passes into violence against others.
    nodes here: #1506775; traces #25369 #25474
#25682 [layer-3.1/statement/inner_being, older] At Jer 17:16 the prophet denies having desired the day of sickness he must announce: the desire is refused toward the harm that falls on others.
    nodes here: #1325406; traces #25404
#25683 [layer-3.1/statement/inner_being, older] At Deu 18:16 the people asked of the Lord not to hear his voice again or see the great fire, lest they die: the desire is a refusal of hearing that is driven by fear of death.
    nodes here: #1073826; traces #25398 #25448
#25684 [layer-3.1/statement/inner_being, older] The remnant desire to go to Egypt and later to return to Judah, and the circumstance set around that desire is death by sword, famine and pestilence in the place they go to and no escape to return (Jer 42:22, Jer 44:14).
    nodes here: #1319460 #1319461 #1335685; traces #25400 #25412
#25685 [layer-3.1/statement/inner_being, older] At Isa 53:2 the servant grows like a root out of dry ground, the circumstance in which no form or beauty draws desire to him.
    nodes here: #1307393; traces #25405
#25686 [layer-3.1/statement/inner_being, older] The desire is given strength or a settled ground: Jesus desires with desire, rendered earnestly, to eat the Passover (Luk 22:15), the man firm in his heart holds his desire under control (1Cor 7:37), and the writers desire to act honourably with a clear conscience (Heb 13:18).
    nodes here: #1437267 #1482997 #1503566; traces #25406 #25426 #25456 #25367
#25687 [layer-3.1/party/inner_being, older] God who wills to show his wrath and power bears with great patience the vessels of wrath made ready for destruction (Rom 9:22), and his willing to show the heirs his unchangeable purpose is sealed with an oath (Heb 6:17): the willing of God is held with patience and made sure by an oath.
    nodes here: #1474616 #1503824; traces #25408 #25469 #25396
#25688 [layer-3.1/link/inner_being, older] At Mat 12:7 not knowing that God desires mercy and not sacrifice is given as the reason the guiltless were condemned: ignorance of what God desires leads to wrong judgment of others.
    nodes here: #1412801; traces #25375 #25467
#25689 [layer-3.1/statement/inner_being, older] At 2Pe 3:3 following their own sinful desires is set in a circumstance: scoffers come in the last days, scoffing as they follow them.
    nodes here: #1509573; traces #25409
#25690 [layer-3.1/statement/inner_being, older] Desire is enacted outwardly: those who follow their own desires flatter faces to gain advantage (Jude 16), and the witnesses strike the earth with plagues as often as they desire (Rev 11:6).
    nodes here: #1512255 #1516640; traces #25466 #25380
#25691 [layer-3.1/party/inner_being, older] Another meets or ends the desire: God with an open hand satisfies it (Psa 145:16), the Lord satisfies it in scorched places and Israel is satisfied on the hills (Isa 58:11, Jer 50:19), the hearer who pours himself out satisfies the desire of the afflicted (Isa 58:10), the Lord hears it and fulfils it for those who fear him (Psa 10:17, Psa 145:19), a blessing asks that the plans be fulfilled with the heart desire (Psa 20:4), and reign is offered over what the heart desires (2Sa 3:21, 1Ki 11:37); God takes away the stronghold and the desire of the soul (Eze 24:25), and the plans of Job are broken off (Job 17:11).
    nodes here: #1141085 #1141086 #1163399 #1163400 #1237406 #1260798 #1261572 #1261610 #1262107 #1294111 #1294130 #1319488 #1351947 #1351949; traces #25432 #25434 #25446 #25423 #25440 #25444 #25468
#25692 [layer-3.1/party/inner_being, older] Desire is answered by rule: the husband rules over the woman whose desire is for him (Gen 3:16), and Cain must rule over sin whose desire is for him (Gen 4:7).
    nodes here: #979796 #993065 #993066; traces #25439
#25693 [layer-3.1/statement/inner_being, older] The heart is named as the owner of the desire (Psa 21:2, Rom 10:1, Psa 37:4, Job 17:11, 1Sa 23:20, 2Sa 3:21), and elsewhere stands beside it as the seat of oath, strength, sickness, pleasure, firmness and presence (2Ch 15:15, Psa 10:17, Pro 13:12, Ecc 2:10, 1Cor 7:37, 1Th 2:17, Psa 35:25); at Eph 2:3 the mind stands beside the flesh as an owner of the desires carried out.
    nodes here: #1131776 #1141085 #1141086 #1207899 #1237406 #1255199 #1261610 #1264347 #1264373 #1281282 #1284979 #1478213 #1482997 #1491913 #1497263; traces #25452 #25454 #25455
#25694 [layer-3.1/link/inner_being, older] Hearing stands beside desire: Hiram heard the message before offering what Solomon desires (1Ki 5:8), Herod had heard about Jesus, long desired to see him and hoped to see a sign (Luk 23:8), those who desire to be under the law are asked whether they listen to it (Gal 4:21), and the one who hears and the one who desires are invited to come and take the water of life (Rev 22:17).
    nodes here: #1157247 #1433964 #1490579 #1514898; traces #25449 #25450 #25451 #25464
#25695 [layer-3.1/statement/inner_being, older] At 1Cor 14:35 the desire to learn is set in the circumstance of the church gathering, where speaking is called shameful and asking at home is given in its place.
    nodes here: #1483510; traces #25462
#25696 [layer-3.1/statement/inner_being, older] At Ecc 6:2 God gives a man wealth, possessions and honour so that he lacks nothing he desires, yet he is not given power to enjoy them, and this is judged a grievous evil.
    nodes here: #1287506; traces #25458 #25419
#25697 [layer-3.1/link/inner_being, older] At Mar 4:19 the desires for other things are listed with worldly cares and the deceit that riches work as what enters in and chokes the word, so that it bears no fruit.
    nodes here: #1420476; traces #25362 #25383
#25698 [layer-3.1/link/inner_being, older] The course of desire works on the one who desires: hope deferred makes the heart sick where a fulfilled desire is called a tree of life (Pro 13:12), a fulfilled desire is sweet while fools refuse to turn from evil (Pro 13:19), and the desire of the sluggard kills him (Pro 21:25).
    nodes here: #1275755 #1278508 #1281282; traces #25421 #25463 #25433 #25473 #25428
#25699 [layer-3.1/statement/inner_being, older] Desire is joined to deceit: the desires of the old self are deceitful (Eph 4:22), the delicacies desired are deceptive food (Pro 23:3), the one whose desires the hearers will to do is called a liar who fathers lies (Joh 8:44), and the one who desires good days must guard tongue and lips from evil and deceit (1Pe 3:10); at Pro 19:22 the poor man is set above the liar.
    nodes here: #1278399 #1280139 #1454286 #1492999 #1508411; traces #25381 #25382 #25384 #25385 #25420
#25700 [layer-3.1/statement/inner_being, older] Desire can act without knowing: desire lacking knowledge is judged not good beside haste (Pro 19:2), and at Song 6:12 the soul sets the speaker among the chariots before she is aware of it.
    nodes here: #1280750 #1280751 #1289201; traces #25477
#25701 [layer-3.1/link/inner_being, older] At Pro 21:25 the sluggard owns a desire whose hands refuse to labour, and that refusal is why the desire kills him; at Psa 10:3 the wicked who boasts of his desires goes on to renounce the Lord.
    nodes here: #1248502 #1248503 #1278508; traces #25481 #25537 #25582
#25702 [layer-3.1/link/inner_being, older] At Ecc 2:10 the eyes were given what they desired and pleasure in toil followed, named as the reward of the toil: the granted desire leads into pleasure in the work.
    nodes here: #1284979; traces #25482 #25540 #25546
#25703 [layer-3.1/statement/inner_being, older] The judgment on desire met but not enjoyed is given its weight: at Ecc 6:2 it is named vanity and called a grievous evil.
    nodes here: #1287506; traces #25483 #25522
#25704 [layer-3.1/statement/inner_being, older] At Ecc 12:5 desire is the subject that fails, and mourners go about the streets in the scene that follows its failing.
    nodes here: #1284867; traces #25484 #25590
#25705 [layer-3.1/party/inner_being, older] The Lord acts on the desire as giver: he gives it or withholds it (Psa 20:4, Psa 21:2, Psa 37:4, Psa 140:8), hears the cry and saves those whose desire he fulfils (Psa 145:19), strengthens the heart of the afflicted whose desire he hears (Psa 10:17), opens his hand to satisfy it (Psa 145:16), makes the bones strong (Isa 58:11), restores Israel to his pasture (Jer 50:19), and is asked to make the help and desire of David prosper (2Sa 23:5); Paul prays for the saving of Israel (Rom 10:1) and God wills people saved (1Ti 2:4).
    nodes here: #1145078 #1260330 #1260798 #1261572 #1261610 #1262107 #1264347 #1264373 #1294130 #1319488 #1478213 #1499236; traces #25570 #25485 #25586 #25556 #25510 #25505 #25533 #25551 #25559
#25706 [layer-3.1/statement/inner_being, older] The desire is set on a ground God has already laid or takes away: his blessing and the herd he gave (Deu 12:15, Deu 12:21), territory enlarged as he promised (Deu 12:20), wealth given (Ecc 6:2), rest given (2Ch 15:15), the precious promises (2Pe 1:4), the promise to the heirs (Heb 6:17), those given to the Son (Joh 17:24), and the reign over what the soul desires into which God takes Jeroboam (1Ki 11:37); at Eze 24:25 God takes away their glory and the desire of their soul.
    nodes here: #1068261 #1075497 #1079468 #1163399 #1163400 #1207899 #1287506 #1351947 #1351949 #1454895 #1503824 #1509559; traces #25572 #25525 #25500 #25526 #25585 #25502
#25707 [layer-3.1/link/inner_being, older] Acceptance or rejection falls on the one who desires: at Heb 12:17 Esau desired to inherit the blessing, was rejected, found no chance to repent and sought it with tears, and at Gen 4:7 Cain is asked whether he will be accepted before sin is said to desire him.
    nodes here: #993065 #993066 #1504011; traces #25486 #25536 #25544 #25563
#25708 [layer-3.1/statement/inner_being, older] The desire is bound to a place of dwelling: the Levite leaves the town where he sojourns when he desires (Deu 18:6), the remnant desire to go to Egypt to sojourn there (Jer 42:22), and having come to live in Egypt they desire to return to Judah, which is denied them (Jer 44:14).
    nodes here: #1068319 #1068321 #1068322 #1319460 #1319461 #1335685; traces #25487 #25545
#25709 [layer-3.1/statement/inner_being, older] The desire reaches a settled place: the desired haven comes after the waters are made quiet (Psa 107:30), and Zion is the resting place the Lord desired for his dwelling (Psa 132:14).
    nodes here: #1263518 #1264119; traces #25507
#25710 [layer-3.1/statement/inner_being, older] Following desire is set in a former manner of life: the readers once lived in the passions of the flesh and carried out its desires (Eph 2:3), the old self to be put off is corrupt through deceitful desires (Eph 4:22), and the desires of flesh and eyes stand with pride in possessions as what is from the world (1Jo 2:16).
    nodes here: #1491913 #1492999 #1510189 #1510192; traces #25488 #25535 #25521
#25711 [layer-3.1/statement/inner_being, older] A ruler wills a course toward a prisoner: Pilate desires to release Jesus (Luk 23:20), and Felix desires to do the Jews a favour and leaves Paul bound (Act 24:27), where the wish to please others decides the course.
    nodes here: #1438515 #1467877; traces #25490 #25567
#25712 [layer-3.1/statement/inner_being, older] Love stands with the desire as its parallel, its ground or its object: desiring life goes with loving many days (Psa 34:12, 1Pe 3:10), the love of the Father is the ground of what Jesus desires, that his own see his glory (Joh 17:24), the readers had become dear to those desirous of them (1Th 2:8), and steadfast love is what God desires above sacrifice and what is desired in a man (Hos 6:6, Pro 19:22).
    nodes here: #1264078 #1278399 #1386335 #1454895 #1497039 #1508411; traces #25492 #25494 #25497 #25503
#25713 [layer-3.1/party/inner_being, older] Another party acts on what the one who desires wants: the king will do what Barzillai desires (2Sa 19:38), Hiram does what Solomon desires (1Ki 5:8), the guests do as they desire (Est 1:8), Solomon gives to the queen (1Ki 10:13, 2Ch 9:12), the young woman is given what she names (Est 2:13), Job denies withholding from the poor (Job 31:16), Jesus answers and the daughter is healed as the woman desires (Mat 15:28), Elihu asks Job to answer before stating his desire to justify him (Job 33:32), and slaves were set free according to their desire (Jer 34:16).
    nodes here: #1144046 #1155309 #1157247 #1202270 #1231771 #1231772 #1233824 #1236674 #1240892 #1319422 #1407335; traces #25565 #25571 #25523 #25558 #25524 #25512
#25714 [layer-3.1/statement/inner_being, older] Value is set beside the desire: wisdom is more precious than jewels and outweighs what one desires (Pro 3:15), the promises through which the corruption of sinful desire is escaped are precious (2Pe 1:4), and at Isa 53:2 form, majesty and beauty, the grounds of desiring, are denied to the servant.
    nodes here: #1280572 #1307393 #1509559; traces #25495 #25501
#25715 [layer-3.1/party/inner_being, older] At Psa 68:16 the many-peaked mountain looks with hatred at the mount God desired for his abode: the choice of God draws the hostile look of what was not chosen.
    nodes here: #1263571; traces #25496
#25716 [layer-3.1/party/inner_being, older] Preparing stands with what God desires and does not desire: he does not desire the sacrifices offered according to the law and prepares a body in their place (Heb 10:5, Heb 10:8), he prepares a city for those who desire a better country (Heb 11:16), and the vessels of wrath are prepared for destruction (Rom 9:22).
    nodes here: #1474616 #1502533 #1502541 #1502956; traces #25509 #25532
#25717 [layer-3.1/statement/inner_being, older] At Rev 11:6 the witnesses use their power to shut the sky and turn the waters to blood as often as they desire, during the days of their prophesying.
    nodes here: #1516640; traces #25511 #25520
#25718 [layer-3.1/statement/inner_being, older] Desire is paired with bodily lack: the hungry beside the desire of the afflicted (Isa 58:10), and the one who is thirsty beside the one who desires the water of life (Rev 22:17).
    nodes here: #1294111 #1514898; traces #25513
#25719 [layer-3.1/statement/inner_being, older] At Gen 3:16 the desire of the woman for her husband follows the surely multiplied pain of childbearing in the words spoken to her.
    nodes here: #979796; traces #25514 #25499
#25720 [layer-3.1/statement/inner_being, older] The one who desires acts it out: scoffers follow their own desires (2Pe 3:3), the hearers will to do the desires of their father (Joh 8:44), and the one who seeks his own desire breaks out against sound judgment (Pro 18:1).
    nodes here: #1281289 #1454286 #1509573; traces #25560 #25569 #25577
#25721 [layer-3.1/statement/inner_being, older] At Luk 22:15 the longing of Jesus to eat the Passover with his disciples is set before his suffering.
    nodes here: #1437267; traces #25515
#25722 [layer-3.1/link/inner_being, older] At Psa 140:8 granting the desires of the wicked is paired with furthering their evil plot, and both would end in their being exalted.
    nodes here: #1260330; traces #25518
#25723 [layer-3.1/link/inner_being, older] At Jam 4:2 the coveting that cannot obtain ends in quarrelling, and the lack is traced back to not asking.
    nodes here: #1506775; traces #25528 #25584
#25724 [layer-3.1/statement/inner_being, older] At 1Ti 2:8 quarrelling, with anger, is set outside the prayer Paul desires: the desired act is marked by what it leaves out.
    nodes here: #1498571; traces #25529
#25725 [layer-3.1/statement/inner_being, older] At 2Sa 3:21 Abner, who offers David reign over what his heart desires, is sent away in peace.
    nodes here: #1141085 #1141086; traces #25530
#25726 [layer-3.1/statement/inner_being, older] Readiness stands with the desiring: the readiness in desiring is to be matched by completing (2Cor 8:11), and being desirous of the readers makes the apostles ready to share their own selves (1Th 2:8).
    nodes here: #1488745 #1488746 #1497039; traces #25531 #25574
#25727 [layer-3.1/statement/inner_being, older] At Luk 5:39 the drinking of old wine shapes the desire so that new is not desired: what is already had sets what is wanted.
    nodes here: #1430741; traces #25534
#25728 [layer-3.1/link/inner_being, older] Desiring is set beside doing as its completion or its hindrance: the doing begun with the desiring is to be finished (2Cor 8:10, 2Cor 8:11), the opposed desires of flesh and Spirit keep the readers from doing what they want (Gal 5:17), and the man whose will is under control does well (1Cor 7:37).
    nodes here: #1482997 #1488155 #1488745 #1488746 #1491023; traces #25538 #25566
#25729 [layer-3.1/link/inner_being, older] At 1Ti 5:11 the younger widows are refused enrolment because their passions draw them away from Christ and they desire to marry: the desire is the ground of a refusal by others.
    nodes here: #1498753; traces #25539
#25730 [layer-3.1/link/inner_being, older] Keeping stands with desire: the man with authority over his own will determines to keep his betrothed (1Cor 7:37), those who desire the circumcision of others do not keep the law themselves (Gal 6:13), and the one who desires life is to keep his tongue from evil (1Pe 3:10).
    nodes here: #1482997 #1490488 #1508411; traces #25541 #25542 #25543 #25564
#25731 [layer-3.1/link/inner_being, older] At Jude 7 the pursuit of other flesh stands beside sexual immorality and is followed by the punishment of eternal fire, and at Col 3:5 evil desire stands in one list with sexual immorality.
    nodes here: #1495871 #1512352; traces #25547 #25555
#25732 [layer-3.1/statement/inner_being, older] Wealth stands with the desire: to be rich is what is wanted at 1Ti 6:9, wealth is what God gives the man whose desires are met at Ecc 6:2, and riches stand in the list of what chokes the word at Mar 4:19.
    nodes here: #1287506 #1420476 #1499203 #1499215; traces #25549
#25733 [layer-3.1/party/inner_being, older] The owner of the desire is named by station or standing: the poor (Job 31:16), the righteous whose desire is granted and ends in good (Pro 10:24, Pro 11:23), and the poor man set above the liar where steadfast love is what is desired (Pro 19:22).
    nodes here: #1240892 #1276165 #1278399 #1278654; traces #25550 #25552
#25734 [layer-3.1/party/inner_being, older] At Mat 9:13 the saying on what God desires is followed by whom Jesus calls, sinners and not the righteous: the desire of God for mercy is carried out in calling sinners.
    nodes here: #1410189; traces #25553 #25580
#25735 [layer-3.1/party/inner_being, older] At Mat 27:43 the mockers make deliverance by God hang on whether God desires the one on the cross: the desire of God is invoked in a taunt.
    nodes here: #1411906; traces #25557
#25736 [layer-3.1/statement/inner_being, older] At Act 28:22 the wish of the Jews in Rome to hear Paul is set in the circumstance of a sect spoken against everywhere.
    nodes here: #1468247; traces #25561
#25737 [layer-3.1/statement/inner_being, older] Seeking is the act joined to desire: Judah, having sworn with the whole heart, sought the Lord with their whole desire (2Ch 15:15), and the one who isolates himself seeks his own desire (Pro 18:1).
    nodes here: #1207899 #1281289; traces #25562 #25527
#25738 [layer-3.1/party/inner_being, older] Sin is named in relation to desire: at Gen 4:7 sin owns the desire and crouches at the door, and at Jam 1:15 desire gives birth to sin.
    nodes here: #993065 #993066 #1506795; traces #25578 #25579
#25739 [layer-3.1/statement/inner_being, older] At Pro 13:19 a fulfilled desire is sweet to the soul: the fulfilment is tasted by the soul that desired.
    nodes here: #1275755; traces #25581
#25740 [layer-3.1/link/inner_being, older] Taking is the act that follows desire: the woman took the fruit and gave some to her husband (Gen 3:6), the man would take the captive as wife (Deu 21:11), the young woman took what she named (Est 2:13), and the one who desires is invited to take the water of life (Rev 22:17).
    nodes here: #994221 #1081735 #1231771 #1231772 #1514898; traces #25583 #25573
#25741 [layer-3.1/statement/inner_being, older] The desire drives a pursuit: the enemy will pursue and destroy (Exo 15:9), the cities pursued other flesh (Jude 7), and the apostles endeavoured the more eagerly with great desire to see the readers (1Th 2:17).
    nodes here: #1005420 #1497263 #1512352; traces #25588
#25742 [layer-3.1/statement/inner_being, older] Knowing is what the desire is set on: the tribune wants to know the charge (Act 22:30, Act 23:28), women desire to learn (1Cor 14:35), God wills people to come to know the truth (1Ti 2:4) and to make his power known (Rom 9:22), the knowledge of God is ranked above burnt offerings (Hos 6:6) and hearers are sent to learn what God desires (Mat 9:13, Mat 12:7), while the wicked refuse knowledge of his ways (Job 21:14) and the one whose desires they do has no truth in him (Joh 8:44).
    nodes here: #1238012 #1386335 #1410189 #1412801 #1454286 #1462070 #1467659 #1474616 #1483510 #1499236; traces #25476 #25478 #25479 #25554
#25743 [layer-3.1/statement/inner_being, older] The desire is set on right conduct and gifts: a godly life lived in Christ Jesus (2Ti 3:12), to act honourably, said by writers sure of a clear conscience (Heb 13:18), a noble task, by a saying called trustworthy (1Ti 3:1), and to prophesy, after love is pursued first (1Cor 14:1, 1Cor 14:39).
    nodes here: #1483278 #1483286 #1499199 #1500128 #1503566; traces #25489 #25517 #25498 #25519 #25493 #25589
#25744 [layer-3.1/statement/inner_being, older] Data flag: at 1Ki 5:10, Deu 18:6, Pro 19:2, Psa 73:25 and 2Cor 8:11 the English desire word is stored on a function word (kol, gam, lo, kai) while the content word of desire stands elsewhere in the clause; the surface sits on a code that does not carry it.
    nodes here: #1068319 #1163441 #1264016 #1280750 #1488746; traces #25096 #25123 #25164 #25191 #25207
#25745 [layer-3.1/statement/inner_being, older] Failing stands near the desire with another subject: Job denies causing the eyes of the widow to fail beside not withholding what the poor desired (Job 31:16), and the one whose desire the Lord satisfies is like a spring whose waters do not fail (Isa 58:11).
    nodes here: #1240892 #1294130; traces #25591
#25746 [layer-3.1/link/inner_being, older] At Jer 34:16 the slaves freed according to their desire are brought back into subjection as slaves: the freedom their desire was given is reversed by force.
    nodes here: #1319422; traces #25592
#25747 [layer-3.1/statement/inner_being, older] Desire is joined to request and prayer: the heart desire stands with the request of the lips (Psa 21:2) and with prayer to God for the saving of Israel (Rom 10:1), the petitions of the heart are what the Lord gives (Psa 37:4), Paul desires the men to pray (1Ti 2:8), and the writers who desire to act honourably ask for prayer (Heb 13:18).
    nodes here: #1264347 #1264373 #1478213 #1498571 #1503566; traces #25593 #25594 #25595 #16241 #16450
#25748 [layer-3.1/party/inner_being, older] Supplying is measured by the desire of the receiver: Hiram supplied timber and gold as much as Solomon desired (1Ki 5:10, 1Ki 9:11), and the queen, having received what she desired, turned back to her own land (1Ki 10:13, 2Ch 9:12).
    nodes here: #1155309 #1163439 #1163441 #1163460 #1202270; traces #25596 #25604
#25749 [layer-3.1/party/inner_being, older] The Lord who guides continually is the one who satisfies the desire in scorched places (Isa 58:11), and at Isa 58:10 the one who pours out his own soul for the hungry satisfies the soul-desire of the afflicted, whose desire the Lord also hears (Psa 10:17): one soul is given out to meet the desire of another.
    nodes here: #1261610 #1294111 #1294130; traces #25597 #16473 #16620 #15928 #25600
#25750 [layer-3.1/statement/inner_being, older] At 1Sa 18:25 the desire Saul states for the bride-price is set over what he thought: the spoken wish conceals the plan that David should fall.
    nodes here: #1125661; traces #25598
#25751 [layer-3.1/statement/inner_being, older] Woe stands over the desire: over those who desire the day of the Lord, which is darkness (Amo 5:18), and over the speaker whose soul desires the first-ripe fig where none is left, a soul that desires what it lacks (Mic 7:1).
    nodes here: #1389644 #1393833; traces #25601 #17000
#25752 [layer-3.1/statement/inner_being, older] At Phili 1:23 Paul is hard pressed between two goods, and his desire to depart and be with Christ is one of them.
    nodes here: #1494055; traces #25602
#25753 [layer-3.1/party/inner_being, older] At Mat 27:43 the trust of Jesus in God is set beside the mocking question whether God desires him, within the mockery that he saved others and cannot save himself.
    nodes here: #1411906; traces #25603 #15225
#25754 [layer-3.1/party/inner_being, older] At Job 23:13 God, whom no one can turn back, does what his soul desires: his desire passes into his deed without hindrance.
    nodes here: #1240746; traces #25605
#25755 [layer-3.1/link/inner_being, older] At Pro 13:19 a fulfilled desire is sweet to the soul and is set against fools, for whom turning from evil is an abomination, and at Pro 11:23 the expectation of the wicked is set against the desire of the righteous.
    nodes here: #1275755 #1276165; traces #25606 #25613 #15882
#25756 [layer-3.1/statement/inner_being, older] At Rev 11:6 turning the waters into blood is among the powers the two witnesses use as often as they desire: their desire sets when the power is used.
    nodes here: #1516640; traces #25607
#25757 [layer-3.1/statement/inner_being, older] At Deu 12:15 meat eaten as one desires may be eaten by clean and unclean alike, so the permitted appetite is not limited by ritual standing, and at Deu 12:20, Deu 12:21 and Deu 14:26 the soul that craves meat may eat whenever it desires.
    nodes here: #1068261 #1068269 #1075497 #1079468; traces #25610 #16997
#25758 [layer-3.1/statement/inner_being, older] The evil desire of the soul is spoken out: the great man utters it (Mic 7:3), the wicked boasts of it (Psa 10:3), and the soul of the wicked desires evil (Pro 21:10), where boasting of evil is answered by the steadfast love of God.
    nodes here: #1248502 #1278340 #1393530; traces #25611 #17038 #16544 #15179
#25759 [layer-3.1/link/inner_being, older] At Isa 26:8 waiting for the Lord in the path of his judgments comes before the desire of the soul for his name and remembrance, a soul that longs for God.
    nodes here: #1304303; traces #25612 #17003
#25760 [layer-3.1/statement/inner_being, older] Wisdom is what the desire is weighed by: the tree is desired to make one wise (Gen 3:6), and what one may desire does not compare with wisdom (Pro 8:11).
    nodes here: #994221 #1280584; traces #25614 #25615
#25761 [layer-3.1/statement/inner_being, older] Desire is set beside a want of knowing: the wish to be teachers of the law is without understanding (1Ti 1:7), the soul-desire without knowledge is not good (Pro 19:2), and at Song 6:12 the desire acted before the speaker was aware.
    nodes here: #1280751 #1289201 #1498825; traces #25616 #15948 #17041
#25762 [layer-3.1/statement/inner_being, older] At 2Cor 8:10 Paul gives his judgment on the gift the readers began to desire a year before: their desire is the subject of his counsel.
    nodes here: #1488155; traces #25617
#25763 [layer-3.1/statement/inner_being, older] At 2Sa 19:38 the word rendered desire is the choosing of Barzillai: the king promises to do what he chooses, so the desire is a person own decision.
    nodes here: #1144046; traces #12489
#25764 [layer-3.1/statement/inner_being, older] The will word carries a wish to know and a wish stated in teaching: the tribune wants to know the charge against Paul (Act 22:30, Act 23:28), and Paul states his wish that the men pray (1Ti 2:8).
    nodes here: #1462070 #1467659 #1498571; traces #12521
#25765 [layer-3.1/party/inner_being, older] At Psa 145:19 fulfilling the desire of those who fear him stands among the acts of God toward those who fear him, beside hearing their cry and saving them.
    nodes here: #1262107; traces #12583
#25766 [layer-3.1/link/inner_being, older] At Jam 4:2 unmet desire stands in a sequence of passions at war within, murder and coveting, fighting and quarrelling, and not asking, and coveting is named with jealousy and anger.
    nodes here: #1506775; traces #13124 #13162
#25767 [layer-3.1/statement/inner_being, older] At Job 21:14 refusing to desire the knowledge of the ways of God is an outright rejection of God by the wicked, set in the contest of Job over whether the anger of God is seen.
    nodes here: #1238012; traces #14605
#25768 [layer-3.1/link/inner_being, older] Desire is linked to the wrath of God: those who carried out the desires of flesh and mind were children of wrath until God, rich in mercy, acted (Eph 2:3), the wrath of God comes on account of evil desire and the other earthly things (Col 3:5), and God who wills to show his wrath bears with vessels of wrath to make known his glory to vessels of mercy (Rom 9:22).
    nodes here: #1474616 #1491913 #1495871; traces #14784 #14798 #14790
#25769 [layer-3.1/statement/inner_being, older] At Exo 15:9 the desire of the enemy to have his fill of Israel is quoted inside the song of the Lord triumphing over him: the desire is told in the circumstance of its defeat.
    nodes here: #1005420; traces #15093
#25770 [layer-3.1/party/inner_being, older] The desires of the flesh and the eyes are not from the Father but from the world, which passes away with them (1Jo 2:16, 1Jo 2:17); they stand with boasting in the flesh, and at Gal 5:17 the desires of the flesh and of the Spirit are enemies.
    nodes here: #1491023 #1510189 #1510192 #1510699; traces #15161 #16701 #16950
#25771 [layer-3.1/statement/inner_being, older] At Luk 16:21 Lazarus, laid at the gate covered with sores, longs to be fed from what falls from the table of the rich man while the rich man feasts, and after death their places are reversed.
    nodes here: #1434191; traces #15546
#25772 [layer-3.1/statement/inner_being, older] At Jam 1:14 enticing works like baiting a hook: it succeeds through the own desire of the one enticed, not by force.
    nodes here: #1506396; traces #15738
#25773 [layer-3.1/link/inner_being, older] At Pro 13:12 the heart made sick by deferred hope is set beside the desire fulfilled as a tree of life: delay of what is desired works sickness, its fulfilment life.
    nodes here: #1281282; traces #16113 #17007
#25774 [layer-3.1/statement/inner_being, older] At Eze 24:25 the desire of the soul is the lifting up of the soul, the noun for a load also naming what the soul longs toward, and it stands last among the things God takes away.
    nodes here: #1351947; traces #16363 #16798
#25775 [layer-3.1/link/inner_being, older] At Pro 21:10 the soul of the wicked desires evil and his neighbour finds no mercy in his eyes: the evil desire goes with mercy withheld from the neighbour.
    nodes here: #1278340; traces #16428
#25776 [layer-3.1/statement/inner_being, older] At Pro 13:2 the soul-desire of the treacherous is for violence, set against the good a man eats from the fruit of his mouth.
    nodes here: #1276606; traces #16610
#25777 [layer-3.1/link/inner_being, older] At Rom 7:18 the desire to do right is present while no good dwells in the flesh: the good desire stands without the ability that the flesh lacks.
    nodes here: #1478338; traces #16979
#25778 [layer-3.1/statement/inner_being, older] Rule is offered over the scope of the soul-desire: reign over what the soul desires (1Ki 11:37, 2Sa 3:21), and the king invited to come down according to his soul-desire (1Sa 23:20).
    nodes here: #1131776 #1141085 #1163399; traces #17001
#25779 [layer-3.1/party/inner_being, older] The heart desire is granted by the Lord: given (Psa 21:2), given to the one who delights in him (Psa 37:4), and heard, with the heart of the afflicted strengthened (Psa 10:17).
    nodes here: #1261610 #1264347 #1264373; traces #17006 #15989 #16713
#25780 [layer-3.1/statement/inner_being, older] At Pro 6:25 the command against desiring her beauty reaches the heart itself: the refusal is laid on the desire within, not only on the deed.
    nodes here: #1280182; traces #17008
#25781 [layer-3.1/statement/inner_being, older] Desire is governed by a settled heart and conscience: the man firmly established in his heart has his desire under control and has determined in his heart (1Cor 7:37), and the writers with a clear conscience desire to act honourably, as one disposed to go without question of conscience (Heb 13:18).
    nodes here: #1482997 #1503566; traces #17009 #17013
#25782 [layer-3.1/statement/inner_being, older] At 1Th 2:17 the great desire to see the readers is set in a circumstance of being torn away from them in person but not in heart.
    nodes here: #1497263; traces #17010
#25783 [layer-3.1/statement/inner_being, older] At Ecc 6:2 the soul has whatever it desires yet is not given the power to enjoy it: having the desired goods and being satisfied are set apart.
    nodes here: #1287506; traces #17039
#25784 [layer-3.1/link/inner_being, older] Desire works corruption: the old self is corrupt through deceitful desires (Eph 4:22), the world holds a corruption that sinful desire brings (2Pe 1:4), and evil desire stands beside impurity among the earthly things (Col 3:5).
    nodes here: #1492999 #1495871 #1509559; traces #25608 #25609
#25785 [layer-3.1/party/inner_being, older] At Heb 6:11 the desire belongs to the writer and the earnestness and hope to the readers: the desire is put to them as an exhortation to show earnestness toward a hope made fully sure to the end.
    nodes here: #1503926; traces #375 #9918
#25786 [layer-3.1/party/inner_being, older] The desires of the flesh are what the Spirit opposes and what those in Christ have crucified (Gal 5:16, Gal 5:17, Gal 5:24), the desire the hearers carry out is inherited from their father the devil (Joh 8:44), and grumblers and scoffers follow their own desires while asking where his coming is (Jude 16, 2Pe 3:3).
    nodes here: #1454286 #1475365 #1490413 #1490612 #1491023 #1491913 #1509573 #1510189 #1510192 #1512255; traces #17042 #17422 #17415
#25787 [layer-3.1/link/inner_being, older] At Rom 7:18 the desire to do right stands without the ability to carry it out, within a passage where the speaker does what he does not want and names the sin dwelling within him as the doer.
    nodes here: #1478338; traces #17043 #17673
#25788 [layer-3.1/party/inner_being, older] God desires and carries out: what his soul desires he does (Job 23:13), his willing to show the heirs is joined to his purpose that cannot change (Heb 6:17), and his will to show his wrath stands with his long patience in one question (Rom 9:22), beside his having mercy on whom he wills.
    nodes here: #1240746 #1474616 #1503824; traces #17046 #20126 #20201 #20210 #17863
#25789 [layer-3.1/statement/inner_being, older] Longing is set on the spiritual: earnestly desiring the spiritual gifts (1Cor 14:1), with eagerness for the unity of the Spirit beside it, and the one who desires taking the water of life at the call of the Spirit and the Bride (Rev 22:17).
    nodes here: #1483278 #1514898; traces #17052 #17080
#25790 [layer-3.1/link/inner_being, older] At Isa 26:8 the desire of the soul for the name of the Lord belongs to a soul that waits and hopes for him: waiting and desiring are one movement toward God.
    nodes here: #1304303; traces #17096
#25791 [layer-3.1/statement/inner_being, older] At 2Ch 15:15 Judah seeks the Lord with their whole desire after a covenant to seek him with heart and soul, and he is found by them: a whole-souled seeking is followed by finding.
    nodes here: #1207899; traces #17106
#25792 [layer-3.1/statement/inner_being, older] At Pro 13:19 turning from evil is abhorrent to fools, and that refusal is set against the sweetness a fulfilled desire gives the soul.
    nodes here: #1275755; traces #17144
#25793 [layer-3.1/statement/inner_being, older] At Deu 5:21 desire is the verb for the house, field and goods of the neighbour, with covet kept for his wife: the commandment names what belongs to another as the forbidden object.
    nodes here: #1071309; traces #17408
#25794 [layer-3.1/statement/inner_being, older] At Eph 4:22 the desires are named as deceiving: they work corruption in the old self by deceit, which is why the old self is put off.
    nodes here: #1492999; traces #17418
#25795 [layer-3.1/party/inner_being, older] One word for desire stands in three settings: the woman toward her husband after the fall, with rule beside it (Gen 3:16), sin crouching with its desire aimed at Cain, who must rule it (Gen 4:7), and the beloved whose desire is for the bride (Song 7:10).
    nodes here: #979796 #993065 #1290189; traces #17421 #17427
#25796 [layer-3.1/link/inner_being, older] At 1Jo 2:17 the world passes away with its desires while the one who does the will of God abides: the desires pass, and the doing of his will lasts.
    nodes here: #1510699; traces #17425
#25797 [layer-3.1/link/inner_being, older] At 2Pe 1:4 escaping the corruption that sinful desire brings into the world goes with becoming partakers of the divine nature through his promises.
    nodes here: #1509559; traces #17426
#25798 [layer-3.1/party/inner_being, older] At Psa 45:11 the desire of the king for the beauty of the bride follows the call to her to forget her people and her father house, and she is to bow to him.
    nodes here: #1263482; traces #17437
#25799 [layer-3.1/statement/inner_being, older] At Pro 19:22 what is wanted in a person is steadfast love, an inner quality named as the object of desire.
    nodes here: #1278399; traces #17438
#25800 [layer-3.1/link/inner_being, older] At Deu 21:11 the case of the captive begins with seeing and attachment, and the law goes on to the case where he no longer delights in her (Deu 21:14): the attachment begun by sight can end.
    nodes here: #1081735; traces #17439
#25801 [layer-3.1/statement/inner_being, older] At Psa 19:10 the rules of the Lord are given worth and taste beside the desire: above much fine gold in worth and sweeter than honey in taste.
    nodes here: #1263531; traces #17446
#25802 [layer-3.1/link/inner_being, older] At Luk 17:22 the desire to see a day of the Son of Man will not be met, and the disciples are told not to go out after those who point here or there: an unmet longing is not to be met by following others.
    nodes here: #1436673; traces #17449
#25803 [layer-3.1/statement/inner_being, older] The day of the Lord is desired by people who do not know it is darkness (Amo 5:18), while the prophet disowns wanting the day of disaster he must announce (Jer 17:16): the same object is wanted wrongly and refused rightly.
    nodes here: #1325406 #1389644; traces #17450
#25804 [layer-3.1/link/inner_being, older] In Proverbs the desire of the righteous is granted where the wicked meets what he dreads (Pro 10:24), and the one who isolates himself seeks his own desire and breaks out against sound judgment (Pro 18:1).
    nodes here: #1278654 #1281289; traces #17451
#25805 [layer-3.1/statement/inner_being, older] At Pro 23:3 and Pro 23:6 the desire for delicacies is set at the table of a ruler or of a stingy man whose heart is not with the guest, and the food is called deceptive.
    nodes here: #1280139 #1280155; traces #17458
#25806 [layer-3.1/party/inner_being, older] The place God desired is Zion, his resting place, and the mountains are pictured looking at it with hatred (Psa 132:13, Psa 132:14, Psa 68:16); his desire stands as the ground of his choosing.
    nodes here: #1263505 #1263518 #1263571; traces #17469 #19479
#25807 [layer-3.1/statement/inner_being, older] At 1Ti 3:1 the aspiring is set on the task of overseer, which the verse calls noble: an aim of service rather than of honour-seeking.
    nodes here: #1499199; traces #17480
#25808 [layer-3.1/link/inner_being, older] At Jam 4:2 desire that does not have, with passions at war within, stands before the saying that friendship with the world is enmity with God: the warring desire is tied to a choice of the world against God.
    nodes here: #1506775; traces #17533 #20188
#25809 [layer-3.1/statement/inner_being, older] Wisdom is weighed against what the person desires: the wants of the person stand on the other side of the scale and do not compare (Pro 3:15, Pro 8:11), and choosing understanding is preferring it above silver.
    nodes here: #1280572 #1280584; traces #17550 #17800 #19594 #19686 #19848
#25810 [layer-3.1/party/inner_being, older] Giving or serving is measured by the wish of another: the queen is given what she desired (1Ki 10:13, 2Ch 9:12), and the king hands the choice to Barzillai, who chooses that Chimham go in his place (2Sa 19:38), the verb being the ordinary one of choosing; the choice of another is honoured.
    nodes here: #1144046 #1155309 #1202270; traces #17555 #19547 #19835 #19858
#25811 [layer-3.1/statement/inner_being, older] At Psa 73:25 the speaker who had envied the arrogant desires no one on earth besides God, though flesh and heart may fail.
    nodes here: #1264014; traces #17626
#25812 [layer-3.1/statement/inner_being, older] At Job 21:14 those who spend their days in prosperity refuse the knowledge of the ways of God by reckoning that there is no profit in serving or praying to him.
    nodes here: #1238012; traces #17634
#25813 [layer-3.1/statement/inner_being, older] At Job 33:32 Elihu desires to justify Job, to bring his soul back from the pit: the desire aims at the good of another.
    nodes here: #1236674; traces #17642
#25814 [layer-3.1/party/inner_being, older] At 1Th 2:17 the eager desire to come back to the readers is blocked again and again, and Satan is named as the one who blocked it.
    nodes here: #1497263; traces #17691
#25815 [layer-3.1/party/inner_being, older] Jesus speaks his will to the Father that those given him be with him and see his glory, resting on the love of the Father (Joh 17:24), and he calls those he wills, who come and are appointed to be with him (Mar 3:13).
    nodes here: #1425251 #1454895; traces #17696 #17697
#25816 [layer-3.1/statement/inner_being, older] At Psa 112:10 the wicked man sees the honour of the righteous, gnashes his teeth and melts away while his desire perishes; the verse names no envy.
    nodes here: #1248439; traces #17855
#25817 [layer-3.1/statement/inner_being, older] At Psa 34:12 the want of life is assumed and asked as a question, and it has an aim: days are wanted for the good that can be seen in them.
    nodes here: #1264078; traces #17871
#25818 [layer-3.1/link/inner_being, older] At Gen 3:6 the seeing of the woman follows the seeing of God, who saw that what he made was good: she sees the tree as good and desirable, and then takes.
    nodes here: #994221; traces #17912
#25819 [layer-3.1/link/inner_being, older] At Jer 42:22 the remnant first promise to do what the Lord says, then want the opposite, Egypt, where they expect no war or hunger, and the sword they fear overtakes them there.
    nodes here: #1335685; traces #17924
#25820 [layer-3.1/link/inner_being, older] Wanting godliness leads into persecution (2Ti 3:12) as wanting riches leads into temptation and a snare (1Ti 6:9), the same verb of wanting with opposite aims; beside the second stand contentment and the call to flee and pursue righteousness.
    nodes here: #1499203 #1499215 #1500128; traces #17939 #20187
#25821 [layer-3.1/statement/inner_being, older] The person rules over what would rule him: Cain must rule over sin whose desire is for him (Gen 4:7), and the man has his desire under control (1Cor 7:37).
    nodes here: #993065 #1482997; traces #18993
#25822 [layer-3.1/link/inner_being, older] Choosing is paired with desiring: the oaks were desired and the gardens chosen (Isa 1:29), as the soul delights in what it has chosen, and shame falls on the thing chosen.
    nodes here: #1307342; traces #19472 #19659 #19845 #19873
#25823 [layer-3.1/statement/inner_being, older] The desire of the soul is set by the place the Lord chooses: ordinary meat is allowed in the towns whenever the soul desires when the place is far (Deu 12:20, Deu 12:21), the whole desire of the soul draws the Levite to the chosen place (Deu 18:6), and at the place appetite, the fear of the Lord and rejoicing are held together (Deu 14:26).
    nodes here: #1068261 #1068269 #1068321 #1068322 #1075497; traces #19476 #19937 #19938 #19958 #20258 #20266 #19933
#25824 [layer-3.1/link/inner_being, older] At 2Cor 8:11 the readiness in desiring has to be completed by doing: the desire is the start and the completing its end.
    nodes here: #1488745; traces #19865
#25825 [layer-3.1/statement/inner_being, older] At Phili 1:23 the choice between departing and remaining stays open: Paul cannot tell which he would choose, his desire set on the one and necessity on the other.
    nodes here: #1494055; traces #19923
#25826 [layer-3.1/statement/inner_being, older] The desire to know is a wish to understand the real reason: the tribune at Act 22:30 and Act 23:28 wants to know why Paul is accused, and acts to find out.
    nodes here: #1462070 #1467659; traces #20184
#25827 [layer-3.1/statement/inner_being, older] At Eph 2:3 the mind has wills of its own beside those of the flesh, and the former life carried out both.
    nodes here: #1491913; traces #20476
#25828 [layer-3.1/link/inner_being, older] At Deu 18:16 the asking at Horeb, recalled when the prophet to come is promised, runs in sequence: the people asked of the Lord, pleaded not to hear his voice or see the great fire again, and gave their dying as the reason, his presence being too much for them.
    nodes here: #1073826; traces #21119 #21124 #21125 #25097
#25829 [layer-3.1/statement/inner_being, older] The soul as appetite is turned two ways in these senses: toward harm, where the enemy would have his fill of Israel, the treacherous want violence and the great man voices an evil craving (Exo 15:9, Pro 13:2, Mic 7:3), and toward being met, where the afflicted, the hearer and Israel have their appetite satisfied (Isa 58:10, Isa 58:11, Jer 50:19).
    nodes here: #1005420 #1276606 #1294111 #1294130 #1319488 #1393530; traces #25176 #25177
#25830 [layer-3.1/link/inner_being, older] At Deu 21:11 the attachment of the man to the captive follows his sight of her beauty, and the wish to take her as wife follows the attachment: sight, then attachment, then the intended act.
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
