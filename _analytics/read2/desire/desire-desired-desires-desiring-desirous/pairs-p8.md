# read2 packet: desire / desire; desired; desires; desiring; desirous -- step 2.1 (what stands with the subgroup's words in each verse, read from the stored structure) -- part 8 of 8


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
## Psa 21:2 (Ps.21.2)
You have given him his heart’s desire and have not withheld the request of his lips. Selah
 #1264344 0 given | H5414G HVqp2ms unit "given" x2 head
 #1264345 0 his | H9023 HSp3ms unit "given" x2 suffix
 #1264346 1 heart’s | H3820A HNcmsc
*#1264347 2 desire | H8378 HNcfsc
 #1264348 3 withheld | H4513 HVqp2ms unit "withheld" x3 content_part
 #1264349 3 his | H9023 HSp3ms unit "withheld" x3 suffix
 #1264350 3 not | H1077 HTn NEGATOR unit "withheld" x3 content_part
 #1264351 4 request | H0782 HNcfsc unit "request" x4 head
 #1264352 4 and | H9002 HC unit "request" x4 prefix
 #1264353 4 to/for | H9005 HR unit "request" x4 prefix
 #1264354 4 him | H9033 HSp3ms unit "request" x4 suffix
 #1264355 5 lips | H8193G HNcfdc
 #1264356 6 Selah | H5542 HTj

## Psa 37:4 (Ps.37.4)
Delight yourself in the Lord, and he will give you the desires of your heart.
 #1264369 0 Delight | H6026 HVtv2ms
 #1264370 1 Lord | H3068G HNpt party=divine unit "Lord" x2 content_part
 #1264371 1 Lord | H5921A HR unit "Lord" x2 content_part
 #1264372 2 give | H5414G HVqu3ms
*#1264373 3 desires | H4862 HNcfpc unit "desires" x3 head
 #1264374 3 to/for | H9005 HR unit "desires" x3 prefix
 #1264375 3 you | H9031 HSp2ms unit "desires" x3 suffix
 #1264376 4 your | H9021 HSp2ms
 #1264377 5 heart | H3820A HNcmsc

## Est 1:8 (Esth.1.8)
And drinking was according to this edict: “There is no compulsion.” For the king had given orders to all the staff of his palace to do as each man desired.
 #1233802 0 drinking | H8360 HNcfsa unit "drinking" x3 head
 #1233803 0 and | H9002 HC unit "drinking" x3 prefix
 #1233804 0 [the] | H9009 HTd unit "drinking" x3 prefix
 #1233805 1 edict | H1881 HNcfsa unit "edict" x2 head
 #1233806 1 like/as | H9004 HRd unit "edict" x2 prefix
 #1233807 2 no | H0369 HNcmsc
 #1233808 3 compulsion | H0597 HVqrmsa
 #1233809 4 For | H3651C HD unit "For" x2 content_part
 #1233810 4 For | H3588A HTc unit "For" x2 content_part
 #1233811 5 king | H4428G HNcmsa unit "king" x2 head
 #1233812 5 [the] | H9009 HTd unit "king" x2 prefix
 #1233813 6 orders | H3245 HVpp3ms
 #1233814 7 all | H3605 HNcmsc unit "all" x2 content_part
 #1233815 7 all | H5921A HR unit "all" x2 content_part
 #1233816 8 staff | H7227B HNcmsc
 #1233817 9 palace | H1004B HNcmsc
 #1233818 10 do | H6213A HVqcc unit "do" x3 head
 #1233819 10 to/for | H9005 HR unit "do" x3 prefix
 #1233820 10 his | H9023 HSp3ms unit "do" x3 suffix
 #1233821 11 each | H0376G HNcmsa party=human
 #1233822 12 man | H0376G HNcmsa party=human unit "man" x2 head
 #1233823 12 and | H9002 HC unit "man" x2 prefix
*#1233824 13 desired | H7522 HNcmsc unit "desired" x2 head
 #1233825 13 like/as | H9004 HR unit "desired" x2 prefix

## Pro 13:12 (Prov.13.12)
Hope deferred makes the heart sick, but a desire fulfilled is a tree of life.
 #1281278 0 Hope | H8431 HNcfsc
 #1281279 1 deferred | H4900 HVPsfsa
 #1281280 2 heart | H3820A HNcmsa
 #1281281 3 sick | H2470H HVhrfsa
*#1281282 4 desire | H8378 HNcfsa
 #1281283 5 fulfilled | H0935M HVqrfsa
 #1281284 6 tree | H6086H HNcmsc unit "tree" x2 head
 #1281285 6 and | H9002 HC unit "tree" x2 prefix
 #1281286 7 life | H2416E HNcmpa

## Pro 18:1 (Prov.18.1)
Whoever isolates himself seeks his own desire; he breaks out against all sound judgment.
 #1281287 0 isolates himself | H6504 HVNrmsa
 #1281288 1 seeks | H1245 HVpi3ms
*#1281289 2 desire | H8378 HNcfsa unit "desire" x2 head
 #1281290 2 to/for | H9005 HR unit "desire" x2 prefix
 #1281291 3 breaks out | H1566 HVti3ms
 #1281292 4 all | H3605 HNcmsc unit "all" x2 head
 #1281293 4 in/on/with | H9003 HR unit "all" x2 prefix
 #1281294 5 sound judgment | H8454 HNcfsa

## Act 23:28 (Acts.23.28)
And desiring to know the charge for which they were accusing him, I brought him down to their council.
 #1467658 0 And | G1161 CONJ
*#1467659 1 desiring | G1014 V-PMP-NSM
 #1467660 2 know | G1097 V-2AAN
 #1467661 3 charge | G0156 N-ASF
 #1467662 4 for | G1223 PREP
 #1467663 5 which | G3739 R-ASF
 #1467664 6 accusing | G1458 V-IAI-3P
 #1467665 7 him | G0846 P-DSM
 #1467666 8 him | G0846 P-ASM
 #1467667 9 down | G2609 V-2AAI-1S
 #1467668 10 to | G1519 PREP
 #1467669 11 their | G0846 P-GPM
 #1467670 12 council | G4892 N-ASN

## Rom 10:1 (Rom.10.1)
Brothers, my heart’s desire and prayer to God for them is that they may be saved.
 #1478210 0 Brothers | G0080 N-VPM party=human
 #1478211 1 my | G1699 S-1SGSF
 #1478212 2 heart’s | G2588 N-GSF
*#1478213 3 desire | G2107 N-NSF
 #1478214 4 and | G2532 CONJ
 #1478215 5 prayer | G1162 N-NSF
 #1478216 6 to | G4314 PREP
 #1478217 7 God | G2316 N-ASM-T party=divine
 #1478218 8 for | G5228 PREP
 #1478219 9 them | G0846 P-GPM
 #1478220 10 is | G1510 V-PAI-3S
 #1478221 11 that | G3303 PRT
 #1478222 12 saved | G4991 N-ASF

## Luk 14:28 (Luke.14.28)
For which of you, desiring to build a tower, does not first sit down and count the cost, whether he has enough to complete it?
 #1439739 0 For | G1063 CONJ
 #1439740 1 which | G5101 I-NSM
 #1439741 2 of | G1537 PREP
 #1439742 3 you | G5216 P-2GP
*#1439743 4 desiring | G2309 V-PAP-NSM
 #1439744 5 build | G3618 V-AAN
 #1439745 6 tower | G4444 N-ASM
 #1439746 7 not | G3780 PRT-N NEGATOR
 #1439747 8 first | G4413G A-ASN
 #1439748 9 sit down | G2523 V-AAP-NSM
 #1439749 10 count | G5585 V-PAI-3S
 #1439750 11 cost | G1160 N-ASF
 #1439751 12 whether | G1487G COND
 #1439752 13 has | G2192 V-PAI-3S
 #1439753 14 enough | G1519 PREP
 #1439754 15 complete | G0535 N-ASM

## Joh 17:24 (John.17.24)
Father, I desire that they also, whom you have given me, may be with me where I am, to see my glory that you have given me because you loved me before the foundation of the world.
 #1454894 0 Father | G3962 N-VSM-T
*#1454895 1 desire | G2309 V-PAI-1S
 #1454896 2 that | G2443 CONJ
 #1454897 3 also | G2548 CONJ
 #1454898 4 whom | G3739 R-ASN
 #1454899 5 given | G1325 V-RAI-2S
 #1454900 6 me | G3427 P-1DS
 #1454901 7 be | G1510 V-PAI-1S
 #1454902 8 with | G3326 PREP
 #1454903 9 me | G1700 S-1SGSN
 #1454904 10 where | G3699 CONJ
 #1454905 11 I | G1473
 #1454906 12 am | G1510 V-PAS-3P
 #1454907 13 to | G2443 CONJ
 #1454908 14 see | G2334 V-PAS-3P
 #1454909 15 my | G1699 S-1SASF
 #1454910 16 glory | G1391 N-ASF
 #1454911 17 that | G3739 R-ASF
 #1454912 18 given | G1325 V-RAI-2S
 #1454913 19 me | G3427 P-1DS
 #1454914 20 because | G3754H CONJ
 #1454915 21 loved | G0025 V-AAI-2S
 #1454916 22 me | G3165
 #1454917 23 before | G4253 PREP
 #1454918 24 foundation | G2602 N-GSF
 #1454919 25 world | G2889 N-GSM

## Act 24:27 (Acts.24.27)
When two years had elapsed, Felix was succeeded by Porcius Festus. And desiring to do the Jews a favor, Felix left Paul in prison.
 #1467868 0 When | G1161 CONJ
 #1467869 1 two years | G1333 N-GSF
 #1467870 2 elapsed | G4137 V-APP-GSF
 #1467871 3 Felix | G5344 N-NSM-P
 #1467872 4 succeeded | G2983 V-2AAI-3S unit "succeeded" x2 content_part
 #1467873 4 succeeded | G1240 N-ASM unit "succeeded" x2 content_part
 #1467874 5 Porcius | G4201 N-ASM-P
 #1467875 6 Festus | G5347 N-ASM-P
 #1467876 7 And | G5037 CONJ
*#1467877 8 desiring | G2309 V-PAP-NSM
 #1467878 9 do | G2698 V-2AMN
 #1467879 10 Jews | G2453 N-DPM-PG
 #1467880 11 favor | G5485 N-ASF
 #1467881 12 Felix | G5344 N-NSM-P
 #1467882 13 left | G2641 V-2AAI-3S
 #1467883 14 Paul | G3972G N-ASM-P
 #1467884 15 prison | G1210 V-RPP-ASM

## Rom 7:18 (Rom.7.18)
For I know that nothing good dwells in me, that is, in my flesh. For I have the desire to do what is right, but not the ability to carry it out.
 #1478323 0 For | G1063 CONJ
 #1478324 1 know | G6063 V-RAI-1S
 #1478325 2 that | G3754G CONJ
 #1478326 3 nothing | G3756 PRT-N NEGATOR
 #1478327 4 good | G0018 A-NSN
 #1478328 5 dwells | G3611 V-PAI-3S
 #1478329 6 in | G1722 PREP
 #1478330 7 me | G1698 P-1DS
 #1478331 8 that is | G5123 V-PAI-3S
 #1478332 9 in | G1722 PREP
 #1478333 10 my | G3450 P-1GS
 #1478334 11 flesh | G4561 N-DSF
 #1478335 12 For | G1063 CONJ
 #1478336 13 I | G3427 P-1DS
 #1478337 14 have | G3873 V-PNI-3S
*#1478338 15 desire | G2309 V-PAN
 #1478339 16 right | G2570G A-ASN
 #1478340 17 but | G1161 CONJ
 #1478341 18 not | G3756 PRT-N NEGATOR
 #1478342 19 carry | G2716 V-PNN

## 1Cor 14:35 (1Cor.14.35)
If there is anything they desire to learn, let them ask their husbands at home. For it is shameful for a woman to speak in church.
 #1483507 0 If | G1487G COND unit "If" x2 content_part
 #1483508 0 If | G1161 CONJ unit "If" x2 content_part
 #1483509 1 anything | G5100 X-ASN
*#1483510 2 desire | G2309 V-PAI-3P
 #1483511 3 learn | G3129 V-2AAN
 #1483512 4 ask | G1905 V-PAM-3P
 #1483513 5 their | G2398 A-APM
 #1483514 6 husbands | G0435H N-APM
 #1483515 7 at | G1722 PREP
 #1483516 8 home | G3624G N-DSM
 #1483517 9 For | G1063 CONJ
 #1483518 10 is | G1510 V-PAI-3S
 #1483519 11 shameful | G0150 A-NSN
 #1483520 12 woman | G1135G N-DSF party=human
 #1483521 13 speak | G2980 V-PAN
 #1483522 14 in | G1722 PREP
 #1483523 15 church | G1577 N-DSF

## 2Cor 8:11 (2Cor.8.11)
So now finish doing it as well, so that your readiness in desiring it may be matched by your completing it out of what you have.
 #1488738 0 now | G3570 ADV unit "now" x2 content_part
 #1488739 0 now | G2532 CONJ unit "now" x2 content_part
 #1488740 1 finish | G2005 V-AAM-2P
 #1488741 2 doing | G4160G V-AAN
 #1488742 3 so | G2509 CONJ
 #1488743 4 that | G3704 CONJ
 #1488744 5 readiness | G4288 N-NSF
*#1488745 6 desiring | G2309 V-PAN unit "desiring" x2 content_part
*#1488746 6 desiring | G2532 CONJ unit "desiring" x2 content_part
 #1488747 7 completing | G2005 V-AAN
 #1488748 8 of | G1537 PREP
 #1488749 9 have | G2192 V-PAN

## 1Ti 2:4 (1Tim.2.4)
who desires all people to be saved and to come to the knowledge of the truth.
 #1499235 0 who | G3739 R-NSM
*#1499236 1 desires | G2309 V-PAI-3S
 #1499237 2 all | G3956 A-APM
 #1499238 3 people | G0444 N-APM party=human
 #1499239 4 saved | G4982 V-APN
 #1499240 5 and | G2532 CONJ
 #1499241 6 come | G2064 V-2AAN
 #1499242 7 to | G1519 PREP
 #1499243 8 knowledge | G1922 N-ASF
 #1499244 9 truth | G0225 N-GSF

## Heb 12:17 (Heb.12.17)
For you know that afterward, when he desired to inherit the blessing, he was rejected, for he found no chance to repent, though he sought it with tears.
 #1504006 0 For | G1063 CONJ
 #1504007 1 know | G6063 V-RAI-2P
 #1504008 2 that | G3754G CONJ
 #1504009 3 afterward | G2532 CONJ unit "afterward" x2 content_part
 #1504010 3 afterward | G3347 ADV unit "afterward" x2 content_part
*#1504011 4 desired | G2309 V-PAP-NSM
 #1504012 5 inherit | G2816 V-AAN
 #1504013 6 blessing | G2129 N-ASF
 #1504014 7 rejected | G0593 V-API-3S
 #1504015 8 for | G1063 CONJ
 #1504016 9 found | G2147 V-2AAI-3S
 #1504017 10 no | G3756 PRT-N NEGATOR
 #1504018 11 chance | G5117 N-ASM
 #1504019 12 repent | G3341 N-GSF
 #1504020 13 though | G2539 CONJ
 #1504021 14 sought | G1567 V-AAP-NSM
 #1504022 15 it | G0846 P-ASF
 #1504023 16 with | G3326 PREP
 #1504024 17 tears | G1144 N-GPN

## Rev 11:6 (Rev.11.6)
They have the power to shut the sky, that no rain may fall during the days of their prophesying, and they have power over the waters to turn them into blood and to strike the earth with every kind of plague, as often as they desire.
 #1516612 0 They | G3778 D-NPM
 #1516613 1 have | G2192 V-PAI-3P
 #1516614 2 power | G1849 N-ASF
 #1516615 3 shut | G2808 V-AAN
 #1516616 4 sky | G3772 N-ASM
 #1516617 5 that | G2443 CONJ
 #1516618 6 no | G3361 PRT-N NEGATOR
 #1516619 7 rain | G5205 N-NSM
 #1516620 8 fall | G1026 V-PAS-3S
 #1516621 9 days | G2250 N-APF
 #1516622 10 their | G0846 P-GPM
 #1516623 11 prophesying | G4394 N-GSF
 #1516624 12 and | G2532 CONJ
 #1516625 13 have | G2192 V-PAI-3P
 #1516626 14 power | G1849 N-ASF
 #1516627 15 over | G1909 PREP
 #1516628 16 waters | G5204 N-GPN
 #1516629 17 turn | G4762 V-PAN
 #1516630 18 them | G0846 P-APN
 #1516631 19 into | G1519 PREP
 #1516632 20 blood | G0129G N-ASN
 #1516633 21 and | G2532 CONJ
 #1516634 22 strike | G3960 V-AAN
 #1516635 23 earth | G1093G N-ASF
 #1516636 24 every | G3956 A-DSF
 #1516637 25 plague | G4127 N-DSF
 #1516638 26 often | G3740 CONJ
 #1516639 27 as | G1437 COND
*#1516640 28 desire | G2309 V-AAS-3P

## 1Sa 23:20 (1Sam.23.20)
Now come down, O king, according to all your heart’s desire to come down, and our part shall be to surrender him into the king’s hand.”
 #1131766 0 Now | H6258 HD unit "Now" x2 head
 #1131767 0 and | H9002 HC unit "Now" x2 prefix
 #1131768 1 come down | H3381 HVqcc unit "come down" x2 head
 #1131769 1 to/for | H9005 HR unit "come down" x2 prefix
 #1131770 2 king | H4428G HNcmsa unit "king" x3 head
 #1131771 2 [the] | H9009 HTd unit "king" x3 prefix
 #1131772 2 your | H9021 HSp2ms unit "king" x3 suffix
 #1131773 3 all | H3605 HNcmsc unit "all" x2 head
 #1131774 3 to/for | H9005 HR unit "all" x2 prefix
 #1131775 4 heart’s | H5315G HNcfsc
*#1131776 5 desire | H0185 HNcfsc
 #1131777 6 come down | H3381 HVqv2ms
 #1131778 7 surrender | H5462 HVhcc unit "surrender" x4 head
 #1131779 7 and | H9002 HC unit "surrender" x4 prefix
 #1131780 7 to/for | H9005 HRd unit "surrender" x4 prefix
 #1131781 7 us | H9035 HSp1bp unit "surrender" x4 suffix
 #1131782 8 king’s | H4428G HNcmsa unit "king’s" x2 head
 #1131783 8 [the] | H9009 HTd unit "king’s" x2 prefix
 #1131784 9 hand | H3027H HNcbsc unit "hand" x3 head
 #1131785 9 in/on/with | H9003 HR unit "hand" x3 prefix
 #1131786 9 him | H9033 HSp3ms unit "hand" x3 suffix

EXISTING OBSERVATIONS (nature evidence or unmarked) on this part's occurrences:
#16113 [prior-capture/statement/evidence, this run] 8.1 The sick heart: "Hope deferred makes the heart sick, but a desire fulfilled is a tree of life" (Pro 13:12) — sickness and life in one line; "for this our heart has become sick, for these things our eyes have grown dim" (Lam 5:17); "The whole head is sick, and the whole heart faint" (Isa 1:5); "The heart is deceitful above all things, and desperately sick" (Jer 17:9); "How sick is your heart … because you did all these things, the deeds of a brazen prostitute" (Eze 16:30) [lexical: "weak / languishing"; [verify]]; "Reproaches have broken my heart, so that I am in despair [*sick*]" (Psa 69:20); "A tranquil heart gives life to the flesh, but envy makes the bones rot" (Pro 14:30) — M25 pair; heart → flesh, as in the chains of Batch F §5
    nodes here: #1281278 #1281280 #1281281 #1281282 #1281286 #1281286 #1281286 #1281286; 24 elsewhere
#16241 [prior-capture/statement/evidence, this run] Petition = the heart's desire: "he will give you the desires [*petitions*] of your heart" (Psa 37:4); "my heart's desire and prayer to God" (Rom 10:1).
    nodes here: #1264373 #1264377 #1478213 #1478215
#16450 [prior-capture/statement/evidence, this run] Heart: "my heart shall rejoice in your salvation" (Psa 13:5; 1Sa 2:1); "with the heart one believes … and is saved" (Rom 10:10); "my heart's desire … that they may be saved" (Rom 10:1).
    nodes here: #1478213 #1478222; 9 elsewhere
#16979 [prior-capture/statement/evidence, this run] 11. The good heart and the good conscience: "I have the desire to do what is right … nothing good dwells in me, that is, in my flesh" (Rom 7:18); "it is good for the heart to be strengthened by grace, not by foods" (Heb 13:9); "The fool says in his heart, 'There is no God' … there is none who does good" (Psa 14:1; 53:1)
    nodes here: #1478327 #1478334 #1478338 #1478339; 14 elsewhere
#17006 [prior-capture/statement/evidence, this run] Granted: "You have given him his heart's desire" (Psa 21:2); "Delight yourself in the Lord, and he will give you the desires of your heart" (Psa 37:4); "you hear the desire of the afflicted; you will strengthen their heart" (Psa 10:17)
    nodes here: #1264347 #1264369 #1264373 #1264377 #1261609 #1261610 #1261611 #1261613
#17007 [prior-capture/statement/evidence, this run] Deferred: "Hope deferred makes the heart sick, but a desire fulfilled is a tree of life" (Pro 13:12).
    nodes here: #1281278 #1281280 #1281281 #1281282 #1281286 #1281286 #1281286 #1281286
#17043 [prior-capture/statement/evidence, this run] Desire without ability: "nothing good dwells in me, that is, in my flesh. For I have the desire to do what is right, but not the ability" (Rom 7:18).
    nodes here: #1478327 #1478334 #1478338 #1478339
#17238 [prior-capture/statement/evidence, this run] f. Feeling: *Joy and gladness:* 1Ki 8:66; Pro 15:13, 15; 27:9, 11; Psa 4:7; 13:5; 16:9; 19:8; 28:7; 33:21; Zep 3:14; Joh 16:22.; *Merriment with wine:* Est 1:10; 2Sa 13:28; Rut 3:7; Judg 16:25; 19:6, 22.; *Sorrow and anguish:* Neh 2:2; Rom 9:2; 2Co 2:4; Joh 16:6; Psa 13:2; 55:4; Lam 1:20; 5:15.; *Fear and melting:* Gen 42:28; 1Sa 28:5; Deu 20:3, 8; Jos 7:5; Isa 7:2; 13:7; 21:4; 35:4; Jer 4:9; Nah 2:10.; *Courage:* Psa 27:14; 31:24; 2Sa 7:27; 17:10; Eze 22:14; Amo 2:16; Psa 76:5; plus the NT compounds "take heart" (Mat 9:2, 22; 14:27; Mar 6:50; 10:49; Joh 16:33; Act 23:11) and "lose heart" (Luk 18:1; 2Co 4:1, 16; Eph 3:13; Gal 6:9; 2Th 3:13).; *Desire:* "the desires of your heart" (Psa 37:4); "heart's desire" (Psa 21:2; 20:4; Rom 10:1).; *Love, attachment, contempt, hate:*; "the king's heart went out to Absalom" (2Sa 14:1); "my heart goes out to the commanders" (Judg 5:9); "your heart is not with me" (Judg 16:15); "I hold you in my heart" (Phili 1:7); "you are in our hearts, to die together and to live together" (2Co 7:3); "despised him in her heart" (2Sa 6:16); "You shall not hate your brother in your heart" (Lev 19:17); *Grief felt in the heart as physical pain:* "My anguish, my anguish! I writhe in pain! Oh the walls of my heart! My heart is beating wildly" (Jer 4:19); "My heart throbs" (Psa 38:10); "my heart is like wax; it is melted within my breast" (Psa 22:14).
    nodes here: #1264373 #1264377 #1264347 #1478213; 50 elsewhere
#17673 [prior-capture/statement/evidence, this run] The passage: *"For I do not understand my own actions. For I do not do what I want, but I do the very thing I hate. Now if I do what I do not want, I agree with the law, that it is good. So now it is no longer I who do it, but sin that dwells within me"* (Rom 7:15–17).; *"For I have the desire to do what is right, but not the ability to carry it out. For I do not do the good I want, but the evil I do not want is what I keep on doing. Now if I do what I do not want, it is no longer I who do it, but sin that dwells within me. So I find it to be a law that when I want to do right, evil lies close at hand"* (7:18–21).
    nodes here: #1478327 #1478338 #1478339; 1 elsewhere
#17696 [prior-capture/statement/evidence, this run] Jesus speaks his will to the Father, that those given him be with him where he is and see his glory (Joh 17:24); the will rests on the love of the Father before the foundation of the world.
    nodes here: #1454895 #1454910 #1454915 #1454918 #1454918 #1454918
#19865 [prior-capture/statement/evidence, this run] Readiness has to be completed. *"so that your readiness in desiring it may be matched by your completing it"* (2Cor 8:11).
    nodes here: #1488744 #1488745
#25095 [lexical/term/evidence, this run] Est 1:8: ratson (pleasure, will) as a noun in construct with man: the guests drink according to their own will under an edict of no compulsion; the ESV renders the noun as the verb desired.
    nodes here: #1233824
#25112 [lexical/term/evidence, this run] 1Ti 2:4: thelo (to will) in the present with God as subject and an infinitive of being saved: God wills that people be saved and come to knowledge of the truth.
    nodes here: #1499236
#25126 [lexical/term/evidence, this run] Psa 37:4: mishalah (request, petition) as a plural noun in construct with your heart: the Lord gives the petitions of the heart to the one who delights in him; the ESV renders the petitions as desires.
    nodes here: #1264373
#25139 [lexical/term/evidence, this run] Rom 10:1: eudokia (goodwill, good pleasure) as a noun joined to prayer: the goodwill of the heart of Paul for Israel is that they be saved; the ESV renders the goodwill as desire.
    nodes here: #1478213
#25142 [lexical/term/evidence, this run] Joh 17:24: thelo (to will) in the present, first person, Jesus speaking to the Father: he wills that those given him be with him and see his glory; the will is spoken as a request grounded in the love of the Father.
    nodes here: #1454895
#25144 [lexical/term/evidence, this run] Rom 7:18 and 2Cor 8:10: thelo (to will) as an infinitive used as a noun, the willing, set beside doing: at Rom 7:18 the willing of the right is present without the power to carry it out; at 2Cor 8:10 the readers began the willing a year ago together with the doing.
    nodes here: #1478338 #1488155
#25146 [lexical/term/evidence, this run] 1Cor 14:35: thelo (to want) in the present with an infinitive of learning: what the women want to learn they are to ask at home; the wish to learn is given its place.
    nodes here: #1483510
#25148 [lexical/term/evidence, this run] Rev 11:6: thelo (to will) in the aorist subjunctive after as often as: the two witnesses strike the earth with plagues when they will; the willing is the free use of power given them for the days of their prophesying.
    nodes here: #1516640
#25159 [lexical/term/evidence, this run] 1Sa 23:20: avvah (desire) as a noun in construct with the soul of the king: the Ziphites invite Saul to come down as his soul desires, and offer to hand David over; the desire is the wish of Saul to seize him.
    nodes here: #1131776
#25183 [lexical/term/evidence, this run] Pro 13:12 and Pro 13:19: taavah (desire) as a desire that comes to pass: it is a tree of life against the sickness of deferred hope, and it is sweet to the soul.
    nodes here: #1281282 #1275755
#25185 [lexical/term/evidence, this run] Pro 18:1: taavah (desire) as what the man who isolates himself seeks for his own sake; the seeking breaks out against sound judgment.
    nodes here: #1281289
#25196 [lexical/term/evidence, this run] Luk 14:28: thelo (to want) as a present participle with an infinitive of building: the one who wants to build a tower first sits down and counts the cost; the wish is weighed before it is acted on.
    nodes here: #1439743
#25198 [lexical/term/evidence, this run] 2Cor 8:11: thelo (to will) as an articular infinitive, the willing, after readiness: the readiness of the readers in willing the gift is to be matched by completing it from what they have.
    nodes here: #1488745
#25200 [lexical/face/evidence, this run] 2Cor 8:11: kai (and, also) as the connective of the matching clause: it ties the completing to the willing, so also the completing; it carries no sense of desiring of its own.
    nodes here: #1488746
#25207 [lexical/data-error/evidence, this run] 2Cor 8:11: the English word desiring is stored on kai (G2532, and), a connective, while the verb of willing in the clause is thelo (G2309); the surface is placed on a code that does not carry it.
    nodes here: #1488746
#25227 [layer-1/enrichment/evidence, this run] Zeal for the good is borne out by G2206 zeloo (to be earnest, eager) at 1Cor 12:31 and 1Cor 14:1, G2107 eudokia (goodwill, good purpose) at Rom 10:1, G1937 epithymeo at 1Ti 3:1 and Heb 6:11, where its range of earnest desire applies, and G2309 thelo as the willing beside the doing at Rom 7:18 and 2Cor 8:10. G2532 kai (and) at 2Cor 8:11 is a connective with no sense of desire.
    nodes here: #1478213 #1478338 #1483265 #1483278 #1483286 #1488155 #1488745 #1488746 #1499199 #1500128 #1503566 #1503926; traces #25215
#25253 [layer-2/face/evidence, this run] desire on G2107 eudokia (goodwill) at Rom 10:1, a noun joined to prayer and qualified by the heart.
    nodes here: #1478213; traces #25215
#25263 [layer-2/face/evidence, this run] desired on H7522 ratson, a noun of will in construct with man at Est 1:8, after an edict of no compulsion; the ESV renders the noun as a verb.
    nodes here: #1233824; traces #25216
#25279 [layer-2/face/evidence, this run] desires on H4862 mishalah (petition) at Psa 37:4, a plural noun in construct with your heart; the ESV renders the petitions as desires.
    nodes here: #1264373; traces #25211
#25287 [layer-2/face/evidence, this run] desiring is also stored on G2532 kai (and) at 2Cor 8:11, at the position of thelo; the connective carries no meaning of desire.
    nodes here: #1488746; traces #25215
#25297 [layer-2/pairing/evidence, this run] A negator reaches a verb of withholding, so the desire is stated as granted: the request not withheld at Psa 21:2, and what the eyes asked not kept from them at Ecc 2:10.
    nodes here: #1264347 #1284979 #1264350 #1284980 #1284986; traces #25211 #25218
#25308 [layer-2/pairing/evidence, this run] At Luk 14:28 a negated question with first sets the counting of the cost before acting on the wish.
    nodes here: #1439743 #1439746 #1439747; traces #25208
#25315 [layer-2/pairing/evidence, this run] A quantifier of persons names the scope of those the willing concerns: the people to be saved at 1Ti 2:4, those who desire at 2Ti 3:12, and each one of the readers at Heb 6:11.
    nodes here: #1499236 #1503926 #1499237 #1500127 #1503927; traces #25209 #25215
#25339 [layer-2/pairing/evidence, this run] At 1Cor 14:35 ask follows desire two words after, as the way the desire to learn is to be met.
    nodes here: #1483510 #1483512; traces #25208
#25351 [layer-2/pairing/evidence, this run] At Heb 12:17 blessing stands two words after desired as the object of the wish to inherit, which Esau was refused.
    nodes here: #1504011 #1504013; traces #25214
#25356 [layer-2/pairing/evidence, this run] At Luk 14:28 build stands directly after desiring as its infinitive, with a tower as object and the counting of the cost after it.
    nodes here: #1439743 #1439744; traces #25208
#25379 [layer-2/pairing/evidence, this run] At Luk 14:28 count stands six words after desiring: the wish to build is to be weighed by counting the cost first.
    nodes here: #1439743 #1439749; traces #25208
#25380 [layer-2/pairing/evidence, this run] At Rev 11:6 strike stands six words before desire: the striking of the earth with plagues is done as often as the witnesses desire.
    nodes here: #1516640 #1516634; traces #25216
#25387 [layer-2/pairing/evidence, this run] At Psa 37:4 delight stands three words before desires, as a command: delight in the Lord comes first and the giving of the desires of the heart follows.
    nodes here: #1264373 #1264369; traces #25211
#25390 [layer-2/pairing/evidence, this run] At Act 24:27 favor stands three words after desiring as its object: Felix desires to do the Jews a favor.
    nodes here: #1467877 #1467880; traces #25208
#25403 [layer-2/pairing/evidence, this run] At Pro 18:1 sound judgment stands three words after desire: the one who seeks his own desire breaks out against it.
    nodes here: #1281289 #1281294; traces #25210
#25421 [layer-2/pairing/evidence, this run] At Pro 13:12 sick stands directly before desire, in the first half: the heart made sick by hope deferred is set against the desire fulfilled.
    nodes here: #1281282 #1281281; traces #25211
#25433 [layer-2/pairing/evidence, this run] Fulfilled stands directly after desire with the desire as subject, a desire that comes to be: Pro 13:12 and Pro 13:19.
    nodes here: #1281282 #1275755 #1281283 #1275756; traces #25211
#25452 [layer-2/pairing/evidence, this run] Heart names the owner of the desire, in construct with it: directly before at Psa 21:2 and Rom 10:1, and at 1Sa 23:20 and 2Sa 3:21 where the ESV heart renders nephesh (soul); two words after at Psa 37:4 and Job 17:11.
    nodes here: #1131776 #1141085 #1141086 #1264347 #1478213 #1264373 #1237406 #1131775 #1141084 #1264346 #1478212 #1264377 #1237408; traces #25211 #25215 #25219
#25462 [layer-2/pairing/evidence, this run] At 1Cor 14:35 shameful stands nine words after desire, as the reason given for asking at home rather than speaking in church.
    nodes here: #1483510 #1483519; traces #25208
#25463 [layer-2/pairing/evidence, this run] At Pro 13:12 hope stands four words before desire, in the first half: hope deferred is set against desire fulfilled.
    nodes here: #1281282 #1281278; traces #25211
#25486 [layer-2/pairing/evidence, this run] At Heb 12:17 tears stands thirteen words after desired: after his desire to inherit the blessing was refused, Esau sought it with tears, where it may be the blessing or the chance to repent.
    nodes here: #1504011 #1504024; traces #25214
#25494 [layer-2/pairing/evidence, this run] Love stands far after the desire word as its ground: the love of the Father for the Son at Joh 17:24, twenty words after, and the readers become dear at 1Th 2:8, fifteen words after.
    nodes here: #1454895 #1497039 #1454915 #1497054; traces #25209 #25213
#25503 [layer-2/pairing/evidence, this run] At Joh 17:24 glory stands fifteen words after desire as what Jesus desires those given him to see.
    nodes here: #1454895 #1454910; traces #25209
#25511 [layer-2/pairing/evidence, this run] At Rev 11:6 shut stands twenty-five words before desire, among the powers the witnesses use as often as they desire.
    nodes here: #1516640 #1516615; traces #25216
#25520 [layer-2/pairing/evidence, this run] At Rev 11:6 prophesying stands seventeen words before desire, naming the days during which the witnesses use their powers as they desire.
    nodes here: #1516640 #1516623; traces #25216
#25531 [layer-2/pairing/evidence, this run] Readiness stands with the desiring in the one who desires: directly before desiring at 2Cor 8:11, and two words after desirous at 1Th 2:8.
    nodes here: #1488745 #1488746 #1497039 #1488744 #1497041; traces #25213 #25215
#25536 [layer-2/pairing/evidence, this run] Acceptance or rejection falls on the one whose desire is in view: Esau rejected three words after desired at Heb 12:17, and Cain asked whether he will be accepted, seven words before the desire of sin at Gen 4:7.
    nodes here: #1504011 #993065 #993066 #1504014 #993054; traces #25213 #25214
#25544 [layer-2/pairing/evidence, this run] At Heb 12:17 repent stands eight words after desired: after Esau desired the blessing he found no chance to repent.
    nodes here: #1504011 #1504019; traces #25214
#25554 [layer-2/pairing/evidence, this run] Truth stands after the desire word: the knowledge of the truth God wills at 1Ti 2:4, eight words after, and the truth absent in the one whose desires the hearers will to do at Joh 8:44, ten and fourteen words after.
    nodes here: #1499236 #1454286 #1499244 #1454296 #1454300; traces #25209 #25210
#25556 [layer-2/pairing/evidence, this run] Saving stands after the desire word as what is desired or done by God: the saving of people God wills at 1Ti 2:4, three words after, the salvation of Israel Paul prays for at Rom 10:1, nine words after, and the Lord saving those whose desire he fulfils at Psa 145:19, five words after.
    nodes here: #1499236 #1478213 #1262107 #1499239 #1478222 #1262114; traces #25209 #25211 #25215
#25563 [layer-2/pairing/evidence, this run] At Heb 12:17 sought stands ten words after desired: after Esau desired to inherit the blessing and was rejected, he sought it with tears, where it may be the blessing or the chance to repent.
    nodes here: #1504011 #1504021; traces #25214
#25567 [layer-2/pairing/evidence, this run] At Act 24:27 do stands directly after desiring as its infinitive: Felix desires to do the Jews a favor.
    nodes here: #1467877 #1467878; traces #25208
#25577 [layer-2/pairing/evidence, this run] At Pro 18:1 breaks out stands directly after desire: the one who seeks his own desire breaks out against judgment in the next clause.
    nodes here: #1281289 #1281291; traces #25210
#25593 [layer-2/pairing/evidence, this run] A word of request or prayer stands two words after desire, paired with it: the request of the lips at Psa 21:2, and prayer to God at Rom 10:1.
    nodes here: #1264347 #1478213 #1264351 #1478215; traces #25211 #25215
#25607 [layer-2/pairing/evidence, this run] At Rev 11:6 turn stands eleven words before desire, among the powers the witnesses use as often as they desire.
    nodes here: #1516640 #1516629; traces #25216
