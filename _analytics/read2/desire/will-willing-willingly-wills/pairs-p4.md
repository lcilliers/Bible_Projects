# read2 packet: desire / will; willing; willingly; wills -- step 2.1 (what stands with the subgroup's words in each verse, read from the stored structure) -- part 4 of 7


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

## 1Cor 4:5 (1Cor.4.5)
Therefore do not pronounce judgment before the time, before the Lord comes, who will bring to light the things now hidden in darkness and will disclose the purposes of the heart. Then each one will receive his commendation from God.
 #1482903 0 Therefore | G5620 CONJ
 #1482904 1 not | G3361 PRT-N NEGATOR
 #1482905 2 judgment | G2919 V-PAM-2P
 #1482906 3 time | G2540 N-GSM
 #1482907 4 before | G2193 PREP unit "before" x2 content_part
 #1482908 4 before | G0302 PRT unit "before" x2 content_part
 #1482909 5 Lord | G2962G N-NSM-T party=divine
 #1482910 6 comes | G2064 V-2AAS-3S
 #1482911 7 who | G3739 R-NSM
*#1482912 8 will | G2532 CONJ
 #1482913 9 light | G5461 V-FAI-3S
 #1482914 10 hidden | G2927 A-APN
 #1482915 11 darkness | G4655 N-GSN
 #1482916 12 and | G2532 CONJ
 #1482917 13 disclose | G5319 V-FAI-3S
 #1482918 14 purposes | G1012 N-APF
 #1482919 15 heart | G2588 N-GPF
 #1482920 16 Then | G2532 CONJ unit "Then" x2 content_part
 #1482921 16 Then | G5119 ADV unit "Then" x2 content_part
 #1482922 17 each one | G1538 A-DSM
 #1482923 18 receive | G1096 V-FDI-3S
 #1482924 19 commendation | G1868 N-NSM
 #1482925 20 from | G0575 PREP
 #1482926 21 God | G2316 N-GSM-T party=divine

EXISTING OBSERVATIONS (nature evidence or unmarked) on this part's occurrences:
#20201 [prior-capture/statement/evidence, this run] His will, positively: *"he has mercy on whomever he wills, and he hardens whomever he wills"* (Rom 9:18). *"So then it depends not on human will or exertion, but on God, who has mercy"* (9:16). Then the objection, *"who can resist his will?"* (9:19), and the potter: *"Will what is molded say to its molder, 'Why have you made me like this?'"* (9:20).; *"Of his own will he brought us forth by the word of truth"* (Jam 1:18). Just before: *"desire when it has conceived gives birth to sin"* (1:15), and the Father of lights *"with whom there is no variation"* (1:17).; *"not wishing that any should perish, but that all should reach repentance"* (2Pe 3:9), said against those who *"count slowness"*.; *"when God desired to show more convincingly … the unchangeable character of his purpose"* (Heb 6:17). This verse is in both the will set and the plan set.
    nodes here: #1477450 #1477452 #1477454 #1478156 #1478164 #1478166 #1479171 #1506885 #1506888 #1506889 #1477456 #1478156 #1506888; 6 elsewhere
#24462 [layer-2/pairing/evidence, this run] In Rom 9:18 wills (G2309) stands twice, two places before and two after hardens, closing each half of the balanced sentence: the mercy and the hardening are each tied to whomever he wills. The WordNet control pairs hardened with soft as antonyms; no word of softness stands in the verse.
    nodes here: #1477454 #1477452 #1477456; traces #24415
