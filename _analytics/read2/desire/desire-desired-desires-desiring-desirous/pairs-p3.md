# read2 packet: desire / desire; desired; desires; desiring; desirous -- step 2.1 (what stands with the subgroup's words in each verse, read from the stored structure) -- part 3 of 8


Step 2.1: the WordNet pairings (PAIRINGS) are the control for the pairings the verses show (each verse's structure is below, * marks the subgroup's occurrence).
Update existing pairing observations before creating new ones; create new ones by verse. One observation per distinct thing the structure shows; the same thing in
several verses is ONE observation naming all its nodes; a verse that shows something different is its own. Nodes: the subgroup's occurrence AND the partner word's #id.
 - pairing (tag pairing): which words stand with the subgroup's words, where (side and distance, from the positions); a WordNet pairing the verses do not show is one to look for;
   a pairing only the verses show has no control. A partner used only grammatically (in order to, a future will, in return for) gives no pairing.
 - qualifiers (tag pairing): negators and the word each reaches by the grammar (adjacency is not scope), adjectives, adverbs, prepositional qualifiers.
 - entities (tag pairing): who is named or referred to (divine, human, other), by name or pronoun, and how the text refers to them.
 - direction (tag relation): from whom to whom, by the grammar, where it changes across the verses.
 - a surface that carries a different code in different verses (tag face): state the codes and the verses.
Differences in meaning are read from the data (code, morph, construction), not from the English alone. Nothing here says what anything does for the inner being.
Existing observations on these occurrences are answered with keep / update / delete. The senses of 1.1 are in SENSES: build on them.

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

AUTOMATIC SPLIT: the subgroup is over its caps (178 occurrences, 43 codes), so it is read in parts: one part holds whole meanings (the occurrences of a lettered code stay together) and a meaning too large for a part is cut in batches of verses. This part holds 91 of the 178 occurrences, on the codes G1014, G1937, G1939, G2307, G2309, G3713, G4561, H0035, H0183, H0185, H0559, H0834A, H0853, H0977, H2654A, H2656, H3605, H4180, H4853A, H5315L, H5921A, H7522, H7592, H8378, H8669; other occurrences in these verses are not yours to read in this part.
SUBGROUP 'desire; desired; desires; desiring; desirous' -- definition so far: Setting one's wish on something: the act of wanting, the thing wanted, and the state of being full of wanting. [judged from the meaning of the surfaces in context, packet 65, run RUN-20261130_101032_186-COLLECTIONBUILD]
surfaces: desire; desired; desires; desires to; desiring; desirous; earnestly desire; heart’s desire; sinful desire; who desire
91 occurrences in 83 verses

CODES (lettered code | surfaces here | gloss (a label) | sense head):
- G1014 | desire, desiring | to plan | to plan
- G1937 | desire, desired | to long for | to long for
- G1939 | desire, desires | desire | desire
- G2307 | desire, desires | will/desire | will/desire
- G2309 | desire, desired, desires, desiring | to will/desire | to will/desire
- G3713 | desire | to aspire | to aspire
- G4561 | desire | flesh | flesh
- H0035 | desire | desire | desire
- H0183 | desire, desired, desires, who desire | to desire | to desire
- H0185 | desire, desires | desire | desire
- H0559 | desired | to say | to say
- H0834A | desired, desires | which | which
- H0853 | desire | [Obj.] | [Obj.]
- H0977 | desire | to choose | to choose
- H2654A | desire | to delight in | to delight in
- H2656 | desire, desired, desires | pleasure | pleasure
- H3605 | desires | all | all
- H4180 | desires | possession | possession
- H4853A | desire | burden | burden
- H5315L | desire, desires | soul: appetite | soul: appetite
- H5921A | desires | upon | upon
- H7522 | desire | acceptance | acceptance
- H7592 | desired | to ask | to ask
- H8378 | desire, desired, desires | desire | desire
- H8669 | desire | desire | desire

DIFFERING SURFACES: these codes carry different surfaces within the subgroup; the lexicon is given for them only. State why the surfaces differ.
- G1014 surfaces ['desire', 'desiring']; meaning tree: to wish, will, desire; to choose, determine, plan / <b>to be willing, disposed,</b> <ref='Mrk.15.15'>Mk. 15:15</ref>; <ref='Act.25.20'>Acts 25:20;</ref> 28:18; <b>to intend,</b> <ref='Mat.1.19'>Mt. 1:19</ref>; <ref='Act.5.28'>Acts 5:28;</ref> 12:4; <ref='2Co.1.15'>2Cor. 1:15;</ref> <b>to desire,</b> <ref='1Ti.6.9'>1Tim. 6:9;</ref> <b>to choose, be pleased,</b> <ref='Jhn.18.39'>Jn. 18:39</ref>; <ref='Act.18.15'>Acts 18:15;</ref> <ref='Jas.3.4'>Jas. 3:4;</ref> <b>to will, decree, appoint,</b> <ref='Luk.22.42'>Lk. 22:42</ref>; <ref='Jas.1.18'>Jas. 1:18;</ref> <ref='1Co.12.11'>1Cor. 12:11;</ref> <ref='1Ti.2.8'>1Tim. 2:8;</ref> 5:14; <greek>ἐβουλόμην</greek>, <b>I could wish,</b> <ref='Act.25.22'>Acts 25:22</ref>
- G1937 surfaces ['desire', 'desired']; meaning tree: to long for, desire; covet, lust / with the <i>genitive</i> or <i>accusative</i>, <b>to set the heart upon; to desire, long for, have earnest desire,</b> <ref='Mat.13.17'>Mt. 13:17</ref>; <ref='Luk.15.16'>Lk. 15:16</ref>; <b>to lust after,</b> <ref='Mat.5.28'>Mt. 5:28</ref>; specifically <b>to covet,</b> <ref='Rom.13.9'>Rom. 13:9</ref>
- G1939 surfaces ['desire', 'desires']; meaning tree: desire, longing (in contexts where the desire is positive and proper); coveting, craving, lusting (in contexts where the desire is immoral and sinful) / <b>earnest desire,</b> <ref='Luk.22.15'>Lk. 22:15</ref>; <b>irregular</b> or <b>violent desire,</b> <ref='Mrk.4.19'>Mk. 4:19</ref>; specifically impure <b>desire, lust,</b> <ref='Rom.1.24'>Rom. 1:24;</ref> <i>metaphorically</i> <b>the object of desire, what enkindles desire,</b> <ref='1Jn.2.16, 17'>1Jn. 2:16, 17</ref>
- G2307 surfaces ['desire', 'desires']; meaning tree: will, decision, desire / <b>will, bent, inclination,</b> <ref='1Co.16.12'>1Cor. 16:12;</ref> <ref='Eph.2.3'>Eph. 2:3;</ref> <ref='1Pe.4.3'>1Pet. 4:3;</ref> <b>resolve, decision</b> <ref='1Co.7.37'>1Cor. 7:37;</ref> <b>will, purpose, design,</b> <ref='2Ti.2.26'>2Tim. 2:26;</ref> <ref='2Pe.1.21'>2Pet. 1:21;</ref> <b>will, sovereign pleasure, behest,</b> <ref='Mat.18.14'>Mt. 18:14</ref>; <ref='Luk.12.47'>Lk. 12:47</ref>; <ref='Act.13.22'>Acts 13:22</ref>, and frequently ; <greek>ἐν τῶ θελήματι θεοῦ</greek>, <b>Deo permittente, if God please</b> or <b>permit,</b> <ref='Rom.1.10'>Rom. 1:10</ref>
- G2309 surfaces ['desire', 'desired', 'desires', 'desiring']; meaning tree: to will, decide, want to; wish, desire / <b>to exercise the will,</b> properly by an unimpassioned operation; <b>to be willing, wish</b> <ref='Mat.17.4'>Mt. 17:4</ref>; <b>to be inclined, disposed,</b> <ref='Rom.13.3'>Rom. 13:3;</ref> <b>to choose, decide</b> <ref='Luk.1.62'>Lk. 1:62</ref>; <b>to intend, design,</b> <ref='Luk.14.28'>Lk. 14:28</ref>; <b>to will,</b> <ref='Jhn.5.21; 21:22'>Jn. 5:21; 21:22</ref>; <greek>ἤθελον</greek>, <b>I could wish,</b> <ref='Gal.4.20'>Gal. 4:20</ref>
- H0183 surfaces ['desire', 'desired', 'desires', 'who desire']; meaning tree: desire, incline, covet, wait longingly, wish, sigh, want, be greedy, prefer / (Piel) to desire, crave (food and drink) / (Hithpael) to desire, long for, lust after (of bodily appetites)
- H0185 surfaces ['desire', 'desires']; meaning tree: desire, lust, will (not necessarily evil)
- H0834A surfaces ['desired', 'desires']; meaning tree: A: 1) (relative part.) / which, who / that which / (conj) / that (in obj clause) / when / since / as / conditional if / B:  Beth+  1) in (that) which / (adv) / where / (conj) / in that, inasmuch as / on account of / C:  Mem+ 1) from (or than) that which / from (the place) where / from (the fact) that, since / D: Kaph+ / (conj.), according as, as, when / according to that which, according as, as / with a causal force: in so far as, since / with a temporal force: when
- H2656 surfaces ['desire', 'desired', 'desires']; meaning tree: delight, pleasure / delight / desire, longing / the good pleasure / that in which one takes delight
- H5315L surfaces ['desire', 'desires']; meaning tree: soul, self, life, creature, person, appetite, mind, living being, desire, emotion, passion / that which breathes, the breathing substance or being, soul, the inner being of man / living being / living being (with life in the blood) / the man himself, self, person or individual / seat of the appetites / seat of emotions and passions / activity of mind / uncertain / activity of the will / uncertain / activity of the character / uncertain
- H8378 surfaces ['desire', 'desired', 'desires']; meaning tree: desire / desire, wish, longings of one's heart / lust, appetite, covetousness (bad sense) / thing desired, object of desire

PAIRINGS (WordNet, subgroup surface with a partner surface of this collection; partner stands in these verses of the part):
- desire ~ want (synonym, weight 1); in: none of this part
- desire ~ wanted (synonym, weight 1); in: none of this part
- desire ~ wants (synonym, weight 1); in: none of this part
- desired ~ wanted (synonym, weight 2); in: none of this part
- desired ~ craved (synonym, weight 1); in: none of this part
- desired ~ want (synonym, weight 1); in: none of this part
- desired ~ wants (synonym, weight 1); in: none of this part
- desired ~ desirable (similar, weight 1); in: none of this part
- desires ~ want (synonym, weight 1); in: none of this part
- desires ~ wanted (synonym, weight 1); in: none of this part
- desires ~ wants (synonym, weight 1); in: none of this part
- desiring ~ wants (synonym, weight 1); in: none of this part
- desiring ~ want (synonym, weight 1); in: none of this part
- desiring ~ wanted (synonym, weight 1); in: none of this part

VERSES (* = occurrence of the subgroup; each word #id, position, surface | code morph):
## Luk 23:8 (Luke.23.8)
When Herod saw Jesus, he was very glad, for he had long desired to see him, because he had heard about him, and he was hoping to see some sign done by him.
 #1433954 0 When | G1161 CONJ
 #1433955 1 Herod | G2264H N-NSM-P
 #1433956 2 saw | G1492H V-2AAP-NSM
 #1433957 3 Jesus | G2424G N-ASM-P party=divine
 #1433958 4 very | G3029 ADV
 #1433959 5 glad | G5463 V-2AOI-3S
 #1433960 6 for | G1063 CONJ
 #1433961 7 had | G1510 V-IAI-3S
 #1433962 8 long | G2425 A-GPM unit "long" x2 content_part
 #1433963 8 long | G5550 N-GPM unit "long" x2 content_part
*#1433964 9 desired | G2309 V-PAP-NSM
 #1433965 10 see | G1492H V-2AAN
 #1433966 11 him | G0846 P-ASM
 #1433967 12 because | G1223 PREP
 #1433968 13 heard | G0191 V-PAN
 #1433969 14 about | G4012 PREP
 #1433970 15 him | G0846 P-GSM
 #1433971 16 and | G2532 CONJ
 #1433972 17 hoping | G1679 V-IAI-3S
 #1433973 18 see | G1492H V-2AAN
 #1433974 19 some | G5100 X-ASN
 #1433975 20 sign | G4592 N-ASN
 #1433976 21 done | G1096 V-PNP-ASN
 #1433977 22 by | G5259G PREP
 #1433978 23 him | G0846 P-GSM

## Jam 1:14 (Jas.1.14)
But each person is tempted when he is lured and enticed by his own desire.
 #1506388 0 But | G1161 CONJ
 #1506389 1 person | G1538 A-NSM
 #1506390 2 tempted | G3985G V-PPI-3S
 #1506391 3 lured | G1828 V-PPP-NSM
 #1506392 4 and | G2532 CONJ
 #1506393 5 enticed | G1185 V-PPP-NSM
 #1506394 6 by | G5259G PREP
 #1506395 7 own | G2398 A-GSF
*#1506396 8 desire | G1939 N-GSF

## Job 17:11 (Job.17.11)
My days are past; my plans are broken off, the desires of my heart.
 #1237400 0 days | H3117G HNcmpc
 #1237401 1 past | H5674A HVqp3cp unit "past" x2 head
 #1237402 1 my | H9020 HSp1bs unit "past" x2 suffix
 #1237403 2 plans | H2154 HNcfpc
 #1237404 3 broken off | H5423 HVNp3cp unit "broken off" x2 head
 #1237405 3 my | H9020 HSp1bs unit "broken off" x2 suffix
*#1237406 4 desires | H4180 HNcmpc
 #1237407 5 my | H9020 HSp1bs
 #1237408 6 heart | H3824 HNcmsc

## Jer 17:16 (Jer.17.16)
I have not run away from being your shepherd, nor have I desired the day of sickness. You know what came out of my lips; it was before your face.
 #1325398 0 not | H3808 HTn NEGATOR
 #1325399 1 run away | H0213 HVqp1cs unit "run away" x3 content_part
 #1325400 1 run away | H0589 HPp1bs unit "run away" x3 content_part
 #1325401 1 and | H9002 HC unit "run away" x3 prefix
 #1325402 2 from | H0310A HAcmpc
 #1325403 3 shepherd | H7462B HVqrmsa unit "shepherd" x2 head
 #1325404 3 from | H9006 HR unit "shepherd" x2 prefix
 #1325405 4 nor | H3808 HTn NEGATOR
*#1325406 5 desired | H0183 HVtp1cs
 #1325407 6 day | H3117G HNcmsa unit "day" x3 head
 #1325408 6 and | H9002 HC unit "day" x3 prefix
 #1325409 6 you | H9031 HSp2ms unit "day" x3 suffix
 #1325410 7 sickness | H0605 HAamsa
 #1325411 8 You | H0859A HPp2ms
 #1325412 9 know | H3045 HVqp2ms
 #1325413 10 out | H4161 HNcmsc
 #1325414 11 lips | H8193G HNcmpc
 #1325415 12 was | H1961 HVqp3ms
 #1325416 13 before | H5227 HAcmsc unit "before" x2 head
 #1325417 13 my | H9020 HSp1bs unit "before" x2 suffix
 #1325418 14 your | H9021 HSp2ms
 #1325419 15 face | H6440H HNcmpc

## Mat 9:13 (Matt.9.13)
Go and learn what this means: ‘I desire mercy, and not sacrifice.’ For I came not to call the righteous, but sinners.”
 #1410184 0 Go | G4198 V-AOP-NPM
 #1410185 1 and | G1161 CONJ
 #1410186 2 learn | G3129 V-2AAM-2P
 #1410187 3 what | G5101 I-NSN
 #1410188 4 means | G1510 V-PAI-3S
*#1410189 5 desire | G2309 V-PAI-1S
 #1410190 6 mercy | G1656 N-ASN
 #1410191 7 and | G2532 CONJ
 #1410192 8 not | G3756 PRT-N NEGATOR
 #1410193 9 sacrifice | G2378 N-ASF
 #1410194 10 For | G1063 CONJ
 #1410195 11 came | G2064 V-2AAI-1S
 #1410196 12 not | G3756 PRT-N NEGATOR
 #1410197 13 to | G1519 PREP
 #1410198 14 call | G2564G V-AAN
 #1410199 15 righteous | G1342 A-APM
 #1410200 16 but | G0235 CONJ
 #1410201 17 sinners | G0268 A-APM

## Luk 16:21 (Luke.16.21)
who desired to be fed with what fell from the rich man’s table. Moreover, even the dogs came and licked his sores.
 #1434190 0 who | G2532 CONJ
*#1434191 1 desired | G1937 V-PAP-NSM
 #1434192 2 fed | G5526 V-APN
 #1434193 3 with | G0575 PREP
 #1434194 4 what | G5589 N-GPN unit "what" x2 content_part
 #1434195 4 what | G3588 n/a unit "what" x2 content_part
 #1434196 5 fell | G4098 V-PAP-GPN
 #1434197 6 from | G0575 PREP
 #1434198 7 rich man’s | G4145 A-GSM
 #1434199 8 table | G5132 N-GSF
 #1434200 9 Moreover | G0235 CONJ
 #1434201 10 even | G2532 CONJ
 #1434202 11 dogs | G2965 N-NPM
 #1434203 12 came | G2064 V-PNP-NPM
 #1434204 13 licked | G0621 V-IAI-3P
 #1434205 14 his | G0846 P-GSM
 #1434206 15 sores | G1668 N-APN

## 2Cor 8:10 (2Cor.8.10)
And in this matter I give my judgment: this benefits you, who a year ago started not only to do this work but also to desire to do it.
 #1488138 0 And | G2532 CONJ
 #1488139 1 in | G1722 PREP
 #1488140 2 this | G5129 D-DSN
 #1488141 3 give | G1325 V-PAI-1S
 #1488142 4 judgment | G1106 N-ASF
 #1488143 5 this | G3778
 #1488144 6 benefits | G4851 V-PAI-3S
 #1488145 7 you | G5213 P-2DP
 #1488146 8 who | G3748 R-NPM
 #1488147 9 year | G4070 ADV
 #1488148 10 ago | G0575 PREP
 #1488149 11 started | G4278 V-ADI-2P
 #1488150 12 not | G3756 PRT-N NEGATOR
 #1488151 13 only | G3440 A-ASN
 #1488152 14 do | G4160G V-AAN
 #1488153 15 but | G0235 CONJ
 #1488154 16 also | G2532 CONJ
*#1488155 17 desire | G2309 V-PAN

## Heb 11:16 (Heb.11.16)
But as it is, they desire a better country, that is, a heavenly one. Therefore God is not ashamed to be called their God, for he has prepared for them a city.
 #1502954 0 But | G1161 CONJ
 #1502955 1 is | G3570 ADV
*#1502956 2 desire | G3713 V-PMI-3P
 #1502957 3 better | G2908 A-GSF-C
 #1502958 4 is | G5123 V-PAI-3S
 #1502959 5 heavenly one | G2032 A-GSF
 #1502960 6 Therefore | G1352 CONJ
 #1502961 7 God | G2316 N-NSM-T party=divine
 #1502962 8 not | G3756 PRT-N NEGATOR
 #1502963 9 ashamed | G1870 V-PNI-3S
 #1502964 10 called | G1941 V-PPN
 #1502965 11 their | G0846
 #1502966 12 God | G2316 N-NSM-T party=divine
 #1502967 13 for | G1063 CONJ
 #1502968 14 prepared | G2090 V-AAI-3S
 #1502969 15 them | G0846
 #1502970 16 city | G4172 N-ASF

## Mat 27:43 (Matt.27.43)
He trusts in God; let God deliver him now, if he desires him. For he said, ‘I am the Son of God.’”
 #1411899 0 trusts | G3982 V-2RAI-3S
 #1411900 1 in | G1909 PREP
 #1411901 2 God | G2316 N-ASM-T party=divine
 #1411902 3 deliver | G4506 V-ADM-3S
 #1411903 4 him | G0846 P-ASM
 #1411904 5 now | G3568 ADV
 #1411905 6 if | G1487G COND
*#1411906 7 desires | G2309 V-PAI-3S
 #1411907 8 him | G0846 P-ASM
 #1411908 9 For | G1063 CONJ
 #1411909 10 said | G2036 V-2AAI-3S
 #1411910 11 am | G1510 V-PAI-1S
 #1411911 12 Son | G5207 N-NSM
 #1411912 13 God | G2316 N-GSM-T party=divine

## Luk 10:29 (Luke.10.29)
But he, desiring to justify himself, said to Jesus, “ And who is my neighbor?”
 #1435784 0 But | G1161 CONJ
*#1435785 1 desiring | G2309 V-PAP-NSM
 #1435786 2 justify | G1344 V-AAN
 #1435787 3 himself | G1438 F-3ASM
 #1435788 4 said | G2036 V-2AAI-3S
 #1435789 5 to | G4314 PREP
 #1435790 6 Jesus | G2424G N-ASM-P party=divine
 #1435791 7 And | G2532 CONJ
 #1435792 8 who | G5101 I-NSM
 #1435793 9 is | G1510 V-PAI-3S
 #1435794 10 my | G3450 P-1GS
 #1435795 11 neighbor | G4139 ADV

## Luk 17:22 (Luke.17.22)
And he said to the disciples, “The days are coming when you will desire to see one of the days of the Son of Man, and you will not see it.
 #1436666 0 And | G1161 CONJ
 #1436667 1 said | G2036 V-2AAI-3S
 #1436668 2 to | G4314 PREP
 #1436669 3 disciples | G3101 N-APM party=human
 #1436670 4 days | G2250 N-NPF
 #1436671 5 coming | G2064 V-FDI-3P
 #1436672 6 when | G3753 PREP
*#1436673 7 desire | G1937 V-FAI-2P
 #1436674 8 see | G1492H V-2AAN
 #1436675 9 one | G1520 A-ASF
 #1436676 10 days | G2250 N-GPF
 #1436677 11 Son | G5207 N-GSM-T
 #1436678 12 Man | G0444 N-GSM-T party=human
 #1436679 13 and | G2532 CONJ
 #1436680 14 not | G3756 PRT-N NEGATOR
 #1436681 15 see | G3708G V-FDI-2P

## Luk 22:15 (Luke.22.15)
And he said to them, “I have earnestly desired to eat this Passover with you before I suffer.
 #1437262 0 And | G2532 CONJ
 #1437263 1 said | G2036 V-2AAI-3S
 #1437264 2 to | G4314 PREP
 #1437265 3 them | G0846 P-APM
 #1437266 4 earnestly | G1939 N-DSF
*#1437267 5 desired | G1937 V-AAI-1S
 #1437268 6 eat | G5315 V-AAN
 #1437269 7 this | G3778 P-APM
 #1437270 8 Passover | G3957 N-ASN
 #1437271 9 with | G3326 PREP
 #1437272 10 you | G5216 P-2GP
 #1437273 11 before | G4253 PREP
 #1437274 12 I | G3165 P-1AS
 #1437275 13 suffer | G3958 V-2AAN

## Mar 3:13 (Mark.3.13)
And he went up on the mountain and called to him those whom he desired, and they came to him.
 #1425243 0 And | G2532 CONJ
 #1425244 1 went up | G0305 V-PAI-3S
 #1425245 2 on | G1519 PREP
 #1425246 3 mountain | G3735 N-ASN
 #1425247 4 and | G2532 CONJ
 #1425248 5 called | G4341 V-PNI-3S
 #1425249 6 whom | G3739 R-APM
 #1425250 7 he | G0846 P-NSM
*#1425251 8 desired | G2309 V-IAI-3S
 #1425252 9 and | G2532 CONJ
 #1425253 10 came | G0565 V-2AAI-3P
 #1425254 11 to | G4314 PREP
 #1425255 12 him | G0846 P-ASM

## Luk 23:20 (Luke.23.20)
Pilate addressed them once more, desiring to release Jesus,
 #1438511 0 Pilate | G4091 N-NSM-P
 #1438512 1 addressed | G4377 V-AAI-3S
 #1438513 2 once more | G3825 ADV unit "once more" x2 content_part
 #1438514 2 once more | G1161 CONJ unit "once more" x2 content_part
*#1438515 3 desiring | G2309 V-PAP-NSM
 #1438516 4 release | G0630G V-AAN
 #1438517 5 Jesus | G2424G N-ASM-P party=divine

## Deu 18:16 (Deut.18.16)
just as you desired of the Lord your God at Horeb on the day of the assembly, when you said, ‘Let me not hear again the voice of the Lord my God or see this great fire any more, lest I die.’
 #1073823 0 just as | H3605 HNcmsa unit "just as" x3 content_part
 #1073824 0 like/as | H9004 HR unit "just as" x3 prefix
 #1073825 0 just as | H0834A HTr unit "just as" x3 content_part
*#1073826 1 desired | H7592 HVqp2ms
 #1073827 2 Lord | H3068G HNpt party=divine unit "Lord" x3 content_part
 #1073828 2 Lord | H5973B HR unit "Lord" x3 content_part
 #1073829 2 from | H9006 HR unit "Lord" x3 prefix
 #1073830 3 God | H0430G HNcmpc party=divine
 #1073831 4 Horeb | H2722 HNpl unit "Horeb" x3 head
 #1073832 4 in/on/with | H9003 HR unit "Horeb" x3 prefix
 #1073833 4 your | H9021 HSp2ms unit "Horeb" x3 suffix
 #1073834 5 on | H9003 HR
 #1073835 6 day | H3117G HNcmsc
 #1073836 7 assembly | H6951 HNcmsa unit "assembly" x2 head
 #1073837 7 [the] | H9009 HTd unit "assembly" x2 prefix
 #1073838 8 said | H0559 HVqcc unit "said" x2 head
 #1073839 8 to/for | H9005 HR unit "said" x2 prefix
 #1073840 9 not | H3808 HTn NEGATOR
 #1073841 10 hear | H8085G HVqcc unit "hear" x2 head
 #1073842 10 to/for | H9005 HR unit "hear" x2 prefix
 #1073843 11 again | H3254G HVhi1cs
 #1073844 12 voice | H6963A HNcmsc unit "voice" x2 content_part
 #1073845 12 voice | H0853 HTo unit "voice" x2 content_part
 #1073846 13 Lord | H3068G HNpt party=divine
 #1073847 14 God | H0430G HNcmpc party=divine
 #1073848 15 see | H7200G HVqi1cs
 #1073849 16 this | H2063 HTm unit "this" x2 head
 #1073850 16 [the] | H9009 HTd unit "this" x2 prefix
 #1073851 17 great | H1419A HAafsa unit "great" x2 head
 #1073852 17 [the] | H9009 HTd unit "great" x2 prefix
 #1073853 18 fire | H0784 HNcbsa unit "fire" x5 content_part
 #1073854 18 [the] | H9009 HTd unit "fire" x5 prefix
 #1073855 18 my | H9020 HSp1bs unit "fire" x5 suffix
 #1073856 18 fire | H0853 HTo unit "fire" x5 content_part
 #1073857 18 and | H9002 HC unit "fire" x5 prefix
 #1073858 19 more | H5750 HAcmsa
 #1073859 20 lest | H3808 HTn NEGATOR
 #1073860 21 die | H4191 HVqi1cs unit "die" x3 content_part
 #1073861 21 die | H3808 HTn NEGATOR unit "die" x3 content_part
 #1073862 21 and | H9002 HC unit "die" x3 prefix

## 1Sa 18:25 (1Sam.18.25)
Then Saul said, “ Thus shall you say to David, ‘The king desires no bride-price except a hundred foreskins of the Philistines, that he may be avenged of the king’s enemies.’” Now Saul thought to make David fall by the hand of the Philistines.
 #1125653 0 Saul | H7586G HNpm party=human
 #1125654 1 said | H0559 HVqw3ms
 #1125655 2 Thus | H3541 HD
 #1125656 3 say | H0559 HVqi2mp
 #1125657 4 David | H1732 HNpm party=human unit "David" x2 head
 #1125658 4 to/for | H9005 HR unit "David" x2 prefix
 #1125659 5 king | H4428G HNcmsa unit "king" x2 head
 #1125660 5 to/for | H9005 HRd unit "king" x2 prefix
*#1125661 6 desires | H2656 HNcmsa
 #1125662 7 no | H0369 HNcmsc
 #1125663 8 bride-price | H4119 HNcmsa unit "bride-price" x2 head
 #1125664 8 in/on/with | H9003 HR unit "bride-price" x2 prefix
 #1125665 9 except | H3588A HTc
 #1125666 10 hundred | H3967 HNcfsa unit "hundred" x2 head
 #1125667 10 in/on/with | H9003 HR unit "hundred" x2 prefix
 #1125668 11 foreskins | H6190H HNcfpc
 #1125669 12 Philistines | H6430G HNgmpa
 #1125670 13 that | H9005 HR
 #1125671 14 avenged | H5358 HVNcc
 #1125672 15 king’s | H4428G HNcmsa unit "king’s" x2 head
 #1125673 15 [the] | H9009 HTd unit "king’s" x2 prefix
 #1125674 16 enemies | H0341 HVqrmpc unit "enemies" x2 head
 #1125675 16 in/on/with | H9003 HR unit "enemies" x2 prefix
 #1125676 17 Saul | H7586G HNpm party=human unit "Saul" x2 head
 #1125677 17 and | H9002 HC unit "Saul" x2 prefix
 #1125678 18 thought | H2803I HVqp3ms
 #1125679 19 David | H1732 HNpm party=human unit "David" x2 content_part
 #1125680 19 David | H0853 HTo unit "David" x2 content_part
 #1125681 20 fall | H5307J HVhcc unit "fall" x2 head
 #1125682 20 to/for | H9005 HR unit "fall" x2 prefix
 #1125683 21 hand | H3027H HNcbsc unit "hand" x2 head
 #1125684 21 in/on/with | H9003 HR unit "hand" x2 prefix
 #1125685 22 Philistines | H6430G HNgmpa

## 2Sa 3:21 (2Sam.3.21)
And Abner said to David, “I will arise and go and will gather all Israel to my lord the king, that they may make a covenant with you, and that you may reign over all that your heart desires.” So David sent Abner away, and he went in peace.
 #1141062 0 Abner | H0074 HNpm party=human
 #1141063 1 said | H0559 HVqw3ms
 #1141064 2 to | H0413 HR
 #1141065 3 David | H1732 HNpm party=human
 #1141066 4 arise | H6965B HVqc1cs
 #1141067 5 go | H1980G HVqc1cs
 #1141068 6 gather | H6908 HVqc1cs
 #1141069 7 all | H3605 HNcmsc unit "all" x2 content_part
 #1141070 7 all | H0853 HTo unit "all" x2 content_part
 #1141071 8 Israel | H3478 HNpl
 #1141072 9 to | H0413 HR
 #1141073 10 lord | H0113 HNcmsc
 #1141074 11 king | H4428G HNcmsa unit "king" x3 head
 #1141075 11 [the] | H9009 HTd unit "king" x3 prefix
 #1141076 11 my | H9020 HSp1bs unit "king" x3 suffix
 #1141077 12 make | H3772H HVqu3mp
 #1141078 13 covenant | H1285 HNcfsa unit "covenant" x3 content_part
 #1141079 13 covenant | H0854 HRd unit "covenant" x3 content_part
 #1141080 13 you | H9031 HSp2ms unit "covenant" x3 suffix
 #1141081 14 reign over | H4427A HVqq2ms
 #1141082 15 all | H3605 HNcmsa unit "all" x2 head
 #1141083 15 in/on/with | H9003 HR unit "all" x2 prefix
 #1141084 16 heart | H5315G HNcfsc
*#1141085 17 desires | H0183 HVpi3fs unit "desires" x2 content_part
*#1141086 17 desires | H0834A HTr unit "desires" x2 content_part
 #1141087 18 David | H1732 HNpm party=human
 #1141088 19 sent | H7971G HVpw3ms unit "sent" x2 head
 #1141089 19 your | H9021 HSp2ms unit "sent" x2 suffix
 #1141090 20 Abner | H0074 HNpm party=human unit "Abner" x2 content_part
 #1141091 20 Abner | H0853 HTo unit "Abner" x2 content_part
 #1141092 21 went | H1980G HVqw3ms
 #1141093 22 peace | H7965G HNcmsa unit "peace" x2 head
 #1141094 22 in/on/with | H9003 HR unit "peace" x2 prefix

## 2Sa 19:38 (2Sam.19.38)
And the king answered, “ Chimham shall go over with me, and I will do for him whatever seems good to you, and all that you desire of me I will do for you.”
 #1144025 0 king | H4428G HNcmsa unit "king" x2 head
 #1144026 0 [the] | H9009 HTd unit "king" x2 prefix
 #1144027 1 answered | H0559 HVqw3ms
 #1144028 2 Chimham | H3643 HNpm party=human
 #1144029 3 go | H5674A HVqi3ms unit "go" x3 content_part
 #1144030 3 go | H0854 HRd unit "go" x3 content_part
 #1144031 3 me | H9030 HSp1bs unit "go" x3 suffix
 #1144032 4 me | H0589 HPp1bs
 #1144033 5 do | H6213A HVqi1cs unit "do" x2 head
 #1144034 5 and | H9002 HC unit "do" x2 prefix
 #1144035 6 good | H2896A HAamsa unit "good" x5 content_part
 #1144036 6 [the] | H9009 HTd unit "good" x5 prefix
 #1144037 6 to/for | H9005 HRd unit "good" x5 prefix
 #1144038 6 him | H9033 HSp3ms unit "good" x5 suffix
 #1144039 6 good | H0853 HTo unit "good" x5 content_part
 #1144040 7 you | H5869I HNcfdc unit "you" x2 head
 #1144041 7 in/on/with | H9003 HR unit "you" x2 prefix
 #1144042 8 all | H3605 HNcmsa unit "all" x3 head
 #1144043 8 and | H9002 HC unit "all" x3 prefix
 #1144044 8 your | H9021 HSp2ms unit "all" x3 suffix
 #1144045 9 that | H0834A HTr
*#1144046 10 desire | H0977 HVqi2ms
 #1144047 11 of | H5921A HRd
 #1144048 12 do | H6213A HVqi1cs unit "do" x2 head
 #1144049 12 me | H9030 HSp1bs unit "do" x2 suffix
 #1144050 13 to/for | H9005 HRd unit "you" x2 prefix
 #1144051 13 you | H9032 HSp2ms unit "you" x2 suffix

## 1Ki 5:8 (1Kgs.5.8)
And Hiram sent to Solomon, saying, “I have heard the message that you have sent to me. I am ready to do all you desire in the matter of cedar and cypress timber.
 #1157231 0 Hiram | H2438G HNpm party=human
 #1157232 1 sent | H7971G HVqw3ms
 #1157233 2 to | H0413 HR
 #1157234 3 Solomon | H8010 HNpm party=human
 #1157235 4 saying | H0559 HVqcc unit "saying" x2 head
 #1157236 4 to/for | H9005 HR unit "saying" x2 prefix
 #1157237 5 heard | H8085G HVqp1cs
 #1157238 6 that | H0834A HTr
 #1157239 7 sent | H7971G HVqp2ms unit "sent" x2 content_part
 #1157240 7 sent | H0853 HTo unit "sent" x2 content_part
 #1157241 8 me | H0589 HPp1bs
 #1157242 9 to | H0413 HRd
 #1157243 10 do | H6213A HVqi1cs unit "do" x2 head
 #1157244 10 me | H9030 HSp1bs unit "do" x2 suffix
 #1157245 11 all | H3605 HNcmsc unit "all" x2 content_part
 #1157246 11 all | H0853 HTo unit "all" x2 content_part
*#1157247 12 desire | H2656 HNcmsc
 #1157248 13 matter | H6086G HNcmpc unit "matter" x3 head
 #1157249 13 in/on/with | H9003 HR unit "matter" x3 prefix
 #1157250 13 your | H9021 HSp2ms unit "matter" x3 suffix
 #1157251 14 cedar | H0730 HNcmpa
 #1157252 15 cypress | H1265 HNcmpa
 #1157253 16 timber | H6086G HNcmpc unit "timber" x3 head
 #1157254 16 and | H9002 HC unit "timber" x3 prefix
 #1157255 16 in/on/with | H9003 HR unit "timber" x3 prefix

## Est 2:13 (Esth.2.13)
when the young woman went in to the king in this way, she was given whatever she desired to take with her from the harem to the king’s palace.
 #1231759 0 young woman | H5291 HNcfsa unit "young woman" x2 head
 #1231760 0 [the] | H9009 HTd unit "young woman" x2 prefix
 #1231761 1 went in | H0935G HVqrfsa
 #1231762 2 to | H0413 HR
 #1231763 3 king | H4428G HNcmsa unit "king" x2 head
 #1231764 3 [the] | H9009 HTd unit "king" x2 prefix
 #1231765 4 this | H2088 HTm unit "way" x3 head
 #1231766 4 and | H9002 HC unit "way" x3 prefix
 #1231767 4 in/on/with | H9003 HR unit "way" x3 prefix
 #1231768 5 given | H5414G HVNi3ms
 #1231769 6 whatever | H3605 HNcmsa unit "whatever" x2 content_part
 #1231770 6 whatever | H0853 HTo unit "whatever" x2 content_part
*#1231771 7 desired | H0559 HVqi3fs unit "desired" x2 content_part
*#1231772 7 desired | H0834A HTr unit "desired" x2 content_part
 #1231773 8 take | H0935G HVqcc unit "take" x4 head
 #1231774 8 to/for | H9005 HRd unit "take" x4 prefix
 #1231775 8 to/for | H9005 HR unit "take" x4 prefix
 #1231776 8 her | H9034 HSp3fs unit "take" x4 suffix
 #1231777 9 harem | H1004B HNcmsc unit "harem" x5 content_part
 #1231778 9 from | H9006 HR unit "harem" x5 prefix
 #1231779 9 with | H5973A HRd unit "harem" x5 content_part
 #1231780 9 her | H9034 HSp3fs unit "harem" x5 suffix
 #1231781 9 harem | H0802H HNcmpa party=human unit "harem" x5 content_part
 #1231782 10 king’s | H4428G HNcmsa unit "king’s" x2 head
 #1231783 10 [the] | H9009 HTd unit "king’s" x2 prefix
 #1231784 11 palace | H1004B HNcmsc unit "palace" x3 content_part
 #1231785 11 [the] | H9009 HTd unit "palace" x3 prefix
 #1231786 11 palace | H5704 HR unit "palace" x3 content_part

## Job 21:14 (Job.21.14)
They say to God, ‘ Depart from us! We do not desire the knowledge of your ways.
 #1238005 0 say | H0559 HVqw3mp
 #1238006 1 God | H0410G HNcmsa party=divine unit "God" x2 head
 #1238007 1 to/for | H9005 HRd unit "God" x2 prefix
 #1238008 2 Depart | H5493H HVqv2ms
 #1238009 3 from | H4480A HRd
 #1238010 4 not | H3808 HTn NEGATOR unit "not" x2 head
 #1238011 4 your | H9021 HSp2bs unit "not" x2 suffix
*#1238012 5 desire | H2654A HVqp1cp
 #1238013 6 knowledge | H1847 HNcfsc unit "knowledge" x2 head
 #1238014 6 us | H9035 HSp1bp unit "knowledge" x2 suffix
 #1238015 7 ways | H1870G HNcmpc

## 2Sa 23:5 (2Sam.23.5)
“ For does not my house stand so with God? For he has made with me an everlasting covenant, ordered in all things and secure. For will he not cause to prosper all my help and my desire?
 #1145052 0 For | H3588A HTc
 #1145053 1 not | H3808 HTn NEGATOR
 #1145054 2 house | H1004M HNcmsc
 #1145055 3 so | H3651C HD
 #1145056 4 with | H5973A HR unit "with" x2 head
 #1145057 4 my | H9020 HSp1bs unit "with" x2 suffix
 #1145058 5 God | H0410G HNcmsa party=divine
 #1145059 6 For | H3588A HTc
 #1145060 7 made | H7760A HVqp3ms
 #1145061 8 everlasting | H5769G HNcmsa
 #1145062 9 covenant | H1285 HNcfsc
 #1145063 10 ordered | H6186A HVqsfsa unit "ordered" x3 head
 #1145064 10 to/for | H9005 HRd unit "ordered" x3 prefix
 #1145065 10 me | H9030 HSp1bs unit "ordered" x3 suffix
 #1145066 11 all | H3605 HNcmsa unit "all" x2 head
 #1145067 11 in/on/with | H9003 HRd unit "all" x2 prefix
 #1145068 12 secure | H8104H HVqsfsa
 #1145069 13 For | H3588A HTc
 #1145070 14 not | H3808 HTn NEGATOR unit "not" x2 content_part
 #1145071 14 not | H3588A HTc unit "not" x2 content_part
 #1145072 15 prosper | H6779 HVhi3ms
 #1145073 16 all | H3605 HNcmsc
 #1145074 17 help | H3468 HNcmsc
 #1145075 18 and | H3605 HNcmsc unit "and" x3 head
 #1145076 18 and | H9002 HC unit "and" x3 prefix
 #1145077 18 my | H9020 HSp1bs unit "and" x3 suffix
*#1145078 19 desire | H2656 HNcmsa

## Deu 12:21 (Deut.12.21)
If the place that the Lord your God will choose to put his name there is too far from you, then you may kill any of your herd or your flock, which the Lord has given you, as I have commanded you, and you may eat within your towns whenever you desire.
 #1075456 0 If | H3588A HTc
 #1075457 1 place | H4725 HNcmsa unit "place" x3 head
 #1075458 1 [the] | H9009 HTd unit "place" x3 prefix
 #1075459 1 you | H9031 HSp2ms unit "place" x3 suffix
 #1075460 2 that | H0834A HTr
 #1075461 3 Lord | H3068G HNpt party=divine
 #1075462 4 God | H0430G HNcmpc party=divine
 #1075463 5 choose | H0977 HVqi3ms
 #1075464 6 put | H7760H HVqcc unit "put" x3 head
 #1075465 6 to/for | H9005 HR unit "put" x3 prefix
 #1075466 6 your | H9021 HSp2ms unit "put" x3 suffix
 #1075467 7 name | H8034 HNcmsc
 #1075468 8 there | H8033G HD unit "there" x2 head
 #1075469 8 his | H9023 HSp3ms unit "there" x2 suffix
 #1075470 9 far | H7368 HVqi3ms
 #1075471 10 from | H4480A HR
 #1075472 11 kill | H2076 HVqq2ms
 #1075473 12 herd | H1241 HNcbsc unit "herd" x2 head
 #1075474 12 from | H9006 HR unit "herd" x2 prefix
 #1075475 13 flock | H6629G HNcbsc unit "flock" x4 head
 #1075476 13 from | H9006 HR unit "flock" x4 prefix
 #1075477 13 and | H9002 HC unit "flock" x4 prefix
 #1075478 13 your | H9021 HSp2ms unit "flock" x4 suffix
 #1075479 14 which | H0834A HTr unit "which" x2 head
 #1075480 14 your | H9021 HSp2ms unit "which" x2 suffix
 #1075481 15 Lord | H3068G HNpt party=divine
 #1075482 16 given | H5414G HVqp3ms
 #1075483 17 as | H0834A HTr unit "as" x4 head
 #1075484 17 like/as | H9004 HR unit "as" x4 prefix
 #1075485 17 to/for | H9005 HR unit "as" x4 prefix
 #1075486 17 you | H9031 HSp2ms unit "as" x4 suffix
 #1075487 18 commanded | H6680 HVpp1cs
 #1075488 19 eat | H0398 HVqq2ms unit "eat" x2 head
 #1075489 19 you | H9031 HSp2ms unit "eat" x2 suffix
 #1075490 20 towns | H8179H HNcmpc unit "towns" x2 head
 #1075491 20 in/on/with | H9003 HR unit "towns" x2 prefix
 #1075492 21 whenever | H3605 HNcmsc unit "whenever" x3 head
 #1075493 21 in/on/with | H9003 HR unit "whenever" x3 prefix
 #1075494 21 your | H9021 HSp2ms unit "whenever" x3 suffix
 #1075495 22 you | H5315I HNcfsc unit "you" x2 head
 #1075496 22 your | H9021 HSp2ms unit "you" x2 suffix
*#1075497 23 desire | H0185 HNcfsc

EXISTING OBSERVATIONS (nature evidence or unmarked) on this part's occurrences:
#12489 [strand-reading/key-statement/evidence, this run] The word stands for a person's own decision, desire or accord: "whatever my lord the king decides" (2Sa 15:15); "all that you desire of me I will do for you" (2Sa 19:38); "For you must choose, and not I" (Job 34:33); "choosing my words with him" (Job 9:14); "I chose their way and sat as chief" (Job 29:25). The escaped slave dwells "in the place that he shall choose within one of your towns, wherever it suits him" (Deu 23:16). With G0830 the Macedonians gave "beyond their means, of their own accord" (2Cor 8:3), and Titus went "of his own accord" (2Cor 8:17).
    nodes here: #1144046 #1144046; 10 elsewhere
#14605 [prior-capture/statement/evidence, this run] How it co-exists: Job's contest wants God's anger visible on the wicked. "Let him pay it out to them, that they may know it" (21:19). Job does not deny God's anger; he denies that it is seen where the friends say; The wicked in Job 21 reject God outright: "Depart from us! We do not desire the knowledge of your ways" (21:14).
    nodes here: #1238008 #1238012 #1238013 #1238015 #1238015 #1238015; 1 elsewhere
#15225 [prior-capture/statement/evidence, this run] Mocked as saviour, and in his trust: "He saved others; he cannot save himself" (Mar 15:31); "He trusts in God; let God deliver him now, if he desires him" (Mat 27:43). This is the mockery of Psa 22:8; "The soldiers also mocked him ... 'If you are the King of the Jews, save yourself!'" (Luk 23:36–37); Just before: "Father, forgive them, for they know not what they do" (23:34).
    nodes here: #1411899 #1411902 #1411906; 7 elsewhere
#15546 [prior-capture/statement/evidence, this run] Lazarus is laid at the gate of the rich man, covered with sores, and longs to be fed from what drops from his table (Luk 16:20-21), while the rich man feasts in luxury day by day (16:19); after death their places are reversed (16:22-26).
    nodes here: #1434191; 5 elsewhere
#15738 [prior-capture/use/evidence, this run] G1185 (deleazō) supplies the operative image for the deliberate pole: baiting a hook. Enticement works by appeal to his own desire (Jas 1:14) or sensual passions (2 Pet 2:18), that is, it succeeds through the target's own appetite, not force.
    nodes here: #1506393 #1506396
#17449 [prior-capture/statement/evidence, this run] Longing to see, and not seeing.; *"many prophets and righteous people longed to see what you see, and did not see it"* (Mat 13:17).; *"you will desire to see one of the days of the Son of Man, and you will not see it … Do not go out or follow them"* (Luk 17:22–23).; The longing is real, and it is not to be met by following whoever says "Look, here!"
    nodes here: #1436673
#17634 [prior-capture/statement/evidence, this run] Not wanting him, by reckoning: "Depart from us! We do not desire the knowledge of your ways. What is the Almighty, that we should serve him? And what profit do we get if we pray to him?" (Job 21:14–15), said by those who "spend their days in prosperity" (21:13).
    nodes here: #1238008 #1238012 #1238013 #1238015 #1238015 #1238015; 3 elsewhere
#17697 [prior-capture/statement/evidence, this run] Jesus goes up on the mountain and calls to him the ones he wills; they come, and he appoints twelve to be with him (Mar 3:13-14): his willing is the ground of the call.
    nodes here: #1425248 #1425251
#19476 [prior-capture/statement/evidence, this run] Setting: happens at the chosen place (6): Rejoice: Deu 12:18, Deu 16:11, Deu 16:15; Desire: Deu 12:21; *"Be careful to do"*: Deu 17:10
    nodes here: #1075497; 4 elsewhere
#19547 [prior-capture/statement/evidence, this run] Choice: The king hands the choice to Barzillai: *"I will do for him whatever seems good to you, and all that you desire of me I will do for you"* (v38). The choice made is Barzillai's: Chimham goes in his place.
    nodes here: #1144025 #1144035 #1144046
#19835 [prior-capture/statement/evidence, this run] H0977 bachar (to choose) is the ordinary verb of choosing, and the ESV renders it in several ways: choose; desire at 2Sa 19:38; to be chosen in the sense of preferred at Pro 16:16. The same verb is used of the Lord choosing the place for his name (Deu 12:5, 14) and of his answering choice at Isa 66:4.
    nodes here: #1144046; 5 elsewhere
#19858 [prior-capture/statement/evidence, this run] A choice that is honoured: Choosing is a freedom a person can lose, and Scripture gives it back. The escaped slave *"shall dwell with you … in the place that he shall choose within one of your towns, wherever it suits him. You shall not wrong him"* (Deu 23:16). The king hands the choice to the man who fed him in the wilderness: *"all that you desire of me I will do for you"* (2Sa 19:38).; The phrase *"the place that he shall choose within one of your towns"* has the same wording as *"the place that the Lord your God will choose"* (Deu 12:5, 14). I read this as the law giving the slave a small share of the kind of choosing the Lord keeps for his own dwelling. The verse does not draw this comparison (open item).
    nodes here: #1144025 #1144046; 6 elsewhere
#19937 [prior-capture/statement/evidence, this run] Given room away from the place. Ordinary meat need not be eaten at the chosen place. *"If the place that the Lord your God will choose to put his name there is too far from you, then you may kill … and you may eat within your towns whenever you desire"* (Deu 12:21). "Whenever you desire" is the soul's desire (*ʾawwāh*, desire, with *nepeš*, soul). It is spoken of plainly and allowed, with one limit: *"the blood is the life"* (12:23).
    nodes here: #1075463 #1075495 #1075497 #1075495; 2 elsewhere
#19958 [prior-capture/statement/evidence, this run] Desire.; The soul's desire for food is given room away from the chosen place (Deu 12:21).; The soul's whole desire draws a Levite to the chosen place (Deu 18:6).; The soul delights in its own abominations, beside a wrong choice (Isa 66:3, §2a).; *Why:* what the desire is turned toward. The same words for the soul's desire are used for meat in the towns and for the Levite's coming. The verses allow both. What the soul delights in decides the third.
    nodes here: #1075497; 3 elsewhere
#21119 [Analysis_phase_1/statement/evidence, this run] The speaker recalls the assembly at Horeb while speaking of the prophet to come (Deu 18:15-16).
    nodes here: #1073826 #1073841 #1073848 #1073860 #1073848 #1073848
#21124 [Analysis_phase_1/link/evidence, this run] They asked at Horeb; they said let us not hear or see; they gave their dying as the reason.
    nodes here: #1073826 #1073841 #1073848 #1073860 #1073848 #1073848
#21125 [Analysis_phase_1/link/evidence, this run] The voice and the fire are what they fear will bring death: his presence is too much for them.
    nodes here: #1073826 #1073841 #1073848 #1073860 #1073848 #1073848
#23453 [layer-2/pairing/evidence, this run] In 1Sa 18:25 Saul says the king desires only a bride-price of foreskins, while he thinks to make David fall by the Philistines: the stated desire covers the thought. In 1Ch 28:9 Solomon is to serve with a willing mind, for the Lord understands every plan and thought. In 2Sa 14:17 and 2Ki 7:12 will is the future of the quoted thought.
    nodes here: #1125678 #1125661; 7 elsewhere; traces #22905 #22906 #22910
#24595 [layer-2/pairing/evidence, this run] In Jam 1:14 desire (epithumia), six words after tempted, is the agent by hupo of lured and enticed, qualified by own. The WordNet control for this row pairs tempt with entice and its forms, a pairing inside this collection, which this verse shows beside desire.
    nodes here: #1506390 #1506396; traces #24553
#24731 [layer-2/pairing/evidence, this run] In Jam 1:14 desire (epithumia), three words after enticed, is the agent by hupo: the bait that takes the person is his own desire. The WordNet control pairs entice with tempt, a pairing inside this collection, which this verse shows.
    nodes here: #1506393 #1506396; traces #24664
#25077 [lexical/term/evidence, this run] Luk 16:21: epithymeo (to long for) as a present participle with an infinitive of being fed: Lazarus, laid at the gate, longs for the scraps from the table of the rich man; a bodily hunger directed at food.
    nodes here: #1434191
#25078 [lexical/term/evidence, this run] Luk 22:15: epithymeo (to long for) in the aorist, first person, with an infinitive: Jesus speaks of his own longing to eat the Passover with the disciples before he suffers; the ESV renders it earnestly desired, marking the longing as intense.
    nodes here: #1437267
#25079 [lexical/term/evidence, this run] Mar 3:13: thelo (to will) in the imperfect with persons as its object: Jesus calls to himself the ones he wills, and they come; the willing here is a choosing of persons.
    nodes here: #1425251
#25083 [lexical/term/evidence, this run] Jer 17:16: avah (to long for) in the Hithpael perfect, negated: the prophet states before God that he has not longed for the day of sickness; the reflexive stem presents the act as a longing of the self.
    nodes here: #1325406
#25084 [lexical/face/evidence, this run] Est 2:13: amar (to say) in the Qal imperfect, third person feminine: what the young woman named or asked for was given her to take to the king; the ESV renders the verb of saying as desired, so the English hides that her desire is a spoken request.
    nodes here: #1231771
#25097 [lexical/term/evidence, this run] Deu 18:16: shaal (to ask) in the Qal perfect, second person: the people asked of the Lord at Horeb, and the request is the plea quoted after it, not to hear his voice or see the fire again; the ESV renders the asking as desired.
    nodes here: #1073826
#25110 [lexical/term/evidence, this run] Mat 27:43: thelo (to want, take pleasure in) in the present with a person as object, in the words of the mockers: let God deliver him if God wants him; the willing is favour toward the one trusted.
    nodes here: #1411906
#25114 [lexical/term/evidence, this run] 2Sa 3:21 and 1Ki 11:37: avah (to desire) in the Piel imperfect, third person feminine, its subject the soul: the reign promised reaches as far as the soul desires; at 2Sa 3:21 the ESV renders the soul as heart.
    nodes here: #1141085 #1163399
#25121 [lexical/term/evidence, this run] 1Sa 18:25: chephets (delight, desire) as a noun in a clause of no desire save one: the king wants no bride-price but a hundred foreskins; the stated wish covers the plan to make David fall.
    nodes here: #1125661
#25125 [lexical/face/evidence, this run] Job 17:11: morash (possession) as a plural noun in construct with my heart: what the heart holds as its own is broken off with the plans as the days pass; the ESV renders the possessions as desires, so the English hides the sense of holding.
    nodes here: #1237406
#25134 [lexical/term/evidence, this run] Luk 17:22: epithymeo (to long for) in the future, second person plural, with an infinitive of seeing: Jesus foretells that the disciples will long for a day of the Son of Man and not be given the sight; the longing is foretold as unmet.
    nodes here: #1436673
#25138 [lexical/term/evidence, this run] Jam 1:14-15: epithymia (desire) as the own desire of a person: it lures and entices him, and when it has conceived it gives birth to sin, and sin brings forth death; the desire is pictured as a mother.
    nodes here: #1506396 #1506795
#25141 [lexical/term/evidence, this run] Mat 9:13 and Mat 12:7: thelo (to will, take pleasure in) in the present, first person, God speaking in the quoted word: he wills mercy and not sacrifice; Jesus sends the hearers to learn it, and lacking it they condemned the guiltless.
    nodes here: #1410189 #1412801
#25150 [lexical/term/evidence, this run] Heb 11:16: orego (to reach for, aspire) in the present middle, third person plural: the faithful reach out for a better, heavenly country, and God owns them as theirs for it; the middle shows the subjects stretching themselves toward it.
    nodes here: #1502956
#25160 [lexical/term/evidence, this run] 2Sa 19:38: bachar (to choose) in the Qal imperfect, second person: the king lets Barzillai choose what he will ask and promises to do it; the ESV renders the choosing as desire.
    nodes here: #1144046
#25166 [lexical/term/evidence, this run] Job 21:14: chaphets (to delight in) in the Qal perfect, first person plural, negated, with the knowledge of the ways of God as object: the wicked tell God to depart and refuse delight in knowing his ways.
    nodes here: #1238012
#25169 [lexical/term/evidence, this run] 2Sa 23:5: chephets (delight, desire) as a noun with help or salvation, in the last words of David: he trusts God to make his desire grow under the everlasting covenant.
    nodes here: #1145078
#25170 [lexical/term/evidence, this run] 1Ki 5:8: chephets (desire) as a noun in construct with a suffix: Hiram is ready to do what Solomon desires in cedar and cypress; the desire of the asker sets the measure of the service.
    nodes here: #1157247
#25194 [lexical/term/evidence, this run] Luk 23:20 and Act 24:27: thelo (to want) as a present participle in the wish of a governor over a prisoner: Pilate wants to release Jesus, and Felix, wanting to do the Jews a favour, leaves Paul in prison; the wish of the ruler bears on the fate of the accused.
    nodes here: #1438515 #1467877
#25195 [lexical/term/evidence, this run] Luk 10:29 and 1Ti 1:7: thelo (to want) as a present participle with an infinitive of standing, to justify oneself or to be teachers of the law; the wanting of a standing is shown as lacking, by a deflecting question or by want of understanding.
    nodes here: #1435785 #1498825
#25214 [layer-1/group/evidence, this run] Longing for a good yet to come: desire reaching toward a good not yet had, a sight, a day, a country, life or the water of life, met or denied; it holds in Luk 10:24, Heb 12:17, Luk 17:22, Luk 22:15, Amo 5:18, Jer 17:16, Heb 11:16, Psa 34:12 and Rev 22:17.
    nodes here: #1437267 #1431409 #1433964 #1504011 #1325406 #1508411 #1514898 #1264078 #1436673 #1502956 #1389644; traces #25078 #25080 #25083 #25100 #25113 #25120 #25134 #25150 #25206
#25217 [layer-1/group/evidence, this run] Delight in God: desire as delight in God, his name or his ways, held or refused; it holds in Psa 73:25, Isa 26:8, 2Ch 15:15 and Job 21:14.
    nodes here: #1238012 #1264014 #1264016 #1207899 #1304303; traces #25166 #25167 #25173 #25180 #25187
#25218 [layer-1/group/evidence, this run] Appetite: desire as a craving for food, drink or another bodily good, held by the soul, the eyes or the hungry body; it holds in Deu 12:15, Deu 14:26, Pro 23:3, Mic 7:1, Luk 16:21, Luk 5:39, Ecc 2:10 and Ecc 12:5.
    nodes here: #1434191 #1284979 #1430741 #1393833 #1284867 #1068269 #1280139 #1280155 #1068261 #1075497 #1079468; traces #25077 #25098 #25111 #25117 #25152 #25154 #25156 #25158
#25219 [layer-1/group/evidence, this run] A wish another supplies: desire as what one person asks or wants of another, who meets it or sets its measure; it holds in 1Ki 5:8, 1Ki 5:10, 1Ki 10:13, Est 2:13, 2Sa 19:38, Deu 18:16, Job 31:16, 1Sa 18:25, 1Sa 23:20 and Mat 15:28.
    nodes here: #1231772 #1231771 #1155309 #1163439 #1163460 #1202270 #1240892 #1163441 #1073826 #1125661 #1407335 #1131776 #1144046 #1157247; traces #25084 #25089 #25090 #25094 #25097 #25121 #25143 #25159 #25160 #25170
#25223 [layer-1/enrichment/evidence, this run] Desire met or withheld is borne out by H8378 taavah (desire, thing desired) at Psa 21:2, Pro 13:12 and Pro 21:25, H7522 ratson at Psa 145:19, H2656 chephets (desire, longing) at 2Sa 23:5 and Psa 107:30, and H5315L nephesh as appetite at Isa 58:10. Several codes reach desire by figure: H4862 mishalah (request, petition) at Psa 37:4, H4180 morash (possession) at Job 17:11, H4853A massa (that toward which the soul lifts itself) at Eze 24:25 and H3824 levav (heart, with inclination of will in its range) at Psa 20:4. H0834A and H0853 are particles with no sense of desire.
    nodes here: #1141085 #1141086 #1145078 #1163399 #1163400 #1237406 #1248439 #1260798 #1261572 #1261610 #1262107 #1264119 #1264347 #1264373 #1275755 #1276165 #1278508 #1278654 #1281282 #1287506 #1294111 #1294130 #1319488 #1351947 #1351949; traces #25211
#25231 [layer-1/enrichment/evidence, this run] A wish another supplies is borne out by H2656 chephets (desire, longing) at 1Ki 5:8, 1Ki 10:13 and Job 31:16, H0185 avvah at 1Sa 23:20 and G2309 thelo at Mat 15:28. Other codes name the asking or choosing rather than desire: H7592 shaal (to ask) at Deu 18:16, H0559 amar (to say) at Est 2:13 and H0977 bachar (to choose) at 2Sa 19:38, while H0834A and H3605 are a particle and a quantifier with no sense of desire.
    nodes here: #1073826 #1125661 #1131776 #1144046 #1155309 #1157247 #1163439 #1163441 #1163460 #1202270 #1231771 #1231772 #1240892 #1407335; traces #25219
#25238 [layer-2/face/evidence, this run] desire on H2656 chephets, a noun of delight: with its owner at 2Sa 23:5 and 1Ki 5:8, and as the things desired set against wisdom at Pro 3:15 and Pro 8:11; the ESV renders the noun as a verb at 1Ki 5:8, Pro 3:15 and Pro 8:11, and keeps it a noun, my desire, at 2Sa 23:5.
    nodes here: #1145078 #1157247 #1280572 #1280584; traces #25211 #25212 #25219
#25243 [layer-2/face/evidence, this run] desire on H0977 bachar (to choose) at 2Sa 19:38, an imperfect of choosing in the promise of the king; the ESV renders choosing as desire.
    nodes here: #1144046; traces #25219
#25247 [layer-2/face/evidence, this run] desire on G2309 thelo, a verb of willing: with an object of mercy at Mat 9:13 and Mat 12:7, of what is asked at Mat 15:28, as the request of Jesus at Joh 17:24, and with an infinitive at Rom 7:18, 1Cor 14:35, 2Cor 8:10, Gal 4:21, Gal 6:13, 1Ti 5:11, 2Ti 3:12 and Rev 11:6.
    nodes here: #1410189 #1412801 #1407335 #1454895 #1478338 #1483510 #1488155 #1490579 #1490488 #1498753 #1500128 #1516640; traces #25208 #25209 #25215 #25216 #25219
#25249 [layer-2/face/evidence, this run] desire on G1937 epithymeo, a verb of longing: with an infinitive of seeing at Luk 17:22, with an infinitive clause at Heb 6:11, and with no object at Jam 4:2.
    nodes here: #1436673 #1503926 #1506775; traces #25210 #25214 #25215
#25255 [layer-2/face/evidence, this run] desire on G3713 orego (to reach for) at Heb 11:16, a middle verb with a better country as its object.
    nodes here: #1502956; traces #25214
#25259 [layer-2/face/evidence, this run] desired on H7592 shaal (to ask) in the Qal perfect: the people asking of the Lord at Deu 18:16, and the eyes as subject at Ecc 2:10; the ESV renders asking as desiring.
    nodes here: #1073826 #1284979; traces #25218 #25219
#25264 [layer-2/face/evidence, this run] desired on H0559 amar (to say) in the Qal imperfect at Est 2:13, what the young woman would name; the ESV renders the saying as desiring.
    nodes here: #1231771; traces #25219
#25267 [layer-2/face/evidence, this run] desired on G2309 thelo: with persons as object at Mar 3:13, with an infinitive of seeing at Luk 10:24 and Luk 23:8 or of inheriting at Heb 12:17, and negated with sacrifices as object, said to God, at Heb 10:5 and Heb 10:8.
    nodes here: #1425251 #1431409 #1433964 #1502533 #1502541 #1504011; traces #25209 #25214 #25216
#25268 [layer-2/face/evidence, this run] desired on G1937 epithymeo with an infinitive of eating or being fed: Lazarus at Luk 16:21 and Jesus at Luk 22:15, where the ESV has earnestly desired.
    nodes here: #1434191 #1437267; traces #25214 #25218
#25273 [layer-2/face/evidence, this run] desires on H0183 avah, a verb in the Piel or Hithpael whose subject is the soul at 2Sa 3:21, 1Ki 11:37, Job 23:13, Pro 21:10 and Mic 7:1, and the man given wealth at Ecc 6:2.
    nodes here: #1141085 #1163399 #1240746 #1278340 #1287506 #1393833; traces #25209 #25210 #25211 #25218
#25275 [layer-2/face/evidence, this run] desires on H2656 chephets at 1Sa 18:25, a noun of delight in a clause naming the one thing the king wants; the ESV renders the noun as a verb.
    nodes here: #1125661; traces #25219
#25276 [layer-2/face/evidence, this run] desires on H4180 morash (possession) at Job 17:11, a plural noun in construct with my heart; the ESV renders what the heart holds as its desires.
    nodes here: #1237406; traces #25211
#25281 [layer-2/face/evidence, this run] desires on G2309 thelo in the present: with a person as object at Mat 27:43, with new wine at Luk 5:39, with God as subject and an infinitive at 1Ti 2:4, and as a participle of the one who wishes at Rev 22:17.
    nodes here: #1411906 #1430741 #1499236 #1514898; traces #25209 #25214 #25218
#25291 [layer-2/pairing/evidence, this run] A negator reaches the desire verb in a statement, denying that the desiring takes place: Job 21:14, Jer 17:16, Heb 10:5, Heb 10:8, and at Luk 5:39 a negated subject (no one) with the verb.
    nodes here: #1238012 #1325406 #1502533 #1502541 #1430741 #1238010 #1325405 #1502532 #1502540 #1430737; traces #25209 #25214 #25217 #25218
#25309 [layer-2/pairing/evidence, this run] A time word gives the desiring its duration or moment: long at Luk 23:8, a year ago at 2Cor 8:10, afterward at Heb 12:17 and the next day at Act 22:30.
    nodes here: #1433964 #1433962 #1488147 #1504010 #1462069; traces #25214
#25312 [layer-2/pairing/evidence, this run] At 2Cor 8:10 the pair not only ... but also sets the desiring beside the doing.
    nodes here: #1488155 #1488150 #1488151; traces #25215
#25317 [layer-2/pairing/evidence, this run] At 2Sa 23:5 a negator in a question reaches the verb of making prosper, so the question affirms that the desire will grow.
    nodes here: #1145078 #1145070; traces #25211
#25323 [layer-2/pairing/evidence, this run] Two parties are named, one whose desire the other meets or measures: Hiram and Solomon at 1Ki 5:8, 1Ki 5:10 and 1Ki 9:11, Solomon and the queen with his servants at 1Ki 10:13 and 2Ch 9:12, the king and Chimham at 2Sa 19:38, Abner and David at 2Sa 3:21, the young woman and the harem at Est 2:13, and the woman at Mat 15:28.
    nodes here: #1157247 #1163439 #1163441 #1163460 #1155309 #1202270 #1144046 #1141085 #1141086 #1231771 #1231772 #1407335 #1157231 #1157234 #1163429 #1163432 #1163442 #1163446 #1163463 #1163467 #1155302 #1155324 #1155330 #1202263 #1202287 #1144028 #1141062 #1141065 #1141087 #1141090 #1231781 #1407328; traces #25211 #25219
#25327 [layer-2/relation/evidence, this run] A human desire put to God as a request, asking him to grant or to refuse: the people at Horeb at Deu 18:16, the plea against the wicked at Psa 140:8 and the prayer of Paul for Israel at Rom 10:1.
    nodes here: #1073826 #1073827 #1073830 #1073846 #1073847 #1260330 #1260329 #1478213 #1478210 #1478217; traces #25210 #25215 #25219
#25331 [layer-2/relation/evidence, this run] Between two persons, the desire of one met or measured by the other: Hiram toward Solomon at 1Ki 5:8, 1Ki 5:10 and 1Ki 9:11, Solomon toward the queen at 1Ki 10:13 and 2Ch 9:12, Abner toward David at 2Sa 3:21, the king toward Chimham at 2Sa 19:38, the keepers toward the young woman at Est 2:13, and Jesus toward the woman at Mat 15:28.
    nodes here: #1157247 #1157231 #1157234 #1163439 #1163441 #1163429 #1163432 #1163460 #1163442 #1163446 #1163463 #1163467 #1155309 #1155302 #1155324 #1155330 #1202270 #1202263 #1202287 #1141085 #1141086 #1141062 #1141065 #1141087 #1141090 #1144046 #1144028 #1231771 #1231772 #1231781 #1407335 #1407323 #1407328; traces #25211 #25219
#25357 [layer-2/pairing/evidence, this run] At Mat 9:13 call stands nine words after desire, in the next sentence: what God desires is followed by whom Jesus came to call.
    nodes here: #1410189 #1410198; traces #25209
#25358 [layer-2/pairing/evidence, this run] At Mar 3:13 called stands three words before desired: Jesus calls to himself the ones he desires.
    nodes here: #1425251 #1425248; traces #25216
#25359 [layer-2/pairing/evidence, this run] At Heb 11:16 called stands eight words after desire: those who desire a better country are the ones God is not ashamed to be called God of.
    nodes here: #1502956 #1502964; traces #25214
#25364 [layer-2/pairing/evidence, this run] Choose names the choosing by the Lord of the place, set beside the desire of the soul in the same law: far before desire at Deu 12:21, and after desires as where the Levite comes at Deu 18:6.
    nodes here: #1075497 #1068319 #1068321 #1068322 #1075463 #1068329; traces #25216 #25218
#25370 [layer-2/pairing/evidence, this run] At Deu 12:21 commanded stands five words before desire: the slaughter is done as the Lord commanded, and then the eating as one desires.
    nodes here: #1075497 #1075487; traces #25218
#25371 [layer-2/pairing/evidence, this run] At 2Sa 23:5 ordered stands nine words before desire: the covenant is ordered and secure, and on it rests the prospering of the desire.
    nodes here: #1145078 #1145063; traces #25211
#25377 [layer-2/pairing/evidence, this run] A word of lasting time stands before desire on the side of God, as the ground on which the desire is met: the everlasting covenant at 2Sa 23:5, eleven words before, and the continual guiding of the Lord at Isa 58:11, two words before.
    nodes here: #1145078 #1294130 #1145061 #1294128; traces #25211
#25393 [layer-2/pairing/evidence, this run] At Job 21:14 depart stands three words before desire: the wicked tell God to depart and refuse delight in his ways in one saying.
    nodes here: #1238012 #1238008; traces #25217
#25398 [layer-2/pairing/evidence, this run] At Deu 18:16 die stands twenty words after desired, at the end of the plea: dying is what the asking at Horeb seeks to avoid.
    nodes here: #1073826 #1073860; traces #25219
#25404 [layer-2/pairing/evidence, this run] At Jer 17:16 sickness stands two words after desired, naming the day the prophet denies having desired.
    nodes here: #1325406 #1325410; traces #25214
#25406 [layer-2/pairing/evidence, this run] At Luk 22:15 earnestly stands directly before desired and is stored on G1939, the noun of desire: the cognate noun with the verb is rendered by the English adverb earnestly.
    nodes here: #1437267 #1437266; traces #25214
#25410 [layer-2/pairing/evidence, this run] At Jam 1:14 tempted and enticed stand six and three words before desire, which is named as the agent of the enticing in the same clause.
    nodes here: #1506396 #1506390 #1506393; traces #25210
#25430 [layer-2/pairing/evidence, this run] Mercy stands directly after desire as its object, what God desires rather than sacrifice: Mat 9:13 and Mat 12:7.
    nodes here: #1410189 #1412801 #1410190 #1412802; traces #25209
#25436 [layer-2/pairing/evidence, this run] Gladness stands before the desire word in the same verse, with the desire given as its reason or as what follows: Herod glad because he had long desired at Luk 23:8, the sailors glad before the desired haven at Psa 107:30, and Judah rejoicing before seeking with its whole desire at 2Ch 15:15.
    nodes here: #1433964 #1264119 #1207899 #1433959 #1264114 #1207884; traces #25211 #25214 #25217
#25440 [layer-2/pairing/evidence, this run] Reign stands three words before desires and reaches it: the reign offered extends over what the soul or heart desires, at 2Sa 3:21 and 1Ki 11:37.
    nodes here: #1141085 #1141086 #1163399 #1163400 #1141081 #1163395; traces #25211
#25443 [layer-2/pairing/evidence, this run] At 2Sa 23:5 secure stands seven words before desire, describing the covenant on which the prospering of the desire rests.
    nodes here: #1145078 #1145068; traces #25211
#25448 [layer-2/pairing/evidence, this run] At Deu 18:16 hear stands nine words after desired, negated: what the people asked of the Lord was not to hear his voice again.
    nodes here: #1073826 #1073841; traces #25219
#25449 [layer-2/pairing/evidence, this run] A hearing about another comes before the desire or its meeting: Hiram heard the message before offering what Solomon desires at 1Ki 5:8, and Herod had heard about Jesus as the ground of his long desire at Luk 23:8.
    nodes here: #1157247 #1433964 #1157237 #1433968; traces #25214 #25219
#25460 [layer-2/pairing/evidence, this run] At Heb 11:16 ashamed stands seven words after desire and is denied: God is not ashamed of those who desire the better country.
    nodes here: #1502956 #1502963; traces #25214
#25464 [layer-2/pairing/evidence, this run] At Luk 23:8 hoping stands eight words after desired, adding what Herod hoped to see beside his desire to see Jesus.
    nodes here: #1433964 #1433972; traces #25214
#25468 [layer-2/pairing/evidence, this run] Plans stand in parallel with the desire of the heart, in the same line: broken off two words before at Job 17:11, and fulfilled three words after at Psa 20:4.
    nodes here: #1237406 #1260798 #1237403 #1260807; traces #25211
#25472 [layer-2/pairing/evidence, this run] At Luk 10:29 justify stands directly after desiring as its infinitive, with the lawyer himself as the one to be justified.
    nodes here: #1435785 #1435786; traces #25208
#25475 [layer-2/pairing/evidence, this run] At Deu 12:21 kill stands twelve words before desire, naming the slaughter of herd and flock whose meat is then eaten as one desires.
    nodes here: #1075497 #1075472; traces #25218
#25478 [layer-2/pairing/evidence, this run] Knowing what God desires is set before the hearers: learn three words before at Mat 9:13, known three words before at Mat 12:7, and the knowledge of God four words after desire, ranked above burnt offerings, at Hos 6:6.
    nodes here: #1410189 #1412801 #1386335 #1410186 #1412798 #1386341; traces #25209
#25480 [layer-2/pairing/evidence, this run] A word of knowing frames the verse as what speaker or readers know: you know at Jer 17:16, know for a certainty at Jer 42:22, I know at Rom 7:18, you know at Heb 12:17, knowing this first at 2Pe 3:3, and what is known of the sect at Act 28:22.
    nodes here: #1325406 #1335685 #1478338 #1504011 #1509573 #1468247 #1325412 #1335670 #1335671 #1478324 #1504007 #1509560 #1468259; traces #25208 #25210 #25214 #25215
#25490 [layer-2/pairing/evidence, this run] At Luk 23:20 release stands directly after desiring as its infinitive: Pilate desires to release Jesus.
    nodes here: #1438515 #1438516; traces #25208
#25515 [layer-2/pairing/evidence, this run] At Luk 22:15 suffer stands eight words after desired, naming the time before which Jesus longs to eat the Passover.
    nodes here: #1437267 #1437275; traces #25214
#25523 [layer-2/pairing/evidence, this run] Answered stands before desire, naming the reply in which one grants what another desires: the king at 2Sa 19:38, nine words before, and Jesus at Mat 15:28, ten words before.
    nodes here: #1144046 #1407335 #1144027 #1407324 #1407325; traces #25219
#25530 [layer-2/pairing/evidence, this run] At 2Sa 3:21 peace stands five words after desires: Abner, who offers David the reign over what his heart desires, is sent away in peace.
    nodes here: #1141085 #1141086 #1141093; traces #25211
#25551 [layer-2/pairing/evidence, this run] At 2Sa 23:5 prosper stands four words before desire, as what God is asked to cause it to do.
    nodes here: #1145078 #1145072; traces #25211
#25553 [layer-2/pairing/evidence, this run] At Mat 9:13 righteous stands ten words after desire: those Jesus came not to call, after the saying on what God desires.
    nodes here: #1410189 #1410199; traces #25209
#25557 [layer-2/pairing/evidence, this run] At Mat 27:43 deliver stands four words before desires: the mockers make the deliverance by God depend on whether God desires him.
    nodes here: #1411906 #1411902; traces #25209
#25559 [layer-2/pairing/evidence, this run] At 2Sa 23:5 help stands two words before desire, paired with it as what God is asked to make prosper.
    nodes here: #1145078 #1145074; traces #25211
#25565 [layer-2/pairing/evidence, this run] Do stands two to five words from desire, with another party doing what the one who desires wants: the king at 2Sa 19:38, Hiram at 1Ki 5:8, and the guests left to do as they desired at Est 1:8.
    nodes here: #1144046 #1157247 #1233824 #1144033 #1144048 #1157243 #1233818; traces #25216 #25219
#25566 [layer-2/pairing/evidence, this run] Doing is set beside the desiring as its completion or its hindrance: the doing begun with the desiring at 2Cor 8:10, the finishing of the doing at 2Cor 8:11, the doing hindered by the opposed desires at Gal 5:17, and the doing well of the man whose desire is under control at 1Cor 7:37.
    nodes here: #1488155 #1488745 #1488746 #1491023 #1482997 #1488152 #1488741 #1491036 #1483008; traces #25210 #25215 #25216
#25575 [layer-2/pairing/evidence, this run] At 2Cor 8:10 give stands fourteen words before desire, as Paul giving his judgment on the matter, not a giving of goods.
    nodes here: #1488155 #1488141; traces #25215
#25580 [layer-2/pairing/evidence, this run] At Mat 9:13 sinners stands twelve words after desire, naming those Jesus came to call after the saying on what God desires.
    nodes here: #1410189 #1410201; traces #25209
#25598 [layer-2/pairing/evidence, this run] At 1Sa 18:25 thought stands twelve words after desires: the stated desire of the king covers what Saul thought, to make David fall.
    nodes here: #1125661 #1125678; traces #25219
#25603 [layer-2/pairing/evidence, this run] At Mat 27:43 trusts stands seven words before desires: the trust of Jesus in God is set beside the question whether God desires him.
    nodes here: #1411906 #1411899; traces #25209
#25617 [layer-2/pairing/evidence, this run] At 2Cor 8:10 judgment stands thirteen words before desire, as the counsel Paul gives on the gift the readers began to desire.
    nodes here: #1488155 #1488142; traces #25215
#26359 [layer-1/group/evidence, this run] Desire as what God holds above sacrifice: God desires mercy and not sacrifice in Mat 9:13 and Mat 12:7, and steadfast love and not sacrifice in Hos 6:6; the desired thing is a quality of dealing with others, set against the offering.
    nodes here: #1410189 #1412801 #1386335
#26360 [layer-1/group/evidence, this run] Desire as God's delight in a person, put as a challenge by mockers: in Mat 27:43 the bystanders say God is to deliver Jesus if he desires him; the desire is God's favour toward the one who trusts him.
    nodes here: #1411906
#26362 [layer-1/enrichment/evidence, this run] G2309, head to will/desire, bears the verb in Mat 9:13 and Mat 12:7, a quotation of Hos 6:6 where H2654A, head to delight in, stands; the Greek head names willing and the Hebrew head names delight, so the two codes of one saying differ.
    nodes here: #1410189 #1412801 #1386335; traces #26359
#26363 [layer-1/enrichment/evidence, this run] G2309, head to will/desire, bears the verb in Mat 27:43; the head names willing, and its sense as God's favour toward a person is read from the verse.
    nodes here: #1411906; traces #26360
