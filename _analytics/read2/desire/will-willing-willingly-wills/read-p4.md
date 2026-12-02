# read2 packet: desire / will; willing; willingly; wills -- steps 1.1 and 1.2 (the senses of the subgroup and what the Strong's codes say of them) -- part 4 of 5


Step 1.1: what are the senses of this subgroup, found by meaning in context? Gather the occurrences (any surface, any code of the subgroup) whose meaning in
context is the same into one sense; the same surface may carry different senses and different surfaces one. Every occurrence is in exactly one sense. One
observation tag "group" for each sense, its nodes all the occurrences it covers. The meaning rests on what the data say (the code, the verse), not on the
English surface alone. An occurrence whose sense departs from the usual sense of its word is its own sense (tag "face" only when the same lettered code
carries a different sense in different verses and you say which). A data error (a surface on the wrong code, a wrong morph) is tag "data-error": say what is wrong and name the verse;
the occurrence is still read in its sense.
Step 1.2: for each sense, one observation tag "enrichment" with the SAME nodes and "of":"<key of its group item>" (or "of":<id> of an existing group
observation): validate the sense against the codes' sense head and gloss given in CODES, say which code links the sense to its usage and what different codes of one
surface add. Never the lexicon copied; where a head does not bear the sense out, say so; a missing entry is named, never filled from memory.
Neither step says what anything does for the inner being.
Existing observations (evidence or unmarked) of these occurrences are answered by the actions: keep / update / delete. What is not answered here goes to the sweep.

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

AUTOMATIC SPLIT: the subgroup is over its caps (232 occurrences, 69 codes), so it is read in parts: one part holds whole meanings (the occurrences of a lettered code stay together) and a meaning too large for a part is cut in batches of verses. This part holds 60 of the 232 occurrences, on the codes G0846, G1096, G1437, G1510, G1715, G2192, G2307, G2309, G3195, G3361, G3739, G4289, G4459, H0014, H0310A, H0518A, H0518I, H1961, H2009, H3644G, H3808, H3820A, H5068, H5081G, H7470; other occurrences in these verses are not yours to read in this part.
SUBGROUP 'will; willing; willingly; wills' -- definition so far: Choosing or consenting: the will, being ready, acting by consent, and willing as a verb. [judged from the meaning of the surfaces in context, packet 65, run RUN-20261130_101032_186-COLLECTIONBUILD]
surfaces: will; willing; willing to; willingly; wills
60 occurrences in 54 verses

CODES (lettered code | surfaces here | gloss (a label) | sense head):
- G0846 | will | it/s/he | it/s/he
- G1096 | will | to be | to be
- G1437 | will | if | if
- G1510 | will | to be | to be
- G1715 | will | before | before
- G2192 | will | to have/be | to have/be
- G2307 | will | will/desire | will/desire
- G2309 | will, willing, willing to | to will/desire | to will/desire
- G3195 | will | to ensue | to ensue
- G3361 | Will | not | not
- G3739 | will | which | which
- G4289 | willing | eager | eager
- G4459 | will | how?! | how?!
- H0014 | willing | be willing | be willing
- H0310A | will | after | after
- H0518A | willing | if | if/whether or/though
- H0518I | will | if: surely yes | surely yes
- H1961 | will | to be | to be
- H2009 | will | behold | behold
- H3644G | will | like | like
- H3808 | will | not | not
- H3820A | will | heart | heart
- H5068 | willingly | be willing | be willing
- H5081G | willing | noble: willing | willing
- H7470 | will | pleasure | pleasure

DIFFERING SURFACES: these codes carry different surfaces within the subgroup; the lexicon is given for them only. State why the surfaces differ.
- G2309 surfaces ['will', 'willing', 'willing to']; meaning tree: to will, decide, want to; wish, desire / <b>to exercise the will,</b> properly by an unimpassioned operation; <b>to be willing, wish</b> <ref='Mat.17.4'>Mt. 17:4</ref>; <b>to be inclined, disposed,</b> <ref='Rom.13.3'>Rom. 13:3;</ref> <b>to choose, decide</b> <ref='Luk.1.62'>Lk. 1:62</ref>; <b>to intend, design,</b> <ref='Luk.14.28'>Lk. 14:28</ref>; <b>to will,</b> <ref='Jhn.5.21; 21:22'>Jn. 5:21; 21:22</ref>; <greek>ἤθελον</greek>, <b>I could wish,</b> <ref='Gal.4.20'>Gal. 4:20</ref>

PAIRINGS (WordNet, subgroup surface with a partner surface of this collection; partner stands in these verses of the part):
- willing ~ inclined (similar, weight 1); in: none of this part

VERSES (* = occurrence of the subgroup; each word #id, position, surface | code morph):
## Joh 9:21 (John.9.21)
But how he now sees we do not know, nor do we know who opened his eyes. Ask him; he is of age. He will speak for himself.”
 #1454538 0 But | G1161 CONJ
 #1454539 1 how | G4459 PRT-I
 #1454540 2 now | G3568 ADV
 #1454541 3 sees | G0991 V-PAI-3S
 #1454542 4 we | G2249 P-1NP
 #1454543 5 not | G3756 PRT-N NEGATOR
 #1454544 6 know | G1492G V-PAI-1P
 #1454545 7 nor | G2228 CONJ
 #1454546 8 know | G1492G V-PAI-1P
 #1454547 9 who | G5101 I-NSM
 #1454548 10 opened | G0455 V-2AAI-3S
 #1454549 11 his | G0846 P-GSM
 #1454550 12 eyes | G3788 N-APM
 #1454551 13 Ask | G2065 V-AAM-2P
 #1454552 14 him | G0846 P-ASM
 #1454553 15 he | G0846 P-NSM
 #1454554 16 is | G2192 V-PAI-3S
 #1454555 17 age | G2244 N-ASF
*#1454556 18 will | G0846 P-NSM
 #1454557 19 speak | G2980 V-FAI-3S
 #1454558 20 for | G4012 PREP
 #1454559 21 himself | G1438 F-3GSM

## Mat 11:26 (Matt.11.26)
yes, Father, for such was your gracious will.
 #1413677 0 yes | G3483 PRT
 #1413678 1 Father | G3962 N-VSM-T
 #1413679 2 for | G3754H CONJ
 #1413680 3 such | G3779 ADV
 #1413681 4 was | G1096 V-2ADI-3S
 #1413682 5 your | G4675 P-2GS
 #1413683 6 gracious | G2107 N-NSF
*#1413684 7 will | G1715 PREP

## Eph 1:9 (Eph.1.9)
making known to us the mystery of his will, according to his purpose, which he set forth in Christ
 #1493045 0 known | G1107 V-AAP-NSM
 #1493046 1 us | G2254 P-1DP
 #1493047 2 mystery | G3466 N-ASN
 #1493048 3 his | G0846 P-GSM
*#1493049 4 will | G2307 N-GSN
 #1493050 5 according | G2596 PREP
 #1493051 6 his | G0846 P-GSM
 #1493052 7 purpose | G2107 N-ASF
 #1493053 8 which | G3739 R-ASF
 #1493054 9 set forth | G4388 V-2AMI-3S
 #1493055 10 in | G1722 PREP
 #1493056 11 Christ | G0846 P-DSM

## Phili 2:13 (Phil.2.13)
for it is God who works in you, both to will and to work for his good pleasure.
 #1494811 0 for | G1063 CONJ
 #1494812 1 is | G1510 V-PAI-3S
 #1494813 2 God | G2316 N-NSM-T party=divine
 #1494814 3 who | G3588
 #1494815 4 works | G1754 V-PAP-NSM
 #1494816 5 in | G1722 PREP
 #1494817 6 you | G5213 P-2DP
 #1494818 7 both | G2532 CONJ
*#1494819 8 will | G2309 V-PAN
 #1494820 9 and | G2532 CONJ
 #1494821 10 work | G1754 V-PAN
 #1494822 11 for | G5228 PREP
 #1494823 12 good pleasure | G2107 N-GSF

## Mat 6:10 (Matt.6.10)
Your kingdom come, your will be done, on earth as it is in heaven.
 #1413792 0 Your | G4675 P-2GS
 #1413793 1 kingdom | G0932 N-NSF
 #1413794 2 come | G2064 V-2AAM-3S
 #1413795 3 your | G4675 P-2GS
*#1413796 4 will | G2307 N-NSN
 #1413797 5 done | G1096 V-AOM-3S
 #1413798 6 on | G1909 PREP
 #1413799 7 earth | G1093G N-GSF
 #1413800 8 as | G2532 CONJ unit "as" x2 content_part
 #1413801 8 as | G5613 PRT unit "as" x2 content_part
 #1413802 9 in | G1722 PREP
 #1413803 10 heaven | G3772 N-DSM

## Mat 12:50 (Matt.12.50)
For whoever does the will of my Father in heaven is my brother and sister and mother.”
 #1413804 0 For | G1063 CONJ
 #1413805 1 whoever | G3748 R-NSM unit "whoever" x2 content_part
 #1413806 1 whoever | G0302 PRT unit "whoever" x2 content_part
 #1413807 2 does | G4160G V-AAS-3S
*#1413808 3 will | G2307 N-ASN
 #1413809 4 my | G3450 P-1GS
 #1413810 5 Father | G3962 N-GSM-T unit "Father" x2 content_part
 #1413811 5 Father | G3588 n/a unit "Father" x2 content_part
 #1413812 6 in | G1722 PREP
 #1413813 7 heaven | G3772 N-DPM
 #1413814 8 is | G0846 P-NSM unit "is" x2 content_part
 #1413815 8 is | G2076 V-PAI-3S unit "is" x2 content_part
 #1413816 9 my | G3450 P-1GS
 #1413817 10 brother | G0080 N-NSM party=human
 #1413818 11 and | G2532 CONJ
 #1413819 12 sister | G0079 N-NSF party=human
 #1413820 13 and | G2532 CONJ
 #1413821 14 mother | G3384 N-NSF

## Mat 18:14 (Matt.18.14)
So it is not the will of my Father who is in heaven that one of these little ones should perish.
 #1413822 0 So | G3779 ADV
 #1413823 1 not | G3756 PRT-N NEGATOR
*#1413824 2 will | G2307 N-NSN
 #1413825 3 of | G1715 PREP
 #1413826 4 my | G3450 P-2GP
 #1413827 5 Father | G3962 N-GSM-T
 #1413828 6 who | G3588
 #1413829 7 is | G1510 V-PAI-3S
 #1413830 8 in | G1722 PREP
 #1413831 9 heaven | G3772 N-DPM
 #1413832 10 that | G2443 CONJ
 #1413833 11 one | G1520 A-NSN
 #1413834 12 these | G3778 D-GPN
 #1413835 13 little ones | G3398 A-GPN
 #1413836 14 perish | G0622 V-2AMS-3S

## Mar 3:35 (Mark.3.35)
For whoever does the will of God, he is my brother and sister and mother.”
 #1425745 0 For | G1063 CONJ
 #1425746 1 whoever | G3739 R-NSM unit "whoever" x2 content_part
 #1425747 1 whoever | G0302 PRT unit "whoever" x2 content_part
 #1425748 2 does | G4160G V-AAS-3S
*#1425749 3 will | G2307 N-ASN
 #1425750 4 God | G2316 N-GSM-T party=divine
 #1425751 5 he | G3778 D-NSM
 #1425752 6 is | G1510 V-PAI-3S
 #1425753 7 my | G3450 P-1GS
 #1425754 8 brother | G0080 N-NSM party=human
 #1425755 9 and | G2532 CONJ
 #1425756 10 sister | G0079 N-NSF party=human
 #1425757 11 and | G2532 CONJ
 #1425758 12 mother | G3384 N-NSF

## Luk 12:47 (Luke.12.47)
And that servant who knew his master’s will but did not get ready or act according to his will, will receive a severe beating.
 #1439635 0 And | G1161 CONJ
 #1439636 1 that | G1565 D-NSM
 #1439637 2 servant | G1401 N-NSM
 #1439638 3 who | G3588
 #1439639 4 knew | G1097 V-2AAP-NSM
 #1439640 5 his | G0846 P-GSM
 #1439641 6 master’s | G2962H N-GSM
*#1439642 7 will | G2307 N-ASN
 #1439643 8 but | G2532 CONJ
 #1439644 9 not | G3361 PRT-N NEGATOR
 #1439645 10 ready | G2090 V-AAP-NSM
 #1439646 11 or | G2228 CONJ
 #1439647 12 act | G4160G V-AAP-NSM
 #1439648 13 according | G4314 PREP
 #1439649 14 his | G0846 P-GSM
*#1439650 15 will | G2307 N-ASN
 #1439651 16 severe | G4183 A-APF
 #1439652 17 beating | G1194 V-2FPI-3S

## Joh 6:40 (John.6.40)
For this is the will of my Father, that everyone who looks on the Son and believes in him should have eternal life, and I will raise him up on the last day.”
 #1454788 0 For | G1063 CONJ
 #1454789 1 this | G3778 D-NSN
 #1454790 2 is | G1510 V-PAI-3S
*#1454791 3 will | G2307 N-NSN
 #1454792 4 Father | G3962 N-GSM-T
 #1454793 5 that | G2443 PREP
 #1454794 6 everyone | G3956 A-NSM
 #1454795 7 who | G3588
 #1454796 8 looks | G2334 V-PAP-NSM
 #1454797 9 Son | G5207 N-ASM
 #1454798 10 and | G2532 CONJ
 #1454799 11 believes | G4100 V-PAP-NSM
 #1454800 12 in | G1519 PREP
 #1454801 13 him | G0846 P-ASM
 #1454802 14 have | G2192 V-PAS-3S
 #1454803 15 eternal | G0166 A-ASF
 #1454804 16 life | G2222 N-ASF
 #1454805 17 and | G2532 CONJ
 #1454806 18 I | G1473 P-1NS
 #1454807 19 raise | G0450 V-FAI-1S
 #1454808 20 him | G0846 P-ASM
 #1454809 21 last | G2078 A-DSF
 #1454810 22 day | G2250 N-DSF

## Joh 7:17 (John.7.17)
If anyone’s will is to do God’s will, he will know whether the teaching is from God or whether I am speaking on my own authority.
 #1454811 0 If | G1437 COND
 #1454812 1 anyone’s | G5100 X-NSM
*#1454813 2 will | G2309 V-PAS-3S
 #1454814 3 do | G4160G V-PAN
 #1454815 4 God’s | G0846 P-GSM
*#1454816 5 will | G2307 N-ASN
 #1454817 6 know | G1097 V-FDI-3S
 #1454818 7 whether | G4220 ADV
 #1454819 8 teaching | G1322 N-GSF
 #1454820 9 is | G1510 V-PAI-3S
 #1454821 10 from | G1537 PREP
 #1454822 11 God | G2316 N-GSM-T party=divine
 #1454823 12 or | G2228 CONJ
 #1454824 13 I | G1473
 #1454825 14 speaking | G2980 V-PAI-1S
 #1454826 15 on | G0575 PREP
 #1454827 16 my own | G1683 F-1GSM

## Rom 1:10 (Rom.1.10)
always in my prayers, asking that somehow by God’s will I may now at last succeed in coming to you.
 #1478263 0 always | G3842 ADV
 #1478264 1 in | G1909 PREP
 #1478265 2 my | G3450 P-1GS
 #1478266 3 prayers | G4335 N-GPF
 #1478267 4 asking | G1189 V-PNP-NSM
 #1478268 5 somehow | G1487G COND unit "somehow" x2 content_part
 #1478269 5 somehow | G4458 PRT unit "somehow" x2 content_part
 #1478270 6 by | G1722 PREP
 #1478271 7 God’s | G2316 N-GSM-T party=divine
*#1478272 8 will | G2307 N-DSN
 #1478273 9 now | G2235 ADV
 #1478274 10 last | G4218 PRT
 #1478275 11 succeed | G2137 V-FPI-1S
 #1478276 12 coming | G2064 V-2AAN
 #1478277 13 to | G4314 PREP
 #1478278 14 you | G5209 P-2AP

## Rom 2:18 (Rom.2.18)
and know his will and approve what is excellent, because you are instructed from the law;
 #1478279 0 and | G2532 CONJ
 #1478280 1 know | G1097 V-PAI-2S
*#1478281 2 will | G2307 N-ASN
 #1478282 3 and | G2532 CONJ
 #1478283 4 approve | G1381 V-PAI-2S
 #1478284 5 excellent | G1308 V-PAP-APN
 #1478285 6 instructed | G2727 V-PPP-NSM
 #1478286 7 from | G1537 PREP
 #1478287 8 law | G3551 N-GSM

## Gal 1:4 (Gal.1.4)
who gave himself for our sins to deliver us from the present evil age, according to the will of our God and Father,
 #1491083 0 who | G3588
 #1491084 1 gave | G1325 V-2AAP-GSM
 #1491085 2 himself | G1438 F-3ASM
 #1491086 3 for | G5228 PREP
 #1491087 4 our | G2257 P-1GP
 #1491088 5 sins | G0266 N-GPF
 #1491089 6 to | G3704 CONJ
 #1491090 7 deliver | G1807 V-2AMS-3S
 #1491091 8 us | G2248 P-1AP
 #1491092 9 from | G1537 PREP
 #1491093 10 present | G1764 V-RAP-GSM
 #1491094 11 evil | G4190 A-GSM
 #1491095 12 age | G0165G N-GSM
 #1491096 13 according | G2596 PREP
*#1491097 14 will | G2307 N-ASN
 #1491098 15 our | G2257 P-1GP
 #1491099 16 God | G2316 N-GSM-T party=divine
 #1491100 17 and | G2532 CONJ
 #1491101 18 Father | G3962 N-GSM-T

## 1Th 4:3 (1Thess.4.3)
For this is the will of God, your sanctification: that you abstain from sexual immorality;
 #1497376 0 For | G1063 CONJ
 #1497377 1 this | G3778 D-NSN
 #1497378 2 is | G1510 V-PAI-3S
*#1497379 3 will | G2307 N-NSN
 #1497380 4 God | G2316 N-GSM-T party=divine
 #1497381 5 your | G5216 P-2GP
 #1497382 6 sanctification | G0038 N-NSM
 #1497383 7 you | G5209 P-2AP
 #1497384 8 abstain | G0568I V-PMN
 #1497385 9 from | G0575 PREP
 #1497386 10 sexual immorality | G4202 N-GSF

## Heb 10:36 (Heb.10.36)
For you have need of endurance, so that when you have done the will of God you may receive what is promised.
 #1503996 0 For | G1063 CONJ
 #1503997 1 have | G2192 V-PAI-2P
 #1503998 2 need | G5532 N-ASF
 #1503999 3 endurance | G5281 N-GSF
 #1504000 4 that | G2443 CONJ
 #1504001 5 done | G4160G V-AAP-NPM
*#1504002 6 will | G2307 N-ASN
 #1504003 7 God | G2316 N-GSM-T party=divine
 #1504004 8 receive | G2865 V-AMS-2P
 #1504005 9 promised | G1860 N-ASF

## 1Pe 2:15 (1Pet.2.15)
For this is the will of God, that by doing good you should put to silence the ignorance of foolish people.
 #1508479 0 For | G3754H CONJ
 #1508480 1 this | G3779 ADV
 #1508481 2 is | G1510 V-PAI-3S
*#1508482 3 will | G2307 N-NSN
 #1508483 4 God | G2316 N-GSM-T party=divine
 #1508484 5 good | G0015 V-PAP-APM
 #1508485 6 silence | G5392 V-PAN
 #1508486 7 ignorance | G0056 N-ASF
 #1508487 8 foolish | G0878 A-GPM
 #1508488 9 people | G0444 N-GPM party=human

## 1Pe 3:17 (1Pet.3.17)
For it is better to suffer for doing good, if that should be God’s will, than for doing evil.
 #1508489 0 For | G1063 CONJ
 #1508490 1 better | G2908 A-NSN-C
 #1508491 2 suffer | G3958 V-PAN
 #1508492 3 good | G0015 V-PAP-APM
 #1508493 4 if | G1487G COND
*#1508494 5 will | G2307 N-NSN unit "will" x2 content_part
*#1508495 5 will | G2309 V-PAO-3S unit "will" x2 content_part
 #1508496 6 than | G2228 CONJ
 #1508497 7 evil | G2554 V-PAP-APM

## 1Pe 4:19 (1Pet.4.19)
Therefore let those who suffer according to God’s will entrust their souls to a faithful Creator while doing good.
 #1508498 0 Therefore | G5620 CONJ unit "Therefore" x2 content_part
 #1508499 0 Therefore | G2532 CONJ unit "Therefore" x2 content_part
 #1508500 1 suffer | G3958 V-PAP-NPM
 #1508501 2 according to | G2596 PREP
 #1508502 3 God’s | G2316 N-GSM-T party=divine
*#1508503 4 will | G2307 N-ASN
 #1508504 5 entrust | G3908 V-PMM-3P
 #1508505 6 their | G1438 P-GPM
 #1508506 7 souls | G5590G N-APF
 #1508507 8 faithful | G4103 A-DSM
 #1508508 9 Creator | G2939 N-DSM
 #1508509 10 good | G1722 PREP unit "good" x2 content_part
 #1508510 10 good | G0016 N-DSF unit "good" x2 content_part

## Rev 4:11 (Rev.4.11)
“ Worthy are you, our Lord and God, to receive glory and honor and power, for you created all things, and by your will they existed and were created.”
 #1516567 0 Worthy | G0514 A-NSM
 #1516568 1 are | G1510
 #1516569 2 our | G2257 P-1GP
 #1516570 3 Lord | G2962G N-VSM-T party=divine
 #1516571 4 God | G2316 N-VSM-T party=divine
 #1516572 5 receive | G2983 V-2AAN
 #1516573 6 glory | G1391 N-ASF
 #1516574 7 and | G2532 CONJ
 #1516575 8 honor | G5092 N-ASF
 #1516576 9 and | G2532 CONJ
 #1516577 10 power | G1411 N-ASF
 #1516578 11 for | G3754H CONJ
 #1516579 12 you | G4771
 #1516580 13 created | G2936 V-AAI-2S
 #1516581 14 all things | G3956 A-APN
 #1516582 15 and | G2532 CONJ
 #1516583 16 by | G1223 PREP
 #1516584 17 your | G4675 P-2GS
*#1516585 18 will | G2307 N-ASN
 #1516586 19 existed | G1526 V-IAI-3P
 #1516587 20 and | G2532 CONJ
 #1516588 21 created | G2936 V-API-3P

## Mat 11:14 (Matt.11.14)
and if you are willing to accept it, he is Elijah who is to come.
 #1413854 0 and | G2532 CONJ
 #1413855 1 if | G1487G COND
*#1413856 2 willing | G2309 V-PAI-2P
 #1413857 3 accept | G1209 V-ADN
 #1413858 4 it | G0846 P-NSM
 #1413859 5 is | G1510 V-PAI-3S
 #1413860 6 Elijah | G2243 N-NSM-P party=human
 #1413861 7 who | G3588 T-NSM
 #1413862 8 is | G3195 V-PAP-NSM
 #1413863 9 come | G2064 V-PNN

## Mat 23:4 (Matt.23.4)
They tie up heavy burdens, hard to bear, and lay them on people’s shoulders, but they themselves are not willing to move them with their finger.
 #1413968 0 They | G0846 P-NPM
 #1413969 1 tie up | G1195 V-PAI-3P
 #1413970 2 heavy | G0926 A-APN
 #1413971 3 burdens | G5413 N-APN
 #1413972 4 hard | G2532 CONJ
 #1413973 5 bear | G1419 A-APN
 #1413974 6 and | G2532 CONJ
 #1413975 7 lay | G2007 V-PAI-3P
 #1413976 8 on | G1909 PREP
 #1413977 9 people’s | G0444 N-GPM party=human
 #1413978 10 shoulders | G5606 N-APM
 #1413979 11 but | G1161 CONJ
 #1413980 12 not | G3756 PRT-N NEGATOR
*#1413981 13 willing to | G2309 V-PAI-3P
 #1413982 14 move | G2795 V-AAN
 #1413983 15 them | G0846 P-GPM
 #1413984 16 their | G0846 P-APN
 #1413985 17 finger | G1147 N-DSM

## Mat 23:37 (Matt.23.37)
“O Jerusalem, Jerusalem, the city that kills the prophets and stones those who are sent to it! How often would I have gathered your children together as a hen gathers her brood under her wings, and you were not willing!
 #1413986 0 Jerusalem | G2419 N-VSF-L
 #1413987 1 Jerusalem | G2419 N-VSF-L
 #1413988 2 kills | G0615 V-PAP-VSF
 #1413989 3 prophets | G4396 N-APM
 #1413990 4 and | G2532 CONJ
 #1413991 5 stones | G3036 V-PAP-VSF
 #1413992 6 sent | G0649 V-RPP-APM
 #1413993 7 to | G4314 PREP
 #1413994 8 it | G0846 P-ASF
 #1413995 9 often | G4212 ADV
 #1413996 10 would | G2309 V-AAI-1S
 #1413997 11 your | G4675 P-2GS
 #1413998 12 children | G5043 N-APN
 #1413999 13 together | G1996 V-2AAN
 #1414000 14 as | G3739 R-ASM unit "as" x2 content_part
 #1414001 14 as | G5158 N-ASM unit "as" x2 content_part
 #1414002 15 hen | G3733 N-NSF
 #1414003 16 gathers | G1996 V-PAI-3S
 #1414004 17 her | G1438 P-GSF
 #1414005 18 brood | G3556 N-APN
 #1414006 19 under | G5259H PREP
 #1414007 20 wings | G4420 N-APF
 #1414008 21 and | G2532 CONJ
 #1414009 22 not | G3756 PRT-N NEGATOR
*#1414010 23 willing | G2309 V-AAI-2P

## Mar 14:7 (Mark.14.7)
For you always have the poor with you, and whenever you want, you can do good for them. But you will not always have me.
 #1425845 0 For | G1063 CONJ
 #1425846 1 have | G2192 V-PAI-2P
 #1425847 2 poor | G4434 N-APM
 #1425848 3 with | G3326 PREP
 #1425849 4 you | G1438 F-2GPM
 #1425850 5 and | G2532 CONJ
 #1425851 6 whenever | G3752 CONJ
 #1425852 7 want | G2309 V-PAS-2P
 #1425853 8 can | G1410 V-PNI-2P
 #1425854 9 do | G4160G V-AAN
 #1425855 10 good | G2095 ADV
 #1425856 11 them | G0846 P-DPM
 #1425857 12 But | G1161 CONJ
*#1425858 13 will | G2192 V-PAI-2P
 #1425859 14 not | G3756 PRT-N NEGATOR
 #1425860 15 always | G3842 ADV
 #1425861 16 me | G1691 P-1AS

## Luk 5:12 (Luke.5.12)
While he was in one of the cities, there came a man full of leprosy. And when he saw Jesus, he fell on his face and begged him, “ Lord, if you will, you can make me clean.”
 #1439653 0 While | G2532 CONJ unit "While" x2 content_part
 #1439654 0 While | G1722 PREP unit "While" x2 content_part
 #1439655 1 was | G1511 V-PAN
 #1439656 2 in | G1722 PREP
 #1439657 3 one | G1520 A-DSF
 #1439658 4 cities | G4172 N-GPF
 #1439659 5 man | G0435G N-NSM party=human
 #1439660 6 full | G4134 A-NSM
 #1439661 7 leprosy | G3014 N-GSF
 #1439662 8 he | G2532 CONJ
 #1439663 9 saw | G1492H V-2AAP-NSM
 #1439664 10 Jesus | G2424G N-ASM-P party=divine
 #1439665 11 fell | G4098 V-2AAP-NSM
 #1439666 12 on | G1909 PREP
 #1439667 13 face | G4383 N-ASN
 #1439668 14 begged | G1189 V-API-3S
 #1439669 15 him | G0846
 #1439670 16 Lord | G2962G N-VSM-T party=divine
 #1439671 17 if | G1437 COND
*#1439672 18 will | G2309 V-PAS-2S
 #1439673 19 can | G1410 V-PNI-2S
 #1439674 20 me | G3165 P-1AS
 #1439675 21 clean | G2511 V-AAN

## Luk 13:34 (Luke.13.34)
O Jerusalem, Jerusalem, the city that kills the prophets and stones those who are sent to it! How often would I have gathered your children together as a hen gathers her brood under her wings, and you were not willing!
 #1439715 0 Jerusalem | G2419 N-VSF-L
 #1439716 1 Jerusalem | G2419 N-VSF-L
 #1439717 2 kills | G0615 V-PAP-VSF
 #1439718 3 prophets | G4396 N-APM
 #1439719 4 and | G2532 CONJ
 #1439720 5 stones | G3036 V-PAP-VSF
 #1439721 6 sent | G0649 V-RPP-APM
 #1439722 7 to | G4314 PREP
 #1439723 8 it | G0846 P-ASF
 #1439724 9 often | G4212 ADV
 #1439725 10 would | G2309 V-AAI-1S
 #1439726 11 gathered | G1996 V-AAN
 #1439727 12 your | G4675 P-2GS
 #1439728 13 children | G5043 N-APN
 #1439729 14 as | G3739 R-ASM unit "as" x2 content_part
 #1439730 14 as | G5158 N-ASM unit "as" x2 content_part
 #1439731 15 hen | G3733 N-NSF
 #1439732 16 her | G1438 F-3GSF
 #1439733 17 brood | G3555 N-ASF
 #1439734 18 under | G5259H PREP
 #1439735 19 wings | G4420 N-APF
 #1439736 20 and | G2532 CONJ
 #1439737 21 not | G3756 PRT-N NEGATOR
*#1439738 22 willing | G2309 V-AAI-2P

## Joh 5:21 (John.5.21)
For as the Father raises the dead and gives them life, so also the Son gives life to whom he will.
 #1454828 0 For | G1063 CONJ
 #1454829 1 as | G5618 CONJ
 #1454830 2 Father | G3962 N-NSM-T
 #1454831 3 raises | G1453 V-PAI-3S
 #1454832 4 dead | G3498 A-APM
 #1454833 5 and | G2532 CONJ
 #1454834 6 gives them life | G2227 V-PAI-3S
 #1454835 7 so | G3779 ADV
 #1454836 8 also | G2532 CONJ
 #1454837 9 Son | G5207 N-NSM
 #1454838 10 gives life | G2227 V-PAI-3S
 #1454839 11 whom | G3739 R-APM
*#1454840 12 will | G2309 V-PAI-3S

## Joh 5:35 (John.5.35)
He was a burning and shining lamp, and you were willing to rejoice for a while in his light.
 #1454841 0 He | G1565 D-NSM
 #1454842 1 was | G1510 V-IAI-3S
 #1454843 2 burning | G2545 V-PPP-NSM
 #1454844 3 and | G2532 CONJ
 #1454845 4 shining | G5316 V-PAP-NSM
 #1454846 5 lamp | G3088 N-NSM
 #1454847 6 and | G1161 CONJ
 #1454848 7 you | G5210 P-2NP
*#1454849 8 willing | G2309 V-AAI-2P
 #1454850 9 rejoice | G0021 V-AON
 #1454851 10 for | G4314 PREP
 #1454852 11 while | G5610 N-ASF
 #1454853 12 in | G1722 PREP
 #1454854 13 his | G0846 P-GSM
 #1454855 14 light | G5457 N-DSN

## 2Th 3:10 (2Thess.3.10)
For even when we were with you, we would give you this command: If anyone is not willing to work, let him not eat.
 #1498242 0 For | G1063 CONJ
 #1498243 1 even | G2532 CONJ
 #1498244 2 when | G3753 CONJ
 #1498245 3 were | G1510 V-IAI-1P
 #1498246 4 with | G4314 PREP
 #1498247 5 you | G5209 P-2AP
 #1498248 6 you | G5213 P-2DP
 #1498249 7 this | G3778 D-ASN
 #1498250 8 command | G3853 V-IAI-1P
 #1498251 9 If anyone | G1487G COND unit "If anyone" x2 content_part
 #1498252 9 If anyone | G5100 X-NSM unit "If anyone" x2 content_part
 #1498253 10 not | G3756 PRT-N NEGATOR
*#1498254 11 willing | G2309 V-PAI-3S
 #1498255 12 work | G2038 V-PNN
 #1498256 13 not | G3366 ADV-N NEGATOR
 #1498257 14 eat | G2068 V-PAM-3S

## 2Cor 3:8 (2Cor.3.8)
will not the ministry of the Spirit have even more glory?
*#1488805 0 will | G4459 PRT-I
 #1488806 1 not | G3780 PRT-N NEGATOR
 #1488807 2 ministry | G1248 N-NSF
 #1488808 3 Spirit | G4151G N-GSN
 #1488809 4 have | G1510 V-FDI-3S
 #1488810 5 more | G3123G ADV
 #1488811 6 glory | G1722 PREP unit "glory" x2 content_part
 #1488812 6 glory | G1391 N-DSF unit "glory" x2 content_part

## 1Cor 16:3 (1Cor.16.3)
And when I arrive, I will send those whom you accredit by letter to carry your gift to Jerusalem.
 #1483743 0 And | G1161 CONJ
 #1483744 1 when | G3752 CONJ
 #1483745 2 arrive | G3854 V-2ADS-1S
*#1483746 3 will | G1437 COND
 #1483747 4 send | G3992 V-FAI-1S
 #1483748 5 those | G3778 D-APM
 #1483749 6 whom | G3739 R-APM
 #1483750 7 accredit | G1381 V-AAS-2P
 #1483751 8 by | G1223 PREP
 #1483752 9 letter | G1992 N-GPF
 #1483753 10 carry | G0667 V-2AAN
 #1483754 11 your | G5216 P-2GP
 #1483755 12 gift | G5485 N-ASF
 #1483756 13 to | G1519 PREP
 #1483757 14 Jerusalem | G2419 N-ASF-L

## Psa 37:18 (Ps.37.18)
The Lord knows the days of the blameless, and their heritage will remain forever;
 #1266501 0 Lord | H3068G HNpt party=divine
 #1266502 1 knows | H3045 HVqrmsa
 #1266503 2 days | H3117G HNcmpc
 #1266504 3 blameless | H8549H HAampa
 #1266505 4 heritage | H5159 HNcfsc unit "heritage" x2 head
 #1266506 4 and | H9002 HC unit "heritage" x2 prefix
*#1266507 5 will | H1961 HVqi3fs
 #1266508 6 forever | H5769G HNcmsa unit "forever" x3 head
 #1266509 6 to/for | H9005 HR unit "forever" x3 prefix
 #1266510 6 their | H9028 HSp3mp unit "forever" x3 suffix

## Eze 33:33 (Ezek.33.33)
When this comes —and come it will!— then they will know that a prophet has been among them.”
 #1368389 0 When | H9003 HR
 #1368390 1 comes | H0935G HVqcc unit "comes" x2 head
 #1368391 1 and | H9002 HC unit "comes" x2 prefix
 #1368392 2 come | H0935G HVqrfsa
*#1368393 3 will | H2009 HTj unit "will" x2 head
 #1368394 3 she | H9044 HSp3fs unit "will" x2 suffix
 #1368395 4 know | H3045 HVqq3cp
 #1368396 5 that | H3588A HTc
 #1368397 6 prophet | H5030 HNcmsa
 #1368398 7 among | H8432 HNcmsc unit "among" x4 content_part
 #1368399 7 in/on/with | H9003 HR unit "among" x4 prefix
 #1368400 7 their | H9028 HSp3mp unit "among" x4 suffix
 #1368401 7 among | H1961 HVqp3ms unit "among" x4 content_part

## Jer 16:12 (Jer.16.12)
and because you have done worse than your fathers, for behold, every one of you follows his stubborn, evil will, refusing to listen to me.
 #1340983 0 done | H6213A HVqcc unit "done" x2 head
 #1340984 0 to/for | H9005 HR unit "done" x2 prefix
 #1340985 1 worse | H7489A HVhp2mp unit "worse" x3 content_part
 #1340986 1 worse | H0859D HPp2mp unit "worse" x3 content_part
 #1340987 1 and | H9002 HC unit "worse" x3 prefix
 #1340988 2 fathers | H0001G HNcfpc unit "fathers" x2 head
 #1340989 2 from | H9006 HR unit "fathers" x2 prefix
 #1340990 3 behold | H2005 HTj unit "behold" x3 head
 #1340991 3 and | H9002 HC unit "behold" x3 prefix
 #1340992 3 your | H9026 HSp2mp unit "behold" x3 suffix
 #1340993 4 one | H0376I HNcmsa
 #1340994 5 follows | H1980N HVqrmpa unit "follows" x3 content_part
 #1340995 5 you | H9046 HSp2mp unit "follows" x3 suffix
 #1340996 5 follows | H0310A HAcmpc unit "follows" x3 content_part
 #1340997 6 stubborn | H8307 HNcfsc
 #1340998 7 evil | H7451H HAamsa unit "evil" x3 head
 #1340999 7 [the] | H9009 HTd unit "evil" x3 prefix
 #1341000 7 his | H9023 HSp3ms unit "evil" x3 suffix
*#1341001 8 will | H3820A HNcmsc
 #1341002 9 listen | H8085H HVqcc unit "listen" x3 content_part
 #1341003 9 listen | H1115 HNcbsa unit "listen" x3 content_part
 #1341004 9 to/for | H9005 HR unit "listen" x3 prefix
 #1341005 10 to | H0413 HRd
 #1341006 11 me | H9030 HSp1bs

## Luk 13:30 (Luke.13.30)
And behold, some are last who will be first, and some are first who will be last.”
 #1440158 0 And | G2532 CONJ
 #1440159 1 behold | G2400 INJ
 #1440160 2 are | G1526 V-PAI-3P
 #1440161 3 last | G2078 A-NPM
*#1440162 4 will | G3739 R-NPM
 #1440163 5 be | G1510
 #1440164 6 first | G4413G A-NPM
 #1440165 7 and | G2532 CONJ
 #1440166 8 are | G1526 V-PAI-3P
 #1440167 9 first | G4413G A-NPM
 #1440168 10 who | G3739 R-NPM
 #1440169 11 be | G1510
 #1440170 12 last | G2078 A-NPM

## Jam 1:12 (Jas.1.12)
Blessed is the man who remains steadfast under trial, for when he has stood the test he will receive the crown of life, which God has promised to those who love him.
 #1506967 0 Blessed | G3107 A-NSM
 #1506968 1 man | G0435G N-NSM party=human
 #1506969 2 who | G3739 R-NSM
 #1506970 3 steadfast | G5278 V-PAI-3S
 #1506971 4 trial | G3986H N-ASM
 #1506972 5 for | G3754H CONJ
 #1506973 6 stood the test | G1384 A-NSM
*#1506974 7 will | G1096 V-2ADP-NSM
 #1506975 8 receive | G2983 V-FDI-3S
 #1506976 9 crown | G4735 N-ASM
 #1506977 10 life | G2222 N-GSF
 #1506978 11 which | G3739 R-ASM
 #1506979 12 promised | G1861 V-ADI-3S
 #1506980 13 love | G0025 V-PAP-DPM
 #1506981 14 him | G0846 P-ASM

## Exo 10:14 (Exod.10.14)
The locusts came up over all the land of Egypt and settled on the whole country of Egypt, such a dense swarm of locusts as had never been before, nor ever will be again.
 #1019927 0 locusts | H0697 HNcmsa unit "locusts" x2 head
 #1019928 0 [the] | H9009 HTd unit "locusts" x2 prefix
 #1019929 1 came up | H5927G HVqw3ms
 #1019930 2 over | H5921A HR
 #1019931 3 all | H3605 HNcmsc
 #1019932 4 land | H0776G HNcfsc
 #1019933 5 Egypt | H4714G HNpl
 #1019934 6 settled | H5117 HVqw3ms
 #1019935 7 whole | H3605 HNcmsc unit "whole" x2 head
 #1019936 7 in/on/with | H9003 HR unit "whole" x2 prefix
 #1019937 8 country | H1366H HNcmsc
 #1019938 9 Egypt | H4714G HNpl
 #1019939 10 dense | H3966 HAcmsa
 #1019940 11 swarm | H3515 HAamsa
 #1019941 12 locusts | H0697 HNcmsa
 #1019942 13 as | H3651C HD unit "as" x2 content_part
 #1019943 13 as | H1961 HVqp3ms unit "as" x2 content_part
 #1019944 14 never | H3808 HTn NEGATOR unit "never" x2 head
 #1019945 14 his | H9023 HSp3ms unit "never" x2 suffix
 #1019946 15 before | H6440G HNcmpc unit "before" x2 head
 #1019947 15 to/for | H9005 HR unit "before" x2 prefix
 #1019948 16 nor | H3808 HTn NEGATOR unit "nor" x2 head
 #1019949 16 him | H9033 HSp3ms unit "nor" x2 suffix
*#1019950 17 will | H0310A HAcmpc unit "will" x4 content_part
 #1019951 17 and | H9002 HC unit "will" x4 prefix
*#1019952 17 will | H3644G HRd unit "will" x4 content_part
 #1019953 17 him | H9033 HSp3ms unit "will" x4 suffix
 #1019954 18 be | H1961 HVqi3ms
 #1019955 19 again | H3651C HD

## Joh 6:45 (John.6.45)
It is written in the Prophets, ‘ And they will all be taught by God.’ Everyone who has heard and learned from the Father comes to me —
 #1456160 0 is | G1510 V-PAI-3S
 #1456161 1 written | G1125 V-RPP-NSN
 #1456162 2 in | G1722 PREP
 #1456163 3 Prophets | G4396 N-DPM
 #1456164 4 And | G2532 CONJ
*#1456165 5 will | G1510 V-FDI-3P
 #1456166 6 all | G3956 A-NPM
 #1456167 7 taught | G1318 A-NPM
 #1456168 8 God | G2316 N-GSM-T party=divine
 #1456169 9 Everyone | G3956 A-NSM
 #1456170 10 heard | G0191 V-AAP-NSM
 #1456171 11 and | G2532 CONJ
 #1456172 12 learned | G3129 V-2AAP-NSM
 #1456173 13 from | G3844 PREP
 #1456174 14 Father | G3962 N-GSM-T
 #1456175 15 comes | G2064 V-PNI-3S
 #1456176 16 to | G4314 PREP
 #1456177 17 me | G3165 P-1AS

## Rom 9:20 (Rom.9.20)
But who are you, O man, to answer back to God? Will what is molded say to its molder, “ Why have you made me like this?”
 #1479161 0 But | G3304 PRT
 #1479162 1 who | G5101 I-NSM
 #1479163 2 are | G1510 V-PAI-2S
 #1479164 3 you | G4771 P-2NS
 #1479165 4 O | G5599 INJ
 #1479166 5 man | G0444 N-VSM party=human
 #1479167 6 answer back | G0470 V-PNP-NSM
 #1479168 7 God | G2316 N-DSM-T party=divine
*#1479169 8 Will | G3361 PRT-N NEGATOR
 #1479170 9 molded | G4110 N-NSN
 #1479171 10 say | G4483 V-FAI-3S
 #1479172 11 molder | G4111 V-AAP-DSM
 #1479173 12 Why | G5101 I-ASN
 #1479174 13 made | G4160H V-AAI-2S
 #1479175 14 me | G3165 P-1AS
 #1479176 15 this | G3779 ADV

## Heb 2:13 (Heb.2.13)
And again, “ I will put my trust in him.” And again, “ Behold, I and the children God has given me.”
 #1504895 0 And | G2532 CONJ
 #1504896 1 again | G3825 ADV
 #1504897 2 I | G1473 P-1NS
*#1504898 3 will | G1510 V-FDI-1S
 #1504899 4 trust | G3982 V-2RAP-NSM
 #1504900 5 in | G1909 PREP
 #1504901 6 him | G0846 P-DSM
 #1504902 7 And | G2532 CONJ
 #1504903 8 again | G3825 ADV
 #1504904 9 Behold | G2400 INJ
 #1504905 10 I | G1473 P-1NS
 #1504906 11 and | G2532 CONJ
 #1504907 12 children | G3813 N-NPN
 #1504908 13 God | G2316 N-NSM-T party=divine
 #1504909 14 given | G1325 V-AAI-3S
 #1504910 15 me | G3427 P-1DS

## Rev 22:5 (Rev.22.5)
And night will be no more. They will need no light of lamp or sun, for the Lord God will be their light, and they will reign forever and ever.
 #1517456 0 And | G2532 CONJ
 #1517457 1 night | G3571 N-NSF
 #1517458 2 be | G1510 V-FDI-3S
 #1517459 3 no | G3756 PRT-N NEGATOR
 #1517460 4 more | G2089 ADV
 #1517461 5 They | G2532 CONJ
*#1517462 6 will | G2192 V-PAI-3P
 #1517463 7 need | G5532 N-ASF
 #1517464 8 no | G3756 PRT-N NEGATOR
 #1517465 9 light | G5457 N-GSN
 #1517466 10 lamp | G3088 N-GSM
 #1517467 11 or | G2532 CONJ
 #1517468 12 sun | G5457 N-GSN unit "sun" x2 content_part
 #1517469 12 sun | G2246 N-GSM unit "sun" x2 content_part
 #1517470 13 for | G3754G CONJ
 #1517471 14 Lord | G2962G N-NSM-T party=divine
 #1517472 15 God | G2316 N-NSM-T party=divine
 #1517473 16 their | G0846 P-APM
 #1517474 17 light | G5461 V-FAI-3S
 #1517475 18 and | G2532 CONJ
 #1517476 19 reign | G0936 V-FAI-3P
 #1517477 20 forever | G0165G N-APM
 #1517478 21 ever | G0165G N-GPM

## Isa 1:19 (Isa.1.19)
If you are willing and obedient, you shall eat the good of the land;
 #1311922 0 If | H0518A HTc
*#1311923 1 willing | H0014 HVqi2mp
 #1311924 2 obedient | H8085H HVqq2mp
 #1311925 3 eat | H0398 HVqi2mp
 #1311926 4 good | H2898 HNcmsc
 #1311927 5 land | H0776G HNcfsa unit "land" x2 head
 #1311928 5 [the] | H9009 HTd unit "land" x2 prefix

## Ezr 7:18 (Ezra.7.18)
Whatever seems good to you and your brothers to do with the rest of the silver and gold, you may do, according to the will of your God.
 #1221710 0 Whatever | H4101 APi unit "Whatever" x2 head
 #1221711 0 and | H9002 AC unit "Whatever" x2 prefix
 #1221712 1 seems | H1768 AC
 #1221713 2 good | H3191 AVqi3ms unit "good" x2 head
 #1221714 2 your | H9021 ASp2ms unit "good" x2 suffix
 #1221715 3 to | H5922 AR
 #1221716 4 brothers | H0252 ANcmpc party=human unit "brothers" x4 content_part
 #1221717 4 you | H9031 ASp2ms unit "brothers" x4 suffix
 #1221718 4 brothers | H5922 AR unit "brothers" x4 content_part
 #1221719 4 and | H9002 AC unit "brothers" x4 prefix
 #1221720 5 do | H5648 AVqcc unit "do" x2 head
 #1221721 5 to/for | H9005 AR unit "do" x2 prefix
 #1221722 6 rest | H7606 ANcbsc unit "rest" x2 head
 #1221723 6 in/on/with | H9003 AR unit "rest" x2 prefix
 #1221724 7 silver | H3702 ANcbsd unit "silver" x2 head
 #1221725 7 [the] | H9010 ATa unit "silver" x2 prefix
 #1221726 8 gold | H1722 ANcbsd unit "gold" x3 head
 #1221727 8 and | H9002 AC unit "gold" x3 prefix
 #1221728 8 [the] | H9010 ATa unit "gold" x3 prefix
 #1221729 9 do | H5648 AVqi2mp unit "do" x2 head
 #1221730 9 your | H9026 ASp2mp unit "do" x2 suffix
*#1221731 10 will | H7470 ANcfsc unit "will" x2 head
 #1221732 10 like/as | H9004 AR unit "will" x2 prefix
 #1221733 11 God | H0426 ANcbsc

## Mat 26:41 (Matt.26.41)
Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
 #1415865 0 Watch | G1127 V-PAM-2P
 #1415866 1 and | G2532 CONJ
 #1415867 2 pray | G4336 V-PNM-2P
 #1415868 3 that | G3363 CONJ
 #1415869 4 not | G3363 CONJ
 #1415870 5 enter | G1525 V-2AAS-2P
 #1415871 6 into | G1519 PREP
 #1415872 7 temptation | G3986G N-ASM
 #1415873 8 spirit | G4151G N-NSN
 #1415874 9 indeed | G3303 PRT
*#1415875 10 willing | G4289 A-NSN
 #1415876 11 but | G1161 CONJ
 #1415877 12 flesh | G4561 N-NSF
 #1415878 13 weak | G0772G A-NSF

## Mar 14:38 (Mark.14.38)
Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak.”
 #1427189 0 Watch | G1127 V-PAM-2P
 #1427190 1 and | G2532 CONJ
 #1427191 2 pray | G4336 V-PNM-2P
 #1427192 3 that | G3363 CONJ
 #1427193 4 enter | G1525 V-2AAS-2P
 #1427194 5 into | G1519 PREP
 #1427195 6 temptation | G3986G N-ASM
 #1427196 7 spirit | G4151G N-NSN
 #1427197 8 indeed | G3303 PRT
*#1427198 9 willing | G4289 A-NSN
 #1427199 10 but | G1161 CONJ
 #1427200 11 flesh | G4561 N-NSF
 #1427201 12 weak | G0772G A-NSF

## Rom 8:13 (Rom.8.13)
For if you live according to the flesh you will die, but if by the Spirit you put to death the deeds of the body, you will live.
 #1479707 0 For | G1063 CONJ
 #1479708 1 if | G1487G COND
 #1479709 2 live | G2198 V-PAI-2P
 #1479710 3 according to | G2596 PREP
 #1479711 4 flesh | G4561 N-ASF
*#1479712 5 will | G3195 V-PAI-2P
 #1479713 6 die | G0599 V-PAN
 #1479714 7 but | G1161 CONJ
 #1479715 8 if | G1487G COND
 #1479716 9 Spirit | G4151G N-DSN
 #1479717 10 put to death | G2289 V-PAI-2P
 #1479718 11 deeds | G4234 N-APF
 #1479719 12 body | G4983 N-GSN
 #1479720 13 live | G2198 V-FDI-2P

## Gen 24:8 (Gen.24.8)
But if the woman is not willing to follow you, then you will be free from this oath of mine; only you must not take my son back there.”
 #1000359 0 woman | H0802G HNcfsa party=human unit "woman" x2 head
 #1000360 0 [the] | H9009 HTd unit "woman" x2 prefix
 #1000361 1 not | H3808 HTn NEGATOR
*#1000362 2 willing | H0014 HVqi3fs unit "willing" x3 content_part
*#1000363 2 willing | H0518A HTc unit "willing" x3 content_part
 #1000364 2 and | H9002 HC unit "willing" x3 prefix
 #1000365 3 follow | H1980N HVqcc unit "follow" x2 head
 #1000366 3 to/for | H9005 HR unit "follow" x2 prefix
 #1000367 4 you | H0310A HAcmpc
 #1000368 5 free | H5352 HVNq2ms unit "free" x2 head
 #1000369 5 you | H9031 HSp2ms unit "free" x2 suffix
 #1000370 6 oath | H7621 HNcfsc unit "oath" x2 head
 #1000371 6 from | H9006 HR unit "oath" x2 prefix
 #1000372 7 not | H3808 HTn NEGATOR
 #1000373 8 take | H7725G HVhj2ms unit "take" x2 head
 #1000374 8 my | H9020 HSp1bs unit "take" x2 suffix
 #1000375 9 son | H1121A HNcmsc unit "son" x5 content_part
 #1000376 9 my | H9020 HSp1bs unit "son" x5 suffix
 #1000377 9 son | H2063 HTm unit "son" x5 content_part
 #1000378 9 son | H7535 HD unit "son" x5 content_part
 #1000379 9 son | H0853 HTo unit "son" x5 content_part
 #1000380 10 there | H8033G HD unit "there" x2 head
 #1000381 10 [to] | H9011 HSd unit "there" x2 suffix

## 2Cor 11:15 (2Cor.11.15)
So it is no surprise if his servants, also, disguise themselves as servants of righteousness. Their end will correspond to their deeds.
 #1489395 0 So | G3767 CONJ
 #1489396 1 is | G1487M COND unit "is" x2 content_part
 #1489397 1 is | G2532 CONJ unit "is" x2 content_part
 #1489398 2 no | G3756 PRT-N NEGATOR
 #1489399 3 surprise | G3173 A-NSN
 #1489400 4 if | G1487M COND
 #1489401 5 his | G0846 P-GSM
 #1489402 6 servants | G1249 N-NPM
 #1489403 7 disguise | G3345 V-PMI-3P
 #1489404 8 as | G5613 PRT
 #1489405 9 servants | G1249 N-NPM
 #1489406 10 righteousness | G1343 N-GSF
 #1489407 11 Their | G3739 R-GPM
 #1489408 12 end | G5056 N-NSN
*#1489409 13 will | G1510 V-FDI-3S
 #1489410 14 correspond | G2596 PREP
 #1489411 15 their | G0846 P-GPM
 #1489412 16 deeds | G2041 N-APN

## 2Sa 6:10 (2Sam.6.10)
So David was not willing to take the ark of the Lord into the city of David. But David took it aside to the house of Obed-edom the Gittite.
 #1149404 0 David | H1732 HNpm party=human
 #1149405 1 not | H3808 HTn NEGATOR
*#1149406 2 willing | H0014 HVqp3ms unit "willing" x2 head
 #1149407 2 and | H9002 HC unit "willing" x2 prefix
 #1149408 3 take | H5493G HVhcc unit "take" x2 head
 #1149409 3 to/for | H9005 HR unit "take" x2 prefix
 #1149410 4 ark | H0727 HNcmsc unit "ark" x4 content_part
 #1149411 4 ark | H0413 HRd unit "ark" x4 content_part
 #1149412 4 him | H9033 HSp3ms unit "ark" x4 suffix
 #1149413 4 ark | H0853 HTo unit "ark" x4 content_part
 #1149414 5 Lord | H3068G HNpt party=divine
 #1149415 6 city | H5892B HNcfsc unit "city" x2 content_part
 #1149416 6 city | H5921A HR unit "city" x2 content_part
 #1149417 7 David | H1732 HNpm party=human
 #1149418 8 David | H1732 HNpm party=human unit "David" x2 head
 #1149419 8 him | H9033 HSp3ms unit "David" x2 suffix
 #1149420 9 took it aside | H5186 HVhw3ms
 #1149421 10 house | H1004B HNcmsc
 #1149422 11 Obed-edom | H5654 HNpm party=human
 #1149423 12 Gittite | H1663 HNgmsa unit "Gittite" x2 head
 #1149424 12 [the] | H9009 HTd unit "Gittite" x2 prefix

## Mat 24:39 (Matt.24.39)
and they were unaware until the flood came and swept them all away, so will be the coming of the Son of Man.
 #1416309 0 and | G2532 CONJ
 #1416310 1 unaware | G1097 V-2AAI-3P unit "unaware" x2 content_part
 #1416311 1 unaware | G3756 PRT-N NEGATOR unit "unaware" x2 content_part
 #1416312 2 until | G2193 PREP
 #1416313 3 flood | G2627 N-NSM
 #1416314 4 came | G2064 V-2AAI-3S
 #1416315 5 and | G2532 CONJ
 #1416316 6 all | G0537 A-APM
 #1416317 7 away | G0142 V-AAI-3S
 #1416318 8 so | G3779 ADV
*#1416319 9 will | G1510 V-FDI-3S
 #1416320 10 coming | G3952 N-NSF
 #1416321 11 Son | G5207 N-GSM-T
 #1416322 12 Man | G0444 N-GSM-T party=human

## Judg 5:2 (Judg.5.2)
“That the leaders took the lead in Israel, that the people offered themselves willingly, bless the Lord!
 #1113448 0 leaders | H6546 HNcfpa
 #1113449 1 lead | H6544A HVqcc unit "lead" x2 head
 #1113450 1 in/on/with | H9003 HR unit "lead" x2 prefix
 #1113451 2 Israel | H3478 HNpl unit "Israel" x2 head
 #1113452 2 in/on/with | H9003 HR unit "Israel" x2 prefix
 #1113453 3 people | H5971A HNcmsa
*#1113454 4 willingly | H5068 HVtcc unit "willingly" x2 head
 #1113455 4 in/on/with | H9003 HR unit "willingly" x2 prefix
 #1113456 5 bless | H1288 HVpv2mp
 #1113457 6 Lord | H3068G HNpt party=divine

## Exo 35:22 (Exod.35.22)
So they came, both men and women. All who were of a willing heart brought brooches and earrings and signet rings and armlets, all sorts of gold objects, every man dedicating an offering of gold to the Lord.
 #1024819 0 came | H0935G HVqw3mp
 #1024820 1 both | H5921A HR
 #1024821 2 men | H0582 HNcmpa party=human unit "men" x2 head
 #1024822 2 [the] | H9009 HTd unit "men" x2 prefix
 #1024823 3 women | H0802G HNcmpa party=human unit "women" x2 head
 #1024824 3 [the] | H9009 HTd unit "women" x2 prefix
 #1024825 4 All | H3605 HNcmsa
*#1024826 5 willing | H5081G HNcmsc
 #1024827 6 heart | H3820A HNcmsa
 #1024828 7 brought | H0935P HVhp3cp
 #1024829 8 brooches | H2397 HNcmsa
 #1024830 9 earrings | H5141 HNcmsa unit "earrings" x2 head
 #1024831 9 and | H9002 HC unit "earrings" x2 prefix
 #1024832 10 signet rings | H2885 HNcfsa unit "signet rings" x2 head
 #1024833 10 and | H9002 HC unit "signet rings" x2 prefix
 #1024834 11 armlets | H3558 HNcmsa unit "armlets" x2 head
 #1024835 11 and | H9002 HC unit "armlets" x2 prefix
 #1024836 12 all | H3605 HNcmsc
 #1024837 13 sorts | H3627 HNcmsc
 #1024838 14 gold objects | H2091 HNcmsa
 #1024839 15 every | H3605 HNcmsc
 #1024840 16 man | H0376G HNcmsa party=human unit "man" x2 head
 #1024841 16 and | H9002 HC unit "man" x2 prefix
 #1024842 17 dedicating | H5130B HVhp3ms unit "dedicating" x2 content_part
 #1024843 17 dedicating | H0834A HTr unit "dedicating" x2 content_part
 #1024844 18 offering | H8573 HNcfsc
 #1024845 19 gold | H2091 HNcmsa
 #1024846 20 Lord | H3068G HNpt party=divine unit "Lord" x2 head
 #1024847 20 to/for | H9005 HR unit "Lord" x2 prefix

## Judg 5:9 (Judg.5.9)
My heart goes out to the commanders of Israel who offered themselves willingly among the people. Bless the Lord.
 #1113553 0 heart | H3820A HNcmsc
 #1113554 1 commanders | H2710 HVqrmpc unit "commanders" x3 head
 #1113555 1 to/for | H9005 HR unit "commanders" x3 prefix
 #1113556 1 my | H9020 HSp1bs unit "commanders" x3 suffix
 #1113557 2 Israel | H3478 HNpl
*#1113558 3 willingly | H5068 HVtrmpa unit "willingly" x2 head
 #1113559 3 [the] | H9009 HTd unit "willingly" x2 prefix
 #1113560 4 people | H5971A HNcmsa unit "people" x2 head
 #1113561 4 in/on/with | H9003 HRd unit "people" x2 prefix
 #1113562 5 Bless | H1288 HVpv2mp
 #1113563 6 Lord | H3068G HNpt party=divine

## Job 1:11 (Job.1.11)
But stretch out your hand and touch all that he has, and he will curse you to your face.”
 #1244728 0 But | H0199 HD unit "But" x2 head
 #1244729 0 and | H9002 HC unit "But" x2 prefix
 #1244730 1 stretch | H7971K HVqv2ms
 #1244731 2 hand | H3027G HNcbsc unit "hand" x2 content_part
 #1244732 2 hand | H4994 HTj unit "hand" x2 content_part
 #1244733 3 touch | H5060 HVqv2ms unit "touch" x2 head
 #1244734 3 your | H9021 HSp2ms unit "touch" x2 suffix
 #1244735 4 all | H3605 HNcmsa unit "all" x2 head
 #1244736 4 in/on/with | H9003 HR unit "all" x2 prefix
 #1244737 5 that | H0834A HTr
*#1244738 6 will | H3808 HTn NEGATOR unit "will" x4 content_part
 #1244739 6 to/for | H9005 HR unit "will" x4 prefix
 #1244740 6 him | H9033 HSp3ms unit "will" x4 suffix
*#1244741 6 will | H0518I HTc unit "will" x4 content_part
 #1244742 7 curse | H1288 HVpi3ms unit "curse" x2 head
 #1244743 7 your | H9021 HSp2ms unit "curse" x2 suffix
 #1244744 8 you | H9031 HSp2ms
 #1244745 9 face | H6440H HNcmpc unit "face" x2 content_part
 #1244746 9 face | H5921A HR unit "face" x2 content_part

EXISTING OBSERVATIONS (nature evidence or unmarked) on this part's occurrences:
#12495 [strand-reading/key-statement/UNMARKED, older] The willing heart and spirit (nādîb): "Whoever is of a generous heart, let him bring" (Exo 35:5); "All who were of a willing heart brought" (Exo 35:22), after "everyone whose heart stirred him" (35:21); after consecration, "all who were of a willing heart brought burnt offerings" (2Ch 29:31); with God's plan for the temple, "with you in all the work will be every willing man who has skill" (1Ch 28:21); and asked of God, "uphold me with a willing spirit" (Psa 51:12).
    nodes here: #1024826 #1263225 #1205253; 2 elsewhere
#12496 [strand-reading/key-statement/UNMARKED, older] What God offered and was refused was good: the land, "Yet you would not go up, but rebelled" (Deu 1:26); rest, "This is rest; give rest to the weary," "yet they would not hear" (Isa 28:12); "In returning and rest you shall be saved" "But you were unwilling" (Isa 30:15), with their own plan, "We will flee upon horses" (30:16); "children unwilling to hear the instruction of the Lord" (Isa 30:9); "Israel would not submit to me" (Psa 81:11), "So I gave them over to their stubborn hearts, to follow their own counsels" (81:12); "would have none of my reproof" (Pro 1:25), "would have none of my counsel" (Pro 1:30); "whose law they would not obey" (Isa 42:24); "will not listen to me" (Lev 26:21); "not willing to listen to me: because all the house of Israel have a hard forehead and a stubborn heart" (Eze 3:7); "they rebelled against me and were not willing to listen to me" (Eze 20:8). Once the will is invited with if: "If you are willing and obedient, you shall eat the good of the land" (Isa 1:19).
    nodes here: #1311923 #1030583 #1364631 #1348483; 8 elsewhere
#12501 [strand-reading/key-statement/UNMARKED, older] A refusal from inside a feeling: fear, "David was afraid of the Lord that day" and "was not willing to take the ark of the Lord into the city of David" (2Sa 6:9-10), until "it was told King David, The Lord has blessed the household of Obed-edom" (6:12); grief, the elders came "to raise him from the ground, but he would not, nor did he eat food with them" (2Sa 12:17); jealousy, "He will accept no compensation; he will refuse though you multiply gifts" (Pro 6:35).
    nodes here: #1149406; 2 elsewhere
#16249 [prior-capture/statement/UNMARKED, older] The flesh prays: "In the days of his flesh, Jesus offered up prayers and supplications, with loud cries and tears" (Heb 5:7); "Watch and pray … The spirit indeed is willing, but the flesh is weak" (Mat 26:41; Mar 14:38) [H1]; "O you who hear prayer, to you shall all flesh come" (Psa 65:2)
    nodes here: #1415865 #1415867 #1415873 #1415875 #1415877 #1415878 #1427189 #1427191 #1427196 #1427198 #1427200 #1427201 #1415873 #1415873 #1415873 #1415877 #1415877 #1415877 #1427196 #1427196 #1427196 #1427200 #1427200 #1427200; 11 elsewhere
#16404 [prior-capture/statement/UNMARKED, older] Temptation: "Watch and pray that you may not enter into temptation. The spirit indeed is willing, but the flesh is weak" (Mat 26:41; Mar 14:38) [H1]; "Jesus was led up by the Spirit into the wilderness to be tempted" (Mat 4:1) [D2]; "restore him in a spirit of gentleness. Keep watch on yourself, lest you too be tempted" (Gal 6:1) [X]; "my condition [*my flesh*] was a trial to you" (Gal 4:14)
    nodes here: #1415865 #1415867 #1415873 #1415875 #1415877 #1415878 #1427189 #1427191 #1427196 #1427198 #1427200 #1427201 #1415873 #1415873 #1415873 #1415873 #1415877 #1415877 #1415877 #1415877 #1427196 #1427196 #1427196 #1427196 #1427200 #1427200 #1427200 #1427200; 8 elsewhere
#16721 [prior-capture/statement/UNMARKED, older] 10.4 Willing heart and willing spirit (R4): "Whoever is of a generous heart" (Exo 35:5); "all who were of a willing heart" (Exo 35:22; 2Ch 29:31); "uphold me with a willing spirit" (Psa 51:12) [H1]
    nodes here: #1024826 #1024827 #1205253 #1205254 #1263223 #1263225 #1263226 #1263226; 2 elsewhere
#17146 [prior-capture/statement/UNMARKED, older] 9.1 The stubbornness of the heart (*šerîrût lēv*): "I shall be safe, though I walk in the stubbornness of my heart" (Deu 29:19) — the heart blessing itself; "So I gave them over to their stubborn hearts, to follow their own counsels" (Psa 81:12); "everyone walked in the stubbornness of his evil heart" (Jer 11:8); "walked in their own counsels and the stubbornness of their evil hearts, and went backward and not forward" (Jer 7:24); "who … stubbornly follow their own heart and have gone after other gods" (Jer 13:10; 9:14); "every one of you follows his stubborn, evil will [*heart*], refusing to listen to me" (Jer 16:12); "We will follow our own plans, and will every one act according to the stubbornness of his evil heart" (Jer 18:12); "to everyone who stubbornly follows his own heart, they say, 'No disaster shall come upon you'" (Jer 23:17)
    nodes here: #1340997 #1340998 #1341001 #1341002; 25 elsewhere
#17677 [prior-capture/statement/evidence, older] Knowing it.: *"If anyone's will is to do God's will, he will know whether the teaching is from God"* (Joh 7:17). The willing comes first, and the knowing follows it.; Paul was *"appointed … to know his will"* (Act 22:14), and was told the next moment *"why do you wait?"* (22:16).; *"Do not be foolish, but understand what the will of the Lord is"* (Eph 5:17), with *"be filled with the Spirit"* (5:18).; Knowing can stand without doing: *"you … know his will and approve what is excellent"* (Rom 2:18), said to one who *"boast[s] in God"* (2:17) and teaches others (2:19–21).; The servant *"who knew his master's will but did not get ready or act according to his will"* is beaten more than the one who did not know (Luk 12:47–48).
    nodes here: #1454813 #1454816 #1454817 #1464591 #1464593 #1492761 #1492763 #1492765 #1478280 #1478281 #1478283 #1439637 #1439639 #1439642 #1439650 #1439637; 3 elsewhere
#17680 [prior-capture/statement/UNMARKED, older] Suffering inside it: *"it is better to suffer for doing good, if that should be God's will"* (1Pe 3:17), followed by *"For Christ also suffered"* (3:18).
    nodes here: #1508490 #1508491 #1508492 #1508494 #1508495 #1508490 #1508492; 1 elsewhere
#17681 [prior-capture/statement/UNMARKED, older] Endurance to the end of it: *"you have need of endurance, so that when you have done the will of God you may receive what is promised"* (Heb 10:36).
    nodes here: #1503999 #1504002
#17682 [prior-capture/statement/UNMARKED, older] Who does it, and who is related by it.: *"whoever does the will of my Father in heaven is my brother and sister and mother"* (Mat 12:50; Mar 3:35). It is said with his hand stretched toward his disciples, while his family stands outside.; *"if anyone is a worshiper of God and does his will, God listens to him"* (Joh 9:31). The man born blind says it against those who said *"we do not know where he comes from"* (9:29).
    nodes here: #1413808 #1425749 #1450823 #1450833 #1450837 #1450833; 2 elsewhere
#17690 [prior-capture/statement/UNMARKED, older] Prayed for: *"always in my prayers, asking that somehow by God's will I may now at last succeed in coming to you. For I long to see you"* (Rom 1:10–11). *"strive together with me in your prayers … so that by God's will I may come to you with joy"* (15:30, 32).
    nodes here: #1478266 #1478267 #1478272 #1478147 #1478152; 2 elsewhere
#17694 [prior-capture/statement/UNMARKED, older] The gathering refused. *"O Jerusalem, Jerusalem, the city that kills the prophets and stones those who are sent to it! How often would I have gathered your children together as a hen gathers her brood under her wings, and you were not willing!"* (Mat 23:37; Luk 13:34).; His will and theirs use one verb: "would I" and "you were not willing".; The picture is a hen gathering. The result: *"your house is left to you desolate"* (23:38).; The door is left open: *"until you say, 'Blessed is he who comes in the name of the Lord'"* (23:39).; Homes: 13.1 *Willing* for his will (A), and 10.7 *Willing*, *Refusing God refuses something good*, for "being gathered" (B).
    nodes here: #1413989 #1413996 #1414010 #1439718 #1439725 #1439738
#17704 [prior-capture/statement/UNMARKED, older] | 2Th 3:10 | A rule: not willing to work, not to eat. The act is work and support (not M-coded). | Forward to the M-code reading of work (no carrier). Not woven.
    nodes here: #1498254
#17720 [prior-capture/statement/UNMARKED, older] K Willing to receive a word | Mat 11:14; Act 17:11; 1Ti 1:15 | Willingness standing before hearing | 10.2, before *Perplexity*
    nodes here: #1413856; 1 elsewhere
#17726 [prior-capture/statement/UNMARKED, older] A4 God's will | Rev 4:11; 1Co 12:18; Col 1:27; Gal 1:4; 1Ti 2:4; Mat 18:14 | The Father's will said of creation and of people | 13.1 *Willing*: new paragraph
    nodes here: #1516585 #1491097 #1413824
#17746 [prior-capture/statement/UNMARKED, older] Change of character (#1919): The verb "want" carries several different faces in these verses: a will that wants the good and cannot do it (Rom 7); a will asked out by Jesus; a will made absolute; a will bent to a crowd; a will taken up and turned ("If anyone would be first"); a will that turns back toward slavery (Gal 4:9); Willing God's will comes before knowing it (Joh 7:17). The faces are woven as Ch 11 §4, *Whose will, and whether it can carry itself out*.
    nodes here: #1454813 #1454816
#17890 [prior-capture/statement/UNMARKED, older] 5:18 follows the love of money that is never satisfied (5:10), the rich man whose *"full stomach … will not let him sleep"* (5:12), and the man who *"all his days … eats in darkness in much vexation and sickness and anger"* (5:17).
    nodes here: #1439672
#17935 [prior-capture/statement/UNMARKED, older] Compare Isa 1:19, *"If you are willing and obedient, you shall eat the good of the land"*. Both put the will before a good with an "if".
    nodes here: #1311923 #1311924
#17948 [prior-capture/statement/UNMARKED, older] The Son's will.: *"so also the Son gives life to whom he will"* (Joh 5:21).; *"For I have come down from heaven, not to do my own will but the will of him who sent me. And this is the will of him who sent me, that I should lose nothing of all that he has given me"* (6:38–39). The Father's will has content: *"that everyone who looks on the Son and believes in him should have eternal life"* (6:40).
    nodes here: #1454838 #1454840 #1450558 #1450566 #1450571 #1454791 #1454799 #1454804 #1450560 #1454804
#19660 [prior-capture/statement/UNMARKED, older] The choice is laid out as an offer, with both outcomes (Isa 1:16–20). *"cease to do evil, learn to do good"*; *"willing"* or *"refuse"*; eat, or be eaten. In Isa 7:15 the right choice also ends in eating.
    nodes here: #1311923; 8 elsewhere
#19839 [prior-capture/statement/UNMARKED, older] Choosing has two sides: Refusing is itself choosing. The child *"knows how to refuse the evil and choose the good"* (Isa 7:15). The oracle around that verse shows refusing going both ways. Ahaz refuses the Lord's offer of a sign with pious words: *"I will not ask, and I will not put the Lord to the test"* (Isa 7:12). The people *"refused the waters of Shiloah that flow gently"* (8:6). The right refusing and the wrong refusing are set in one oracle, each with its own consequence.; Not answering is already choosing. *"when I called, you did not answer; when I spoke, you did not listen, but you did what was evil in my eyes and chose what I did not delight in"* (Isa 65:12; repeated in 66:4). The choosing of what the Lord does not delight in is where the not-listening ends up.; The choice is laid out with both its sides and both its ends: *"cease to do evil, learn to do good"*; *"If you are willing and obedient, you shall eat the good of the land"*; *"but if you refuse and rebel, you shall be eaten by the sword"* (Isa 1:16–20).
    nodes here: #1311923 #1311924; 26 elsewhere
#19872 [prior-capture/statement/UNMARKED, older] When the choice is right, the outcome reaches the inner being: *"His soul shall abide in well-being"* (Psa 25:13). "Well-being" is the same word as *"the good"* in *"choose the good"* (Isa 7:15). I read this as the good that is chosen becoming the place the soul lives.; *"The friendship of the Lord is for those who fear him"* (Psa 25:14). The upright are *"in his confidence"* (Pro 3:32), which is the same word.; *"I will … make them joyful in my house of prayer"* (Isa 56:7).; *"they rejoiced because of its encouragement"*, and Judas and Silas were *"sent off in peace"* (Act 15:31, 33).; Barzillai: *"the king kissed Barzillai and blessed him"* (2Sa 19:39).; The child who refuses the evil and chooses the good eats *"curds and honey"*, the food of *"everyone who is left in the land"* (Isa 7:15, 22). In the other oracle, *"If you are willing and obedient, you shall eat the good of the land"* (Isa 1:19).
    nodes here: #1311923 #1311924; 22 elsewhere
#20138 [prior-capture/statement/UNMARKED, older] The willing heart (*nāḏîḇ*, H5081G, 5 verses) is the will freely given: *"Whoever is of a generous heart, let him bring the Lord's contribution"* (Exo 35:5); *"All who were of a willing heart brought"* (Exo 35:22; also 2Ch 29:31; 1Ch 28:21); It is asked of God: *"uphold me with a willing spirit"* (Psa 51:12).; 10.7 *Setting the heart* already cites Exo 35:21, *"everyone whose heart stirred him, and everyone whose spirit moved him"*, the verse just before 35:22.
    nodes here: #1024826 #1024827 #1205253 #1205254 #1263223 #1263225 #1263226 #1263226; 2 elsewhere
#20155 [prior-capture/statement/UNMARKED, older] Fear: The armor-bearer *"would not, for he feared greatly"* (1Sa 31:4; 1Ch 10:4).; David *"was afraid of the Lord that day, and he said, 'How can the ark of the Lord come to me?' So David was not willing to take the ark"* (2Sa 6:9–10). Then *"it was told King David, 'The Lord has blessed the household of Obed-edom'"*, and *"David went and brought up the ark of God … with rejoicing"* (6:12). What David heard changed what he was willing to do.
    nodes here: #1149406 #1149408; 11 elsewhere
#20167 [prior-capture/statement/UNMARKED, older] Moved from inside: *"they came, everyone whose heart stirred him, and everyone whose spirit moved him"* (Exo 35:21), then *"All who were of a willing heart brought"* (35:22). Moses had said *"Whoever is of a generous heart, let him bring"* (35:5).
    nodes here: #1024826 #1024827; 2 elsewhere
#20213 [prior-capture/statement/UNMARKED, older] Fear. In the plan set, fear is mostly in the one plotted against (*"terror on every side"*, Psa 31:13). In the will set, fear stops the willing: the armor-bearer (1Sa 31:4); David and the ark (2Sa 6:9–10, changed by what he heard, 6:12); melted hearts (Deu 1:26–28). For 10.12.
    nodes here: #1149406; 2 elsewhere
#20220 [prior-capture/statement/UNMARKED, older] *nāḏîḇ* | a heart moved to give (Exo 35:22); a willing spirit asked of God (Psa 51:12) | Whether it rises in the person (*"whose heart stirred him"*) or is upheld by God (*"uphold me"*). Both are said
    nodes here: #1024826 #1024827 #1263223 #1263225 #1263226 #1263226
#24562 [layer-2/pairing/evidence, older] In Mat 26:41 and Mar 14:38 the negation sits in the conjunction hina me (G3363, that not) and reaches enter; the adjectives willing and weak that follow are predicates of spirit and flesh in the next clause and do not qualify temptation.
    nodes here: #1415872 #1427195 #1415875 #1415878 #1427198 #1427201; traces #24551
#24593 [layer-2/pairing/evidence, older] In Mat 26:41 and Mar 14:38 willing (prothumos), three words after temptation, is predicated of the spirit in the clause that follows the warning, set against the weak flesh by but; it does not qualify temptation.
    nodes here: #1415872 #1427195 #1415875 #1427198; traces #24551
