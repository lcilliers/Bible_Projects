# read2 packet: desire / desire; desired; desires; desiring; desirous -- step 2.1 (what stands with the subgroup's words in each verse, read from the stored structure) -- part 2 of 8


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
## Jer 34:16 (Jer.34.16)
but then you turned around and profaned my name when each of you took back his male and female slaves, whom you had set free according to their desire, and you brought them into subjection to be your slaves.
 #1319404 0 turned around | H7725I HVqw2mp
 #1319405 1 profaned | H2490H HVpw2mp
 #1319406 2 name | H8034 HNcmsc unit "name" x2 content_part
 #1319407 2 name | H0853 HTo unit "name" x2 content_part
 #1319408 3 you | H0376I HNcmsa
 #1319409 4 took back | H7725H HVhw2mp unit "took back" x2 head
 #1319410 4 my | H9020 HSp1bs unit "took back" x2 suffix
 #1319411 5 male | H0376I HNcmsa unit "male" x3 head
 #1319412 5 and | H9002 HC unit "male" x3 prefix
 #1319413 5 his | H9023 HSp3ms unit "male" x3 suffix
 #1319414 6 female | H8198 HNcfsc unit "female" x2 content_part
 #1319415 6 female | H0853 HTo unit "female" x2 content_part
 #1319416 7 slaves | H5650 HNcmsc party=human unit "slaves" x2 content_part
 #1319417 7 slaves | H0853 HTo unit "slaves" x2 content_part
 #1319418 8 whom | H0834A HTr unit "whom" x2 head
 #1319419 8 his | H9023 HSp3ms unit "whom" x2 suffix
 #1319420 9 set | H7971H HVpp2mp
 #1319421 10 free | H2670 HAampa
*#1319422 11 desire | H5315L HNcfsc unit "desire" x2 head
 #1319423 11 to/for | H9005 HR unit "desire" x2 prefix
 #1319424 12 subjection | H3533 HVqw2mp unit "subjection" x2 head
 #1319425 12 their | H9028 HSp3mp unit "subjection" x2 suffix
 #1319426 13 to | H9005 HR
 #1319427 14 be | H1961 HVqcc
 #1319428 15 slaves | H5650 HNcmpa party=human unit "slaves" x9 content_part
 #1319429 15 to/for | H9005 HRd unit "slaves" x9 prefix
 #1319430 15 slaves | H0853 HTo unit "slaves" x9 content_part
 #1319431 15 them | H9038 HSp3mp unit "slaves" x9 suffix
 #1319432 15 to/for | H9005 HR unit "slaves" x9 prefix
 #1319433 15 to/for | H9005 HR unit "slaves" x9 prefix
 #1319434 15 you | H9036 HSp2mp unit "slaves" x9 suffix
 #1319435 15 slaves | H8198 HNcfpa unit "slaves" x9 content_part
 #1319436 15 and | H9002 HC unit "slaves" x9 prefix

## Jer 44:14 (Jer.44.14)
so that none of the remnant of Judah who have come to live in the land of Egypt shall escape or survive or return to the land of Judah, to which they desire to return to dwell there. For they shall not return, except some fugitives.”
 #1319437 0 none | H3808 HTn NEGATOR unit "none" x2 head
 #1319438 0 and | H9002 HC unit "none" x2 prefix
 #1319439 1 remnant | H7611 HNcfsc unit "remnant" x2 head
 #1319440 1 to/for | H9005 HR unit "remnant" x2 prefix
 #1319441 2 Judah | H3063G HNpl
 #1319442 3 come | H0935G HVqrmpa unit "come" x2 head
 #1319443 3 [the] | H9009 HTd unit "come" x2 prefix
 #1319444 4 live | H1481A HVqcc unit "live" x2 head
 #1319445 4 to/for | H9005 HR unit "live" x2 prefix
 #1319446 5 land | H0776G HNcfsc unit "land" x2 head
 #1319447 5 in/on/with | H9003 HR unit "land" x2 prefix
 #1319448 6 Egypt | H4714G HNpl
 #1319449 7 escape | H6412A HNcmsa
 #1319450 8 survive | H8300 HNcmsa unit "survive" x2 head
 #1319451 8 and | H9002 HC unit "survive" x2 prefix
 #1319452 9 or | H9005 HR
 #1319453 10 return | H7725G HVqcc unit "return" x2 head
 #1319454 10 and | H9002 HC unit "return" x2 prefix
 #1319455 11 land | H0776G HNcfsc
 #1319456 12 Judah | H3063G HNpl
 #1319457 13 which | H0834A HTr
 #1319458 14 they | H5375O HVprmpa unit "they" x2 content_part
 #1319459 14 they | H1992 HPp3mp unit "they" x2 content_part
*#1319460 15 desire | H5315L HNcfsc unit "desire" x2 content_part
*#1319461 15 desire | H0853 HTo unit "desire" x2 content_part
 #1319462 16 return | H7725G HVqcc unit "return" x3 head
 #1319463 16 to/for | H9005 HR unit "return" x3 prefix
 #1319464 16 their | H9028 HSp3mp unit "return" x3 suffix
 #1319465 17 dwell | H3427 HVqcc unit "dwell" x2 head
 #1319466 17 to/for | H9005 HR unit "dwell" x2 prefix
 #1319467 18 there | H8033G HD
 #1319468 19 For | H3588A HTc unit "For" x2 content_part
 #1319469 19 For | H8033G HD unit "For" x2 content_part
 #1319470 20 not | H3808 HTn NEGATOR
 #1319471 21 return | H7725G HVqi3mp
 #1319472 22 except | H3588B HTc unit "except" x2 content_part
 #1319473 22 except | H0518B HTc unit "except" x2 content_part
 #1319474 23 fugitives | H6412B HNcmpa unit "fugitives" x2 content_part
 #1319475 23 fugitives | H1961 HVqi3ms unit "fugitives" x2 content_part

## Jer 50:19 (Jer.50.19)
I will restore Israel to his pasture, and he shall feed on Carmel and in Bashan, and his desire shall be satisfied on the hills of Ephraim and in Gilead.
 #1319476 0 restore | H7725H HVpq1cs
 #1319477 1 Israel | H3478 HNpl unit "Israel" x2 content_part
 #1319478 1 Israel | H0853 HTo unit "Israel" x2 content_part
 #1319479 2 to | H0413 HR
 #1319480 3 pasture | H5116A HNcmsc
 #1319481 4 he | H9023 HSp3ms
 #1319482 5 feed | H7462B HVqq3ms
 #1319483 6 Carmel | H3760G HNpl unit "Carmel" x2 head
 #1319484 6 [the] | H9009 HTd unit "Carmel" x2 prefix
 #1319485 7 Bashan | H1316 HNpl unit "Bashan" x3 head
 #1319486 7 and | H9002 HC unit "Bashan" x3 prefix
 #1319487 7 [the] | H9009 HTd unit "Bashan" x3 prefix
*#1319488 8 desire | H5315L HNcfsc unit "desire" x2 head
 #1319489 8 his | H9023 HSp3ms unit "desire" x2 suffix
 #1319490 9 satisfied | H7646 HVqi3fs
 #1319491 10 hills | H2022G HNcmsc unit "hills" x3 head
 #1319492 10 and | H9002 HC unit "hills" x3 prefix
 #1319493 10 in/on/with | H9003 HR unit "hills" x3 prefix
 #1319494 11 Ephraim | H0669G HNpm party=human
 #1319495 12 Gilead | H1568G HNpl unit "Gilead" x3 head
 #1319496 12 and | H9002 HC unit "Gilead" x3 prefix
 #1319497 12 [the] | H9009 HTd unit "Gilead" x3 prefix

## Eze 24:25 (Ezek.24.25)
“As for you, son of man, surely on the day when I take from them their stronghold, their joy and glory, the delight of their eyes and their soul’s desire, and also their sons and daughters,
 #1351925 0 you | H0859A HPp2ms
 #1351926 1 son | H1121A HNcmsc unit "son" x2 head
 #1351927 1 and | H9002 HC unit "son" x2 prefix
 #1351928 2 man | H0120G HNcmsa party=human
 #1351929 3 surely | H3808 HTn NEGATOR unit "surely" x2 head
 #1351930 3 [¿] | H9008 HTi unit "surely" x2 prefix
 #1351931 4 day | H3117G HNcmsc unit "day" x2 head
 #1351932 4 in/on/with | H9003 HR unit "day" x2 prefix
 #1351933 5 take | H3947G HVqcc
 #1351934 6 from | H9006 HR unit "from" x2 prefix
 #1351935 6 I | H9040 HSp1bs unit "from" x2 suffix
 #1351936 7 stronghold | H4581 HNcmsc unit "stronghold" x3 content_part
 #1351937 7 them | H9038 HSp3mp unit "stronghold" x3 suffix
 #1351938 7 stronghold | H0853 HTo unit "stronghold" x3 content_part
 #1351939 8 joy | H4885 HNcmsc unit "joy" x2 head
 #1351940 8 their | H9028 HSp3mp unit "joy" x2 suffix
 #1351941 9 glory | H8597 HNcfsc
 #1351942 10 delight | H4261 HNcmsc unit "delight" x3 content_part
 #1351943 10 their | H9028 HSp3mp unit "delight" x3 suffix
 #1351944 10 delight | H0853 HTo unit "delight" x3 content_part
 #1351945 11 eyes | H5869A HNcfdc
 #1351946 12 soul’s | H5315L HNcfsc
*#1351947 13 desire | H4853A HNcmsc unit "desire" x4 content_part
 #1351948 13 their | H9028 HSp3mp unit "desire" x4 suffix
*#1351949 13 desire | H0853 HTo unit "desire" x4 content_part
 #1351950 13 and | H9002 HC unit "desire" x4 prefix
 #1351951 14 sons | H1121A HNcmpc unit "sons" x2 head
 #1351952 14 their | H9028 HSp3mp unit "sons" x2 suffix
 #1351953 15 daughters | H1323G HNcfpc unit "daughters" x4 head
 #1351954 15 and | H9002 HC unit "daughters" x4 prefix
 #1351955 15 their | H9028 HSp3mp unit "daughters" x4 suffix
 #1351956 15 their | H9028 HSp3mp unit "daughters" x4 suffix

## Mic 7:1 (Mic.7.1)
Woe is me! For I have become as when the summer fruit has been gathered, as when the grapes have been gleaned: there is no cluster to eat, no first-ripe fig that my soul desires.
 #1393815 0 Woe | H0480 HTj
 #1393816 1 summer fruit | H7019 HNcmsa
 #1393817 2 gathered | H0625 HNcmpc unit "gathered" x6 content_part
 #1393818 2 like/as | H9004 HR unit "gathered" x6 prefix
 #1393819 2 to/for | H9005 HR unit "gathered" x6 prefix
 #1393820 2 me | H9030 HSp1bs unit "gathered" x6 suffix
 #1393821 2 gathered | H3588A HTc unit "gathered" x6 content_part
 #1393822 2 gathered | H1961 HVqp1cs unit "gathered" x6 content_part
 #1393823 3 grapes | H1210 HNcmsa
 #1393824 4 gleaned | H5955 HNcfpc unit "gleaned" x2 head
 #1393825 4 like/as | H9004 HR unit "gleaned" x2 prefix
 #1393826 5 no | H0369 HNcmsc
 #1393827 6 cluster | H0811 HNcmsa
 #1393828 7 eat | H0398 HVqcc unit "eat" x2 head
 #1393829 7 to/for | H9005 HR unit "eat" x2 prefix
 #1393830 8 first-ripe fig | H1063 HNcfsa
 #1393831 9 my | H9020 HSp1bs
 #1393832 10 soul | H5315L HNcfsc
*#1393833 11 desires | H0183 HVpp3fs

## Amo 5:18 (Amos.5.18)
Woe to you who desire the day of the Lord! Why would you have the day of the Lord? It is darkness, and not light,
 #1389643 0 Woe | H1945 HTj
*#1389644 1 who desire | H0183 HVtrmpa unit "who desire" x2 head
 #1389645 1 [the] | H9009 HTd unit "who desire" x2 prefix
 #1389646 2 day | H3117G HNcmsc unit "day" x2 content_part
 #1389647 2 day | H0853 HTo unit "day" x2 content_part
 #1389648 3 Lord | H3068G HNpt party=divine
 #1389649 4 Why | H4100 HPi unit "Why" x2 head
 #1389650 4 to/for | H9005 HR unit "Why" x2 prefix
 #1389651 5 would | H2088 HTm
 #1389652 6 day | H3117G HNcmsc unit "day" x3 head
 #1389653 6 to/for | H9005 HR unit "day" x3 prefix
 #1389654 6 you | H9036 HSp2mp unit "day" x3 suffix
 #1389655 7 Lord | H3068G HNpt party=divine
 #1389656 8 It | H1931 HPp3ms
 #1389657 9 darkness | H2822 HNcmsa
 #1389658 10 not | H3808 HTn NEGATOR unit "not" x2 head
 #1389659 10 and | H9002 HC unit "not" x2 prefix
 #1389660 11 light | H0216 HNcfsa

## 1Jo 2:16 (1John.2.16)
For all that is in the world — the desires of the flesh and the desires of the eyes and pride of life — is not from the Father but is from the world.
 #1510185 0 For | G3754H CONJ
 #1510186 1 all | G3956 A-NSN
 #1510187 2 in | G1722 PREP
 #1510188 3 world | G2889 N-DSM
*#1510189 4 desires | G1939 N-NSF
 #1510190 5 flesh | G4561 N-GSF
 #1510191 6 and | G2532 CONJ
*#1510192 7 desires | G1939 N-NSF
 #1510193 8 eyes | G3788 N-GPM
 #1510194 9 and | G2532 CONJ
 #1510195 10 pride | G0212 N-NSF
 #1510196 11 life | G0979 N-GSM
 #1510197 12 is | G1510 V-PAI-3S
 #1510198 13 not | G3756 PRT-N NEGATOR
 #1510199 14 from | G1537 PREP
 #1510200 15 Father | G3962 N-GSM-T
 #1510201 16 but | G0235 CONJ
 #1510202 17 is | G1510 V-PAI-3S
 #1510203 18 from | G1537 PREP
 #1510204 19 world | G2889 N-GSM

## Gal 6:13 (Gal.6.13)
For even those who are circumcised do not themselves keep the law, but they desire to have you circumcised that they may boast in your flesh.
 #1490481 0 For | G1063 CONJ
 #1490482 1 circumcised | G4059 V-PPP-NPM
 #1490483 2 not | G3761 CONJ-N NEGATOR
 #1490484 3 themselves | G0846 P-NPM
 #1490485 4 keep | G5442G V-PAI-3P
 #1490486 5 law | G3551 N-ASM
 #1490487 6 but | G0235 CONJ
*#1490488 7 desire | G2309 V-PAI-3P
 #1490489 8 you | G5209 P-2AP
 #1490490 9 circumcised | G4059 V-PPN
 #1490491 10 that | G2443 CONJ
 #1490492 11 boast | G2744 V-ADS-3P
 #1490493 12 in | G1722 PREP
 #1490494 13 your | G5212 A-DSF
 #1490495 14 flesh | G4561 N-DSF

## Mat 15:28 (Matt.15.28)
Then Jesus answered her, “ O woman, great is your faith! Let it be done for you as you desire.” And her daughter was healed instantly.
 #1407322 0 Then | G5119 ADV
 #1407323 1 Jesus | G2424G N-NSM-P party=divine
 #1407324 2 answered | G0611 V-AOP-NSM unit "answered" x2 content_part
 #1407325 2 answered | G3004G V-2AAI-3S unit "answered" x2 content_part
 #1407326 3 her | G0846 P-DSF
 #1407327 4 O | G5599 INJ
 #1407328 5 woman | G1135G N-VSF party=human
 #1407329 6 great | G3173 A-NSF
 #1407330 7 your | G4675 P-2GS
 #1407331 8 faith | G4102G N-NSF
 #1407332 9 done | G1096 V-AOM-3S
 #1407333 10 you | G4671 P-2DS
 #1407334 11 as | G5613 PRT
*#1407335 12 desire | G2309 V-PAI-2S
 #1407336 13 And | G2532 CONJ
 #1407337 14 her | G0846 P-GSF
 #1407338 15 daughter | G2364 N-NSF
 #1407339 16 healed | G2390 V-API-3S
 #1407340 17 instantly | G0575 PREP unit "instantly" x2 content_part
 #1407341 17 instantly | G5610 N-GSF unit "instantly" x2 content_part

## Luk 5:39 (Luke.5.39)
And no one after drinking old wine desires new, for he says, ‘The old is good.’”
 #1430737 0 no one | G3762 A-NSM
 #1430738 1 after | G2532 CONJ
 #1430739 2 drinking | G4095 V-2AAP-NSM
 #1430740 3 old | G3820 A-ASM
*#1430741 4 desires | G2309 V-PAI-3S
 #1430742 5 new | G3501 A-ASM
 #1430743 6 for | G1063 CONJ
 #1430744 7 says | G3004G V-PAI-3S
 #1430745 8 old | G3820 A-NSM
 #1430746 9 is | G1510 V-PAI-3S
 #1430747 10 good | G5543 A-NSM

## Luk 8:20 (Luke.8.20)
And he was told, “ Your mother and your brothers are standing outside, desiring to see you.”
 #1431089 0 And | G1161 CONJ
 #1431090 1 told | G0518 V-2API-3S unit "told" x2 content_part
 #1431091 1 told | G3004G V-PAP-GPM unit "told" x2 content_part
 #1431092 2 Your | G4675 P-2GS
 #1431093 3 mother | G3384 N-NSF
 #1431094 4 and | G2532 CONJ
 #1431095 5 your | G4675 P-2GS
 #1431096 6 brothers | G0080 N-NPM party=human
 #1431097 7 standing | G2476 V-RAI-3P
 #1431098 8 outside | G1854 PREP
*#1431099 9 desiring | G2309 V-PAP-NPM
 #1431100 10 see | G1492H V-2AAN
 #1431101 11 you | G4571 P-2AS

## Luk 10:24 (Luke.10.24)
For I tell you that many prophets and kings desired to see what you see, and did not see it, and to hear what you hear, and did not hear it.”
 #1431401 0 For | G1063 CONJ
 #1431402 1 tell | G3004G V-PAI-1S
 #1431403 2 you | G5213 P-2DP
 #1431404 3 that | G3754G CONJ
 #1431405 4 many | G4183 A-NPM
 #1431406 5 prophets | G4396 N-NPM
 #1431407 6 and | G2532 CONJ
 #1431408 7 kings | G0935 N-NPM
*#1431409 8 desired | G2309 V-AAI-3P
 #1431410 9 see | G1492H V-2AAN
 #1431411 10 what | G3739 R-APN
 #1431412 11 you | G5210 P-2NP
 #1431413 12 see | G0991 V-PAI-2P
 #1431414 13 and | G2532 CONJ
 #1431415 14 not | G3756 PRT-N NEGATOR
 #1431416 15 see | G1492H V-2AAI-3P
 #1431417 16 and | G2532 CONJ
 #1431418 17 hear | G0191 V-AAN
 #1431419 18 what | G3739 R-APN
 #1431420 19 hear | G0191 V-PAI-2P
 #1431421 20 and | G2532 CONJ
 #1431422 21 not | G3756 PRT-N NEGATOR
 #1431423 22 hear | G0191 V-AAI-3P

## Gal 4:21 (Gal.4.21)
Tell me, you who desire to be under the law, do you not listen to the law?
 #1490577 0 Tell | G3004G V-PAM-2P
 #1490578 1 me | G3427 P-1DS
*#1490579 2 desire | G2309 V-PAP-VPM
 #1490580 3 be | G1511 V-PAN
 #1490581 4 under | G5259H PREP
 #1490582 5 law | G3551 N-ASM
 #1490583 6 not | G3756 PRT-N NEGATOR
 #1490584 7 listen to | G0191 V-PAI-2P
 #1490585 8 law | G3551 N-ASM

## Gal 5:16 (Gal.5.16)
But I say, walk by the Spirit, and you will not gratify the desires of the flesh.
 #1490604 0 But | G1161 CONJ
 #1490605 1 say | G3004G V-PAI-1S
 #1490606 2 walk | G4043 V-PAM-2P
 #1490607 3 Spirit | G4151G N-DSN
 #1490608 4 and | G2532 CONJ
 #1490609 5 not | G3756 PRT-N NEGATOR unit "not" x2 content_part
 #1490610 5 not | G3361 PRT-N NEGATOR unit "not" x2 content_part
 #1490611 6 gratify | G5055 V-AAS-2P
*#1490612 7 desires | G1939 N-ASF
 #1490613 8 flesh | G4561 N-GSF

## 1Ti 1:7 (1Tim.1.7)
desiring to be teachers of the law, without understanding either what they are saying or the things about which they make confident assertions.
*#1498825 0 desiring | G2309 V-PAP-NPM
 #1498826 1 be | G1511 V-PAN
 #1498827 2 law | G3547 N-NPM
 #1498828 3 without | G3361 PRT-N NEGATOR
 #1498829 4 understanding | G3539 V-PAP-NPM
 #1498830 5 either | G3383 CONJ-N NEGATOR
 #1498831 6 what | G3739 R-APN
 #1498832 7 saying | G3004G V-PAI-3P
 #1498833 8 or | G3383 CONJ-N NEGATOR
 #1498834 9 about | G4012 PREP
 #1498835 10 which | G5101 I-GPN
 #1498836 11 make confident assertions | G1226 V-PNI-3P

## Heb 10:5 (Heb.10.5)
Consequently, when Christ came into the world, he said, “ Sacrifices and offerings you have not desired, but a body have you prepared for me;
 #1502524 0 Consequently | G1352 CONJ
 #1502525 1 came | G1525 V-PNP-NSM
 #1502526 2 into | G1519 PREP
 #1502527 3 world | G2889 N-ASM
 #1502528 4 said | G3004G V-PAI-3S
 #1502529 5 Sacrifices | G2378 N-ASF
 #1502530 6 and | G2532 CONJ
 #1502531 7 offerings | G4376 N-ASF
 #1502532 8 not | G3756 PRT-N NEGATOR
*#1502533 9 desired | G2309 V-AAI-2S
 #1502534 10 but | G1161 CONJ
 #1502535 11 body | G4983 N-ASN
 #1502536 12 prepared | G2675 V-AMI-2S
 #1502537 13 me | G3427 P-1DS

## Heb 10:8 (Heb.10.8)
When he said above, “You have neither desired nor taken pleasure in sacrifices and offerings and burnt offerings and sin offerings ” ( these are offered according to the law ),
 #1502538 0 said | G3004G V-PAP-NSM
 #1502539 1 above | G0511 A-ASN-C
 #1502540 2 neither | G3756 PRT-N NEGATOR
*#1502541 3 desired | G2309 V-AAI-2S
 #1502542 4 nor | G3761 CONJ-N NEGATOR
 #1502543 5 pleasure | G2106 V-AAI-2S
 #1502544 6 sacrifices | G2378 N-APF
 #1502545 7 and | G2532 CONJ unit "and" x2 content_part
 #1502546 7 and | G4012 PREP unit "and" x2 content_part
 #1502547 8 offerings | G4376 N-APF
 #1502548 9 and | G2532 CONJ
 #1502549 10 burnt offerings | G3646 N-APN
 #1502550 11 and | G2532 CONJ
 #1502551 12 sin offerings | G0266 N-GSF
 #1502552 13 these | G3748 R-NPF
 #1502553 14 offered | G4374 V-PPI-3P
 #1502554 15 according to | G2596 PREP
 #1502555 16 law | G3551 N-ASM

## Rev 22:17 (Rev.22.17)
The Spirit and the Bride say, “ Come.” And let the one who hears say, “ Come.” And let the one who is thirsty come; let the one who desires take the water of life without price.
 #1514885 0 The | G2532 CONJ
 #1514886 1 Spirit | G4151G N-NSN
 #1514887 2 and | G2532 CONJ
 #1514888 3 Bride | G3565 N-NSF
 #1514889 4 say | G3004G V-PAI-3P
 #1514890 5 Come | G2064 V-PNM-2S
 #1514891 6 And | G2532 CONJ
 #1514892 7 hears | G0191 V-PAP-NSM
 #1514893 8 say | G3004G V-PAI-3P
 #1514894 9 Come | G2064 V-PNM-2S
 #1514895 10 And | G2532 CONJ
 #1514896 11 thirsty | G1372 V-PAP-NSM
 #1514897 12 come | G2064 V-PNM-3S
*#1514898 13 desires | G2309 V-PAP-NSM
 #1514899 14 take | G2983 V-2AAM-3S
 #1514900 15 water | G5204 N-ASN
 #1514901 16 life | G2222 N-GSF
 #1514902 17 without price | G1432 ADV

## Jude 16 (Jude.1.16)
These are grumblers, malcontents, following their own sinful desires; they are loud-mouthed boasters, showing favoritism to gain advantage.
 #1512248 0 These | G3778 D-NPM
 #1512249 1 are | G1526 V-PAI-3P
 #1512250 2 grumblers | G1113 N-NPM
 #1512251 3 malcontents | G3202 A-NPM
 #1512252 4 following | G4198 V-PNP-NPM unit "following" x2 content_part
 #1512253 4 following | G2596 PREP unit "following" x2 content_part
 #1512254 5 their | G0846 F-3GPM
*#1512255 6 desires | G1939 N-APF
 #1512256 7 they | G2532 CONJ
 #1512257 8 loud-mouthed | G4750 N-NSN
 #1512258 9 boasters | G2980 V-PAI-3S unit "boasters" x2 content_part
 #1512259 9 boasters | G5246 A-APN unit "boasters" x2 content_part
 #1512260 10 showing favoritism | G2296 V-PAP-NPM unit "showing favoritism" x2 content_part
 #1512261 10 showing favoritism | G4383 N-APN unit "showing favoritism" x2 content_part
 #1512262 11 to gain | G5484 PREP
 #1512263 12 advantage | G5622 N-GSF

## Job 13:3 (Job.13.3)
But I would speak to the Almighty, and I desire to argue my case with God.
 #1236501 0 But | H0199 HD
 #1236502 1 speak | H1696G HVpi1cs
 #1236503 2 to | H0413 HR
 #1236504 3 Almighty | H7706 HNpt party=divine unit "Almighty" x2 content_part
 #1236505 3 Almighty | H0589 HPp1bs unit "Almighty" x2 content_part
*#1236506 4 desire | H2654A HVqi1cs
 #1236507 5 argue my case | H3198 HVhaa
 #1236508 6 God | H0410G HNcmsa party=divine unit "God" x2 content_part
 #1236509 6 God | H0413 HR unit "God" x2 content_part

## Job 33:32 (Job.33.32)
If you have any words, answer me; speak, for I desire to justify you.
 #1236668 0 If | H0518A HTc
 #1236669 1 have | H3426 HAcbsa
 #1236670 2 words | H4405 HNcmpa
 #1236671 3 answer | H7725M HVhv2ms
 #1236672 4 speak | H1696G HVpv2ms unit "speak" x2 head
 #1236673 4 me | H9030 HSp1bs unit "speak" x2 suffix
*#1236674 5 desire | H2654A HVqp1cs unit "desire" x2 content_part
 #1236675 5 for | H3588A HTc unit "desire" x2 content_part
 #1236676 6 justify | H6663 HVpcc
 #1236677 7 you | H9031 HSp2ms

## Gen 3:16 (Gen.3.16)
To the woman he said, “I will surely multiply your pain in childbearing; in pain you shall bring forth children. Your desire shall be for your husband, and he shall rule over you.”
 #979780 0 To | H0413 HR
 #979781 1 woman | H0802G HNcfsa party=human unit "woman" x2 head
 #979782 1 [the] | H9009 HTd unit "woman" x2 prefix
 #979783 2 said | H0559 HVqp3ms
 #979784 3 surely | H7235A HVhaa
 #979785 4 multiply | H7235A HVhi1cs
 #979786 5 pain | H6093 HNcmsc
 #979787 6 childbearing | H2032 HNcmsc unit "childbearing" x3 head
 #979788 6 and | H9002 HC unit "childbearing" x3 prefix
 #979789 6 your | H9022 HSp2fs unit "childbearing" x3 suffix
 #979790 7 in | H9003 HR
 #979791 8 pain | H6089A HNcmsa unit "pain" x2 head
 #979792 8 your | H9022 HSp2fs unit "pain" x2 suffix
 #979793 9 bring forth | H3205 HVqi2fs
 #979794 10 children | H1121A HNcmpa
 #979795 11 Your | H9022 HSp2fs
*#979796 12 desire | H8669 HNcfsc
 #979797 13 husband | H0376H HNcmsc unit "husband" x3 content_part
 #979798 13 husband | H0413 HR unit "husband" x3 content_part
 #979799 13 and | H9002 HC unit "husband" x3 prefix
 #979800 14 he | H1931 HPp3ms
 #979801 15 rule over | H4910 HVqi3ms unit "rule over" x3 head
 #979802 15 your | H9022 HSp2fs unit "rule over" x3 suffix
 #979803 15 and | H9002 HC unit "rule over" x3 prefix
 #979804 16 in/on/with | H9003 HRd unit "you" x2 prefix
 #979805 16 you | H9032 HSp2fs unit "you" x2 suffix

## Deu 5:21 (Deut.5.21)
“‘And you shall not covet your neighbor’s wife. And you shall not desire your neighbor’s house, his field, or his male servant, or his female servant, his ox, or his donkey, or anything that is your neighbor’s.’
 #1071301 0 not | H3808 HTn NEGATOR unit "not" x2 head
 #1071302 0 and | H9002 HC unit "not" x2 prefix
 #1071303 1 covet | H2530A HVqi2ms
 #1071304 2 neighbor’s | H7453 HNcmsc party=human
 #1071305 3 wife | H0802H HNcfsc party=human
 #1071306 4 not | H3808 HTn NEGATOR unit "not" x3 head
 #1071307 4 and | H9002 HC unit "not" x3 prefix
 #1071308 4 your | H9021 HSp2ms unit "not" x3 suffix
*#1071309 5 desire | H0183 HVti2ms
 #1071310 6 neighbor’s | H7453 HNcmsc party=human
 #1071311 7 house | H1004B HNcmsc
 #1071312 8 field | H7704G HNcmsc unit "field" x2 head
 #1071313 8 your | H9021 HSp2ms unit "field" x2 suffix
 #1071314 9 male servant | H5650 HNcmsc party=human unit "male servant" x3 head
 #1071315 9 and | H9002 HC unit "male servant" x3 prefix
 #1071316 9 his | H9023 HSp3ms unit "male servant" x3 suffix
 #1071317 10 female servant | H0519 HNcfsc unit "female servant" x3 head
 #1071318 10 and | H9002 HC unit "female servant" x3 prefix
 #1071319 10 his | H9023 HSp3ms unit "female servant" x3 suffix
 #1071320 11 ox | H7794 HNcmsc unit "ox" x2 head
 #1071321 11 his | H9023 HSp3ms unit "ox" x2 suffix
 #1071322 12 donkey | H2543 HNcbsc unit "donkey" x3 head
 #1071323 12 and | H9002 HC unit "donkey" x3 prefix
 #1071324 12 his | H9023 HSp3ms unit "donkey" x3 suffix
 #1071325 13 anything | H3605 HNcmsa unit "anything" x3 head
 #1071326 13 and | H9002 HC unit "anything" x3 prefix
 #1071327 13 his | H9023 HSp3ms unit "anything" x3 suffix
 #1071328 14 that | H0834A HTr
 #1071329 15 your | H9021 HSp2ms
 #1071330 16 neighbor’s | H7453 HNcmsc party=human unit "neighbor’s" x2 head
 #1071331 16 to/for | H9005 HR unit "neighbor’s" x2 prefix

## 1Ki 10:13 (1Kgs.10.13)
And King Solomon gave to the queen of Sheba all that she desired, whatever she asked besides what was given her by the bounty of King Solomon. So she turned and went back to her own land with her servants.
 #1155299 0 King | H4428G HNcmsa unit "King" x3 head
 #1155300 0 and | H9002 HC unit "King" x3 prefix
 #1155301 0 [the] | H9009 HTd unit "King" x3 prefix
 #1155302 1 Solomon | H8010 HNpm party=human
 #1155303 2 gave | H5414G HVqp3ms
 #1155304 3 queen | H4436G HNtfsc unit "queen" x2 head
 #1155305 3 to/for | H9005 HR unit "queen" x2 prefix
 #1155306 4 Sheba | H7614J HNpl
 #1155307 5 all | H3605 HNcmsc unit "all" x2 content_part
 #1155308 5 all | H0853 HTo unit "all" x2 content_part
*#1155309 6 desired | H2656 HNcmsc
 #1155310 7 whatever | H0834A HTr unit "whatever" x2 head
 #1155311 7 her | H9024 HSp3fs unit "whatever" x2 suffix
 #1155312 8 asked | H7592 HVqp3fs
 #1155313 9 besides | H0905J HNcmsa unit "besides" x2 head
 #1155314 9 from | H9006 HR unit "besides" x2 prefix
 #1155315 10 given | H5414G HVqp3ms unit "given" x3 content_part
 #1155316 10 to/for | H9005 HR unit "given" x3 prefix
 #1155317 10 given | H0834A HTr unit "given" x3 content_part
 #1155318 11 bounty | H3027H HNcbsc unit "bounty" x4 head
 #1155319 11 like/as | H9004 HR unit "bounty" x4 prefix
 #1155320 11 to/for | H9005 HR unit "bounty" x4 prefix
 #1155321 11 her | H9034 HSp3fs unit "bounty" x4 suffix
 #1155322 12 King | H4428G HNcmsa unit "King" x2 head
 #1155323 12 [the] | H9009 HTd unit "King" x2 prefix
 #1155324 13 Solomon | H8010 HNpm party=human
 #1155325 14 turned | H6437G HVqw3fs
 #1155326 15 went | H1980G HVqw3fs
 #1155327 16 land | H0776G HNcfsc unit "land" x2 head
 #1155328 16 to/for | H9005 HR unit "land" x2 prefix
 #1155329 17 her | H9024 HSp3fs
 #1155330 18 servants | H5650 HNcmpc party=human unit "servants" x4 content_part
 #1155331 18 and | H9002 HC unit "servants" x4 prefix
 #1155332 18 her | H9024 HSp3fs unit "servants" x4 suffix
 #1155333 18 servants | H1931 HPp3fs unit "servants" x4 content_part

## 2Ch 9:12 (2Chr.9.12)
And King Solomon gave to the queen of Sheba all that she desired, whatever she asked besides what she had brought to the king. So she turned and went back to her own land with her servants.
 #1202260 0 King | H4428G HNcmsa unit "King" x3 head
 #1202261 0 and | H9002 HC unit "King" x3 prefix
 #1202262 0 [the] | H9009 HTd unit "King" x3 prefix
 #1202263 1 Solomon | H8010 HNpm party=human
 #1202264 2 gave | H5414G HVqp3ms
 #1202265 3 queen | H4436G HNtfsc unit "queen" x2 head
 #1202266 3 to/for | H9005 HR unit "queen" x2 prefix
 #1202267 4 Sheba | H7614J HNpl
 #1202268 5 all | H3605 HNcmsc unit "all" x2 content_part
 #1202269 5 all | H0853 HTo unit "all" x2 content_part
*#1202270 6 desired | H2656 HNcmsc
 #1202271 7 whatever | H0834A HTr unit "whatever" x2 head
 #1202272 7 her | H9024 HSp3fs unit "whatever" x2 suffix
 #1202273 8 asked | H7592 HVqp3fs
 #1202274 9 besides | H0905J HNcmsa unit "besides" x2 head
 #1202275 9 to/for | H9005 HR unit "besides" x2 prefix
 #1202276 10 from | H9006 HR unit "what" x2 prefix
 #1202277 10 what | H0834A HTr unit "what" x2 head
 #1202278 11 brought | H0935P HVhp3fs
 #1202279 12 to | H0413 HR
 #1202280 13 king | H4428G HNcmsa unit "king" x2 head
 #1202281 13 [the] | H9009 HTd unit "king" x2 prefix
 #1202282 14 turned | H2015 HVqw3fs
 #1202283 15 went back | H1980I HVqw3fs
 #1202284 16 land | H0776G HNcfsc unit "land" x2 head
 #1202285 16 to/for | H9005 HR unit "land" x2 prefix
 #1202286 17 her | H9024 HSp3fs
 #1202287 18 servants | H5650 HNcmpc party=human unit "servants" x4 content_part
 #1202288 18 and | H9002 HC unit "servants" x4 prefix
 #1202289 18 her | H9024 HSp3fs unit "servants" x4 suffix
 #1202290 18 servants | H1931 HPp3fs unit "servants" x4 content_part

## Act 22:30 (Acts.22.30)
But on the next day, desiring to know the real reason why he was being accused by the Jews, he unbound him and commanded the chief priests and all the council to meet, and he brought Paul down and set him before them.
 #1462068 0 But | G1161 CONJ
 #1462069 1 next day | G1887 ADV
*#1462070 2 desiring | G1014 V-PNP-NSM
 #1462071 3 know | G1097 V-2AAN
 #1462072 4 real reason | G0804 A-ASN
 #1462073 5 why | G5101 I-ASN
 #1462074 6 accused | G2723 V-PPI-3S
 #1462075 7 by | G3844 PREP
 #1462076 8 Jews | G2453 N-GPM-PG
 #1462077 9 unbound | G3089 V-AAI-3S
 #1462078 10 him | G0846 P-ASM
 #1462079 11 and | G2532 CONJ
 #1462080 12 commanded | G2753 V-AAI-3S
 #1462081 13 chief priests | G0749 N-APM
 #1462082 14 and | G2532 CONJ
 #1462083 15 all | G3650 A-ASN
 #1462084 16 the | G0846 P-GPM
 #1462085 17 council | G4892 N-ASN
 #1462086 18 meet | G4905 V-2AAN
 #1462087 19 and | G2532 CONJ
 #1462088 20 Paul | G3972G N-ASM-P
 #1462089 21 down | G2609 V-2AAP-NSM
 #1462090 22 set him | G2476 V-2AAI-3S
 #1462091 23 before | G1519 PREP
 #1462092 24 them | G0846 P-APM

EXISTING OBSERVATIONS (nature evidence or unmarked) on this part's occurrences:
#12521 [strand-reading/key-statement/evidence, this run] The will word also carries wanting to know and stated wishes: desiring to know the real reason or the charge (Act 22:30; 23:28), wishing to know what things mean (Act 17:20), wanting to hear the man (Act 25:22), and refusing to be judge (Act 18:15). Paul states wishes in teaching: that the men pray without anger (1Ti 2:8), that younger widows marry, as some have strayed after Satan (1Ti 5:14-15), that Titus insist so believers devote themselves to good works (Tit 3:8), that the readers know (Phili 1:12), to come so that joy is complete (2Jo 12), and to remind (Jude 5); some of these wishes carry their reason.
    nodes here: #1462070 #1467659 #1498571 #1498571 #1498577 #1498579 #1498582 #1498584; 22 elsewhere
#15161 [prior-capture/statement/evidence, this run] Not from the Father. "the desires of the flesh and the desires of the eyes and pride of life — is not from the Father but is from the world. And the world is passing away" (1Jn 2:16–17). "Pride of life" stands with two desires, and with what passes.
    nodes here: #1510189 #1510190 #1510195 #1510196 #1510699 #1510192 #1510190 #1510196
#16363 [prior-capture/statement/evidence, this run] 5.7 Refuge — the soul takes refuge; lifting the soul: "their stronghold, their joy and glory, the delight of their eyes and their soul's desire" (Eze 24:25).
    nodes here: #1351936 #1351939 #1351942 #1351947
#16701 [prior-capture/statement/evidence, this run] 9.4 Flesh, boasting and the Spirit (NT): "so that no human being [*flesh*] might boast in the presence of God" (1Co 1:29); "Since many boast according to the flesh, I too will boast" (2Co 11:18); "that they may boast in your flesh" (Gal 6:13); "we are the circumcision, who worship by the Spirit of God and glory in Christ Jesus and put no confidence in the flesh" (Phili 3:3) [D1]; "the desires of the flesh and the desires of the eyes and pride of life" (1Jo 2:16); "speaking loud boasts of folly, they entice by sensual passions of the flesh" (2Pe 2:18); "puffed up without reason by his sensuous [*fleshly*] mind" (Col 2:18)
    nodes here: #1490492 #1490495 #1510189 #1510190 #1510195 #1510196 #1510192 #1510190 #1510196; 20 elsewhere
#16798 [prior-capture/statement/evidence, this run] The soul's "burden" is its desire. "the delight of their eyes and their soul's desire [*the lifting up of their soul*]" (Eze 24:25). [lexical] *maśśāʾ* H4853 is both "burden" and "that to which the soul lifts itself". The noun for a load is the noun for longing.
    nodes here: #1351942 #1351947
#16830 [prior-capture/statement/evidence, this run] 5.5 ◆ Fringe (M74): "guard the doors of your mouth from her who lies in your arms [*bosom*]" (Mic 7:5) — the closest intimacy as the place for guarding; The Gerasene: "He was kept under guard and bound with chains … but he would break the bonds and be driven by the demon" (Luk 8:29) [O] — human guarding fails against the spirit; the word of Jesus succeeds (8:29a); "who sit in tombs, and spend the night in secret places [*nāṣar*] … eat pig's flesh" (Isa 65:4); "they desire to have you circumcised that they may boast in your flesh" (Gal 6:13); "guard the good deposit … by the Holy Spirit who dwells within us" (2Ti 1:14) [D1]; "maintain the unity of the Spirit" (Eph 4:3) [D2]; "I will put my Spirit within you, and cause you to walk in my statutes and be careful to obey" (Eze 36:27) [D1] — the carefulness is caused by the Spirit
    nodes here: #1490482 #1490488 #1490492 #1490495 #1490482 #1490495; 18 elsewhere
#17000 [prior-capture/statement/evidence, this run] The soul desires what it lacks: "no first-ripe fig that my soul desires" (Mic 7:1).
    nodes here: #1393832 #1393833
#17042 [prior-capture/statement/evidence, this run] 1.11 The desires of the flesh (NT): "walk by the Spirit, and you will not gratify the desires of the flesh" (Gal 5:16) [D3]; "the desires of the flesh are against the Spirit, and the desires of the Spirit are against the flesh … to keep you from doing the things you want to do" (Gal 5:17) [D3] — the Spirit also desires; "those who belong to Christ Jesus have crucified the flesh with its passions and desires" (Gal 5:24); "carrying out the desires of the flesh and the mind" (Eph 2:3); "the desires of the flesh and the desires of the eyes" (1Jo 2:16); "make no provision for the flesh, to gratify its desires" (Rom 13:14); "the passions of the flesh, which wage war against your soul" (1Pe 2:11) — flesh against soul; "no longer for human passions but for the will of God" (1Pe 4:2); "the lust of defiling passion" (2Pe 2:10, d0); "sensual passions of the flesh" (2Pe 2:18); "born, not of blood nor of the will of the flesh nor of the will of man, but of God" (Joh 1:13)
    nodes here: #1490607 #1490612 #1490613 #1510189 #1510190 #1475362 #1475363 #1475365 #1510192
#17408 [prior-capture/statement/evidence, this run] The commandment names what belongs to the neighbour: house, wife and anything else of his (Exo 20:17). Deuteronomy uses two verbs, covet for the wife and desire for the house and the rest (Deu 5:21).
    nodes here: #1071303 #1071309; 2 elsewhere
#17415 [prior-capture/statement/evidence, this run] Is followed: *"grumblers, malcontents, following their own sinful desires"* (Jude 16); *"scoffers … following their own sinful desires"*, who ask *"Where is the promise of his coming?"* (2Pe 3:3–4)
    nodes here: #1512255 #1509573
#17427 [prior-capture/statement/evidence, this run] 3. One word for desire, and three settings (10.6 *A person*; Ch 11 §4): The word *tĕšûqāh* occurs three times: *"Your desire shall be for your husband, and he shall rule over you"* (Gen 3:16). This is after the fall, and desire stands with rule.; *"sin is crouching at the door. Its desire is for you, and you must rule over it"* (Gen 4:7). Here the desire is sin's, aimed at Cain, and the rule is his to exercise.; *"I am my beloved's, and his desire is for me"* (Song 7:10). It is mutual, and nothing in the verse rules.; The word stays the same. What differs is whose the desire is, and whether rule stands beside it. The verses set these three side by side by their wording. The reading of them together is mine.
    nodes here: #979796 #979801 #993061 #993065 #993070 #1290189
#17450 [prior-capture/statement/evidence, this run] Desiring the day, wrongly and rightly.; *"Woe to you who desire the day of the Lord! Why would you have the day of the Lord? It is darkness, and not light, as if a man fled from a lion, and a bear met him"* (Amo 5:18–19).; Jeremiah: *"nor have I desired the day of sickness"* (Jer 17:16).; Compare. The people want a day they do not understand. The prophet disowns wanting the disaster he has to announce. The figure in Amos is of fleeing one danger straight into another.
    nodes here: #1389643 #1389644 #1325406 #1325410
#17555 [prior-capture/statement/evidence, this run] Giving freely, or serving, measured by another's wish: Gen 20:15 (Abimelech's land); 2Sa 19:18 (doing the king's pleasure); 1Ki 10:13 and 2Ch 9:12 (all that she desired; 1Ki 10:13 is already in 10.6 *Precious*, placed by the queen's giving)
    nodes here: #1155299 #1155309 #1202260 #1202270 #1202280 #1155322; 2 elsewhere
#17642 [prior-capture/statement/evidence, this run] To justify another: "speak, for I desire to justify you" (Job 33:32), Elihu, "to bring back his soul from the pit" (33:30).
    nodes here: #1236672 #1236674 #1236676 #1236672
#20184 [prior-capture/statement/evidence, this run] Wanting to know. *"desiring to know the real reason"* (Act 22:30; 23:28); *"We wish to know therefore what these things mean"* (Act 17:20); *"I would like to hear the man myself"* (Act 25:22); Daniel, *"I desired to know the truth about the fourth beast"* (Dan 7:19).
    nodes here: #1462070 #1462071 #1462072 #1467659 #1467660 #1462072; 6 elsewhere
#23751 [layer-2/pairing/evidence, this run] In Gal 6:13 desire (desire) stands four words before boast: the circumcision of others is what they want, and the boast in their flesh is its purpose.
    nodes here: #1490492 #1490488; traces #23683
#23752 [layer-2/pairing/evidence, this run] In Jude 16 desires (desire) stands three words before boasters, in the preceding clause: following their own sinful desires is listed with the inflated speech.
    nodes here: #1512258 #1512259 #1512255; traces #23686
#25080 [lexical/term/evidence, this run] Luk 10:24, Luk 23:8 and Heb 12:17: thelo (to wish) with an infinitive of seeing or inheriting, a wish for what is not yet had: the prophets and kings did not see, Herod had wished for a long time to see Jesus, and Esau, wishing to inherit the blessing, was rejected.
    nodes here: #1431409 #1433964 #1504011
#25081 [lexical/term/evidence, this run] Heb 10:5 and Heb 10:8: thelo (to will, take pleasure in) in the aorist, second person, negated, said to God of sacrifices and offerings; at 10:8 it is paired with taking pleasure, so the willing is the approval of an offering.
    nodes here: #1502533 #1502541
#25104 [lexical/term/evidence, this run] 1Jo 2:16 and 1Jo 2:17: epithymia (desire) as the desire of the eyes and the desire of the world: it is from the world and not from the Father, and passes away with the world.
    nodes here: #1510192 #1510699
#25111 [lexical/term/evidence, this run] Luk 5:39: thelo (to want) in the present: the one who has drunk the old wine does not want the new, and says the old is good; the wanting is a preference formed by taste.
    nodes here: #1430741
#25113 [lexical/term/evidence, this run] Rev 22:17: thelo (to wish) as a present participle: the one who wishes is invited to take the water of life without price; the wish is the condition of the taking, beside thirst.
    nodes here: #1514898
#25117 [lexical/term/evidence, this run] Mic 7:1: avah (to desire) in the Piel perfect, third person feminine, my soul as subject: the soul desires the first-ripe fig, and there is no cluster to eat; the desire is for food that is not there.
    nodes here: #1393833
#25143 [lexical/term/evidence, this run] Mat 15:28: thelo (to want) in the present, second person: Jesus grants the woman what she wants because her faith is great, and her daughter is healed.
    nodes here: #1407335
#25145 [lexical/term/evidence, this run] Gal 4:21 and Gal 6:13: thelo (to want) with an infinitive bound to the law: some want to be under the law, and others want the readers circumcised so as to boast; Paul answers each wanting with a rebuke.
    nodes here: #1490579 #1490488
#25153 [lexical/term/evidence, this run] Deu 5:21: avah (to desire) in the Hithpael imperfect, negated, in the commandment: the hearer is not to crave the house, field, servants or animals of his neighbour; the verb stands beside covet, which is used for the wife.
    nodes here: #1071309
#25165 [lexical/term/evidence, this run] Job 13:3, Job 33:32 and Jer 42:22: chaphets (to be pleased to do) in the Qal with an infinitive: Job wants to argue his case with God, Elihu wants to justify Job, and the remnant want to go and live in Egypt; the verb names a set wish to act.
    nodes here: #1236506 #1236674 #1335685
#25174 [lexical/face/evidence, this run] Eze 24:25: massa (burden, lifting) as a noun in construct with their soul: what the soul lifts itself toward is named beside the delight of the eyes, and is taken from them with their sons and daughters; the ESV renders the lifting as desire, so the English hides the image.
    nodes here: #1351947
#25178 [lexical/term/evidence, this run] Jer 34:16 and Jer 44:14: nephesh (soul: appetite) as the will of persons: the slaves were set free according to their own will and then taken back, and the remnant in Egypt long to return to Judah and will not.
    nodes here: #1319422 #1319460
#25188 [lexical/term/evidence, this run] Gen 3:16: teshuqah (desire, longing) in construct with a suffix, the desire of the woman turned toward her husband, followed by his rule over her, in the words spoken after the fall.
    nodes here: #979796
#25192 [lexical/term/evidence, this run] Act 22:30 and Act 23:28: boulomai (to want) as a present deponent participle with an infinitive of knowing: the tribune wants to learn the charge against Paul and so brings him before the council; the wish drives the inquiry.
    nodes here: #1462070 #1467659
#25193 [lexical/term/evidence, this run] Luk 8:20: thelo (to want) as a present participle with an infinitive of seeing: the mother and brothers of Jesus stand outside wanting to see him, and the wish is reported to him.
    nodes here: #1431099
#25206 [lexical/term/evidence, this run] Amo 5:18: avah (to long for) as a Hithpael participle, plural, those who long for the day of the Lord: a woe is spoken on them, for the day they want is darkness and not light.
    nodes here: #1389644
#25211 [layer-1/group/evidence, this run] Desire met or withheld: the longing of the heart or soul seen in its outcome, granted, satisfied, fulfilled, cut off or left unmet; it holds in Psa 21:2, Psa 37:4, Psa 145:19, Pro 13:12, Pro 21:25, Isa 58:10, Job 17:11, Eze 24:25 and Ecc 6:2.
    nodes here: #1351949 #1141086 #1163400 #1264119 #1141085 #1163399 #1287506 #1237406 #1264373 #1145078 #1351947 #1294111 #1294130 #1319488 #1261572 #1262107 #1261610 #1264347 #1278654 #1275755 #1281282 #1248439 #1276165 #1278508 #1260798; traces #25091 #25114 #25118 #25125 #25126 #25169 #25174 #25177 #25181 #25182 #25183 #25184 #25186 #25203
#25216 [layer-1/group/evidence, this run] Own will: desire as the free choice or impulse of a person, acting as they wish and not under compulsion; it holds in Est 1:8, Deu 18:6, Jer 34:16, Jer 44:14, 1Cor 7:37, Rev 11:6, Mar 3:13, Song 6:12 and Pro 19:2.
    nodes here: #1319461 #1425251 #1233824 #1068321 #1068319 #1068322 #1482997 #1516640 #1280750 #1280751 #1319422 #1319460 #1289201; traces #25079 #25095 #25119 #25122 #25127 #25140 #25148 #25161 #25175 #25178 #25179
#25225 [layer-1/enrichment/evidence, this run] Longing for a person is borne out by H8669 teshuqah, whose range names the desire of man for woman and of woman for man, at Gen 3:16 and Song 7:10, and the desire of a beast to devour, which fits sin at Gen 4:7; by H2836A chashaq (to be attached to) at Deu 21:11; H0183 avah at Psa 45:11; G2442 homeiromai (to long for) at 1Th 2:8; and G1939 epithymia in its proper sense at Phili 1:23 and 1Th 2:17. H0413 (toward) at Gen 4:7 marks the direction and has no sense of desire.
    nodes here: #979796 #993065 #993066 #1081735 #1263482 #1290189 #1494055 #1497039 #1497263; traces #25213
#25232 [layer-2/face/evidence, this run] desire on H8669 teshuqah, a noun in construct with a suffix naming whose desire it is: the woman at Gen 3:16, sin at Gen 4:7 and the beloved at Song 7:10; in each the noun is followed by a preposition toward the one desired.
    nodes here: #979796 #993065 #1290189; traces #25213
#25233 [layer-2/face/evidence, this run] desire on H0183 avah, a verb in the Piel or Hithpael: negated as a command at Deu 5:21, Pro 23:3, Pro 23:6 and Pro 24:1, allowed with the soul as subject at Deu 14:26, and with the king as subject at Psa 45:11.
    nodes here: #1071309 #1068269 #1263482 #1280139 #1280155 #1280166; traces #25210 #25213 #25218
#25239 [layer-2/face/evidence, this run] desire on H2654A chaphets, a Qal verb of delight: with an infinitive of acting at Job 13:3, Job 33:32 and Jer 42:22, with an object of knowing or of God at Job 21:14 and Psa 73:25, and with God as subject at Hos 6:6.
    nodes here: #1236506 #1238012 #1236674 #1264014 #1335685 #1386335; traces #25208 #25209 #25217
#25245 [layer-2/face/evidence, this run] desire on H4853A massa (lifting) at Eze 24:25, in construct with their soul beside the delight of their eyes; the ESV renders the lifting of the soul as desire.
    nodes here: #1351947; traces #25211
#25285 [layer-2/face/evidence, this run] desiring on G2309 thelo as a present participle with an infinitive (seeing, justifying, building, releasing, doing a favour, showing wrath, being teachers, acting honourably) at Luk 8:20, Luk 10:29, Luk 14:28, Luk 23:20, Act 24:27, Rom 9:22, 1Ti 1:7 and Heb 13:18, and as an articular infinitive at 2Cor 8:11.
    nodes here: #1431099 #1435785 #1439743 #1438515 #1467877 #1474616 #1488745 #1498825 #1503566; traces #25208 #25209 #25215
#25286 [layer-2/face/evidence, this run] desiring on G1014 boulomai as a present participle with an infinitive of knowing, the tribune at Act 22:30 and Act 23:28.
    nodes here: #1462070 #1467659; traces #25208
#25290 [layer-2/pairing/evidence, this run] A negator of command stands directly before the desire verb and reaches it, forbidding the desiring: Deu 5:21, Pro 6:25, Pro 23:3, Pro 23:6, Pro 24:1 and 1Cor 10:6.
    nodes here: #1071309 #1280182 #1280139 #1280155 #1280166 #1483259 #1071306 #1280181 #1280138 #1280153 #1280164 #1483258; traces #25210 #25218
#25293 [layer-2/pairing/evidence, this run] A negator in the following clause reaches the verb of having, seeing, returning or doing, so the desire is stated as unmet: Luk 10:24, Luk 17:22, Jam 4:2, Heb 12:17, Rom 7:18, Jer 44:14, and Ecc 6:2 for the enjoyment.
    nodes here: #1431409 #1436673 #1506775 #1504011 #1478338 #1319460 #1319461 #1431415 #1431422 #1436680 #1506777 #1506782 #1506788 #1506792 #1504017 #1478341 #1319470 #1287510; traces #25210 #25214 #25215 #25216
#25302 [layer-2/pairing/evidence, this run] At 1Ti 1:7 a negator of lack (without) follows the desiring to be teachers and reaches understanding.
    nodes here: #1498825 #1498828; traces #25208
#25306 [layer-2/pairing/evidence, this run] At Jer 34:16 the adjective free stands directly before the desire as the measure of the release.
    nodes here: #1319422 #1319421; traces #25216
#25316 [layer-2/pairing/evidence, this run] At 1Jo 2:16 a negator reaches the origin of the desires, denying that they are from the Father.
    nodes here: #1510189 #1510192 #1510198; traces #25210
#25324 [layer-2/pairing/evidence, this run] Other persons stand in the verse as the object of the desire, its addressee or another party: the neighbor with his wife and servant at Deu 5:21, the captive woman and wife at Deu 21:11, the man at Pro 13:2, the man and the liar at Pro 19:22, the neighbor at Pro 21:10, evil men at Pro 24:1, the stranger at Ecc 6:2, man at Ecc 12:5, the kinsman at Song 6:12, the son of man at Eze 24:25, the Son of Man at Luk 17:22, the brothers at Rom 10:1, 1Cor 14:39 and 1Th 2:17, and the men at 1Ti 2:8.
    nodes here: #1071309 #1081735 #1276606 #1278399 #1278340 #1280166 #1284867 #1289201 #1351947 #1351949 #1483286 #1497263 #1498571 #1071304 #1071305 #1071310 #1071314 #1071330 #1081734 #1081739 #1276603 #1278400 #1278407 #1278343 #1280162 #1287518 #1284871 #1289206 #1351928 #1436678 #1478210 #1483285 #1497252 #1498576; traces #25208 #25210 #25211 #25212 #25213 #25215 #25216 #25218
#25326 [layer-2/relation/evidence, this run] From a human toward God, Christ, his name, his presence or his day, or away from him when refused or renounced: Job 13:3, Job 21:14, Psa 10:3, 2Ch 15:15, Isa 26:8, Amo 5:18, Luk 8:20, Luk 17:22, Luk 23:8, Luk 23:20, Phili 1:23 and Heb 11:16.
    nodes here: #1236506 #1236504 #1236508 #1238012 #1238006 #1248502 #1248503 #1248509 #1207899 #1207902 #1304303 #1304293 #1389644 #1389648 #1389655 #1431099 #1431096 #1436673 #1436669 #1436678 #1433964 #1433957 #1438515 #1438517 #1494055 #1494061 #1502956 #1502961 #1502966; traces #25208 #25210 #25213 #25214 #25217
#25338 [layer-2/pairing/evidence, this run] Asked stands two words after desired, in parallel with it, both naming what the queen receives from Solomon: 1Ki 10:13 and 2Ch 9:12.
    nodes here: #1155309 #1202270 #1155312 #1202273; traces #25219
#25345 [layer-2/pairing/evidence, this run] At Mat 15:28 faith stands four words before desire: the greatness of the faith of the woman comes before the granting of what she desires. WordNet relates desire to trusting; the verse shows the noun faith.
    nodes here: #1407335 #1407331; traces #25219
#25347 [layer-2/pairing/evidence, this run] At Jude 16 advantage stands six words after desires: those who follow their own desires flatter to gain advantage.
    nodes here: #1512255 #1512263; traces #25210
#25348 [layer-2/pairing/evidence, this run] At Jer 34:16 profaned stands ten words before desire: the taking back of the slaves set free according to their desire is the profaning of the name.
    nodes here: #1319422 #1319405; traces #25216
#25353 [layer-2/pairing/evidence, this run] At Gal 6:13 boast stands four words after desire as its purpose: they want the readers circumcised so that they may boast in their flesh.
    nodes here: #1490488 #1490492; traces #25208
#25354 [layer-2/pairing/evidence, this run] At Jude 16 boasters stands three words after desires, stored on two codes for loud speaking: those who follow their own desires are loud-mouthed.
    nodes here: #1512255 #1512258 #1512259; traces #25210
#25372 [layer-2/pairing/evidence, this run] Desiring to know is followed by a word of command or charge: the tribune commands the council to meet at Act 22:30, ten words after, and the charge is what he wants to know at Act 23:28, two words after.
    nodes here: #1462070 #1467659 #1462080 #1467661; traces #25208
#25376 [layer-2/pairing/evidence, this run] At Act 22:30 accused stands four words after desiring: the accusation is what the tribune desires to understand.
    nodes here: #1462070 #1462074; traces #25208
#25389 [layer-2/pairing/evidence, this run] A word of delight stands in parallel with desire: joy and the delight of the eyes before the desire of the soul at Eze 24:25, and taken pleasure directly after desired at Heb 10:8.
    nodes here: #1351947 #1351949 #1502541 #1351939 #1351942 #1351944 #1502543; traces #25209 #25211
#25412 [layer-2/pairing/evidence, this run] At Jer 44:14 escape stands eight words before desire and is denied: none of the remnant shall escape to return where they desire to go.
    nodes here: #1319460 #1319461 #1319449; traces #25216
#25439 [layer-2/pairing/evidence, this run] Rule stands two or three words after teshuqah, in the next clause: the husband who rules beside the desire of the woman at Gen 3:16, and Cain who must rule over sin whose desire is for him at Gen 4:7.
    nodes here: #979796 #993065 #993066 #979801 #993070; traces #25213
#25441 [layer-2/pairing/evidence, this run] Covet stands in parallel with desire, a verb of the same act in the next or previous clause: four words before at Deu 5:21 and five words after at Jam 4:2.
    nodes here: #1071309 #1506775 #1071303 #1506780; traces #25210
#25444 [layer-2/pairing/evidence, this run] At Eze 24:25 stronghold stands six words before desire, first in the list of what God takes from them, which ends with the desire of the soul.
    nodes here: #1351947 #1351949 #1351936 #1351938; traces #25211
#25450 [layer-2/pairing/evidence, this run] At Gal 4:21 listen stands five words after desire, in a question: those who desire to be under the law are asked whether they listen to it.
    nodes here: #1490579 #1490584; traces #25208
#25451 [layer-2/pairing/evidence, this run] At Rev 22:17 hears stands six words before desires, in a series of invitations: the one who hears, the one who thirsts and the one who desires.
    nodes here: #1514898 #1514892; traces #25214
#25466 [layer-2/pairing/evidence, this run] At Jude 16 showing favoritism stands four words after desires, stored on two codes (admiring faces): those who follow their own desires flatter faces for gain.
    nodes here: #1512255 #1512260 #1512261; traces #25210
#25471 [layer-2/pairing/evidence, this run] At Job 33:32 justify stands directly after desire as its infinitive, with Job as the one Elihu desires to justify.
    nodes here: #1236674 #1236676; traces #25208
#25476 [layer-2/pairing/evidence, this run] Knowing or learning is what is desired, directly or soon after the desire word: to know at Act 22:30 and Act 23:28, to learn at 1Cor 14:35, the knowledge of truth God wills at 1Ti 2:4, and the knowledge of the ways of God refused at Job 21:14.
    nodes here: #1462070 #1467659 #1483510 #1499236 #1238012 #1462071 #1467660 #1483511 #1499243 #1238013; traces #25208 #25209 #25217
#25499 [layer-2/pairing/evidence, this run] At Gen 3:16 surely stands nine words before desire, in the multiplying of pain that opens the words to the woman.
    nodes here: #979796 #979784; traces #25213
#25502 [layer-2/pairing/evidence, this run] At Eze 24:25 glory stands four words before desire, in the list of what God takes away that ends with the desire of the soul.
    nodes here: #1351947 #1351949 #1351941; traces #25211
#25509 [layer-2/pairing/evidence, this run] At Heb 10:8 offered stands eleven words after desired, naming the sacrifices offered by the law which God did not desire.
    nodes here: #1502541 #1502553; traces #25209
#25512 [layer-2/pairing/evidence, this run] At Jer 34:16 free stands directly before desire: the slaves were set free according to their desire before being taken back into subjection.
    nodes here: #1319422 #1319421; traces #25216
#25514 [layer-2/pairing/evidence, this run] At Gen 3:16 pain stands twice before desire, seven and four words before: the multiplied pain of childbearing comes before the desire for the husband.
    nodes here: #979796 #979786 #979791; traces #25213
#25521 [layer-2/pairing/evidence, this run] At 1Jo 2:16 pride stands three words after the second desires, the third item of a list with the desires of the flesh and of the eyes.
    nodes here: #1510189 #1510192 #1510195; traces #25210
#25524 [layer-2/pairing/evidence, this run] At Job 33:32 answer stands two words before desire, as the reply Elihu asks of Job before stating his desire to justify him.
    nodes here: #1236674 #1236671; traces #25208
#25532 [layer-2/pairing/evidence, this run] Prepared stands after the desire word: with God as the one who prepares a body in place of the sacrifices not desired at Heb 10:5 and a city for those who desire a better country at Heb 11:16, and with no one named as preparing the vessels prepared for destruction at Rom 9:22.
    nodes here: #1502533 #1502956 #1474616 #1502536 #1502968 #1474629; traces #25209 #25214
#25533 [layer-2/pairing/evidence, this run] At Jer 50:19 restore stands eight words before desire: the restoring of Israel to his pasture comes before his desire is satisfied.
    nodes here: #1319488 #1319476; traces #25211
#25534 [layer-2/pairing/evidence, this run] At Luk 5:39 old stands directly before and four words after desires, new directly after: the old wine drunk shapes the desire, and new is what is not desired.
    nodes here: #1430741 #1430740 #1430742 #1430745; traces #25218
#25542 [layer-2/pairing/evidence, this run] At Gal 6:13 keep stands three words before desire, negated: those who desire the circumcision of others do not keep the law themselves.
    nodes here: #1490488 #1490485; traces #25208
#25545 [layer-2/pairing/evidence, this run] At Jer 44:14 return stands three times around desire: before it as what none shall do, directly after it as what the desire is for, and after again denied.
    nodes here: #1319460 #1319461 #1319453 #1319462 #1319471; traces #25216
#25558 [layer-2/pairing/evidence, this run] At Mat 15:28 healed stands four words after desire: the daughter is healed as the woman desires.
    nodes here: #1407335 #1407339; traces #25219
#25571 [layer-2/pairing/evidence, this run] A human gives or withholds what another desires: Solomon gave to the queen at 1Ki 10:13 and 2Ch 9:12, the young woman was given what she named at Est 2:13, and Job denies having withheld what the poor desired at Job 31:16.
    nodes here: #1155309 #1202270 #1231771 #1231772 #1240892 #1155303 #1155315 #1155317 #1202264 #1231768 #1240890; traces #25219
#25592 [layer-2/pairing/evidence, this run] At Jer 34:16 subjection stands directly after desire: the slaves set free according to their desire are brought back into subjection.
    nodes here: #1319422 #1319424; traces #25216
#25601 [layer-2/pairing/evidence, this run] Woe stands before the desire word: directly before those who desire the day of the Lord at Amo 5:18, and opening the lament eleven words before the desire of the soul for fruit at Mic 7:1.
    nodes here: #1389644 #1393833 #1389643 #1393815; traces #25214 #25218
#25604 [layer-2/pairing/evidence, this run] Turned stands eight words after desired: after receiving what she desired, the queen turned back to her own land, at 1Ki 10:13 and 2Ch 9:12.
    nodes here: #1155309 #1202270 #1155325 #1202282; traces #25219
#25616 [layer-2/pairing/evidence, this run] At 1Ti 1:7 understanding stands four words after desiring and is denied: the wish to be teachers is without understanding.
    nodes here: #1498825 #1498829; traces #25208
#26348 [layer-1/group/evidence, this run] Desire as what a person asks and is given: the woman is told that what she desires is done (Mat 15:28) and the one who desires is invited to take the water of life (Rev 22:17); the desire is the wish that the other party grants or invites, not an act of the desirer.
    nodes here: #1407335 #1514898
#26349 [layer-1/group/evidence, this run] Desire as what God does not hold: sacrifices and offerings are said to be not desired by God in Heb 10:5 and Heb 10:8, so the desire is negated of God and set against the body prepared in its place.
    nodes here: #1502533 #1502541
#26351 [layer-1/group/evidence, this run] Desire for a day or an event wrongly held: a woe is spoken on those who desire the day of the Lord in Amo 5:18, and the verse says what that day is.
    nodes here: #1389644
#26352 [layer-1/group/evidence, this run] Desire as being pleased to act toward another in speech: Job wants to argue his case before God (Job 13:3) and Elihu wants to justify Job (Job 33:32); the Hebrew verb of delight governs an infinitive in both verses.
    nodes here: #1236506 #1236674
#26354 [layer-1/enrichment/evidence, this run] G2309, head to will/desire, bears the verb in Mat 15:28 and Rev 22:17; the head names willing and the granting or the invitation is read from the verse.
    nodes here: #1407335 #1514898; traces #26348
#26355 [layer-1/enrichment/evidence, this run] G2309, head to will/desire, bears the verb in Heb 10:5 and Heb 10:8; the head names willing and the negation is read from the clause.
    nodes here: #1502533 #1502541; traces #26349
#26357 [layer-1/enrichment/evidence, this run] H0183, head to desire, bears the participle in Amo 5:18; the head names desire and the wrong in it is read from the woe.
    nodes here: #1389644; traces #26351
#26358 [layer-1/enrichment/evidence, this run] H2654A, head to delight in, bears the verb in Job 13:3 and Job 33:32; the head names delight, which is more than wishing, so the sense of wanting to act rests on the infinitive.
    nodes here: #1236506 #1236674; traces #26352
