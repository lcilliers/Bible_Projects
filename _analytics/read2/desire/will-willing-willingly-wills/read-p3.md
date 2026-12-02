# read2 packet: desire / will; willing; willingly; wills -- steps 1.1 and 1.2 (the senses of the subgroup and what the Strong's codes say of them) -- part 3 of 5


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

AUTOMATIC SPLIT: the subgroup is over its caps (232 occurrences, 69 codes), so it is read in parts: one part holds whole meanings (the occurrences of a lettered code stay together) and a meaning too large for a part is cut in batches of verses. This part holds 42 of the 232 occurrences, on the codes G1013, G1014, G1242, G2106, G2307, G2308, G2309, G2532, G3195, G3361, G3739, H0014, H0413, H1288, H2654A, H2655, H2656, H5068, H5071, H5081G, H5921A, H6213A, H6310I, H7522, H7592; other occurrences in these verses are not yours to read in this part.
SUBGROUP 'will; willing; willingly; wills' -- definition so far: Choosing or consenting: the will, being ready, acting by consent, and willing as a verb. [judged from the meaning of the surfaces in context, packet 65, run RUN-20261130_101032_186-COLLECTIONBUILD]
surfaces: will; willing; willing to; willingly; wills
42 occurrences in 39 verses

CODES (lettered code | surfaces here | gloss (a label) | sense head):
- G1013 | will | plan | plan
- G1014 | will, wills | to plan | to plan
- G1242 | will | covenant | covenant
- G2106 | willing | to delight | to delight
- G2307 | will | will/desire | will/desire
- G2308 | will | will | will
- G2309 | will | to will/desire | to will/desire
- G2532 | will | and | and
- G3195 | will | to ensue | to ensue
- G3361 | will | not | not
- G3739 | will | which | which
- H0014 | willing | be willing | be willing
- H0413 | wills | to[wards] | to[wards]
- H1288 | will | to bless | to bless
- H2654A | will, willing | to delight in | to delight in
- H2655 | willing | delighting | delighting
- H2656 | willing | pleasure | pleasure
- H5068 | willingly | be willing | be willing
- H5071 | willingly | freewill offering | freewill offering
- H5081G | willing | noble: willing | willing
- H5921A | will | upon | upon
- H6213A | will | to make: do | do/perform
- H6310I | will | lip: word | word/command
- H7522 | will, wills | acceptance | acceptance
- H7592 | will | to ask | to ask

DIFFERING SURFACES: these codes carry different surfaces within the subgroup; the lexicon is given for them only. State why the surfaces differ.
- G1014 surfaces ['will', 'wills']; meaning tree: to wish, will, desire; to choose, determine, plan / <b>to be willing, disposed,</b> <ref='Mrk.15.15'>Mk. 15:15</ref>; <ref='Act.25.20'>Acts 25:20;</ref> 28:18; <b>to intend,</b> <ref='Mat.1.19'>Mt. 1:19</ref>; <ref='Act.5.28'>Acts 5:28;</ref> 12:4; <ref='2Co.1.15'>2Cor. 1:15;</ref> <b>to desire,</b> <ref='1Ti.6.9'>1Tim. 6:9;</ref> <b>to choose, be pleased,</b> <ref='Jhn.18.39'>Jn. 18:39</ref>; <ref='Act.18.15'>Acts 18:15;</ref> <ref='Jas.3.4'>Jas. 3:4;</ref> <b>to will, decree, appoint,</b> <ref='Luk.22.42'>Lk. 22:42</ref>; <ref='Jas.1.18'>Jas. 1:18;</ref> <ref='1Co.12.11'>1Cor. 12:11;</ref> <ref='1Ti.2.8'>1Tim. 2:8;</ref> 5:14; <greek>ἐβουλόμην</greek>, <b>I could wish,</b> <ref='Act.25.22'>Acts 25:22</ref>
- H2654A surfaces ['will', 'willing']; meaning tree: to delight in, take pleasure in, desire, be pleased with / (Qal) / of men / 1a1a) to take pleasure in, delight in / 1a1b) to delight, desire, be pleased to do / of God / 1a2a) to delight in, have pleasure in / 1a2b) to be pleased to do
- H7522 surfaces ['will', 'wills']; meaning tree: pleasure, delight, favour, goodwill, acceptance, will / goodwill, favour / acceptance / will, desire, pleasure, self-will

PAIRINGS (WordNet, subgroup surface with a partner surface of this collection; partner stands in these verses of the part):
- willing ~ inclined (similar, weight 1); in: none of this part

VERSES (* = occurrence of the subgroup; each word #id, position, surface | code morph):
## 1Pe 4:5 (1Pet.4.5)
but they will give account to him who is ready to judge the living and the dead.
*#1508282 0 will | G3739 R-NPM
 #1508283 1 give | G0591 V-FAI-3P
 #1508284 2 account | G3056 N-ASM
 #1508285 3 is | G2192 V-PAP-DSM
 #1508286 4 ready | G2093 ADV
 #1508287 5 judge | G2919 V-AAN
 #1508288 6 living | G2198 V-PAP-APM
 #1508289 7 and | G2532 CONJ
 #1508290 8 dead | G3498 A-APM

## Heb 10:27 (Heb.10.27)
but a fearful expectation of judgment, and a fury of fire that will consume the adversaries.
 #1503498 0 but | G1161 CONJ
 #1503499 1 a | G5100 X-NSF
 #1503500 2 fearful | G5398 A-NSF
 #1503501 3 expectation | G1561 N-NSF
 #1503502 4 judgment | G2920 N-GSF
 #1503503 5 and | G2532 CONJ
 #1503504 6 fury | G2205 N-NSM
 #1503505 7 fire | G4442 N-GSN
*#1503506 8 will | G3195 V-PAP-GSN
 #1503507 9 consume | G2068 V-PAN
 #1503508 10 adversaries | G5227 A-APM

## 1Sa 2:25 (1Sam.2.25)
If someone sins against a man, God will mediate for him, but if someone sins against the Lord, who can intercede for him?” But they would not listen to the voice of their father, for it was the will of the Lord to put them to death.
 #1129503 0 If | H0518A HTc
 #1129504 1 someone | H0376G HNcmsa party=human
 #1129505 2 sins | H2398 HVqi3ms
 #1129506 3 man | H0376G HNcmsa party=human unit "man" x2 head
 #1129507 3 to/for | H9005 HR unit "man" x2 prefix
 #1129508 4 God | H0430G HNcmpa party=divine unit "God" x2 head
 #1129509 4 him | H9033 HSp3ms unit "God" x2 suffix
 #1129510 5 mediate | H6419 HVpq3ms
 #1129511 6 someone | H0376G HNcmsa party=human
 #1129512 7 sins | H2398 HVqi3ms
 #1129513 8 Lord | H3068G HNpt party=divine unit "Lord" x4 content_part
 #1129514 8 to/for | H9005 HR unit "Lord" x4 prefix
 #1129515 8 Lord | H0518A HTc unit "Lord" x4 content_part
 #1129516 8 and | H9002 HC unit "Lord" x4 prefix
 #1129517 9 who | H4310 HPi
 #1129518 10 can intercede | H6419 HVti3ms
 #1129519 11 not | H3808 HTn NEGATOR
 #1129520 12 listen | H8085G HVqi3mp unit "listen" x4 head
 #1129521 12 to/for | H9005 HRd unit "listen" x4 prefix
 #1129522 12 him | H9033 HSp3ms unit "listen" x4 suffix
 #1129523 12 and | H9002 HC unit "listen" x4 prefix
 #1129524 13 voice | H6963A HNcmsc unit "voice" x2 head
 #1129525 13 to/for | H9005 HR unit "voice" x2 prefix
 #1129526 14 father | H0001G HNcmsc
*#1129527 15 will | H2654A HVqp3ms unit "will" x3 content_part
 #1129528 15 their | H9028 HSp3mp unit "will" x3 suffix
 #1129529 15 for | H3588A HTc unit "will" x3 content_part
 #1129530 16 Lord | H3068G HNpt party=divine
 #1129531 17 death | H4191 HVhcc unit "death" x3 head
 #1129532 17 them | H9038 HSp3mp unit "death" x3 suffix
 #1129533 17 to/for | H9005 HR unit "death" x3 prefix

## Mar 8:38 (Mark.8.38)
For whoever is ashamed of me and of my words in this adulterous and sinful generation, of him will the Son of Man also be ashamed when he comes in the glory of his Father with the holy angels.”
 #1425463 0 whoever | G3739 R-NSM
 #1425464 1 is | G0302 COND unit "is" x2 content_part
 #1425465 1 is | G1063 CONJ unit "is" x2 content_part
 #1425466 2 ashamed | G1870 V-AOS-3S
 #1425467 3 me | G3165 P-1AS
 #1425468 4 and | G2532 CONJ
 #1425469 5 my | G1699 S-1SAPM
 #1425470 6 words | G3056 N-APM
 #1425471 7 in | G1722 PREP
 #1425472 8 this | G3778 D-DSF
 #1425473 9 adulterous | G3428 A-DSF
 #1425474 10 and | G2532 CONJ
 #1425475 11 sinful | G0268 A-DSF
 #1425476 12 generation | G1074 N-DSF
 #1425477 13 him | G0846 P-ASM
*#1425478 14 will | G2532 CONJ
 #1425479 15 Son | G5207 N-NSM-T
 #1425480 16 Man | G0444 N-GSM-T party=human
 #1425481 17 ashamed | G1870 V-FOI-3S
 #1425482 18 when | G3752 CONJ
 #1425483 19 comes | G2064 V-2AAS-3S
 #1425484 20 in | G1722 PREP
 #1425485 21 glory | G1391 N-DSF
 #1425486 22 his | G0846 P-GSM
 #1425487 23 Father | G3962 N-GSM-T
 #1425488 24 with | G3326 PREP
 #1425489 25 holy | G0040G A-GPM
 #1425490 26 angels | G0032G N-GPM

## Heb 2:4 (Heb.2.4)
while God also bore witness by signs and wonders and various miracles and by gifts of the Holy Spirit distributed according to his will.
 #1503626 0 God | G2316 N-GSM-T party=divine
 #1503627 1 bore witness | G4901 V-PAP-GSM
 #1503628 2 by | G5037 CONJ
 #1503629 3 signs | G4592 N-DPN
 #1503630 4 and | G2532 CONJ
 #1503631 5 wonders | G5059 N-DPN
 #1503632 6 and | G2532 CONJ
 #1503633 7 various | G4164 A-DPF
 #1503634 8 miracles | G1411 N-DPF
 #1503635 9 and | G2532 CONJ
 #1503636 10 Holy | G0040G A-GSN
 #1503637 11 Spirit | G4151G N-GSN
 #1503638 12 distributed | G3311 N-DPM
 #1503639 13 according | G2596 PREP
 #1503640 14 his | G0846 P-GSM
*#1503641 15 will | G2308 N-ASF

## Eph 1:11 (Eph.1.11)
In him we have obtained an inheritance, having been predestined according to the purpose of him who works all things according to the counsel of his will,
 #1492976 0 In | G1722 PREP
 #1492977 1 him | G3739 R-DSM
 #1492978 2 inheritance | G2820 V-API-1P
 #1492979 3 predestined | G4309 V-APP-NPM
 #1492980 4 according | G2596 PREP
 #1492981 5 purpose | G4286 N-ASF
 #1492982 6 works | G1754 V-PAP-GSM
 #1492983 7 all things | G3956 A-APN
 #1492984 8 according | G2596 PREP
 #1492985 9 counsel | G1012 N-ASF
 #1492986 10 his | G0846 P-GSM
*#1492987 11 will | G2307 N-GSN

## 1Ch 29:5 (1Chr.29.5)
and for all the work to be done by craftsmen, gold for the things of gold and silver for the things of silver. Who then will offer willingly, consecrating himself today to the Lord?”
 #1191715 0 all | H3605 HNcmsc unit "all" x3 head
 #1191716 0 and | H9002 HC unit "all" x3 prefix
 #1191717 0 to/for | H9005 HRd unit "all" x3 prefix
 #1191718 1 work | H4399 HNcfsa
 #1191719 2 done | H3027I HNcbsc unit "done" x2 head
 #1191720 2 in/on/with | H9003 HR unit "done" x2 prefix
 #1191721 3 craftsmen | H2796 HNcmpa
 #1191722 4 gold | H2091 HNcmsa unit "gold" x2 head
 #1191723 4 to/for | H9005 HRd unit "gold" x2 prefix
 #1191724 5 gold | H2091 HNcmsa unit "gold" x2 head
 #1191725 5 to/for | H9005 HRd unit "gold" x2 prefix
 #1191726 6 silver | H3701G HNcmsa unit "silver" x3 head
 #1191727 6 and | H9002 HC unit "silver" x3 prefix
 #1191728 6 to/for | H9005 HRd unit "silver" x3 prefix
 #1191729 7 silver | H3701G HNcmsa unit "silver" x2 head
 #1191730 7 to/for | H9005 HR unit "silver" x2 prefix
*#1191731 8 willingly | H5068 HVtrmsa unit "willingly" x3 content_part
 #1191732 8 who | H4310 HPi unit "willingly" x3 content_part
 #1191733 8 and | H9002 HC unit "willingly" x3 prefix
 #1191734 9 consecrating | H4390 HVpcc unit "consecrating" x2 head
 #1191735 9 to/for | H9005 HR unit "consecrating" x2 prefix
 #1191736 10 himself | H3027I HNcbsc
 #1191737 11 today | H3117G HNcmsa unit "today" x3 head
 #1191738 11 [the] | H9009 HTd unit "today" x3 prefix
 #1191739 11 his | H9023 HSp3ms unit "today" x3 suffix
 #1191740 12 Lord | H3068G HNpt party=divine unit "Lord" x2 head
 #1191741 12 to/for | H9005 HR unit "Lord" x2 prefix

## Dan 11:28 (Dan.11.28)
And he shall return to his land with great wealth, but his heart shall be set against the holy covenant. And he shall work his will and return to his own land.
 #1380035 0 return | H7725G HVqj3ms
 #1380036 1 land | H0776G HNcfsc
 #1380037 2 great | H1419A HAamsa
 #1380038 3 wealth | H7399 HNcmsa unit "wealth" x3 head
 #1380039 3 in/on/with | H9003 HR unit "wealth" x3 prefix
 #1380040 3 his | H9023 HSp3ms unit "wealth" x3 suffix
 #1380041 4 heart | H3824 HNcmsc unit "heart" x2 head
 #1380042 4 and | H9002 HC unit "heart" x2 prefix
 #1380043 5 against | H5921A HR unit "against" x2 head
 #1380044 5 his | H9023 HSp3ms unit "against" x2 suffix
 #1380045 6 holy | H6944G HNcmsa
 #1380046 7 covenant | H1285 HNcfsc
*#1380047 8 will | H6213A HVqq3ms
 #1380048 9 return | H7725G HVqq3ms
 #1380049 10 his | H9023 HSp3ms
 #1380050 11 land | H0776G HNcfsc unit "land" x2 head
 #1380051 11 to/for | H9005 HR unit "land" x2 prefix

## 1Th 3:1 (1Thess.3.1)
Therefore when we could bear it no longer, we were willing to be left behind at Athens alone,
 #1497239 0 Therefore | G1352 CONJ
 #1497240 1 bear | G4722 V-PAP-NPM
 #1497241 2 longer | G3371 ADV-N
*#1497242 3 willing | G2106 V-AAI-1P
 #1497243 4 left behind | G2641 V-APN
 #1497244 5 at | G1722 PREP
 #1497245 6 Athens | G0116 N-DPF-L
 #1497246 7 alone | G3441 A-NPM

## Eze 3:7 (Ezek.3.7)
But the house of Israel will not be willing to listen to you, for they are not willing to listen to me: because all the house of Israel have a hard forehead and a stubborn heart.
 #1364627 0 house | H1004M HNcmsc unit "house" x2 head
 #1364628 0 and | H9002 HC unit "house" x2 prefix
 #1364629 1 Israel | H3478 HNpl
 #1364630 2 not | H3808 HTn NEGATOR
*#1364631 3 willing | H0014 HVqi3mp
 #1364632 4 listen | H8085G HVqcc unit "listen" x2 head
 #1364633 4 to/for | H9005 HR unit "listen" x2 prefix
 #1364634 5 to | H0413 HR
 #1364635 6 for | H3588A HTc unit "for" x2 head
 #1364636 6 you | H9031 HSp2ms unit "for" x2 suffix
 #1364637 7 not | H0369 HNcmsc
*#1364638 8 willing | H0014 HVqrmpa unit "willing" x2 head
 #1364639 8 they | H9048 HSp3mp unit "willing" x2 suffix
 #1364640 9 listen | H8085G HVqcc unit "listen" x2 head
 #1364641 9 to/for | H9005 HR unit "listen" x2 prefix
 #1364642 10 to | H0413 HR
 #1364643 11 because | H3588A HTc unit "because" x2 head
 #1364644 11 me | H9030 HSp1bs unit "because" x2 suffix
 #1364645 12 all | H3605 HNcmsc
 #1364646 13 house | H1004M HNcmsc
 #1364647 14 Israel | H3478 HNpl
 #1364648 15 have | H1992 HPp3mp
 #1364649 16 hard | H2389 HAampc
 #1364650 17 forehead | H4696 HNcmsa
 #1364651 18 stubborn | H7186 HAampc unit "stubborn" x2 head
 #1364652 18 and | H9002 HC unit "stubborn" x2 prefix
 #1364653 19 heart | H3820A HNcmsa

## Lev 24:12 (Lev.24.12)
And they put him in custody, till the will of the Lord should be clear to them.
 #1034865 0 put | H5117 HVhw3mp
 #1034866 1 custody | H4929 HNcmsa unit "custody" x3 head
 #1034867 1 in/on/with | H9003 HRd unit "custody" x3 prefix
 #1034868 1 him | H9033 HSp3ms unit "custody" x3 suffix
*#1034869 2 will | H6310I HNcmsc unit "will" x4 content_part
 #1034870 2 to/for | H9005 HR unit "will" x4 prefix
 #1034871 2 them | H9038 HSp3mp unit "will" x4 suffix
*#1034872 2 will | H5921A HR unit "will" x4 content_part
 #1034873 3 Lord | H3068G HNpt party=divine
 #1034874 4 clear | H6567A HVqcc unit "clear" x2 head
 #1034875 4 to/for | H9005 HRd unit "clear" x2 prefix

## Psa 51:12 (Ps.51.12)
Restore to me the joy of your salvation, and uphold me with a willing spirit.
 #1263217 0 Restore | H7725H HVhv2ms
 #1263218 1 joy | H8342 HNcmsc unit "joy" x4 head
 #1263219 1 [emph.?] | H9012 HSh unit "joy" x4 suffix
 #1263220 1 to/for | H9005 HR unit "joy" x4 prefix
 #1263221 1 me | H9030 HSp1bs unit "joy" x4 suffix
 #1263222 2 salvation | H3468 HNcmsc
 #1263223 3 uphold | H5564 HVqi3fs
 #1263224 4 me | H9030 HSp1bs
*#1263225 5 willing | H5081G HAafsa
 #1263226 6 spirit | H7307G HNcfsa unit "spirit" x3 head
 #1263227 6 and | H9002 HC unit "spirit" x3 prefix
 #1263228 6 your | H9021 HSp2ms unit "spirit" x3 suffix

## Psa 143:10 (Ps.143.10)
Teach me to do your will, for you are my God! Let your good Spirit lead me on level ground!
 #1263290 0 Teach | H3925G HVpv2ms
 #1263291 1 do | H6213A HVqcc unit "do" x3 head
 #1263292 1 to/for | H9005 HR unit "do" x3 prefix
 #1263293 1 me | H9030 HSp1bs unit "do" x3 suffix
*#1263294 2 will | H7522 HNcmsc
 #1263295 3 for | H3588A HTc unit "for" x2 head
 #1263296 3 your | H9021 HSp2ms unit "for" x2 suffix
 #1263297 4 you | H0859A HPp2ms
 #1263298 5 God | H0430G HNcmpc party=divine
 #1263299 6 good | H2896A HAafsa unit "good" x2 head
 #1263300 6 your | H9021 HSp2ms unit "good" x2 suffix
 #1263301 7 Spirit | H7307G HNcfsc unit "Spirit" x2 head
 #1263302 7 my | H9020 HSp1bs unit "Spirit" x2 suffix
 #1263303 8 lead | H5148 HVhi3fs
 #1263304 9 level | H4334 HNcmsa
 #1263305 10 ground | H0776H HNcfsc unit "ground" x3 head
 #1263306 10 in/on/with | H9003 HR unit "ground" x3 prefix
 #1263307 10 me | H9030 HSp1bs unit "ground" x3 suffix

## Heb 9:16 (Heb.9.16)
For where a will is involved, the death of the one who made it must be established.
 #1503879 0 For | G1063 CONJ
 #1503880 1 where | G3699 CONJ
*#1503881 2 will | G1242 N-NSF
 #1503882 3 death | G2288 N-ASM
 #1503883 4 made | G1303 V-2AMP-GSM
 #1503884 5 must | G0318 N-NSF
 #1503885 6 established | G5342 V-PPN

## Heb 9:17 (Heb.9.17)
For a will takes effect only at death, since it is not in force as long as the one who made it is alive.
 #1503886 0 For | G1063 CONJ
*#1503887 1 will | G1242 N-NSF
 #1503888 2 takes effect | G0949 A-NSF
 #1503889 3 at | G1909 PREP
 #1503890 4 death | G3498 A-DPM
 #1503891 5 since | G1893 CONJ
 #1503892 6 not | G3379 PRT-N
 #1503893 7 force | G2480 V-PAI-3S
 #1503894 8 as long as | G3753 CONJ
 #1503895 9 made | G1303 V-2AMP-NSM
 #1503896 10 alive | G2198 V-PAI-3S

## Joh 8:44 (John.8.44)
You are of your father the devil, and your will is to do your father’s desires. He was a murderer from the beginning, and does not stand in the truth, because there is no truth in him. When he lies, he speaks out of his own character, for he is a liar and the father of lies.
 #1454276 0 You | G5210 P-2NP
 #1454277 1 are | G1510 V-PAI-2P
 #1454278 2 of | G1537 PREP
 #1454279 3 father | G3962 N-GSM
 #1454280 4 devil | G1228G A-GSM
 #1454281 5 and | G2532 CONJ
 #1454282 6 your | G5216 P-2GP
*#1454283 7 will | G2309 V-PAI-2P
 #1454284 8 do | G4160G V-PAN
 #1454285 9 father’s | G3962 N-GSM
 #1454286 10 desires | G1939 N-APF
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

## 1Jo 2:17 (1John.2.17)
And the world is passing away along with its desires, but whoever does the will of God abides forever.
 #1510694 0 And | G2532 CONJ
 #1510695 1 world | G2889 N-NSM
 #1510696 2 passing away | G3855 V-PPI-3S
 #1510697 3 along | G2532 CONJ
 #1510698 4 its | G0846 P-GSM
 #1510699 5 desires | G1939 N-NSF
 #1510700 6 but | G1161 CONJ
 #1510701 7 does | G4160G V-PAP-NSM
*#1510702 8 will | G2307 N-ASN
 #1510703 9 God | G2316 N-GSM-T party=divine
 #1510704 10 abides | G3306 V-PAI-3S
 #1510705 11 forever | G1519 PREP unit "forever" x2 content_part
 #1510706 11 forever | G0165H N-ASM unit "forever" x2 content_part

## Rom 15:32 (Rom.15.32)
so that by God’s will I may come to you with joy and be refreshed in your company.
 #1478144 0 that | G2443 CONJ
 #1478145 1 by | G1223 PREP
 #1478146 2 God’s | G2316 N-GSM-T party=divine
*#1478147 3 will | G2307 N-GSN
 #1478148 4 come | G2064 V-2AAP-NSM
 #1478149 5 to | G4314 PREP
 #1478150 6 you | G5209 P-2AP
 #1478151 7 with | G1722 PREP
 #1478152 8 joy | G5479 N-DSF
 #1478153 9 and | G2532 CONJ
 #1478154 10 your | G5213 P-2DP
 #1478155 11 company | G4875 V-ADS-1S

## Rut 3:13 (Ruth.3.13)
Remain tonight, and in the morning, if he will redeem you, good; let him do it. But if he is not willing to redeem you, then, as the Lord lives, I will redeem you. Lie down until the morning.”
 #1116274 0 Remain | H3885A HVqv2fs
 #1116275 1 tonight | H3915 HNcmsa unit "tonight" x2 head
 #1116276 1 [the] | H9009 HTd unit "tonight" x2 prefix
 #1116277 2 morning | H1242 HNcmsa unit "morning" x3 content_part
 #1116278 2 in/on/with | H9003 HRd unit "morning" x3 prefix
 #1116279 2 morning | H1961 HVqq3ms unit "morning" x3 content_part
 #1116280 3 if | H0518A HTc
 #1116281 4 redeem | H1350A HVqi3ms
 #1116282 5 good | H2896A HAamsa unit "good" x2 head
 #1116283 5 you | H9032 HSp2fs unit "good" x2 suffix
 #1116284 6 it | H1350A HVqi3ms
 #1116285 7 if | H0518A HTc unit "if" x2 head
 #1116286 7 and | H9002 HC unit "if" x2 prefix
 #1116287 8 not | H3808 HTn NEGATOR
*#1116288 9 willing | H2654A HVqi3ms
 #1116289 10 redeem | H1350A HVqcc unit "redeem" x2 head
 #1116290 10 to/for | H9005 HR unit "redeem" x2 prefix
 #1116291 11 Lord | H3068G HNpt party=divine
 #1116292 12 lives | H2416A HAamsa unit "lives" x3 content_part
 #1116293 12 you | H9032 HSp2fs unit "lives" x3 suffix
 #1116294 12 lives | H0595 HPp1bs unit "lives" x3 content_part
 #1116295 13 redeem | H1350A HVqq1cs unit "redeem" x2 head
 #1116296 13 you | H9032 HSp2fs unit "redeem" x2 suffix
 #1116297 14 down | H7901G HVqv2fs
 #1116298 15 until | H5704 HR
 #1116299 16 morning | H1242 HNcmsa unit "morning" x2 head
 #1116300 16 [the] | H9009 HTd unit "morning" x2 prefix

## Psa 40:8 (Ps.40.8)
I delight to do your will, O my God; your law is within my heart.”
 #1263931 0 I | H9020 HSp1bs
 #1263932 1 delight | H2654A HVqp1cs
 #1263933 2 do | H6213A HVqcc unit "do" x2 head
 #1263934 2 to/for | H9005 HR unit "do" x2 prefix
*#1263935 3 will | H7522 HNcmsc
 #1263936 4 God | H0430G HNcmpc party=divine unit "God" x2 head
 #1263937 4 your | H9021 HSp2ms unit "God" x2 suffix
 #1263938 5 law | H8451 HNcfsc unit "law" x2 head
 #1263939 5 and | H9002 HC unit "law" x2 prefix
 #1263940 6 within | H8432 HNcmsc unit "within" x3 head
 #1263941 6 in/on/with | H9003 HR unit "within" x3 prefix
 #1263942 6 your | H9021 HSp2ms unit "within" x3 suffix
 #1263943 7 my | H9020 HSp1bs
 #1263944 8 heart | H4578 HNcmpc

## Pro 21:1 (Prov.21.1)
The king’s heart is a stream of water in the hand of the Lord; he turns it wherever he will.
 #1280552 0 king’s | H4428G HNcmsa
 #1280553 1 heart | H3820A HNcmsc
 #1280554 2 stream | H6388 HNcmpc
 #1280555 3 water | H4325G HNcmpa
 #1280556 4 hand | H3027G HNcbsc unit "hand" x2 head
 #1280557 4 in/on/with | H9003 HR unit "hand" x2 prefix
 #1280558 5 Lord | H3068G HNpt party=divine
 #1280559 6 turns | H5186 HVhi3ms
 #1280560 7 it | H9033 HSp3ms
 #1280561 8 wherever | H5921A HR unit "wherever" x3 content_part
 #1280562 8 wherever | H3605 HNcmsa unit "wherever" x3 content_part
 #1280563 8 wherever | H0834A HTr unit "wherever" x3 content_part
*#1280564 9 will | H2654A HVqi3ms

## 1Ch 28:9 (1Chr.28.9)
“And you, Solomon my son, know the God of your father and serve him with a whole heart and with a willing mind, for the Lord searches all hearts and understands every plan and thought. If you seek him, he will be found by you, but if you forsake him, he will cast you off forever.
 #1193110 0 you | H0859A HPp2ms
 #1193111 1 Solomon | H8010 HNpm party=human unit "Solomon" x2 head
 #1193112 1 and | H9002 HC unit "Solomon" x2 prefix
 #1193113 2 son | H1121A HNcmsc
 #1193114 3 know | H3045 HVqv2ms unit "know" x2 head
 #1193115 3 my | H9020 HSp1bs unit "know" x2 suffix
 #1193116 4 God | H0430G HNcmpc party=divine unit "God" x2 content_part
 #1193117 4 God | H0853 HTo unit "God" x2 content_part
 #1193118 5 father | H0001G HNcmsc
 #1193119 6 serve | H5647H HVqv2ms unit "serve" x2 head
 #1193120 6 your | H9021 HSp2ms unit "serve" x2 suffix
 #1193121 7 whole | H8003 HAamsa
 #1193122 8 heart | H3820A HNcmsa unit "heart" x3 head
 #1193123 8 in/on/with | H9003 HR unit "heart" x3 prefix
 #1193124 8 him | H9033 HSp3ms unit "heart" x3 suffix
*#1193125 9 willing | H2655 HAafsa
 #1193126 10 mind | H5315G HNcfsa unit "mind" x3 head
 #1193127 10 and | H9002 HC unit "mind" x3 prefix
 #1193128 10 in/on/with | H9003 HR unit "mind" x3 prefix
 #1193129 11 Lord | H3068G HNpt party=divine
 #1193130 12 searches | H1875 HVqrmsa
 #1193131 13 all | H3605 HNcmsc unit "all" x2 content_part
 #1193132 13 all | H3588A HTc unit "all" x2 content_part
 #1193133 14 hearts | H3824 HNcfpa
 #1193134 15 understands | H0995 HVhrmsa
 #1193135 16 every | H3605 HNcmsc unit "every" x2 head
 #1193136 16 and | H9002 HC unit "every" x2 prefix
 #1193137 17 plan | H3336 HNcmsc
 #1193138 18 thought | H4284 HNcfpa
 #1193139 19 If | H0518A HTc
 #1193140 20 seek | H1875 HVqi2ms
 #1193141 21 found | H4672 HVNi3ms unit "found" x2 head
 #1193142 21 him | H9033 HSp3ms unit "found" x2 suffix
 #1193143 22 forsake | H5800A HVqi2ms unit "forsake" x5 content_part
 #1193144 22 if | H0518A HTc unit "forsake" x5 content_part
 #1193145 22 to/for | H9005 HR unit "forsake" x5 prefix
 #1193146 22 you | H9031 HSp2ms unit "forsake" x5 suffix
 #1193147 22 and | H9002 HC unit "forsake" x5 prefix
 #1193148 23 off | H2186A HVhi3ms unit "off" x2 head
 #1193149 23 him | H9033 HSp3ms unit "off" x2 suffix
 #1193150 24 forever | H5703 HNcmsa unit "forever" x3 head
 #1193151 24 to/for | H9005 HR unit "forever" x3 prefix
 #1193152 24 you | H9031 HSp2ms unit "forever" x3 suffix

## Pro 31:13 (Prov.31.13)
She seeks wool and flax, and works with willing hands.
 #1280589 0 seeks | H1875 HVqp3fs
 #1280590 1 wool | H6785 HNcmsa
 #1280591 2 flax | H6593 HNcmpa unit "flax" x2 head
 #1280592 2 and | H9002 HC unit "flax" x2 prefix
 #1280593 3 works | H6213A HVqw3fs
*#1280594 4 willing | H2656 HNcmsc unit "willing" x2 head
 #1280595 4 in/on/with | H9003 HR unit "willing" x2 prefix
 #1280596 5 hands | H3709G HNcfdc unit "hands" x2 head
 #1280597 5 her | H9024 HSp3fs unit "hands" x2 suffix

## Deu 15:4 (Deut.15.4)
But there will be no poor among you; for the Lord will bless you in the land that the Lord your God is giving you for an inheritance to possess —
 #1080382 0 But | H3588A HTc
 #1080383 1 there | H0657A HNcmsc
 #1080384 2 no | H3808 HTn NEGATOR
 #1080385 3 poor | H0034 HAamsa unit "poor" x4 content_part
 #1080386 3 poor | H1961 HVqi3ms unit "poor" x4 content_part
 #1080387 3 in/on/with | H9003 HRd unit "poor" x4 prefix
 #1080388 3 you | H9031 HSp2ms unit "poor" x4 suffix
 #1080389 4 for | H3588A HTc
 #1080390 5 Lord | H3068G HNpt party=divine unit "Lord" x2 head
 #1080391 5 you | H9031 HSp2ms unit "Lord" x2 suffix
*#1080392 6 will | H1288 HVpcc
 #1080393 7 bless | H1288 HVpi3ms
 #1080394 8 land | H0776G HNcfsa unit "land" x2 head
 #1080395 8 in/on/with | H9003 HRd unit "land" x2 prefix
 #1080396 9 that | H0834A HTr
 #1080397 10 Lord | H3068G HNpt party=divine
 #1080398 11 God | H0430G HNcmpc party=divine
 #1080399 12 giving | H5414G HVqrmsa unit "giving" x2 head
 #1080400 12 your | H9021 HSp2ms unit "giving" x2 suffix
 #1080401 13 inheritance | H5159 HNcfsa unit "inheritance" x3 head
 #1080402 13 to/for | H9005 HRd unit "inheritance" x3 prefix
 #1080403 13 you | H9031 HSp2ms unit "inheritance" x3 suffix
 #1080404 14 possess | H3423G HVqcc unit "possess" x3 head
 #1080405 14 her | H9034 HSp3fs unit "possess" x3 suffix
 #1080406 14 to/for | H9005 HR unit "possess" x3 prefix

## 1Sa 10:4 (1Sam.10.4)
And they will greet you and give you two loaves of bread, which you shall accept from their hand.
*#1131347 0 will | H7592 HVqq3cp
 #1131348 1 greet | H7965K HNcmsa unit "greet" x4 head
 #1131349 1 to/for | H9005 HRd unit "greet" x4 prefix
 #1131350 1 to/for | H9005 HR unit "greet" x4 prefix
 #1131351 1 you | H9031 HSp2ms unit "greet" x4 suffix
 #1131352 2 give | H5414G HVqq3cp
 #1131353 3 two | H8147 HNcfdc unit "two" x3 head
 #1131354 3 to/for | H9005 HRd unit "two" x3 prefix
 #1131355 3 you | H9031 HSp2ms unit "two" x3 suffix
 #1131356 4 loaves of bread | H3899H HNcmsa
 #1131357 5 accept | H3947H HVqq2ms
 #1131358 6 their | H9028 HSp3mp
 #1131359 7 hand | H3027G HNcbsc unit "hand" x2 head
 #1131360 7 from | H9006 HR unit "hand" x2 prefix

## 1Ch 29:14 (1Chr.29.14)
“But who am I, and what is my people, that we should be able thus to offer willingly? For all things come from you, and of your own have we given you.
 #1193479 0 who | H4310 HPi unit "who" x3 content_part
 #1193480 0 who | H3588A HTc unit "who" x3 content_part
 #1193481 0 and | H9002 HC unit "who" x3 prefix
 #1193482 1 I | H0589 HPp1bs
 #1193483 2 what | H4310 HPi unit "what" x2 head
 #1193484 2 and | H9002 HC unit "what" x2 prefix
 #1193485 3 people | H5971A HNcmsc
 #1193486 4 be | H6113 HVqi1cp unit "be" x3 content_part
 #1193487 4 my | H9020 HSp1bs unit "be" x3 suffix
 #1193488 4 be | H3588A HTc unit "be" x3 content_part
 #1193489 5 able | H3581B HNcmsa
 #1193490 6 thus | H2063 HTm unit "thus" x2 head
 #1193491 6 like/as | H9004 HR unit "thus" x2 prefix
*#1193492 7 willingly | H5068 HVtcc unit "willingly" x2 head
 #1193493 7 to/for | H9005 HR unit "willingly" x2 prefix
 #1193494 8 all | H3605 HNcmsa unit "all" x5 content_part
 #1193495 8 [the] | H9009 HTd unit "all" x5 prefix
 #1193496 8 for | H3588A HTc unit "all" x5 content_part
 #1193497 8 all | H4480A HR unit "all" x5 content_part
 #1193498 8 you | H9031 HSp2ms unit "all" x5 suffix
 #1193499 9 own | H3027I HNcbsc unit "own" x3 head
 #1193500 9 and | H9002 HC unit "own" x3 prefix
 #1193501 9 from | H9006 HR unit "own" x3 prefix
 #1193502 10 given | H5414G HVqp1cp unit "given" x2 head
 #1193503 10 your | H9021 HSp2ms unit "given" x2 suffix
 #1193504 11 to/for | H9005 HR unit "you" x2 prefix
 #1193505 11 you | H9031 HSp2ms unit "you" x2 suffix

## 2Ch 35:8 (2Chr.35.8)
And his officials contributed willingly to the people, to the priests, and to the Levites. Hilkiah, Zechariah, and Jehiel, the chief officers of the house of God, gave to the priests for the Passover offerings 2,600 Passover lambs and 300 bulls.
 #1211442 0 officials | H8269 HNcmpc unit "officials" x2 head
 #1211443 0 and | H9002 HC unit "officials" x2 prefix
 #1211444 1 contributed | H7311A HVhp3cp
*#1211445 2 willingly | H5071 HNcfsa unit "willingly" x3 head
 #1211446 2 to/for | H9005 HR unit "willingly" x3 prefix
 #1211447 2 his | H9023 HSp3ms unit "willingly" x3 suffix
 #1211448 3 people | H5971A HNcmsa unit "people" x2 head
 #1211449 3 to/for | H9005 HRd unit "people" x2 prefix
 #1211450 4 priests | H3548 HNcmpa party=human unit "priests" x2 head
 #1211451 4 to/for | H9005 HRd unit "priests" x2 prefix
 #1211452 5 Levites | H3881 HNgmpa unit "Levites" x3 head
 #1211453 5 and | H9002 HC unit "Levites" x3 prefix
 #1211454 5 to/for | H9005 HRd unit "Levites" x3 prefix
 #1211455 6 Hilkiah | H2518H HNpm party=human
 #1211456 7 Zechariah | H2148O HNpm party=human unit "Zechariah" x2 head
 #1211457 7 and | H9002 HC unit "Zechariah" x2 prefix
 #1211458 8 Jehiel | H3171M HNpm party=human unit "Jehiel" x2 head
 #1211459 8 and | H9002 HC unit "Jehiel" x2 prefix
 #1211460 9 chief officers | H5057 HNcmpc
 #1211461 10 house | H1004Q HNcmsc
 #1211462 11 God | H0430G HNcmpa party=divine unit "God" x2 head
 #1211463 11 [the] | H9009 HTd unit "God" x2 prefix
 #1211464 12 gave | H5414G HVqp3cp
 #1211465 13 priests | H3548 HNcmpa party=human unit "priests" x2 head
 #1211466 13 to/for | H9005 HRd unit "priests" x2 prefix
 #1211467 14 Passover offerings | H6453 HNtmpa unit "Passover offerings" x2 head
 #1211468 14 to/for | H9005 HRd unit "Passover offerings" x2 prefix
 #1211469 15 2,600 | H0505G HNcbda unit "2,600" x3 content_part
 #1211470 15 2,600 | H8337 HNcbsa unit "2,600" x3 content_part
 #1211471 15 2,600 | H3967 HNcfpa unit "2,600" x3 content_part
 #1211472 16 300 | H7969 HNcbsc unit "300" x2 content_part
 #1211473 16 300 | H3967 HNcfpa unit "300" x2 content_part
 #1211474 17 bulls | H1241 HNcbsa unit "bulls" x3 head
 #1211475 17 and | H9002 HC unit "bulls" x3 prefix
 #1211476 17 and | H9002 HC unit "bulls" x3 prefix

## Psa 103:21 (Ps.103.21)
Bless the Lord, all his hosts, his ministers, who do his will!
 #1264790 0 Bless | H1288 HVpv2mp
 #1264791 1 Lord | H3068G HNpt party=divine
 #1264792 2 all | H3605 HNcmsc
 #1264793 3 hosts | H6635A HNcmpc
 #1264794 4 his | H9023 HSp3ms
 #1264795 5 ministers | H8334 HVprmpc
 #1264796 6 do | H6213A HVqrmpc unit "do" x2 head
 #1264797 6 him | H9033 HSp3ms unit "do" x2 suffix
 #1264798 7 his | H9023 HSp3ms
*#1264799 8 will | H7522 HNcmsc

## Dan 11:3 (Dan.11.3)
Then a mighty king shall arise, who shall rule with great dominion and do as he wills.
 #1380702 0 mighty | H1368 HNcmsa
 #1380703 1 king | H4428G HNcmsc
 #1380704 2 arise | H5975I HVqq3ms
 #1380705 3 rule | H4910 HVqq3ms
 #1380706 4 great | H7227A HAamsa
 #1380707 5 dominion | H4474 HNcmsa
 #1380708 6 do | H6213A HVqq3ms
*#1380709 7 wills | H7522 HNcmsc unit "wills" x3 head
 #1380710 7 his | H9023 HSp3ms unit "wills" x3 suffix
 #1380711 7 like/as | H9004 HR unit "wills" x3 prefix

## Dan 11:16 (Dan.11.16)
But he who comes against him shall do as he wills, and none shall stand before him. And he shall stand in the glorious land, with destruction in his hand.
 #1380712 0 comes | H0935G HVqrmsa unit "comes" x2 head
 #1380713 0 [the] | H9009 HTd unit "comes" x2 prefix
 #1380714 1 do | H6213A HVqj3ms
*#1380715 2 wills | H7522 HNcmsc unit "wills" x4 content_part
 #1380716 2 like/as | H9004 HR unit "wills" x4 prefix
*#1380717 2 wills | H0413 HR unit "wills" x4 content_part
 #1380718 2 him | H9033 HSp3ms unit "wills" x4 suffix
 #1380719 3 none | H0369 HNcmsc unit "none" x3 head
 #1380720 3 and | H9002 HC unit "none" x3 prefix
 #1380721 3 his | H9023 HSp3ms unit "none" x3 suffix
 #1380722 4 stand | H5975G HVqrmsa
 #1380723 5 before | H6440G HNcmpc unit "before" x2 head
 #1380724 5 to/for | H9005 HR unit "before" x2 prefix
 #1380725 6 stand | H5975G HVqu3ms unit "stand" x2 head
 #1380726 6 his | H9023 HSp3ms unit "stand" x2 suffix
 #1380727 7 glorious | H6643A HNcmsa unit "glorious" x2 head
 #1380728 7 [the] | H9009 HTd unit "glorious" x2 prefix
 #1380729 8 land | H0776G HNcfsc unit "land" x2 head
 #1380730 8 in/on/with | H9003 HR unit "land" x2 prefix
 #1380731 9 destruction | H3617 HNcfsa unit "destruction" x2 head
 #1380732 9 and | H9002 HC unit "destruction" x2 prefix
 #1380733 10 his | H9023 HSp3ms
 #1380734 11 hand | H3027H HNcbsc unit "hand" x2 head
 #1380735 11 in/on/with | H9003 HR unit "hand" x2 prefix

## 1Ch 29:9 (1Chr.29.9)
Then the people rejoiced because they had given willingly, for with a whole heart they had offered freely to the Lord. David the king also rejoiced greatly.
 #1193632 0 people | H5971A HNcmsa unit "people" x2 head
 #1193633 0 [the] | H9009 HTd unit "people" x2 prefix
 #1193634 1 rejoiced | H8055 HVqw3mp
 #1193635 2 given | H5068 HVtcc unit "given" x2 content_part
 #1193636 2 given | H5921A HR unit "given" x2 content_part
*#1193637 3 willingly | H5068 HVtp3cp
 #1193638 4 whole | H8003 HAamsa
 #1193639 5 heart | H3820A HNcmsa unit "heart" x4 content_part
 #1193640 5 in/on/with | H9003 HR unit "heart" x4 prefix
 #1193641 5 they | H9048 HSp3mp unit "heart" x4 suffix
 #1193642 5 heart | H3588A HTc unit "heart" x4 content_part
 #1193643 6 Lord | H3068G HNpt party=divine unit "Lord" x2 head
 #1193644 6 to/for | H9005 HR unit "Lord" x2 prefix
 #1193645 7 David | H1732 HNpm party=human unit "David" x3 content_part
 #1193646 7 David | H1571 HD unit "David" x3 content_part
 #1193647 7 and | H9002 HC unit "David" x3 prefix
 #1193648 8 king | H4428G HNcmsa unit "king" x2 head
 #1193649 8 [the] | H9009 HTd unit "king" x2 prefix
 #1193650 9 rejoiced | H8055 HVqp3ms
 #1193651 10 greatly | H1419A HAafsa unit "greatly" x2 content_part
 #1193652 10 greatly | H8057 HNcfsa unit "greatly" x2 content_part

## Mat 7:9 (Matt.7.9)
Or which one of you, if his son asks him for bread, will give him a stone?
 #1413532 0 Or | G2228 CONJ
 #1413533 1 which | G5101 I-NSM
 #1413534 2 one | G0444 N-NSM party=human
 #1413535 3 you | G5216 P-2GP
 #1413536 4 his | G0846 P-GSM
 #1413537 5 son | G5207 N-NSM
 #1413538 6 asks | G0154 V-FAI-3S
 #1413539 7 bread | G0740 N-ASM
*#1413540 8 will | G3361 PRT-N NEGATOR
 #1413541 9 give | G1929 V-FAI-3S
 #1413542 10 him | G0846 P-DSM
 #1413543 11 stone | G3037 N-ASM

## Mat 7:10 (Matt.7.10)
Or if he asks for a fish, will give him a serpent?
 #1413544 0 Or | G2228 CONJ unit "Or" x2 content_part
 #1413545 0 Or | G2532 CONJ unit "Or" x2 content_part
 #1413546 1 if | G1437 COND
 #1413547 2 asks for | G0154 V-FAI-3S
 #1413548 3 fish | G2486 N-ASM
*#1413549 4 will | G3361 PRT-N NEGATOR
 #1413550 5 give | G1929 V-FAI-3S
 #1413551 6 him | G0846 P-DSM
 #1413552 7 serpent | G3789 N-ASM

## Luk 11:11 (Luke.11.11)
What father among you, if his son asks for a fish, will instead of a fish give him a serpent;
 #1439212 0 What | G5101 I-ASM unit "What" x2 content_part
 #1439213 0 What | G1161 CONJ unit "What" x2 content_part
 #1439214 1 father | G3962 N-ASM
 #1439215 2 you | G5216 P-2GP
 #1439216 3 son | G5207 N-NSM
 #1439217 4 asks | G0154 V-FAI-3S
 #1439218 5 fish | G2486 N-ASM
*#1439219 6 will | G2532 CONJ
 #1439220 7 instead | G0473 PREP
 #1439221 8 fish | G2486 N-GSM
 #1439222 9 give | G1929 V-FAI-3S
 #1439223 10 him | G0846 P-DSM
 #1439224 11 serpent | G3789 N-ASM

## Luk 23:25 (Luke.23.25)
He released the man who had been thrown into prison for insurrection and murder, for whom they asked, but he delivered Jesus over to their will.
 #1439268 0 He | G1161 CONJ
 #1439269 1 released | G0630G V-AAI-3S
 #1439270 2 thrown | G0906G V-RPP-ASM
 #1439271 3 into | G1519 PREP
 #1439272 4 prison | G5438G N-ASF
 #1439273 5 for | G1223 PREP
 #1439274 6 insurrection | G4714 N-ASF
 #1439275 7 and | G2532 CONJ
 #1439276 8 murder | G5408 N-ASM
 #1439277 9 whom | G3739 R-ASM
 #1439278 10 asked | G0154 V-IMI-3P
 #1439279 11 but | G1161 CONJ
 #1439280 12 delivered | G3860 V-AAI-3S
 #1439281 13 Jesus | G2424G N-ASM-P party=divine
 #1439282 14 their | G0846 P-GPM
*#1439283 15 will | G2307 N-DSN

## Col 1:9 (Col.1.9)
And so, from the day we heard, we have not ceased to pray for you, asking that you may be filled with the knowledge of his will in all spiritual wisdom and understanding,
 #1495892 0 so | G1223 PREP unit "so" x2 content_part
 #1495893 0 so | G5124 D-ASN unit "so" x2 content_part
 #1495894 1 from | G0575 PREP
 #1495895 2 the | G3739 R-GSF
 #1495896 3 day | G2250 N-GSF
 #1495897 4 we | G2249 P-1NP
 #1495898 5 heard | G0191 V-AAI-1P
 #1495899 6 not | G3756 PRT-N NEGATOR
 #1495900 7 ceased | G3973 V-PMI-1P
 #1495901 8 pray | G4336 V-PNP-NPM
 #1495902 9 for | G5228 PREP
 #1495903 10 you | G5216 P-2GP
 #1495904 11 asking | G0154 V-PMP-NPM
 #1495905 12 that | G2443 CONJ
 #1495906 13 filled | G4137 V-APS-2P
 #1495907 14 knowledge | G1922 N-ASF
 #1495908 15 his | G0846 P-GSM
*#1495909 16 will | G2307 N-GSN
 #1495910 17 in | G1722 PREP
 #1495911 18 all | G3956 A-DSF
 #1495912 19 spiritual | G4152 A-DSF
 #1495913 20 wisdom | G4678 N-DSF
 #1495914 21 and | G2532 CONJ
 #1495915 22 understanding | G4907 N-DSF

## Rom 9:19 (Rom.9.19)
You will say to me then, “ Why does he still find fault? For who can resist his will?”
 #1478156 0 say | G4483 V-FAI-2S
 #1478157 1 me | G3427 P-1DS
 #1478158 2 then | G3767 CONJ
 #1478159 3 Why | G5101 I-ASN
 #1478160 4 still | G2089 ADV
 #1478161 5 find fault | G3201 V-PNI-3S
 #1478162 6 For | G1063 CONJ
 #1478163 7 who | G5101 I-NSM
 #1478164 8 can resist | G0436 V-RAI-3S
 #1478165 9 his | G0846 P-GSM
*#1478166 10 will | G1013 N-DSN

## 1Cor 12:11 (1Cor.12.11)
All these are empowered by one and the same Spirit, who apportions to each one individually as he wills.
 #1483384 0 All | G3956 A-APN unit "All" x2 content_part
 #1483385 0 All | G1161 CONJ unit "All" x2 content_part
 #1483386 1 these | G3778 D-APN
 #1483387 2 empowered | G1754 V-PAI-3S
 #1483388 3 one | G1520 A-NSN
 #1483389 4 and | G2532 CONJ
 #1483390 5 same | G0846 P-NSN
 #1483391 6 Spirit | G4151G N-NSN
 #1483392 7 apportions | G1244 V-PAP-NSN
 #1483393 8 each one | G1538 A-DSM
 #1483394 9 individually | G2398 A-DSF
 #1483395 10 as | G2531 CONJ
*#1483396 11 wills | G1014 V-PNI-3S

## Jam 1:18 (Jas.1.18)
Of his own will he brought us forth by the word of truth, that we should be a kind of firstfruits of his creatures.
*#1506885 0 will | G1014 V-AOP-NSM
 #1506886 1 us | G2248 P-1AP
 #1506887 2 forth | G0616 V-AAI-3S
 #1506888 3 word | G3056 N-DSM
 #1506889 4 truth | G0225 N-GSF
 #1506890 5 that | G1519 PREP
 #1506891 6 we | G2248 P-1AP
 #1506892 7 be | G1511 V-PAN
 #1506893 8 kind | G5100 X-ASF
 #1506894 9 firstfruits | G0536 N-ASF
 #1506895 10 his | G0846 P-GSM
 #1506896 11 creatures | G2938 N-GPN

EXISTING OBSERVATIONS (nature evidence or unmarked) on this part's occurrences:
#15897 [prior-capture/statement/UNMARKED, older] 4.5 The divine Spirit and joy: "the joy of the Holy Spirit" (1Th 1:6) [D1]; "filled with joy and with the Holy Spirit" (Act 13:52) [D1]; "joy in the Holy Spirit" (Rom 14:17) [D1]; "the fruit of the Spirit is love, joy …" (Gal 5:22) [D3]; Jesus "rejoiced in the Holy Spirit" (Luk 10:21) [D1]; "Restore to me the joy of your salvation, and uphold me with a willing spirit" (Psa 51:12) [H]; Revisit 2026-09-28: one of four spirits in Psa 51:10–17: right, Holy, willing, broken. See Batch F §5.
    nodes here: #1263218 #1263222 #1263223 #1263225 #1263226 #1263226 #1263226 #1263226; 23 elsewhere
#15980 [prior-capture/statement/evidence, older] 3.2 A hardened heart does not listen: "Pharaoh's heart was hardened, and he would not listen" (Exo 7:13, 22; 8:15, 19; 9:12); "They made their hearts diamond-hard lest they should hear the law … sent by his Spirit" (Zec 7:12) [D1]; "a hard forehead and a stubborn heart … not willing to listen" (Eze 3:7); "every one of you follows his stubborn, evil will [heart], refusing to listen to me" (Jer 16:12, d1); "did not obey or incline their ear, but … walked in the stubbornness of their evil hearts" (Jer 7:24; 11:8; 13:10); "if your heart turns away, and you will not hear" (Deu 30:17)
    nodes here: #1364631 #1364632 #1364649 #1364651 #1364653 #1340997 #1340998 #1341001 #1341002 #1364640; 33 elsewhere
#16318 [prior-capture/statement/evidence, older] Serving with all the heart and all the soul: "to serve the Lord your God with all your heart and with all your soul" (Deu 10:12; 11:13; Jos 22:5); "serve him with a whole heart and with a willing mind, for the Lord searches all hearts" (1Ch 28:9); "serve him faithfully with all your heart" (1Sa 12:24; 12:20); "direct your heart to the Lord and serve him only" (1Sa 7:3)
    nodes here: #1193119 #1193121 #1193122 #1193125 #1193126 #1193130 #1193133 #1193121 #1193121 #1193121; 20 elsewhere
#16451 [prior-capture/statement/UNMARKED, older] Spirit: "Restore to me the joy of your salvation, and uphold me with a willing spirit" (Psa 51:12) [H1]; "my spirit rejoices in God my Savior" (Luk 1:47) [H1].
    nodes here: #1263218 #1263222 #1263223 #1263225 #1263226 #1263226 #1263226 #1263226; 3 elsewhere
#16729 [prior-capture/statement/UNMARKED, older] Held and turned: "The king's heart is a stream of water in the hand of the Lord; he turns it wherever he will" (Pro 21:1); "the Lord … had turned the heart of the king of Assyria to them" (Ezr 6:22); "who put such a thing as this into the heart of the king" (Ezr 7:27); "God has put it into their hearts … handing over their royal power to the beast" (Rev 17:17); "his wisdom, which God had put into his mind" (2Ch 9:23)
    nodes here: #1280553 #1280564; 8 elsewhere
#16995 [prior-capture/statement/UNMARKED, older] 0. Data notes: Pre-filters from the handoff do not apply here. None of "Holy Spirit" (M61), "declares the Lord" (M42) or "Lord of hosts" (M72) falls in Batch C clusters. Nothing was removed.; "Seek my life" is one idiom, not inner seeking. About 40 of the 96 M83 verses are *biqqēš nephesh* — "seek (someone's) life" (1Sa 20:1; 23:15; 1Ki 19:10, 14; Jer 11:21; 19:7; 21:7; 22:25; 34:20–21; 44:30; 46:26; 49:37; Psa 35:4; 38:12; 40:14; 54:3; 63:9; 70:2; 86:14; Mat 2:20; Rom 11:3; etc.). Here *nephesh* is life as the object of hostile pursuit. It is reported in §7.5 and not mixed with the soul that seeks.; "Lacks sense" is "lacking heart" (H2638 + H3820A, d1): Pro 7:7; 9:4, 16; 10:13, 21; 11:12; 12:11; 15:21; 17:18; 24:30; 6:32; Ecc 10:3. H2638 "lacking" is filed under M18 Desire. It is a lack, not a desire. See §1.5. → Ruling R1.; "Pleasant" (H2896A *ṭôv*) is mostly generic "good / better". It accounts for 59 M18 pairs. The inner-being uses ("glad / merry / good of heart", "good to the soul", "better … in spirit") are kept in §1.6. Generic "better" is noted and not used (Num 11:18; Judg 9:2; Dan 1:15; 2Sa 18:3; Gen 1:21).; "Striving after wind" (H7469 *reʿût rûaḥ* "longing/pursuit" + rûaḥ *wind*, d1) is the Ecclesiastes refrain (Ecc 1:14; 2:11, 17, 26; 4:4, 6; 6:9). It is correctly a desire + wind pairing. See §1.9.; "Whole heart" is *lēv shālēm* (H8003 "complete", d1). It is filed under M34 Patience. In the verses it means an undivided, integral heart, not endurance. See §5.1. → Ruling R2.; "Contrite" (H1793A) is filed under M11 Turning. The verses are about a crushed spirit and heart (Psa 34:18; Isa 57:15), not about turning. They are kept in §8.4. → Ruling R3.; Misfiled tags, noted and not used: H6569 "refuse" = *dung*, read as "refuse" (M30): the flesh-skin-dung-burned sacrificial verses (Exo 29:14; Lev 4:11; 8:17; 16:27; Num 19:5); also Eze 32:5 "carcass" and Job 41:23 "folds of his flesh".; H0014 "be willing" filed under M30 because it appears as "would not" (1Ch 11:19; 2Sa 23:17 "he would not drink it"). It is kept only where it is the heart's or spirit's refusal (Exo 10:27; Deu 2:30; Eze 3:7).; "As you yourself live, I will not leave you" (2Ki 2:2, 4, 6; 4:30): an oath formula. H5800A "leave" → M30.; Gen 2:24 "leave … one flesh" → M30.
    nodes here: #1364631 #1364653; 115 elsewhere
#17012 [prior-capture/statement/evidence, older] The willing heart and the moved spirit — freewill: "From every man whose heart moves him" (Exo 25:2); "everyone whose heart stirred him, and everyone whose spirit moved him" (Exo 35:21) — heart and spirit in parallel, the same verb (*nādav*); "All … whose heart moved them … as a freewill offering" (Exo 35:29); "with a whole heart they had offered freely" (1Ch 29:9); "In the uprightness of my heart I have freely offered" (1Ch 29:17); "serve him with a whole heart and with a willing mind" (1Ch 28:9, where the word rendered mind is nephesh, soul); "My heart goes out to the commanders … who offered themselves willingly" (Judg 5:9)
    nodes here: #1193638 #1193639 #1193119 #1193121 #1193122 #1193125 #1113553 #1113558 #1193121 #1193121; 4 elsewhere
#17019 [prior-capture/statement/UNMARKED, older] Good Spirit [D1]: "You gave your good Spirit to instruct them" (Neh 9:20); "Teach me to do your will … Let your good Spirit lead me" (Psa 143:10).
    nodes here: #1263294 #1263299 #1263301; 3 elsewhere
#17066 [prior-capture/statement/UNMARKED, older] The Spirit wills: "one and the same Spirit, who apportions to each one individually as he wills" (1Co 12:11) [D1].
    nodes here: #1483391 #1483396
#17141 [prior-capture/statement/UNMARKED, older] Revisit 2026-09-28: Read in context, Psa 51:17 ends a sequence of four spirits: right (v10), Holy (v11), willing (v12), broken (v17).; Isa 57:15 continues: "I will not contend forever … for the spirit would grow faint before me" (57:16).; See Batch F §5 for the full crushing vocabulary by agent.
    nodes here: #1263225; 8 elsewhere
#17157 [prior-capture/statement/UNMARKED, older] Unwillingness to listen: "they are not willing to listen to me: because all the house of Israel have a hard forehead and a stubborn heart" (Eze 3:7).
    nodes here: #1364631 #1364632 #1364649 #1364651 #1364653 #1364640
#17261 [prior-capture/statement/UNMARKED, older] b. The human spirit: *A willing spirit:* Psa 51:12; "The spirit indeed is willing, but the flesh is weak" (Mat 26:41; Mar 14:38).; *A different spirit:* "Caleb, because he has a different spirit and has followed me fully" (Num 14:24).; *Guarded:* "So guard yourselves in your spirit, and let none of you be faithless" (Mal 2:15–16).
    nodes here: #1263225 #1263226 #1415873 #1415875 #1415877 #1415878 #1427196 #1427198 #1427200 #1427201 #1415873 #1415877 #1427196 #1427200; 9 elsewhere
#17270 [prior-capture/statement/evidence, older] 3.1 Parallel and interchangeable (poetic pairing): *Heart // spirit:*; "Create in me a clean heart … renew a right spirit within me" (Psa 51:10); "a broken spirit; a broken and contrite heart" (Psa 51:17); "brokenhearted … crushed in spirit" (Psa 34:18); "revive the spirit of the lowly … the heart of the contrite" (Isa 57:15); "my spirit faints within me; my heart within me is appalled" (Psa 143:4); "Every heart will melt … every spirit will faint" (Eze 21:7); "heart was not steadfast … spirit was not faithful" (Psa 78:8); "meditate in my heart … my spirit made a diligent search" (Psa 77:6); "whose heart stirred him … whose spirit moved him" (Exo 35:21); "gladness of heart … pain of heart … breaking of spirit" (Isa 65:14); Aramaic: "his heart was lifted up and his spirit was hardened" (Dan 5:20); *Soul // spirit:*; "My soul yearns for you in the night; my spirit within me earnestly seeks you" (Isa 26:9); "the anguish of my spirit … the bitterness of my soul" (Job 7:11); Hannah: "troubled in spirit … pouring out my soul" (1Sa 1:15); "My soul magnifies the Lord, and my spirit rejoices in God my Savior" (Luk 1:46–47); *Heart // soul:*; "wisdom will come into your heart, and knowledge will be pleasant to your soul" (Pro 2:10); "take counsel in my soul and have sorrow in my heart" (Psa 13:2); "he who weighs the heart … he who keeps watch over your soul" (Pro 24:12); English-only parallels, not supported by the tags [verify]: "When the cares of my heart are many, your consolations cheer my soul" (Psa 94:19). Only *nephesh* is tagged; the ESV "heart" there is not an M47 word.; "When my soul was embittered, when I was pricked in heart" (Psa 73:21). The tag is H3824 on "soul". [lexical] The Hebrew is probably *lēvāv* // kidneys, with the ESV swapping them.; *Heart // mind:* "a whole heart … a willing mind" (1Ch 28:9, where "mind" = nephesh); "whole heart … single mind" (1Ch 12:38); Heb 8:10 vs 10:16 (heart and mind swap places).; *Cross-rendering in the ESV:*; nephesh → "heart" (Exo 23:9; Jer 15:1; Pro 19:18; 29:17; Lev 26:16; 1Sa 2:33; 2Sa 3:21; 1Sa 23:20; Psa 35:25); nephesh → "spirit" (Lam 1:16); nephesh → "mind" (1Sa 2:35; 1Ch 28:9); psychē → "heart / heartily / fainthearted" (Eph 6:6; Col 3:23; Heb 12:3) and → "minds" (Act 14:2; 15:24); rûaḥ → "mind" (1Ch 28:12; Eze 11:5; 20:32)
    nodes here: #1193121 #1193122 #1193125 #1193126 #1492529 #1193121; 127 elsewhere
#17314 [prior-capture/statement/UNMARKED, older] 5. (c) Errors realigned: Ch 5, "exhaustion". Ch 5 v3 called Job 10:1, Ecc 2:17 and Jon 4:3 "a third kind of hating one's life, which is exhaustion rather than discipleship". The verses give their own ground: Job: bitterness of soul; the Preacher: "what is done under the sun was grievous to me"; Jonah: anger that God spared Nineveh (4:1–4); faintness comes only with the second wish (4:8); The frame came from M47 batch G §6. Ch 5 now gives each ground. Ch 2 already read Jonah correctly.; Ch 4, Pro 21:1. It was listed among the "materials" for the state a heart is in. It is a heart being directed, "wherever he will", and "will" is the delight word. It is now set apart in Ch 4 and placed in 13.1 *Delight*.
    nodes here: #1280553 #1280564; 4 elsewhere
#17402 [prior-capture/statement/UNMARKED, older] 13 | 1Th 3:1 | willing |
    nodes here: #1497242
#17422 [prior-capture/statement/evidence, older] Is inherited: *"your will is to do your father's desires"* (Joh 8:44)
    nodes here: #1454283 #1454286
#17425 [prior-capture/statement/evidence, older] The will of God, which lasts. *"no longer for human passions but for the will of God. For the time that is past suffices for doing what the Gentiles want to do"* (1Pe 4:2–3). *"the world is passing away along with its desires, but whoever does the will of God abides forever"* (1Jo 2:17). The desires pass away; the doing of his will lasts.
    nodes here: #1510699 #1510702
#17513 [prior-capture/statement/UNMARKED, older] Reading: God's not delighting in sacrifice (40:6) and the speaker's delight to do God's will (40:8) use the same root, with God first and the man second. The delight is in doing, and the law is "within my heart".
    nodes here: #1263932 #1263935 #1263938 #1263944 #1263938 #1263938
#17573 [prior-capture/statement/UNMARKED, older] Psa 40:8. *"I delight to do your will, O my God; your law is within my heart."* It follows *"In sacrifice and offering you have not delighted, but you have given me an open ear"* (40:6).
    nodes here: #1263932 #1263935 #1263938 #1263944 #1263938 #1263938; 2 elsewhere
#17604 [prior-capture/statement/UNMARKED, older] Psa 40:6–8 | "sacrifice and offering" | "you have given me an open ear"; "I delight to do your will … your law is within my heart"
    nodes here: #1263932 #1263935 #1263938 #1263944 #1263938 #1263938; 1 elsewhere
#17653 [prior-capture/statement/UNMARKED, older] willing at a cost | 1Th 3:1 | willing to be alone because the not-knowing could not be borne
    nodes here: #1497242
#17664 [prior-capture/statement/UNMARKED, older] 1Th 3:1–3 (*Wishing*). "when we could bear it no longer, we were willing to be left behind at Athens alone".
    nodes here: #1497240 #1497242
#17675 [prior-capture/statement/UNMARKED, older] 2.2 D1. Doing the will of God (23 verses): The current 10.7 *A will under another* holds four pieces: Psa 143:10, Col 1:9, Eph 6:6 and Gethsemane. The group adds what the verses say about God's will as something a person prays, knows, does or fails to do.
    nodes here: #1263294 #1495909 #1492526
#17684 [prior-capture/statement/UNMARKED, older] Route A: *"Bless the Lord, all his hosts, his ministers, who do his will!"* (Psa 103:21). This is angels doing his will. Home: 13.2.
    nodes here: #1264790 #1264795 #1264799 #1264795
#17706 [prior-capture/statement/UNMARKED, older] W1 The will unchecked | Dan 11:3, 16; Neh 9:24, 37; Mat 17:12; Mar 9:13 | Doing as one wills: kings, and a people over its enemies. Seen from below: "we are in great distress". | 10.7 *The will made absolute*, extended
    nodes here: #1380709 #1380715; 3 elsewhere
#17708 [prior-capture/statement/UNMARKED, older] W2 A will bent to a crowd or to please | Mat 27:15, 17, 21; Mar 15:9; Luk 23:20, 25; Act 24:27; Act 25:9 | Pilate tries and gives way. Felix and Festus bend to please. | 10.7 *A plan meets another person's will*, *It can bend to a crowd*, extended
    nodes here: #1439283
#17938 [prior-capture/statement/UNMARKED, older] A will that changes when the cost appears. In Ruth, the nearer redeemer first says *"I will redeem it"* about the land (Rut 4:4). When he hears that Ruth comes with it: *"I cannot redeem it for myself, lest I impair my own inheritance"* (4:6). It is the same man in the same scene. His will turns when his own inheritance is touched.: Set against him is Boaz: *"if he is not willing to redeem you, then, as the Lord lives, I will redeem you"* (3:13).; Boaz leaves room for the other man's will, by law and in public at the gate.; He binds his own will by oath.; Ruth's choice frames it: *"you have not gone after young men"* (3:10).
    nodes here: #1116288 #1116292; 2 elsewhere
#17946 [prior-capture/statement/UNMARKED, older] A tension left standing. *"But they would not listen to the voice of their father, for it was the will of the Lord to put them to death"* (1Sa 2:25). "Will" is the delight word.: Set against Eze 18:32, "I have no pleasure in the death of anyone", the verses seem to pull apart.; The passage gives the setting: sin *"against the Lord"* with no one to intercede (2:25a). It also sets Samuel beside them, growing *"in favor with the Lord and also with man"* (2:26).; I do not reconcile the two. They stand as Isa 53:10 stands in 13.1.
    nodes here: #1129520 #1129527 #1129531; 4 elsewhere
#18306 [prior-capture/face/UNMARKED, older] Face: L31. Bound by law while living; Hits / verses: 6 / 6; What differs: Marriage law; a will; Example verses: Rom 7:1–3; 1Cor 7:39; Heb 9:17
    nodes here: #1503887; 4 elsewhere
#19217 [prior-capture/statement/UNMARKED, older] Psa 51:9 → 51:10 "Create in me a clean heart, O God, and renew a right spirit within me". New in v3: when God is asked to hide his face *from the sin*, the next request places the remedy in the heart and spirit. The seat is where the cleansing is to happen. The requests go on: "Cast me not away from your presence, and take not your Holy Spirit from me" (51:11), then "uphold me with a willing spirit" (51:12). The face hidden from the sin (51:9) is set against the presence not withdrawn from the person (51:11). Between them stand two spirits: God's, which is not to be taken away, and the human's, which is to be renewed and made willing.; New in v3: Psa 102:2 ("Do not hide your face from me in the day of my distress") → 102:4 "My heart is struck down like grass and has withered; I forget to eat my bread". The distress of 102:2 is a withered heart, and it reaches the body: the sufferer forgets to eat. It is the same movement as Psa 44:25 ("our belly clings to the ground").; New in v3: Psa 27:9 ← 27:8 "You have said, 'Seek my face.' My heart says to you, 'Your face, Lord, do I seek.'" The heart seeks the face one verse before it asks that the face not be hidden. The petition "Hide not your face" (27:9) is the voice of a heart already turned toward the face. What hiddenness would cut off is the heart's own seeking.; New in v3: Psa 69:17 → 69:20 "Reproaches have broken my heart, so that I am in despair. I looked for pity, but there was none". The "distress" of 69:17 is named three verses later as a broken heart that finds no comforter. The hidden face of 69:17 and the absent human pity of 69:20 are the same lack, felt from God and from people. In between, the petition names the soul: "Draw near to my soul, redeem me" (69:18). The opposite of the hidden face is God drawing near to the soul.; New in v3, the resolution in the heart: Psa 22:24 ("he has not hidden his face from him, but has heard") → 22:26 "The afflicted shall eat and be satisfied; those who seek him shall praise the Lord! May your hearts live forever!" When the face is not hidden, the outcome lands in hearts that live. It is the reverse of the withered heart that forgets to eat (Psa 102:4): here the afflicted eat, and the hearts live.
    nodes here: #1263223 #1263225 #1263226 #1263226; 12 elsewhere
#19417 [prior-capture/statement/UNMARKED, older] 1.8 Before the ages, not from works: *"because of his own purpose and grace, which he gave us in Christ Jesus before the ages began"* (2Ti 1:9).; *"though they were not yet born and had done nothing either good or bad—in order that God's purpose of election might continue, not because of works but because of him who calls"* (Rom 9:11).; *"according to the purpose of him who works all things according to the counsel of his will"* (Eph 1:11).; *"the mystery of his will, according to his purpose, which he set forth in Christ as a plan for the fullness of time, to unite all things in Christ"* (Eph 1:9–10).; *"This was according to the eternal purpose that he has realized in Christ Jesus our Lord"* (Eph 3:11).; *"whom God put forward as a propitiation by his blood … This was to show God's righteousness"* (Rom 3:25).
    nodes here: #1492981 #1492982 #1492985 #1492987 #1493049 #1493052 #1493054; 12 elsewhere
#20116 [prior-capture/statement/UNMARKED, older] G1013 | *boulēma* | plan | plan (Act 27:43), will (Rom 9:19)
    nodes here: #1478166; 1 elsewhere
#20126 [prior-capture/statement/evidence, older] God's will (route A, for 13.1): *"Of his own will he brought us forth"* (Jam 1:18); *"not wishing that any should perish"* (2Pe 3:9); *"when God desired to show more convincingly … the unchangeable character of his purpose"* (Heb 6:17), where will and purpose stand in one sentence; *"who can resist his will?"* (Rom 9:19); the Spirit *"apportions to each one individually as he wills"* (1Co 12:11)
    nodes here: #1506885 #1478164 #1478166 #1483391 #1483396; 2 elsewhere
#20133 [prior-capture/statement/UNMARKED, older] God's call: *"In returning and rest you shall be saved; in quietness and in trust shall be your strength." But you were unwilling* (Isa 30:15); *"Israel would not submit to me"* (Psa 81:11); *"not willing to listen to me: because all the house of Israel have a hard forehead and a stubborn heart"* (Eze 3:7).
    nodes here: #1364631 #1364632 #1364649 #1364651 #1364653 #1364640; 8 elsewhere
#20170 [prior-capture/statement/UNMARKED, older] Asked of God: *"Create in me a clean heart, O God, and renew a right spirit within me … take not your Holy Spirit from me. Restore to me the joy of your salvation, and uphold me with a willing spirit"* (Psa 51:10–12). Clean heart, right spirit, Holy Spirit and willing spirit are asked for in one prayer. The willing spirit is something God upholds.
    nodes here: #1263218 #1263222 #1263223 #1263225 #1263226 #1263226 #1263226 #1263226; 11 elsewhere
#20203 [prior-capture/statement/UNMARKED, older] The Spirit wills: *"one and the same Spirit, who apportions to each one individually as he wills"* (1Co 12:11).
    nodes here: #1483391 #1483396
#20211 [prior-capture/statement/evidence, older] The heart and spirit are named with planning (Pro 16:9, Psa 140:2) and with willing: hardened, stubborn or lifted up (Exo 10:27, Deu 2:30, Eze 3:7, Psa 81:12, Deu 29:19, Dan 5:20), or willing (Exo 35:21 to 35:22, 2Ch 29:31, Psa 51:12).
    nodes here: #1364631 #1364651 #1364653 #1024826 #1024827 #1205253 #1205254 #1263225 #1263226; 19 elsewhere
#20329 [prior-capture/statement/UNMARKED, older] Psa 51:12: Ch 6 takes "a willing spirit" as the human spirit; the verse does not say whose.
    nodes here: #1263225 #1263226
#20418 [prior-capture/statement/UNMARKED, older] Psa 51:12 | the willing spirit (Ch 6) | yes, for the spirit | willingness asked of God (#1986)
    nodes here: #1263225 #1263226
#23405 [layer-2/pairing/evidence, older] Qualifiers give the moral quality of the thoughts: evil in Gen 6:5, Psa 56:5, Psa 64:5, Isa 59:7, Eze 38:10, Mat 9:4, Mat 15:19 and Mar 7:21; righteous against wicked in Pro 12:5 and Pro 15:26, upright in Pro 21:29, prudent in Pro 14:15, proud in Luk 1:51, futile in 1Cor 3:20, at ease in Job 12:5; in Phili 4:8 what is true, honorable, just and pure is what to think on, and in Heb 4:12 the word discerns the thoughts.
    nodes here: #1193138 #1193121 #1193125 #1193150 #1142414 #1142427 #1142437 #1142439; 55 elsewhere; traces #22905 #22907 #22910 #22911
