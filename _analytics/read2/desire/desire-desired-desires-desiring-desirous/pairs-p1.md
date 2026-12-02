# read2 packet: desire / desire; desired; desires; desiring; desirous -- step 2.1 (what stands with the subgroup's words in each verse, read from the stored structure) -- part 1 of 8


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
## Mic 7:3 (Mic.7.3)
Their hands are on what is evil, to do it well; the prince and the judge ask for a bribe, and the great man utters the evil desire of his soul; thus they weave it together.
 #1393511 0 hands | H3709G HNcfda
 #1393512 1 on | H5921A HR
 #1393513 2 evil | H7451B HAamsa unit "evil" x2 head
 #1393514 2 [the] | H9009 HTd unit "evil" x2 prefix
 #1393515 3 to do | H3190 HVhcc unit "to do" x2 head
 #1393516 3 to/for | H9005 HR unit "to do" x2 prefix
 #1393517 4 prince | H8269 HNcmsa unit "prince" x2 head
 #1393518 4 [the] | H9009 HTd unit "prince" x2 prefix
 #1393519 5 judge | H8199 HVqrmsa unit "judge" x3 head
 #1393520 5 and | H9002 HC unit "judge" x3 prefix
 #1393521 5 [the] | H9009 HTd unit "judge" x3 prefix
 #1393522 6 ask | H7592 HVqrmsa
 #1393523 7 bribe | H7966 HNcmsa unit "bribe" x2 head
 #1393524 7 in/on/with | H9003 HRd unit "bribe" x2 prefix
 #1393525 8 great | H1419A HAamsa unit "great" x3 head
 #1393526 8 and | H9002 HC unit "great" x3 prefix
 #1393527 8 [the] | H9009 HTd unit "great" x3 prefix
 #1393528 9 utters | H1696G HVqrmsa
 #1393529 10 evil | H1942 HNcfsc
*#1393530 11 desire | H5315L HNcfsc
 #1393531 12 they | H1931 HPp3ms
 #1393532 13 weave | H5686 HVpw3mp unit "weave" x2 head
 #1393533 13 his | H9023 HSp3ms unit "weave" x2 suffix
 #1393534 14 it | H9034 HSp3fs

## Pro 13:19 (Prov.13.19)
A desire fulfilled is sweet to the soul, but to turn away from evil is an abomination to fools.
*#1275755 0 desire | H8378 HNcfsa
 #1275756 1 fulfilled | H1961 HVNrfsa
 #1275757 2 sweet | H6149 HVqi3fs
 #1275758 3 soul | H5315G HNcfsa unit "soul" x2 head
 #1275759 3 to/for | H9005 HR unit "soul" x2 prefix
 #1275760 4 turn away | H5493H HVqcc
 #1275761 5 from | H9006 HR
 #1275762 6 evil | H7451H HAamsa
 #1275763 7 abomination | H8441 HNcfsc unit "abomination" x2 head
 #1275764 7 and | H9002 HC unit "abomination" x2 prefix
 #1275765 8 fools | H3684 HAampa

## Rom 9:22 (Rom.9.22)
What if God, desiring to show his wrath and to make known his power, has endured with much patience vessels of wrath prepared for destruction,
 #1474613 0 What | G1161 CONJ
 #1474614 1 if | G1487G COND
 #1474615 2 God | G2316 N-NSM-T party=divine
*#1474616 3 desiring | G2309 V-PAP-NSM
 #1474617 4 show | G1731 V-AMN
 #1474618 5 wrath | G3709 N-ASF
 #1474619 6 and | G2532 CONJ
 #1474620 7 known | G1107 V-AAN
 #1474621 8 his | G0846 P-GSM
 #1474622 9 power | G1415 A-ASN
 #1474623 10 endured | G5342 V-AAI-3S
 #1474624 11 with | G1722 PREP
 #1474625 12 much | G4183 A-DSF
 #1474626 13 patience | G3115 N-DSF
 #1474627 14 vessels | G4632 N-APN
 #1474628 15 wrath | G3709 N-GSF
 #1474629 16 prepared | G2675 V-RPP-APN
 #1474630 17 for | G1519 PREP
 #1474631 18 destruction | G0684 N-ASF

## Eph 2:3 (Eph.2.3)
among whom we all once lived in the passions of our flesh, carrying out the desires of the flesh and the mind, and were by nature children of wrath, like the rest of mankind.
 #1491902 0 among | G1722 PREP
 #1491903 1 whom | G3739 R-DPM
 #1491904 2 we | G2249 P-1NP
 #1491905 3 all | G3956 A-NPM
 #1491906 4 once | G4218 PRT
 #1491907 5 lived | G0390 V-2API-1P
 #1491908 6 in | G1722 PREP
 #1491909 7 passions | G1939 N-DPF
 #1491910 8 our | G2257 P-1GP
 #1491911 9 flesh | G4561 N-GSF
 #1491912 10 carrying out | G4160G V-PAP-NPM
*#1491913 11 desires | G2307 N-APN
 #1491914 12 flesh | G4561 N-GSF
 #1491915 13 and | G2532 CONJ
 #1491916 14 mind | G1271 N-GPF
 #1491917 15 and | G2532 CONJ
 #1491918 16 were | G1510 V-IMI-1P
 #1491919 17 nature | G5449 N-DSF
 #1491920 18 children | G5043 N-NPN
 #1491921 19 wrath | G3709 N-GSF
 #1491922 20 like | G5613 PRT
 #1491923 21 rest | G3062 A-NPM

## 1Ti 2:8 (1Tim.2.8)
I desire then that in every place the men should pray, lifting holy hands without anger or quarreling;
*#1498571 0 desire | G1014 V-PNI-1S
 #1498572 1 then | G3767 CONJ
 #1498573 2 in | G1722 PREP
 #1498574 3 every | G3956 A-DSM
 #1498575 4 place | G5117 N-DSM
 #1498576 5 men | G0435G N-APM party=human
 #1498577 6 pray | G4336 V-PNN
 #1498578 7 lifting | G1869 V-PAP-APM
 #1498579 8 holy | G3741 A-APF
 #1498580 9 hands | G5495 N-APF
 #1498581 10 without | G5565 PREP
 #1498582 11 anger | G3709 N-GSF
 #1498583 12 or | G2532 CONJ
 #1498584 13 quarreling | G1261 N-GSM

## Psa 112:10 (Ps.112.10)
The wicked man sees it and is angry; he gnashes his teeth and melts away; the desire of the wicked will perish!
 #1248432 0 wicked man | H7563 HNcmsa
 #1248433 1 sees | H7200G HVqi3ms
 #1248434 2 angry | H3707 HVqq3ms
 #1248435 3 he | H9023 HSp3ms
 #1248436 4 gnashes | H2786 HVqi3ms
 #1248437 5 teeth | H8127G HNcfdc
 #1248438 6 melts away | H4549 HVNq3ms
*#1248439 7 desire | H8378 HNcfsc
 #1248440 8 wicked | H7563 HNcmpa
 #1248441 9 perish | H0006 HVqi3fs

## Psa 10:3 (Ps.10.3)
For the wicked boasts of the desires of his soul, and the one greedy for gain curses and renounces the Lord.
 #1248499 0 wicked | H7563 HNcmsa
 #1248500 1 boasts | H1984H HVpp3ms unit "boasts" x2 content_part
 #1248501 1 boasts | H3588A HTc unit "boasts" x2 content_part
*#1248502 2 desires | H8378 HNcfsc unit "desires" x2 content_part
*#1248503 2 desires | H5921A HR unit "desires" x2 content_part
 #1248504 3 soul | H5315G HNcfsc
 #1248505 4 greedy | H1214I HVqrmsa unit "greedy" x2 head
 #1248506 4 his | H9023 HSp3ms unit "greedy" x2 suffix
 #1248507 5 gain | H1288 HVpp3ms
 #1248508 6 renounces | H5006 HVpp3ms
 #1248509 7 Lord | H3068G HNpt party=divine

## Ecc 12:5 (Eccl.12.5)
they are afraid also of what is high, and terrors are in the way; the almond tree blossoms, the grasshopper drags itself along, and desire fails, because man is going to his eternal home, and the mourners go about the streets —
 #1284853 0 afraid | H3372G HVqi3mp
 #1284854 1 also | H1571 HD
 #1284855 2 high | H1364 HAamsa unit "high" x2 head
 #1284856 2 from | H9006 HR unit "high" x2 prefix
 #1284857 3 terrors | H2849 HNcmpa unit "terrors" x2 head
 #1284858 3 and | H9002 HC unit "terrors" x2 prefix
 #1284859 4 way | H1870L HNcbsa unit "way" x2 head
 #1284860 4 in/on/with | H9003 HRd unit "way" x2 prefix
 #1284861 5 almond tree | H8247 HNcmsa unit "almond tree" x2 head
 #1284862 5 [the] | H9009 HTd unit "almond tree" x2 prefix
 #1284863 6 blossoms | H5006 HVhu3ms
 #1284864 7 grasshopper | H2284 HNcmsa unit "grasshopper" x2 head
 #1284865 7 [the] | H9009 HTd unit "grasshopper" x2 prefix
 #1284866 8 drags | H5445 HVtu3ms
*#1284867 9 desire | H0035 HNcfsa unit "desire" x2 head
 #1284868 9 [the] | H9009 HTd unit "desire" x2 prefix
 #1284869 10 fails | H6565A HVhu3fs
 #1284870 11 because | H3588A HTc
 #1284871 12 man | H0120G HNcmsa party=human unit "man" x2 head
 #1284872 12 [the] | H9009 HTd unit "man" x2 prefix
 #1284873 13 going | H1980G HVqrmsa
 #1284874 14 eternal | H5769G HNcmsc
 #1284875 15 home | H1004B HNcmsc unit "home" x2 content_part
 #1284876 15 home | H0413 HR unit "home" x2 content_part
 #1284877 16 mourners | H5594 HVqrmpa unit "mourners" x2 head
 #1284878 16 [the] | H9009 HTd unit "mourners" x2 prefix
 #1284879 17 go | H5437G HVqq3cp unit "go" x2 head
 #1284880 17 his | H9023 HSp3ms unit "go" x2 suffix
 #1284881 18 streets | H7784 HNcmsa unit "streets" x2 head
 #1284882 18 in/on/with | H9003 HRd unit "streets" x2 prefix

## Pro 11:23 (Prov.11.23)
The desire of the righteous ends only in good, the expectation of the wicked in wrath.
*#1276165 0 desire | H8378 HNcfsc
 #1276166 1 righteous | H6662 HAampa
 #1276167 2 only | H0389 HD
 #1276168 3 good | H2896B HAamsa
 #1276169 4 expectation | H8615B HNcfsc
 #1276170 5 wicked | H7563 HNcmpa
 #1276171 6 wrath | H5678 HNcfsa

## Ecc 2:10 (Eccl.2.10)
And whatever my eyes desired I did not keep from them. I kept my heart from no pleasure, for my heart found pleasure in all my toil, and this was my reward for all my toil.
 #1284975 0 whatever | H3605 HNcmsa unit "whatever" x3 content_part
 #1284976 0 and | H9002 HC unit "whatever" x3 prefix
 #1284977 0 whatever | H0834A HTr unit "whatever" x3 content_part
 #1284978 1 eyes | H5869A HNcfdc
*#1284979 2 desired | H7592 HVqp3cp
 #1284980 3 not | H3808 HTn NEGATOR unit "not" x2 head
 #1284981 3 my | H9020 HSp1bs unit "not" x2 suffix
 #1284982 4 keep | H0680 HVqp1cs
 #1284983 5 kept | H4513 HVqp1cs unit "kept" x4 content_part
 #1284984 5 from | H9006 HRd unit "kept" x4 prefix
 #1284985 5 them | H9038 HSp3mp unit "kept" x4 suffix
 #1284986 5 kept | H3808 HTn NEGATOR unit "kept" x4 content_part
 #1284987 6 heart | H3820A HNcmsc unit "heart" x2 content_part
 #1284988 6 heart | H0853 HTo unit "heart" x2 content_part
 #1284989 7 no | H3605 HNcmsc unit "no" x3 head
 #1284990 7 from | H9006 HR unit "no" x3 prefix
 #1284991 7 my | H9020 HSp1bs unit "no" x3 suffix
 #1284992 8 pleasure | H8057 HNcfsa
 #1284993 9 heart | H3820A HNcmsc unit "heart" x2 content_part
 #1284994 9 for | H3588A HTc unit "heart" x2 content_part
 #1284995 10 found pleasure | H8056 HAamsa unit "found pleasure" x2 head
 #1284996 10 my | H9020 HSp1bs unit "found pleasure" x2 suffix
 #1284997 11 all | H3605 HNcmsc unit "all" x2 head
 #1284998 11 from | H9006 HR unit "all" x2 prefix
 #1284999 12 toil | H5999 HNcbsc
 #1285000 13 was | H1961 HVqp3ms
 #1285001 14 reward | H2506A HNcmsc unit "reward" x4 content_part
 #1285002 14 my | H9020 HSp1bs unit "reward" x4 suffix
 #1285003 14 reward | H2088 HTm unit "reward" x4 content_part
 #1285004 14 and | H9002 HC unit "reward" x4 prefix
 #1285005 15 all | H3605 HNcmsc unit "all" x3 head
 #1285006 15 from | H9006 HR unit "all" x3 prefix
 #1285007 15 my | H9020 HSp1bs unit "all" x3 suffix
 #1285008 16 my | H9020 HSp1bs
 #1285009 17 toil | H5999 HNcbsc

## Rom 13:14 (Rom.13.14)
But put on the Lord Jesus Christ, and make no provision for the flesh, to gratify its desires.
 #1475354 0 But | G0235 CONJ
 #1475355 1 put on | G1746 V-AMM-2P
 #1475356 2 Lord | G2962G N-ASM-T party=divine
 #1475357 3 Jesus | G2424G N-ASM-P party=divine
 #1475358 4 Christ | G5547 N-ASM-T party=divine
 #1475359 5 and | G2532 CONJ
 #1475360 6 make | G4160G V-PMM-2P
 #1475361 7 no | G3361 PRT-N NEGATOR
 #1475362 8 provision | G4307 N-ASF
 #1475363 9 flesh | G4561 N-GSF
 #1475364 10 to | G1519 PREP
*#1475365 11 desires | G1939 N-APF

## Gal 5:24 (Gal.5.24)
And those who belong to Christ Jesus have crucified the flesh with its passions and desires.
 #1490404 0 And | G1161 CONJ
 #1490405 1 belong | G3588
 #1490406 2 Christ | G5547 N-GSM-T party=divine
 #1490407 3 Jesus | G2424G N-GSM-P party=divine
 #1490408 4 crucified | G4717 V-AAI-3P
 #1490409 5 flesh | G4561 N-ASF
 #1490410 6 with | G4862 PREP
 #1490411 7 passions | G3804 N-DPN
 #1490412 8 and | G2532 CONJ
*#1490413 9 desires | G1939 N-DPF

## Phili 1:23 (Phil.1.23)
I am hard pressed between the two. My desire is to depart and be with Christ, for that is far better.
 #1494050 0 I | G1161 CONJ
 #1494051 1 hard pressed | G4912 V-PPI-1S
 #1494052 2 between | G1537 PREP
 #1494053 3 two | G1417 A-NUI
 #1494054 4 My | G2192 V-PAP-NSM
*#1494055 5 desire | G1939 N-ASF
 #1494056 6 to | G1519 PREP
 #1494057 7 depart | G0360 V-AAN
 #1494058 8 and | G2532 CONJ
 #1494059 9 be | G1511 V-PAN
 #1494060 10 with | G4862 PREP
 #1494061 11 Christ | G5547 N-DSM-T party=divine
 #1494062 12 far | G4183 A-DSN unit "far" x2 content_part
 #1494063 12 far | G3123G ADV unit "far" x2 content_part
 #1494064 13 better | G2908 A-NSN-C

## 1Ti 5:11 (1Tim.5.11)
But refuse to enroll younger widows, for when their passions draw them away from Christ, they desire to marry
 #1498745 0 But | G1161 CONJ
 #1498746 1 refuse | G3868 V-PNM-2S
 #1498747 2 younger | G3501 A-APF-C
 #1498748 3 widows | G5503 N-APF
 #1498749 4 for | G1063 CONJ
 #1498750 5 when | G3752 CONJ
 #1498751 6 passions draw | G2691 V-AAS-3P
 #1498752 7 Christ | G5547 N-GSM-T party=divine
*#1498753 8 desire | G2309 V-PAI-3P
 #1498754 9 marry | G1060 V-PAN

## 2Ti 3:12 (2Tim.3.12)
Indeed, all who desire to live a godly life in Christ Jesus will be persecuted,
 #1500125 0 Indeed | G2532 CONJ unit "Indeed" x2 content_part
 #1500126 0 Indeed | G1161 CONJ unit "Indeed" x2 content_part
 #1500127 1 all | G3956 A-NPM
*#1500128 2 desire | G2309 V-PAP-NPM
 #1500129 3 live | G2198 V-PAN
 #1500130 4 godly | G2153 ADV
 #1500131 5 in | G1722 PREP
 #1500132 6 Christ | G5547 N-DSM-T party=divine
 #1500133 7 Jesus | G2424G N-DSM-P party=divine
 #1500134 8 persecuted | G1377 V-FPI-3P

## Mar 4:19 (Mark.4.19)
but the cares of the world and the deceitfulness of riches and the desires for other things enter in and choke the word, and it proves unfruitful.
 #1420469 0 but | G2532 CONJ
 #1420470 1 cares | G3308 N-NPF
 #1420471 2 world | G0165G N-GSM
 #1420472 3 and | G2532 CONJ
 #1420473 4 deceitfulness | G0539 N-NSF
 #1420474 5 riches | G4149 N-GSM
 #1420475 6 and | G2532 CONJ
*#1420476 7 desires | G1939 N-NPF
 #1420477 8 for | G4012 PREP
 #1420478 9 other | G3062 A-APN
 #1420479 10 enter in | G1531 V-PNP-NPF
 #1420480 11 choke | G4846 V-PAI-3P
 #1420481 12 word | G3056 N-ASM
 #1420482 13 and | G2532 CONJ
 #1420483 14 proves | G1096 V-PNI-3S
 #1420484 15 unfruitful | G0175 A-NSM

## Exo 15:9 (Exod.15.9)
The enemy said, ‘I will pursue, I will overtake, I will divide the spoil, my desire shall have its fill of them. I will draw my sword; my hand shall destroy them.’
 #1005414 0 enemy | H0341 HVqrmsa
 #1005415 1 said | H0559 HVqp3ms
 #1005416 2 pursue | H7291 HVqi1cs
 #1005417 3 overtake | H5381 HVhi1cs
 #1005418 4 divide | H2505A HVpi1cs
 #1005419 5 spoil | H7998 HNcmsa
*#1005420 6 desire | H5315L HNcfsc unit "desire" x2 head
 #1005421 6 them | H9038 HSp3mp unit "desire" x2 suffix
 #1005422 7 of them | H4390 HVqi3fs
 #1005423 8 I | H9020 HSp1bs
 #1005424 9 draw | H7324 HVhi1cs
 #1005425 10 sword | H2719 HNcfsc
 #1005426 11 my | H9020 HSp1bs
 #1005427 12 hand | H3027H HNcbsc unit "hand" x2 head
 #1005428 12 them | H9038 HSp3mp unit "hand" x2 suffix
 #1005429 13 destroy | H3423H HVhi3fs unit "destroy" x2 head
 #1005430 13 my | H9020 HSp1bs unit "destroy" x2 suffix

## Deu 12:20 (Deut.12.20)
“ When the Lord your God enlarges your territory, as he has promised you, and you say, ‘I will eat meat,’ because you crave meat, you may eat meat whenever you desire.
 #1068232 0 When | H3588A HTc
 #1068233 1 Lord | H3068G HNpt party=divine
 #1068234 2 God | H0430G HNcmpc party=divine
 #1068235 3 enlarges | H7337 HVhi3ms
 #1068236 4 territory | H1366H HNcmsc unit "territory" x3 content_part
 #1068237 4 your | H9021 HSp2ms unit "territory" x3 suffix
 #1068238 4 territory | H0853 HTo unit "territory" x3 content_part
 #1068239 5 as | H0834A HTr unit "as" x3 head
 #1068240 5 like/as | H9004 HR unit "as" x3 prefix
 #1068241 5 your | H9021 HSp2ms unit "as" x3 suffix
 #1068242 6 promised | H1696I HVpp3ms
 #1068243 7 say | H0559 HVqq2ms unit "say" x3 head
 #1068244 7 to/for | H9005 HR unit "say" x3 prefix
 #1068245 7 you | H9031 HSp2ms unit "say" x3 suffix
 #1068246 8 eat | H0398 HVqc1cs
 #1068247 9 meat | H1320 HNcmsa
 #1068248 10 because | H3588A HTc
 #1068249 11 crave | H5315L HNcfsc unit "crave" x2 content_part
 #1068250 11 crave | H0183 HVpi3fs unit "crave" x2 content_part
 #1068251 12 meat | H1320 HNcmsa
 #1068252 13 eat | H0398 HVqcc unit "eat" x3 head
 #1068253 13 to/for | H9005 HR unit "eat" x3 prefix
 #1068254 13 your | H9021 HSp2ms unit "eat" x3 suffix
 #1068255 14 meat | H1320 HNcmsa unit "meat" x3 content_part
 #1068256 14 your | H9021 HSp2ms unit "meat" x3 suffix
 #1068257 14 meat | H0398 HVqi2ms unit "meat" x3 content_part
 #1068258 15 whenever | H3605 HNcmsc unit "whenever" x2 head
 #1068259 15 in/on/with | H9003 HR unit "whenever" x2 prefix
 #1068260 16 you | H5315L HNcfsc
*#1068261 17 desire | H0185 HNcfsc

## Deu 14:26 (Deut.14.26)
and spend the money for whatever you desire — oxen or sheep or wine or strong drink, whatever your appetite craves. And you shall eat there before the Lord your God and rejoice, you and your household.
 #1068262 0 spend | H5414G HVqq2ms
 #1068263 1 money | H3701G HNcmsa unit "money" x2 head
 #1068264 1 [the] | H9009 HTd unit "money" x2 prefix
 #1068265 2 whatever | H3605 HNcmsa unit "whatever" x3 content_part
 #1068266 2 in/on/with | H9003 HR unit "whatever" x3 prefix
 #1068267 2 whatever | H0834A HTr unit "whatever" x3 content_part
 #1068268 3 you | H5315I HNcfsc
*#1068269 4 desire | H0183 HVpi3fs
 #1068270 5 oxen | H1241 HNcbsa unit "oxen" x3 head
 #1068271 5 in/on/with | H9003 HRd unit "oxen" x3 prefix
 #1068272 5 your | H9021 HSp2ms unit "oxen" x3 suffix
 #1068273 6 sheep | H6629G HNcbsa unit "sheep" x3 head
 #1068274 6 and | H9002 HC unit "sheep" x3 prefix
 #1068275 6 in/on/with | H9003 HRd unit "sheep" x3 prefix
 #1068276 7 wine | H3196 HNcmsa unit "wine" x3 head
 #1068277 7 and | H9002 HC unit "wine" x3 prefix
 #1068278 7 in/on/with | H9003 HRd unit "wine" x3 prefix
 #1068279 8 strong drink | H7941 HNcmsa unit "strong drink" x3 head
 #1068280 8 and | H9002 HC unit "strong drink" x3 prefix
 #1068281 8 in/on/with | H9003 HRd unit "strong drink" x3 prefix
 #1068282 9 whatever | H3605 HNcmsa unit "whatever" x4 content_part
 #1068283 9 and | H9002 HC unit "whatever" x4 prefix
 #1068284 9 in/on/with | H9003 HR unit "whatever" x4 prefix
 #1068285 9 whatever | H0834A HTr unit "whatever" x4 content_part
 #1068286 10 appetite | H5315L HNcfsc unit "appetite" x2 head
 #1068287 10 you | H9031 HSp2ms unit "appetite" x2 suffix
 #1068288 11 craves | H7592 HVqi3fs
 #1068289 12 you | H9021 HSp2ms
 #1068290 13 eat | H0398 HVqq2ms
 #1068291 14 there | H8033G HD
 #1068292 15 before | H6440G HNcmpc unit "before" x2 head
 #1068293 15 to/for | H9005 HR unit "before" x2 prefix
 #1068294 16 Lord | H3068G HNpt party=divine
 #1068295 17 God | H0430G HNcmpc party=divine
 #1068296 18 rejoice | H8055 HVqq2ms unit "rejoice" x2 head
 #1068297 18 your | H9021 HSp2ms unit "rejoice" x2 suffix
 #1068298 19 your | H9021 HSp2ms
 #1068299 20 household | H1004M HNcmsc unit "household" x3 content_part
 #1068300 20 and | H9002 HC unit "household" x3 prefix
 #1068301 20 household | H0859A HPp2ms unit "household" x3 content_part

## Deu 18:6 (Deut.18.6)
“And if a Levite comes from any of your towns out of all Israel, where he lives —and he may come when he desires — to the place that the Lord will choose,
 #1068302 0 if | H3588A HTc unit "if" x2 head
 #1068303 0 and | H9002 HC unit "if" x2 prefix
 #1068304 1 Levite | H3881 HNgmsa unit "Levite" x2 head
 #1068305 1 [the] | H9009 HTd unit "Levite" x2 prefix
 #1068306 2 comes | H0935G HVqi3ms
 #1068307 3 from | H9006 HR
 #1068308 4 any | H0259 HNcfsc
 #1068309 5 towns | H8179H HNcmpc
 #1068310 6 from | H9006 HR unit "of" x2 prefix
 #1068311 6 your | H9021 HSp2ms unit "of" x2 suffix
 #1068312 7 all | H3605 HNcmsc
 #1068313 8 Israel | H3478 HNpl
 #1068314 9 where | H0834A HTr
 #1068315 10 he | H1931 HPp3ms
 #1068316 11 lives | H1481A HVqrmsa
 #1068317 12 come | H0935G HVqq3ms unit "come" x2 content_part
 #1068318 12 come | H8033G HD unit "come" x2 content_part
*#1068319 13 desires | H3605 HNcmsc unit "desires" x4 content_part
 #1068320 13 in/on/with | H9003 HR unit "desires" x4 prefix
*#1068321 13 desires | H0185 HNcfsc unit "desires" x4 content_part
*#1068322 13 desires | H5315L HNcfsc unit "desires" x4 content_part
 #1068323 14 to | H0413 HR
 #1068324 15 place | H4725 HNcmsa unit "place" x3 head
 #1068325 15 [the] | H9009 HTd unit "place" x3 prefix
 #1068326 15 his | H9023 HSp3ms unit "place" x3 suffix
 #1068327 16 that | H0834A HTr
 #1068328 17 Lord | H3068G HNpt party=divine
 #1068329 18 choose | H0977 HVqi3ms

## Pro 13:2 (Prov.13.2)
From the fruit of his mouth a man eats what is good, but the desire of the treacherous is for violence.
 #1276600 0 From | H9006 HR
 #1276601 1 fruit | H6529 HNcmsc
 #1276602 2 mouth | H6310G HNcmsc
 #1276603 3 man | H0376G HNcmsa party=human
 #1276604 4 eats | H0398 HVqi3ms
 #1276605 5 good | H2896B HAamsa
*#1276606 6 desire | H5315L HNcfsc unit "desire" x2 head
 #1276607 6 and | H9002 HC unit "desire" x2 prefix
 #1276608 7 treacherous | H0898 HVqrmpa
 #1276609 8 violence | H2555 HNcmsa

## Song 6:12 (Song.6.12)
Before I was aware, my desire set me among the chariots of my kinsman, a prince.
 #1289199 0 Before | H3808 HTn NEGATOR
 #1289200 1 aware | H3045 HVqp1cs
*#1289201 2 desire | H5315L HNcfsc
 #1289202 3 set | H7760A HVqp3fs unit "set" x2 head
 #1289203 3 my | H9020 HSp1bs unit "set" x2 suffix
 #1289204 4 chariots | H4818 HNcfpc unit "chariots" x2 head
 #1289205 4 me | H9030 HSp1bs unit "chariots" x2 suffix
 #1289206 5 kinsman | H5993 HNpm party=human
 #1289207 6 prince | H5081H HNpm

## Isa 58:10 (Isa.58.10)
if you pour yourself out for the hungry and satisfy the desire of the afflicted, then shall your light rise in the darkness and your gloom be as the noonday.
 #1294106 0 pour | H6329 HVhj2ms
 #1294107 1 yourself | H5315I HNcfsc
 #1294108 2 hungry | H7457 HAamsa unit "hungry" x2 head
 #1294109 2 to/for | H9005 HRd unit "hungry" x2 prefix
 #1294110 3 satisfy | H7646 HVhi2ms
*#1294111 4 desire | H5315L HNcfsc unit "desire" x3 head
 #1294112 4 and | H9002 HC unit "desire" x3 prefix
 #1294113 4 your | H9021 HSp2ms unit "desire" x3 suffix
 #1294114 5 afflicted | H6031B HVNrfsa
 #1294115 6 light | H0216 HNcfsc
 #1294116 7 rise | H2224 HVqq3ms
 #1294117 8 darkness | H2822 HNcmsa unit "darkness" x2 head
 #1294118 8 in/on/with | H9003 HRd unit "darkness" x2 prefix
 #1294119 9 gloom | H0653 HNcfsc unit "gloom" x3 head
 #1294120 9 and | H9002 HC unit "gloom" x3 prefix
 #1294121 9 your | H9021 HSp2ms unit "gloom" x3 suffix
 #1294122 10 noonday | H6672A HNcmda unit "noonday" x3 head
 #1294123 10 like/as | H9004 HRd unit "noonday" x3 prefix
 #1294124 10 your | H9021 HSp2ms unit "noonday" x3 suffix

## Isa 58:11 (Isa.58.11)
And the Lord will guide you continually and satisfy your desire in scorched places and make your bones strong; and you shall be like a watered garden, like a spring of water, whose waters do not fail.
 #1294125 0 Lord | H3068G HNpt party=divine unit "Lord" x2 head
 #1294126 0 you | H9031 HSp2ms unit "Lord" x2 suffix
 #1294127 1 guide | H5148 HVqq3ms
 #1294128 2 continually | H8548 HNcmsa
 #1294129 3 satisfy | H7646 HVhq3ms
*#1294130 4 desire | H5315L HNcfsc
 #1294131 5 scorched places | H6710 HNcfpa unit "scorched places" x2 head
 #1294132 5 in/on/with | H9003 HR unit "scorched places" x2 prefix
 #1294133 6 bones | H6106G HNcfpc unit "bones" x3 head
 #1294134 6 and | H9002 HC unit "bones" x3 prefix
 #1294135 6 your | H9021 HSp2ms unit "bones" x3 suffix
 #1294136 7 strong | H2502B HVhi3ms unit "strong" x2 head
 #1294137 7 your | H9021 HSp2ms unit "strong" x2 suffix
 #1294138 8 watered | H7302 HAamsa
 #1294139 9 garden | H1588M HNcbsa unit "garden" x3 content_part
 #1294140 9 like/as | H9004 HR unit "garden" x3 prefix
 #1294141 9 garden | H1961 HVqq2ms unit "garden" x3 content_part
 #1294142 10 like | H9004 HR
 #1294143 11 spring | H4161 HNcmsc unit "spring" x2 head
 #1294144 11 and | H9002 HC unit "spring" x2 prefix
 #1294145 12 water | H4325G HNcmpa
 #1294146 13 whose | H0834A HTr
 #1294147 14 waters | H4325G HNcmpc unit "waters" x2 head
 #1294148 14 his | H9023 HSp3ms unit "waters" x2 suffix
 #1294149 15 not | H3808 HTn NEGATOR
 #1294150 16 fail | H3576 HVpi3mp

EXISTING OBSERVATIONS (nature evidence or unmarked) on this part's occurrences:
#14790 [prior-capture/statement/evidence, this run] What it does. "What if God, desiring to show his wrath and to make known his power, has endured with much patience vessels of wrath prepared for destruction, in order to make known the riches of his glory for vessels of mercy" (Rom 9:22–23).
    nodes here: #1474616 #1474618 #1474622 #1474626 #1474631 #1474622 #1474622 #1474622; 3 elsewhere
#15093 [prior-capture/statement/evidence, this run] Shown in an act: "I will sing to the Lord, for he has triumphed gloriously; the horse and his rider he has thrown into the sea" (Exo 15:1, 21); "In the greatness of your majesty you overthrow your adversaries" (15:7); The enemy's own rising is quoted in the same song: "I will pursue, I will overtake, I will divide the spoil, my desire shall have its fill of them" (15:9).
    nodes here: #1005414 #1005420; 11 elsewhere
#15179 [prior-capture/statement/evidence, this run] Evil and desire: "Why do you boast of evil, O mighty man? The steadfast love of God endures all the day" (Psa 52:1). The boast is answered by God's steadfast love; "the wicked boasts of the desires of his soul" (Psa 10:3). This is the verse before "In the pride of his face" (10:4, batch 2).
    nodes here: #1248499 #1248500 #1248502 #1248504 #1248504 #1248504; 3 elsewhere
#15882 [prior-capture/statement/evidence, this run] Soul: "my soul shall exult in my God" (Isa 61:10); "my soul will rejoice in the Lord" (Psa 35:9); "Gladden the soul of your servant" (Psa 86:4); "A desire fulfilled is sweet to the soul" (Pro 13:19).
    nodes here: #1275755 #1275757 #1275758 #1275758; 9 elsewhere
#15928 [prior-capture/statement/evidence, this run] Affliction and empathy: "You know the heart [nephesh] of a sojourner, for you were sojourners" (Exo 23:9); "if you pour yourself [nephesh] out for the hungry and satisfy the desire [nephesh] of the afflicted" (Isa 58:10) — one's own nephesh poured out to satisfy another's
    nodes here: #1294107 #1294110 #1294111 #1294114 #1294107 #1294107; 2 elsewhere
#16473 [prior-capture/statement/evidence, this run] The soul satisfied: "My soul will be satisfied as with fat and rich food" (Psa 63:5); "he satisfies the longing soul" (Psa 107:9); "if you pour yourself out for the hungry and satisfy the desire [*nephesh*] of the afflicted" (Isa 58:10) — pouring out one's own nephesh to satisfy another's; "satisfy your desire in scorched places" (Isa 58:11); "Out of the anguish of his soul he shall see and be satisfied" (Isa 53:11); "I will feast the soul of the priests" (Jer 31:14); "The afflicted shall eat and be satisfied … May your hearts live forever!" (Psa 22:26)
    nodes here: #1294107 #1294110 #1294111 #1294114 #1294129 #1294130 #1294107 #1294107; 18 elsewhere
#16610 [prior-capture/statement/evidence, this run] Soul: "who does not lift up his soul to what is false" (Psa 24:4); "whoever guards his soul will keep far from them [the crooked]" (Pro 22:5); "putting to death souls who should not die and keeping alive souls who should not live, by your lying" (Eze 13:19) — lies that kill and keep alive souls; "A truthful witness saves lives" (Pro 14:25); "the desire [*nephesh*] of the treacherous is for violence" (Pro 13:2)
    nodes here: #1276606 #1276608 #1276609; 21 elsewhere
#16620 [prior-capture/statement/evidence, this run] 4.6 ◆ Fringe: "not to hide yourself from your own flesh" (Isa 58:7) — kin as one's flesh; concealment as withdrawal of care; "for she is in bitter distress [*her soul is bitter*], and the Lord has hidden it from me" (2Ki 4:27) — the prophet not told of a soul's distress; "His greed [*nephesh*] is as wide as Sheol … wine is a traitor" (Hab 2:5); "those who do not confess the coming of Jesus Christ in the flesh. Such a one is the deceiver" (2Jo 7); "satisfy your desire [*nephesh*] in scorched places … like a spring of water, whose waters do not fail [*lie*]" (Isa 58:11); "Whom did you dread and fear, so that you lied, and did not … lay it to heart?" (Isa 57:11) — fear → lying → not laying to heart
    nodes here: #1294129 #1294130 #1294150; 18 elsewhere
#17038 [prior-capture/statement/evidence, this run] 1.10 Evil desire of the soul: "the great man utters the evil desire of his soul" (Mic 7:3); "The soul of the wicked desires evil" (Pro 21:10); "the wicked boasts of the desires of his soul, and the one greedy for gain … renounces the Lord" (Psa 10:3); "These have chosen their own ways, and their soul delights in their abominations" (Isa 66:3); "The Lord … thwarts the craving [*nephesh*] of the wicked" (Pro 10:3); "The soul of the sluggard craves and gets nothing" (Pro 13:4)
    nodes here: #1393513 #1393528 #1393529 #1393530 #1278338 #1278339 #1278340 #1278341 #1248499 #1248500 #1248502 #1248504 #1248505 #1248507 #1248508 #1278338 #1248504 #1248504 #1248504 #1248504 #1248504; 8 elsewhere
#17144 [prior-capture/statement/evidence, this run] To turn from evil is abhorrent to fools: "A desire fulfilled is sweet to the soul, but to turn away from evil is an abomination to fools" (Pro 13:19).
    nodes here: #1275755 #1275757 #1275758 #1275760 #1275762 #1275763 #1275765 #1275758 #1275758 #1275758 #1275758 #1275758
#17855 [prior-capture/statement/evidence, this run] At Psa 112:10 the wicked man sees the honour given the righteous, is angry, gnashes his teeth and melts away, and his desire perishes; the verse names no envy.
    nodes here: #1248432 #1248434 #1248439 #1248440
#17863 [prior-capture/statement/evidence, this run] At Rom 9:22-23 the will of God to show his wrath and make his power known stands with his long patience toward vessels of wrath, together in one question that begins What if.
    nodes here: #1474616 #1474618 #1474622 #1474626 #1474631 #1474622 #1474622 #1474622; 3 elsewhere
#17939 [prior-capture/statement/evidence, this run] The will set on godliness, and what it meets. *"Indeed, all who desire to live a godly life in Christ Jesus will be persecuted"* (2Ti 3:12). Paul has listed his "aim in life" and his sufferings (3:10–11).: Compare 1Ti 6:9, in 10.7: *"those who desire to be rich fall into temptation, into a snare"*. It is the same verb of wanting.; Wanting riches leads into a snare. Wanting godliness leads into persecution.
    nodes here: #1500128 #1500129; 2 elsewhere
#19923 [prior-capture/statement/evidence, this run] 3.5 Phili 1:22–25, in 10.7 *Life and death set before a person*, as a new bullet: > - A choice between two goods can stay open. *"Yet which I shall choose I cannot tell. I am hard pressed between the two. My desire is to depart and be with Christ, for that is far better. But to remain in the flesh is more necessary on your account"* (Philippians 1:22–24). Paul does not settle it by choosing. He goes on: *"Convinced of this, I know that I will remain and continue with you all"* (1:25).
    nodes here: #1494051 #1494055 #1494064 #1494064; 5 elsewhere
#19938 [prior-capture/statement/evidence, this run] Drawing a man to the place. A Levite in any town *"may come when he desires—to the place that the Lord will choose"* (18:6). The Hebrew is "with all the desire of his soul", the same words for desire and soul. He is of the tribe God chose *"to stand and minister"* (18:5), and he is given an equal share when he comes (18:8). His coming is left to that desire.
    nodes here: #1068321 #1068322 #1068329; 1 elsewhere
#20258 [prior-capture/statement/evidence, this run] Deuteronomy 18:6: "and he may come when he desires": Two choosings stand in the passage. First the tribe: *"For the Lord your God has chosen him out of all your tribes to stand and minister in the name of the Lord, him and his sons for all time"* (v5). Then the place: a Levite living in any town *"may come when he desires—to the place that the Lord will choose, and ministers in the name of the Lord his God, like all his fellow Levites"* (v6–7).; "When he desires" is literally "with all the desire of his soul": *kol* (all; H3605) with *ʾawwāh* (desire; H0185) and *nepeš* (*soul: appetite*; H5315L). It is the same desire of the soul that is given room for meat in Deu 12:20–21. Here it is turned toward the chosen place.; The Levite has no land: *"They shall have no inheritance among their brothers; the Lord is their inheritance, as he promised them"* (v2). The law secures his share when he comes: *"then he may have equal portions to eat"* (v8).
    nodes here: #1068247 #1068261 #1075497 #1068251 #1068255; 2 elsewhere
#20266 [prior-capture/statement/evidence, this run] Away from the place: the soul's desire for food, given room because the place is far (Deu 12:20–21)
    nodes here: #1068261 #1075497
#20476 [prior-capture/statement/evidence, this run] At Eph 2:3 the mind has wills of its own beside those of the flesh: the former life carried out what flesh and mind willed.
    nodes here: #1491911 #1491913 #1491916 #1491914 #1491911 #1491914
#20566 [prior-capture/statement/evidence, this run] *dianoia* | The mind given wholly to love God · the mind hostile · the mind darkened because of hardness of heart · the mind's desires, "children of wrath" · proud in the thoughts of their hearts · laws written on minds · minds prepared · a sincere mind stirred · understanding given | Mat 22:37; Mar 12:30; Luk 10:27 · Col 1:21 · Eph 4:18 · Eph 2:3 · Luk 1:51 · Heb 8:10; 10:16 · 1Pe 1:13 · 2Pe 3:1 · 1Jo 5:20 | Eph 4:18 states the causal direction: "darkened in their understanding … due to their hardness of heart." The heart's state changes the mind's character (S). Eph 2:3 links the mind's desires to wrath (anger strand)
    nodes here: #1491913 #1491916 #1491921; 27 elsewhere
#23749 [layer-2/pairing/evidence, this run] In Psa 10:3 desires (desire) stands right after boasts and is its object, the desires of his soul: what the wicked boasts of is his own craving.
    nodes here: #1248500 #1248501 #1248502 #1248503; traces #23683
#24163 [layer-2/pairing/evidence, this run] In Exo 15:9 'desire' (nephesh, H5315L) is the enemy's, which is to have its fill of them: it stands in the same boast as I will pursue and overtake.
    nodes here: #1005416 #1005420; traces #24108
#25098 [lexical/face/evidence, this run] Ecc 2:10: shaal (to ask) in the Qal perfect with eyes as its subject: what the eyes asked for the speaker did not keep from them; the asking is given to the eyes as the seat of craving, and the ESV renders it as desired.
    nodes here: #1284979
#25103 [lexical/term/evidence, this run] Rom 13:14, Gal 5:16, Gal 5:24 and 1Jo 2:16: epithymia (desire) as the desires belonging to the flesh: they are not to be gratified or provided for, and for those of Christ they are crucified with the passions.
    nodes here: #1475365 #1490612 #1490413 #1510189
#25105 [lexical/term/evidence, this run] Mar 4:19: epithymia (desire) in the plural, desires for other things, set beside the cares of the world and the deceit of riches: they enter in and choke the word, so it bears no fruit.
    nodes here: #1420476
#25109 [lexical/term/evidence, this run] Eph 2:3: thelema (will) in the plural as what was carried out, belonging to the flesh and to the mind: the former life was the doing of what flesh and mind willed; the ESV renders the plural of will as desires.
    nodes here: #1491913
#25119 [lexical/term/evidence, this run] Deu 18:6: avvah (desire) as a noun in construct with the soul: the Levite may come to the chosen place with the desire of his soul; his coming is left to his own wish, which the ESV renders when he desires.
    nodes here: #1068321
#25122 [lexical/face/evidence, this run] Deu 18:6: kol (the sum, entirety) in construct before avvah (desire): it gives the extent of the desire with which the Levite comes; it is a quantifier with no sense of desiring of its own.
    nodes here: #1068319
#25123 [lexical/data-error/evidence, this run] Deu 18:6: the English word desires is stored on kol (H3605, the sum), a quantifier, while the noun of desire in the clause is avvah (H0185); the surface is placed on a code that does not carry it.
    nodes here: #1068319
#25127 [lexical/term/evidence, this run] Deu 18:6: nephesh (soul: appetite) in construct after avvah (desire): the desire is that of his soul, the seat of the wish with which the Levite comes; the ESV folds soul and desire into the one word desires.
    nodes here: #1068322
#25128 [lexical/term/evidence, this run] Psa 10:3: taavah (desire) as a noun in construct with his soul: the wicked boasts of the desire of his soul, and the greedy man curses the Lord; the desire is a thing to boast of.
    nodes here: #1248502
#25130 [lexical/term/evidence, this run] 1Ti 2:8: boulomai (to will) in the present, first person, Paul as subject: his willed direction is that the men pray with holy hands lifted, free of anger and quarrelling.
    nodes here: #1498571
#25136 [lexical/term/evidence, this run] Phili 1:23 and 1Th 2:17: epithymia (desire) as a longing for the presence of another, to depart and be with Christ, or to see the church face to face; the longing is approved, and at 1Th 2:17 it is great.
    nodes here: #1494055 #1497263
#25147 [lexical/term/evidence, this run] 2Ti 3:12: thelo (to want) as a present participle with an infinitive of living a godly life in Christ: those who want this will be persecuted; the wanting meets opposition.
    nodes here: #1500128
#25149 [lexical/term/evidence, this run] 1Ti 5:11: thelo (to want) in the present with an infinitive of marrying: the younger widows come to want marriage once their passions pull them from Christ; the wanting follows the pull of the passions.
    nodes here: #1498753
#25152 [lexical/face/evidence, this run] Ecc 12:5: aviyonah (caper-berry, a stimulant of appetite) as a noun in a picture of old age: the caper-berry fails as man goes to his eternal home; the ESV renders the plant by its effect, desire, so the English hides the figure.
    nodes here: #1284867
#25154 [lexical/term/evidence, this run] Deu 14:26: avah (to desire) in the Piel imperfect, third person feminine, the soul as subject: the money of the tithe may buy what the soul desires, oxen, sheep, wine or strong drink, to be eaten with rejoicing before the Lord; the desire is allowed.
    nodes here: #1068269
#25176 [lexical/term/evidence, this run] Exo 15:9, Pro 13:2 and Mic 7:3: nephesh (soul: appetite) as an appetite for harm: the enemy says his appetite will have its fill of Israel, the appetite of the treacherous is for violence, and the great man speaks out the evil craving of his soul.
    nodes here: #1005420 #1276606 #1393530
#25177 [lexical/term/evidence, this run] Isa 58:10, Isa 58:11 and Jer 50:19: nephesh (soul: appetite) as an appetite that is satisfied: the hearer is to satisfy the appetite of the afflicted, the Lord will satisfy the appetite of the hearer in scorched places, and the appetite of Israel will be satisfied in its pasture.
    nodes here: #1294111 #1294130 #1319488
#25179 [lexical/term/evidence, this run] Song 6:12: nephesh (soul: appetite) as the subject that places the speaker among the chariots before she knew it; the soul acts ahead of awareness. I read the line as obscure, and the ESV desire as one reading of it.
    nodes here: #1289201
#25184 [lexical/term/evidence, this run] Pro 11:23 and Psa 112:10: taavah (desire) judged by where it ends: the desire of the righteous ends in good, and the desire of the wicked perishes as he melts away in anger.
    nodes here: #1276165 #1248439
#25197 [lexical/term/evidence, this run] Rom 9:22: thelo (to will) as a present participle with God as subject and infinitives of showing wrath and making power known; the willing stands beside his long patience with the vessels of wrath, in a question.
    nodes here: #1474616
#25210 [layer-1/group/evidence, this run] Wrong craving: desire set on what is forbidden or harmful, or desire named as belonging to the flesh, the eyes or the world; it holds in Deu 5:21, Pro 6:25, Pro 21:10, Psa 10:3, Exo 15:9, Gal 5:16, Jam 1:14, 1Jo 2:16, Col 3:5 and Jude 7.
    nodes here: #1248503 #1307342 #1491023 #1475365 #1490413 #1490612 #1510189 #1510192 #1510699 #1420476 #1454286 #1492999 #1499215 #1509573 #1512255 #1491913 #1278340 #1260330 #1248502 #1499203 #1506775 #1483259 #1495871 #1506396 #1506795 #1512352 #1071309 #1280166 #1280182 #1005420 #1276606 #1393530 #1281289 #1255199 #1509559; traces #25087 #25101 #25103 #25104 #25105 #25106 #25107 #25108 #25109 #25116 #25124 #25128 #25131 #25133 #25135 #25137 #25138 #25151 #25153 #25157 #25162 #25176 #25185 #25204 #25205
#25222 [layer-1/enrichment/evidence, this run] Wrong craving is borne out by G1939 epithymia, whose range sets coveting and lusting apart for contexts of sin, at Gal 5:16, Jam 1:14 and Col 3:5, by G1937 epithymeo at Gal 5:17 and Jam 4:2, by G1938 (one who desires) at 1Cor 10:6, and by H8378 taavah, whose range has a bad sense, at Psa 10:3. The Hebrew H0183 avah at Deu 5:21 and Pro 24:1 and H2530A chamad at Pro 6:25 are neutral in the lexicon and take their wrongness from the verse. G2307 thelema at Eph 2:3 and H5315L, H5315G nephesh at Exo 15:9 and Psa 35:25 give the bearer of the craving; G4561 sarx (flesh) at Jude 7 and H5921A (upon) at Psa 10:3 carry no sense of desiring in the lexicon.
    nodes here: #1005420 #1071309 #1248502 #1248503 #1255199 #1260330 #1276606 #1278340 #1280166 #1280182 #1281289 #1307342 #1393530 #1420476 #1454286 #1475365 #1483259 #1490413 #1490612 #1491023 #1491913 #1492999 #1495871 #1499203 #1499215 #1506396 #1506775 #1506795 #1509559 #1509573 #1510189 #1510192 #1510699 #1512255 #1512352; traces #25210
#25228 [layer-1/enrichment/evidence, this run] Own will is borne out by H7522 ratson, whose range names self-will, at Est 1:8, G2307 thelema (resolve, decision) at 1Cor 7:37, H0185 avvah (will, not necessarily evil) at Deu 18:6 and G2309 thelo at Mar 3:13 and Rev 11:6. H5315L and H5315J nephesh, with activity of the will in their range, give the soul as the one who wills at Jer 34:16, Song 6:12 and Pro 19:2. H0853, H1571 and H3605 are particles or quantifiers with no sense of willing.
    nodes here: #1068319 #1068321 #1068322 #1233824 #1280750 #1280751 #1289201 #1319422 #1319460 #1319461 #1425251 #1482997 #1516640; traces #25216
#25230 [layer-1/enrichment/evidence, this run] Appetite is borne out by H0183 avah, whose Piel range names craving food and drink, at Deu 14:26, Mic 7:1 and Pro 23:3, by H0185 avvah at Deu 12:15, G1937 epithymeo at Luk 16:21, and H0035 aviyonah, a caper-berry that stimulates desire, at Ecc 12:5, where the lexicon names a plant and the ESV its effect. H7592 shaal (to ask) at Ecc 2:10 and G2309 thelo at Luk 5:39 reach appetite through the verse, not the lexicon.
    nodes here: #1068261 #1068269 #1075497 #1079468 #1280139 #1280155 #1284867 #1284979 #1393833 #1430741 #1434191; traces #25218
#25235 [layer-2/face/evidence, this run] desire on H5315L nephesh (soul: appetite), the soul itself rendered as its desire, at Exo 15:9, Pro 13:2, Song 6:12, Isa 58:10, Isa 58:11, Jer 34:16, Jer 44:14 and Jer 50:19, where the English hides the noun soul; at Mic 7:3 the ESV keeps soul beside desire, so there the link of desire to nephesh hides nothing.
    nodes here: #1005420 #1276606 #1289201 #1294111 #1294130 #1319422 #1319460 #1319488 #1393530; traces #25210 #25211 #25216
#25244 [layer-2/face/evidence, this run] desire on H0035 aviyonah (caper-berry) at Ecc 12:5, the subject of a verb of failing in the picture of old age; the ESV renders the plant by its effect.
    nodes here: #1284867; traces #25218
#25248 [layer-2/face/evidence, this run] desire on G1014 boulomai, a verb of intending: the first person of Paul at 1Ti 2:8 and a participle with an infinitive of being rich at 1Ti 6:9.
    nodes here: #1498571 #1499203; traces #25208 #25210
#25250 [layer-2/face/evidence, this run] desire on G1939 epithymia, a noun: a longing for presence at Phili 1:23 and 1Th 2:17, qualified as evil at Col 3:5, and the own desire that conceives at Jam 1:14 and Jam 1:15.
    nodes here: #1494055 #1495871 #1497263 #1506396 #1506795; traces #25210 #25213
#25271 [layer-2/face/evidence, this run] desires on H0185 avvah at Deu 18:6, the noun of desire in construct with the soul, rendered by the ESV as a verb in a clause of when.
    nodes here: #1068321; traces #25216
#25272 [layer-2/face/evidence, this run] desires on H5315L nephesh (soul: appetite) at Deu 18:6, the owner of the desire, stored at the same position as avvah; the English hides the soul.
    nodes here: #1068322; traces #25216
#25274 [layer-2/face/evidence, this run] desires is also stored on a function word at the position of its content code: the quantifier H3605 kol at Deu 18:6, the relative particle H0834A at 2Sa 3:21 and 1Ki 11:37, and the preposition H5921A at Psa 10:3; these codes carry no meaning of desire.
    nodes here: #1068319 #1141086 #1163400 #1248503; traces #25210 #25211 #25216
#25277 [layer-2/face/evidence, this run] desires on H8378 taavah at Psa 10:3, a noun in construct with his soul as the object of boasting.
    nodes here: #1248502; traces #25210
#25282 [layer-2/face/evidence, this run] desires on G1939 epithymia, a plural or collective noun qualified by its owner or its kind: of the flesh at Rom 13:14, Gal 5:16, Gal 5:24 and 1Jo 2:16, of the eyes and the world at 1Jo 2:16 and 1Jo 2:17, of the devil at Joh 8:44, deceitful or harmful at Eph 4:22 and 1Ti 6:9, own at 2Pe 3:3 and Jude 16, and for other things at Mar 4:19.
    nodes here: #1420476 #1454286 #1475365 #1490612 #1490413 #1492999 #1499215 #1509573 #1510189 #1510192 #1510699 #1512255; traces #25210
#25284 [layer-2/face/evidence, this run] desires on G2307 thelema (will) at Eph 2:3, a plural noun with the flesh and the mind as owners; the ESV renders the plural of will as desires.
    nodes here: #1491913; traces #25210
#25300 [layer-2/pairing/evidence, this run] A restrictive particle and an adjective state where the desire ends, in good, at Pro 11:23.
    nodes here: #1276165 #1276167 #1276168; traces #25211
#25304 [layer-2/pairing/evidence, this run] At Song 6:12 a negator of knowing stands before the clause in which the soul acts, placing the act before awareness.
    nodes here: #1289201 #1289199; traces #25216
#25310 [layer-2/pairing/evidence, this run] A negator reaches the providing for or gratifying of the desires of the flesh: Rom 13:14 and Gal 5:16.
    nodes here: #1475365 #1490612 #1475361 #1490609 #1490610; traces #25210
#25332 [layer-2/pairing/evidence, this run] At Pro 13:19 abomination stands seven words after desire, in the second half of the proverb: the desire fulfilled is set against turning from evil, which is an abomination to fools.
    nodes here: #1275755 #1275763; traces #25211
#25333 [layer-2/pairing/evidence, this run] At Rom 9:22 wrath is the object of the willing of God, two words after desiring, and stands again in vessels of wrath.
    nodes here: #1474616 #1474618 #1474628; traces #25209
#25334 [layer-2/pairing/evidence, this run] At Psa 112:10 the anger of the wicked man stands five words before desire, in the same verse that says his desire will perish.
    nodes here: #1248439 #1248434; traces #25211
#25335 [layer-2/pairing/evidence, this run] At Pro 11:23 wrath stands at the end of the second half, the end of the expectation of the wicked, set against the desire of the righteous that ends in good.
    nodes here: #1276165 #1276171; traces #25211
#25336 [layer-2/pairing/evidence, this run] At Eph 2:3 wrath follows the carrying out of the desires of flesh and mind: those who did so were by nature children of wrath.
    nodes here: #1491913 #1491921; traces #25210
#25337 [layer-2/pairing/evidence, this run] At 1Ti 2:8 anger is excluded from the prayer Paul desires: the men are to pray without anger or quarreling.
    nodes here: #1498571 #1498582; traces #25208
#25341 [layer-2/pairing/evidence, this run] At Mic 7:3 ask stands five words before desire, in the clause before it: the asking of the rulers and the uttered desire of the great man are joined in one sentence of their joint work.
    nodes here: #1393530 #1393522; traces #25210
#25346 [layer-2/pairing/evidence, this run] At Psa 10:3 gain stands three words after desires: the wicked boasts of his desires and the one greedy for gain curses the Lord, in parallel lines.
    nodes here: #1248502 #1248503 #1248507; traces #25210
#25352 [layer-2/pairing/evidence, this run] At Psa 10:3 boasts stands directly before desires: the desires of the soul are what the wicked boasts of.
    nodes here: #1248502 #1248503 #1248500 #1248501; traces #25210
#25362 [layer-2/pairing/evidence, this run] At Mar 4:19 cares stands six words before desires, both in one list of what enters in and chokes the word, with the deceit of riches between them.
    nodes here: #1420476 #1420470; traces #25210
#25374 [layer-2/pairing/evidence, this run] At Mic 7:3 judge stands six words before desire: the judge who asks a bribe and the great man who utters his desire act together.
    nodes here: #1393530 #1393519; traces #25210
#25378 [layer-2/pairing/evidence, this run] A word of lasting time stands after desire as the end that follows: the eternal home at Ecc 12:5 and the eternal fire at Jude 7, each five words after.
    nodes here: #1284867 #1512352 #1284874 #1512357; traces #25210 #25218
#25383 [layer-2/pairing/evidence, this run] At Mar 4:19 deceitfulness stands three words before desires, in one list of what chokes the word.
    nodes here: #1420476 #1420473; traces #25210
#25388 [layer-2/pairing/evidence, this run] A word of pleasure or enjoying stands after desire: pleasure found in toil after what the eyes desired is not withheld at Ecc 2:10, and the power to enjoy withheld after the desires are met at Ecc 6:2.
    nodes here: #1284979 #1287506 #1284992 #1284995 #1287513; traces #25211 #25218
#25394 [layer-2/pairing/evidence, this run] At Ecc 12:5 going stands four words after desire: the failing of desire comes as man goes to his eternal home.
    nodes here: #1284867 #1284873; traces #25218
#25395 [layer-2/pairing/evidence, this run] At Phili 1:23 depart stands two words after desire as its content: the infinitive of departing names what the longing is set on, beside being with Christ.
    nodes here: #1494055 #1494057; traces #25213
#25397 [layer-2/pairing/evidence, this run] A word of destroying or violence stands after desire as what the desire is set on: destroy follows seven words after at Exo 15:9, and violence two words after at Pro 13:2, naming the aim of the appetite.
    nodes here: #1005420 #1276606 #1005429 #1276609; traces #25210
#25399 [layer-2/pairing/evidence, this run] At Psa 112:10 perish stands two words after desire with the desire as its subject: the desire of the wicked is what perishes.
    nodes here: #1248439 #1248441; traces #25211
#25408 [layer-2/pairing/evidence, this run] At Rom 9:22 endured and patience stand seven and ten words after desiring: God who desires to show his wrath is said to have endured with much patience.
    nodes here: #1474616 #1474623 #1474626; traces #25209
#25414 [layer-2/pairing/evidence, this run] Wicked names the owner of the desire, in construct with it or as its subject: Psa 10:3, Psa 112:10, Psa 140:8 and Pro 21:10.
    nodes here: #1248502 #1248503 #1248439 #1260330 #1278340 #1248499 #1248432 #1248440 #1260331 #1278339; traces #25210 #25211
#25422 [layer-2/pairing/evidence, this run] At Pro 13:2 treacherous stands directly after desire as its owner, in the second half of the proverb.
    nodes here: #1276606 #1276608; traces #25210
#25425 [layer-2/pairing/evidence, this run] At Ecc 12:5 afraid and terrors stand nine and six words before desire, in the same picture of old age in which desire fails.
    nodes here: #1284867 #1284853 #1284857; traces #25218
#25428 [layer-2/pairing/evidence, this run] At Pro 13:19 fools stands eight words after desire, at the end of the second half, naming those to whom turning from evil is an abomination.
    nodes here: #1275755 #1275765; traces #25211
#25437 [layer-2/pairing/evidence, this run] At Deu 14:26 rejoice stands fourteen words after desire: the eating of what the soul desires before the Lord ends in rejoicing with the household.
    nodes here: #1068269 #1068296; traces #25218
#25438 [layer-2/pairing/evidence, this run] A word of holiness or godliness stands after desire, naming the manner of what is desired: holy hands at 1Ti 2:8, eight words after, and a godly life at 2Ti 3:12, two words after.
    nodes here: #1498571 #1500128 #1498579 #1500130; traces #25208 #25215
#25442 [layer-2/pairing/evidence, this run] Greedy or covetousness stands two words after desire: in the parallel line of Psa 10:3, and next in the list of what is earthly at Col 3:5.
    nodes here: #1248502 #1248503 #1495871 #1248505 #1495873; traces #25210
#25455 [layer-2/pairing/evidence, this run] At Eph 2:3 mind stands three words after desires, beside the flesh, as an owner of the desires carried out.
    nodes here: #1491913 #1491916; traces #25210
#25479 [layer-2/pairing/evidence, this run] At Rom 9:22 known stands four words after desiring: God desires to make his power known.
    nodes here: #1474616 #1474620; traces #25209
#25482 [layer-2/pairing/evidence, this run] At Ecc 2:10 toil stands ten and fifteen words after desired: the pleasure found in toil and its reward follow the eyes being given what they desired.
    nodes here: #1284979 #1284999 #1285009; traces #25218
#25484 [layer-2/pairing/evidence, this run] At Ecc 12:5 mourners stands seven words after desire, in the scene that follows the failing of desire and the going to the eternal home.
    nodes here: #1284867 #1284877; traces #25218
#25487 [layer-2/pairing/evidence, this run] Live (H1481A, to sojourn) names where the one who desires dwells or would dwell: the town the Levite leaves when he desires at Deu 18:6, the place the remnant desire to go to live at Jer 42:22, and Egypt where they have come to live at Jer 44:14.
    nodes here: #1068319 #1068321 #1068322 #1335685 #1319460 #1319461 #1068316 #1335688 #1319444; traces #25208 #25216
#25488 [layer-2/pairing/evidence, this run] At Eph 2:3 lived stands six words before desires: the former life lived in the passions of the flesh is the setting of carrying out its desires.
    nodes here: #1491913 #1491907; traces #25210
#25489 [layer-2/pairing/evidence, this run] At 2Ti 3:12 live stands directly after desire as its infinitive, with a godly life in Christ Jesus as what is desired.
    nodes here: #1500128 #1500129; traces #25215
#25500 [layer-2/pairing/evidence, this run] At Deu 12:20 enlarges stands fourteen words before desire: the enlarging of territory by the Lord is the occasion of eating meat as one desires.
    nodes here: #1068261 #1068235; traces #25218
#25505 [layer-2/pairing/evidence, this run] At Isa 58:11 strong stands three words after desire: the Lord who satisfies the desire makes the bones strong.
    nodes here: #1294130 #1294136; traces #25211
#25513 [layer-2/pairing/evidence, this run] Hunger or thirst stands in parallel with desire, two words before it: the hungry beside the desire of the afflicted at Isa 58:10, and the thirsty beside the one who desires at Rev 22:17.
    nodes here: #1294111 #1514898 #1294108 #1514896; traces #25211 #25214
#25525 [layer-2/pairing/evidence, this run] A promise of God stands before the desire word as its ground: promised eleven words before at Deu 12:20, and the promises thirteen words before at 2Pe 1:4.
    nodes here: #1068261 #1509559 #1068242 #1509546; traces #25210 #25218
#25529 [layer-2/pairing/evidence, this run] At 1Ti 2:8 quarreling stands thirteen words after desire, excluded with anger from the prayer Paul desires.
    nodes here: #1498571 #1498584; traces #25208
#25539 [layer-2/pairing/evidence, this run] At 1Ti 5:11 refuse stands seven words before desire: the younger widows are refused enrolment because their desire to marry draws them away.
    nodes here: #1498753 #1498746; traces #25208
#25540 [layer-2/pairing/evidence, this run] At Ecc 2:10 keep and kept stand two and three words after desired, negated: nothing the eyes desired was kept from them.
    nodes here: #1284979 #1284982 #1284983; traces #25218
#25546 [layer-2/pairing/evidence, this run] At Ecc 2:10 reward stands twelve words after desired, naming what the toil yielded after the eyes were given what they desired.
    nodes here: #1284979 #1285001 #1285003; traces #25218
#25581 [layer-2/pairing/evidence, this run] At Pro 13:19 sweet stands two words after desire as what the fulfilled desire is to the soul.
    nodes here: #1275755 #1275757; traces #25211
#25588 [layer-2/pairing/evidence, this run] A verb of pursuing or striving stands two to four words before desire, the act the desire drives: the enemy who will pursue at Exo 15:9, Sodom that pursued other flesh at Jude 7 (stored on two codes), and the apostles who endeavored with great desire at 1Th 2:17.
    nodes here: #1005420 #1512352 #1497263 #1005416 #1512349 #1512350 #1497259; traces #25210 #25213
#25590 [layer-2/pairing/evidence, this run] At Ecc 12:5 fails stands directly after desire with the desire as its subject.
    nodes here: #1284867 #1284869; traces #25218
#25594 [layer-2/pairing/evidence, this run] At 1Ti 2:8 pray stands six words after desire as what Paul desires the men to do.
    nodes here: #1498571 #1498577; traces #25208
#25597 [layer-2/pairing/evidence, this run] At Isa 58:11 guide stands three words before desire: the Lord who guides is the one who satisfies the desire.
    nodes here: #1294130 #1294127; traces #25211
#25602 [layer-2/pairing/evidence, this run] At Phili 1:23 hard pressed stands four words before desire: Paul is pressed between two goods, of which the desire to depart is one.
    nodes here: #1494055 #1494051; traces #25213
#25606 [layer-2/pairing/evidence, this run] At Pro 13:19 turn away stands four words after desire, in the second half: turning from evil is set against the desire fulfilled.
    nodes here: #1275755 #1275760; traces #25211
#25611 [layer-2/pairing/evidence, this run] At Mic 7:3 utters stands two words before desire: the evil desire of the soul is spoken out by the great man.
    nodes here: #1393530 #1393528; traces #25210
#25613 [layer-2/pairing/evidence, this run] At Pro 11:23 expectation stands four words after desire, in the second half: the expectation of the wicked is set against the desire of the righteous.
    nodes here: #1276165 #1276169; traces #25211
#26347 [layer-1/group/evidence, this run] Desire as a wish to do or to attain a named thing, the thing given by the verb that follows: God wishes to show his wrath (Rom 9:22), widows wish to marry (1Ti 5:11), some wish to live a godly life (2Ti 3:12), people wish to see (Luk 8:20, Luk 10:24), some wish to be under the law (Gal 4:21) or to be teachers (1Ti 1:7), others wish the readers circumcised (Gal 6:13) and Paul wishes that men pray (1Ti 2:8); the sense is a wish aimed at an act or a state, whoever holds it.
    nodes here: #1474616 #1498753 #1500128 #1490488 #1431099 #1431409 #1490579 #1498825 #1498571 #1462070 #1488155 #1435785 #1438515 #1335685
#26350 [layer-1/group/evidence, this run] Desire as a longing for another's presence, set against another good: Paul longs to leave this life and be in the company of Christ (Phi 1:23), while he is pressed between the two.
    nodes here: #1494055
#26353 [layer-1/enrichment/evidence, this run] G2309, head to will/desire, carries the verb in thirteen verses, G1014, head to plan, the desire of 1Ti 2:8 and Act 22:30, and H2654A, head to delight in, the desire to go of Jer 42:22; the heads name willing, planning and delight, and that the sense is a wish aimed at an act is read from the infinitive that follows.
    nodes here: #1474616 #1498753 #1500128 #1490488 #1431099 #1431409 #1490579 #1498825 #1498571 #1462070 #1488155 #1435785 #1438515 #1335685; traces #26347
#26356 [layer-1/enrichment/evidence, this run] G1939, head desire, bears the noun in Phi 1:23; the head names desire and the longing for presence is read from the verse.
    nodes here: #1494055; traces #26350
