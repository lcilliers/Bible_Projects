# read2 packet: desire / will; willing; willingly; wills -- step 2.1 (what stands with the subgroup's words in each verse, read from the stored structure) -- part 3 of 7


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

AUTOMATIC SPLIT: the subgroup is over its caps (232 occurrences, 69 codes), so it is read in parts: one part holds whole meanings (the occurrences of a lettered code stay together) and a meaning too large for a part is cut in batches of verses. This part holds 55 of the 232 occurrences, on the codes G1487I, G1510, G1596, G1635, G2307, G2309, G2532, G3195, G3303, G3333, G4218, H0014, H0518I, H1644G, H1961, H2654A, H2656, H3254G, H3426, H3808, H4994, H5081G, H5414G, H6485I, H7522; other occurrences in these verses are not yours to read in this part.
SUBGROUP 'will; willing; willingly; wills' -- definition so far: Choosing or consenting: the will, being ready, acting by consent, and willing as a verb. [judged from the meaning of the surfaces in context, packet 65, run RUN-20261130_101032_186-COLLECTIONBUILD]
surfaces: will; willing; willing to; willingly; wills
55 occurrences in 47 verses

CODES (lettered code | surfaces here | gloss (a label) | sense head):
- G1487I | will | if: is[question] | if: is[question]
- G1510 | will | to be | to be
- G1596 | willingly | voluntarily | voluntarily
- G1635 | willingly | voluntarily | voluntarily
- G2307 | will | will/desire | will/desire
- G2309 | will, wills | to will/desire | to will/desire
- G2532 | will | and | and
- G3195 | will | to ensue | to ensue
- G3303 | will | on the other hand | on the other hand
- G3333 | will | to summon | to summon
- G4218 | will | once/when | once/when
- H0014 | will, willing | be willing | be willing
- H0518I | Will | if: surely yes | surely yes
- H1644G | will | to drive out: drive out | drive out
- H1961 | will | to be | to be
- H2654A | will | to delight in | to delight in
- H2656 | will | pleasure | pleasure
- H3254G | will | to add: again | again/continue/more[instances]
- H3426 | will | there | there
- H3808 | will | not | not
- H4994 | will | please | please
- H5081G | willing | noble: willing | willing
- H5414G | will, willingly | to give: give | give/deliver/send/produce
- H6485I | will | to reckon: visit | visit/inspect
- H7522 | will | acceptance | acceptance

DIFFERING SURFACES: these codes carry different surfaces within the subgroup; the lexicon is given for them only. State why the surfaces differ.
- G2309 surfaces ['will', 'wills']; meaning tree: to will, decide, want to; wish, desire / <b>to exercise the will,</b> properly by an unimpassioned operation; <b>to be willing, wish</b> <ref='Mat.17.4'>Mt. 17:4</ref>; <b>to be inclined, disposed,</b> <ref='Rom.13.3'>Rom. 13:3;</ref> <b>to choose, decide</b> <ref='Luk.1.62'>Lk. 1:62</ref>; <b>to intend, design,</b> <ref='Luk.14.28'>Lk. 14:28</ref>; <b>to will,</b> <ref='Jhn.5.21; 21:22'>Jn. 5:21; 21:22</ref>; <greek>ἤθελον</greek>, <b>I could wish,</b> <ref='Gal.4.20'>Gal. 4:20</ref>
- H0014 surfaces ['will', 'willing']; meaning tree: to be willing, consent / (Qal) / to be willing / to consent, yield to, accept / to desire
- H5414G surfaces ['will', 'willingly']; meaning tree: to give, put, set / (Qal) / to give, bestow, grant, permit, ascribe, employ, devote, consecrate, dedicate, pay wages, sell, exchange, lend, commit, entrust, give over, deliver up, yield produce, occasion, produce, requite to, report, mention, utter, stretch out, extend / to put, set, put on, put upon, set, appoint, assign, designate / to make, constitute / (Niphal) / to be given, be bestowed, be provided, be entrusted to, be granted to, be permitted, be issued, be published, be uttered, be assigned / to be set, be put, be made, be inflicted / (Hophal) / to be given, be bestowed, be given up, be delivered up / to be put upon

PAIRINGS (WordNet, subgroup surface with a partner surface of this collection; partner stands in these verses of the part):
- willing ~ inclined (similar, weight 1); in: none of this part

VERSES (* = occurrence of the subgroup; each word #id, position, surface | code morph):
## Isa 53:10 (Isa.53.10)
Yet it was the will of the Lord to crush him; he has put him to grief; when his soul makes an offering for guilt, he shall see his offspring; he shall prolong his days; the will of the Lord shall prosper in his hand.
*#1298234 0 will | H2654A HVqp3ms
 #1298235 1 Lord | H3068G HNpt party=divine unit "Lord" x2 head
 #1298236 1 and | H9002 HC unit "Lord" x2 prefix
 #1298237 2 crush | H1792 HVpcc
 #1298238 3 grief | H2470I HVhp3ms unit "grief" x2 head
 #1298239 3 him | H9033 HSp3ms unit "grief" x2 suffix
 #1298240 4 when | H0518A HTc
 #1298241 5 soul | H5315G HNcfsc
 #1298242 6 makes | H7760A HVqi3fs
 #1298243 7 guilt | H0817 HNcmsa
 #1298244 8 he | H9023 HSp3ms
 #1298245 9 see | H7200G HVqi3ms
 #1298246 10 offspring | H2233H HNcmsa
 #1298247 11 prolong | H0748 HVhi3ms
 #1298248 12 days | H3117G HNcmpa
*#1298249 13 will | H2656 HNcmsc unit "will" x2 head
 #1298250 13 and | H9002 HC unit "will" x2 prefix
 #1298251 14 Lord | H3068G HNpt party=divine
 #1298252 15 prosper | H6743B HVqi3ms unit "prosper" x2 head
 #1298253 15 his | H9023 HSp3ms unit "prosper" x2 suffix
 #1298254 16 hand | H3027G HNcbsc unit "hand" x2 head
 #1298255 16 in/on/with | H9003 HR unit "hand" x2 prefix

## Lev 26:21 (Lev.26.21)
“Then if you walk contrary to me and will not listen to me, I will continue striking you, sevenfold for your sins.
 #1030577 0 walk | H1980I HVqi2mp unit "walk" x3 content_part
 #1030578 0 if | H0518A HTc unit "walk" x3 content_part
 #1030579 0 and | H9002 HC unit "walk" x3 prefix
 #1030580 1 contrary | H7147 HNcmsa unit "contrary" x3 content_part
 #1030581 1 contrary | H5973A HRd unit "contrary" x3 content_part
 #1030582 1 me | H9030 HSp1bs unit "contrary" x3 suffix
*#1030583 2 will | H0014 HVqi2mp unit "will" x3 content_part
*#1030584 2 will | H3808 HTn NEGATOR unit "will" x3 content_part
 #1030585 2 and | H9002 HC unit "will" x3 prefix
 #1030586 3 listen | H8085G HVqcc unit "listen" x2 head
 #1030587 3 to/for | H9005 HR unit "listen" x2 prefix
*#1030588 4 will | H3254G HVqq1cs unit "will" x3 head
 #1030589 4 to/for | H9005 HRd unit "will" x3 prefix
 #1030590 4 me | H9030 HSp1bs unit "will" x3 suffix
 #1030591 5 striking | H4347 HNcfsa unit "striking" x3 content_part
 #1030592 5 striking | H5921A HRd unit "striking" x3 content_part
 #1030593 5 you | H9036 HSp2mp unit "striking" x3 suffix
 #1030594 6 sevenfold | H7651 HAcbsa
 #1030595 7 your | H9026 HSp2mp
 #1030596 8 sins | H2403B HNcfpc unit "sins" x2 head
 #1030597 8 like/as | H9004 HR unit "sins" x2 prefix

## Mat 24:6 (Matt.24.6)
And you will hear of wars and rumors of wars. See that you are not alarmed, for this must take place, but the end is not yet.
 #1410415 0 And | G1161 CONJ
*#1410416 1 will | G3195 V-FAI-2P
 #1410417 2 hear | G0191 V-PAN
 #1410418 3 wars | G4171 N-APM
 #1410419 4 and | G2532 CONJ
 #1410420 5 rumors | G0189 N-APF
 #1410421 6 wars | G4171 N-GPM
 #1410422 7 See | G3708G V-PAM-2P
 #1410423 8 not | G3361 PRT-N NEGATOR
 #1410424 9 alarmed | G2360 V-PPM-2P
 #1410425 10 for | G1063 CONJ
 #1410426 11 must | G1163 V-PAI-3S
 #1410427 12 take place | G1096 V-2ADN
 #1410428 13 but | G0235 CONJ
 #1410429 14 end | G5056 N-NSN
 #1410430 15 is | G1510 V-PAI-3S
 #1410431 16 yet | G3768 ADV-N NEGATOR

## Joh 1:13 (John.1.13)
who were born, not of blood nor of the will of the flesh nor of the will of man, but of God.
 #1450271 0 who | G3739 R-NPM
 #1450272 1 born | G1080 V-API-3P
 #1450273 2 not | G3756 PRT-N NEGATOR
 #1450274 3 of | G1537 PREP
 #1450275 4 blood | G0129G N-GPN
 #1450276 5 nor | G3761 CONJ-N NEGATOR
 #1450277 6 of | G1537 PREP
*#1450278 7 will | G2307 N-GSN
 #1450279 8 flesh | G4561 N-GSF
 #1450280 9 nor | G3761 CONJ-N NEGATOR
 #1450281 10 of | G1537 PREP
*#1450282 11 will | G2307 N-GSN
 #1450283 12 man | G0435G N-GSM party=human
 #1450284 13 but | G0235 CONJ
 #1450285 14 of | G1537 PREP
 #1450286 15 God | G2316 N-GSM-T party=divine

## Joh 5:30 (John.5.30)
“ I can do nothing on my own. As I hear, I judge, and my judgment is just, because I seek not my own will but the will of him who sent me.
 #1450428 0 I | G1473
 #1450429 1 can | G1410 V-PNI-1S
 #1450430 2 do | G4160G V-PAN
 #1450431 3 nothing | G3756 PRT-N NEGATOR unit "nothing" x2 content_part
 #1450432 3 nothing | G3762 A-ASN unit "nothing" x2 content_part
 #1450433 4 my own | G1683 F-1GSM
 #1450434 5 As | G2531 CONJ
 #1450435 6 hear | G0191 V-PAI-1S
 #1450436 7 judge | G2919 V-PAI-1S
 #1450437 8 and | G2532 CONJ
 #1450438 9 my | G1699 S-1SNSF
 #1450439 10 judgment | G2920 N-NSF
 #1450440 11 is | G1510 V-PAI-3S
 #1450441 12 just | G1342 A-NSF
 #1450442 13 because | G3754H CONJ
 #1450443 14 seek | G2212 V-PAI-1S
 #1450444 15 not | G3756 PRT-N NEGATOR
 #1450445 16 own | G1699 S-1SNSF
*#1450446 17 will | G2307 N-ASN
 #1450447 18 but | G0235 CONJ
*#1450448 19 will | G2307 N-ASN
 #1450449 20 sent | G3992 V-AAP-GSM
 #1450450 21 me | G3165 P-1AS

## Joh 6:38 (John.6.38)
For I have come down from heaven, not to do my own will but the will of him who sent me.
 #1450550 0 For | G3754H CONJ
 #1450551 1 come down | G2597 V-RAI-1S
 #1450552 2 from | G0575 PREP
 #1450553 3 heaven | G3772 N-GSM
 #1450554 4 not | G3756 PRT-N NEGATOR
 #1450555 5 to | G2443 CONJ
 #1450556 6 do | G4160G V-PAS-1S
 #1450557 7 my | G1699 S-1SASN
*#1450558 8 will | G2307 N-ASN
 #1450559 9 but | G0235 CONJ
*#1450560 10 will | G2307 N-ASN
 #1450561 11 sent | G3992 V-AAP-GSM
 #1450562 12 me | G3165 P-1AS

## Joh 6:39 (John.6.39)
And this is the will of him who sent me, that I should lose nothing of all that he has given me, but raise it up on the last day.
 #1450563 0 And | G1161 CONJ
 #1450564 1 this | G3778 D-NSN
 #1450565 2 is | G1510 V-PAI-3S
*#1450566 3 will | G2307 N-NSN
 #1450567 4 who | G3588
 #1450568 5 sent | G3992 V-AAP-GSM
 #1450569 6 me | G3165
 #1450570 7 that | G2443 PREP
 #1450571 8 lose | G0622 V-AAS-1S
 #1450572 9 nothing | G3361 PRT-N NEGATOR unit "nothing" x2 content_part
 #1450573 9 nothing | G0846 P-GSN unit "nothing" x2 content_part
 #1450574 10 all | G3956 A-ASN
 #1450575 11 that | G3739 R-ASN
 #1450576 12 given | G1325 V-RAI-3S
 #1450577 13 me | G3427 P-1DS
 #1450578 14 but | G0235 CONJ
 #1450579 15 raise | G0450 V-AAS-1S
 #1450580 16 it | G0846 P-ASN
 #1450581 17 on | G1722 PREP
 #1450582 18 last | G2078 A-DSF
 #1450583 19 day | G2250 N-DSF

## Joh 9:31 (John.9.31)
We know that God does not listen to sinners, but if anyone is a worshiper of God and does his will, God listens to him.
 #1450823 0 know | G6063 V-RAI-1P
 #1450824 1 that | G3754G CONJ
 #1450825 2 God | G2316 N-NSM-T party=divine
 #1450826 3 not | G3756 PRT-N NEGATOR
 #1450827 4 listen | G0191 V-PAI-3S
 #1450828 5 sinners | G0268 A-GPM
 #1450829 6 but | G0235 CONJ
 #1450830 7 if | G1437 COND
 #1450831 8 anyone | G5100 X-NSM
 #1450832 9 is | G1510 V-PAS-3S
 #1450833 10 worshiper | G2318 A-NSM
 #1450834 11 and | G2532 CONJ
 #1450835 12 does | G4160G V-PAS-3S
 #1450836 13 his | G0846 P-GSM
*#1450837 14 will | G2307 N-ASN
 #1450838 15 listens | G0191 V-PAI-3S
 #1450839 16 him | G3778 P-GSM

## Joh 21:23 (John.21.23)
So the saying spread abroad among the brothers that this disciple was not to die; yet Jesus did not say to him that he was not to die, but, “ If it is my will that he remain until I come, what is that to you?”
 #1451496 0 So | G3767 CONJ
 #1451497 1 the | G3778 D-NSM
 #1451498 2 saying | G3056 N-NSM
 #1451499 3 spread abroad | G1831 V-2AAI-3S
 #1451500 4 among | G1519 PREP
 #1451501 5 brothers | G0080 N-APM party=human
 #1451502 6 that | G3754G CONJ
 #1451503 7 this | G1565 D-NSM
 #1451504 8 disciple | G3101 N-NSM party=human
 #1451505 9 not | G3756 PRT-N NEGATOR
 #1451506 10 die | G0599 V-PAI-3S
 #1451507 11 yet | G2532 CONJ
 #1451508 12 Jesus | G2424G N-NSM-P party=divine
 #1451509 13 not | G3756 PRT-N NEGATOR
 #1451510 14 say | G2036 V-2AAI-3S
 #1451511 15 him | G0846 P-DSM
 #1451512 16 that | G3754G CONJ
 #1451513 17 not | G3756 PRT-N NEGATOR
 #1451514 18 die | G0599 V-PAI-3S
 #1451515 19 but | G0235 CONJ
 #1451516 20 If | G1437 COND
*#1451517 21 will | G2309 V-PAS-1S
 #1451518 22 he | G0846 P-ASM
 #1451519 23 remain | G3306 V-PAN
 #1451520 24 until | G2193 PREP
 #1451521 25 come | G2064 V-PNI-1S
 #1451522 26 what | G5101 I-NSN
 #1451523 27 to | G4314 PREP
 #1451524 28 you | G4571 P-2AS

## Act 18:21 (Acts.18.21)
But on taking leave of them he said, “I will return to you if God wills,” and he set sail from Ephesus.
 #1462792 0 But | G0235 CONJ
 #1462793 1 leave | G0657 V-AMP-NSM
 #1462794 2 them | G0846 P-DPM
 #1462795 3 said | G2036 V-2AAP-NSM
 #1462796 4 return | G3825 ADV unit "return" x2 content_part
 #1462797 4 return | G0344 V-FAI-1S unit "return" x2 content_part
 #1462798 5 to | G4314 PREP
 #1462799 6 you | G5209 P-2AP
 #1462800 7 God | G2316 N-GSM-T party=divine
*#1462801 8 wills | G2309 V-PAP-GSM
 #1462802 9 and | G2532 CONJ
 #1462803 10 set sail | G0321 V-API-3S
 #1462804 11 from | G0575 PREP
 #1462805 12 Ephesus | G2181 N-GSF-L

## Rom 8:20 (Rom.8.20)
For the creation was subjected to futility, not willingly, but because of him who subjected it, in hope
 #1476855 0 For | G1063 CONJ
 #1476856 1 creation | G2937 N-NSF
 #1476857 2 subjected | G5293 V-2API-3S
 #1476858 3 futility | G3153 N-DSF
 #1476859 4 not | G3756 PRT-N NEGATOR
*#1476860 5 willingly | G1635 A-NSF
 #1476861 6 but | G0235 CONJ
 #1476862 7 because | G1223 PREP
 #1476863 8 subjected | G5293 V-2AAP-ASM
 #1476864 9 in | G1909 PREP
 #1476865 10 hope | G1680 N-DSF

## Rom 12:2 (Rom.12.2)
Do not be conformed to this world, but be transformed by the renewal of your mind, that by testing you may discern what is the will of God, what is good and acceptable and perfect.
 #1477037 0 Do | G2532 CONJ
 #1477038 1 not | G3361 PRT-N NEGATOR
 #1477039 2 conformed | G4964 V-PEM-2P
 #1477040 3 this | G3778 D-DSM
 #1477041 4 world | G0165G N-DSM
 #1477042 5 but | G0235 CONJ
 #1477043 6 transformed | G3339 V-PPM-2P
 #1477044 7 renewal | G0342 N-DSF
 #1477045 8 mind | G3563 N-GSM
 #1477046 9 that | G1519 PREP
 #1477047 10 testing | G1381 V-PAN
 #1477048 11 you | G5209 P-2AP
 #1477049 12 what | G5101 I-NSN
*#1477050 13 will | G2307 N-NSN
 #1477051 14 God | G2316 N-GSM-T party=divine
 #1477052 15 good | G0018 A-NSN
 #1477053 16 and | G2532 CONJ
 #1477054 17 acceptable | G2101 A-NSN
 #1477055 18 and | G2532 CONJ
 #1477056 19 perfect | G5046 A-NSN

## 1Cor 4:19 (1Cor.4.19)
But I will come to you soon, if the Lord wills, and I will find out not the talk of these arrogant people but their power.
 #1481997 0 But | G1161 CONJ
 #1481998 1 come | G2064 V-FDI-1S
 #1481999 2 to | G4314 PREP
 #1482000 3 you | G5209 P-2AP
 #1482001 4 soon | G5030 ADV
 #1482002 5 if | G1437 COND
 #1482003 6 Lord | G2962G N-NSM-T party=divine
*#1482004 7 wills | G2309 V-AAS-3S
 #1482005 8 and | G2532 CONJ
 #1482006 9 find out | G1097 V-FDI-1S
 #1482007 10 not | G3756 PRT-N NEGATOR
 #1482008 11 talk | G3056 N-ASM
 #1482009 12 arrogant people | G5448 V-RPP-GPM
 #1482010 13 but | G0235 CONJ
 #1482011 14 power | G1411 N-ASF

## 2Cor 8:5 (2Cor.8.5)
and this, not as we expected, but they gave themselves first to the Lord and then by the will of God to us.
 #1488103 0 and | G2532 CONJ
 #1488104 1 not | G3756 PRT-N NEGATOR
 #1488105 2 as | G2531 CONJ
 #1488106 3 expected | G1679 V-AAI-1P
 #1488107 4 but | G0235 CONJ
 #1488108 5 gave | G1325 V-AAI-3P
 #1488109 6 themselves | G1438 F-3APM
 #1488110 7 first | G4413G A-ASN
 #1488111 8 Lord | G2962G N-DSM-T party=divine
 #1488112 9 then | G2532 CONJ
 #1488113 10 by | G1223 PREP
*#1488114 11 will | G2307 N-GSN
 #1488115 12 God | G2316 N-GSM-T party=divine
 #1488116 13 us | G2254 P-1DP

## Eph 5:17 (Eph.5.17)
Therefore do not be foolish, but understand what the will of the Lord is.
 #1492757 0 Therefore | G1223 PREP unit "Therefore" x2 content_part
 #1492758 0 Therefore | G5124 D-ASN unit "Therefore" x2 content_part
 #1492759 1 not | G3361 PRT-N NEGATOR
 #1492760 2 be | G1096 V-PNM-2P
 #1492761 3 foolish | G0878 A-NPM
 #1492762 4 but | G0235 CONJ
 #1492763 5 understand | G4920 V-PAM-2P
 #1492764 6 what | G5101 I-NSN
*#1492765 7 will | G2307 N-NSN
 #1492766 8 Lord | G2962G N-GSM-T party=divine

## 1Pe 4:2 (1Pet.4.2)
so as to live for the rest of the time in the flesh no longer for human passions but for the will of God.
 #1508102 0 as | G1519 PREP
 #1508103 1 live | G0980 V-AAN
 #1508104 2 rest | G1954 A-ASM
 #1508105 3 time | G5550 N-ASM
 #1508106 4 in | G1722 PREP unit "flesh" x2 content_part
 #1508107 4 flesh | G4561 N-DSF unit "flesh" x2 content_part
 #1508108 5 no longer | G3371 ADV-N
 #1508109 6 human | G0444 N-GPM party=human
 #1508110 7 passions | G1939 N-DPF
 #1508111 8 but | G0235 CONJ
*#1508112 9 will | G2307 N-DSN
 #1508113 10 God | G2316 N-GSM-T party=divine

## 1Pe 5:2 (1Pet.5.2)
shepherd the flock of God that is among you, exercising oversight, not under compulsion, but willingly, as God would have you; not for shameful gain, but eagerly;
 #1508114 0 shepherd | G4165 V-AAM-2P
 #1508115 1 flock | G4168 N-ASN
 #1508116 2 God | G2316 N-GSM-T party=divine
 #1508117 3 among | G1722 PREP
 #1508118 4 you | G5213 P-2DP
 #1508119 5 exercising oversight | G1983 V-PAP-NPM
 #1508120 6 not | G3361 PRT-N NEGATOR
 #1508121 7 under compulsion | G0317 ADV
 #1508122 8 but | G0235 CONJ
*#1508123 9 willingly | G1596 ADV
 #1508124 10 not | G3366 CONJ-N NEGATOR
 #1508125 11 shameful gain | G0147 ADV
 #1508126 12 but | G0235 CONJ
 #1508127 13 eagerly | G4290 ADV

## Mat 21:29 (Matt.21.29)
And he answered, ‘I will not,’ but afterward he changed his mind and went.
 #1411492 0 And | G1161 CONJ
 #1411493 1 answered | G0611 V-AOP-NSM unit "answered" x2 content_part
 #1411494 1 answered | G2036 V-2AAI-3S unit "answered" x2 content_part
*#1411495 2 will | G2309 V-PAI-1S
 #1411496 3 not | G3756 PRT-N NEGATOR
 #1411497 4 but | G1161 CONJ
 #1411498 5 afterward | G5306 A-ASN-C
 #1411499 6 mind | G3338 V-AOP-NSM
 #1411500 7 went | G0565 V-2AAI-3S

## Mar 10:39 (Mark.10.39)
And they said to him, “We are able.” And Jesus said to them, “The cup that I drink you will drink, and with the baptism with which I am baptized, you will be baptized,
 #1424546 0 And | G1161 CONJ
 #1424547 1 said | G2036 V-2AAI-3P
 #1424548 2 him | G0846 P-DSM
 #1424549 3 able | G1410 V-PNI-1P
 #1424550 4 And | G1161 CONJ
 #1424551 5 Jesus | G2424G N-NSM-P party=divine
 #1424552 6 said | G2036 V-2AAI-3S
 #1424553 7 them | G0846 P-DPM
 #1424554 8 cup | G4221 N-ASN
 #1424555 9 that | G3739 R-ASN
 #1424556 10 drink | G4095 V-PAI-1S
*#1424557 11 will | G3303 PRT
 #1424558 12 drink | G4095 V-FDI-2P
 #1424559 13 and | G2532 CONJ
 #1424560 14 baptism | G0908 N-ASN
 #1424561 15 which | G3739 R-ASN
 #1424562 16 I | G1473 P-1NS
 #1424563 17 baptized | G0907 V-PPI-1S
 #1424564 18 baptized | G0907 V-FPI-2P

## Luk 4:6 (Luke.4.6)
and said to him, “To you I will give all this authority and their glory, for it has been delivered to me, and I give it to whom I will.
 #1434742 0 and | G2532 CONJ
 #1434743 1 said | G2036 V-2AAI-3S
 #1434744 2 him | G0846 P-DSM
 #1434745 3 you | G4671 P-2DS
 #1434746 4 give | G1325 V-FAI-1S
 #1434747 5 all | G0537 A-ASF
 #1434748 6 this | G3778 P-DSM
 #1434749 7 authority | G1849 N-ASF
 #1434750 8 and | G2532 CONJ
 #1434751 9 their | G0846 P-GPF
 #1434752 10 glory | G1391 N-ASF
 #1434753 11 for | G3754H CONJ
 #1434754 12 delivered | G3860 V-RPI-3S
 #1434755 13 me | G1698 P-1DS
 #1434756 14 and | G2532 CONJ
 #1434757 15 give | G1325 V-PAI-1S
 #1434758 16 it | G0846 P-ASF
 #1434759 17 whom | G3739 R-DSM
*#1434760 18 will | G2309 V-PAS-1S

## Luk 5:10 (Luke.5.10)
and so also were James and John, sons of Zebedee, who were partners with Simon. And Jesus said to Simon, “Do not be afraid; from now on you will be catching men.”
 #1434860 0 and | G1161 CONJ
 #1434861 1 so | G3668 ADV
 #1434862 2 also | G2532 CONJ
 #1434863 3 James | G2385G N-ASM-P
 #1434864 4 and | G2532 CONJ
 #1434865 5 John | G2491H N-ASM-P
 #1434866 6 sons | G5207 N-APM
 #1434867 7 Zebedee | G2199G N-GSM-P
 #1434868 8 who | G3739 R-NPM
 #1434869 9 were | G1510 V-IAI-3P
 #1434870 10 partners | G2844 N-NPM
 #1434871 11 Simon | G4613O N-DSM-P
 #1434872 12 And | G2532 CONJ
 #1434873 13 Jesus | G2424G N-NSM-P party=divine
 #1434874 14 said | G2036 V-2AAI-3S
 #1434875 15 to | G4314 PREP
 #1434876 16 Simon | G4613O N-ASM-P
 #1434877 17 not | G3361 PRT-N NEGATOR
 #1434878 18 afraid | G5399 V-PNM-2S
 #1434879 19 from | G0575 PREP
 #1434880 20 now on | G3568 ADV
*#1434881 21 will | G1510 V-FDI-2S
 #1434882 22 catching | G2221 V-PAP-NSM
 #1434883 23 men | G0444 N-APM party=human

## Luk 5:13 (Luke.5.13)
And Jesus stretched out his hand and touched him, saying, “I will; be clean.” And immediately the leprosy left him.
 #1434884 0 And | G2532 CONJ
 #1434885 1 stretched out | G1614 V-AAP-NSM
 #1434886 2 hand | G5495 N-ASF
 #1434887 3 touched | G0681 V-ADI-3S
 #1434888 4 him | G0846 P-GSM
 #1434889 5 saying | G2036 V-PAP-NSM
*#1434890 6 will | G2309 V-PAI-1S
 #1434891 7 clean | G2511 V-APM-2S
 #1434892 8 And | G2532 CONJ
 #1434893 9 immediately | G2112 ADV
 #1434894 10 leprosy | G3014 N-NSF
 #1434895 11 left | G0565 V-2AAI-3S unit "left" x2 content_part
 #1434896 11 left | G0575 PREP unit "left" x2 content_part
 #1434897 12 him | G0846 P-GSM

## Luk 11:5 (Luke.11.5)
And he said to them, “ Which of you who has a friend will go to him at midnight and say to him, ‘ Friend, lend me three loaves,
 #1435915 0 And | G2532 CONJ
 #1435916 1 said | G2036 V-2AAI-3S
 #1435917 2 to | G4314 PREP
 #1435918 3 them | G0846 P-APM
 #1435919 4 Which | G5101 I-NSM
 #1435920 5 of | G1537 PREP
 #1435921 6 you | G5216 P-2GP
 #1435922 7 has | G2192 V-FAI-3S
 #1435923 8 friend | G5384 A-ASM
*#1435924 9 will | G2532 CONJ
 #1435925 10 go | G4198 V-FDI-3S
 #1435926 11 to | G4314 PREP
 #1435927 12 him | G0846 P-ASM
 #1435928 13 midnight | G3317 N-GSN
 #1435929 14 and | G2532 CONJ
 #1435930 15 say | G2036 V-2AAS-3S
 #1435931 16 him | G0846 P-DSM
 #1435932 17 Friend | G5384 A-VSM
 #1435933 18 lend | G5531 V-AAM-2S
 #1435934 19 me | G3427 P-1DS
 #1435935 20 three | G5140 A-APM
 #1435936 21 loaves | G0740 N-APM

## Luk 13:23 (Luke.13.23)
And someone said to him, “ Lord, will those who are saved be few?” And he said to them,
 #1436267 0 And | G1161 CONJ
 #1436268 1 someone | G5100 X-NSM
 #1436269 2 said | G2036 V-2AAI-3S
 #1436270 3 to | G4314 PREP
 #1436271 4 him | G0846 P-DSM
 #1436272 5 Lord | G2962G N-VSM-T party=divine
*#1436273 6 will | G1487I COND
 #1436274 7 saved | G4982 V-PPP-NPM
 #1436275 8 few | G3641 A-NPM
 #1436276 9 And | G1161 CONJ
 #1436277 10 said | G2036 V-2AAI-3S
 #1436278 11 them | G0846 P-APM

## Act 13:22 (Acts.13.22)
And when he had removed him, he raised up David to be their king, of whom he testified and said, ‘I have found in David the son of Jesse a man after my heart, who will do all my will.’
 #1464166 0 And | G2532 CONJ
 #1464167 1 removed | G3179 V-AAP-NSM
 #1464168 2 him | G0846 P-ASM
 #1464169 3 raised up | G1453 V-AAI-3S
 #1464170 4 David | G1138 N-ASM-P party=human
 #1464171 5 to | G1519 PREP
 #1464172 6 their | G0846 P-DPM
 #1464173 7 king | G0935 N-ASM
 #1464174 8 whom | G3739 R-DSM
 #1464175 9 testified | G3140 V-AAP-NSM
 #1464176 10 and | G2532 CONJ
 #1464177 11 said | G2036 V-2AAI-3S
 #1464178 12 found | G2147 V-2AAI-1S
 #1464179 13 David | G1138 N-ASM-P party=human
 #1464180 14 Jesse | G2421 N-GSM-P party=human
 #1464181 15 man | G0435G N-ASM party=human
 #1464182 16 after | G2596 PREP
 #1464183 17 my | G3450 P-1GS
 #1464184 18 heart | G2588 N-ASF
 #1464185 19 who | G3739 R-NSM
 #1464186 20 do | G4160G V-FAI-3S
 #1464187 21 all | G3956 A-APN
 #1464188 22 my | G3450 P-1GS
*#1464189 23 will | G2307 N-APN

## Act 21:14 (Acts.21.14)
And since he would not be persuaded, we ceased and said, “Let the will of the Lord be done.”
 #1464479 0 And | G1161 CONJ
 #1464480 1 he | G0846 P-GSM
 #1464481 2 not | G3361 PRT-N NEGATOR
 #1464482 3 persuaded | G3982 V-PPP-GSM
 #1464483 4 ceased | G2270 V-AAI-1P
 #1464484 5 said | G2036 V-2AAP-NPM
*#1464485 6 will | G2307 N-NSN
 #1464486 7 Lord | G2962G N-GSM-T party=divine
 #1464487 8 done | G1096 V-PNM-3S

## Act 22:14 (Acts.22.14)
And he said, ‘The God of our fathers appointed you to know his will, to see the Righteous One and to hear a voice from his mouth;
 #1464584 0 And | G1161 CONJ
 #1464585 1 said | G2036 V-2AAI-3S
 #1464586 2 God | G2316 N-NSM-T party=divine
 #1464587 3 our | G2257 P-1GP
 #1464588 4 fathers | G3962 N-GPM
 #1464589 5 appointed | G4400 V-ADI-3S
 #1464590 6 you | G4571 P-2AS
 #1464591 7 know | G1097 V-2AAN
 #1464592 8 his | G0846 P-GSM
*#1464593 9 will | G2307 N-ASN
 #1464594 10 see | G1492H V-2AAN
 #1464595 11 Righteous One | G1342 A-ASM
 #1464596 12 and | G2532 CONJ
 #1464597 13 hear | G0191 V-AAN
 #1464598 14 voice | G5456G N-ASF
 #1464599 15 from | G1537 PREP
 #1464600 16 his | G0846 P-GSM
 #1464601 17 mouth | G4750 N-GSN

## Heb 10:7 (Heb.10.7)
Then I said, ‘ Behold, I have come to do your will, O God, as it is written of me in the scroll of the book.’”
 #1503024 0 Then | G5119 ADV
 #1503025 1 said | G2036 V-2AAI-1S
 #1503026 2 Behold | G2400 INJ
 #1503027 3 come | G2240 V-PAI-1S
 #1503028 4 do | G4160G V-AAN
 #1503029 5 your | G4675 P-2GS
*#1503030 6 will | G2307 N-ASN
 #1503031 7 God | G2316 N-VSM-T party=divine
 #1503032 8 written | G1125 V-RPI-3S
 #1503033 9 of | G4012 PREP
 #1503034 10 me | G1700 S-1SGSN
 #1503035 11 in | G1722 PREP
 #1503036 12 scroll | G2777 N-DSF
 #1503037 13 book | G0975 N-GSN

## Heb 10:9 (Heb.10.9)
then he added, “ Behold, I have come to do your will.” He does away with the first in order to establish the second.
 #1503095 0 then | G5119 ADV
 #1503096 1 added | G2046 V-RAI-3S
 #1503097 2 Behold | G2400 INJ
 #1503098 3 come | G2240 V-PAI-1S
 #1503099 4 do | G4160G V-AAN
 #1503100 5 your | G4675 P-2GS
*#1503101 6 will | G2307 N-ASN
 #1503102 7 away | G0337 V-PAI-3S
 #1503103 8 first | G4413G A-ASN
 #1503104 9 order | G2443 CONJ
 #1503105 10 establish | G2476 V-AAS-3S
 #1503106 11 second | G1208 A-ASN

## 2Pe 1:10 (2Pet.1.10)
Therefore, brothers, be all the more diligent to confirm your calling and election, for if you practice these qualities you will never fall.
 #1509399 0 Therefore | G1352 CONJ
 #1509400 1 brothers | G0080 N-VPM party=human
 #1509401 2 more | G3123H ADV
 #1509402 3 diligent | G4704 V-AAM-2P
 #1509403 4 confirm | G4160G V-PEN unit "confirm" x2 content_part
 #1509404 4 confirm | G0949 A-ASF unit "confirm" x2 content_part
 #1509405 5 your | G5216 P-2GP
 #1509406 6 calling | G2821 N-ASF
 #1509407 7 and | G2532 CONJ
 #1509408 8 election | G1589 N-ASF
 #1509409 9 for | G1063 CONJ
 #1509410 10 practice | G4160G V-PAP-NPM
 #1509411 11 these | G3778 D-APN
*#1509412 12 will | G4218 PRT
 #1509413 13 never | G3756 PRT-N NEGATOR unit "never" x2 content_part
 #1509414 13 never | G3361 PRT-N NEGATOR unit "never" x2 content_part
 #1509415 14 fall | G4417 V-AAS-2P

## Act 24:25 (Acts.24.25)
And as he reasoned about righteousness and self-control and the coming judgment, Felix was alarmed and said, “ Go away for the present. When I get an opportunity I will summon you.”
 #1465367 0 And | G1161 CONJ
 #1465368 1 he | G0846 P-GSM
 #1465369 2 reasoned | G1256 V-PNP-GSM
 #1465370 3 about | G4012 PREP
 #1465371 4 righteousness | G1343 N-GSF
 #1465372 5 and | G2532 CONJ
 #1465373 6 self-control | G2532 CONJ unit "self-control" x2 content_part
 #1465374 6 self-control | G1466 N-GSF unit "self-control" x2 content_part
 #1465375 7 and | G2532 CONJ
 #1465376 8 coming | G3195 V-PAP-GSN
 #1465377 9 judgment | G2917 N-GSN
 #1465378 10 Felix | G5344 N-NSM-P
 #1465379 11 was | G1096 V-2ADP-NSM
 #1465380 12 alarmed | G1719 A-NSM
 #1465381 13 said | G0611 V-ADI-3S
 #1465382 14 Go away | G4198 V-PNM-2S
 #1465383 15 present | G3568 ADV
 #1465384 16 When | G1161 CONJ
 #1465385 17 get | G3335 V-2AAP-NSM
 #1465386 18 opportunity | G2540 N-ASM
*#1465387 19 will | G3333 V-FMI-1S
 #1465388 20 you | G4571 P-2AS

## 1Cor 16:12 (1Cor.16.12)
Now concerning our brother Apollos, I strongly urged him to visit you with the other brothers, but it was not at all his will to come now. He will come when he has opportunity.
 #1482779 0 Now | G1161 CONJ
 #1482780 1 concerning | G4012 PREP
 #1482781 2 brother | G0080 N-GSM party=human
 #1482782 3 Apollos | G0625 N-GSM-P
 #1482783 4 strongly | G4183 A-APN
 #1482784 5 urged | G3870 V-AAI-1S
 #1482785 6 him | G0846 P-ASM
 #1482786 7 to | G2443 CONJ
 #1482787 8 visit | G2064 V-2AAS-3S
 #1482788 9 you | G5209 P-2AP
 #1482789 10 with | G3326 PREP
 #1482790 11 brothers | G0080 N-GPM party=human
 #1482791 12 but | G2532 CONJ
 #1482792 13 was | G1510 V-IAI-3S
 #1482793 14 not | G3756 PRT-N NEGATOR
 #1482794 15 all | G3843 ADV
*#1482795 16 will | G2307 N-NSN
 #1482796 17 to | G2443 CONJ
 #1482797 18 come | G2064 V-2AAS-3S
 #1482798 19 now | G3568 ADV
 #1482799 20 He | G1161 CONJ
 #1482800 21 come | G2064 V-FDI-3S
 #1482801 22 when | G3752 CONJ
 #1482802 23 opportunity | G2119 V-AAS-3S

## Gen 50:24 (Gen.50.24)
And Joseph said to his brothers, “ I am about to die, but God will visit you and bring you up out of this land to the land that he swore to Abraham, to Isaac, and to Jacob.”
 #989943 0 Joseph | H3130G HNpm party=human
 #989944 1 said | H0559 HVqw3ms
 #989945 2 to | H0413 HR
 #989946 3 brothers | H0251G HNcmpc
 #989947 4 I | H0595 HPp1bs
 #989948 5 die | H4191 HVqrmsa unit "die" x2 head
 #989949 5 his | H9023 HSp3ms unit "die" x2 suffix
 #989950 6 God | H0430G HNcmpa party=divine unit "God" x2 head
 #989951 6 and | H9002 HC unit "God" x2 prefix
*#989952 7 will | H6485I HVqaa
 #989953 8 visit | H6485I HVqi3ms
 #989954 9 out | H5927H HVhq3ms unit "out" x3 content_part
 #989955 9 out | H0853 HTo unit "out" x3 content_part
 #989956 9 you | H9036 HSp2mp unit "out" x3 suffix
 #989957 10 of | H4480A HR
 #989958 11 land | H0776G HNcfsa unit "land" x4 content_part
 #989959 11 [the] | H9009 HTd unit "land" x4 prefix
 #989960 11 land | H0853 HTo unit "land" x4 content_part
 #989961 11 you | H9036 HSp2mp unit "land" x4 suffix
 #989962 12 to | H0413 HR
 #989963 13 land | H0776G HNcfsa unit "land" x4 content_part
 #989964 13 [the] | H9009 HTd unit "land" x4 prefix
 #989965 13 land | H2063 HTm unit "land" x4 content_part
 #989966 13 [the] | H9009 HTd unit "land" x4 prefix
 #989967 14 that | H0834A HTr
 #989968 15 swore | H7650 HVNp3ms
 #989969 16 Abraham | H0085 HNpm party=human unit "Abraham" x2 head
 #989970 16 to/for | H9005 HR unit "Abraham" x2 prefix
 #989971 17 Isaac | H3327 HNpm party=human unit "Isaac" x2 head
 #989972 17 to/for | H9005 HR unit "Isaac" x2 prefix
 #989973 18 Jacob | H3290 HNpm party=human unit "Jacob" x3 head
 #989974 18 and | H9002 HC unit "Jacob" x3 prefix
 #989975 18 to/for | H9005 HR unit "Jacob" x3 prefix

## Exo 11:1 (Exod.11.1)
The Lord said to Moses, “Yet one plague more I will bring upon Pharaoh and upon Egypt. Afterward he will let you go from here. When he lets you go, he will drive you away completely.
 #1011192 0 Lord | H3068G HNpt party=divine
 #1011193 1 said | H0559 HVqw3ms
 #1011194 2 to | H0413 HR
 #1011195 3 Moses | H4872 HNpm party=human
 #1011196 4 one | H0259 HAcfsa
 #1011197 5 plague | H5061 HNcmsa unit "plague" x2 content_part
 #1011198 5 plague | H5750 HAcmsa unit "plague" x2 content_part
 #1011199 6 bring | H0935P HVhi1cs
 #1011200 7 upon | H5921A HR
 #1011201 8 Pharaoh | H6547J HNtmsa party=human
 #1011202 9 upon | H5921A HR unit "upon" x2 head
 #1011203 9 and | H9002 HC unit "upon" x2 prefix
 #1011204 10 Egypt | H4714G HNpl
 #1011205 11 Afterward | H0310A HAcmpc
 #1011206 12 go | H7971H HVpi3ms unit "go" x2 content_part
 #1011207 12 go | H3651C HD unit "go" x2 content_part
 #1011208 13 here | H2088 HTm unit "here" x4 content_part
 #1011209 13 from | H9006 HR unit "here" x4 prefix
 #1011210 13 here | H0853 HTo unit "here" x4 content_part
 #1011211 13 you | H9036 HSp2mp unit "here" x4 suffix
 #1011212 14 lets you go | H7971H HVpcc unit "lets you go" x2 head
 #1011213 14 like/as | H9004 HR unit "lets you go" x2 prefix
*#1011214 15 will | H1644G HVpcc
 #1011215 16 drive | H1644G HVpi3ms
 #1011216 17 you | H0853 HTo unit "you" x2 head
 #1011217 17 you | H9036 HSp2mp unit "you" x2 suffix
 #1011218 18 away | H2088 HTm unit "away" x2 head
 #1011219 18 from | H9006 HR unit "away" x2 prefix
 #1011220 19 completely | H3617 HNcfsa unit "completely" x2 head
 #1011221 19 he | H9043 HSp3ms unit "completely" x2 suffix

## Deu 25:7 (Deut.25.7)
And if the man does not wish to take his brother’s wife, then his brother’s wife shall go up to the gate to the elders and say, ‘My husband’s brother refuses to perpetuate his brother’s name in Israel; he will not perform the duty of a husband’s brother to me.’
 #1073944 0 if | H0518A HTc unit "if" x2 head
 #1073945 0 and | H9002 HC unit "if" x2 prefix
 #1073946 1 man | H0376G HNcmsa party=human unit "man" x2 head
 #1073947 1 [the] | H9009 HTd unit "man" x2 prefix
 #1073948 2 not | H3808 HTn NEGATOR
 #1073949 3 wish | H2654A HVqi3ms
 #1073950 4 take | H3947I HVqcc unit "take" x2 head
 #1073951 4 to/for | H9005 HR unit "take" x2 prefix
 #1073952 5 brother’s wife | H2994 HNcfsc unit "brother’s wife" x2 content_part
 #1073953 5 brother’s wife | H0853 HTo unit "brother’s wife" x2 content_part
 #1073954 6 brother’s wife | H2994 HNcfsc
 #1073955 7 go up | H5927G HVqq3fs unit "go up" x2 head
 #1073956 7 his | H9023 HSp3ms unit "go up" x2 suffix
 #1073957 8 gate | H8179G HNcmsa unit "gate" x3 head
 #1073958 8 [the] | H9009 HTd unit "gate" x3 prefix
 #1073959 8 his | H9023 HSp3ms unit "gate" x3 suffix
 #1073960 9 to | H0413 HR
 #1073961 10 elders | H2205G HAampa unit "elders" x3 head
 #1073962 10 [the] | H9009 HTd unit "elders" x3 prefix
 #1073963 10 [to] | H9011 HSd unit "elders" x3 suffix
 #1073964 11 say | H0559 HVqq3fs
 #1073965 12 husband’s brother | H2993 HNcmsc
 #1073966 13 refuses | H3985 HVpp3ms
 #1073967 14 perpetuate | H6965I HVhcc unit "perpetuate" x3 head
 #1073968 14 to/for | H9005 HR unit "perpetuate" x3 prefix
 #1073969 14 my | H9020 HSp1bs unit "perpetuate" x3 suffix
 #1073970 15 brother’s | H0251G HNcmsc unit "brother’s" x2 head
 #1073971 15 to/for | H9005 HR unit "brother’s" x2 prefix
 #1073972 16 name | H8034 HNcmsa unit "name" x2 head
 #1073973 16 his | H9023 HSp3ms unit "name" x2 suffix
 #1073974 17 Israel | H3478 HNpl unit "Israel" x2 head
 #1073975 17 in/on/with | H9003 HR unit "Israel" x2 prefix
*#1073976 18 will | H0014 HVqp3ms
 #1073977 19 not | H3808 HTn NEGATOR
 #1073978 20 husband’s brother | H2992 HVpcc
 #1073979 21 me | H9030 HSp1bs

## Judg 8:25 (Judg.8.25)
And they answered, “We will willingly give them.” And they spread a cloak, and every man threw in it the earrings of his spoil.
 #1105103 0 answered | H0559 HVqw3mp
*#1105104 1 willingly | H5414G HVqaa
 #1105105 2 give | H5414G HVqi1cp
 #1105106 3 spread | H6566 HVqw3mp
 #1105107 4 cloak | H8071 HNcfsa unit "cloak" x3 content_part
 #1105108 4 [the] | H9009 HTd unit "cloak" x3 prefix
 #1105109 4 cloak | H0853 HTo unit "cloak" x3 content_part
 #1105110 5 man | H0376I HNcmsa unit "man" x3 content_part
 #1105111 5 man | H8033G HD unit "man" x3 content_part
 #1105112 5 [to] | H9011 HSd unit "man" x3 suffix
 #1105113 6 threw | H7993 HVhw3mp
 #1105114 7 earrings | H5141 HNcmsc
 #1105115 8 his | H9023 HSp3ms
 #1105116 9 spoil | H7998 HNcmsc

## Judg 11:30 (Judg.11.30)
And Jephthah made a vow to the Lord and said, “ If you will give the Ammonites into my hand,
 #1105649 0 Jephthah | H3316H HNpm party=human
 #1105650 1 made | H5087 HVqw3ms
 #1105651 2 vow | H5088 HNcmsa
 #1105652 3 Lord | H3068G HNpt party=divine unit "Lord" x2 head
 #1105653 3 to/for | H9005 HR unit "Lord" x2 prefix
 #1105654 4 said | H0559 HVqw3ms
 #1105655 5 If | H0518A HTc
*#1105656 6 will | H5414G HVqaa
 #1105657 7 give | H5414G HVqi2ms
 #1105658 8 Ammonites | H1121G HNcmpc unit "Ammonites" x3 content_part
 #1105659 8 Ammonites | H0853 HTo unit "Ammonites" x3 content_part
 #1105660 8 Ammonites | H5983 HNpm unit "Ammonites" x3 content_part
 #1105661 9 my | H9020 HSp1bs
 #1105662 10 hand | H3027H HNcbsc unit "hand" x2 head
 #1105663 10 in/on/with | H9003 HR unit "hand" x2 prefix

## 2Sa 14:17 (2Sam.14.17)
And your servant thought, ‘The word of my lord the king will set me at rest,’ for my lord the king is like the angel of God to discern good and evil. The Lord your God be with you!”
 #1142413 0 servant | H8198 HNcfsc
 #1142414 1 thought | H0559 HVqw3fs
 #1142415 2 word | H1697G HNcmsc
 #1142416 3 lord | H0113 HNcmsc
 #1142417 4 king | H4428G HNcmsa unit "king" x3 head
 #1142418 4 [the] | H9009 HTd unit "king" x3 prefix
 #1142419 4 my | H9020 HSp1bs unit "king" x3 suffix
*#1142420 5 will | H4994 HTj unit "will" x3 content_part
 #1142421 5 your | H9021 HSp2ms unit "will" x3 suffix
*#1142422 5 will | H1961 HVqi3ms unit "will" x3 content_part
 #1142423 6 rest | H4496H HNcfsa unit "rest" x2 head
 #1142424 6 to/for | H9005 HR unit "rest" x2 prefix
 #1142425 7 for | H3588A HTc
 #1142426 8 lord | H0113 HNcmsc unit "lord" x2 content_part
 #1142427 8 lord | H3651C HD unit "lord" x2 content_part
 #1142428 9 king | H4428G HNcmsa unit "king" x3 head
 #1142429 9 [the] | H9009 HTd unit "king" x3 prefix
 #1142430 9 my | H9020 HSp1bs unit "king" x3 suffix
 #1142431 10 like | H9004 HR
 #1142432 11 angel | H4397H HNcmsc
 #1142433 12 God | H0430G HNcmpa party=divine unit "God" x2 head
 #1142434 12 [the] | H9009 HTd unit "God" x2 prefix
 #1142435 13 discern | H8085G HVqcc unit "discern" x2 head
 #1142436 13 to/for | H9005 HR unit "discern" x2 prefix
 #1142437 14 good | H2896B HAamsa unit "good" x2 head
 #1142438 14 [the] | H9009 HTd unit "good" x2 prefix
 #1142439 15 evil | H7451B HAamsa unit "evil" x3 head
 #1142440 15 and | H9002 HC unit "evil" x3 prefix
 #1142441 15 [the] | H9009 HTd unit "evil" x3 prefix
 #1142442 16 Lord | H3068G HNpt party=divine unit "Lord" x2 head
 #1142443 16 and | H9002 HC unit "Lord" x2 prefix
 #1142444 17 God | H0430G HNcmpc party=divine
 #1142445 18 be | H1961 HVqj3ms
 #1142446 19 with | H5973A HRd unit "with" x2 head
 #1142447 19 your | H9021 HSp2ms unit "with" x2 suffix
 #1142448 20 you | H9032 HSp2ms

## 1Ki 22:6 (1Kgs.22.6)
Then the king of Israel gathered the prophets together, about four hundred men, and said to them, “Shall I go to battle against Ramoth-gilead, or shall I refrain?” And they said, “Go up, for the Lord will give it into the hand of the king.”
 #1159693 0 king | H4428G HNcmsc
 #1159694 1 Israel | H3478 HNpl
 #1159695 2 gathered | H6908 HVqw3ms
 #1159696 3 prophets | H5030 HNcmpa unit "prophets" x3 content_part
 #1159697 3 [the] | H9009 HTd unit "prophets" x3 prefix
 #1159698 3 prophets | H0853 HTo unit "prophets" x3 content_part
 #1159699 4 four | H0702 HNcbsc unit "four" x2 head
 #1159700 4 like/as | H9004 HR unit "four" x2 prefix
 #1159701 5 hundred | H3967 HNcfpa
 #1159702 6 men | H0376G HNcmsa party=human
 #1159703 7 said | H0559 HVqw3ms
 #1159704 8 to | H0413 HR
 #1159705 9 go | H1980G HVqi1cs unit "go" x3 head
 #1159706 9 [¿] | H9008 HTi unit "go" x3 prefix
 #1159707 9 them | H9038 HSp3mp unit "go" x3 suffix
 #1159708 10 battle | H4421 HNcfsa unit "battle" x2 head
 #1159709 10 to/for | H9005 HRd unit "battle" x2 prefix
 #1159710 11 against | H5921A HR
 #1159711 12 Ramoth-gilead | H7418G HNpl unit "Ramoth-gilead" x2 content_part
 #1159712 12 Ramoth-gilead | H1568M HNpl unit "Ramoth-gilead" x2 content_part
 #1159713 13 refrain | H2308 HVqi1cs unit "refrain" x2 content_part
 #1159714 13 refrain | H0518A HTc unit "refrain" x2 content_part
 #1159715 14 said | H0559 HVqw3mp
 #1159716 15 up | H5927G HVqv2ms
 #1159717 16 Lord | H0136 HNpt
*#1159718 17 will | H5414G HVqu3ms
 #1159719 18 hand | H3027H HNcbsc unit "hand" x2 head
 #1159720 18 in/on/with | H9003 HR unit "hand" x2 prefix
 #1159721 19 king | H4428G HNcmsa unit "king" x2 head
 #1159722 19 [the] | H9009 HTd unit "king" x2 prefix

## 2Ch 21:7 (2Chr.21.7)
Yet the Lord was not willing to destroy the house of David, because of the covenant that he had made with David, and since he had promised to give a lamp to him and to his sons forever.
 #1204626 0 Lord | H3068G HNpt party=divine
 #1204627 1 not | H3808 HTn NEGATOR unit "not" x2 head
 #1204628 1 and | H9002 HC unit "not" x2 prefix
*#1204629 2 willing | H0014 HVqp3ms
 #1204630 3 destroy | H7843 HVhcc unit "destroy" x2 head
 #1204631 3 to/for | H9005 HR unit "destroy" x2 prefix
 #1204632 4 house | H1004M HNcmsc unit "house" x2 content_part
 #1204633 4 house | H0853 HTo unit "house" x2 content_part
 #1204634 5 David | H1732 HNpm party=human
 #1204635 6 because | H4616 HTc
 #1204636 7 covenant | H1285 HNcfsa unit "covenant" x2 head
 #1204637 7 [the] | H9009 HTd unit "covenant" x2 prefix
 #1204638 8 that | H0834A HTr
 #1204639 9 made | H3772H HVqp3ms
 #1204640 10 David | H1732 HNpm party=human unit "David" x2 head
 #1204641 10 to/for | H9005 HR unit "David" x2 prefix
 #1204642 11 since | H0834A HTr unit "since" x3 head
 #1204643 11 and | H9002 HC unit "since" x3 prefix
 #1204644 11 like/as | H9004 HR unit "since" x3 prefix
 #1204645 12 promised | H0559 HVqp3ms
 #1204646 13 give | H5414G HVqcc unit "give" x2 head
 #1204647 13 to/for | H9005 HR unit "give" x2 prefix
 #1204648 14 lamp | H5216B HNcmsa unit "lamp" x3 head
 #1204649 14 to/for | H9005 HR unit "lamp" x3 prefix
 #1204650 14 him | H9033 HSp3ms unit "lamp" x3 suffix
 #1204651 15 sons | H1121G HNcmpc unit "sons" x3 head
 #1204652 15 and | H9002 HC unit "sons" x3 prefix
 #1204653 15 to/for | H9005 HR unit "sons" x3 prefix
 #1204654 16 forever | H3117K HNcmpa unit "forever" x4 content_part
 #1204655 16 [the] | H9009 HTd unit "forever" x4 prefix
 #1204656 16 his | H9023 HSp3ms unit "forever" x4 suffix
 #1204657 16 forever | H3605 HNcmsc unit "forever" x4 content_part

## 2Ch 29:31 (2Chr.29.31)
Then Hezekiah said, “You have now consecrated yourselves to the Lord. Come near; bring sacrifices and thank offerings to the house of the Lord.” And the assembly brought sacrifices and thank offerings, and all who were of a willing heart brought burnt offerings.
 #1205228 0 Hezekiah | H2396G HNpm party=human
 #1205229 1 said | H6030B HVqw3ms unit "said" x2 content_part
 #1205230 1 said | H0559 HVqw3ms unit "said" x2 content_part
 #1205231 2 now | H6258 HD
 #1205232 3 consecrated | H4390 HVpp2mp unit "consecrated" x2 content_part
 #1205233 3 consecrated | H3027R HNcbsc unit "consecrated" x2 content_part
 #1205234 4 Lord | H3068G HNpt party=divine unit "Lord" x3 head
 #1205235 4 to/for | H9005 HR unit "Lord" x3 prefix
 #1205236 4 your | H9026 HSp2mp unit "Lord" x3 suffix
 #1205237 5 near | H5066G HVqv2mp
 #1205238 6 bring | H0935P HVhv2mp
 #1205239 7 sacrifices | H2077 HNcmpa
 #1205240 8 thank offerings | H8426 HNcfpa unit "thank offerings" x2 head
 #1205241 8 and | H9002 HC unit "thank offerings" x2 prefix
 #1205242 9 house | H1004Q HNcmsc unit "house" x2 head
 #1205243 9 to/for | H9005 HR unit "house" x2 prefix
 #1205244 10 Lord | H3068G HNpt party=divine
 #1205245 11 assembly | H6951 HNcmsa unit "assembly" x2 head
 #1205246 11 [the] | H9009 HTd unit "assembly" x2 prefix
 #1205247 12 brought | H0935P HVhw3mp
 #1205248 13 sacrifices | H2077 HNcmpa
 #1205249 14 thank offerings | H8426 HNcfpa unit "thank offerings" x2 head
 #1205250 14 and | H9002 HC unit "thank offerings" x2 prefix
 #1205251 15 all | H3605 HNcmsc unit "all" x2 head
 #1205252 15 and | H9002 HC unit "all" x2 prefix
*#1205253 16 willing | H5081G HNcmsc
 #1205254 17 heart | H3820A HNcmsa
 #1205255 18 burnt offerings | H5930A HNcfpa

## Ezr 10:11 (Ezra.10.11)
Now then make confession to the Lord, the God of your fathers and do his will. Separate yourselves from the peoples of the land and from the foreign wives.”
 #1219404 0 Now | H6258 HD unit "Now" x2 head
 #1219405 0 and | H9002 HC unit "Now" x2 prefix
 #1219406 1 make | H5414I HVqv2mp
 #1219407 2 confession | H8426 HNcfsa
 #1219408 3 Lord | H3068G HNpt party=divine unit "Lord" x2 head
 #1219409 3 to/for | H9005 HR unit "Lord" x2 prefix
 #1219410 4 God | H0430G HNcmpc party=divine
 #1219411 5 fathers | H0001G HNcfpc
 #1219412 6 do | H6213A HVqv2mp unit "do" x2 head
 #1219413 6 your | H9026 HSp2mp unit "do" x2 suffix
*#1219414 7 will | H7522 HNcmsc
 #1219415 8 Separate | H0914 HVNv2mp unit "Separate" x2 head
 #1219416 8 his | H9023 HSp3ms unit "Separate" x2 suffix
 #1219417 9 peoples | H5971A HNcmpc unit "peoples" x2 head
 #1219418 9 from | H9006 HR unit "peoples" x2 prefix
 #1219419 10 land | H0776G HNcfsa unit "land" x2 head
 #1219420 10 [the] | H9009 HTd unit "land" x2 prefix
 #1219421 11 from | H4480A HR unit "from" x2 head
 #1219422 11 and | H9002 HC unit "from" x2 prefix
 #1219423 12 foreign | H5237 HAafpa unit "foreign" x2 head
 #1219424 12 [the] | H9009 HTd unit "foreign" x2 prefix
 #1219425 13 wives | H0802H HNcmpa party=human unit "wives" x2 head
 #1219426 13 [the] | H9009 HTd unit "wives" x2 prefix

## Job 27:10 (Job.27.10)
Will he take delight in the Almighty? Will he call upon God at all times?
*#1238677 0 Will | H0518I HTc
 #1238678 1 delight | H6026 HVti3ms
 #1238679 2 in | H5921A HR
 #1238680 3 Almighty | H7706 HNpt party=divine
 #1238681 4 call | H7121G HVqi3ms
 #1238682 5 God | H0433 HNcmsa
 #1238683 6 all | H3605 HNcmsc unit "all" x2 head
 #1238684 6 in/on/with | H9003 HR unit "all" x2 prefix
 #1238685 7 times | H6256 HNcbsa

## Gen 43:4 (Gen.43.4)
If you will send our brother with us, we will go down and buy you food.
*#991437 0 will | H3426 HAcbsc unit "will" x2 content_part
 #991438 0 if | H0518A HTc unit "will" x2 content_part
 #991439 1 send | H7971G HVprmsa unit "send" x2 head
 #991440 1 you | H9041 HSp2ms unit "send" x2 suffix
 #991441 2 brother | H0251G HNcmsc unit "brother" x2 content_part
 #991442 2 brother | H0853 HTo unit "brother" x2 content_part
 #991443 3 with | H0854 HR
 #991444 4 go down | H3381 HVqc1cp unit "go down" x3 head
 #991445 4 our | H9025 HSp1bp unit "go down" x3 suffix
 #991446 4 us | H9035 HSp1bp unit "go down" x3 suffix
 #991447 5 buy | H7666 HVqc1cp
 #991448 6 food | H0400 HNcmsa unit "food" x3 head
 #991449 6 to/for | H9005 HR unit "food" x3 prefix
 #991450 6 you | H9031 HSp2ms unit "food" x3 suffix

## Rom 9:18 (Rom.9.18)
So then he has mercy on whomever he wills, and he hardens whomever he wills.
 #1477448 0 So | G0686 CONJ
 #1477449 1 then | G3767 CONJ
 #1477450 2 mercy | G1653 V-PAI-3S
 #1477451 3 whomever | G3739 R-ASM
*#1477452 4 wills | G2309 V-PAI-3S
 #1477453 5 and | G1161 CONJ
 #1477454 6 hardens | G4645 V-PAI-3S
 #1477455 7 whomever | G3739 R-ASM
*#1477456 8 wills | G2309 V-PAI-3S

## Act 17:31 (Acts.17.31)
because he has fixed a day on which he will judge the world in righteousness by a man whom he has appointed; and of this he has given assurance to all by raising him from the dead.”
 #1466441 0 because | G1360 CONJ
 #1466442 1 fixed | G2476 V-2AAI-3S
 #1466443 2 day | G2250 N-ASF
 #1466444 3 on | G1722 PREP
 #1466445 4 which | G3739 R-DSF
*#1466446 5 will | G3195 V-PAI-3S
 #1466447 6 judge | G2919 V-PAN
 #1466448 7 world | G3625 N-ASF
 #1466449 8 in | G1722 PREP
 #1466450 9 righteousness | G1343 N-DSF
 #1466451 10 by | G1722 PREP
 #1466452 11 man | G0435G N-DSM party=human
 #1466453 12 whom | G3739 R-DSM
 #1466454 13 appointed | G3724 V-AAI-3S
 #1466455 14 given | G3930 V-2AAP-NSM
 #1466456 15 assurance | G4102G N-ASF
 #1466457 16 all | G3956 A-DPM
 #1466458 17 raising | G0450 V-2AAP-NSM
 #1466459 18 him | G0846 P-ASM
 #1466460 19 from | G1537 PREP
 #1466461 20 dead | G3498 A-GPM

EXISTING OBSERVATIONS (nature evidence or unmarked) on this part's occurrences:
#13756 [prior-capture/statement/UNMARKED, older] God's own seat in resolve and purpose, none of it hardened: he "said in his heart, 'I will never again curse the ground'" (Gen 8:21); "what is in my heart" (1Sa 2:35); "a man after his own heart" (1Sa 13:14; Act 13:22); "my eyes and my heart will be there" (1Ki 9:3; 2Ch 7:16); 2Ki 10:30; 1Ch 17:19; Psa 33:11; "the day of vengeance was in my heart" (Isa 63:4); "the intents of his heart" (Jer 23:20; 30:24); "with all my heart and all my soul" (Jer 32:41); Job 7:17; 10:13; 34:14.
    nodes here: #1464184 #1464189; 18 elsewhere
#16901 [prior-capture/statement/UNMARKED, older] The Lord (filed under "it was the will of the Lord to crush him … when his soul makes an offering for guilt" (Isa 53:10)): "Out of the anguish of his soul he shall see and be satisfied" (53:11)
    nodes here: #1298234 #1298237 #1298241 #1298243 #1298249 #1298241 #1298241; 4 elsewhere
#17042 [prior-capture/statement/evidence, this run] 1.11 The desires of the flesh (NT): "walk by the Spirit, and you will not gratify the desires of the flesh" (Gal 5:16) [D3]; "the desires of the flesh are against the Spirit, and the desires of the Spirit are against the flesh … to keep you from doing the things you want to do" (Gal 5:17) [D3] — the Spirit also desires; "those who belong to Christ Jesus have crucified the flesh with its passions and desires" (Gal 5:24); "carrying out the desires of the flesh and the mind" (Eph 2:3); "the desires of the flesh and the desires of the eyes" (1Jo 2:16); "make no provision for the flesh, to gratify its desires" (Rom 13:14); "the passions of the flesh, which wage war against your soul" (1Pe 2:11) — flesh against soul; "no longer for human passions but for the will of God" (1Pe 4:2); "the lust of defiling passion" (2Pe 2:10, d0); "sensual passions of the flesh" (2Pe 2:18); "born, not of blood nor of the will of the flesh nor of the will of man, but of God" (Joh 1:13)
    nodes here: #1450278 #1450279 #1450282; 9 elsewhere
#17050 [prior-capture/statement/evidence, this run] Soul-offering as the will of the Lord: "it was the will of the Lord to crush him … when his soul makes an offering for guilt … the will of the Lord shall prosper" (Isa 53:10).
    nodes here: #1298234 #1298237 #1298241 #1298243 #1298249 #1298252 #1298241 #1298241 #1298241
#17281 [prior-capture/statement/evidence, this run] 3.10 God, animals and things — the vocabulary is not limited to humans ◆ fringe: *God has a heart:* grieved (Gen 6:6); speaks in it (Gen 8:21); "a man after my own heart" (1Sa 13:14; Act 13:22); "My heart recoils within me; my compassion grows warm and tender" (Hos 11:8); "he does not afflict from his heart" (Lam 3:33); "my eyes and my heart will be there" (1Ki 9:3); "the intents of his heart" (Jer 23:20); "with all my heart and all my soul" (Jer 32:41).; *God has a soul:* "my soul hates" (Isa 1:14); "my soul delights" (Isa 42:1; Mat 12:18); "my soul shall not abhor you" (Lev 26:11); "Does your soul loathe Zion?" (Jer 14:19); "my soul has no pleasure in him" (Heb 10:38); "The Lord God has sworn by himself [nephesh]" (Amo 6:8; Jer 51:14); "shall I not avenge myself [nephesh]" (Jer 5:9, 29; 9:9).; *God's spirit and breath:* "the breath of his mouth" (Psa 33:6); "the breath of his lips" (Isa 11:4); "God is spirit" (Joh 4:24).; *Animals:*; "living creatures" (nephesh, Gen 1); "They all have the same breath" (Ecc 3:19); "the spirit of the beast" (Ecc 3:21); a beast's mind given to a man (Dan 4:16); "the spirit of the living creatures was in the wheels" (Eze 1:20–21; 10:17); "all flesh" includes animals (Gen 6–9); *Places and things:* heart of the sea, earth and heaven (§2.1a); Sheol's appetite (Isa 5:14); idols with no breath (§2.3e).
    nodes here: #1464184 #1464189; 45 elsewhere
#17668 [prior-capture/statement/evidence, this run] Hebrews 10:5–10. Psalm 40 is read as the words of Christ: "a body have you prepared for me", "by that will we have been sanctified". It sits after *Not the offering itself*.
    nodes here: #1503030 #1503101 #1502084 #1502086 #1502089 #1502089; 1 elsewhere
#17687 [prior-capture/statement/evidence, this run] Said at parting: *"I will return to you if God wills"* (Act 18:21), after he *"declined"* to stay longer (18:20).
    nodes here: #1462797 #1462801; 1 elsewhere
#17688 [prior-capture/statement/evidence, this run] Said with purpose: *"I will come to you soon, if the Lord wills, and I will find out not the talk of these arrogant people but their power"* (1Co 4:19). Then *"What do you wish? Shall I come to you with a rod, or with love?"* (4:21). Their will is asked too.
    nodes here: #1482004 #1482006 #1482008 #1482009 #1482011 #1482006 #1482008 #1482011; 2 elsewhere
#17692 [prior-capture/statement/evidence, this run] Yielded by others: Paul *"would not be persuaded, we ceased and said, 'Let the will of the Lord be done'"* (Act 21:14), after *"What are you doing, weeping and breaking my heart?"* (21:13). Here the friends' will gives way, to the Lord's will as they read it in Paul's resolve.
    nodes here: #1464482 #1464483 #1464485; 2 elsewhere
#19681 [prior-capture/statement/UNMARKED, older] What this verse shows of choosing: A choice of one's own accord stands alongside God putting the care into the heart, and alongside his will (v5).; Both are named; neither cancels the other.; Its inner ground is earnestness.; It is not commanded, and it is meant to prove that love is genuine.; Desire and readiness have to be completed in the doing.
    nodes here: #1488114
#19856 [prior-capture/statement/UNMARKED, older] Own accord, and God at work: Two things are named side by side and not set against each other: *"thanks be to God, who put into the heart of Titus the same earnest care I have for you"*; *"being himself very earnest he is going to you of his own accord"* (2Cor 8:16–17); The Macedonians gave *"of their own accord"*, and the order of their giving is set out: *"they gave themselves first to the Lord and then by the will of God to us"* (8:3, 5). The church's choice is joined to the Spirit's in the same verb: *"it has seemed good to the Holy Spirit and to us"* (Act 15:28). The psalmist chooses, and asks God to give the room to carry it out: *"I will run in the way of your commandments when you enlarge my heart!"* (Psa 119:32). I read these verses as saying that what God puts into the heart becomes the person's own. The verses name both and do not explain how they fit.
    nodes here: #1488114; 12 elsewhere
#20168 [prior-capture/statement/evidence, this run] After consecration: *"You have now consecrated yourselves to the Lord. Come near … and all who were of a willing heart brought burnt offerings"* (2Ch 29:31).
    nodes here: #1205253 #1205254 #1205255 #1205255
#20201 [prior-capture/statement/evidence, this run] His will, positively: *"he has mercy on whomever he wills, and he hardens whomever he wills"* (Rom 9:18). *"So then it depends not on human will or exertion, but on God, who has mercy"* (9:16). Then the objection, *"who can resist his will?"* (9:19), and the potter: *"Will what is molded say to its molder, 'Why have you made me like this?'"* (9:20).; *"Of his own will he brought us forth by the word of truth"* (Jam 1:18). Just before: *"desire when it has conceived gives birth to sin"* (1:15), and the Father of lights *"with whom there is no variation"* (1:17).; *"not wishing that any should perish, but that all should reach repentance"* (2Pe 3:9), said against those who *"count slowness"*.; *"when God desired to show more convincingly … the unchangeable character of his purpose"* (Heb 6:17). This verse is in both the will set and the plan set.
    nodes here: #1477450 #1477452 #1477454 #1478156 #1478164 #1478166 #1479171 #1506885 #1506888 #1506889 #1477456 #1478156 #1506888; 6 elsewhere
#22967 [layer-2/pairing/evidence, this run] In Act 24:25 will (G3333, summon) stands seventeen words after reasoned, in Felix's reply: the reasoning ends with Felix sending Paul away and promising to call him later; the words are not joined.
    nodes here: #1465369 #1465387; traces #22861
#23453 [layer-2/pairing/evidence, this run] In 1Sa 18:25 Saul says the king desires only a bride-price of foreskins, while he thinks to make David fall by the Philistines: the stated desire covers the thought. In 1Ch 28:9 Solomon is to serve with a willing mind, for the Lord understands every plan and thought. In 2Sa 14:17 and 2Ki 7:12 will is the future of the quoted thought.
    nodes here: #1142414 #1173279 #1193138 #1142420 #1142422 #1173256 #1193125; 2 elsewhere; traces #22905 #22906 #22910
#24462 [layer-2/pairing/evidence, this run] In Rom 9:18 wills (G2309) stands twice, two places before and two after hardens, closing each half of the balanced sentence: the mercy and the hardening are each tied to whomever he wills. The WordNet control pairs hardened with soft as antonyms; no word of softness stands in the verse.
    nodes here: #1477454 #1477452 #1477456; traces #24415
#26060 [layer-2/pairing/evidence, this run] The passions are the thing to leave: flee (G5343) them and pursue righteousness instead (2Ti 2:22), abstain (G0568I) from them (1Pe 2:11), no longer live for them but for the will (G2307) of God (1Pe 4:2), not be conformed (G4964) to them (1Pe 1:14), and renounce them while living self-controlled (Tit 2:12).
    nodes here: #1508110 #1508108 #1508112; 11 elsewhere
#26243 [layer-1/group/evidence, this run] The will of the Lord as what pleases him and then prospers: in Isa 53:10 the Lord's pleasure is to crush his servant and the same will goes on to prosper in the servant's hand; a verb of pleasure and a noun of pleasure carry it, so the will is the Lord's own purpose bringing the outcome, not a wish of the servant.
    nodes here: #1298234 #1298249 #1129527 #1413684
#26244 [layer-1/group/evidence, this run] The will of the Father as what the Son seeks and does, set against a will of his own: in Joh 5:30 and Joh 6:38 the Son names the sender's will and sets aside his own, and in Joh 6:39 the sender's will is given as the task he carries out; the will of the sender is stated in contrast to a will of his own.
    nodes here: #1450446 #1450448 #1450558 #1450560 #1450566 #1454791
#26245 [layer-1/group/evidence, this run] Human will as a source that does not give birth to the children of God: in Joh 1:13 the will of the flesh and the will of man stand beside blood as origins from which they are not born, so the will names a human source of origin, set against God.
    nodes here: #1450278 #1450282
#26246 [layer-1/group/evidence, this run] The will of God as what is known, tested and done: a worshiper does it (Joh 9:31), the renewed mind discerns it (Rom 12:2), it is to be understood (Eph 5:17), a Christian lives for it (1Pe 4:2), David is to carry out the whole of it (Act 13:22), Paul is appointed to know it (Act 22:14), the Son has come to do it (Heb 10:7, Heb 10:9) and the hearers of Ezra are to do it (Ezr 10:11); the noun is God's will as an object of knowing and doing.
    nodes here: #1450837 #1477050 #1492765 #1508112 #1464189 #1464593 #1503030 #1503101 #1219414 #1263294 #1263935 #1264799 #1510702 #1495909 #1493049 #1413796 #1413808 #1425749 #1439642 #1439650 #1504002 #1497379 #1508482 #1478281 #1454816 #1508503
#26247 [layer-1/group/evidence, this run] The will of God as the ground or measure of what happens among people: the friends of Paul stop pleading and let the Lord's will stand (Act 21:14), and the Macedonians give themselves to Paul under God's will (2Co 8:5); the will is named as what the event falls under.
    nodes here: #1464485 #1488114 #1478147 #1478166 #1478272 #1491097 #1516585 #1508494 #1508495 #1413824 #1221731
#26248 [layer-1/group/evidence, this run] A person's own wish not to do something: Paul reports that going to Corinth was not Apollos's will for the present (1Co 16:12), the will being the man's own preference, which Paul states without overriding it.
    nodes here: #1482795 #1454283 #1454813 #1425858
#26249 [layer-1/group/evidence, this run] Willingly as acting freely and without compulsion: the Israelites give the earrings freely (Judg 8:25), the creation was subjected unwillingly (Rom 8:20), elders are to shepherd freely and not under compulsion (1Pe 5:2) and those of a willing heart bring offerings (2Ch 29:31); the word marks the act as the person's own choice, carried by different codes on different words.
    nodes here: #1105104 #1476860 #1508123 #1205253 #1191731 #1193492 #1211445 #1193637 #1263225 #1193125 #1280594 #1113454 #1113558 #1024826
#26250 [layer-1/group/evidence, this run] A refusal stated with the will that does not stand: in Mat 21:29 the son answers that he will not, and later he changes his mind and goes; the will is voiced as a refusal and then reversed.
    nodes here: #1411495
#26251 [layer-1/enrichment/evidence, this run] H2654A, head to delight in, and H2656, head pleasure, bear the will of Isa 53:10 and 1Sa 2:25 as the Lord's pleasure, a sense nearer delight than a decision; the English will renders both codes; in Mat 11:26 G1715, head before, carries the surface will for the Father's gracious will, so the sense there rests on the verse.
    nodes here: #1298234 #1298249 #1129527 #1413684; traces #26243
#26252 [layer-1/enrichment/evidence, this run] G2307, head will/desire, bears the noun in Joh 5:30, Joh 6:38 and Joh 6:39; the head names the will, and whose it is (the sender's or the Son's own) comes from the verse.
    nodes here: #1450446 #1450448 #1450558 #1450560 #1450566 #1454791; traces #26244
#26253 [layer-1/enrichment/evidence, this run] G2307, head will/desire, bears the noun in Joh 1:13; the head gives the will and the verse gives it as the flesh's and man's.
    nodes here: #1450278 #1450282; traces #26245
#26254 [layer-1/enrichment/evidence, this run] G2307, head will/desire, bears the noun in eight verses, and in Ezr 10:11 H7522, head acceptance, renders the same do his will; the Hebrew head names acceptance more than willing, so the sense in Ezr 10:11 rests on the verse.
    nodes here: #1450837 #1477050 #1492765 #1508112 #1464189 #1464593 #1503030 #1503101 #1219414 #1263294 #1263935 #1264799 #1510702 #1495909 #1493049 #1413796 #1413808 #1425749 #1439642 #1439650 #1504002 #1497379 #1508482 #1478281 #1454816 #1508503; traces #26246
#26255 [layer-1/enrichment/evidence, this run] G2307, head will/desire, bears the noun in Act 21:14, 2Co 8:5, Rom 15:32, Rom 1:10, Gal 1:4, Rev 4:11, 1Pe 3:17 and Mat 18:14, G2309, head to will/desire, the verb beside it in 1Pe 3:17, G1013, head plan, the will of Rom 9:19, and H7470, head pleasure, the will of Ezr 7:18; the head names willing, planning or pleasure and the ground of events is read from the verse.
    nodes here: #1464485 #1488114 #1478147 #1478166 #1478272 #1491097 #1516585 #1508494 #1508495 #1413824 #1221731; traces #26247
#26256 [layer-1/enrichment/evidence, this run] G2307, head will/desire, bears the noun in 1Co 16:12 and G2309, head to will/desire, the verb of Joh 8:44 and Joh 7:17; in Mar 14:7 G2192, head to have/be, carries the surface will for whenever you want; the head names the will, and the wish to refuse or to do is read from the clause.
    nodes here: #1482795 #1454283 #1454813 #1425858; traces #26248
#26257 [layer-1/enrichment/evidence, this run] G1635 and G1596, head voluntarily, bear the sense in Rom 8:20 and 1Pe 5:2; H5081G, head willing, the willing heart of 2Ch 29:31 and the willing spirit of Psa 51:12; H5068, head be willing, and H5071, head freewill offering, the willing offering of the chronicler; H2655, head delighting, and H2656, head pleasure, the willing mind and hands; H5414G, head give/deliver/send/produce, is a verb of giving, so willingly in Judg 8:25 is the English rendering and not the head's sense.
    nodes here: #1105104 #1476860 #1508123 #1205253 #1191731 #1193492 #1211445 #1193637 #1263225 #1193125 #1280594 #1113454 #1113558 #1024826; traces #26249
#26258 [layer-1/enrichment/evidence, this run] G2309, head to will/desire, bears the verb in Mat 21:29; the head names willing and the refusal is read from the negation.
    nodes here: #1411495; traces #26250
