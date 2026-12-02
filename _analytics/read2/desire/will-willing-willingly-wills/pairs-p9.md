# read2 packet: desire / will; willing; willingly; wills -- step 2.1 (what stands with the subgroup's words in each verse, read from the stored structure) -- part 9 of 9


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

AUTOMATIC SPLIT: the subgroup is over its caps (232 occurrences, 69 codes), so it is read in parts: one part holds whole meanings (the occurrences of a lettered code stay together) and a meaning too large for a part is cut in batches of verses. This part holds 8 of the 232 occurrences, on the codes G1587, G2192, G2532, G3195, H1934, H5927H, H7725G; other occurrences in these verses are not yours to read in this part.
SUBGROUP 'will; willing; willingly; wills' -- definition so far: Choosing or consenting: the will, being ready, acting by consent, and willing as a verb. [judged from the meaning of the surfaces in context, packet 65, run RUN-20261130_101032_186-COLLECTIONBUILD]
surfaces: will; willing; willing to; willingly; wills
8 occurrences in 8 verses

CODES (lettered code | surfaces here | gloss (a label) | sense head):
- G1587 | will | to fail | to fail
- G2192 | will | to have/be | to have/be
- G2532 | will | and | and
- G3195 | will | to ensue | to ensue
- H1934 | will | to be | to be
- H5927H | will | to ascend: establish | establish/raise/bring
- H7725G | will | to return: return | return

PAIRINGS (WordNet, subgroup surface with a partner surface of this collection; partner stands in these verses of the part):
- willing ~ inclined (similar, weight 1); in: none of this part

VERSES (* = occurrence of the subgroup; each word #id, position, surface | code morph):
## Luk 17:24 (Luke.17.24)
For as the lightning flashes and lights up the sky from one side to the other, so will the Son of Man be in his day.
 #1443644 0 For | G1063 CONJ
 #1443645 1 as | G5618 CONJ
 #1443646 2 lightning | G0796 N-NSF
 #1443647 3 flashes | G2989 V-PAI-3S
 #1443648 4 lights up | G0797 V-PAP-NSF
 #1443649 5 sky | G3772 N-ASM
 #1443650 6 from | G1537 PREP
 #1443651 7 one side | G5259H PREP
 #1443652 8 to | G1519 PREP
 #1443653 9 other | G5259H PREP
 #1443654 10 so | G3779 ADV
*#1443655 11 will | G2532 CONJ
 #1443656 12 Son | G5207 N-NSM-T
 #1443657 13 Man | G0444 N-GSM-T party=human
 #1443658 14 be | G1510 V-FDI-3S
 #1443659 15 in | G1722 PREP
 #1443660 16 his | G0846 P-GSM
 #1443661 17 day | G2250 N-DSF

## Gen 46:4 (Gen.46.4)
I myself will go down with you to Egypt, and I will also bring you up again, and Joseph’s hand shall close your eyes.”
 #1002001 0 I | H0595 HPp1bs
 #1002002 1 go down | H3381 HVqi1cs
 #1002003 2 Egypt | H4714G HNpl unit "Egypt" x3 content_part
 #1002004 2 with | H5973A HR unit "Egypt" x3 content_part
 #1002005 2 you | H9031 HSp2ms unit "Egypt" x3 suffix
 #1002006 3 I | H0595 HPp1bs
*#1002007 4 will | H5927H HVhi1cs unit "will" x3 head
 #1002008 4 [to] | H9011 HSd unit "will" x3 suffix
 #1002009 4 and | H9002 HC unit "will" x3 prefix
 #1002010 5 also | H1571 HD unit "also" x2 head
 #1002011 5 you | H9031 HSp2ms unit "also" x2 suffix
 #1002012 6 up | H5927H HVqaa
 #1002013 7 Joseph’s | H3130G HNpm party=human unit "Joseph’s" x2 head
 #1002014 7 and | H9002 HC unit "Joseph’s" x2 prefix
 #1002015 8 hand | H3027H HNcbsc
 #1002016 9 close | H7896H HVqi3ms
 #1002017 10 your | H9021 HSp2ms
 #1002018 11 eyes | H5869A HNcfdc unit "eyes" x3 content_part
 #1002019 11 his | H9023 HSp3ms unit "eyes" x3 suffix
 #1002020 11 eyes | H5921A HR unit "eyes" x3 content_part

## Job 35:4 (Job.35.4)
I will answer you and your friends with you.
 #1245375 0 I | H0589 HPp1bs
*#1245376 1 will | H7725G HVhi1cs
 #1245377 2 answer | H4405 HNcmpa unit "answer" x2 head
 #1245378 2 you | H9031 HSp2ms unit "answer" x2 suffix
 #1245379 3 friends | H7453 HNcmpc party=human unit "friends" x3 content_part
 #1245380 3 friends | H0853 HTo unit "friends" x3 content_part
 #1245381 3 and | H9002 HC unit "friends" x3 prefix
 #1245382 4 with | H5973A HR unit "with" x2 head
 #1245383 4 your | H9021 HSp2ms unit "with" x2 suffix
 #1245384 5 you | H9032 HSp2ms

## Rev 3:16 (Rev.3.16)
So, because you are lukewarm, and neither hot nor cold, I will spit you out of my mouth.
 #1519245 0 So | G3779 ADV
 #1519246 1 because | G3754H CONJ
 #1519247 2 are | G1510 V-PAI-2S
 #1519248 3 lukewarm | G5513 A-NSM
 #1519249 4 and | G2532 CONJ
 #1519250 5 neither | G3777 CONJ-N NEGATOR
 #1519251 6 hot | G2200 A-NSM
 #1519252 7 nor | G3777 CONJ-N NEGATOR
 #1519253 8 cold | G5593 A-NSM
*#1519254 9 will | G3195 V-PAI-1S
 #1519255 10 spit | G1692 V-AAN
 #1519256 11 you | G4571 P-2AS
 #1519257 12 of | G1537 PREP
 #1519258 13 my | G3450 P-1GS
 #1519259 14 mouth | G4750 N-GSN

## Heb 1:12 (Heb.1.12)
like a robe you will roll them up, like a garment they will be changed. But you are the same, and your years will have no end.”
 #1506003 0 like | G2532 CONJ
 #1506004 1 robe | G4018 N-ASN
 #1506005 2 them | G0846 P-APM
 #1506006 3 up | G1667 V-FAI-2S
 #1506007 4 like | G5616 PREP
 #1506008 5 garment | G2440 N-ASN
 #1506009 6 changed | G0236 V-2FPI-3P
 #1506010 7 But | G1161 CONJ
 #1506011 8 you | G4771
 #1506012 9 are | G1510 V-PAI-2S
 #1506013 10 same | G0846 P-NSM
 #1506014 11 and | G2532 CONJ
 #1506015 12 your | G4675 P-2GS
 #1506016 13 years | G2094 N-NPN
*#1506017 14 will | G1587 V-FAI-3P
 #1506018 15 no | G3756 PRT-N NEGATOR
 #1506019 16 end | G1587 V-FAI-3P

## Joh 12:26 (John.12.26)
If anyone serves me, he must follow me; and where I am, there will my servant be also. If anyone serves me, the Father will honor him.
 #1458723 0 If | G1437 COND
 #1458724 1 anyone | G5100 X-NSM
 #1458725 2 serves | G1247 V-PAS-3S
 #1458726 3 me | G1698 P-1DS
 #1458727 4 follow | G0190 V-PAM-3S
 #1458728 5 me | G1698 P-1DS
 #1458729 6 and | G2532 CONJ
 #1458730 7 where | G3699 CONJ
 #1458731 8 I | G1473
 #1458732 9 am | G1510 V-PAI-1S
 #1458733 10 there | G1563 ADV
*#1458734 11 will | G2532 CONJ
 #1458735 12 my | G1699 S-1SNSM
 #1458736 13 servant | G1249 N-NSM
 #1458737 14 be | G1510 V-FDI-3S
 #1458738 15 If | G1437 COND
 #1458739 16 anyone | G5100 X-NSM
 #1458740 17 serves | G1247 V-PAS-3S
 #1458741 18 me | G1698 P-1DS
 #1458742 19 Father | G3962 N-NSM-T
 #1458743 20 honor | G5091 V-FAI-3S
 #1458744 21 him | G0846 P-ASM

## Mar 16:18 (Mark.16.18)
they will pick up serpents with their hands; and if they drink any deadly poison, it will not hurt them; they will lay their hands on the sick, and they will recover.”
 #1429118 0 up | G0142 V-FAI-3P
 #1429119 1 serpents | G3789 N-APM
 #1429120 2 hands | G5495 N-DPF
 #1429121 3 if | G2579 CONJ
 #1429122 4 drink | G4095 V-2AAS-3P
 #1429123 5 any | G5100 X-ASN
 #1429124 6 deadly | G2286 A-ASN
 #1429125 7 not | G3756 PRT-N NEGATOR unit "not" x2 content_part
 #1429126 7 not | G3361 PRT-N NEGATOR unit "not" x2 content_part
 #1429127 8 hurt | G0984 V-FAI-3S
 #1429128 9 them | G0846 P-APM
 #1429129 10 lay | G2007 V-FAI-3P
 #1429130 11 hands | G5495 N-APF
 #1429131 12 on | G1909 PREP
 #1429132 13 sick | G0732 A-APM
 #1429133 14 and | G2532
*#1429134 15 will | G2192 V-FAI-3P
 #1429135 16 recover | G2573 ADV

## Dan 2:43 (Dan.2.43)
As you saw the iron mixed with soft clay, so they will mix with one another in marriage, but they will not hold together, just as iron does not mix with clay.
 #1384157 0 As | H1768 AC
 #1384158 1 saw | H2370 AVqp2ms
 #1384159 2 iron | H6523 ANcbsd
 #1384160 3 mixed | H6151 AVprmsa unit "mixed" x2 head
 #1384161 3 [the] | H9010 ATa unit "mixed" x2 prefix
 #1384162 4 soft | H2917 ANcbsd
 #1384163 5 clay | H2635 ANcbsc unit "clay" x2 head
 #1384164 5 in/on/with | H9003 AR unit "clay" x2 prefix
 #1384165 6 mix | H1934 AVqi3mp unit "mix" x3 content_part
 #1384166 6 [the] | H9010 ATa unit "mix" x3 prefix
 #1384167 6 mix | H6151 AVMrmpa unit "mix" x3 content_part
*#1384168 7 will | H1934 AVqi3mp
 #1384169 8 not | H3809 ATn NEGATOR unit "not" x6 content_part
 #1384170 8 and | H9002 AC unit "not" x6 prefix
 #1384171 8 not | H2234 ANcbsc unit "not" x6 content_part
 #1384172 8 in/on/with | H9003 AR unit "not" x6 prefix
 #1384173 8 not | H0606 ANcbsd unit "not" x6 content_part
 #1384174 8 [the] | H9010 ATa unit "not" x6 prefix
 #1384175 9 hold | H1693 AVqrmpa
 #1384176 10 together | H1836 ATm unit "together" x3 content_part
 #1384177 10 together | H5974 AR unit "together" x3 content_part
 #1384178 10 together | H1836 ATm unit "together" x3 content_part
 #1384179 11 just | H1888B ATj
 #1384180 12 iron | H6523 ANcbsd unit "iron" x3 content_part
 #1384181 12 iron | H1768 AC unit "iron" x3 content_part
 #1384182 12 like/as | H9004 AR unit "iron" x3 prefix
 #1384183 13 not | H3809 ATn NEGATOR unit "not" x2 head
 #1384184 13 [the] | H9010 ATa unit "not" x2 prefix
 #1384185 14 mix | H6151 AVMrmsa
 #1384186 15 clay | H2635 ANcbsd unit "clay" x3 content_part
 #1384187 15 [the] | H9010 ATa unit "clay" x3 prefix
 #1384188 15 with | H5974 AR unit "clay" x3 content_part

EXISTING OBSERVATIONS (nature evidence or unmarked) on this part's occurrences:
none
