# read2 packet: desire / will; willing; willingly; wills -- step 2.1 (what stands with the subgroup's words in each verse, read from the stored structure) -- part 2 of 7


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

## Joh 21:22 (John.21.22)
Jesus said to him, “ If it is my will that he remain until I come, what is that to you? You follow me!”
 #1449929 0 Jesus | G2424G N-NSM-P party=divine
 #1449930 1 said | G3004G V-PAI-3S
 #1449931 2 him | G0846 P-DSM
 #1449932 3 If | G1437 COND
*#1449933 4 will | G2309 V-PAS-1S
 #1449934 5 he | G0846 P-ASM
 #1449935 6 remain | G3306 V-PAN
 #1449936 7 until | G2193 PREP
 #1449937 8 come | G2064 V-PNI-1S
 #1449938 9 what | G5101 I-NSN
 #1449939 10 to | G4314 PREP
 #1449940 11 you | G4571 P-2AS
 #1449941 12 You | G4771
 #1449942 13 follow | G0190 V-PAM-2S
 #1449943 14 me | G3427 P-1DS

## Jam 4:15 (Jas.4.15)
Instead you ought to say, “ If the Lord wills, we will live and do this or that.”
 #1506329 0 Instead | G0473 PREP
 #1506330 1 you | G5209 P-2AP
 #1506331 2 say | G3004G V-PAN
 #1506332 3 If | G1437 COND
 #1506333 4 Lord | G2962G N-NSM-T party=divine
*#1506334 5 wills | G2309 V-AAS-3S
 #1506335 6 we | G2532 CONJ
 #1506336 7 live | G2198 V-FAI-1P
 #1506337 8 and | G2532 CONJ
 #1506338 9 do | G4160G V-FAI-1P
 #1506339 10 this | G3778 D-ASN
 #1506340 11 or | G2228 CONJ
 #1506341 12 that | G1565 D-ASN

## Num 24:13 (Num.24.13)
‘ If Balak should give me his house full of silver and gold, I would not be able to go beyond the word of the Lord, to do either good or bad of my own will. What the Lord speaks, that will I speak ’?
 #1048121 0 If | H0518A HTc
 #1048122 1 Balak | H1111 HNpm party=human unit "Balak" x3 head
 #1048123 1 to/for | H9005 HRd unit "Balak" x3 prefix
 #1048124 1 me | H9030 HSp1bs unit "Balak" x3 suffix
 #1048125 2 give | H5414G HVqi3ms
 #1048126 3 house | H1004B HNcmsc
 #1048127 4 full | H4393 HNcmsc
 #1048128 5 silver | H3701G HNcmsa unit "silver" x2 head
 #1048129 5 his | H9023 HSp3ms unit "silver" x2 suffix
 #1048130 6 gold | H2091 HNcmsa unit "gold" x2 head
 #1048131 6 and | H9002 HC unit "gold" x2 prefix
 #1048132 7 not | H3808 HTn NEGATOR
 #1048133 8 able | H3201 HVqi1cs
 #1048134 9 go beyond | H5674D HVqcc unit "go beyond" x2 head
 #1048135 9 to/for | H9005 HR unit "go beyond" x2 prefix
 #1048136 10 word | H6310I HNcmsc unit "word" x2 content_part
 #1048137 10 word | H0853 HTo unit "word" x2 content_part
 #1048138 11 Lord | H3068G HNpt party=divine
 #1048139 12 do | H6213A HVqcc unit "do" x2 head
 #1048140 12 to/for | H9005 HR unit "do" x2 prefix
 #1048141 13 good | H2896C HNcfsa
 #1048142 14 or | H0176A HC
 #1048143 15 bad | H7451A HNcfsa
 #1048144 16 of | H9006 HR
*#1048145 17 will | H3820A HNcmsc
 #1048146 18 What | H0834A HTr unit "What" x2 head
 #1048147 18 my | H9020 HSp1bs unit "What" x2 suffix
 #1048148 19 Lord | H3068G HNpt party=divine
 #1048149 20 speaks | H1696G HVpi3ms
 #1048150 21 speak | H1696G HVpi1cs unit "speak" x3 content_part
 #1048151 21 speak | H0853 HTo unit "speak" x3 content_part
 #1048152 21 him | H9033 HSp3ms unit "speak" x3 suffix

## Judg 6:36 (Judg.6.36)
Then Gideon said to God, “ If you will save Israel by my hand, as you have said,
 #1101938 0 Gideon | H1439 HNpm party=human
 #1101939 1 said | H0559 HVqw3ms
 #1101940 2 to | H0413 HR
 #1101941 3 God | H0430G HNcmpa party=divine unit "God" x2 head
 #1101942 3 [the] | H9009 HTd unit "God" x2 prefix
 #1101943 4 If | H0518A HTc
*#1101944 5 will | H3426 HAcbsc
 #1101945 6 save | H3467 HVhrmsa unit "save" x2 head
 #1101946 6 you | H9041 HSp2ms unit "save" x2 suffix
 #1101947 7 Israel | H3478 HNpl unit "Israel" x3 content_part
 #1101948 7 my | H9020 HSp1bs unit "Israel" x3 suffix
 #1101949 7 Israel | H0853 HTo unit "Israel" x3 content_part
 #1101950 8 hand | H3027H HNcbsc unit "hand" x2 head
 #1101951 8 in/on/with | H9003 HR unit "hand" x2 prefix
 #1101952 9 as | H0834A HTr unit "as" x2 head
 #1101953 9 like/as | H9004 HR unit "as" x2 prefix
 #1101954 10 said | H1696G HVpp2ms

## Job 41:3 (Job.41.3)
Will he make many pleas to you? Will he speak to you soft words?
 #1236710 0 many | H7235A HVhi3ms unit "many" x2 head
 #1236711 0 [¿] | H9008 HTi unit "many" x2 prefix
 #1236712 1 pleas | H8469 HNcmpa unit "pleas" x3 content_part
 #1236713 1 pleas | H0413 HRd unit "pleas" x3 content_part
 #1236714 1 you | H9031 HSp2ms unit "pleas" x3 suffix
*#1236715 2 Will | H0518I HTc
 #1236716 3 speak | H1696G HVpi3ms
 #1236717 4 to | H0413 HR
 #1236718 5 soft | H7390 HAafpa unit "soft" x2 head
 #1236719 5 you | H9031 HSp2ms unit "soft" x2 suffix

## Eze 30:12 (Ezek.30.12)
And I will dry up the Nile and will sell the land into the hand of evildoers; I will bring desolation upon the land and everything in it, by the hand of foreigners; I am the Lord; I have spoken.
*#1353224 0 will | H5414I HVqq1cs
 #1353225 1 dry up | H2724 HNcfsa
 #1353226 2 Nile | H2975G HNcmpa
 #1353227 3 sell | H4376 HVqq1cs
 #1353228 4 land | H0776G HNcfsa unit "land" x3 content_part
 #1353229 4 [the] | H9009 HTd unit "land" x3 prefix
 #1353230 4 land | H0853 HTo unit "land" x3 content_part
 #1353231 5 hand | H3027H HNcbsc unit "hand" x2 head
 #1353232 5 in/on/with | H9003 HR unit "hand" x2 prefix
 #1353233 6 evildoers | H7451H HAampa
 #1353234 7 bring desolation | H8074G HVhq1cs
 #1353235 8 land | H0776G HNcfsa
 #1353236 9 it | H4393 HNcmsc unit "it" x2 head
 #1353237 9 and | H9002 HC unit "it" x2 prefix
 #1353238 10 by | H9003 HR
 #1353239 11 hand | H3027H HNcbsc unit "hand" x2 head
 #1353240 11 her | H9024 HSp3fs unit "hand" x2 suffix
 #1353241 12 foreigners | H2114A HAampa
 #1353242 13 I | H0589 HPp1bs
 #1353243 14 Lord | H3068G HNpt party=divine
 #1353244 15 spoken | H1696G HVpp1cs

## 1Jo 5:14 (1John.5.14)
And this is the confidence that we have toward him, that if we ask anything according to his will he hears us.
 #1510322 0 And | G2532 CONJ
 #1510323 1 this | G3778 D-NSF
 #1510324 2 is | G1510 V-PAI-3S
 #1510325 3 confidence | G3954 N-NSF
 #1510326 4 that | G3739 R-ASF
 #1510327 5 have | G2192 V-PAI-1P
 #1510328 6 toward | G4314 PREP
 #1510329 7 him | G0846 P-ASM
 #1510330 8 that | G3754G CONJ
 #1510331 9 if | G1437 COND
 #1510332 10 ask | G0154 V-PMS-1P
 #1510333 11 anything | G5100 X-ASN
 #1510334 12 according | G2596 PREP
 #1510335 13 his | G0846 P-GSM
*#1510336 14 will | G2307 N-ASN
 #1510337 15 hears | G0191 V-PAI-3S
 #1510338 16 us | G2257 P-1GP

## Isa 62:8 (Isa.62.8)
The Lord has sworn by his right hand and by his mighty arm: “I will not again give your grain to be food for your enemies, and foreigners shall not drink your wine for which you have labored;
 #1297330 0 Lord | H3068G HNpt party=divine
 #1297331 1 sworn | H7650 HVNp3ms
 #1297332 2 by | H9003 HR
 #1297333 3 right hand | H3225G HNcfsc
 #1297334 4 mighty | H5797 HNcmsc
 #1297335 5 arm | H2220 HNcfsc unit "arm" x4 head
 #1297336 5 in/on/with | H9003 HR unit "arm" x4 prefix
 #1297337 5 and | H9002 HC unit "arm" x4 prefix
 #1297338 5 his | H9023 HSp3ms unit "arm" x4 suffix
*#1297339 6 will | H0518I HTc unit "will" x2 head
 #1297340 6 his | H9023 HSp3ms unit "will" x2 suffix
 #1297341 7 not | H0518H HTc unit "not" x3 head
 #1297342 7 and | H9002 HC unit "not" x3 prefix
 #1297343 7 your | H9022 HSp2fs unit "not" x3 suffix
 #1297344 8 again | H5750 HAcmsa unit "again" x2 head
 #1297345 8 your | H9022 HSp2fs unit "again" x2 suffix
 #1297346 9 give | H5414G HVqi1cs
 #1297347 10 grain | H1715 HNcmsc unit "grain" x2 content_part
 #1297348 10 grain | H0853 HTo unit "grain" x2 content_part
 #1297349 11 food | H3978 HNcmsa
 #1297350 12 enemies | H0341 HVqrmpc unit "enemies" x2 head
 #1297351 12 to/for | H9005 HR unit "enemies" x2 prefix
 #1297352 13 foreigners | H1121I HNcmpc unit "foreigners" x2 content_part
 #1297353 13 foreigners | H5236 HNcmsa unit "foreigners" x2 content_part
 #1297354 14 drink | H8354 HVqi3mp
 #1297355 15 wine | H8492 HNcmsc
 #1297356 16 for | H9003 HR
 #1297357 17 which | H0834A HTr unit "which" x3 head
 #1297358 17 your | H9022 HSp2fs unit "which" x3 suffix
 #1297359 17 him | H9033 HSp3ms unit "which" x3 suffix
 #1297360 18 labored | H3021 HVqp2fs

## Act 26:5 (Acts.26.5)
They have known for a long time, if they are willing to testify, that according to the strictest party of our religion I have lived as a Pharisee.
 #1461866 0 known | G4267 V-PAP-NPM
 #1461867 1 long time | G0509 ADV
 #1461868 2 if | G1437 COND
*#1461869 3 willing to | G2309 V-PAS-3P
 #1461870 4 testify | G3140 V-PAN
 #1461871 5 that | G3754G CONJ
 #1461872 6 according | G2596 PREP
 #1461873 7 strictest | G0196 A-ASF
 #1461874 8 party | G0139 N-ASF
 #1461875 9 our | G2251 S-1PGSF
 #1461876 10 religion | G2356 N-GSF
 #1461877 11 lived | G2198 V-AAI-1S
 #1461878 12 Pharisee | G5330 N-NSM-T

## Rom 8:21 (Rom.8.21)
that the creation itself will be set free from its bondage to corruption and obtain the freedom of the glory of the children of God.
 #1476327 0 that | G3754H CONJ
 #1476328 1 creation | G2937 N-NSF
 #1476329 2 itself | G0846 P-NSF
*#1476330 3 will | G2532 CONJ
 #1476331 4 set free | G1659 V-FPI-3S
 #1476332 5 from | G0575 PREP
 #1476333 6 bondage | G1397 N-GSF
 #1476334 7 corruption | G5356 N-GSF
 #1476335 8 freedom | G1657 N-ASF
 #1476336 9 glory | G1391 N-GSF
 #1476337 10 children | G5043 N-GPN
 #1476338 11 God | G2316 N-GSM-T party=divine

## 1Ch 19:19 (1Chr.19.19)
And when the servants of Hadadezer saw that they had been defeated by Israel, they made peace with David and became subject to him. So the Syrians were not willing to save the Ammonites anymore.
 #1188208 0 servants | H5650 HNcmpc party=human
 #1188209 1 Hadadezer | H1928 HNpm party=human
 #1188210 2 saw | H7200G HVqw3mp
 #1188211 3 that | H3588A HTc
 #1188212 4 defeated | H5062 HVNp3cp
 #1188213 5 by | H6440G HNcmpc unit "by" x2 head
 #1188214 5 to/for | H9005 HR unit "by" x2 prefix
 #1188215 6 Israel | H3478 HNpl
 #1188216 7 made peace | H7999B HVhw3mp
 #1188217 8 David | H1732 HNpm party=human unit "David" x2 content_part
 #1188218 8 with | H5973A HR unit "David" x2 content_part
 #1188219 9 became subject | H5647G HVqw3mp
 #1188220 10 Syrians | H0758I HNpl
 #1188221 11 not | H3808 HTn NEGATOR unit "not" x3 head
 #1188222 11 and | H9002 HC unit "not" x3 prefix
 #1188223 11 him | H9033 HSp3ms unit "not" x3 suffix
*#1188224 12 willing | H0014 HVqp3ms
 #1188225 13 save | H3467 HVhcc unit "save" x2 head
 #1188226 13 to/for | H9005 HR unit "save" x2 prefix
 #1188227 14 Ammonites | H1121G HNcmpc unit "Ammonites" x3 content_part
 #1188228 14 Ammonites | H0853 HTo unit "Ammonites" x3 content_part
 #1188229 14 Ammonites | H5983 HNpm unit "Ammonites" x3 content_part
 #1188230 15 anymore | H5750 HAcmsa

## Job 39:9 (Job.39.9)
“Is the wild ox willing to serve you? Will he spend the night at your manger?
 #1236977 0 wild ox | H7214 HNcmsa
*#1236978 1 willing | H0014 HVqi3ms unit "willing" x2 head
 #1236979 1 [¿] | H9008 HTi unit "willing" x2 prefix
 #1236980 2 serve | H5647G HVqcc
 #1236981 3 night | H3885A HVqi3ms unit "night" x3 content_part
 #1236982 3 you | H9031 HSp2ms unit "night" x3 suffix
 #1236983 3 night | H0518H HTc unit "night" x3 content_part
 #1236984 4 at | H5921A HR
 #1236985 5 manger | H0018 HNcmsc unit "manger" x2 head
 #1236986 5 your | H9021 HSp2ms unit "manger" x2 suffix

## Gen 24:5 (Gen.24.5)
The servant said to him, “ Perhaps the woman may not be willing to follow me to this land. Must I then take your son back to the land from which you came?”
 #980792 0 servant | H5650 HNcmsa party=human unit "servant" x4 content_part
 #980793 0 [the] | H9009 HTd unit "servant" x4 prefix
 #980794 0 servant | H0413 HRd unit "servant" x4 content_part
 #980795 0 him | H9033 HSp3ms unit "servant" x4 suffix
 #980796 1 said | H0559 HVqw3ms
 #980797 2 Perhaps | H0194 HD
 #980798 3 woman | H0802G HNcfsa party=human unit "woman" x2 head
 #980799 3 [the] | H9009 HTd unit "woman" x2 prefix
 #980800 4 not | H3808 HTn NEGATOR
*#980801 5 willing | H0014 HVqi3fs
 #980802 6 follow | H1980N HVqcc unit "follow" x2 head
 #980803 6 to/for | H9005 HR unit "follow" x2 prefix
 #980804 7 me | H0310A HAcmpc
 #980805 8 to | H0413 HR
 #980806 9 land | H0776G HNcfsa unit "land" x3 head
 #980807 9 [the] | H9009 HTd unit "land" x3 prefix
 #980808 9 me | H9030 HSp1bs unit "land" x3 suffix
 #980809 10 take | H7725G HVhaa unit "take" x4 content_part
 #980810 10 [¿] | H9008 HTi unit "take" x4 prefix
 #980811 10 take | H2063 HTm unit "take" x4 content_part
 #980812 10 [the] | H9009 HTd unit "take" x4 prefix
 #980813 11 son | H1121A HNcmsc unit "son" x2 content_part
 #980814 11 son | H0853 HTo unit "son" x2 content_part
 #980815 12 back | H7725G HVhi1cs
 #980816 13 to | H0413 HR
 #980817 14 land | H0776G HNcfsa unit "land" x3 head
 #980818 14 [the] | H9009 HTd unit "land" x3 prefix
 #980819 14 your | H9021 HSp2ms unit "land" x3 suffix
 #980820 15 from | H9006 HR
 #980821 16 which | H8033G HD
 #980822 17 came | H3318G HVqp2ms unit "came" x2 content_part
 #980823 17 came | H0834A HTr unit "came" x2 content_part

## 1Ki 22:49 (1Kgs.22.49)
Then Ahaziah the son of Ahab said to Jehoshaphat, “Let my servants go with your servants in the ships,” but Jehoshaphat was not willing.
 #1155978 0 Then | H0227A HD
 #1155979 1 Ahaziah | H0274G HNpm party=human
 #1155980 2 son | H1121A HNcmsc
 #1155981 3 Ahab | H0256G HNpm party=human
 #1155982 4 said | H0559 HVqp3ms
 #1155983 5 to | H0413 HR
 #1155984 6 Jehoshaphat | H3092I HNpm party=human
 #1155985 7 servants | H5650 HNcmpc party=human
 #1155986 8 go | H1980G HVqi3mp
 #1155987 9 with | H5973A HR unit "with" x2 head
 #1155988 9 my | H9020 HSp1bs unit "with" x2 suffix
 #1155989 10 servants | H5650 HNcmpc party=human
 #1155990 11 ships | H0591 HNcfpa unit "ships" x3 head
 #1155991 11 in/on/with | H9003 HR unit "ships" x3 prefix
 #1155992 11 your | H9021 HSp2ms unit "ships" x3 suffix
 #1155993 12 Jehoshaphat | H3092I HNpm party=human
 #1155994 13 not | H3808 HTn NEGATOR unit "not" x2 head
 #1155995 13 and | H9002 HC unit "not" x2 prefix
*#1155996 14 willing | H0014 HVqp3ms

## 2Ki 7:12 (2Kgs.7.12)
And the king rose in the night and said to his servants, “I will tell you what the Syrians have done to us. They know that we are hungry. Therefore they have gone out of the camp to hide themselves in the open country, thinking, ‘When they come out of the city, we shall take them alive and get into the city.’”
 #1173249 0 king | H4428G HNcmsa unit "king" x2 head
 #1173250 0 [the] | H9009 HTd unit "king" x2 prefix
 #1173251 1 rose | H6965B HVqw3ms
 #1173252 2 night | H3915 HNcmsa
 #1173253 3 said | H0559 HVqw3ms
 #1173254 4 to | H0413 HR
 #1173255 5 servants | H5650 HNcmpc party=human
*#1173256 6 will | H4994 HTj
 #1173257 7 tell | H5046 HVhc1cs unit "tell" x2 head
 #1173258 7 his | H9023 HSp3ms unit "tell" x2 suffix
 #1173259 8 what | H0834A HTr unit "what" x4 content_part
 #1173260 8 to/for | H9005 HR unit "what" x4 prefix
 #1173261 8 you | H9036 HSp2mp unit "what" x4 suffix
 #1173262 8 what | H0853 HTo unit "what" x4 content_part
 #1173263 9 Syrians | H0758I HNpl unit "Syrians" x3 head
 #1173264 9 to/for | H9005 HR unit "Syrians" x3 prefix
 #1173265 9 us | H9035 HSp1bp unit "Syrians" x3 suffix
 #1173266 10 done | H6213A HVqp3cp
 #1173267 11 know | H3045 HVqp3cp
 #1173268 12 that | H3588A HTc
 #1173269 13 hungry | H7457 HAampa
 #1173270 14 gone out | H3318G HVqw3mp unit "gone out" x2 content_part
 #1173271 14 gone out | H0587 HPp1bp unit "gone out" x2 content_part
 #1173272 15 of | H4480A HR
 #1173273 16 camp | H4264 HNcfsa unit "camp" x2 head
 #1173274 16 [the] | H9009 HTd unit "camp" x2 prefix
 #1173275 17 hide | H2247 HVNcc unit "hide" x2 head
 #1173276 17 to/for | H9005 HR unit "hide" x2 prefix
 #1173277 18 country | H7704G HNcmsa unit "country" x2 head
 #1173278 18 in/on/with | H9003 HR unit "country" x2 prefix
 #1173279 19 thinking | H0559 HVqcc unit "thinking" x2 head
 #1173280 19 to/for | H9005 HR unit "thinking" x2 prefix
 #1173281 20 come out | H3318G HVqi3mp unit "come out" x2 content_part
 #1173282 20 come out | H3588A HTc unit "come out" x2 content_part
 #1173283 21 of | H4480A HR
 #1173284 22 city | H5892B HNcfsa unit "city" x2 head
 #1173285 22 [the] | H9009 HTd unit "city" x2 prefix
 #1173286 23 take | H8610 HVqu1cp
 #1173287 24 alive | H2416A HAampa unit "alive" x2 head
 #1173288 24 them | H9038 HSp3mp unit "alive" x2 suffix
 #1173289 25 get | H0935G HVqi1cp
 #1173290 26 city | H5892B HNcfsa unit "city" x4 content_part
 #1173291 26 [the] | H9009 HTd unit "city" x4 prefix
 #1173292 26 city | H0413 HR unit "city" x4 content_part
 #1173293 26 and | H9002 HC unit "city" x4 prefix

## 2Ki 8:19 (2Kgs.8.19)
Yet the Lord was not willing to destroy Judah, for the sake of David his servant, since he promised to give a lamp to him and to his sons forever.
 #1173358 0 Lord | H3068G HNpt party=divine
 #1173359 1 not | H3808 HTn NEGATOR unit "not" x2 head
 #1173360 1 and | H9002 HC unit "not" x2 prefix
*#1173361 2 willing | H0014 HVqp3ms
 #1173362 3 destroy | H7843 HVhcc unit "destroy" x2 head
 #1173363 3 to/for | H9005 HR unit "destroy" x2 prefix
 #1173364 4 Judah | H3063G HNpl unit "Judah" x2 content_part
 #1173365 4 Judah | H0853 HTo unit "Judah" x2 content_part
 #1173366 5 sake | H4616 HTc
 #1173367 6 David | H1732 HNpm party=human
 #1173368 7 servant | H5650 HNcmsc party=human
 #1173369 8 promised | H0559 HVqp3ms unit "promised" x4 content_part
 #1173370 8 his | H9023 HSp3ms unit "promised" x4 suffix
 #1173371 8 promised | H0834A HTr unit "promised" x4 content_part
 #1173372 8 like/as | H9004 HR unit "promised" x4 prefix
 #1173373 9 give | H5414G HVqcc unit "give" x4 head
 #1173374 9 to/for | H9005 HR unit "give" x4 prefix
 #1173375 9 to/for | H9005 HR unit "give" x4 prefix
 #1173376 9 him | H9033 HSp3ms unit "give" x4 suffix
 #1173377 10 lamp | H5216B HNcmsa unit "lamp" x3 head
 #1173378 10 to/for | H9005 HR unit "lamp" x3 prefix
 #1173379 10 him | H9033 HSp3ms unit "lamp" x3 suffix
 #1173380 11 sons | H1121G HNcmpc unit "sons" x2 head
 #1173381 11 to/for | H9005 HR unit "sons" x2 prefix
 #1173382 12 forever | H3117K HNcmpa unit "forever" x4 content_part
 #1173383 12 [the] | H9009 HTd unit "forever" x4 prefix
 #1173384 12 his | H9023 HSp3ms unit "forever" x4 suffix
 #1173385 12 forever | H3605 HNcmsc unit "forever" x4 content_part

## Mat 10:22 (Matt.10.22)
and you will be hated by all for my name’s sake. But the one who endures to the end will be saved.
 #1410019 0 and | G2532 CONJ
*#1410020 1 will | G1510 V-FDI-2P
 #1410021 2 hated | G3404 V-PPP-NPM
 #1410022 3 by | G5259G PREP
 #1410023 4 all | G3956 A-GPM
 #1410024 5 for | G1223 PREP
 #1410025 6 my | G3450 P-1GS
 #1410026 7 name’s sake | G3686 N-ASN
 #1410027 8 But | G1161 CONJ
 #1410028 9 endures | G5278 V-AAP-NSM
 #1410029 10 to | G1519 PREP
 #1410030 11 end | G5056 N-ASN
 #1410031 12 saved | G4982 V-FPI-3S

## Luk 21:17 (Luke.21.17)
You will be hated by all for my name’s sake.
*#1433914 0 will | G2532 CONJ
 #1433915 1 be | G1510 V-FDI-2P
 #1433916 2 hated | G3404 V-PPP-NPM
 #1433917 3 by | G5259G PREP
 #1433918 4 all | G3956 A-GPM
 #1433919 5 for | G1223 PREP
 #1433920 6 my | G3450 P-1GS
 #1433921 7 name’s sake | G3686 N-ASN

## 2Ti 2:26 (2Tim.2.26)
and they may come to their senses and escape from the snare of the devil, after being captured by him to do his will.
 #1500204 0 and | G2532 CONJ
 #1500205 1 senses | G0366 V-AAS-3P
 #1500206 2 from | G1537 PREP
 #1500207 3 snare | G3803 N-GSF
 #1500208 4 devil | G1228G A-GSM
 #1500209 5 captured | G2221 V-RPP-NPM
 #1500210 6 by | G5259G PREP
 #1500211 7 him | G0846 P-GSM
 #1500212 8 to | G1519 PREP
 #1500213 9 his | G1565 D-GSM
*#1500214 10 will | G2307 N-ASN

## Jam 3:4 (Jas.3.4)
Look at the ships also: though they are so large and are driven by strong winds, they are guided by a very small rudder wherever the will of the pilot directs.
 #1506407 0 Look | G2400 INJ
 #1506408 1 ships | G4143 N-NPN
 #1506409 2 also | G2532 CONJ
 #1506410 3 are | G1510 V-PAP-NPN
 #1506411 4 large | G5082 D-NPN
 #1506412 5 and | G2532 CONJ
 #1506413 6 driven | G1643 V-PPP-NPN
 #1506414 7 by | G5259G PREP
 #1506415 8 strong | G4642 A-GPM
 #1506416 9 winds | G0417 N-GPM
 #1506417 10 guided | G3329 V-PPI-3S
 #1506418 11 by | G5259G PREP
 #1506419 12 small | G1646 A-GSN
 #1506420 13 rudder | G4079 N-GSN
 #1506421 14 wherever | G3699 CONJ
*#1506422 15 will | G1014 V-PNI-3S
 #1506423 16 pilot | G2116 V-PAP-GSM
 #1506424 17 directs | G3730 N-NSF

## 2Pe 1:21 (2Pet.1.21)
For no prophecy was ever produced by the will of man, but men spoke from God as they were carried along by the Holy Spirit.
 #1509282 0 For | G1063 CONJ
 #1509283 1 no | G3756 PRT-N NEGATOR
 #1509284 2 prophecy | G4394 N-NSF
 #1509285 3 ever | G4218 PRT
 #1509286 4 produced | G5342 V-API-3S
*#1509287 5 will | G2307 N-DSN
 #1509288 6 man | G0444 N-GSM party=human
 #1509289 7 but | G0235 CONJ
 #1509290 8 men | G0444 N-NPM party=human
 #1509291 9 spoke | G2980 V-AAI-3P
 #1509292 10 from | G0575 PREP
 #1509293 11 God | G2316 N-GSM-T party=divine
 #1509294 12 carried along | G5342 V-PPP-NPM
 #1509295 13 by | G5259G PREP
 #1509296 14 Holy | G0040G A-GSN
 #1509297 15 Spirit | G4151G N-GSN

## Jer 46:8 (Jer.46.8)
Egypt rises like the Nile, like rivers whose waters surge. He said, ‘I will rise, I will cover the earth, I will destroy cities and their inhabitants.’
 #1324335 0 Egypt | H4714G HNpl
 #1324336 1 rises | H5927G HVqi3ms
 #1324337 2 Nile | H2975G HNpl unit "Nile" x2 head
 #1324338 2 like/as | H9004 HRd unit "Nile" x2 prefix
 #1324339 3 waters | H4325G HNcmpa
 #1324340 4 surge | H1607 HVti3mp
 #1324341 5 said | H0559 HVqw3ms
 #1324342 6 rise | H5104H HNcfpa unit "rise" x3 head
 #1324343 6 and | H9002 HC unit "rise" x3 prefix
 #1324344 6 like/as | H9004 HRd unit "rise" x3 prefix
*#1324345 7 will | H5927G HVqi1cs
 #1324346 8 cover | H3680 HVpi1cs
 #1324347 9 earth | H0776G HNcfsa
 #1324348 10 destroy | H0006 HVhc1cs
 #1324349 11 cities | H5892B HNcfsa
 #1324350 12 in/on/with | H9003 HRd unit "their" x2 prefix
 #1324351 12 her | H9034 HSp3fs unit "their" x2 suffix
 #1324352 13 inhabitants | H3427 HVqrmpc

EXISTING OBSERVATIONS (nature evidence or unmarked) on this part's occurrences:
#12503 [strand-reading/key-statement/evidence, this run] Among the creatures God sets beyond a man's control: "Is the wild ox willing to serve you? Will he spend the night at your manger?" (Job 39:9).
    nodes here: #1236978
#14195 [prior-capture/statement/UNMARKED, older] Seat: In the verse: 2Ki 6:11 "mind" (lev). The bearer's own. Genuine. A v3 §2.1 read it as "the mind [heart] of the king … troubled [sāʿar, storm]". H v1 §1.1 read it as "the most powerful heart is the least its own". Both stand. New here: in this phenomenon the heart's storm is the anger of exposure. What troubles it is that its bedroom words are known (6:12); Outside the verse:; Before:; 2Ch 16:9 "those whose heart is blameless toward him". Genuine. It is the seer's diagnosis just before Asa's rage. The rage is at being told where his heart failed; 2Ch 26:16 "grew proud" (gāvah lēv, the heart high). Genuine. The bearer's own, and it comes before the anger; Est 1:10 "heart … merry". Genuine; Beside: Num 24:13, Balaam: "to do either good or bad of my own will [heart]". Genuine, but the other party's. Balak's anger meets a heart subordinated to the word; 2Ki 5:10, 14 "flesh" is Naaman's skin restored. Spurious as a seat (D v2 R3).
    nodes here: #1048136 #1048143 #1048145; 15 elsewhere
#15167 [prior-capture/statement/evidence, this run] Boasting about tomorrow. "you do not know what tomorrow will bring ... Instead you ought to say, 'If the Lord wills, we will live and do this or that.' As it is, you boast in your arrogance. All such boasting is evil" (Jam 4:14–16). The arrogance is planning as if life were one's own.
    nodes here: #1506334 #1506336; 6 elsewhere
#16021 [prior-capture/statement/UNMARKED, older] God's Spirit as the true source: "the Spirit of God rushed upon him, and he prophesied" (1Sa 10:10; 19:20, 23); "as soon as the Spirit rested on them, they prophesied" (Num 11:25–26); "that the Lord would put his Spirit on them!" (Num 11:29); Revisit 2026-09-28 (context Num 11:24–29, Batch F §9.5): they prophesied "but they did not continue" (25). Joshua: "stop them" (28). Moses: "Are you jealous for my sake?" (29). The resting Spirit is resisted and then defended, and it is recognised by others.; "I will pour out my Spirit on all flesh; your sons and your daughters shall prophesy" (Joe 2:28; Act 2:17–18); "carried along by the Holy Spirit" — "not by the will of man" (2Pe 1:21)
    nodes here: #1509287 #1509296 #1509297 #1509297; 27 elsewhere
#16154 [prior-capture/statement/UNMARKED, older] 13.1 Spirit and the laying on of hands: "Take Joshua … a man in whom is the Spirit, and lay your hand on him" (Num 27:18) [U]; "Joshua … was full of the spirit of wisdom, for Moses had laid his hands on him. So the people of Israel obeyed him" (Deu 34:9) [X]; [Claude reading] The sequence across two books: Joshua already has "the Spirit" (Num 27:18).; The hands are laid on him.; He is "full of the spirit of wisdom" (Deu 34:9).; The people obey.; As in Num 11 and 2Ki 2 (Batch F §9.5), the spirit's presence is confirmed by others' response — here, obedience.; "men spoke from God as they were carried along by the Holy Spirit" (2Pe 1:21) [D1]; "uphold me with a willing spirit" (Psa 51:12) — Batch F §5; "Pour out your heart like water before the presence of the Lord! Lift your hands to him for the lives of your children, who faint for hunger" (Lam 2:19)
    nodes here: #1509296 #1509297 #1263223 #1263225 #1263226 #1263226; 15 elsewhere
#16557 [prior-capture/statement/UNMARKED, older] 2.6 Discerning good and evil: "Give your servant therefore an understanding mind [*hearing heart*] … that I may discern between good and evil" (1Ki 3:9); "the wise heart will know the proper time and the just way … will know no evil thing" (Ecc 8:5); "I turned my heart to know … the wickedness of folly" (Ecc 7:25); "I would not be able … to do either good or bad of my own will [*heart*]" (Num 24:13) — Balaam's heart subordinated to the word; "those who say in their hearts, 'The Lord will not do good, nor will he do ill'" (Zep 1:12) — the complacent heart denies God's agency
    nodes here: #1048136 #1048143 #1048145; 24 elsewhere
#17237 [prior-capture/statement/evidence, older] e. Willing, deciding, purposing, being moved: *Deciding:*; "Daniel resolved" (Dan 1:8); "Joash decided" (2Ch 24:4); "has determined this in his heart" (1Co 7:37); "Each one must give as he has decided in his heart" (2Co 9:7); "of my own will / accord" (Num 24:13; 16:28, lēv); "It is in my heart to make a covenant" (2Ch 29:10); "I had it in my heart to build a house" (1Ch 22:7; 28:2; 1Ki 8:17–18); *Being moved to give:* "everyone whose heart stirred him … and everyone whose spirit moved him" (Exo 35:21); also Exo 25:2; 35:5, 22, 26, 29; 36:2; 2Ki 12:4 ("the money that a man's heart prompts him to bring").; *Intention as depth:* "The purpose in a man's heart is like deep water, but a man of understanding will draw it out" (Pro 20:5); "the inward mind and heart of a man are deep" (Psa 64:6).
    nodes here: #1048145 #1024827; 23 elsewhere
#17950 [prior-capture/statement/evidence, this run] One will over another's life.: To Peter: *"when you were young, you used to dress yourself and walk wherever you wanted, but when you are old, you will stretch out your hands, and another will dress you and carry you where you do not want to go"* (Joh 21:18). The verse uses the want word twice: Peter's own will in youth, and an end he would not choose.; Peter then looks at the other disciple: *"Lord, what about this man?"* (21:21). The answer: *"If it is my will that he remain until I come, what is that to you? You follow me!"* (21:22).
    nodes here: #1449933
#20118 [prior-capture/statement/evidence, this run] The will steers. *"they are guided by a very small rudder wherever the will of the pilot directs"* (Jam 3:4). The will is pictured as what sets a ship's direction. In its passage (3:3–5) the picture is used of the tongue.
    nodes here: #1506422
#20172 [prior-capture/statement/evidence, this run] Gen 24. The servant looks ahead to another person's will: *"Perhaps the woman may not be willing to follow me to this land"* (24:5). Abraham answers with what God will do, *"he will send his angel before you"* (24:7), and with a way out: *"if the woman is not willing to follow you, then you will be free from this oath of mine"* (24:8). The woman's will is allowed for in the plan.
    nodes here: #980801 #1000362 #1000368
#20183 [prior-capture/statement/evidence, this run] The pilot's will. *"they are guided by a very small rudder wherever the will of the pilot directs"* (Jam 3:4). In its passage the picture belongs to the tongue: *"we guide their whole bodies"* (3:3), *"So also the tongue is a small member"* (3:5). The will directs a whole ship; the tongue sets on fire *"the entire course of life"* (3:6).
    nodes here: #1506422; 1 elsewhere
#20196 [prior-capture/statement/evidence, this run] For a promise: *"Yet the Lord was not willing to destroy Judah, for the sake of David his servant, since he promised to give a lamp to him"* (2Ki 8:19; 2Ch 21:7, *"because of the covenant"*).
    nodes here: #1173361 #1173362 #1204629 #1204630 #1204636 #1204636
#20205 [prior-capture/statement/evidence, this run] Nature (13.4): *"Is the wild ox willing to serve you? Will he spend the night at your manger?"* (Job 39:9), among the creatures God sets beyond a man's control.
    nodes here: #1236978 #1236980
#26219 [layer-1/group/evidence, this run] The will of a speaker as the condition that decides an outcome: what Jesus wills for the other disciple in Joh 21:22, and the will of the Lord as the condition of any plan to live and act in Jas 4:15.
    nodes here: #1449933 #1506334 #1451517 #1462801 #1482004
#26228 [layer-1/data-error/evidence, this run] The surface will stands on a code that is not a verb of willing or the future: conjunctions and particles such as G2532 (and), G3361 (not), G3303 (on the other hand), G4459 (how?!), G1437 (if), H2009 (behold), H3808 (not), H0227A (then), H3588A (for), H4994 (please) and H3426 (there), a pronoun G0846 (it/s/he), a relative G3739 (which), a preposition G1715 (before), the verb G2192 (to have/be) and H0310A (after) with H3644G (like), in verses from Job 9:31 to Rev 22:5; the English will belongs to the verb of the clause and the other code received it in the alignment; each is still read in its sense.
    nodes here: #1433914 #1476330 #1408114 #1234907 #1318597 #1173256 #1101944 #1424557 #1435924 #1482912 #1142420 #1509412 #1508282 #1425478 #1413540 #1413549 #1439219 #1454556 #1413684 #1425858 #1488805 #1483746 #1368393 #1440162 #1019950 #1019952 #1479169 #1517462 #1244738 #1443655 #1458734 #1429134
#26234 [layer-1/enrichment/evidence, this run] G2309, head to will/desire, bears both verses; in Joh 21:22 it is the subjunctive of the speaker's wish and in Jas 4:15 the Lord's willing, and the head does not show the condition, which the if of each verse gives.
    nodes here: #1449933 #1506334 #1451517 #1462801 #1482004; traces #26219
