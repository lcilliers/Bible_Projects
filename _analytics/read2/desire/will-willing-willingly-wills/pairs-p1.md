# read2 packet: desire / will; willing; willingly; wills -- step 2.1 (what stands with the subgroup's words in each verse, read from the stored structure) -- part 1 of 7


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

AUTOMATIC SPLIT: the subgroup is over its caps (232 occurrences, 69 codes), so it is read in parts: one part holds whole meanings (the occurrences of a lettered code stay together) and a meaning too large for a part is cut in batches of verses. This part holds 67 of the 232 occurrences, on the codes G1014, G1510, G2307, G2309, G2532, G3195, G3303, G3385, G4160G, H0014, H0227A, H0518I, H0854, H3318P, H3426, H3588A, H3820A, H4994, H5315L, H5352, H5414I, H5927G, H6213A, H7522, H7725J; other occurrences in these verses are not yours to read in this part.
SUBGROUP 'will; willing; willingly; wills' -- definition so far: Choosing or consenting: the will, being ready, acting by consent, and willing as a verb. [judged from the meaning of the surfaces in context, packet 65, run RUN-20261130_101032_186-COLLECTIONBUILD]
surfaces: will; willing; willing to; willingly; wills
67 occurrences in 64 verses

CODES (lettered code | surfaces here | gloss (a label) | sense head):
- G1014 | will, willing | to plan | to plan
- G1510 | will | to be | to be
- G2307 | will | will/desire | will/desire
- G2309 | will, willing to, wills | to will/desire | to will/desire
- G2532 | will | and | and
- G3195 | will | to ensue | to ensue
- G3303 | will | on the other hand | on the other hand
- G3385 | Will, will | surely not | surely not
- G4160G | will | to do/make: do | to do/make: do
- H0014 | willing | be willing | be willing
- H0227A | will | then | then
- H0518I | Will, will | if: surely yes | surely yes
- H0854 | willing | with | with
- H3318P | will | to come out: surrender | surrender/failed(heart)
- H3426 | will | there | there
- H3588A | will | for | for
- H3820A | will | heart | heart
- H4994 | will | please | please
- H5315L | will, willing | soul: appetite | soul: appetite
- H5352 | will | to clear | to clear
- H5414I | will | to give: make | make
- H5927G | will | to ascend: rise | rise/go
- H6213A | will | to make: do | do/perform
- H7522 | wills | acceptance | acceptance
- H7725J | will | to return: again | again/constantly

DIFFERING SURFACES: these codes carry different surfaces within the subgroup; the lexicon is given for them only. State why the surfaces differ.
- G1014 surfaces ['will', 'willing']; meaning tree: to wish, will, desire; to choose, determine, plan / <b>to be willing, disposed,</b> <ref='Mrk.15.15'>Mk. 15:15</ref>; <ref='Act.25.20'>Acts 25:20;</ref> 28:18; <b>to intend,</b> <ref='Mat.1.19'>Mt. 1:19</ref>; <ref='Act.5.28'>Acts 5:28;</ref> 12:4; <ref='2Co.1.15'>2Cor. 1:15;</ref> <b>to desire,</b> <ref='1Ti.6.9'>1Tim. 6:9;</ref> <b>to choose, be pleased,</b> <ref='Jhn.18.39'>Jn. 18:39</ref>; <ref='Act.18.15'>Acts 18:15;</ref> <ref='Jas.3.4'>Jas. 3:4;</ref> <b>to will, decree, appoint,</b> <ref='Luk.22.42'>Lk. 22:42</ref>; <ref='Jas.1.18'>Jas. 1:18;</ref> <ref='1Co.12.11'>1Cor. 12:11;</ref> <ref='1Ti.2.8'>1Tim. 2:8;</ref> 5:14; <greek>ἐβουλόμην</greek>, <b>I could wish,</b> <ref='Act.25.22'>Acts 25:22</ref>
- G2309 surfaces ['will', 'willing to', 'wills']; meaning tree: to will, decide, want to; wish, desire / <b>to exercise the will,</b> properly by an unimpassioned operation; <b>to be willing, wish</b> <ref='Mat.17.4'>Mt. 17:4</ref>; <b>to be inclined, disposed,</b> <ref='Rom.13.3'>Rom. 13:3;</ref> <b>to choose, decide</b> <ref='Luk.1.62'>Lk. 1:62</ref>; <b>to intend, design,</b> <ref='Luk.14.28'>Lk. 14:28</ref>; <b>to will,</b> <ref='Jhn.5.21; 21:22'>Jn. 5:21; 21:22</ref>; <greek>ἤθελον</greek>, <b>I could wish,</b> <ref='Gal.4.20'>Gal. 4:20</ref>
- H5315L surfaces ['will', 'willing']; meaning tree: soul, self, life, creature, person, appetite, mind, living being, desire, emotion, passion / that which breathes, the breathing substance or being, soul, the inner being of man / living being / living being (with life in the blood) / the man himself, self, person or individual / seat of the appetites / seat of emotions and passions / activity of mind / uncertain / activity of the will / uncertain / activity of the character / uncertain

PAIRINGS (WordNet, subgroup surface with a partner surface of this collection; partner stands in these verses of the part):
- willing ~ inclined (similar, weight 1); in: none of this part

VERSES (* = occurrence of the subgroup; each word #id, position, surface | code morph):
## Eze 20:8 (Ezek.20.8)
But they rebelled against me and were not willing to listen to me. None of them cast away the detestable things their eyes feasted on, nor did they forsake the idols of Egypt. “Then I said I would pour out my wrath upon them and spend my anger against them in the midst of the land of Egypt.
 #1348478 0 rebelled | H4784 HVhw3mp
 #1348479 1 not | H3808 HTn NEGATOR unit "not" x4 head
 #1348480 1 and | H9002 HC unit "not" x4 prefix
 #1348481 1 in/on/with | H9003 HR unit "not" x4 prefix
 #1348482 1 me | H9030 HSp1bs unit "not" x4 suffix
*#1348483 2 willing | H0014 HVqp3cp
 #1348484 3 listen | H8085G HVqcc unit "listen" x2 head
 #1348485 3 to/for | H9005 HR unit "listen" x2 prefix
 #1348486 4 None | H3808 HTn NEGATOR unit "None" x2 head
 #1348487 4 their | H9028 HSp3mp unit "None" x2 suffix
 #1348488 5 of them | H0376I HNcmsa unit "of them" x3 content_part
 #1348489 5 of them | H0413 HR unit "of them" x3 content_part
 #1348490 5 me | H9030 HSp1bs unit "of them" x3 suffix
 #1348491 6 cast away | H7993 HVhp3cp
 #1348492 7 detestable things | H8251 HNcmpc unit "detestable things" x2 content_part
 #1348493 7 detestable things | H0853 HTo unit "detestable things" x2 content_part
 #1348494 8 eyes | H5869A HNcfdc
 #1348495 9 nor | H3808 HTn NEGATOR
 #1348496 10 forsake | H5800A HVqp3cp
 #1348497 11 idols | H1544 HNcmpc unit "idols" x3 content_part
 #1348498 11 idols | H0853 HTo unit "idols" x3 content_part
 #1348499 11 and | H9002 HC unit "idols" x3 prefix
 #1348500 12 Egypt | H4714G HNpl
 #1348501 13 said | H0559 HVqw1cs
 #1348502 14 pour out | H8210G HVqcc unit "pour out" x2 head
 #1348503 14 to/for | H9005 HR unit "pour out" x2 prefix
 #1348504 15 wrath | H2534 HNcfsc
 #1348505 16 upon | H5921A HR unit "upon" x2 head
 #1348506 16 my | H9020 HSp1bs unit "upon" x2 suffix
 #1348507 17 spend | H3615J HVpcc unit "spend" x3 head
 #1348508 17 to/for | H9005 HR unit "spend" x3 prefix
 #1348509 17 them | H9038 HSp3mp unit "spend" x3 suffix
 #1348510 18 anger | H0639G HNcmsc
 #1348511 19 midst | H8432 HNcmsc unit "midst" x5 head
 #1348512 19 in/on/with | H9003 HR unit "midst" x5 prefix
 #1348513 19 my | H9020 HSp1bs unit "midst" x5 suffix
 #1348514 19 in/on/with | H9003 HR unit "midst" x5 prefix
 #1348515 19 them | H9038 HSp3mp unit "midst" x5 suffix
 #1348516 20 land | H0776G HNcfsc
 #1348517 21 Egypt | H4714G HNpl

## Eze 8:13 (Ezek.8.13)
He said also to me, “You will see still greater abominations that they commit.”
 #1348840 0 said | H0559 HVqw3ms
*#1348841 1 will | H7725J HVqi2ms
 #1348842 2 see | H7200G HVqi2ms
 #1348843 3 still | H5750 HAcmsa unit "still" x3 content_part
 #1348844 3 still | H0413 HR unit "still" x3 content_part
 #1348845 3 me | H9030 HSp1bs unit "still" x3 suffix
 #1348846 4 greater | H1419A HAafpa
 #1348847 5 abominations | H8441 HNcfpa
 #1348848 6 that | H0834A HTr
 #1348849 7 they | H1992 HPp3mp
 #1348850 8 commit | H6213H HVqrmpa

## Eze 8:15 (Ezek.8.15)
Then he said to me, “Have you seen this, O son of man? You will see still greater abominations than these.”
 #1348851 0 said | H0559 HVqw3ms
 #1348852 1 to | H0413 HR
 #1348853 2 seen | H7200G HVqp2ms unit "seen" x3 head
 #1348854 2 [¿] | H9008 HTi unit "seen" x3 prefix
 #1348855 2 me | H9030 HSp1bs unit "seen" x3 suffix
 #1348856 3 son | H1121A HNcmsc
 #1348857 4 man | H0120G HNcmsa party=human
*#1348858 5 will | H7725J HVqi2ms
 #1348859 6 see | H7200G HVqi2ms
 #1348860 7 still | H5750 HAcmsa
 #1348861 8 greater | H1419A HAafpa
 #1348862 9 abominations | H8441 HNcfpa
 #1348863 10 than | H9006 HR
 #1348864 11 these | H0428 HTm

## Job 9:31 (Job.9.31)
yet you will plunge me into a pit, and my own clothes will abhor me.
*#1234907 0 will | H0227A HD
 #1234908 1 plunge | H2881 HVqi2ms
 #1234909 2 pit | H7845H HNcfsa unit "pit" x2 head
 #1234910 2 in/on/with | H9003 HRd unit "pit" x2 prefix
 #1234911 3 clothes | H8008 HNcfpc unit "clothes" x3 head
 #1234912 3 my | H9020 HSp1bs unit "clothes" x3 suffix
 #1234913 3 me | H9030 HSp1bs unit "clothes" x3 suffix
 #1234914 4 abhor | H8581 HVpq3cp unit "abhor" x2 head
 #1234915 4 me | H9030 HSp1bs unit "abhor" x2 suffix

## Num 14:18 (Num.14.18)
‘The Lord is slow to anger and abounding in steadfast love, forgiving iniquity and transgression, but he will by no means clear the guilty, visiting the iniquity of the fathers on the children, to the third and the fourth generation.’
 #1044577 0 Lord | H3068G HNpt party=divine
 #1044578 1 slow | H0750 HAamsc
 #1044579 2 anger | H0639G HNcmda
 #1044580 3 abounding | H7227A HAamsc unit "abounding" x2 head
 #1044581 3 and | H9002 HC unit "abounding" x2 prefix
 #1044582 4 steadfast love | H2617A HNcmsa
 #1044583 5 forgiving | H5375I HVqrmsa
 #1044584 6 iniquity | H5771G HNcmsa
 #1044585 7 transgression | H6588 HNcmsa unit "transgression" x2 head
 #1044586 7 and | H9002 HC unit "transgression" x2 prefix
*#1044587 8 will | H5352 HVpaa
 #1044588 9 no | H3808 HTn NEGATOR
 #1044589 10 clear | H5352 HVpi3ms
 #1044590 11 visiting | H6485I HVqrmsa
 #1044591 12 iniquity | H5771G HNcmsc
 #1044592 13 fathers | H0001G HNcfpa
 #1044593 14 on | H5921A HR
 #1044594 15 children | H1121A HNcmpa
 #1044595 16 to | H5921A HR
 #1044596 17 third | H8029 HNcmpa
 #1044597 18 and | H5921A HR unit "and" x2 head
 #1044598 18 and | H9002 HC unit "and" x2 prefix
 #1044599 19 fourth | H7256 HNcmpa

## Deu 29:20 (Deut.29.20)
The Lord will not be willing to forgive him, but rather the anger of the Lord and his jealousy will smoke against that man, and the curses written in this book will settle upon him, and the Lord will blot out his name from under heaven.
 #1066938 0 Lord | H3068G HNpt party=divine
 #1066939 1 not | H3808 HTn NEGATOR
*#1066940 2 willing | H0014 HVqi3ms
 #1066941 3 forgive | H5545 HVqcc
 #1066942 4 but | H3588A HTc unit "but" x3 head
 #1066943 4 to/for | H9005 HRd unit "but" x3 prefix
 #1066944 4 him | H9033 HSp3ms unit "but" x3 suffix
 #1066945 5 rather | H0227A HD
 #1066946 6 anger | H0639G HNcmsc
 #1066947 7 Lord | H3068G HNpt party=divine
 #1066948 8 jealousy | H7068 HNcfsc unit "jealousy" x2 head
 #1066949 8 and | H9002 HC unit "jealousy" x2 prefix
 #1066950 9 smoke | H6225 HVqi3ms
 #1066951 10 man | H0376G HNcmsa party=human unit "man" x3 head
 #1066952 10 in/on/with | H9003 HRd unit "man" x3 prefix
 #1066953 10 his | H9023 HSp3ms unit "man" x3 suffix
 #1066954 11 curses | H0423 HNcfsa unit "curses" x5 content_part
 #1066955 11 [the] | H9009 HTd unit "curses" x5 prefix
 #1066956 11 in/on/with | H9003 HRd unit "curses" x5 prefix
 #1066957 11 him | H9033 HSp3ms unit "curses" x5 suffix
 #1066958 11 curses | H3605 HNcmsc unit "curses" x5 content_part
 #1066959 12 written | H3789 HVqsfsa unit "written" x2 head
 #1066960 12 [the] | H9009 HTd unit "written" x2 prefix
 #1066961 13 this | H2088 HTm unit "this" x2 head
 #1066962 13 [the] | H9009 HTd unit "this" x2 prefix
 #1066963 14 book | H5612H HNcmsa unit "book" x2 head
 #1066964 14 in/on/with | H9003 HRd unit "book" x2 prefix
 #1066965 15 settle | H7257 HVqq3fs unit "settle" x3 content_part
 #1066966 15 settle | H1931 HPp3ms unit "settle" x3 content_part
 #1066967 15 [the] | H9009 HTd unit "settle" x3 prefix
 #1066968 16 Lord | H3068G HNpt party=divine
 #1066969 17 blot out | H4229A HVqq3ms
 #1066970 18 name | H8034 HNcmsc unit "name" x2 content_part
 #1066971 18 name | H0853 HTo unit "name" x2 content_part
 #1066972 19 from | H9006 HR unit "from" x2 prefix
 #1066973 19 his | H9023 HSp3ms unit "from" x2 suffix
 #1066974 20 under | H8478G HNcmsc
 #1066975 21 heaven | H8064 HNcmpa unit "heaven" x2 head
 #1066976 21 [the] | H9009 HTd unit "heaven" x2 prefix

## Dan 11:36 (Dan.11.36)
“And the king shall do as he wills. He shall exalt himself and magnify himself above every god, and shall speak astonishing things against the God of gods. He shall prosper till the indignation is accomplished; for what is decreed shall be done.
 #1375789 0 king | H4428G HNcmsa unit "king" x3 head
 #1375790 0 [the] | H9009 HTd unit "king" x3 prefix
 #1375791 0 his | H9023 HSp3ms unit "king" x3 suffix
 #1375792 1 do | H6213A HVqq3ms
*#1375793 2 wills | H7522 HNcmsc unit "wills" x2 head
 #1375794 2 like/as | H9004 HR unit "wills" x2 prefix
 #1375795 3 exalt | H7311A HVtu3ms
 #1375796 4 magnify | H1431 HVtu3ms
 #1375797 5 above | H5921A HR
 #1375798 6 every | H3605 HNcmsc
 #1375799 7 god | H0410K HNcmsa party=divine
 #1375800 8 speak | H1696G HVpi3ms
 #1375801 9 astonishing things | H6381 HVNrfpa
 #1375802 10 against | H5921A HR unit "against" x2 head
 #1375803 10 and | H9002 HC unit "against" x2 prefix
 #1375804 11 God | H0410G HNcmsc party=divine
 #1375805 12 gods | H0410K HNcmpa party=divine
 #1375806 13 prosper | H6743B HVhq3ms
 #1375807 14 till | H5704 HR
 #1375808 15 indignation | H2195 HNcmsa
 #1375809 16 accomplished | H3615J HVqp3ms
 #1375810 17 for | H3588A HTc
 #1375811 18 decreed | H2782 HVNrfsa
 #1375812 19 done | H6213A HVNp3fs

## Jer 3:5 (Jer.3.5)
will he be angry forever, will he be indignant to the end?’ Behold, you have spoken, but you have done all the evil that you could.”
 #1316974 0 be | H5201 HVqi3ms unit "be" x2 head
 #1316975 0 [¿] | H9008 HTi unit "be" x2 prefix
 #1316976 1 forever | H5769G HNcmsa unit "forever" x2 head
 #1316977 1 to/for | H9005 HR unit "forever" x2 prefix
*#1316978 2 will | H0518I HTc
 #1316979 3 be | H8104I HVqi3ms
 #1316980 4 end | H5331 HNcmsa unit "end" x2 head
 #1316981 4 to/for | H9005 HR unit "end" x2 prefix
 #1316982 5 Behold | H2009 HTj
 #1316983 6 spoken | H1696G HVpp2fs
 #1316984 7 done | H6213A HVqw2fs
 #1316985 8 evil | H7451H HNcfpa unit "evil" x2 head
 #1316986 8 [the] | H9009 HTd unit "evil" x2 prefix
 #1316987 9 could | H3201 HVqw2ms

## Psa 27:12 (Ps.27.12)
Give me not up to the will of my adversaries; for false witnesses have risen against me, and they breathe out violence.
 #1249108 0 Give | H5414G HVqj2ms unit "Give" x2 content_part
 #1249109 0 Give | H0408 HTn NEGATOR unit "Give" x2 content_part
*#1249110 1 will | H5315L HNcfsc unit "will" x3 head
 #1249111 1 in/on/with | H9003 HR unit "will" x3 prefix
 #1249112 1 me | H9030 HSp1bs unit "will" x3 suffix
 #1249113 2 adversaries | H6862C HNcmpc
 #1249114 3 false | H8267 HNcmsa
 #1249115 4 witnesses | H5707 HNcmpc unit "witnesses" x3 head
 #1249116 4 in/on/with | H9003 HRd unit "witnesses" x3 prefix
 #1249117 4 me | H9030 HSp1bs unit "witnesses" x3 suffix
 #1249118 5 risen | H6965J HVqp3cp unit "risen" x3 content_part
 #1249119 5 my | H9020 HSp1bs unit "risen" x3 suffix
 #1249120 5 risen | H3588A HTc unit "risen" x3 content_part
 #1249121 6 breathe out | H3307 HNcbsc unit "breathe out" x2 head
 #1249122 6 and | H9002 HC unit "breathe out" x2 prefix
 #1249123 7 violence | H2555 HNcmsa

## Jer 44:17 (Jer.44.17)
But we will do everything that we have vowed, make offerings to the queen of heaven and pour out drink offerings to her, as we did, both we and our fathers, our kings and our officials, in the cities of Judah and in the streets of Jerusalem. For then we had plenty of food, and prospered, and saw no disaster.
*#1318596 0 will | H6213A HVqaa unit "will" x2 content_part
*#1318597 0 will | H3588A HTc unit "will" x2 content_part
 #1318598 1 do | H6213A HVqi1cp
 #1318599 2 everything | H3605 HNcmsc unit "everything" x3 content_part
 #1318600 2 everything | H0853 HTo unit "everything" x3 content_part
 #1318601 2 everything | H1697I HNcmsa unit "everything" x3 content_part
 #1318602 3 that | H0834A HTr unit "that" x2 head
 #1318603 3 [the] | H9009 HTd unit "that" x2 prefix
 #1318604 4 vowed | H3318O HVqp3ms unit "vowed" x2 content_part
 #1318605 4 vowed | H6310G HNcmsc unit "vowed" x2 content_part
 #1318606 5 offerings | H6999H HVpcc unit "offerings" x4 head
 #1318607 5 to/for | H9005 HR unit "offerings" x4 prefix
 #1318608 5 from | H9006 HR unit "offerings" x4 prefix
 #1318609 5 our | H9025 HSp1bp unit "offerings" x4 suffix
 #1318610 6 queen | H4446 HNcfsc unit "queen" x2 head
 #1318611 6 to/for | H9005 HR unit "queen" x2 prefix
 #1318612 7 heaven | H8064 HNcmpa unit "heaven" x2 head
 #1318613 7 [the] | H9009 HTd unit "heaven" x2 prefix
 #1318614 8 out | H5258A HVhcc
 #1318615 9 drink offerings | H5262 HNcmpa unit "drink offerings" x3 head
 #1318616 9 to/for | H9005 HRd unit "drink offerings" x3 prefix
 #1318617 9 her | H9034 HSp3fs unit "drink offerings" x3 suffix
 #1318618 10 as | H0834A HTr unit "as" x2 head
 #1318619 10 like/as | H9004 HR unit "as" x2 prefix
 #1318620 11 did | H6213A HVqp1cp
 #1318621 12 we | H0587 HPp1bp
 #1318622 13 fathers | H0001G HNcfpc unit "fathers" x2 head
 #1318623 13 and | H9002 HC unit "fathers" x2 prefix
 #1318624 14 kings | H4428G HNcmpc unit "kings" x2 head
 #1318625 14 our | H9025 HSp1bp unit "kings" x2 suffix
 #1318626 15 officials | H8269 HNcmpc unit "officials" x3 head
 #1318627 15 and | H9002 HC unit "officials" x3 prefix
 #1318628 15 our | H9025 HSp1bp unit "officials" x3 suffix
 #1318629 16 cities | H5892B HNcmpc unit "cities" x3 head
 #1318630 16 in/on/with | H9003 HR unit "cities" x3 prefix
 #1318631 16 our | H9025 HSp1bp unit "cities" x3 suffix
 #1318632 17 Judah | H3063G HNpl
 #1318633 18 streets | H2351 HNcfpc unit "streets" x3 head
 #1318634 18 and | H9002 HC unit "streets" x3 prefix
 #1318635 18 in/on/with | H9003 HR unit "streets" x3 prefix
 #1318636 19 Jerusalem | H3389 HNpl
 #1318637 20 plenty | H7646 HVqw1cp
 #1318638 21 food | H3899G HNcmsa
 #1318639 22 prospered | H2896A HAampa unit "prospered" x2 content_part
 #1318640 22 prospered | H1961 HVqw1cp unit "prospered" x2 content_part
 #1318641 23 saw | H7200G HVqp1cp
 #1318642 24 no | H3808 HTn NEGATOR
 #1318643 25 disaster | H7451C HNcfsa unit "disaster" x2 head
 #1318644 25 and | H9002 HC unit "disaster" x2 prefix

## Joh 7:31 (John.7.31)
Yet many of the people believed in him. They said, “ When the Christ appears, will he do more signs than this man has done?”
 #1446324 0 Yet | G1161 CONJ
 #1446325 1 many | G4183 A-NPM
 #1446326 2 of | G1537 PREP
 #1446327 3 people | G3793 N-GSM
 #1446328 4 believed | G4100 V-AAI-3P
 #1446329 5 in | G1519 PREP
 #1446330 6 him | G0846 P-ASM
 #1446331 7 They | G2532 CONJ
 #1446332 8 said | G3004G V-IAI-3P
 #1446333 9 When | G3752 CONJ
 #1446334 10 Christ | G5547 N-NSM-T party=divine
 #1446335 11 appears | G2064 V-2AAS-3S
*#1446336 12 will | G3385 PRT-N
 #1446337 13 do | G4160G V-FAI-3S
 #1446338 14 more | G4183 A-NPM
 #1446339 15 signs | G4592 N-APN
 #1446340 16 this | G3778 D-NSM
 #1446341 17 done | G4160G V-AAI-3S

## 1Cor 1:1 (1Cor.1.1)
Paul, called by the will of God to be an apostle of Christ Jesus, and our brother Sosthenes,
 #1480419 0 Paul | G3972G N-NSM-P
 #1480420 1 called | G2822 A-NSM
 #1480421 2 by | G1223 PREP
*#1480422 3 will | G2307 N-GSN
 #1480423 4 God | G2316 N-GSM-T party=divine
 #1480424 5 apostle | G0652 N-NSM
 #1480425 6 Christ | G5547 N-GSM-T party=divine
 #1480426 7 Jesus | G2424G N-GSM-P party=divine
 #1480427 8 and | G2532 CONJ
 #1480428 9 brother | G0080 N-NSM party=human
 #1480429 10 Sosthenes | G4988 N-NSM-P

## 2Cor 1:1 (2Cor.1.1)
Paul, an apostle of Christ Jesus by the will of God, and Timothy our brother, To the church of God that is at Corinth, with all the saints who are in the whole of Achaia:
 #1486319 0 Paul | G3972G N-NSM-P
 #1486320 1 apostle | G0652 N-NSM
 #1486321 2 Christ | G5547 N-GSM-T party=divine
 #1486322 3 Jesus | G2424G N-GSM-P party=divine
 #1486323 4 by | G1223 PREP
*#1486324 5 will | G2307 N-GSN
 #1486325 6 God | G2316 N-GSM-T party=divine
 #1486326 7 and | G2532 CONJ
 #1486327 8 Timothy | G5095 N-NSM-P
 #1486328 9 our | G3588
 #1486329 10 brother | G0080 N-NSM party=human
 #1486330 11 church | G1577 N-DSF
 #1486331 12 God | G2316 N-GSM-T party=divine
 #1486332 13 that | G3588
 #1486333 14 is | G1510 V-PAP-DSF
 #1486334 15 at | G1722 PREP
 #1486335 16 Corinth | G2882 N-DSF-L
 #1486336 17 with | G4862 PREP
 #1486337 18 all | G3956 A-DPM
 #1486338 19 saints | G0040H A-DPM
 #1486339 20 who | G3588
 #1486340 21 are | G1510 V-PAP-DPM
 #1486341 22 in | G1722 PREP
 #1486342 23 whole | G3650 A-DSF
 #1486343 24 of | G3588
 #1486344 25 Achaia | G0882 N-DSF-L

## Eph 1:1 (Eph.1.1)
Paul, an apostle of Christ Jesus by the will of God, To the saints who are in Ephesus, and are faithful in Christ Jesus:
 #1491976 0 Paul | G3972G N-NSM-P
 #1491977 1 apostle | G0652 N-NSM
 #1491978 2 Christ | G5547 N-GSM-T party=divine
 #1491979 3 Jesus | G2424G N-GSM-P party=divine
 #1491980 4 by | G1223 PREP
*#1491981 5 will | G2307 N-GSN
 #1491982 6 God | G2316 N-GSM-T party=divine
 #1491983 7 saints | G0040H A-DPM
 #1491984 8 are | G1510 V-PAP-DPM
 #1491985 9 in | G1722 PREP
 #1491986 10 Ephesus | G2181 N-DSF-L
 #1491987 11 and | G2532 CONJ
 #1491988 12 faithful | G4103 A-DPM
 #1491989 13 in | G1722 PREP
 #1491990 14 Christ | G5547 N-DSM-T party=divine
 #1491991 15 Jesus | G2424G N-DSM-P party=divine

## Eph 1:5 (Eph.1.5)
he predestined us for adoption to himself as sons through Jesus Christ, according to the purpose of his will,
 #1492023 0 predestined | G4309 V-AAP-NSM
 #1492024 1 us | G2248 P-1AP
 #1492025 2 for | G1519 PREP
 #1492026 3 sons | G5206 N-ASF
 #1492027 4 through | G1223 PREP
 #1492028 5 Jesus | G2424G N-GSM-P party=divine
 #1492029 6 Christ | G5547 N-GSM-T party=divine
 #1492030 7 according | G2596 PREP
 #1492031 8 purpose | G2107 N-ASF
 #1492032 9 his | G0846
*#1492033 10 will | G2307 N-GSN

## Eph 6:6 (Eph.6.6)
not by the way of eye-service, as people-pleasers, but as bondservants of Christ, doing the will of God from the heart,
 #1492516 0 not | G3361 PRT-N NEGATOR
 #1492517 1 way | G2596 PREP
 #1492518 2 eye-service | G3787 N-ASF
 #1492519 3 as | G5613 PRT
 #1492520 4 people-pleasers | G0441 N-NPM
 #1492521 5 but | G0235 CONJ
 #1492522 6 as | G5613 PRT
 #1492523 7 bondservants | G1401 N-NPM
 #1492524 8 Christ | G5547 N-GSM-T party=divine
 #1492525 9 doing | G4160G V-PAP-NPM
*#1492526 10 will | G2307 N-ASN
 #1492527 11 God | G2316 N-GSM-T party=divine
 #1492528 12 from | G1537 PREP
 #1492529 13 heart | G5590G N-GSF

## Col 1:1 (Col.1.1)
Paul, an apostle of Christ Jesus by the will of God, and Timothy our brother,
 #1495298 0 Paul | G3972G N-NSM-P
 #1495299 1 apostle | G0652 N-NSM
 #1495300 2 Christ | G5547 N-GSM-T party=divine
 #1495301 3 Jesus | G2424G N-GSM-P party=divine
 #1495302 4 by | G1223 PREP
*#1495303 5 will | G2307 N-GSN
 #1495304 6 God | G2316 N-GSM-T party=divine
 #1495305 7 and | G2532 CONJ
 #1495306 8 Timothy | G5095 N-NSM-P
 #1495307 9 brother | G0080 N-NSM party=human

## Col 4:12 (Col.4.12)
Epaphras, who is one of you, a servant of Christ Jesus, greets you, always struggling on your behalf in his prayers, that you may stand mature and fully assured in all the will of God.
 #1495627 0 Epaphras | G1889 N-NSM-P
 #1495628 1 of | G1537 PREP
 #1495629 2 you | G5216 P-2GP
 #1495630 3 servant | G1401 N-NSM
 #1495631 4 Christ | G5547 N-GSM-T party=divine
 #1495632 5 greets | G0782 V-PNI-3S
 #1495633 6 you | G5209 P-2AP
 #1495634 7 always | G3842 ADV
 #1495635 8 struggling | G0075 V-PNP-NSM
 #1495636 9 your | G5216 P-2GP
 #1495637 10 behalf | G5228 PREP
 #1495638 11 in | G1722 PREP
 #1495639 12 prayers | G4335 N-DPF
 #1495640 13 that | G2443 PREP
 #1495641 14 stand | G2476 V-APS-2P
 #1495642 15 mature | G5046 A-NPM
 #1495643 16 and | G2532 CONJ
 #1495644 17 fully assured | G4137 V-RPP-NPM
 #1495645 18 in | G1722 PREP
 #1495646 19 all | G3956 A-DSN
*#1495647 20 will | G2307 N-DSN
 #1495648 21 God | G2316 N-GSM-T party=divine

## 1Th 5:18 (1Thess.5.18)
give thanks in all circumstances; for this is the will of God in Christ Jesus for you.
 #1496817 0 give thanks | G2168 V-PAM-2P
 #1496818 1 in | G1722 PREP
 #1496819 2 all | G3956 A-DSN
 #1496820 3 for | G1063 CONJ
 #1496821 4 this | G3778 D-NSN
*#1496822 5 will | G2307 N-NSN
 #1496823 6 God | G2316 N-GSM-T party=divine
 #1496824 7 in | G1722 PREP
 #1496825 8 Christ | G5547 N-DSM-T party=divine
 #1496826 9 Jesus | G2424G N-DSM-P party=divine
 #1496827 10 for | G1519 PREP
 #1496828 11 you | G5209 P-2AP

## 2Ti 1:1 (2Tim.1.1)
Paul, an apostle of Christ Jesus by the will of God according to the promise of the life that is in Christ Jesus,
 #1499990 0 Paul | G3972G N-NSM-P
 #1499991 1 apostle | G0652 N-NSM
 #1499992 2 Christ | G5547 N-GSM-T party=divine
 #1499993 3 Jesus | G2424G N-GSM-P party=divine
 #1499994 4 by | G1223 PREP
*#1499995 5 will | G2307 N-GSN
 #1499996 6 God | G2316 N-GSM-T party=divine
 #1499997 7 according to | G2596 PREP
 #1499998 8 promise | G1860 N-ASF
 #1499999 9 life | G2222 N-GSF
 #1500000 10 that | G3588 T-GSF
 #1500001 11 in | G1722 PREP
 #1500002 12 Christ | G5547 N-DSM-T party=divine
 #1500003 13 Jesus | G2424G N-DSM-P party=divine

## Heb 10:10 (Heb.10.10)
And by that will we have been sanctified through the offering of the body of Jesus Christ once for all.
 #1502082 0 by | G1722 PREP
 #1502083 1 that | G3739 R-DSN
*#1502084 2 will | G2307 N-DSN
 #1502085 3 been | G1510 V-PAI-1P
 #1502086 4 sanctified | G0037 V-RPP-NPM
 #1502087 5 through | G1223 PREP
 #1502088 6 offering | G4376 N-GSF
 #1502089 7 body | G4983 N-GSN
 #1502090 8 Jesus | G2424G N-GSM-P party=divine
 #1502091 9 Christ | G5547 N-GSM-T party=divine
 #1502092 10 once | G2178 ADV

## Heb 13:21 (Heb.13.21)
equip you with everything good that you may do his will, working in us that which is pleasing in his sight, through Jesus Christ, to whom be glory forever and ever. Amen.
 #1502113 0 equip | G2675 V-AAO-3S
 #1502114 1 you | G5209 P-2AP
 #1502115 2 with | G1722 PREP
 #1502116 3 everything | G3956 A-DSN
 #1502117 4 good | G0018 A-DSN
 #1502118 5 that | G1519 PREP
 #1502119 6 do | G4160G V-AAN
 #1502120 7 his | G0846 P-GSM
*#1502121 8 will | G2307 N-ASN
 #1502122 9 working | G4160G V-PAP-NSM
 #1502123 10 in | G1722 PREP
 #1502124 11 pleasing | G2101 A-ASN
 #1502125 12 his | G0846 P-GSM
 #1502126 13 sight | G1799 PREP
 #1502127 14 through | G1223 PREP
 #1502128 15 Jesus | G2424G N-GSM-P party=divine
 #1502129 16 Christ | G5547 N-GSM-T party=divine
 #1502130 17 whom | G3739 R-DSM
 #1502131 18 glory | G1391 N-NSF
 #1502132 19 forever | G0165H N-APM
 #1502133 20 ever | G0165H N-GPM
 #1502134 21 Amen | G0281 INJ-HEB

## Psa 41:2 (Ps.41.2)
the Lord protects him and keeps him alive; he is called blessed in the land; you do not give him up to the will of his enemies.
 #1250035 0 Lord | H3068G HNpt party=divine
 #1250036 1 protects | H8104H HVqi3ms
 #1250037 2 alive | H2421 HVpu3ms unit "alive" x2 head
 #1250038 2 him | H9033 HSp3ms unit "alive" x2 suffix
 #1250039 3 called blessed | H0833 HVPq3ms unit "called blessed" x2 head
 #1250040 3 him | H9033 HSp3ms unit "called blessed" x2 suffix
 #1250041 4 land | H0776G HNcfsa unit "land" x2 head
 #1250042 4 in/on/with | H9003 HRd unit "land" x2 prefix
 #1250043 5 give | H5414G HVqj2ms unit "give" x3 content_part
 #1250044 5 not | H0408 HTn NEGATOR unit "give" x3 content_part
 #1250045 5 and | H9002 HC unit "give" x3 prefix
*#1250046 6 will | H5315L HNcfsc unit "will" x3 head
 #1250047 6 in/on/with | H9003 HR unit "will" x3 prefix
 #1250048 6 him | H9033 HSp3ms unit "will" x3 suffix
 #1250049 7 his | H9023 HSp3ms
 #1250050 8 enemies | H0341 HVqrmpc

## Jer 38:17 (Jer.38.17)
Then Jeremiah said to Zedekiah, “ Thus says the Lord, the God of hosts, the God of Israel: If you will surrender to the officials of the king of Babylon, then your life shall be spared, and this city shall not be burned with fire, and you and your house shall live.
 #1319319 0 Jeremiah | H3414L HNpm party=human
 #1319320 1 said | H0559 HVqw3ms
 #1319321 2 to | H0413 HR
 #1319322 3 Zedekiah | H6667H HNpm party=human
 #1319323 4 Thus | H3541 HD
 #1319324 5 says | H0559 HVqp3ms
 #1319325 6 Lord | H3068G HNpt party=divine
 #1319326 7 God | H0430G HNcmpc party=divine
 #1319327 8 hosts | H6635B HNcfpa
 #1319328 9 God | H0430G HNcmpc party=divine
 #1319329 10 Israel | H3478 HNpl
 #1319330 11 If | H0518A HTc
*#1319331 12 will | H3318P HVqaa
 #1319332 13 surrender | H3318P HVqi2ms
 #1319333 14 to | H0413 HR
 #1319334 15 officials | H8269 HNcmpc
 #1319335 16 king | H4428G HNcmsc
 #1319336 17 Babylon | H0894 HNpl
 #1319337 18 life | H5315H HNcfsc
 #1319338 19 spared | H2421 HVqq3fs
 #1319339 20 this | H2063 HTm unit "this" x2 head
 #1319340 20 [the] | H9009 HTd unit "this" x2 prefix
 #1319341 21 city | H5892B HNcfsa unit "city" x4 head
 #1319342 21 [the] | H9009 HTd unit "city" x4 prefix
 #1319343 21 and | H9002 HC unit "city" x4 prefix
 #1319344 21 your | H9021 HSp2ms unit "city" x4 suffix
 #1319345 22 not | H3808 HTn NEGATOR
 #1319346 23 burned | H8313 HVNi3fs
 #1319347 24 fire | H0784 HNcbsa unit "fire" x2 head
 #1319348 24 in/on/with | H9003 HRd unit "fire" x2 prefix
 #1319349 25 your | H9021 HSp2ms
 #1319350 26 house | H1004M HNcmsc unit "house" x3 content_part
 #1319351 26 and | H9002 HC unit "house" x3 prefix
 #1319352 26 house | H0859A HPp2ms unit "house" x3 content_part
 #1319353 27 live | H2421 HVqq2ms

## Gen 23:8 (Gen.23.8)
And he said to them, “If you are willing that I should bury my dead out of my sight, hear me and entreat for me Ephron the son of Zohar,
 #977753 0 said | H1696G HVpw3ms unit "said" x2 content_part
 #977754 0 said | H0559 HVqcc unit "said" x2 content_part
 #977755 1 are | H3426 HAcbsa unit "are" x5 content_part
 #977756 1 are | H0854 HRd unit "are" x5 content_part
 #977757 1 them | H9038 HSp3mp unit "are" x5 suffix
 #977758 1 to/for | H9005 HR unit "are" x5 prefix
 #977759 1 if | H0518A HTc unit "are" x5 content_part
*#977760 2 willing | H5315L HNcfsc unit "willing" x2 content_part
*#977761 2 willing | H0854 HR unit "willing" x2 content_part
 #977762 3 bury | H6912 HVqcc unit "bury" x3 head
 #977763 3 to/for | H9005 HR unit "bury" x3 prefix
 #977764 3 your | H9026 HSp2mp unit "bury" x3 suffix
 #977765 4 dead | H4191 HVqrmsc unit "dead" x2 content_part
 #977766 4 dead | H0853 HTo unit "dead" x2 content_part
 #977767 5 sight | H6440H HNcmpc unit "sight" x4 head
 #977768 5 to/for | H9005 HR unit "sight" x4 prefix
 #977769 5 from | H9006 HR unit "sight" x4 prefix
 #977770 5 my | H9020 HSp1bs unit "sight" x4 suffix
 #977771 6 hear | H8085G HVqv2mp unit "hear" x2 head
 #977772 6 my | H9020 HSp1bs unit "hear" x2 suffix
 #977773 7 entreat | H6293 HVqv2mp unit "entreat" x2 head
 #977774 7 me | H9030 HSp1bs unit "entreat" x2 suffix
 #977775 8 Ephron | H6085G HNpm party=human unit "Ephron" x4 head
 #977776 8 in/on/with | H9003 HR unit "Ephron" x4 prefix
 #977777 8 to/for | H9005 HRd unit "Ephron" x4 prefix
 #977778 8 me | H9030 HSp1bs unit "Ephron" x4 suffix
 #977779 9 son | H1121A HNcmsc
 #977780 10 Zohar | H6714G HNpm party=human

## 2Sa 9:7 (2Sam.9.7)
And David said to him, “Do not fear, for I will show you kindness for the sake of your father Jonathan, and I will restore to you all the land of Saul your father, and you shall eat at my table always.”
 #1137166 0 David | H1732 HNpm party=human unit "David" x3 head
 #1137167 0 to/for | H9005 HRd unit "David" x3 prefix
 #1137168 0 him | H9033 HSp3ms unit "David" x3 suffix
 #1137169 1 said | H0559 HVqw3ms
 #1137170 2 fear | H3372G HVqj2ms unit "fear" x2 content_part
 #1137171 2 not | H0408 HTn NEGATOR unit "fear" x2 content_part
*#1137172 3 will | H6213A HVqaa unit "will" x2 content_part
 #1137173 3 for | H3588A HTc unit "will" x2 content_part
 #1137174 4 show | H6213A HVqi1cs
 #1137175 5 kindness | H2617A HNcmsa unit "kindness" x3 content_part
 #1137176 5 kindness | H5973A HRd unit "kindness" x3 content_part
 #1137177 5 you | H9031 HSp2ms unit "kindness" x3 suffix
 #1137178 6 father | H0001G HNcmsc
 #1137179 7 Jonathan | H3083H HNpm party=human unit "Jonathan" x3 content_part
 #1137180 7 Jonathan | H5668 HNcmsc unit "Jonathan" x3 content_part
 #1137181 7 in/on/with | H9003 HR unit "Jonathan" x3 prefix
 #1137182 8 restore | H7725H HVhq1cs unit "restore" x2 head
 #1137183 8 your | H9021 HSp2ms unit "restore" x2 suffix
 #1137184 9 all | H3605 HNcmsc unit "all" x4 content_part
 #1137185 9 to/for | H9005 HRd unit "all" x4 prefix
 #1137186 9 you | H9031 HSp2ms unit "all" x4 suffix
 #1137187 9 all | H0853 HTo unit "all" x4 content_part
 #1137188 10 land | H7704G HNcmsc
 #1137189 11 Saul | H7586G HNpm party=human
 #1137190 12 father | H0001G HNcmsc
 #1137191 13 you | H9021 HSp2ms
 #1137192 14 eat | H0398 HVqi2ms unit "eat" x4 content_part
 #1137193 14 eat | H0859A HPp2ms unit "eat" x4 content_part
 #1137194 14 and | H9002 HC unit "eat" x4 prefix
 #1137195 14 eat | H3899G HNcmsa unit "eat" x4 content_part
 #1137196 15 table | H7979 HNcmsc unit "table" x2 content_part
 #1137197 15 table | H5921A HR unit "table" x2 content_part
 #1137198 16 always | H8548 HNcmsa unit "always" x2 head
 #1137199 16 my | H9020 HSp1bs unit "always" x2 suffix

## 2Cor 1:14 (2Cor.1.14)
just as you did partially understand us — that on the day of our Lord Jesus you will boast of us as we will boast of you.
 #1487388 0 just as | G2531 CONJ unit "just as" x2 content_part
 #1487389 0 just as | G2532 CONJ unit "just as" x2 content_part
 #1487390 1 partially | G3313 N-GSN
 #1487391 2 understand | G1921 V-2AAI-2P
 #1487392 3 us | G2248 P-1AP
 #1487393 4 that | G3754G CONJ
 #1487394 5 on | G1722 PREP
 #1487395 6 day | G2250 N-DSF
 #1487396 7 Lord | G2962G N-GSM-T party=divine
 #1487397 8 Jesus | G2424G N-GSM-P party=divine
 #1487398 9 you | G5216 P-2GP
 #1487399 10 boast | G2745 N-NSN
 #1487400 11 us | G2257 P-1GP
 #1487401 12 as | G2509 CONJ unit "as" x2 content_part
 #1487402 12 as | G2532 CONJ unit "as" x2 content_part
*#1487403 13 will | G1510 V-PAI-1P
 #1487404 14 you | G5210 P-2NP

## Mat 7:21 (Matt.7.21)
“ Not everyone who says to me, ‘ Lord, Lord,’ will enter the kingdom of heaven, but the one who does the will of my Father who is in heaven.
 #1406086 0 Not | G3756 PRT-N NEGATOR
 #1406087 1 everyone | G3956 A-NSM
 #1406088 2 says | G3004G V-PAP-NSM
 #1406089 3 me | G3427 P-1DS
 #1406090 4 Lord | G2962G N-VSM-T party=divine
 #1406091 5 Lord | G2962G N-VSM-T party=divine
 #1406092 6 enter | G1525 V-FDI-3S
 #1406093 7 the | G1519 PREP
 #1406094 8 kingdom | G0932 N-ASF
 #1406095 9 heaven | G3772 N-GPM
 #1406096 10 but | G0235 CONJ
 #1406097 11 does | G4160G V-PAP-NSM
*#1406098 12 will | G2307 N-ASN
 #1406099 13 my | G3450 P-1GS
 #1406100 14 Father | G3962 N-GSM-T
 #1406101 15 in | G1722 PREP
 #1406102 16 heaven | G3772 N-DPM

## Mat 8:2 (Matt.8.2)
And behold, a leper came to him and knelt before him, saying, “ Lord, if you will, you can make me clean.”
 #1406103 0 And | G2532 CONJ
 #1406104 1 behold | G2400 INJ
 #1406105 2 leper | G3015 A-NSM
 #1406106 3 came | G2064 V-2AAP-NSM
 #1406107 4 him | G0846 P-DSM
 #1406108 5 knelt | G4352 V-IAI-3S
 #1406109 6 saying | G3004G V-PAP-NSM
 #1406110 7 Lord | G2962G N-VSM-T party=divine
 #1406111 8 if | G1437 COND
*#1406112 9 will | G2309 V-PAS-2S
 #1406113 10 can | G1410 V-PNI-2S
 #1406114 11 me | G3165 P-1AS
 #1406115 12 clean | G2511 V-AAN

## Mat 8:3 (Matt.8.3)
And Jesus stretched out his hand and touched him, saying, “I will; be clean.” And immediately his leprosy was cleansed.
 #1406116 0 And | G2532 CONJ
 #1406117 1 Jesus | G2424G N-NSM-P party=divine
 #1406118 2 stretched out | G1614 V-AAP-NSM
 #1406119 3 hand | G5495 N-ASF
 #1406120 4 touched | G0681 V-ADI-3S
 #1406121 5 him | G0846 P-GSM
 #1406122 6 saying | G3004G V-PAP-NSM
*#1406123 7 will | G2309 V-PAI-1S
 #1406124 8 clean | G2511 V-APM-2S
 #1406125 9 And | G2532 CONJ
 #1406126 10 immediately | G2112 ADV
 #1406127 11 his | G0846 P-GSM
 #1406128 12 leprosy | G3014 N-NSF
 #1406129 13 cleansed | G2511 V-API-3S

## Mat 20:23 (Matt.20.23)
He said to them, “You will drink my cup, but to sit at my right hand and at my left is not mine to grant, but it is for those for whom it has been prepared by my Father.”
 #1408112 0 said | G3004G V-PAI-3S
 #1408113 1 them | G0846 P-DPM
*#1408114 2 will | G3303 PRT
 #1408115 3 drink | G4095 V-FDI-2P
 #1408116 4 my | G3450 P-1GS
 #1408117 5 cup | G4221 N-ASN
 #1408118 6 but | G1161 CONJ
 #1408119 7 sit | G2523 V-AAN
 #1408120 8 at | G1537 PREP
 #1408121 9 my | G3450 P-1GS
 #1408122 10 right hand | G1188 A-GPN
 #1408123 11 and | G2532 CONJ
 #1408124 12 at | G1537 PREP
 #1408125 13 my | G3450 P-1GS
 #1408126 14 left | G2176 A-GPN
 #1408127 15 is | G1510 V-PAI-3S
 #1408128 16 not | G3756 PRT-N NEGATOR
 #1408129 17 mine | G1699 S-1SNSN
 #1408130 18 grant | G1325 V-2AAN
 #1408131 19 but | G0235 CONJ
 #1408132 20 whom | G3739 R-DPM
 #1408133 21 prepared | G2090 V-RPI-3S
 #1408134 22 by | G5259G PREP
 #1408135 23 my | G3450 P-1GS
 #1408136 24 Father | G3962 N-GSM-T

## Mat 21:31 (Matt.21.31)
Which of the two did the will of his father?” They said, “The first.” Jesus said to them, “ Truly, I say to you, the tax collectors and the prostitutes go into the kingdom of God before you.
 #1408438 0 Which | G5101 I-NSM
 #1408439 1 of | G1537 PREP
 #1408440 2 two | G1417 A-NUI
 #1408441 3 did | G4160G V-AAI-3S
*#1408442 4 will | G2307 N-ASN
 #1408443 5 father | G3962 N-GSM
 #1408444 6 said | G3004G V-PAI-3P
 #1408445 7 first | G4413G A-NSM
 #1408446 8 Jesus | G2424G N-NSM-P party=divine
 #1408447 9 said | G3004G V-PAI-3S
 #1408448 10 them | G0846 P-DPM
 #1408449 11 Truly | G0281 INJ-HEB
 #1408450 12 say | G3004G V-PAI-1S
 #1408451 13 you | G5213 P-2DP
 #1408452 14 tax collectors | G5057 N-NPM
 #1408453 15 and | G2532 CONJ
 #1408454 16 prostitutes | G4204 N-NPF
 #1408455 17 into | G1519 PREP
 #1408456 18 kingdom | G0932 N-ASF
 #1408457 19 God | G2316 N-GSM-T party=divine
 #1408458 20 before | G4254 V-PAI-3P
 #1408459 21 you | G5209 P-2AP

## Mat 26:39 (Matt.26.39)
And going a little farther he fell on his face and prayed, saying, “ My Father, if it be possible, let this cup pass from me; nevertheless, not as I will, but as you will.”
 #1409220 0 And | G2532 CONJ
 #1409221 1 going | G4281 V-2AAP-NSM
 #1409222 2 little | G3398 A-ASN
 #1409223 3 fell | G4098 V-2AAI-3S
 #1409224 4 on | G1909 PREP
 #1409225 5 his | G0846 P-GSM
 #1409226 6 face | G4383 N-ASN
 #1409227 7 and | G2532 CONJ
 #1409228 8 prayed | G4336 V-PNP-NSM
 #1409229 9 saying | G3004G V-PAP-NSM
 #1409230 10 My | G3450 P-1GS
 #1409231 11 Father | G3962 N-VSM-T
 #1409232 12 if | G1487G COND
 #1409233 13 be | G1510 V-PAI-3S
 #1409234 14 possible | G1415 A-NSN
 #1409235 15 this | G3778 P-GSM
 #1409236 16 cup | G4221 N-NSN
 #1409237 17 pass | G3928 V-2AAM-3S
 #1409238 18 from | G0575 PREP
 #1409239 19 me | G1700 S-1SGSN
 #1409240 20 nevertheless | G4133 CONJ
 #1409241 21 not | G3756 PRT-N NEGATOR
 #1409242 22 as | G5613 PRT
 #1409243 23 I | G1473
*#1409244 24 will | G2309 V-PAI-1S
 #1409245 25 but | G0235 CONJ
 #1409246 26 as | G5613 PRT
 #1409247 27 you | G4771 P-2NS

## Mat 26:42 (Matt.26.42)
Again, for the second time, he went away and prayed, “ My Father, if this cannot pass unless I drink it, your will be done.”
 #1409267 0 Again | G3825 ADV
 #1409268 1 for | G1537 PREP
 #1409269 2 second time | G1208 A-GSN
 #1409270 3 went away | G0565 V-2AAP-NSM
 #1409271 4 prayed | G4336 V-ADI-3S unit "prayed" x2 content_part
 #1409272 4 prayed | G3004G V-PAP-NSM unit "prayed" x2 content_part
 #1409273 5 My | G3450 P-1GS
 #1409274 6 Father | G3962 N-VSM-T
 #1409275 7 if | G1487G COND
 #1409276 8 this | G3778 D-NSN
 #1409277 9 cannot | G1410 V-PNI-3S unit "cannot" x2 content_part
 #1409278 9 cannot | G3756 PRT-N NEGATOR unit "cannot" x2 content_part
 #1409279 10 pass | G3928 V-2AAN
 #1409280 11 unless | G3362 COND
 #1409281 12 drink | G4095 V-2AAS-1S
 #1409282 13 it | G0846 P-ASN
 #1409283 14 your | G4675 P-2GS
*#1409284 15 will | G2307 N-NSN
 #1409285 16 done | G1096 V-AOM-3S

## Mar 1:40 (Mark.1.40)
And a leper came to him, imploring him, and kneeling said to him, “ If you will, you can make me clean.”
 #1420726 0 And | G2532 CONJ
 #1420727 1 leper | G3015 A-NSM
 #1420728 2 came | G2064 V-PNI-3S
 #1420729 3 to | G4314 PREP
 #1420730 4 him | G0846 P-ASM
 #1420731 5 imploring | G3870 V-PAP-NSM
 #1420732 6 him | G0846 P-ASM
 #1420733 7 and | G2532 CONJ
 #1420734 8 kneeling | G1120 V-PAP-NSM
 #1420735 9 said | G3004G V-PAP-NSM
 #1420736 10 him | G0846 P-DSM
 #1420737 11 If | G1437 COND
*#1420738 12 will | G2309 V-PAS-2S
 #1420739 13 can | G1410 V-PNI-2S
 #1420740 14 me | G3165 P-1AS
 #1420741 15 clean | G2511 V-AAN

## Mar 1:41 (Mark.1.41)
Moved with pity, he stretched out his hand and touched him and said to him, “I will; be clean.”
 #1420742 0 pity | G4697 V-AOP-NSM
 #1420743 1 stretched out | G1614 V-AAP-NSM
 #1420744 2 hand | G5495 N-ASF
 #1420745 3 touched | G0681 V-ADI-3S
 #1420746 4 and | G2532 CONJ
 #1420747 5 said | G3004G V-PAI-3S
 #1420748 6 him | G0846
*#1420749 7 will | G2309 V-PAI-1S
 #1420750 8 clean | G2511 V-APM-2S

## Mar 14:36 (Mark.14.36)
And he said, “ Abba, Father, all things are possible for you. Remove this cup from me. Yet not what I will, but what you will.”
 #1422817 0 And | G2532 CONJ
 #1422818 1 said | G3004G V-IAI-3S
 #1422819 2 Abba | G0005 N-VSM-T
 #1422820 3 Father | G3962 N-VSM-T
 #1422821 4 things | G3956 A-NPN
 #1422822 5 possible | G1415 A-NPN
 #1422823 6 you | G4671 P-2DS
 #1422824 7 Remove | G3911 V-2AAM-2S
 #1422825 8 this | G3778 D-ASN
 #1422826 9 cup | G4221 N-ASN
 #1422827 10 from | G0575 PREP
 #1422828 11 me | G1700 S-1SGSN
 #1422829 12 Yet | G0235 CONJ
 #1422830 13 not | G3756 PRT-N NEGATOR
 #1422831 14 what | G5101 I-ASN
 #1422832 15 I | G1473
*#1422833 16 will | G2309 V-PAI-1S
 #1422834 17 but | G0235 CONJ
 #1422835 18 what | G5101 I-ASN
 #1422836 19 you | G4771

## Luk 18:8 (Luke.18.8)
I tell you, he will give justice to them speedily. Nevertheless, when the Son of Man comes, will he find faith on earth? ”
 #1432424 0 tell | G3004G V-PAI-1S
 #1432425 1 you | G5213 P-2DP
*#1432426 2 will | G4160G V-FAI-3S
 #1432427 3 give justice | G1557 N-ASF
 #1432428 4 them | G0846 P-GPM
 #1432429 5 speedily | G1722 PREP unit "speedily" x2 content_part
 #1432430 5 speedily | G5034 N-DSN unit "speedily" x2 content_part
 #1432431 6 Nevertheless | G4133 CONJ
 #1432432 7 Son | G5207 N-NSM-T
 #1432433 8 Man | G0444 N-GSM-T party=human
 #1432434 9 comes | G2064 V-2AAP-NSM
 #1432435 10 find | G2147 V-FAI-3S
 #1432436 11 faith | G4102G N-ASF
 #1432437 12 on | G1909 PREP
 #1432438 13 earth | G1093G N-GSF
 #1432439 14 ? | G0687 PRT-N

## Luk 22:42 (Luke.22.42)
saying, “ Father, if you are willing, remove this cup from me. Nevertheless, not my will, but yours, be done.”
 #1433061 0 saying | G3004G V-PAP-NSM
 #1433062 1 Father | G3962 N-VSM-T
 #1433063 2 if | G1487G COND
*#1433064 3 willing | G1014 V-PNI-2S
 #1433065 4 remove | G3911 V-2AAM-2S
 #1433066 5 this | G3778 D-ASN
 #1433067 6 cup | G4221 N-ASN
 #1433068 7 from | G0575 PREP
 #1433069 8 me | G1700 S-1SGSN
 #1433070 9 Nevertheless | G4133 CONJ
 #1433071 10 not | G3361 PRT-N NEGATOR
 #1433072 11 my | G3450 P-1GS
*#1433073 12 will | G2307 N-NSN
 #1433074 13 but | G0235 CONJ
 #1433075 14 yours | G4674 S-2SNSN
 #1433076 15 done | G1096 V-PNM-3S

## Joh 4:34 (John.4.34)
Jesus said to them, “ My food is to do the will of him who sent me and to accomplish his work.
 #1447149 0 Jesus | G2424G N-NSM-P party=divine
 #1447150 1 said | G3004G V-PAI-3S
 #1447151 2 them | G0846 P-DPM
 #1447152 3 My | G1699 S-1SNSN
 #1447153 4 food | G1033 N-NSN
 #1447154 5 is | G1510 V-PAI-3S
 #1447155 6 to | G2443 CONJ
 #1447156 7 do | G4160G V-AAS-1S
*#1447157 8 will | G2307 N-ASN
 #1447158 9 sent | G3992 V-AAP-GSM
 #1447159 10 me | G3165 P-1AS
 #1447160 11 and | G2532 CONJ
 #1447161 12 accomplish | G5048 V-AAS-1S
 #1447162 13 his | G0846 P-GSM
 #1447163 14 work | G2041 N-ASN

## Joh 8:22 (John.8.22)
So the Jews said, “ Will he kill himself, since he says, ‘ Where I am going, you cannot come ’?”
 #1447793 0 So | G3767 CONJ
 #1447794 1 Jews | G2453 N-NPM-PG
 #1447795 2 said | G3004G V-IAI-3P
*#1447796 3 Will | G3385 PRT-N
 #1447797 4 kill | G0615 V-FAI-3S
 #1447798 5 himself | G1438 F-3ASM
 #1447799 6 since | G3754H CONJ
 #1447800 7 says | G3004G V-PAI-3S
 #1447801 8 Where | G3699 CONJ
 #1447802 9 I | G1473 P-1NS
 #1447803 10 going | G5217 V-PAI-1S
 #1447804 11 you | G5210 P-2NP
 #1447805 12 cannot | G3756 PRT-N NEGATOR unit "cannot" x2 content_part
 #1447806 12 cannot | G1410 V-PNI-2P unit "cannot" x2 content_part
 #1447807 13 come | G2064 V-2AAN

## Joh 14:22 (John.14.22)
Judas ( not Iscariot ) said to him, “ Lord, how is it that you will manifest yourself to us, and not to the world?”
 #1448953 0 Judas | G2455G N-NSM-P party=human
 #1448954 1 not | G3756 PRT-N NEGATOR
 #1448955 2 Iscariot | G2469 N-NSM-P
 #1448956 3 said | G3004G V-PAI-3S
 #1448957 4 him | G0846 P-DSM
 #1448958 5 Lord | G2962G N-VSM-T party=divine
 #1448959 6 how | G5101 I-NSN
 #1448960 7 it | G1096 V-2RAI-3S
 #1448961 8 that | G3754G CONJ
*#1448962 9 will | G3195 V-PAI-2S
 #1448963 10 manifest | G1718 V-PAN
 #1448964 11 yourself | G4572 F-2ASM
 #1448965 12 us | G2254 P-1DP
 #1448966 13 and | G2532 CONJ
 #1448967 14 not | G3780 PRT-N NEGATOR
 #1448968 15 world | G2889 N-DSM

EXISTING OBSERVATIONS (nature evidence or unmarked) on this part's occurrences:
#13870 [prior-capture/statement/evidence, this run] Deu 29:20 (A God angry with his people as a whole): not willing to forgive; anger and jealousy smoke.
    nodes here: #1066940 #1066941 #1066946 #1066948 #1066950 #1066950 #1066950 #1066950
#13871 [prior-capture/statement/evidence, this run] Eze 20:8 (2F God's wrath held back, not stirred, not poured): not willing to listen; wrath said, and held back.
    nodes here: #1348483 #1348484 #1348504
#14522 [prior-capture/statement/UNMARKED, older] Where it comes from. This is where the texts give most. The roots named in the context of these verses: Forgetting. "take care lest you forget the Lord" (Deu 6:12); "You were unmindful of the Rock that bore you, and you forgot the God who gave you birth" (Deu 32:18); Fullness. "Jeshurun grew fat, and kicked; you grew fat, stout, and sleek; then he forsook God who made him" (Deu 32:15); "when … they have eaten and are full and grown fat, they will turn to other gods" (Deu 31:20). Plenty comes before the turn; A deceived or turning heart. "Take care lest your heart be deceived, and you turn aside" (Deu 11:16); "a man or woman … whose heart is turning away today" (Deu 29:18); Solomon's "heart had turned away" (1Ki 11:9), because "his wives turned away his heart" (1Ki 11:4); False security in the heart. The man who "blesses himself in his heart, saying, 'I shall be safe, though I walk in the stubbornness of my heart'" (Deu 29:19). Here the anger is said to refuse forgiveness to one man, singled out: "The Lord will not be willing to forgive him … the anger of the Lord and his jealousy will smoke against that man" (29:20); Intermarriage. "they would turn away your sons from following me" (Deu 7:4); Distress. "In the time of his distress he became yet more faithless to the Lord — this same King Ahaz. For he sacrificed to the gods of Damascus that had defeated him" (2Ch 28:22–23). Distress drives Ahaz further from God, not back. Contrast §16, where distress leads to crying out; Stubbornness, and not believing. "they would not listen, but were stubborn, as their fathers had been, who did not believe in the Lord their God" (2Ki 17:14); "I know how rebellious and stubborn you are" (Deu 31:27).
    nodes here: #1066940 #1066941 #1066946 #1066948 #1066950 #1066950 #1066950 #1066950; 30 elsewhere
#16039 [prior-capture/statement/UNMARKED, older] 0. Data notes (short): No pre-filter applies. There is no M42, M61 or M72 in this batch.; Death — v3 note (replaces the v1 note). In v1 and v2 the death words were filed outside the M-codes ("die" in T3, "death" in T10), so §1–§13 read the life side only. After #1880 both also carry M25. The death side is read in §16, and the earlier sections carry Revisit (delta) notes where it bears on them.; Tags that would mislead in the delta: "the heart of the seas" (Eze 28:8) = midst; the "flesh" of an ox (Exo 21:28) and the "meat" pots (Exo 16:3).; Not misleading, but lexically marked (kept, read in §16): *nephesh* = dead body (Lev 21:11; Num 6:6; 19:11, 13, 18); *nephesh* = "willing" (Gen 23:8); the sea's "living things" (Rev 8:9; 16:3); "heart" as the ESV surface for *nephesh* (Pro 19:18; 1Sa 2:33).; Tags that would mislead a reading (noted, and not read as the cluster's sense): "alive / living" (M25); = "raw" flesh (Lev 13:10–24; 1Sa 2:15); = "fresh [living] water" (Lev 15:13); = "wild beasts" (Psa 79:2; Hos 13:8; Eze 39:17; Lev 5:2); Generic verbs in M23: "multiply" (H7235), "be able / can" (H3201); "meet / toward / against" (H7122) in M37: ordinary encounter, not foreknowledge; M71 surfaces used in other senses: "greatness" = arrogance of heart (Isa 9:9; 10:12); "descendants" (1Sa 2:33); "proceeds" (Act 5:3); "color" (Dan 7:28); "bring / lead" (G5342, M70): Mar 9:17, 20; Act 5:16; "heart" = "midst": "the heart of the seas" (Eze 27:27); "in the heart of the oak" (2Sa 18:14)
    nodes here: #977760 #977765; 38 elsewhere
#16790 [prior-capture/statement/UNMARKED, older] The slave serves from the heart: "Bondservants, obey your earthly [*according to the flesh*] masters … with a sincere heart, as you would Christ" (Eph 6:5); "not by the way of eye-service … but as bondservants of Christ, doing the will of God from the heart [*soul*]" (Eph 6:6); "not by way of eye-service … but with sincerity of heart" (Col 3:22)
    nodes here: #1492523 #1492526 #1492529 #1492523; 14 elsewhere
#17862 [prior-capture/statement/evidence, this run] The absolute will with a set end. *"And the king shall do as he wills. He shall exalt himself and magnify himself above every god … He shall prosper till the indignation is accomplished; for what is decreed shall be done"* (Dan 11:36). Compare Nebuchadnezzar, already in 10.7: *"Whom he would, he killed"*, until his heart was lifted up and he was brought down (Dan 5:19–20). In Daniel 11 the absolute will runs until a time already set.
    nodes here: #1375789 #1375793 #1375795 #1375796 #1375806 #1375808 #1375811 #1375789 #1375789 #1375789 #1375789 #1375789; 5 elsewhere
#20127 [prior-capture/statement/evidence, this run] And at Gethsemane: *"Father, if you are willing, remove this cup from me. Nevertheless, not my will, but yours, be done"* (Luk 22:42). This is the one verse in the set where two wills are named side by side and one is given up to the other.
    nodes here: #1433064 #1433073
#20199 [prior-capture/statement/evidence, this run] Against the self-blessing stubborn heart: of the one who *"blesses himself in his heart, saying, 'I shall be safe, though I walk in the stubbornness of my heart'"* (Deu 29:19), *"The Lord will not be willing to forgive him"* (29:20).
    nodes here: #1066940 #1066941; 5 elsewhere
#20204 [prior-capture/statement/evidence, this run] Gethsemane (A and B): *"Father, if you are willing, remove this cup from me. Nevertheless, not my will, but yours, be done." And there appeared to him an angel from heaven, strengthening him. And being in agony he prayed more earnestly* (Luk 22:42–44). Before it: *"Pray that you may not enter into temptation"* (22:40).
    nodes here: #1433064 #1433073; 3 elsewhere
#23750 [layer-2/pairing/evidence, this run] In 2Cor 1:14 will (desire) stands three words after boast as the future of the verb to be, you will be our boast: a word of the desire collection that here gives only tense, a pairing of form.
    nodes here: #1487399 #1487403; traces #23684
#26214 [layer-1/group/evidence, this run] The will of God as the ground of Paul's apostleship: in the opening of 1Co 1:1, 2Co 1:1, Eph 1:1, Col 1:1 and 2Ti 1:1 the commission is said to come by God's will, and the will here is a noun that names the source of the calling, not an act of the writer.
    nodes here: #1480422 #1486324 #1491981 #1495303 #1499995
#26215 [layer-1/group/evidence, this run] A will that is done, stood in or lived by: bondservants do the will of God (Eph 6:6), Epaphras prays that the Colossians stand in it (Col 4:12), it is what thanks is given in (1Th 5:18), God equips for it (Heb 13:21), the one who does it enters (Mat 7:21), the son who did it (Mat 21:31), the food of the Son (Joh 4:34); in 2Ti 2:26 the will done is the devil's, so the noun names whoever holds the captives, not only God.
    nodes here: #1492526 #1495647 #1496822 #1502121 #1406098 #1408442 #1447157 #1500214
#26216 [layer-1/group/evidence, this run] A will as the source or measure that settles an outcome: adoption follows the purpose of God's will (Eph 1:5), sanctification comes by that will (Heb 10:10), asking is heard when it is by his will (1Jo 5:14), and prophecy was not produced by the will of man (2Pe 1:21), where the will of man is the source set against the Spirit.
    nodes here: #1492033 #1502084 #1510336 #1509287 #1503641 #1492987
#26217 [layer-1/group/evidence, this run] Gethsemane: the will of the one who prays is set beside the Father's, as a verb of willing and as the noun, in Mat 26:39, Mar 14:36 and Luk 22:42, with if you are willing in Luk 22:42 and the prayer your will be done in Mat 26:42; both wills are named in one verse and the speaker yields.
    nodes here: #1409244 #1422833 #1433064 #1433073 #1409284
#26218 [layer-1/group/evidence, this run] Willing as consent to a request: the leper asks in Mat 8:2 and Mar 1:40 if Jesus will, and Jesus answers with the same word as his own consent in Mat 8:3 and Mar 1:41; the verb is the answer to the request and the act follows at once.
    nodes here: #1406112 #1406123 #1420738 #1420749 #1434890 #1439672
#26220 [layer-1/group/evidence, this run] The Hebrew willing as consent that is refused or withheld: Israel will not listen (Eze 20:8), the Lord declines to forgive (Deu 29:20) and declines to destroy Judah (2Ki 8:19), the Syrians decline to help the Ammonites (1Ch 19:19), the ox will not serve (Job 39:9), the woman might decline to follow (Gen 24:5), Jehoshaphat declines the offer (1Ki 22:49); the verb of willing sits in a negation or a question that expects a refusal.
    nodes here: #1348483 #1066940 #1188224 #1236978 #980801 #1155996 #1173361 #1030583 #1030584 #1073976 #1204629 #1364631 #1364638 #1000362 #1000363 #1149406
#26221 [layer-1/group/evidence, this run] Willing as a condition put to another: Abraham asks if the Hittites are willing that he bury his dead (Gen 23:8) and Paul says the Jews know him if they are willing to testify (Act 26:5); the consent of another party is asked for, not refused.
    nodes here: #977760 #977761 #1461869 #1116288 #1311923
#26222 [layer-1/group/evidence, this run] The will of a person that sets his own course: the king does as he wills (Dan 11:36), Balaam cannot go beyond the word of the Lord of his own will (Num 24:13), and the will of the pilot directs the ship (Jas 3:4); the will is the source of the person's own choosing and direction.
    nodes here: #1375793 #1048145 #1506422 #1434760 #1477452 #1477456 #1380047 #1483396 #1506885 #1380709 #1380715 #1380717 #1280564 #1454840 #1341001
#26223 [layer-1/group/evidence, this run] The will of enemies as what a person may be given up to: the psalmist prays not to be given up to the will of his adversaries (Psa 27:12), and the one the Lord protects is not given up to the will of his enemies (Psa 41:2); the will here is the wish of hostile persons over him.
    nodes here: #1249110 #1250046 #1439283
#26224 [layer-1/group/evidence, this run] The future will of the speaker's own declared act: the people state what they will do (Jer 44:17), David (2Sa 9:7), the Lord (Eze 30:12, Isa 62:8), the king (2Ki 7:12) and the horseman of Egypt (Jer 46:8) say what they will do; the surface will is the sign of a resolve or promise, not a verb of willing.
    nodes here: #1318596 #1318597 #1137172 #1353224 #1173256 #1324345 #1297339 #1030588 #1465387 #1483746 #1504898 #1002007 #1245376 #1519254
#26225 [layer-1/group/evidence, this run] The future will of what is said to happen to or through another: the prophet shown greater abominations (Eze 8:13, Eze 8:15), what God will do to Job (Job 9:31), the guilty not cleared (Num 14:18), what will happen to the disciples (Mat 10:22, Mat 20:23, Luk 21:17), the boast in 2Co 1:14, creation set free (Rom 8:21), the manifestation in Joh 14:22 and justice given (Luk 18:8); the surface will marks the tense of the verb, not willing.
    nodes here: #1348841 #1348858 #1234907 #1044587 #1487403 #1410020 #1408114 #1433914 #1476330 #1448962 #1432426 #1410416 #1424557 #1434881 #1435924 #1482912 #1509412 #989952 #1011214 #1466446 #1159718 #1142420 #1142422 #1508282 #1503506 #1425478 #1080392 #1131347 #1413540 #1413549 #1439219 #1454556 #1266507 #1368393 #1440162 #1506974 #1019950 #1019952 #1456165 #1517462 #1479712 #1489409 #1416319 #1244738 #1244741 #1443655 #1506017 #1458734 #1429134 #1384168
#26226 [layer-1/group/evidence, this run] Will as the opening of a question about what someone will do: will he be angry (Jer 3:5), will the Christ do more signs (Joh 7:31), will he kill himself (Joh 8:22) and will he make pleas (Job 41:3); the surface will is the question's future form, with the particle of the question on the Hebrew and Greek codes.
    nodes here: #1316978 #1446336 #1447796 #1236715 #1436273 #1238677 #1488805 #1479169
#26227 [layer-1/group/evidence, this run] If you will before a future act of the one addressed: Jeremiah tells Zedekiah what follows if he will surrender (Jer 38:17), and Gideon asks if God will save Israel (Judg 6:36); the conditional rests on the hearer's act, so it sits near willing but the surface is a future form.
    nodes here: #1319331 #1101944 #1105656 #991437
#26229 [layer-1/enrichment/evidence, this run] G2307, head will/desire, is the noun and bears the sense; each greeting uses the same code in the genitive, so the code links the sense to its usage in the opening of the letters.
    nodes here: #1480422 #1486324 #1491981 #1495303 #1499995; traces #26214
#26230 [layer-1/enrichment/evidence, this run] G2307, head will/desire, bears the sense in each verse; the head names willing in general, and whose will it is (God, the Father, the devil in 2Ti 2:26) comes from the verse, not the code.
    nodes here: #1492526 #1495647 #1496822 #1502121 #1406098 #1408442 #1447157 #1500214; traces #26215
#26231 [layer-1/enrichment/evidence, this run] G2307, head will/desire, bears the noun in Eph 1:5, Heb 10:10, 1Jo 5:14 and 2Pe 1:21; the head gives the will and the verses give it as source or measure.
    nodes here: #1492033 #1502084 #1510336 #1509287 #1503641 #1492987; traces #26216
#26232 [layer-1/enrichment/evidence, this run] G2309, head to will/desire, carries the verb of Mat 26:39 and Mar 14:36, G2307, head will/desire, the noun of Luk 22:42 and Mat 26:42, and G1014, head to plan, the if you are willing of Luk 22:42; the two codes of one prayer differ in part of speech, and the plan head is weaker than the will heads for a prayer of yielding.
    nodes here: #1409244 #1422833 #1433064 #1433073 #1409284; traces #26217
#26233 [layer-1/enrichment/evidence, this run] G2309, head to will/desire, bears the sense in both the request and the answer; the same code on both sides links the leper's question to Jesus's reply.
    nodes here: #1406112 #1406123 #1420738 #1420749 #1434890 #1439672; traces #26218
#26235 [layer-1/enrichment/evidence, this run] H0014, head be willing, bears the sense in each verse; the head is positive while the verses place it in a negation or a question, so the refusal comes from the clause and not from the code.
    nodes here: #1348483 #1066940 #1188224 #1236978 #980801 #1155996 #1173361 #1030583 #1030584 #1073976 #1204629 #1364631 #1364638 #1000362 #1000363 #1149406; traces #26220
#26236 [layer-1/enrichment/evidence, this run] In Gen 23:8 the unit is H5315L, head soul: appetite, with H0854, head with, so willing is the soul with the hearers and the head only partly bears the sense; in Act 26:5 G2309, head to will/desire, bears the sense.
    nodes here: #977760 #977761 #1461869 #1116288 #1311923; traces #26221
#26237 [layer-1/enrichment/evidence, this run] H7522, head acceptance, bears wills in Dan 11:36, Dan 11:3 and Dan 11:16, H3820A, head heart, gives of my own will in Num 24:13 where the will is the heart, G1014, head to plan, gives the will of the pilot in Jas 3:4 and the wills of 1Co 12:11 and Jas 1:18, H2654A, head to delight in, gives wherever he will in Pro 21:1, H6213A, head to make: do, gives work his will in Dan 11:28, and G2309, head to will/desire, bears the verb in Luk 4:6 and Rom 9:18; the codes differ by language and part of speech and share the sense of self-directed choice.
    nodes here: #1375793 #1048145 #1506422 #1434760 #1477452 #1477456 #1380047 #1483396 #1506885 #1380709 #1380715 #1380717 #1280564 #1454840 #1341001; traces #26222
#26238 [layer-1/enrichment/evidence, this run] H5315L, head soul: appetite, bears the will of the enemy in both psalms; the head names the appetite of the soul, so the will is the desire of the enemy as a seat of appetite and not a decision.
    nodes here: #1249110 #1250046 #1439283; traces #26223
#26239 [layer-1/enrichment/evidence, this run] The codes here, such as H6213A (to make: do), H5414I (to give: make), H5927G (to ascend: rise), H3254G (to add: again) and G3333 (to summon), are the verb of the act, so the will is the sign of the future on the verb and the head does not bear willing; the lexicon gives these a different sense.
    nodes here: #1318596 #1318597 #1137172 #1353224 #1173256 #1324345 #1297339 #1030588 #1465387 #1483746 #1504898 #1002007 #1245376 #1519254; traces #26224
#26240 [layer-1/enrichment/evidence, this run] The heads, including to be (G1510, H1961, G1096), to ensue (G3195), then (H0227A), once/when (G4218), visit/inspect (H6485I), drive out (H1644G), which (G3739), to bless (H1288), to ask (H7592), it/s/he (G0846), behold (H2009), after (H0310A), like (H3644G), to have/be (G2192) and not (H3808), are not will heads; the surface will is the sign of the future on the verb and the senses of the codes are those of their own words, so the lexicon does not bear a sense of willing here.
    nodes here: #1348841 #1348858 #1234907 #1044587 #1487403 #1410020 #1408114 #1433914 #1476330 #1448962 #1432426 #1410416 #1424557 #1434881 #1435924 #1482912 #1509412 #989952 #1011214 #1466446 #1159718 #1142420 #1142422 #1508282 #1503506 #1425478 #1080392 #1131347 #1413540 #1413549 #1439219 #1454556 #1266507 #1368393 #1440162 #1506974 #1019950 #1019952 #1456165 #1517462 #1479712 #1489409 #1416319 #1244738 #1244741 #1443655 #1506017 #1458734 #1429134 #1384168; traces #26225
#26241 [layer-1/enrichment/evidence, this run] H0518I, head if: surely yes, and G3385, head surely not, are the particles of the question; the heads name a particle, and the will in the surface is the future of the question's verb, not a verb of willing.
    nodes here: #1316978 #1446336 #1447796 #1236715 #1436273 #1238677 #1488805 #1479169; traces #26226
#26242 [layer-1/enrichment/evidence, this run] H3318P, head surrender/failed(heart), bears the surrender of Jer 38:17, and H3426, head there, is the particle of if in Judg 6:36; the will in the surface is the sign of the future, so neither head bears willing.
    nodes here: #1319331 #1101944 #1105656 #991437; traces #26227
