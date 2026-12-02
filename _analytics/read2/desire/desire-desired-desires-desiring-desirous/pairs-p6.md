# read2 packet: desire / desire; desired; desires; desiring; desirous -- step 2.1 (what stands with the subgroup's words in each verse, read from the stored structure) -- part 6 of 8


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

AUTOMATIC SPLIT: the subgroup is over its caps (178 occurrences, 43 codes), so it is read in parts: one part holds whole meanings (the occurrences of a lettered code stay together) and a meaning too large for a part is cut in batches of verses. This part holds 74 of the 178 occurrences, on the codes G1014, G1937, G1938, G1939, G2107, G2309, G2532, H0183, H0185, H0413, H0834A, H1571, H2530A, H2654A, H2655, H2656, H2837, H3605, H3808, H3970, H4862, H5315J, H7522, H8378, H8669; other occurrences in these verses are not yours to read in this part.
SUBGROUP 'desire; desired; desires; desiring; desirous' -- definition so far: Setting one's wish on something: the act of wanting, the thing wanted, and the state of being full of wanting. [judged from the meaning of the surfaces in context, packet 65, run RUN-20261130_101032_186-COLLECTIONBUILD]
surfaces: desire; desired; desires; desires to; desiring; desirous; earnestly desire; heart’s desire; sinful desire; who desire
74 occurrences in 66 verses

CODES (lettered code | surfaces here | gloss (a label) | sense head):
- G1014 | desire, desired, desiring | to plan | to plan
- G1937 | desire, desires | to long for | to long for
- G1938 | desire | one who desires | one who desires
- G1939 | desire, desires, sinful desire | desire | desire
- G2107 | desire | goodwill | goodwill
- G2309 | desire, desired, desires, desires to, desiring | to will/desire | to will/desire
- G2532 | desiring | and | and
- H0183 | desire, desired, desires | to desire | to desire
- H0185 | desire | desire | desire
- H0413 | desire | to[wards] | to[wards]
- H0834A | desires | which | which
- H1571 | Desire | also | also
- H2530A | desire, desired | to desire | to desire
- H2654A | desire, desired | to delight in | to delight in
- H2655 | desires | delighting | delighting
- H2656 | desire, desired | pleasure | pleasure
- H2837 | desired | desire | desire
- H3605 | desired | all | all
- H3808 | desire | not | not
- H3970 | desires | desire | desire
- H4862 | desires | petition | petition
- H5315J | Desire | soul: person | soul: person
- H7522 | desire, desired | acceptance | acceptance
- H8378 | desire | desire | desire
- H8669 | desire | desire | desire

DIFFERING SURFACES: these codes carry different surfaces within the subgroup; the lexicon is given for them only. State why the surfaces differ.
- G1014 surfaces ['desire', 'desired', 'desiring']; meaning tree: to wish, will, desire; to choose, determine, plan / <b>to be willing, disposed,</b> <ref='Mrk.15.15'>Mk. 15:15</ref>; <ref='Act.25.20'>Acts 25:20;</ref> 28:18; <b>to intend,</b> <ref='Mat.1.19'>Mt. 1:19</ref>; <ref='Act.5.28'>Acts 5:28;</ref> 12:4; <ref='2Co.1.15'>2Cor. 1:15;</ref> <b>to desire,</b> <ref='1Ti.6.9'>1Tim. 6:9;</ref> <b>to choose, be pleased,</b> <ref='Jhn.18.39'>Jn. 18:39</ref>; <ref='Act.18.15'>Acts 18:15;</ref> <ref='Jas.3.4'>Jas. 3:4;</ref> <b>to will, decree, appoint,</b> <ref='Luk.22.42'>Lk. 22:42</ref>; <ref='Jas.1.18'>Jas. 1:18;</ref> <ref='1Co.12.11'>1Cor. 12:11;</ref> <ref='1Ti.2.8'>1Tim. 2:8;</ref> 5:14; <greek>ἐβουλόμην</greek>, <b>I could wish,</b> <ref='Act.25.22'>Acts 25:22</ref>
- G1937 surfaces ['desire', 'desires']; meaning tree: to long for, desire; covet, lust / with the <i>genitive</i> or <i>accusative</i>, <b>to set the heart upon; to desire, long for, have earnest desire,</b> <ref='Mat.13.17'>Mt. 13:17</ref>; <ref='Luk.15.16'>Lk. 15:16</ref>; <b>to lust after,</b> <ref='Mat.5.28'>Mt. 5:28</ref>; specifically <b>to covet,</b> <ref='Rom.13.9'>Rom. 13:9</ref>
- G1939 surfaces ['desire', 'desires', 'sinful desire']; meaning tree: desire, longing (in contexts where the desire is positive and proper); coveting, craving, lusting (in contexts where the desire is immoral and sinful) / <b>earnest desire,</b> <ref='Luk.22.15'>Lk. 22:15</ref>; <b>irregular</b> or <b>violent desire,</b> <ref='Mrk.4.19'>Mk. 4:19</ref>; specifically impure <b>desire, lust,</b> <ref='Rom.1.24'>Rom. 1:24;</ref> <i>metaphorically</i> <b>the object of desire, what enkindles desire,</b> <ref='1Jn.2.16, 17'>1Jn. 2:16, 17</ref>
- G2309 surfaces ['desire', 'desired', 'desires', 'desires to', 'desiring']; meaning tree: to will, decide, want to; wish, desire / <b>to exercise the will,</b> properly by an unimpassioned operation; <b>to be willing, wish</b> <ref='Mat.17.4'>Mt. 17:4</ref>; <b>to be inclined, disposed,</b> <ref='Rom.13.3'>Rom. 13:3;</ref> <b>to choose, decide</b> <ref='Luk.1.62'>Lk. 1:62</ref>; <b>to intend, design,</b> <ref='Luk.14.28'>Lk. 14:28</ref>; <b>to will,</b> <ref='Jhn.5.21; 21:22'>Jn. 5:21; 21:22</ref>; <greek>ἤθελον</greek>, <b>I could wish,</b> <ref='Gal.4.20'>Gal. 4:20</ref>
- H0183 surfaces ['desire', 'desired', 'desires']; meaning tree: desire, incline, covet, wait longingly, wish, sigh, want, be greedy, prefer / (Piel) to desire, crave (food and drink) / (Hithpael) to desire, long for, lust after (of bodily appetites)
- H2530A surfaces ['desire', 'desired']; meaning tree: v / to desire, covet, take pleasure in, delight in / (Qal) to desire / (Niphal) to be desirable / (Piel) to delight greatly, desire greatly
- H2654A surfaces ['desire', 'desired']; meaning tree: to delight in, take pleasure in, desire, be pleased with / (Qal) / of men / 1a1a) to take pleasure in, delight in / 1a1b) to delight, desire, be pleased to do / of God / 1a2a) to delight in, have pleasure in / 1a2b) to be pleased to do
- H2656 surfaces ['desire', 'desired']; meaning tree: delight, pleasure / delight / desire, longing / the good pleasure / that in which one takes delight
- H7522 surfaces ['desire', 'desired']; meaning tree: pleasure, delight, favour, goodwill, acceptance, will / goodwill, favour / acceptance / will, desire, pleasure, self-will

PAIRINGS (WordNet, subgroup surface with a partner surface of this collection; partner stands in these verses of the part):
- desire ~ want (synonym, weight 1); in: Gal 5:17
- desire ~ wanted (synonym, weight 1); in: none of this part
- desire ~ wants (synonym, weight 1); in: none of this part
- desired ~ wanted (synonym, weight 2); in: none of this part
- desired ~ craved (synonym, weight 1); in: none of this part
- desired ~ want (synonym, weight 1); in: Gal 5:17
- desired ~ wants (synonym, weight 1); in: none of this part
- desired ~ desirable (similar, weight 1); in: none of this part
- desires ~ want (synonym, weight 1); in: Gal 5:17
- desires ~ wanted (synonym, weight 1); in: none of this part
- desires ~ wants (synonym, weight 1); in: none of this part
- desiring ~ wants (synonym, weight 1); in: none of this part
- desiring ~ want (synonym, weight 1); in: Gal 5:17
- desiring ~ wanted (synonym, weight 1); in: none of this part

VERSES (* = occurrence of the subgroup; each word #id, position, surface | code morph):
## Psa 140:8 (Ps.140.8)
Grant not, O Lord, the desires of the wicked; do not further their evil plot, or they will be exalted! Selah
 #1260327 0 Grant | H5414G HVqj2ms
 #1260328 1 not | H0408 HTn NEGATOR
 #1260329 2 Lord | H3068G HNpt party=divine
*#1260330 3 desires | H3970 HNcmpc
 #1260331 4 wicked | H7563 HNcmsa
 #1260332 5 not | H0408 HTn NEGATOR unit "not" x2 head
 #1260333 5 his | H9023 HSp3ms unit "not" x2 suffix
 #1260334 6 further | H6329 HVhj2ms
 #1260335 7 evil plot | H2162 HNcmsc
 #1260336 8 exalted | H7311A HVqi3mp
 #1260337 9 Selah | H5542 HTj

## Pro 10:24 (Prov.10.24)
What the wicked dreads will come upon him, but the desire of the righteous will be granted.
 #1278650 0 wicked | H7563 HNcmsa
 #1278651 1 dreads | H4034 HNcfsc
 #1278652 2 come | H0935G HVqi3fs unit "come" x2 content_part
 #1278653 2 come | H1931 HPp3fs unit "come" x2 content_part
*#1278654 3 desire | H8378 HNcfsc unit "desire" x3 head
 #1278655 3 and | H9002 HC unit "desire" x3 prefix
 #1278656 3 him | H9033 HSp3ms unit "desire" x3 suffix
 #1278657 4 righteous | H6662 HAampa
 #1278658 5 granted | H5414G HVqi3ms

## Heb 13:18 (Heb.13.18)
Pray for us, for we are sure that we have a clear conscience, desiring to act honorably in all things.
 #1503557 0 Pray | G4336 V-PNM-2P
 #1503558 1 for | G4012 PREP
 #1503559 2 us | G2257 P-1GP
 #1503560 3 for | G1063 CONJ
 #1503561 4 sure | G3982 V-PPI-1P
 #1503562 5 that | G3754G CONJ
 #1503563 6 have | G2192 V-PAI-1P
 #1503564 7 clear | G2570G A-ASF
 #1503565 8 conscience | G4893 N-ASF
*#1503566 9 desiring | G2309 V-PAP-NPM
 #1503567 10 act | G0390 V-PPN
 #1503568 11 honorably | G2573 ADV
 #1503569 12 in | G1722 PREP
 #1503570 13 all | G3956 A-DPN

## Gen 4:7 (Gen.4.7)
If you do well, will you not be accepted? And if you do not do well, sin is crouching at the door. Its desire is for you, and you must rule over it.”
 #993052 0 If | H0518A HTc
 #993053 1 well | H3190 HVhi2ms
 #993054 2 accepted | H7613 HNcfsa
 #993055 3 if | H0518A HTc unit "if" x2 head
 #993056 3 and | H9002 HC unit "if" x2 prefix
 #993057 4 not | H3808 HTn NEGATOR unit "not" x2 head
 #993058 4 [¿] | H9008 HTi unit "not" x2 prefix
 #993059 5 well | H3190 HVhi2ms unit "well" x2 content_part
 #993060 5 well | H3808 HTn NEGATOR unit "well" x2 content_part
 #993061 6 sin | H2403B HNcfsa
 #993062 7 crouching | H7257 HVqrmsa
 #993063 8 door | H6607 HNcmsa unit "door" x2 head
 #993064 8 to/for | H9005 HRd unit "door" x2 prefix
*#993065 9 desire | H8669 HNcfsc unit "desire" x4 content_part
*#993066 9 desire | H0413 HRd unit "desire" x4 content_part
 #993067 9 you | H9031 HSp2ms unit "desire" x4 suffix
 #993068 9 and | H9002 HC unit "desire" x4 prefix
 #993069 10 you | H0859A HPp2ms
 #993070 11 rule | H4910 HVqi2ms unit "rule" x3 head
 #993071 11 his | H9023 HSp3ms unit "rule" x3 suffix
 #993072 11 and | H9002 HC unit "rule" x3 prefix
 #993073 12 in/on/with | H9003 HRd unit "it" x2 prefix
 #993074 12 him | H9033 HSp3ms unit "it" x2 suffix

## Psa 145:16 (Ps.145.16)
You open your hand; you satisfy the desire of every living thing.
 #1261567 0 open | H6605A HVqrmsa
 #1261568 1 hand | H3027G HNcbsc unit "hand" x2 content_part
 #1261569 1 hand | H0853 HTo unit "hand" x2 content_part
 #1261570 2 you | H9021 HSp2ms
 #1261571 3 satisfy | H7646 HVhrmsa
*#1261572 4 desire | H7522 HNcmsa
 #1261573 5 every | H3605 HNcmsa unit "every" x2 head
 #1261574 5 to/for | H9005 HR unit "every" x2 prefix
 #1261575 6 living thing | H2416A HAamsa

## Psa 10:17 (Ps.10.17)
O Lord, you hear the desire of the afflicted; you will strengthen their heart; you will incline your ear
 #1261608 0 Lord | H3068G HNpt party=divine
 #1261609 1 hear | H8085G HVqp2ms
*#1261610 2 desire | H8378 HNcfsc
 #1261611 3 afflicted | H6035 HAampa
 #1261612 4 strengthen | H3559H HVhi2ms
 #1261613 5 heart | H3820A HNcmsc
 #1261614 6 incline | H7181 HVhi3fs unit "incline" x2 head
 #1261615 6 their | H9028 HSp3mp unit "incline" x2 suffix
 #1261616 7 your | H9021 HSp2ms
 #1261617 8 ear | H0241G HNcfsc

## Psa 145:19 (Ps.145.19)
He fulfills the desire of those who fear him; he also hears their cry and saves them.
 #1262105 0 He | H9023 HSp3ms
 #1262106 1 fulfills | H6213A HVqi3ms
*#1262107 2 desire | H7522 HNcmsc
 #1262108 3 fear | H3373 HAampc
 #1262109 4 he | H9028 HSp3mp
 #1262110 5 hears | H8085G HVqi3ms
 #1262111 6 cry | H7775 HNcfsc unit "cry" x3 content_part
 #1262112 6 cry | H0853 HTo unit "cry" x3 content_part
 #1262113 6 and | H9002 HC unit "cry" x3 prefix
 #1262114 7 saves | H3467 HVhu3ms
 #1262115 8 them | H9038 HSp3mp

## Eph 4:22 (Eph.4.22)
to put off your old self, which belongs to your former manner of life and is corrupt through deceitful desires,
 #1492988 0 put off | G0659 V-2AMN
 #1492989 1 your | G5209 P-2AP
 #1492990 2 old | G3820 A-ASM
 #1492991 3 self | G0444 N-ASM party=human
 #1492992 4 belongs | G2596 PREP
 #1492993 5 former | G4387 A-ASF-C
 #1492994 6 life | G0391 N-ASF
 #1492995 7 and | G3588
 #1492996 8 corrupt | G5351 V-PPP-ASM
 #1492997 9 through | G2596 PREP
 #1492998 10 deceitful | G0539 N-GSF
*#1492999 11 desires | G1939 N-APF

## 2Pe 1:4 (2Pet.1.4)
by which he has granted to us his precious and very great promises, so that through them you may become partakers of the divine nature, having escaped from the corruption that is in the world because of sinful desire.
 #1509539 0 which | G1223 PREP unit "which" x2 content_part
 #1509540 0 which | G3739 R-GPN unit "which" x2 content_part
 #1509541 1 granted | G1433 V-RMI-3S
 #1509542 2 us | G2254 P-1DP
 #1509543 3 precious | G5093 A-NPN
 #1509544 4 and | G2532 CONJ
 #1509545 5 very great | G3173 A-NPN-S
 #1509546 6 promises | G1862 N-APN
 #1509547 7 that | G2443 CONJ
 #1509548 8 through | G1223 PREP
 #1509549 9 them | G3778 D-GPN
 #1509550 10 become | G1096 V-2ADS-2P
 #1509551 11 partakers | G2844 N-NPM
 #1509552 12 divine | G2304 A-GSF
 #1509553 13 nature | G5449 N-GSF
 #1509554 14 escaped | G0668 V-2AAP-NPM
 #1509555 15 corruption | G5356 N-GSF
 #1509556 16 in | G1722 PREP
 #1509557 17 world | G2889 N-DSM
 #1509558 18 because | G1722 PREP
*#1509559 19 sinful desire | G1939 N-DSF

## Heb 6:17 (Heb.6.17)
So when God desired to show more convincingly to the heirs of the promise the unchangeable character of his purpose, he guaranteed it with an oath,
 #1503821 0 when | G1722 PREP unit "when" x2 content_part
 #1503822 0 when | G3739 R-DSN unit "when" x2 content_part
 #1503823 1 God | G2316 N-NSM-T party=divine
*#1503824 2 desired | G1014 V-PNP-NSM
 #1503825 3 show | G1925 V-AAN
 #1503826 4 more convincingly | G4053 ADV-C
 #1503827 5 heirs | G2818 N-DPM
 #1503828 6 promise | G1860 N-GSF
 #1503829 7 unchangeable | G0276 A-ASN
 #1503830 8 his | G0846 P-GSM
 #1503831 9 purpose | G1012 N-GSF
 #1503832 10 guaranteed | G3315 V-AAI-3S
 #1503833 11 oath | G3727 N-DSM

## 1Cor 10:6 (1Cor.10.6)
Now these things took place as examples for us, that we might not desire evil as they did.
 #1483250 0 Now | G1161 CONJ
 #1483251 1 things | G3778 D-NPN
 #1483252 2 place | G1096 V-2AOI-3P
 #1483253 3 examples | G5179 N-NPM
 #1483254 4 us | G2257 P-1GP
 #1483255 5 that | G1519 PREP
 #1483256 6 we | G2248 P-1AP
 #1483257 7 might | G1511 V-PAN
 #1483258 8 not | G3361 PRT-N NEGATOR
*#1483259 9 desire | G1938 N-APM
 #1483260 10 evil | G2556G A-GPN
 #1483261 11 as | G2531 CONJ
 #1483262 12 they | G2548 CONJ
 #1483263 13 did | G1937 V-AAI-3P

## Gal 5:17 (Gal.5.17)
For the desires of the flesh are against the Spirit, and the desires of the Spirit are against the flesh, for these are opposed to each other, to keep you from doing the things you want to do.
 #1491022 0 For | G1063 CONJ
*#1491023 1 desires | G1937 V-PAI-3S
 #1491024 2 flesh | G4561 N-NSF
 #1491025 3 against | G2596 PREP
 #1491026 4 Spirit | G4151G N-GSN
 #1491027 5 and | G1161 CONJ
 #1491028 6 Spirit | G4151G N-NSN
 #1491029 7 against | G2596 PREP
 #1491030 8 flesh | G4561 N-GSF
 #1491031 9 for | G1161 CONJ
 #1491032 10 these | G3778 D-NPN
 #1491033 11 opposed | G0480 V-PNI-3S
 #1491034 12 each other | G0240 C-DPN
 #1491035 13 to | G2443 CONJ
 #1491036 14 doing | G4160G V-PAS-2P
 #1491037 15 things | G3778 D-APN unit "things" x2 content_part
 #1491038 15 things | G1437 COND unit "things" x2 content_part
 #1491039 16 want | G2309 V-PAS-2P

## 1Ti 3:1 (1Tim.3.1)
The saying is trustworthy: If anyone aspires to the office of overseer, he desires a noble task.
 #1499193 0 saying | G3056 N-NSM
 #1499194 1 trustworthy | G4103 A-NSM
 #1499195 2 If anyone | G1487G COND unit "If anyone" x2 content_part
 #1499196 2 If anyone | G5100 X-NSM unit "If anyone" x2 content_part
 #1499197 3 aspires | G3713 V-PMI-3S
 #1499198 4 overseer | G1984 N-GSF
*#1499199 5 desires | G1937 V-PAI-3S
 #1499200 6 noble | G2570G A-GSN
 #1499201 7 task | G2041 N-GSN

## Heb 6:11 (Heb.6.11)
And we desire each one of you to show the same earnestness to have the full assurance of hope until the end,
 #1503925 0 And | G1161 CONJ
*#1503926 1 desire | G1937 V-PAI-1P
 #1503927 2 each one | G1538 A-ASM
 #1503928 3 you | G5216 P-2GP
 #1503929 4 show | G1731 V-PMN
 #1503930 5 same | G0846 P-ASF
 #1503931 6 earnestness | G4710 N-ASF
 #1503932 7 to | G4314 PREP
 #1503933 8 full assurance | G4136 N-ASF
 #1503934 9 hope | G1680 N-GSF
 #1503935 10 until | G0891 PREP
 #1503936 11 end | G5056 N-GSN

## Jam 4:2 (Jas.4.2)
You desire and do not have, so you murder. You covet and cannot obtain, so you fight and quarrel. You do not have, because you do not ask.
*#1506775 0 desire | G1937 V-PAI-2P
 #1506776 1 and | G2532 CONJ
 #1506777 2 not | G3756 PRT-N NEGATOR
 #1506778 3 have | G2192 V-PAI-2P
 #1506779 4 murder | G5407 V-PAI-2P
 #1506780 5 covet | G2206 V-PAI-2P
 #1506781 6 and | G2532 CONJ
 #1506782 7 cannot | G3756 PRT-N NEGATOR unit "cannot" x2 content_part
 #1506783 7 cannot | G1410 V-PNI-2P unit "cannot" x2 content_part
 #1506784 8 obtain | G2013 V-2AAN
 #1506785 9 fight | G3164 V-PNI-2P
 #1506786 10 and | G2532 CONJ
 #1506787 11 quarrel | G4170 V-PAI-2P
 #1506788 12 not | G3756 PRT-N NEGATOR
 #1506789 13 have | G2192 V-PAI-2P
 #1506790 14 because | G1223 PREP
 #1506791 15 you | G5209 P-2AP
 #1506792 16 not | G3361 PRT-N NEGATOR
 #1506793 17 ask | G0154 V-PMN

## Joh 8:44 (John.8.44)
You are of your father the devil, and your will is to do your father’s desires. He was a murderer from the beginning, and does not stand in the truth, because there is no truth in him. When he lies, he speaks out of his own character, for he is a liar and the father of lies.
 #1454276 0 You | G5210 P-2NP
 #1454277 1 are | G1510 V-PAI-2P
 #1454278 2 of | G1537 PREP
 #1454279 3 father | G3962 N-GSM
 #1454280 4 devil | G1228G A-GSM
 #1454281 5 and | G2532 CONJ
 #1454282 6 your | G5216 P-2GP
 #1454283 7 will | G2309 V-PAI-2P
 #1454284 8 do | G4160G V-PAN
 #1454285 9 father’s | G3962 N-GSM
*#1454286 10 desires | G1939 N-APF
 #1454287 11 He | G1565 D-NSM
 #1454288 12 was | G1510 V-IAI-3S
 #1454289 13 murderer | G0443 N-NSM
 #1454290 14 from | G0575 PREP
 #1454291 15 beginning | G0746 N-GSF
 #1454292 16 and | G2532 CONJ
 #1454293 17 not | G3756 PRT-N NEGATOR
 #1454294 18 stand | G2476 V-RAI-3S
 #1454295 19 in | G1722 PREP
 #1454296 20 truth | G0225 N-DSF
 #1454297 21 because | G3754H CONJ
 #1454298 22 is | G1510 V-PAI-3S
 #1454299 23 no | G3756 PRT-N NEGATOR
 #1454300 24 truth | G0225 N-NSF
 #1454301 25 in | G1722 PREP
 #1454302 26 him | G0846 P-DSM
 #1454303 27 When | G3752 CONJ
 #1454304 28 lies | G2980 V-PAS-3S unit "lies" x2 content_part
 #1454305 28 lies | G5579 N-ASN unit "lies" x2 content_part
 #1454306 29 speaks | G2980 V-PAI-3S
 #1454307 30 out | G1537 PREP
 #1454308 31 own | G2398 A-GPN
 #1454309 32 for | G3754H CONJ
 #1454310 33 is | G1510 V-PAI-3S
 #1454311 34 liar | G5583 N-NSM
 #1454312 35 and | G2532 CONJ
 #1454313 36 father | G3962 N-NSM
 #1454314 37 lies | G0846 P-GSN

## Col 3:5 (Col.3.5)
Put to death therefore what is earthly in you: sexual immorality, impurity, passion, evil desire, and covetousness, which is idolatry.
 #1495862 0 death | G3499 V-AAM-2P
 #1495863 1 therefore | G3767 CONJ
 #1495864 2 what | G3196 N-APN unit "what" x2 content_part
 #1495865 2 what | G3588 n/a unit "what" x2 content_part
 #1495866 3 earthly | G1093G N-GSF
 #1495867 4 immorality | G4202 N-ASF
 #1495868 5 impurity | G0167 N-ASF
 #1495869 6 passion | G3806 N-ASN
 #1495870 7 evil | G2556G A-ASF
*#1495871 8 desire | G1939 N-ASF
 #1495872 9 and | G2532 CONJ
 #1495873 10 covetousness | G4124 N-ASF
 #1495874 11 which | G3748 R-NSF
 #1495875 12 is | G1510 V-PAI-3S
 #1495876 13 idolatry | G1495 N-NSF

## 1Th 2:17 (1Thess.2.17)
But since we were torn away from you, brothers, for a short time, in person not in heart, we endeavored the more eagerly and with great desire to see you face to face,
 #1497247 0 But | G1161 CONJ
 #1497248 1 we | G2249 P-1NP
 #1497249 2 torn away | G0642 V-APP-NPM
 #1497250 3 from | G0575 PREP
 #1497251 4 you | G5216 P-2GP
 #1497252 5 brothers | G0080 N-VPM party=human
 #1497253 6 for | G4314 PREP
 #1497254 7 short | G5610 N-GSF
 #1497255 8 time | G2540 N-ASM
 #1497256 9 person | G4383 N-DSN
 #1497257 10 not | G3756 PRT-N NEGATOR
 #1497258 11 heart | G2588 N-DSF
 #1497259 12 endeavored | G4704 V-AAI-1P
 #1497260 13 more eagerly | G4056 ADV-C
 #1497261 14 with | G1722 PREP
 #1497262 15 great | G4183 A-DSF
*#1497263 16 desire | G1939 N-DSF
 #1497264 17 see | G1492H V-2AAN
 #1497265 18 you | G5216 P-2GP
 #1497266 19 face | G4383 N-ASN

## 1Ti 6:9 (1Tim.6.9)
But those who desire to be rich fall into temptation, into a snare, into many senseless and harmful desires that plunge people into ruin and destruction.
 #1499202 0 But | G1161 CONJ
*#1499203 1 desire | G1014 V-PNP-NPM
 #1499204 2 rich | G4147 V-PAN
 #1499205 3 fall | G1706 V-PAI-3P
 #1499206 4 into | G1519 PREP
 #1499207 5 temptation | G3986G N-ASM
 #1499208 6 into | G2532 CONJ
 #1499209 7 snare | G3803 N-ASF
 #1499210 8 into | G2532 CONJ
 #1499211 9 many | G4183 A-APF
 #1499212 10 senseless | G0453 A-APF
 #1499213 11 and | G2532 CONJ
 #1499214 12 harmful | G0983 A-APF
*#1499215 13 desires | G1939 N-APF
 #1499216 14 that | G3748 R-NPF
 #1499217 15 plunge | G1036 V-PAI-3P
 #1499218 16 people | G0444 N-APM party=human
 #1499219 17 into | G1519 PREP
 #1499220 18 ruin | G3639 N-ASM
 #1499221 19 and | G2532 CONJ
 #1499222 20 destruction | G0684 N-ASF

## Jam 1:15 (Jas.1.15)
Then desire when it has conceived gives birth to sin, and sin when it is fully grown brings forth death.
 #1506794 0 Then | G1534 ADV
*#1506795 1 desire | G1939 N-NSF
 #1506796 2 conceived | G4815 V-2AAP-NSF
 #1506797 3 gives birth | G5088 V-PAI-3S
 #1506798 4 sin | G0266 N-ASF
 #1506799 5 and | G1161 CONJ
 #1506800 6 sin | G0266 N-NSF
 #1506801 7 fully grown | G0658 V-APP-NSF
 #1506802 8 brings forth | G0616 V-PAI-3S
 #1506803 9 death | G2288 N-ASM

## 2Pe 3:3 (2Pet.3.3)
knowing this first of all, that scoffers will come in the last days with scoffing, following their own sinful desires.
 #1509560 0 knowing | G1097 V-PAP-NPM
 #1509561 1 this | G3778 D-ASN
 #1509562 2 first | G4413G A-ASN
 #1509563 3 that | G3754G CONJ
 #1509564 4 scoffers | G1703 N-NPM
 #1509565 5 come | G2064 V-FDI-3P unit "come" x2 content_part
 #1509566 5 come | G4198 V-PNP-NPM unit "come" x2 content_part
 #1509567 6 in | G1909 PREP
 #1509568 7 last | G2078 A-GPF
 #1509569 8 days | G2250 N-GPF
 #1509570 9 following | G2596 PREP
 #1509571 10 their | G0846 P-GPM
 #1509572 11 own | G2398 A-APF
*#1509573 12 desires | G1939 N-APF

## 1Jo 2:17 (1John.2.17)
And the world is passing away along with its desires, but whoever does the will of God abides forever.
 #1510694 0 And | G2532 CONJ
 #1510695 1 world | G2889 N-NSM
 #1510696 2 passing away | G3855 V-PPI-3S
 #1510697 3 along | G2532 CONJ
 #1510698 4 its | G0846 P-GSM
*#1510699 5 desires | G1939 N-NSF
 #1510700 6 but | G1161 CONJ
 #1510701 7 does | G4160G V-PAP-NSM
 #1510702 8 will | G2307 N-ASN
 #1510703 9 God | G2316 N-GSM-T party=divine
 #1510704 10 abides | G3306 V-PAI-3S
 #1510705 11 forever | G1519 PREP unit "forever" x2 content_part
 #1510706 11 forever | G0165H N-ASM unit "forever" x2 content_part

## 1Ki 11:37 (1Kgs.11.37)
And I will take you, and you shall reign over all that your soul desires, and you shall be king over Israel.
 #1163391 0 take | H3947G HVqi1cs unit "take" x4 content_part
 #1163392 0 take | H0853 HTo unit "take" x4 content_part
 #1163393 0 you | H9031 HSp2ms unit "take" x4 suffix
 #1163394 0 and | H9002 HC unit "take" x4 prefix
 #1163395 1 reign | H4427A HVqq2ms
 #1163396 2 all | H3605 HNcmsa unit "all" x2 head
 #1163397 2 in/on/with | H9003 HR unit "all" x2 prefix
 #1163398 3 soul | H5315G HNcfsc
*#1163399 4 desires | H0183 HVpi3fs unit "desires" x2 content_part
*#1163400 4 desires | H0834A HTr unit "desires" x2 content_part
 #1163401 5 be | H1961 HVqq2ms
 #1163402 6 king | H4428G HNcmsa unit "king" x2 head
 #1163403 6 your | H9021 HSp2ms unit "king" x2 suffix
 #1163404 7 over | H5921A HR
 #1163405 8 Israel | H3478 HNpl

## Job 23:13 (Job.23.13)
But he is unchangeable, and who can turn him back? What he desires, that he does.
 #1240736 0 he | H1931 HPp3ms
 #1240737 1 unchangeable | H0259 HAcfsa unit "unchangeable" x3 head
 #1240738 1 in/on/with | H9003 HR unit "unchangeable" x3 prefix
 #1240739 1 and | H9002 HC unit "unchangeable" x3 prefix
 #1240740 2 who | H4310 HPi unit "who" x2 head
 #1240741 2 and | H9002 HC unit "who" x2 prefix
 #1240742 3 turn | H7725I HVhi3ms
 #1240743 4 he | H5315I HNcfsc unit "he" x3 head
 #1240744 4 and | H9002 HC unit "he" x3 prefix
 #1240745 4 him | H9033 HSp3ms unit "he" x3 suffix
*#1240746 5 desires | H0183 HVpp3fs unit "desires" x2 head
 #1240747 5 his | H9023 HSp3ms unit "desires" x2 suffix
 #1240748 6 does | H6213A HVqw3ms

## Psa 45:11 (Ps.45.11)
and the king will desire your beauty. Since he is your lord, bow to him.
 #1263480 0 king | H4428G HNcmsa unit "king" x2 head
 #1263481 0 [the] | H9009 HTd unit "king" x2 prefix
*#1263482 1 desire | H0183 HVtj3ms
 #1263483 2 beauty | H3308 HNcmsc
 #1263484 3 Since | H3588A HTc unit "Since" x2 head
 #1263485 3 your | H9022 HSp2fs unit "Since" x2 suffix
 #1263486 4 he | H1931 HPp3ms
 #1263487 5 lord | H0113 HNcmpc
 #1263488 6 bow | H7812 HVvv2fs unit "bow" x2 head
 #1263489 6 your | H9022 HSp2fs unit "bow" x2 suffix
 #1263490 7 to/for | H9005 HR unit "him" x2 prefix
 #1263491 7 him | H9033 HSp3ms unit "him" x2 suffix

## Psa 132:13 (Ps.132.13)
For the Lord has chosen Zion; he has desired it for his dwelling place:
 #1263500 0 Lord | H3068G HNpt party=divine
 #1263501 1 chosen | H0977 HVqp3ms unit "chosen" x2 content_part
 #1263502 1 chosen | H3588A HTc unit "chosen" x2 content_part
 #1263503 2 Zion | H6726 HNpl unit "Zion" x2 head
 #1263504 2 in/on/with | H9003 HR unit "Zion" x2 prefix
*#1263505 3 desired | H0183 HVpp3ms
 #1263506 4 to/for | H9005 HR unit "his" x2 prefix
 #1263507 4 him | H9033 HSp3ms unit "his" x2 suffix
 #1263508 5 dwelling place | H4186 HNcmsa unit "dwelling place" x3 head
 #1263509 5 to/for | H9005 HR unit "dwelling place" x3 prefix
 #1263510 5 her | H9034 HSp3fs unit "dwelling place" x3 suffix

## Psa 132:14 (Ps.132.14)
“ This is my resting place forever; here I will dwell, for I have desired it.
 #1263511 0 This | H2063 HTm
 #1263512 1 resting place | H4496H HNcfsc
 #1263513 2 forever | H5703 HNcmpc unit "forever" x2 head
 #1263514 2 my | H9020 HSp1bs unit "forever" x2 suffix
 #1263515 3 here | H6311 HD unit "here" x2 content_part
 #1263516 3 here | H5703 HNcmsa unit "here" x2 content_part
 #1263517 4 dwell | H3427 HVqi1cs
*#1263518 5 desired | H0183 HVpp1cs unit "desired" x2 content_part
 #1263519 5 for | H3588A HTc unit "desired" x2 content_part
 #1263520 6 it | H9034 HSp3fs

## Pro 23:3 (Prov.23.3)
Do not desire his delicacies, for they are deceptive food.
 #1280138 0 not | H0408 HTn NEGATOR
*#1280139 1 desire | H0183 HVpj2mp
 #1280140 2 delicacies | H4303 HNcfpc unit "delicacies" x2 head
 #1280141 2 to/for | H9005 HR unit "delicacies" x2 prefix
 #1280142 3 deceptive | H3577 HNcmpa
 #1280143 4 food | H3899G HNcmsc unit "food" x4 content_part
 #1280144 4 his | H9023 HSp3ms unit "food" x4 suffix
 #1280145 4 food | H1931 HPp3ms unit "food" x4 content_part
 #1280146 4 and | H9002 HC unit "food" x4 prefix

## Pro 23:6 (Prov.23.6)
Do not eat the bread of a man who is stingy; do not desire his delicacies,
 #1280147 0 not | H0408 HTn NEGATOR
 #1280148 1 eat | H3898B HVqj2ms
 #1280149 2 bread | H3899H HNcmsc unit "bread" x2 content_part
 #1280150 2 bread | H0853 HTo unit "bread" x2 content_part
 #1280151 3 stingy | H7451H HAamsc unit "stingy" x2 content_part
 #1280152 3 stingy | H5869I HNcfsa unit "stingy" x2 content_part
 #1280153 4 not | H0408 HTn NEGATOR unit "not" x2 head
 #1280154 4 and | H9002 HC unit "not" x2 prefix
*#1280155 5 desire | H0183 HVtj2ms
 #1280156 6 his | H9023 HSp3ms
 #1280157 7 delicacies | H4303 HNcfpc unit "delicacies" x2 head
 #1280158 7 to/for | H9005 HR unit "delicacies" x2 prefix

## Pro 24:1 (Prov.24.1)
Be not envious of evil men, nor desire to be with them,
 #1280159 0 not | H0408 HTn NEGATOR
 #1280160 1 envious | H7065 HVpj2ms
 #1280161 2 evil | H7451I HNcfsa
 #1280162 3 men | H0582 HNcmpc party=human unit "men" x2 head
 #1280163 3 in/on/with | H9003 HR unit "men" x2 prefix
 #1280164 4 nor | H0408 HTn NEGATOR unit "nor" x2 head
 #1280165 4 and | H9002 HC unit "nor" x2 prefix
*#1280166 5 desire | H0183 HVtj2ms
 #1280167 6 be | H1961 HVqcc unit "be" x2 head
 #1280168 6 to/for | H9005 HR unit "be" x2 prefix
 #1280169 7 with | H0854 HR
 #1280170 8 them | H9038 HSp3mp

EXISTING OBSERVATIONS (nature evidence or unmarked) on this part's occurrences:
#375 [verse-reading/tightly-related/evidence, this run] In Heb 6:11 hope (G1680) is the end toward which the earnestness (G4710) is directed, the earnestness the writer desires (G1937) the readers to show; the desire belongs to the writer, and the earnestness and hope to the readers.
    nodes here: #1503931 #1503926 #1503929 #1503934 #1503929 #1503929; traces #370
#9918 [verse-reading/not-related-to-meaningful-word/evidence, this run] In Heb 6:11 the writer states his desire that each reader show the same earnestness until the end; the desire is put to the readers as an exhortation.
    nodes here: #1503926
#12583 [prior-capture/party/evidence, this run] What God does toward those who fear him, by verse: steadfast love (Psa 103:11, 17); compassion as a father (Psa 103:13); his friendship (Psa 25:14); instruction (Psa 25:12); his eye on them (Psa 33:18); his angel encamping around them (Psa 34:7); no lack (Psa 34:9); food (Psa 111:5); fulfilling their desire and hearing their cry (Psa 145:19); taking pleasure in them (Psa 147:11); goodness stored up (Psa 31:19); salvation near (Psa 85:9); a banner (Psa 60:4); a heritage (Psa 61:5); a book of remembrance (Mal 3:16); the sun of righteousness rising (Mal 4:2).
    nodes here: #1262107 #1262108 #1262110 #1262111; 25 elsewhere
#13162 [prior-capture/link/evidence, this run] Anger and Desire, jealousy, envy (M18): Jealousy named with God's anger; "jealousy makes a man furious"; "the anger and envy that you showed because of your hatred"; "You covet and cannot obtain, so you fight and quarrel".
    nodes here: #1506775 #1506780; 6 elsewhere
#14798 [prior-capture/statement/evidence, this run] What it does: "Let no one deceive you with empty words, for because of these things the wrath of God comes upon the sons of disobedience. Therefore do not become partners with them" (Eph 5:6–7); "Put to death therefore what is earthly in you: sexual immorality, impurity, passion, evil desire, and covetousness, which is idolatry. On account of these the wrath of God is coming. In these you too once walked … But now you must put them all away: anger, wrath, malice, slander, and obscene talk" (Col 3:5–8).
    nodes here: #1495862 #1495867 #1495868 #1495870 #1495871 #1495873 #1495876 #1495876 #1495876 #1495876 #1495876 #1495876; 9 elsewhere
#16713 [prior-capture/statement/evidence, this run] The afflicted heart strengthened: "O Lord, you hear the desire of the afflicted; you will strengthen their heart" (Psa 10:17).
    nodes here: #1261609 #1261610 #1261611 #1261613
#16950 [prior-capture/statement/evidence, this run] Flesh and Spirit as enemies: "the desires of the flesh are against the Spirit … opposed to each other" (Gal 5:17) [D3]; "the mind that is set on the flesh is hostile to God" (Rom 8:7); "he … has broken down in his flesh the dividing wall of hostility" (Eph 2:14) — flesh as the site of both enmity and its abolition.
    nodes here: #1491023 #1491024 #1491026 #1491033 #1491024 #1491026; 6 elsewhere
#17001 [prior-capture/statement/evidence, this run] Soul-desire as rule and scope: "reign over all that your soul desires" (1Ki 11:37; 2Sa 3:21 "all that your heart [*nephesh*] desires"); "according to all your heart's [*nephesh*] desire" (1Sa 23:20).
    nodes here: #1163395 #1163398 #1163399 #1141081 #1141084 #1141085 #1131776 #1163398
#17010 [prior-capture/statement/evidence, this run] Heart present, body absent: "torn away from you … in person not in heart, we endeavored … with great desire to see you" (1Th 2:17).
    nodes here: #1497249 #1497258 #1497259 #1497263 #1497249 #1497249 #1497259
#17013 [prior-capture/statement/evidence, this run] Conscience as disposed: "you are disposed [*willing*] to go … without raising any question on the ground of conscience" (1Co 10:27); "a clear conscience, desiring to act honorably" (Heb 13:18).
    nodes here: #1503564 #1503565 #1503566; 2 elsewhere
#17046 [prior-capture/statement/evidence, this run] God desires and does: "What he [*his nephesh*] desires, that he does" (Job 23:13).
    nodes here: #1240743 #1240746
#17418 [prior-capture/statement/evidence, this run] Deceives: *"your old self … corrupt through deceitful desires"* (Eph 4:22)
    nodes here: #1492996 #1492998 #1492999
#17421 [prior-capture/statement/evidence, this run] Crouches: *"sin is crouching at the door. Its desire is for you, and you must rule over it"* (Gen 4:7)
    nodes here: #993061 #993065 #993070
#17422 [prior-capture/statement/evidence, this run] Is inherited: *"your will is to do your father's desires"* (Joh 8:44)
    nodes here: #1454283 #1454286
#17426 [prior-capture/statement/evidence, this run] A share in his nature. *"partakers of the divine nature, having escaped from the corruption that is in the world because of sinful desire"* (2Pe 1:4).
    nodes here: #1509551 #1509555 #1509559 #1509551
#17437 [prior-capture/statement/evidence, this run] In Song 2:3 the bride sits with great delight in the shade of the beloved and finds his fruit sweet to her taste, in Song 5:16 she calls him desirable and names him beloved and friend, and in Psa 45:10-11 the desire of the king for the beauty of the bride follows the call to forget her people and her father house. In these verses the one desired is pictured through shade and taste, and the desire of the king comes after a house is left.
    nodes here: #1263480 #1263482; 2 elsewhere
#17451 [prior-capture/statement/evidence, this run] Desire set against its counterparts in Proverbs: the dread of the wicked against the granted desire of the righteous (Pro 10:24); the man who isolates himself seeks his own desire against sound judgment (Pro 18:1); the desiring that fills the day against the righteous who gives without holding back (Pro 21:26); and scoffers delighting in their scoffing (Pro 1:22).
    nodes here: #1278650 #1278651 #1278654 #1278657 #1281288 #1281289 #1281294; 3 elsewhere
#17458 [prior-capture/statement/evidence, this run] At a ruler's table, and a stingy man's.; *"put a knife to your throat if you are given to appetite. Do not desire his delicacies, for they are deceptive food"* (Pro 23:2–3).; *"When your eyes light on it, it is gone, for suddenly it sprouts wings"* (23:5).; *"do not desire his delicacies, for he is like one who is inwardly calculating. 'Eat and drink!' he says to you, but his heart is not with you"* (23:6–7).; The pictures are a knife at the throat, riches with wings, and a host whose heart is elsewhere. The desire for the food is warned against because of what the food hides.
    nodes here: #1280139 #1280142 #1280155; 2 elsewhere
#17469 [prior-capture/statement/evidence, this run] A place desired. *"For the Lord has chosen Zion; he has desired it for his dwelling place: 'This is my resting place forever; here I will dwell, for I have desired it'"* (Psa 132:13–14). The mountains are pictured as envious: *"Why do you look with hatred, O many-peaked mountain, at the mount that God desired for his abode?"* (Psa 68:16).
    nodes here: #1263501 #1263505 #1263512 #1263513 #1263516 #1263518 #1263564 #1263571 #1263578 #1263513 #1263516 #1263578
#17480 [prior-capture/statement/evidence, this run] Across Rom 15:20, 1Th 4:11 and 1Ti 3:1 the aspiring the verses name is set on aims that run against what a love of honour would seek: in Rom 15:20 preaching where Christ has not yet been named, in 1Th 4:11 a quiet life given to one's own affairs and the work of one's hands, in 1Ti 3:1 the task of overseer, which the verse calls noble. I read these aims as unexpected for ambition.
    nodes here: #1499197 #1499199 #1499200 #1499197; 4 elsewhere
#17533 [prior-capture/statement/evidence, this run] Passage: *"your passions are at war within you … You desire and do not have, so you murder. You covet and cannot obtain, so you fight and quarrel. You do not have, because you do not ask"* (4:1–2). Then 4:4: *"friendship with the world is enmity with God."*
    nodes here: #1506775 #1506780 #1506793
#17691 [prior-capture/statement/evidence, this run] In 1Th 2:17-18 the eager effort to come back to the Thessalonians is said to have been blocked again and again, and the one who blocked it is named as Satan.
    nodes here: #1497259 #1497263
#18267 [prior-capture/statement/evidence, this run] "Die" and "death" (H4191, H4194, G0599, G2288) move between: the body's end ("and he died", Gen 5); a sentence passed by people ("shall surely be put to death", Lev 20); a judgement from God (Gen 38:7; 2Sa 6:7); the end of a way taken ("its end is the way to death", Pro 14:12); something that happens inside a living person ("sin came alive and I died", Rom 7:9; "abides in death", 1Jo 3:14; Nabal's heart, 1Sa 25:37); a power that reigns, holds and is destroyed (Rom 5:14; Act 2:24; 1Cor 15:26); a death undergone on purpose ("died to sin", Rom 6:2; "I died to the law", Gal 2:19); a death that belongs to the Lord ("if we die, we die to the Lord", Rom 14:8); What differs is what produces the death and who acts in it. The verses name sin (Rom 5:12; Jam 1:15), vexation and jealousy (Job 5:2), the sluggard's desire (Pro 21:25), God (Deu 32:39) and Christ, who "tastes death for everyone" (Heb 2:9). The word stays the same. *(R: the grouping is mine; each verse names its own cause.)*
    nodes here: #1506795 #1506798 #1506803 #1278508 #1278509; 21 elsewhere
#18993 [prior-capture/statement/evidence, this run] The person rules. *"he who rules his spirit"* (Pro 16:32); *"you must rule over it"* (Gen 4:7); *"having his desire under control"* (1Cor 7:37); *"I will not be dominated by anything"* (1Cor 6:12).
    nodes here: #993065 #993070 #1482997 #1482998; 3 elsewhere
#19479 [prior-capture/statement/evidence, this run] Ground (19): Love: Deu 4:37, Deu 10:15; Psa 47:4, Psa 78:68; Col 3:12, 1Th 1:4, 2Th 2:13 (*"beloved"*); *"Set his love / heart"* (H2836A): Deu 7:7, Deu 10:15; Desire: Psa 132:13, *"he has desired it for his dwelling place"*; Took pleasure: 1Ch 28:4; Compassion: Isa 14:1; Faithful: Isa 49:7; Soul well pleased: Mat 12:18; Knows the hearts: Act 1:24; Purpose: Rom 9:11; Grace: Rom 11:5; Jesus' knowing: Joh 13:18, *"I know whom I have chosen"*
    nodes here: #1263505; 14 elsewhere
#20126 [prior-capture/statement/evidence, this run] God's will (route A, for 13.1): *"Of his own will he brought us forth"* (Jam 1:18); *"not wishing that any should perish"* (2Pe 3:9); *"when God desired to show more convincingly … the unchangeable character of his purpose"* (Heb 6:17), where will and purpose stand in one sentence; *"who can resist his will?"* (Rom 9:19); the Spirit *"apportions to each one individually as he wills"* (1Co 12:11)
    nodes here: #1503824 #1503831
#20187 [prior-capture/statement/evidence, this run] Toward riches: *"those who desire to be rich fall into temptation, into a snare, into many senseless and harmful desires that plunge people into ruin"* (1Ti 6:9). Beside it: *"godliness with contentment is great gain"* (6:6), and *"flee these things. Pursue righteousness"* (6:11).
    nodes here: #1499203 #1499204 #1499212 #1499214 #1499215 #1499214 #1499214 #1499214; 3 elsewhere
#20188 [prior-capture/statement/evidence, this run] Toward the world: *"whoever wishes to be a friend of the world makes himself an enemy of God"* (Jam 4:4). The verses before: *"your passions are at war within you … You desire and do not have, so you murder"* (4:1–2).
    nodes here: #1506775; 3 elsewhere
#20201 [prior-capture/statement/evidence, this run] His will, positively: *"he has mercy on whomever he wills, and he hardens whomever he wills"* (Rom 9:18). *"So then it depends not on human will or exertion, but on God, who has mercy"* (9:16). Then the objection, *"who can resist his will?"* (9:19), and the potter: *"Will what is molded say to its molder, 'Why have you made me like this?'"* (9:20).; *"Of his own will he brought us forth by the word of truth"* (Jam 1:18). Just before: *"desire when it has conceived gives birth to sin"* (1:15), and the Father of lights *"with whom there is no variation"* (1:17).; *"not wishing that any should perish, but that all should reach repentance"* (2Pe 3:9), said against those who *"count slowness"*.; *"when God desired to show more convincingly … the unchangeable character of his purpose"* (Heb 6:17). This verse is in both the will set and the plan set.
    nodes here: #1506795 #1506798 #1503824 #1503831; 2 elsewhere
#20210 [prior-capture/statement/evidence, this run] At Heb 6:17 the desiring of God (boulomai, to will) is joined to his purpose (boule, plan): he wills to show the heirs that this purpose cannot change.
    nodes here: #1503824 #1503831
#24011 [layer-2/pairing/evidence, this run] In 1Th 2:17 'desire' (epithymia, G1939) qualified by 'great' goes with endeavored in a prepositional phrase, naming what went with the effort to see the readers.
    nodes here: #1497259 #1497263; traces #23951
#24594 [layer-2/pairing/evidence, this run] In 1Ti 6:9 two desire words frame temptation: boulomai (wish), four words before, is the participle naming who falls, and epithumia (desires), eight words after, stands third in the row of things fallen into and is the subject of plunge.
    nodes here: #1499207 #1499203 #1499215; traces #24551
#25076 [lexical/term/evidence, this run] Heb 6:17: boulomai (to will, purpose) as a present deponent participle with an infinitive, God as the one who wills: he intends to show the heirs that his purpose cannot change; the willing and the purpose (boule, plan) stand in one clause.
    nodes here: #1503824
#25082 [lexical/term/evidence, this run] Psa 132:13-14: avah (to desire) in the Piel perfect with God as subject and Zion as object: God desires Zion as his dwelling, set in parallel with chosen at 132:13 and with resting and dwelling at 132:14.
    nodes here: #1263505 #1263518
#25101 [lexical/term/evidence, this run] Gal 5:17: epithymeo (to long for) in the present, third person, with the flesh as subject and the Spirit as what it longs against; the ESV renders the verb as a noun, desires, and the clause sets the two as opposed.
    nodes here: #1491023
#25102 [lexical/term/evidence, this run] 1Ti 3:1: epithymeo (to long for) in the present, third person, with a noble task as object: the man who reaches for the office of overseer longs for good work; the longing is approved.
    nodes here: #1499199
#25106 [lexical/term/evidence, this run] Joh 8:44: epithymia (desire) as the desires of the devil, named the father of the hearers: their will is to do his desires, so the desire of another is taken up as what they will.
    nodes here: #1454286
#25107 [lexical/term/evidence, this run] Eph 4:22 and 1Ti 6:9: epithymia (desire) qualified as deceitful, or as senseless and harmful: the old self is corrupt through such desires, and those who want to be rich fall into them and are plunged into ruin.
    nodes here: #1492999 #1499215
#25108 [lexical/term/evidence, this run] 2Pe 3:3 and Jude 16: epithymia (desire) as the own desires that scoffers and grumblers follow: the desires are the path they walk by, and the English sinful marks them as wrong.
    nodes here: #1509573 #1512255
#25115 [lexical/term/evidence, this run] Job 23:13: avah (to desire) in the Piel perfect, third person feminine, the soul of God as subject: what he desires he does, and no one turns him back.
    nodes here: #1240746
#25124 [lexical/term/evidence, this run] Psa 140:8: maavay (desire) as a plural noun in construct with the wicked: the psalmist asks the Lord not to grant their desires, set in parallel with not furthering their evil plot.
    nodes here: #1260330
#25131 [lexical/term/evidence, this run] 1Ti 6:9: boulomai (to want) as a present participle with an infinitive of being rich: those who want to be rich fall into temptation and a snare; the wanting is the first step of their fall.
    nodes here: #1499203
#25132 [lexical/term/evidence, this run] Heb 6:11: epithymeo (to long for) in the present, first person plural, the writer as subject, with an infinitive clause: the writer longs that the readers show the same earnestness toward full assurance of hope to the end; the present gives it as a held stance toward the good of others, not a single act.
    nodes here: #1503926
#25133 [lexical/term/evidence, this run] Jam 4:2: epithymeo (to long for) in the present, second person plural, with no object named: the readers desire and do not have, and so they murder; the unmet desire is set beside coveting that cannot obtain and leads to fighting.
    nodes here: #1506775
#25135 [lexical/term/evidence, this run] 1Cor 10:6: epithymetes (one who desires) as a plural noun with evil as its object: the readers are not to be desirers of evil as Israel was; the ESV renders the person-noun as a verb.
    nodes here: #1483259
#25137 [lexical/term/evidence, this run] Col 3:5: epithymia (desire) qualified as evil, in a list with sexual immorality, impurity, passion and covetousness: it is of what is earthly in the readers and is to be put to death.
    nodes here: #1495871
#25155 [lexical/term/evidence, this run] Psa 45:11: avah (to desire) in the Hithpael imperfect with the king as subject and the beauty of the bride as object; she is told to bow to him as her lord.
    nodes here: #1263482
#25156 [lexical/term/evidence, this run] Pro 23:3 and Pro 23:6: avah (to desire) in the Hithpael, negated, with the delicacies of a ruler or a stingy man as object: the hearer is not to crave them, for they are deceptive food.
    nodes here: #1280139 #1280155
#25157 [lexical/term/evidence, this run] Pro 24:1: avah (to desire) in the Hithpael, negated, with an infinitive of being with evil men, in parallel with not envying them: the craving is for their company.
    nodes here: #1280166
#25181 [lexical/term/evidence, this run] Psa 145:16 and Psa 145:19: ratson (favour, desire) as what God satisfies or fulfils: his open hand satisfies the living with favour, and he fulfils the desire of those who fear him, hears their cry and saves them.
    nodes here: #1261572 #1262107
#25182 [lexical/term/evidence, this run] Psa 10:17, Psa 21:2 and Pro 10:24: taavah (desire) in construct as a desire that the Lord hears or grants: the desire of the afflicted is heard and their heart strengthened, the king is given the desire of his heart, and the desire of the righteous is granted.
    nodes here: #1261610 #1264347 #1278654
#25189 [lexical/term/evidence, this run] Gen 4:7: teshuqah (desire, longing) with sin as its owner, pictured crouching at the door: its desire is aimed at Cain, and he is told he must rule over it.
    nodes here: #993065
#25199 [lexical/term/evidence, this run] Heb 13:18: thelo (to want) as a present participle with an infinitive of acting honourably, beside a clear conscience: the writers ask for prayer as men who want to live honourably in their conduct.
    nodes here: #1503566
#25205 [lexical/term/evidence, this run] 2Pe 1:4: epithymia (desire) in the dative as the cause of the corruption in the world, which the readers have escaped by the promises, to share the divine nature; the ESV adds sinful to mark it.
    nodes here: #1509559
#25209 [layer-1/group/evidence, this run] The willing of God or of Christ: desire as what God chooses, approves or intends, a dwelling, an offering, a deliverance or a salvation; it holds in Psa 132:13, Psa 68:16, Job 23:13, Hos 6:6, Mat 9:13, Heb 10:5, 1Ti 2:4, Rom 9:22, Heb 6:17 and Joh 17:24.
    nodes here: #1503824 #1502533 #1502541 #1263505 #1263518 #1263571 #1411906 #1499236 #1240746 #1410189 #1412801 #1454895 #1386335 #1474616; traces #25076 #25081 #25082 #25086 #25110 #25112 #25115 #25141 #25142 #25168 #25197
#25213 [layer-1/group/evidence, this run] Longing for a person: desire directed at another person, a spouse, a beloved, a captive woman or friends far off, and at Gen 4:7 the desire of sin for Cain; it holds in Gen 3:16, Song 7:10, Psa 45:11, Deu 21:11, Phili 1:23, 1Th 2:17 and 1Th 2:8.
    nodes here: #993066 #1494055 #1497263 #1263482 #1081735 #979796 #993065 #1290189 #1497039; traces #25136 #25155 #25172 #25188 #25189 #25190 #25201
#25215 [layer-1/group/evidence, this run] Zeal for the good: desire as an earnest willing of what is right or of a good work, set beside doing it; it holds in 1Cor 12:31, 1Cor 14:1, 1Ti 3:1, Heb 6:11, Rom 10:1, Rom 7:18, 2Cor 8:10, 2Cor 8:11, Heb 13:18 and 2Ti 3:12.
    nodes here: #1499199 #1503926 #1478213 #1478338 #1488155 #1500128 #1488745 #1503566 #1488746 #1483265 #1483278 #1483286; traces #25102 #25132 #25139 #25144 #25147 #25198 #25199 #25200 #25202
#25221 [layer-1/enrichment/evidence, this run] The willing of God is borne out by H2654A chaphets, whose range names a sub-sense of God, at Hos 6:6, by G2309 thelo at Mat 9:13, Heb 10:5 and 1Ti 2:4, and by G1014 boulomai at Heb 6:17. At Psa 132:13 and Psa 68:16 the Hebrew verbs H0183 avah and H2530A chamad, whose ranges name craving and coveting, are used of God choosing a dwelling; the lexicon gives them no separate divine sense, so there the sense rests on the verse.
    nodes here: #1240746 #1263505 #1263518 #1263571 #1386335 #1410189 #1411906 #1412801 #1454895 #1474616 #1499236 #1502533 #1502541 #1503824; traces #25209
#25237 [layer-2/face/evidence, this run] desire on H8378 taavah, a noun: with its owner named (the afflicted, the heart of the king, the righteous, the wicked, the one who isolates himself, the sluggard, the soul) at Psa 10:17, Psa 21:2, Psa 112:10, Pro 10:24, Pro 11:23, Pro 18:1, Pro 21:25 and Isa 26:8, and with no owner named, a desire fulfilled, at Pro 13:12 and Pro 13:19.
    nodes here: #1261610 #1264347 #1248439 #1278654 #1276165 #1281282 #1275755 #1281289 #1278508 #1304303; traces #25210 #25211 #25217
#25246 [layer-2/face/evidence, this run] desire is also stored on a function word in the same verse as its content code: H0413 (toward) at Gen 4:7, H3808 (not) at Psa 73:25, H1571 (also) at Pro 19:2 and H0853 (object marker) at Jer 44:14 and Eze 24:25; these codes carry no meaning of desire.
    nodes here: #993066 #1264016 #1280750 #1319461 #1351949; traces #25211 #25213 #25216 #25217
#25251 [layer-2/face/evidence, this run] desire on G1938 epithymetes (one who desires) at 1Cor 10:6, a person-noun with evil as its object rendered by the ESV as a verb.
    nodes here: #1483259; traces #25210
#25265 [layer-2/face/evidence, this run] desired on H0183 avah: in the Piel with God as subject and Zion as object at Psa 132:13 and Psa 132:14, and in the Hithpael, negated, with the prophet as subject at Jer 17:16.
    nodes here: #1263505 #1263518 #1325406; traces #25209 #25214
#25269 [layer-2/face/evidence, this run] desired on G1014 boulomai at Heb 6:17, a participle with God as the one who wills and an infinitive of showing.
    nodes here: #1503824; traces #25209
#25280 [layer-2/face/evidence, this run] desires on H3970 maavay at Psa 140:8, a plural noun in construct with the wicked, the object of a plea not to grant.
    nodes here: #1260330; traces #25210
#25283 [layer-2/face/evidence, this run] desires on G1937 epithymeo in the present third person: the flesh against the Spirit at Gal 5:17, rendered as a noun, and the man reaching for a noble task at 1Ti 3:1.
    nodes here: #1491023 #1499199; traces #25210 #25215
#25313 [layer-2/pairing/evidence, this run] An adjective qualifies the desire itself as evil, senseless, harmful or unnatural, with many for its number: Col 3:5, 1Ti 6:9 and Jude 7.
    nodes here: #1495871 #1499203 #1499215 #1512352 #1495870 #1499211 #1499212 #1499214 #1512351; traces #25210
#25340 [layer-2/pairing/evidence, this run] At Jam 4:2 ask stands at the end of the verse, seventeen words after desire: not asking is given as why they do not have.
    nodes here: #1506775 #1506793; traces #25210
#25342 [layer-2/pairing/evidence, this run] Beauty stands directly after desire as its object: the beauty of the bride at Psa 45:11 and of the adulteress at Pro 6:25.
    nodes here: #1263482 #1280182 #1263483 #1280183; traces #25210 #25213
#25363 [layer-2/pairing/evidence, this run] At Psa 140:8 exalted stands five words after desires, at the end of the plea: the wicked would be exalted if their desires were granted.
    nodes here: #1260330 #1260336; traces #25210
#25365 [layer-2/pairing/evidence, this run] Chosen stands in parallel with desired, with the same subject: the Lord at Psa 132:13, two words before, and the people at Isa 1:29, four words after.
    nodes here: #1263505 #1307342 #1263501 #1263502 #1307348; traces #25209 #25210
#25367 [layer-2/pairing/evidence, this run] At Heb 13:18 clear stands two words before desiring, qualifying the conscience the writers have as they desire to act honorably.
    nodes here: #1503566 #1503564; traces #25215
#25369 [layer-2/pairing/evidence, this run] At Jam 4:2 fight stands nine words after desire, after the coveting that cannot obtain: the unmet desire is followed by fighting and quarrelling.
    nodes here: #1506775 #1506785; traces #25210
#25381 [layer-2/pairing/evidence, this run] Deceit qualifies the desires or their object: deceitful stands directly before desires at Eph 4:22, and deceptive stands two words after desire, naming the delicacies, at Pro 23:3.
    nodes here: #1492999 #1280139 #1492998 #1280142; traces #25210 #25218
#25382 [layer-2/pairing/evidence, this run] At Joh 8:44 liar and lies stand eighteen to twenty-seven words after desires: the one whose desires the hearers will to do is named a liar and the father of lies.
    nodes here: #1454286 #1454304 #1454305 #1454311 #1454314; traces #25210
#25396 [layer-2/pairing/evidence, this run] Ruin and destruction stand after desire as where those who desire to be rich are plunged at 1Ti 6:9, and destruction stands fifteen words after desiring as what the vessels of wrath are prepared for at Rom 9:22.
    nodes here: #1499203 #1499215 #1474616 #1499220 #1499222 #1474631; traces #25209 #25210
#25401 [layer-2/pairing/evidence, this run] At Col 3:5 the command to put to death opens the verse, eight words before desire: evil desire is among what is to be put to death.
    nodes here: #1495871 #1495862; traces #25210
#25402 [layer-2/pairing/evidence, this run] At Jam 1:15 death stands eight words after desire, at the end of a chain: desire conceives sin, and sin fully grown brings forth death.
    nodes here: #1506795 #1506803; traces #25210
#25407 [layer-2/pairing/evidence, this run] At Heb 6:11 earnestness stands five words after desire as the object of the showing the writer wants from each reader.
    nodes here: #1503926 #1503931; traces #25215
#25409 [layer-2/pairing/evidence, this run] At 2Pe 3:3 last stands five words before desires, naming the days in which the scoffers come following their own desires.
    nodes here: #1509573 #1509568; traces #25210
#25411 [layer-2/pairing/evidence, this run] At 1Ti 6:9 temptation stands four words after desire to be rich and before the many harmful desires: the wanting leads into temptation and a snare.
    nodes here: #1499203 #1499215 #1499207; traces #25210
#25413 [layer-2/pairing/evidence, this run] At 2Pe 1:4 escaped stands five words before desire: the readers have escaped the corruption that comes because of sinful desire.
    nodes here: #1509559 #1509554; traces #25210
#25415 [layer-2/pairing/evidence, this run] Wicked or evil stands in the other half of the proverb, set against the desire of the righteous or the desire fulfilled: Pro 10:24, Pro 11:23 and Pro 13:19.
    nodes here: #1278654 #1276165 #1275755 #1278650 #1276170 #1275762; traces #25211
#25416 [layer-2/pairing/evidence, this run] Evil stands directly after the desire word as its object: 1Cor 10:6, and Pro 21:10 for the soul of the wicked.
    nodes here: #1483259 #1483260 #1278341; traces #25210
#25417 [layer-2/pairing/evidence, this run] Evil qualifies the desire itself, directly before it: the evil desire at Col 3:5 and Mic 7:3, where hands on what is evil open the verse nine words before.
    nodes here: #1495871 #1393530 #1495870 #1393529 #1393513; traces #25210
#25418 [layer-2/pairing/evidence, this run] At Pro 24:1 evil stands three words before desire, naming the men whose company is not to be desired.
    nodes here: #1280166 #1280161; traces #25210
#25423 [layer-2/pairing/evidence, this run] At Psa 145:19 fear stands directly after desire, naming those whose desire the Lord fulfils: those who fear him.
    nodes here: #1262107 #1262108; traces #25211
#25424 [layer-2/pairing/evidence, this run] At Pro 10:24 dreads stands two words before desire, in the first half: what the wicked dreads coming upon him is set against the desire of the righteous granted.
    nodes here: #1278654 #1278651; traces #25211
#25427 [layer-2/pairing/evidence, this run] At 1Ti 6:9 senseless stands three words before desires and qualifies them, in the verse that opens with the desire to be rich.
    nodes here: #1499203 #1499215 #1499212; traces #25210
#25432 [layer-2/pairing/evidence, this run] Satisfy stands directly before desire with the desire as its object, by the open hand of God at Psa 145:16, by the hearer at Isa 58:10 and by the Lord at Isa 58:11; at Jer 50:19 satisfied stands directly after it with the desire as subject.
    nodes here: #1261572 #1294111 #1294130 #1319488 #1261571 #1294110 #1294129 #1319490; traces #25211
#25446 [layer-2/pairing/evidence, this run] The Lord is the one who hears, with the desire as what is heard: hear directly before desire at Psa 10:17, and hears three words after it at Psa 145:19.
    nodes here: #1261610 #1262107 #1261609 #1262110; traces #25211
#25456 [layer-2/pairing/evidence, this run] At Heb 13:18 conscience stands directly before desiring: the clear conscience the writers have stands with their desire to act honorably.
    nodes here: #1503566 #1503565; traces #25215
#25461 [layer-2/pairing/evidence, this run] At 1Ti 3:1 noble stands directly after desires, qualifying the task desired.
    nodes here: #1499199 #1499200; traces #25215
#25465 [layer-2/pairing/evidence, this run] At Heb 6:11 hope stands eight words after desire, as what the earnestness the writer desires is directed to, its full assurance.
    nodes here: #1503926 #1503934; traces #25215
#25469 [layer-2/pairing/evidence, this run] At Heb 6:17 purpose stands seven words after desired: the willing of God to show and the unchangeable purpose he shows stand in one sentence.
    nodes here: #1503824 #1503831; traces #25209
#25470 [layer-2/pairing/evidence, this run] At Pro 24:1 envious stands four words before desire, in parallel: envy of evil men and desire for their company are forbidden together.
    nodes here: #1280166 #1280160; traces #25210
#25474 [layer-2/pairing/evidence, this run] At Jam 4:2 murder stands four words after desire, as what follows the desire that does not have.
    nodes here: #1506775 #1506779; traces #25210
#25485 [layer-2/pairing/evidence, this run] At Psa 145:19 cry stands four words after desire, in parallel: the Lord fulfils the desire and hears the cry of those who fear him.
    nodes here: #1262107 #1262111 #1262112; traces #25211
#25498 [layer-2/pairing/evidence, this run] A word of trust or certainty frames the verse before the desire word: the saying is trustworthy at 1Ti 3:1, and the writers are sure of a clear conscience at Heb 13:18.
    nodes here: #1499199 #1503566 #1499194 #1503561; traces #25215
#25506 [layer-2/pairing/evidence, this run] At 1Cor 10:6 might stands two words before desire as the auxiliary of the purpose clause (G1511, to be), a grammatical use with no sense of strength.
    nodes here: #1483259 #1483257; traces #25210
#25510 [layer-2/pairing/evidence, this run] At Psa 145:16 open stands four words before desire: the opening of the hand of God is the act by which the desire of the living is satisfied.
    nodes here: #1261572 #1261567; traces #25211
#25517 [layer-2/pairing/evidence, this run] At Heb 13:18 act stands directly after desiring as its infinitive, with honorably as its manner.
    nodes here: #1503566 #1503567; traces #25215
#25518 [layer-2/pairing/evidence, this run] At Psa 140:8 evil plot stands four words after desires, in the parallel plea: not granting the desires of the wicked and not furthering their plot.
    nodes here: #1260330 #1260335; traces #25210
#25526 [layer-2/pairing/evidence, this run] At Heb 6:17 promise stands four words after desired, naming the heirs to whom God desires to show his purpose.
    nodes here: #1503824 #1503828; traces #25209
#25528 [layer-2/pairing/evidence, this run] At Jam 4:2 quarrel stands eleven words after desire, with fighting, as what follows the desire that cannot obtain.
    nodes here: #1506775 #1506787; traces #25210
#25535 [layer-2/pairing/evidence, this run] At Eph 4:22 old stands nine words before desires, naming the self to be put off, which is corrupt through deceitful desires.
    nodes here: #1492999 #1492990; traces #25210
#25538 [layer-2/pairing/evidence, this run] At Gal 5:17 opposed stands ten words after desires: the desiring of the flesh and of the Spirit are set against each other.
    nodes here: #1491023 #1491033; traces #25210
#25549 [layer-2/pairing/evidence, this run] Wealth or riches stands with the desire as its object or setting: rich directly after desire as what is wanted at 1Ti 6:9, wealth eight words before as what God gives the man whose desires are met at Ecc 6:2, and riches two words before desires in the list of Mar 4:19.
    nodes here: #1499203 #1499215 #1287506 #1420476 #1499204 #1287491 #1420474; traces #25210 #25211
#25552 [layer-2/pairing/evidence, this run] Righteous stands directly after desire as its owner: Pro 10:24 and Pro 11:23.
    nodes here: #1278654 #1276165 #1278657 #1276166; traces #25211
#25555 [layer-2/pairing/evidence, this run] Immorality stands four words before desire, in the same list or pairing: in the list of what is earthly at Col 3:5, and beside the pursuit of other flesh at Jude 7.
    nodes here: #1495871 #1512352 #1495867 #1512347; traces #25210
#25560 [layer-2/pairing/evidence, this run] At 2Pe 3:3 scoffers stands eight words before desires: the scoffers are those who follow their own desires.
    nodes here: #1509573 #1509564; traces #25210
#25569 [layer-2/pairing/evidence, this run] At Joh 8:44 do stands two words before desires: the will of the hearers is to do the desires of their father.
    nodes here: #1454286 #1454284; traces #25210
#25578 [layer-2/pairing/evidence, this run] At Gen 4:7 sin stands three words before desire as its owner: the desire is that of sin, crouching at the door.
    nodes here: #993065 #993066 #993061; traces #25213
#25579 [layer-2/pairing/evidence, this run] At Jam 1:15 sin stands three and five words after desire: desire gives birth to sin, and sin grown brings death.
    nodes here: #1506795 #1506798 #1506800; traces #25210
#25584 [layer-2/pairing/evidence, this run] At Jam 4:2 obtain stands eight words after desire and is denied: the coveting cannot obtain.
    nodes here: #1506775 #1506784; traces #25210
#25585 [layer-2/pairing/evidence, this run] Take stands before desire with God as the one who takes: Jeroboam taken to reign over what his soul desires at 1Ki 11:37, and the taking away of what they delight in at Eze 24:25.
    nodes here: #1163399 #1163400 #1351947 #1351949 #1163391 #1163392 #1351933; traces #25211
#25586 [layer-2/pairing/evidence, this run] At Psa 10:17 strengthen stands two words after desire: the Lord who hears the desire of the afflicted strengthens their heart.
    nodes here: #1261610 #1261612; traces #25211
#25595 [layer-2/pairing/evidence, this run] At Heb 13:18 pray stands nine words before desiring, asked for by the writers who desire to act honorably.
    nodes here: #1503566 #1503557; traces #25215
#25600 [layer-2/pairing/evidence, this run] Afflicted stands directly after desire as its owner, whose desire the Lord hears at Psa 10:17 or the hearer is to satisfy at Isa 58:10.
    nodes here: #1261610 #1294111 #1261611 #1294114; traces #25211
#25605 [layer-2/pairing/evidence, this run] At Job 23:13 turn stands two words before desires, in the question who can turn him back: the one whose soul desires is not turned.
    nodes here: #1240746 #1240742; traces #25209
#25608 [layer-2/pairing/evidence, this run] Corruption stands three or four words before the desire word, as what the desires work or bring: the old self corrupt through deceitful desires at Eph 4:22, and the corruption in the world because of sinful desire at 2Pe 1:4.
    nodes here: #1492999 #1509559 #1492996 #1509555; traces #25210
#25609 [layer-2/pairing/evidence, this run] At Col 3:5 impurity stands three words before desire, in the same list of what is earthly to be put to death.
    nodes here: #1495871 #1495868; traces #25210
#26064 [layer-2/pairing/evidence, this run] In Col 3:5 passion (G3806) stands between impurity (G0167) and evil desire (G1939) in a list of what is earthly in the readers, to be put to death; it is one named item among sexual sins and desire.
    nodes here: #1495869 #1495867 #1495868 #1495870 #1495871
#26118 [layer-2/pairing/evidence, this run] WordNet pairs want with desires, and the verses show the pair only here: desires (G1937) stands at the opening of the verse, as the desires of the flesh set against the Spirit, and the want verb stands at its close, fifteen places on, as what the hearers want to do.
    nodes here: #1491023 #1491039
