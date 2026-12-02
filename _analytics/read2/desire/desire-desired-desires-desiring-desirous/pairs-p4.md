# read2 packet: desire / desire; desired; desires; desiring; desirous -- step 2.1 (what stands with the subgroup's words in each verse, read from the stored structure) -- part 4 of 8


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
## Isa 26:8 (Isa.26.8)
In the path of your judgments, O Lord, we wait for you; your name and remembrance are the desire of our soul.
 #1304290 0 path | H0734 HNcmsc unit "path" x2 content_part
 #1304291 0 path | H0637 HTj unit "path" x2 content_part
 #1304292 1 judgments | H4941G HNcmpc
 #1304293 2 Lord | H3068G HNpt party=divine unit "Lord" x2 head
 #1304294 2 your | H9021 HSp2ms unit "Lord" x2 suffix
 #1304295 3 wait | H6960A HVpp1cp
 #1304296 4 name | H8034 HNcmsc unit "name" x3 head
 #1304297 4 to/for | H9005 HR unit "name" x3 prefix
 #1304298 4 you | H9031 HSp2ms unit "name" x3 suffix
 #1304299 5 remembrance | H2143 HNcmsc unit "remembrance" x4 head
 #1304300 5 to/for | H9005 HR unit "remembrance" x4 prefix
 #1304301 5 and | H9002 HC unit "remembrance" x4 prefix
 #1304302 5 your | H9021 HSp2ms unit "remembrance" x4 suffix
*#1304303 6 desire | H8378 HNcfsc unit "desire" x2 head
 #1304304 6 your | H9021 HSp2ms unit "desire" x2 suffix
 #1304305 7 soul | H5315G HNcfsa

## Mat 12:7 (Matt.12.7)
And if you had known what this means, ‘I desire mercy, and not sacrifice,’ you would not have condemned the guiltless.
 #1412796 0 And | G1161 CONJ
 #1412797 1 if | G1487G COND
 #1412798 2 known | G1097 V-LAI-2P
 #1412799 3 what | G5101 I-NSN
 #1412800 4 means | G1510 V-PAI-3S
*#1412801 5 desire | G2309 V-PAI-1S
 #1412802 6 mercy | G1656 N-ASN
 #1412803 7 and | G2532 CONJ
 #1412804 8 not | G3756 PRT-N NEGATOR
 #1412805 9 sacrifice | G2378 N-ASF
 #1412806 10 you would | G0302 PRT
 #1412807 11 not | G3756 PRT-N NEGATOR
 #1412808 12 condemned | G2613 V-AAI-2P
 #1412809 13 guiltless | G0338 A-APM

## Pro 21:10 (Prov.21.10)
The soul of the wicked desires evil; his neighbor finds no mercy in his eyes.
 #1278338 0 soul | H5315G HNcfsa
 #1278339 1 wicked | H7563 HNcmsa
*#1278340 2 desires | H0183 HVpp3fs
 #1278341 3 evil | H7451B HAamsa
 #1278342 4 his | H9023 HSp3ms
 #1278343 5 neighbor | H7453 HNcmsc party=human unit "neighbor" x2 head
 #1278344 5 his | H9023 HSp3ms unit "neighbor" x2 suffix
 #1278345 6 no | H3808 HTn NEGATOR
 #1278346 7 mercy | H2603A HVHi3ms
 #1278347 8 eyes | H5869A HNcfdc unit "eyes" x2 head
 #1278348 8 in/on/with | H9003 HR unit "eyes" x2 prefix

## Pro 19:22 (Prov.19.22)
What is desired in a man is steadfast love, and a poor man is better than a liar.
*#1278399 0 desired | H8378 HNcfsc
 #1278400 1 man | H0120G HNcmsa party=human
 #1278401 2 steadfast love | H2617A HNcmsc
 #1278402 3 poor man | H7326 HVqrmsa
 #1278403 4 better | H2896A HAamsa unit "better" x3 head
 #1278404 4 and | H9002 HC unit "better" x3 prefix
 #1278405 4 his | H9023 HSp3ms unit "better" x3 suffix
 #1278406 5 than | H9006 HR
 #1278407 6 liar | H0376G HNcmsc party=human unit "liar" x2 content_part
 #1278408 6 liar | H3577 HNcmsa unit "liar" x2 content_part

## Hos 6:6 (Hos.6.6)
For I desire steadfast love and not sacrifice, the knowledge of God rather than burnt offerings.
*#1386335 0 desire | H2654A HVqp1cs
 #1386336 1 steadfast love | H2617A HNcmsa unit "steadfast love" x2 content_part
 #1386337 1 steadfast love | H3588A HTc unit "steadfast love" x2 content_part
 #1386338 2 not | H3808 HTn NEGATOR
 #1386339 3 sacrifice | H2077 HNcmsa unit "sacrifice" x2 head
 #1386340 3 and | H9002 HC unit "sacrifice" x2 prefix
 #1386341 4 knowledge | H1847 HNcfsc unit "knowledge" x2 head
 #1386342 4 and | H9002 HC unit "knowledge" x2 prefix
 #1386343 5 God | H0430G HNcmpa party=divine
 #1386344 6 burnt offerings | H5930A HNcfpa unit "burnt offerings" x2 head
 #1386345 6 from | H9006 HR unit "burnt offerings" x2 prefix

## 2Ch 15:15 (2Chr.15.15)
And all Judah rejoiced over the oath, for they had sworn with all their heart and had sought him with their whole desire, and he was found by them, and the Lord gave them rest all around.
 #1207882 0 all | H3605 HNcmsc
 #1207883 1 Judah | H3063G HNpl
 #1207884 2 rejoiced | H8055 HVqw3mp
 #1207885 3 over | H5921A HR
 #1207886 4 oath | H7621 HNcfsa unit "oath" x2 head
 #1207887 4 [the] | H9009 HTd unit "oath" x2 prefix
 #1207888 5 sworn | H7650 HVNp3cp unit "sworn" x2 head
 #1207889 5 their | H9028 HSp3mp unit "sworn" x2 suffix
 #1207890 6 all | H3605 HNcmsc unit "all" x3 content_part
 #1207891 6 in/on/with | H9003 HR unit "all" x3 prefix
 #1207892 6 all | H3588A HTc unit "all" x3 content_part
 #1207893 7 heart | H3824 HNcmsc
 #1207894 8 sought | H1245 HVpp3cp unit "sought" x2 head
 #1207895 8 their | H9028 HSp3mp unit "sought" x2 suffix
 #1207896 9 whole | H3605 HNcmsc unit "whole" x3 head
 #1207897 9 and | H9002 HC unit "whole" x3 prefix
 #1207898 9 in/on/with | H9003 HR unit "whole" x3 prefix
*#1207899 10 desire | H7522 HNcmsc
 #1207900 11 found | H4672 HVNw3ms unit "found" x2 head
 #1207901 11 him | H9033 HSp3ms unit "found" x2 suffix
 #1207902 12 Lord | H3068G HNpt party=divine
 #1207903 13 gave them rest | H5117 HVhw3ms unit "gave them rest" x3 head
 #1207904 13 to/for | H9005 HR unit "gave them rest" x3 prefix
 #1207905 13 them | H9038 HSp3mp unit "gave them rest" x3 suffix
 #1207906 14 around | H5439G HNcbsa unit "around" x4 head
 #1207907 14 from | H9006 HR unit "around" x4 prefix
 #1207908 14 to/for | H9005 HR unit "around" x4 prefix
 #1207909 14 them | H9038 HSp3mp unit "around" x4 suffix

## Jude 7 (Jude.1.7)
just as Sodom and Gomorrah and the surrounding cities, which likewise indulged in sexual immorality and pursued unnatural desire, serve as an example by undergoing a punishment of eternal fire.
 #1512336 0 as | G5613 PRT
 #1512337 1 Sodom | G4670 N-NPN-L
 #1512338 2 and | G2532 CONJ
 #1512339 3 Gomorrah | G1116 N-NSF-L
 #1512340 4 and | G2532 CONJ
 #1512341 5 surrounding | G4012 PREP unit "surrounding" x2 content_part
 #1512342 5 surrounding | G0846 P-APF unit "surrounding" x2 content_part
 #1512343 6 cities | G4172 N-NPF
 #1512344 7 which | G3778 P-APF
 #1512345 8 likewise | G3664 A-ASM unit "likewise" x2 content_part
 #1512346 8 likewise | G5158 N-ASM unit "likewise" x2 content_part
 #1512347 9 sexual immorality | G1608 V-AAP-NPF
 #1512348 10 and | G2532 CONJ
 #1512349 11 pursued | G0565 V-2AAP-NPF unit "pursued" x2 content_part
 #1512350 11 pursued | G3694 PREP unit "pursued" x2 content_part
 #1512351 12 unnatural | G2087 A-GSF
*#1512352 13 desire | G4561 N-GSF
 #1512353 14 serve | G4295 V-PNI-3P
 #1512354 15 example | G1164 N-ASN
 #1512355 16 undergoing | G5254 V-PAP-NPF
 #1512356 17 punishment | G1349 N-ASF
 #1512357 18 eternal | G0166 A-GSN
 #1512358 19 fire | G4442 N-GSN

## 1Cor 7:37 (1Cor.7.37)
But whoever is firmly established in his heart, being under no necessity but having his desire under control, and has determined this in his heart, to keep her as his betrothed, he will do well.
 #1482985 0 But | G1161 CONJ
 #1482986 1 whoever | G3739 R-NSM
 #1482987 2 firmly | G2476 V-RAI-3S
 #1482988 3 established | G1476 A-NSM
 #1482989 4 in | G1722 PREP
 #1482990 5 heart | G2588 N-DSF
 #1482991 6 under | G2192 V-PAP-NSM
 #1482992 7 no | G3361 PRT-N NEGATOR
 #1482993 8 necessity | G0318 N-ASF
 #1482994 9 but | G1161 CONJ
 #1482995 10 having | G2192 V-PAI-3S
 #1482996 11 his | G2398 A-GSN
*#1482997 12 desire | G2307 N-GSN
 #1482998 13 under control | G1849 N-ASF
 #1482999 14 and | G2532 CONJ
 #1483000 15 has determined | G2919 V-RAI-3S
 #1483001 16 this | G3778 P-GSM
 #1483002 17 in | G1722 PREP
 #1483003 18 his | G0846 P-GSM
 #1483004 19 heart | G2588 N-DSF
 #1483005 20 keep | G5083I V-PAN
 #1483006 21 his | G1438 F-3GSM
 #1483007 22 betrothed | G3933 N-ASF
 #1483008 23 do | G4160G V-FAI-3S
 #1483009 24 well | G2573 ADV

## Pro 21:25 (Prov.21.25)
The desire of the sluggard kills him, for his hands refuse to labor.
*#1278508 0 desire | H8378 HNcfsc
 #1278509 1 sluggard | H6102 HAamsa
 #1278510 2 kills | H4191 HVhi3fs
 #1278511 3 for | H3588A HTc unit "for" x2 head
 #1278512 3 him | H9033 HSp3ms unit "for" x2 suffix
 #1278513 4 hands | H3027G HNcbdc
 #1278514 5 refuse | H3985 HVpp3cp
 #1278515 6 labor | H6213A HVqcc unit "labor" x3 head
 #1278516 6 to/for | H9005 HR unit "labor" x3 prefix
 #1278517 6 his | H9023 HSp3ms unit "labor" x3 suffix

## Jer 42:22 (Jer.42.22)
Now therefore know for a certainty that you shall die by the sword, by famine, and by pestilence in the place where you desire to go to live.”
 #1335668 0 Now | H6258 HD unit "Now" x2 head
 #1335669 0 and | H9002 HC unit "Now" x2 prefix
 #1335670 1 know | H3045 HVqaa
 #1335671 2 certainty | H3045 HVqi2mp
 #1335672 3 that | H3588A HTc
 #1335673 4 die | H4191 HVqi2mp
 #1335674 5 sword | H2719 HNcfsa unit "sword" x2 head
 #1335675 5 in/on/with | H9003 HRd unit "sword" x2 prefix
 #1335676 6 famine | H7458 HNcmsa unit "famine" x2 head
 #1335677 6 in/on/with | H9003 HRd unit "famine" x2 prefix
 #1335678 7 pestilence | H1698 HNcmsa unit "pestilence" x3 head
 #1335679 7 and | H9002 HC unit "pestilence" x3 prefix
 #1335680 7 in/on/with | H9003 HRd unit "pestilence" x3 prefix
 #1335681 8 place | H4725 HNcmsa unit "place" x2 head
 #1335682 8 in/on/with | H9003 HRd unit "place" x2 prefix
 #1335683 9 where | H0834A HTr unit "where" x2 content_part
 #1335684 9 where | H8033G HD unit "where" x2 content_part
*#1335685 10 desire | H2654A HVqp2mp
 #1335686 11 go | H0935G HVqcc unit "go" x2 head
 #1335687 11 to/for | H9005 HR unit "go" x2 prefix
 #1335688 12 live | H1481A HVqcc unit "live" x2 head
 #1335689 12 to/for | H9005 HR unit "live" x2 prefix

EXISTING OBSERVATIONS (nature evidence or unmarked) on this part's occurrences:
#16428 [prior-capture/statement/evidence, this run] Mercy refused to a soul: "we saw the distress of his soul, when he begged us and we did not listen" (Gen 42:21); "The soul of the wicked desires evil; his neighbor finds no mercy in his eyes" (Pro 21:10); "No eye pitied you … you were cast out" (Eze 16:5); "Your eye shall not pity. It shall be life for life" (Deu 19:21)
    nodes here: #1278338 #1278339 #1278340 #1278341 #1278346 #1278338 #1278338; 11 elsewhere
#16544 [prior-capture/statement/evidence, this run] 2.3 The soul and wickedness: "The soul of the wicked desires evil" (Pro 21:10); "their soul delights in their abominations" (Isa 66:3); "the wicked boasts of the desires of his soul" (Psa 10:3)
    nodes here: #1278338 #1278339 #1278340 #1278341 #1248499 #1248500 #1248502 #1248504 #1278338 #1248504 #1248504; 3 elsewhere
#16842 [prior-capture/statement/evidence, this run] 6.3 Flesh and justification: "by works of the law no human being [*flesh*] will be justified" (Rom 3:20; Gal 2:16); "God has done what the law, weakened by the flesh, could not do … in the likeness of sinful flesh … he condemned sin in the flesh" (Rom 8:3); "manifested in the flesh, vindicated by the Spirit" (1Ti 3:16) [U]; "you were justified in the name of the Lord Jesus Christ and by the Spirit of our God" (1Co 6:11) [D1]; "unnatural desire [*other flesh*] … undergoing a punishment of eternal fire" (Jude 7); [Claude reading] Within this cluster *flesh* means three things: all humanity, which cannot be justified; the place where sin is condemned; and Christ's own flesh, which is vindicated by the Spirit. This extends Batch G §7 (flesh valued by circumstance).
    nodes here: #1512352 #1512356; 26 elsewhere
#17003 [prior-capture/statement/evidence, this run] 1.2 The soul longing for God: "As a deer pants for flowing streams, so pants my soul for you, O God. My soul thirsts for God" (Psa 42:1–2); "my soul thirsts for you; my flesh faints for you" (Psa 63:1) — soul and flesh together; "My soul longs, yes, faints for the courts of the Lord; my heart and flesh sing for joy" (Psa 84:2) — soul, heart and flesh; "My soul is consumed with longing for your rules" (Psa 119:20); "My soul longs for your salvation" (Psa 119:81); "your name and remembrance are the desire of our soul" (Isa 26:8)
    nodes here: #1304303 #1304305; 8 elsewhere
#17009 [prior-capture/statement/evidence, this run] Desire governed in the heart: "firmly established in his heart … having his desire under control … determined this in his heart" (1Co 7:37).
    nodes here: #1482988 #1482990 #1482997 #1482998 #1483004
#17096 [prior-capture/statement/evidence, this run] 6.1 The soul waits and hopes: "I wait for the Lord, my soul waits, and in his word I hope" (Psa 130:5); "Our soul waits for the Lord" (Psa 33:20); "For God alone, O my soul, wait in silence, for my hope is from him" (Psa 62:5); "My soul longs for your salvation; I hope in your word" (Psa 119:81); "we wait for you; your name … the desire of our soul" (Isa 26:8); "The Lord is good to those who wait for him, to the soul who seeks him" (Lam 3:25); "your hope will not be cut off" — wisdom "to your soul" (Pro 24:14)
    nodes here: #1304295 #1304303 #1304305 #1304305; 29 elsewhere
#17106 [prior-capture/statement/evidence, this run] 7.1 Seeking the Lord with heart and soul: "you will find him, if you search after him with all your heart and with all your soul" (Deu 4:29); "a covenant to seek the Lord … with all their heart and with all their soul" (2Ch 15:12); "sworn with all their heart … sought him with their whole desire" (2Ch 15:15); "You will seek me and find me, when you seek me with all your heart" (Jer 29:13); "With my whole heart I seek you" (Psa 119:10); "who seek him with their whole heart" (Psa 119:2); "he sought the Lord with all his heart" (2Ch 22:9); "seeking his God, he did with all his heart" (2Ch 31:21)
    nodes here: #1207893 #1207894 #1207899; 21 elsewhere
#17438 [prior-capture/statement/evidence, this run] What is wanted in a person. *"What is desired in a man is steadfast love"* (Pro 19:22).
    nodes here: #1278399 #1278401
#17924 [prior-capture/statement/evidence, this run] Jeremiah 42 in order.: They ask: *"whatever the Lord our God says … we will do it"* (42:20).; God answers with a promise: *"Do not fear the king of Babylon … for I am with you"* (42:11).; They want the opposite: *"No, we will go to the land of Egypt, where we shall not see war or hear the sound of the trumpet or be hungry for bread"* (42:14).; The reply: *"the sword that you fear shall overtake you there … and the famine of which you are afraid shall follow close after you"* (42:16), and *"in the place where you desire to go to live"* (42:22).
    nodes here: #1335685; 7 elsewhere
#24166 [layer-2/pairing/evidence, this run] In Jude 7 'desire' (sarx, G4561, flesh) is what the cities went after, flesh that is other, rendered unnatural desire.
    nodes here: #1512349 #1512350 #1512352; traces #24111
#25099 [lexical/term/evidence, this run] Pro 19:22: taavah (desire) as a noun in construct with man: the ESV reads it as what is looked for in a man, steadfast love; the construct can also be read as the desire a man himself has. I read the ESV sense, since the second half sets the poor man above the liar.
    nodes here: #1278399
#25116 [lexical/term/evidence, this run] Pro 21:10: avah (to desire) in the Piel perfect with the soul of the wicked as subject and evil as object; the neighbour finds no mercy in his eyes.
    nodes here: #1278340
#25140 [lexical/term/evidence, this run] 1Cor 7:37: thelema (will) in the genitive after authority: the man has authority over his own will and has decided in his heart to keep his betrothed; the ESV renders it as having his desire under control.
    nodes here: #1482997
#25151 [lexical/face/evidence, this run] Jude 7: sarx (flesh) in the genitive, the other flesh that Sodom and Gomorrah went after: the ESV renders the pursuit of flesh as pursuing unnatural desire, so the English hides the bodily word.
    nodes here: #1512352
#25168 [lexical/term/evidence, this run] Hos 6:6: chaphets (to delight in) in the Qal perfect, first person, God speaking: he delights in steadfast love and the knowledge of God rather than sacrifice and burnt offerings; the verb ranks one offering above another.
    nodes here: #1386335
#25180 [lexical/term/evidence, this run] 2Ch 15:15: ratson (will, goodwill) as a noun with a suffix, set in parallel with the heart: Judah sought the Lord with their entire will after the oath, and he was found by them.
    nodes here: #1207899
#25186 [lexical/term/evidence, this run] Pro 21:25: taavah (desire) in construct with the sluggard: his desire kills him because his hands refuse to work; the desire without labour is deadly.
    nodes here: #1278508
#25187 [lexical/term/evidence, this run] Isa 26:8: taavah (desire) in construct with our soul: the name and remembrance of the Lord are what the soul desires, as the people wait for him in the path of his judgments.
    nodes here: #1304303
#25229 [layer-1/enrichment/evidence, this run] Delight in God is borne out by H2654A chaphets (to delight in, take pleasure in) at Psa 73:25 and Job 21:14, H8378 taavah, whose range names the longings of the heart, at Isa 26:8, and H7522 ratson (goodwill, desire) at 2Ch 15:15. H3808 lo (not) at Psa 73:25 is a negator with no sense of delight; it limits the delight to God.
    nodes here: #1207899 #1238012 #1264014 #1264016 #1304303; traces #25217
#25240 [layer-2/face/evidence, this run] desire on H7522 ratson, a noun of favour or will: the will of Judah at 2Ch 15:15 and what God satisfies or fulfils at Psa 145:16 and Psa 145:19.
    nodes here: #1207899 #1261572 #1262107; traces #25211 #25217
#25252 [layer-2/face/evidence, this run] desire on G2307 thelema (will) at 1Cor 7:37, in the genitive after authority; the ESV renders the will as desire under control.
    nodes here: #1482997; traces #25216
#25256 [layer-2/face/evidence, this run] desire on G4561 sarx (flesh) at Jude 7, the other flesh pursued; the ESV renders the noun flesh as unnatural desire.
    nodes here: #1512352; traces #25210
#25266 [layer-2/face/evidence, this run] desired on H8378 taavah at Pro 19:22, a noun in construct with man opening the proverb; the ESV renders the noun as what is desired in him.
    nodes here: #1278399; traces #25212
#25292 [layer-2/pairing/evidence, this run] The negator stands after the object of desire and reaches a second object, setting what is desired against what is not: mercy or steadfast love and not sacrifice at Hos 6:6, Mat 9:13 and Mat 12:7.
    nodes here: #1386335 #1410189 #1412801 #1386338 #1410192 #1412804; traces #25209
#25307 [layer-2/pairing/evidence, this run] A locative adverb names the place the desire is set on: where at Jer 42:22 and there at Jer 44:14.
    nodes here: #1335685 #1335684 #1319467; traces #25208
#25311 [layer-2/pairing/evidence, this run] At 1Cor 7:37 a negator of necessity stands beside the will under control, in the same clause.
    nodes here: #1482997 #1482992; traces #25216
#25366 [layer-2/pairing/evidence, this run] At 1Cor 7:37 has determined stands three words after desire under control, both of the same man and his heart.
    nodes here: #1482997 #1483000; traces #25216
#25373 [layer-2/pairing/evidence, this run] At Isa 26:8 judgments stands five words before desire: the waiting in the path of the judgments of the Lord comes before the desire for his name.
    nodes here: #1304303 #1304292; traces #25217
#25375 [layer-2/pairing/evidence, this run] At Mat 12:7 condemned stands seven words after desire: not knowing what God desires is given as why the guiltless were condemned.
    nodes here: #1412801 #1412808; traces #25209
#25385 [layer-2/pairing/evidence, this run] At Pro 19:22 liar stands six words after desired, in the second half: the poor man is set above the liar.
    nodes here: #1278399 #1278408; traces #25212
#25400 [layer-2/pairing/evidence, this run] At Jer 42:22 die stands six words before desire: the dying by sword, famine and pestilence is set in the very place the remnant desire to go.
    nodes here: #1335685 #1335673; traces #25208
#25426 [layer-2/pairing/evidence, this run] At 1Cor 7:37 firmly established stands ten and nine words before desire: the man firm in his heart is the one who has his desire under control.
    nodes here: #1482997 #1482987 #1482988; traces #25216
#25429 [layer-2/pairing/evidence, this run] At Isa 26:8 remembrance stands directly before desire, beside the name of the Lord, as what the desire of the soul is.
    nodes here: #1304303 #1304299; traces #25217
#25431 [layer-2/pairing/evidence, this run] At Pro 21:10 mercy stands five words after desires and is denied: the neighbor finds none in the eyes of the one whose soul desires evil.
    nodes here: #1278340 #1278346; traces #25210
#25454 [layer-2/pairing/evidence, this run] Heart stands in a clause beside the desire, not as its owner: sworn with the whole heart beside seeking with the whole desire at 2Ch 15:15, the heart strengthened at Psa 10:17, the heart made sick at Pro 13:12, the heart kept from no pleasure at Ecc 2:10, the heart firm and determined at 1Cor 7:37, absence in person not in heart at 1Th 2:17, and saying in their hearts at Psa 35:25.
    nodes here: #1207899 #1261610 #1281282 #1284979 #1482997 #1497263 #1255199 #1207893 #1261613 #1281280 #1284987 #1284988 #1284993 #1482990 #1483004 #1497258 #1255195; traces #25210 #25211 #25213 #25216 #25217 #25218
#25467 [layer-2/pairing/evidence, this run] At Mat 12:7 guiltless stands eight words after desire, naming those condemned by not knowing what God desires.
    nodes here: #1412801 #1412809; traces #25209
#25473 [layer-2/pairing/evidence, this run] At Pro 21:25 kills stands two words after desire with the desire as its subject: the desire of the sluggard is what kills him.
    nodes here: #1278508 #1278510; traces #25211
#25481 [layer-2/pairing/evidence, this run] At Pro 21:25 labor stands six words after desire and is refused: the hands that refuse to labor are why the desire kills.
    nodes here: #1278508 #1278515; traces #25211
#25497 [layer-2/pairing/evidence, this run] Steadfast love stands directly or two words after the desire word as what is desired: by God above sacrifice at Hos 6:6, and in a man at Pro 19:22.
    nodes here: #1386335 #1278399 #1386336 #1386337 #1278401; traces #25209 #25212
#25527 [layer-2/pairing/evidence, this run] At 2Ch 15:15 sworn stands five words before desire: the oath sworn with the whole heart stands beside the seeking with the whole desire.
    nodes here: #1207899 #1207888; traces #25217
#25537 [layer-2/pairing/evidence, this run] A word of refusing stands after desire with the one who desires as subject: the hands of the sluggard refuse labor at Pro 21:25, and the wicked who boasts of his desires renounces the Lord at Psa 10:3.
    nodes here: #1278508 #1248502 #1248503 #1278514 #1248508; traces #25210 #25211
#25541 [layer-2/pairing/evidence, this run] At 1Cor 7:37 keep stands eight words after desire as what the man determines with his will under control: to keep his betrothed.
    nodes here: #1482997 #1483005; traces #25216
#25547 [layer-2/pairing/evidence, this run] At Jude 7 punishment stands four words after desire, naming what Sodom and Gomorrah undergo for pursuing it.
    nodes here: #1512352 #1512356; traces #25210
#25562 [layer-2/pairing/evidence, this run] Seeking stands directly or two words before desire: Judah sought the Lord with their whole desire as the manner at 2Ch 15:15, and the isolated man seeks his own desire as the object at Pro 18:1.
    nodes here: #1207899 #1281289 #1207894 #1281288; traces #25210 #25217
#25564 [layer-2/pairing/evidence, this run] At 1Cor 7:37 under control stands directly after desire, stored on G1849 (authority): the man has authority over his own will.
    nodes here: #1482997 #1482998; traces #25216
#25568 [layer-2/pairing/evidence, this run] At Jude 7 serve stands directly after desire in the phrase serve as an example, a grammatical use with no sense of serving.
    nodes here: #1512352 #1512353; traces #25210
#25582 [layer-2/pairing/evidence, this run] At Pro 21:25 sluggard stands directly after desire as its owner.
    nodes here: #1278508 #1278509; traces #25211
#25612 [layer-2/pairing/evidence, this run] At Isa 26:8 wait stands three words before desire: the waiting for the Lord in the path of his judgments comes before the desire for his name.
    nodes here: #1304303 #1304295; traces #25217
#26361 [layer-1/group/evidence, this run] Desire as the thing prized in a person: in Pro 19:22 steadfast love is what is desired in a man, and the proverb sets a poor man beside a liar in comparison.
    nodes here: #1278399
#26364 [layer-1/enrichment/evidence, this run] H8378, head desire, bears the noun in Pro 19:22 as what is desired in a man; the head names desire and the thing prized is read from the verse.
    nodes here: #1278399; traces #26361
