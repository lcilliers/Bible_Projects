# read2 packet: desire / desire; desired; desires; desiring; desirous -- step 2.1 (what stands with the subgroup's words in each verse, read from the stored structure) -- part 7 of 8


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
## Ecc 6:2 (Eccl.6.2)
a man to whom God gives wealth, possessions, and honor, so that he lacks nothing of all that he desires, yet God does not give him power to enjoy them, but a stranger enjoys them. This is vanity; it is a grievous evil.
 #1287484 0 man | H0376I HNcmsa
 #1287485 1 whom | H0834A HTr
 #1287486 2 God | H0430G HNcmpa party=divine unit "God" x4 head
 #1287487 2 [the] | H9009 HTd unit "God" x4 prefix
 #1287488 2 to/for | H9005 HRd unit "God" x4 prefix
 #1287489 2 him | H9033 HSp3ms unit "God" x4 suffix
 #1287490 3 gives | H5414G HVqi3ms
 #1287491 4 wealth | H6239 HNcmsa
 #1287492 5 possessions | H5233 HNcmpa unit "possessions" x2 head
 #1287493 5 and | H9002 HC unit "possessions" x2 prefix
 #1287494 6 honor | H3519 HNcmsa unit "honor" x2 head
 #1287495 6 and | H9002 HC unit "honor" x2 prefix
 #1287496 7 he | H5315I HNcfsc unit "he" x2 head
 #1287497 7 to/for | H9005 HR unit "he" x2 prefix
 #1287498 8 lacks | H2638 HAamsa unit "lacks" x2 head
 #1287499 8 he | H9043 HSp3ms unit "lacks" x2 suffix
 #1287500 9 nothing | H0369 HNcmsc unit "nothing" x2 head
 #1287501 9 and | H9002 HC unit "nothing" x2 prefix
 #1287502 10 all | H3605 HNcmsa unit "all" x3 head
 #1287503 10 from | H9006 HR unit "all" x3 prefix
 #1287504 10 his | H9023 HSp3ms unit "all" x3 suffix
 #1287505 11 that | H0834A HTr
*#1287506 12 desires | H0183 HVti3ms
 #1287507 13 God | H0430G HNcmpa party=divine unit "God" x3 head
 #1287508 13 [the] | H9009 HTd unit "God" x3 prefix
 #1287509 13 him | H9033 HSp3ms unit "God" x3 suffix
 #1287510 14 not | H3808 HTn NEGATOR unit "not" x2 head
 #1287511 14 and | H9002 HC unit "not" x2 prefix
 #1287512 15 power | H7980 HVhi3ms
 #1287513 16 enjoy | H0398 HVqcc unit "enjoy" x2 head
 #1287514 16 to/for | H9005 HR unit "enjoy" x2 prefix
 #1287515 17 but | H3588A HTc unit "but" x3 content_part
 #1287516 17 but | H4480A HRd unit "but" x3 content_part
 #1287517 17 him | H9033 HSp3ms unit "but" x3 suffix
 #1287518 18 stranger | H0376G HNcmsa party=human unit "stranger" x2 content_part
 #1287519 18 stranger | H5237 HAamsa unit "stranger" x2 content_part
 #1287520 19 enjoys | H0398 HVqi3ms
 #1287521 20 This | H2088 HTm unit "This" x2 head
 #1287522 20 him | H9033 HSp3ms unit "This" x2 suffix
 #1287523 21 vanity | H1892 HNcmsa
 #1287524 22 it | H1931 HPp3ms
 #1287525 23 grievous | H7451A HAamsa
 #1287526 24 evil | H2483 HNcmsa unit "evil" x2 head
 #1287527 24 and | H9002 HC unit "evil" x2 prefix

## Gen 3:6 (Gen.3.6)
So when the woman saw that the tree was good for food, and that it was a delight to the eyes, and that the tree was to be desired to make one wise, she took of its fruit and ate, and she also gave some to her husband who was with her, and he ate.
 #994204 0 woman | H0802G HNcfsa party=human unit "woman" x2 head
 #994205 0 [the] | H9009 HTd unit "woman" x2 prefix
 #994206 1 saw | H7200G HVqw3fs
 #994207 2 tree | H6086H HNcmsa unit "tree" x2 head
 #994208 2 [the] | H9009 HTd unit "tree" x2 prefix
 #994209 3 good | H2896B HAamsa unit "good" x2 content_part
 #994210 3 good | H3588A HTc unit "good" x2 content_part
 #994211 4 food | H3978 HNcmsa unit "food" x2 head
 #994212 4 to/for | H9005 HR unit "food" x2 prefix
 #994213 5 it | H1931 HPp3ms
 #994214 6 delight | H8378 HNcfsa unit "delight" x3 content_part
 #994215 6 delight | H3588A HTc unit "delight" x3 content_part
 #994216 6 and | H9002 HC unit "delight" x3 prefix
 #994217 7 eyes | H5869A HNcfda unit "eyes" x2 head
 #994218 7 to/for | H9005 HRd unit "eyes" x2 prefix
 #994219 8 tree | H6086H HNcmsa unit "tree" x2 head
 #994220 8 [the] | H9009 HTd unit "tree" x2 prefix
*#994221 9 desired | H2530A HVNrmsa
 #994222 10 one wise | H7919A HVhcc unit "one wise" x2 head
 #994223 10 to/for | H9005 HR unit "one wise" x2 prefix
 #994224 11 took | H3947G HVqw3fs
 #994225 12 fruit | H6529 HNcmsc unit "fruit" x2 head
 #994226 12 from | H9006 HR unit "fruit" x2 prefix
 #994227 13 ate | H0398 HVqw3fs unit "ate" x2 head
 #994228 13 his | H9023 HSp3ms unit "ate" x2 suffix
 #994229 14 also | H1571 HD
 #994230 15 gave | H5414G HVqw3fs
 #994231 16 husband | H0376H HNcmsc unit "husband" x2 head
 #994232 16 to/for | H9005 HR unit "husband" x2 prefix
 #994233 17 ate | H0398 HVqw3ms unit "ate" x4 content_part
 #994234 17 her | H9024 HSp3fs unit "ate" x4 suffix
 #994235 17 with | H5973A HRd unit "ate" x4 content_part
 #994236 17 her | H9034 HSp3fs unit "ate" x4 suffix

## Psa 19:10 (Ps.19.10)
More to be desired are they than gold, even much fine gold; sweeter also than honey and drippings of the honeycomb.
*#1263531 0 desired | H2530A HVNrmpa unit "desired" x2 head
 #1263532 0 [the] | H9009 HTd unit "desired" x2 prefix
 #1263533 1 than | H9006 HR
 #1263534 2 gold | H2091 HNcmsa
 #1263535 3 much | H7227A HAamsa
 #1263536 4 fine gold | H6337 HNcmsa
 #1263537 5 sweeter | H4966 HAampa unit "sweeter" x2 head
 #1263538 5 and | H9002 HC unit "sweeter" x2 prefix
 #1263539 6 from | H9006 HR unit "than" x2 prefix
 #1263540 6 and | H9002 HC unit "than" x2 prefix
 #1263541 7 honey | H1706 HNcmsa unit "honey" x2 head
 #1263542 7 from | H9006 HR unit "honey" x2 prefix
 #1263543 8 drippings | H5317 HNcfsc unit "drippings" x2 head
 #1263544 8 and | H9002 HC unit "drippings" x2 prefix
 #1263545 9 honeycomb | H6688 HNcmpa

## Psa 68:16 (Ps.68.16)
Why do you look with hatred, O many-peaked mountain, at the mount that God desired for his abode, yes, where the Lord will dwell forever?
 #1263562 0 Why | H4100 HPi unit "Why" x2 head
 #1263563 0 to/for | H9005 HR unit "Why" x2 prefix
 #1263564 1 hatred | H7520 HVpi2mp
 #1263565 2 many-peaked | H1386 HNcmpa
 #1263566 3 mountain | H2022G HNcmpa unit "mountain" x2 head
 #1263567 3 [emph.?] | H9013 HSn unit "mountain" x2 suffix
 #1263568 4 mount | H2022G HNcmsa unit "mount" x2 head
 #1263569 4 [the] | H9009 HTd unit "mount" x2 prefix
 #1263570 5 God | H0430G HNcmpa party=divine
*#1263571 6 desired | H2530A HVqp3ms
 #1263572 7 abode | H3427 HVqcc unit "abode" x2 head
 #1263573 7 to/for | H9005 HR unit "abode" x2 prefix
 #1263574 8 yes | H0637 HTj unit "yes" x2 head
 #1263575 8 him | H9033 HSp3ms unit "yes" x2 suffix
 #1263576 9 Lord | H3068G HNpt party=divine
 #1263577 10 dwell | H7931 HVqi3ms
 #1263578 11 forever | H5331 HNcmsa unit "forever" x2 head
 #1263579 11 to/for | H9005 HR unit "forever" x2 prefix

## Pro 6:25 (Prov.6.25)
Do not desire her beauty in your heart, and do not let her capture you with her eyelashes;
 #1280181 0 not | H0408 HTn NEGATOR
*#1280182 1 desire | H2530A HVqj2ms
 #1280183 2 beauty | H3308 HNcmsc
 #1280184 3 heart | H3824 HNcmsc unit "heart" x3 head
 #1280185 3 in/on/with | H9003 HR unit "heart" x3 prefix
 #1280186 3 her | H9024 HSp3fs unit "heart" x3 suffix
 #1280187 4 not | H0408 HTn NEGATOR unit "not" x3 head
 #1280188 4 and | H9002 HC unit "not" x3 prefix
 #1280189 4 your | H9021 HSp2ms unit "not" x3 suffix
 #1280190 5 capture | H3947G HVqj3fs
 #1280191 6 eyelashes | H6079 HNcmpc unit "eyelashes" x4 head
 #1280192 6 in/on/with | H9003 HR unit "eyelashes" x4 prefix
 #1280193 6 her | H9024 HSp3fs unit "eyelashes" x4 suffix
 #1280194 6 you | H9031 HSp2ms unit "eyelashes" x4 suffix

## Isa 1:29 (Isa.1.29)
For they shall be ashamed of the oaks that you desired; and you shall blush for the gardens that you have chosen.
 #1307337 0 For | H3588A HTc
 #1307338 1 ashamed | H0954 HVqi3mp
 #1307339 2 oaks | H0352D HNcmpa unit "oaks" x2 head
 #1307340 2 from | H9006 HR unit "oaks" x2 prefix
 #1307341 3 that | H0834A HTr
*#1307342 4 desired | H2530A HVqp2mp
 #1307343 5 blush | H2659 HVqu2mp
 #1307344 6 gardens | H1593 HNcfpa unit "gardens" x3 head
 #1307345 6 from | H9006 HR unit "gardens" x3 prefix
 #1307346 6 [the] | H9009 HTd unit "gardens" x3 prefix
 #1307347 7 that | H0834A HTr
 #1307348 8 chosen | H0977 HVqp2mp

## Isa 53:2 (Isa.53.2)
For he grew up before him like a young plant, and like a root out of dry ground; he had no form or majesty that we should look at him, and no beauty that we should desire him.
 #1307369 0 up | H5927G HVqw3ms
 #1307370 1 before | H6440G HNcmpc unit "before" x2 head
 #1307371 1 to/for | H9005 HR unit "before" x2 prefix
 #1307372 2 young plant | H3126 HNcmsa unit "young plant" x2 head
 #1307373 2 like/as | H9004 HRd unit "young plant" x2 prefix
 #1307374 3 root | H8328 HNcmsa unit "root" x4 head
 #1307375 3 like/as | H9004 HRd unit "root" x4 prefix
 #1307376 3 and | H9002 HC unit "root" x4 prefix
 #1307377 3 his | H9023 HSp3ms unit "root" x4 suffix
 #1307378 4 out | H9006 HR
 #1307379 5 dry | H6723 HNcfsa
 #1307380 6 ground | H0776H HNcfsc
 #1307381 7 no | H3808 HTn NEGATOR
 #1307382 8 form | H8389 HNcmsa
 #1307383 9 or | H3808 HTn NEGATOR unit "or" x4 head
 #1307384 9 and | H9002 HC unit "or" x4 prefix
 #1307385 9 to/for | H9005 HR unit "or" x4 prefix
 #1307386 9 him | H9033 HSp3ms unit "or" x4 suffix
 #1307387 10 majesty | H1926 HNcmsa
 #1307388 11 look | H7200G HVqu1cp
 #1307389 12 no | H3808 HTn NEGATOR unit "no" x3 head
 #1307390 12 and | H9002 HC unit "no" x3 prefix
 #1307391 12 him | H9033 HSp3ms unit "no" x3 suffix
 #1307392 13 beauty | H4758 HNcmsa
*#1307393 14 desire | H2530A HVqu1cp
 #1307394 15 him | H9033 HSp3ms

## 1Pe 3:10 (1Pet.3.10)
For “Whoever desires to love life and see good days, let him keep his tongue from evil and his lips from speaking deceit;
 #1508410 0 For | G1063 CONJ
*#1508411 1 desires to | G2309 V-PAP-NSM
 #1508412 2 love | G0025 V-PAN
 #1508413 3 life | G2222 N-ASF
 #1508414 4 and | G2532 CONJ
 #1508415 5 see | G1492H V-2AAN
 #1508416 6 good | G0018 A-APF
 #1508417 7 days | G2250 N-APF
 #1508418 8 keep | G3973 V-AAM-3S
 #1508419 9 his | G0846 P-GSM
 #1508420 10 tongue | G1100 N-ASF
 #1508421 11 from | G0575 PREP
 #1508422 12 evil | G2556G A-GSN
 #1508423 13 and | G2532 CONJ
 #1508424 14 his | G0846 P-GSM
 #1508425 15 lips | G5491 N-APN
 #1508426 16 from | G3361 PRT-N NEGATOR
 #1508427 17 speaking | G2980 V-AAN
 #1508428 18 deceit | G1388 N-ASM

## Deu 12:15 (Deut.12.15)
“ However, you may slaughter and eat meat within any of your towns, as much as you desire, according to the blessing of the Lord your God that he has given you. The unclean and the clean may eat of it, as of the gazelle and as of the deer.
 #1079455 0 However | H7535 HD
 #1079456 1 slaughter | H2076 HVqi2ms unit "slaughter" x2 head
 #1079457 1 your | H9021 HSp2ms unit "slaughter" x2 suffix
 #1079458 2 eat | H0398 HVqq2ms
 #1079459 3 meat | H1320 HNcmsa
 #1079460 4 any | H3605 HNcmsc unit "any" x2 head
 #1079461 4 in/on/with | H9003 HR unit "any" x2 prefix
 #1079462 5 towns | H8179H HNcmpc unit "towns" x5 content_part
 #1079463 5 to/for | H9005 HR unit "towns" x5 prefix
 #1079464 5 you | H9031 HSp2ms unit "towns" x5 suffix
 #1079465 5 towns | H3605 HNcmsc unit "towns" x5 content_part
 #1079466 5 in/on/with | H9003 HR unit "towns" x5 prefix
 #1079467 6 you | H5315I HNcfsc
*#1079468 7 desire | H0185 HNcfsc
 #1079469 8 according | H9004 HR
 #1079470 9 blessing | H1293 HNcfsc
 #1079471 10 Lord | H3068G HNpt party=divine
 #1079472 11 God | H0430G HNcmpc party=divine
 #1079473 12 that | H0834A HTr unit "that" x2 head
 #1079474 12 your | H9021 HSp2ms unit "that" x2 suffix
 #1079475 13 given | H5414G HVqp3ms
 #1079476 14 unclean | H2931 HAamsa unit "unclean" x3 head
 #1079477 14 [the] | H9009 HTd unit "unclean" x3 prefix
 #1079478 14 your | H9021 HSp2ms unit "unclean" x3 suffix
 #1079479 15 clean | H2889 HAamsa unit "clean" x3 head
 #1079480 15 and | H9002 HC unit "clean" x3 prefix
 #1079481 15 [the] | H9009 HTd unit "clean" x3 prefix
 #1079482 16 eat | H0398 HVqi3ms
 #1079483 17 gazelle | H6643B HNcmsa unit "gazelle" x3 head
 #1079484 17 like/as | H9004 HRd unit "gazelle" x3 prefix
 #1079485 17 him | H9033 HSp3ms unit "gazelle" x3 suffix
 #1079486 18 deer | H0354 HNcmsa unit "deer" x3 head
 #1079487 18 and | H9002 HC unit "deer" x3 prefix
 #1079488 18 like/as | H9004 HRd unit "deer" x3 prefix

## 1Ki 9:1 (1Kgs.9.1)
As soon as Solomon had finished building the house of the Lord and the king’s house and all that Solomon desired to build,
 #1163406 0 Solomon | H8010 HNpm party=human
 #1163407 1 finished | H3615G HVpcc unit "finished" x3 content_part
 #1163408 1 like/as | H9004 HR unit "finished" x3 prefix
 #1163409 1 finished | H1961 HVqw3ms unit "finished" x3 content_part
 #1163410 2 building | H1129 HVqcc unit "building" x2 head
 #1163411 2 to/for | H9005 HR unit "building" x2 prefix
 #1163412 3 house | H1004Q HNcmsc unit "house" x2 content_part
 #1163413 3 house | H0853 HTo unit "house" x2 content_part
 #1163414 4 Lord | H3068G HNpt party=divine
 #1163415 5 king’s | H4428G HNcmsa unit "king’s" x2 head
 #1163416 5 [the] | H9009 HTd unit "king’s" x2 prefix
 #1163417 6 house | H1004B HNcmsc unit "house" x3 content_part
 #1163418 6 house | H0853 HTo unit "house" x3 content_part
 #1163419 6 and | H9002 HC unit "house" x3 prefix
 #1163420 7 all | H3605 HNcmsc unit "all" x3 content_part
 #1163421 7 all | H0853 HTo unit "all" x3 content_part
 #1163422 7 and | H9002 HC unit "all" x3 prefix
 #1163423 8 Solomon | H8010 HNpm party=human
*#1163424 9 desired | H2837 HNcmsc unit "desired" x2 content_part
*#1163425 9 desired | H2654A HVqp3ms unit "desired" x2 content_part
 #1163426 10 build | H6213H HVqcc unit "build" x3 content_part
 #1163427 10 to/for | H9005 HR unit "build" x3 prefix
 #1163428 10 build | H0834A HTr unit "build" x3 content_part

## Psa 73:25 (Ps.73.25)
Whom have I in heaven but you? And there is nothing on earth that I desire besides you.
 #1264007 0 Whom | H4310 HPi
 #1264008 1 heaven | H8064 HNcmpa unit "heaven" x4 head
 #1264009 1 in/on/with | H9003 HRd unit "heaven" x4 prefix
 #1264010 1 to/for | H9005 HR unit "heaven" x4 prefix
 #1264011 1 me | H9030 HSp1bs unit "heaven" x4 suffix
 #1264012 2 earth | H0776G HNcfsa unit "earth" x2 head
 #1264013 2 in/on/with | H9003 HRd unit "earth" x2 prefix
*#1264014 3 desire | H2654A HVqp1cs unit "desire" x3 content_part
 #1264015 3 you | H9031 HSp2ms unit "desire" x3 suffix
*#1264016 3 desire | H3808 HTn NEGATOR unit "desire" x3 content_part
 #1264017 4 besides | H5973A HR unit "besides" x2 head
 #1264018 4 and | H9002 HC unit "besides" x2 prefix

## Psa 34:12 (Ps.34.12)
What man is there who desires life and loves many days, that he may see good?
 #1264075 0 What | H4310 HPi
 #1264076 1 man | H0376G HNcmsa party=human unit "man" x2 head
 #1264077 1 [the] | H9009 HTd unit "man" x2 prefix
*#1264078 2 desires | H2655 HAamsa unit "desires" x2 head
 #1264079 2 [the] | H9009 HTd unit "desires" x2 prefix
 #1264080 3 life | H2416E HNcmpa
 #1264081 4 loves | H0157G HVqrmsa
 #1264082 5 days | H3117G HNcmpa
 #1264083 6 see | H7200G HVqcc unit "see" x2 head
 #1264084 6 to/for | H9005 HR unit "see" x2 prefix
 #1264085 7 good | H2896B HAamsa

## 1Ki 5:10 (1Kgs.5.10)
So Hiram supplied Solomon with all the timber of cedar and cypress that he desired,
 #1163429 0 Hiram | H2438G HNpm party=human unit "Hiram" x2 content_part
 #1163430 0 Hiram | H1961 HVqw3ms unit "Hiram" x2 content_part
 #1163431 1 supplied | H5414G HVqrmsa
 #1163432 2 Solomon | H8010 HNpm party=human unit "Solomon" x2 head
 #1163433 2 to/for | H9005 HR unit "Solomon" x2 prefix
 #1163434 3 timber | H6086G HNcmpc
 #1163435 4 cedar | H0730 HNcmpa
 #1163436 5 cypress | H1265 HNcmpa unit "cypress" x3 content_part
 #1163437 5 cypress | H6086G HNcmpc unit "cypress" x3 content_part
 #1163438 5 and | H9002 HC unit "cypress" x3 prefix
*#1163439 6 desired | H2656 HNcmsc unit "desired" x3 content_part
 #1163440 6 his | H9023 HSp3ms unit "desired" x3 suffix
*#1163441 6 desired | H3605 HNcmsc unit "desired" x3 content_part

## 1Ki 9:11 (1Kgs.9.11)
and Hiram king of Tyre had supplied Solomon with cedar and cypress timber and gold, as much as he desired, King Solomon gave to Hiram twenty cities in the land of Galilee.
 #1163442 0 Hiram | H2438G HNpm party=human
 #1163443 1 king | H4428G HNcmsc
 #1163444 2 Tyre | H6865 HNpl
 #1163445 3 supplied | H5375H HVpp3ms
 #1163446 4 Solomon | H8010 HNpm party=human unit "Solomon" x2 content_part
 #1163447 4 Solomon | H0853 HTo unit "Solomon" x2 content_part
 #1163448 5 cedar | H0730 HNcmpa unit "cedar" x3 content_part
 #1163449 5 cedar | H6086G HNcmpc unit "cedar" x3 content_part
 #1163450 5 in/on/with | H9003 HR unit "cedar" x3 prefix
 #1163451 6 cypress | H1265 HNcmpa
 #1163452 7 timber | H6086G HNcmpc unit "timber" x3 head
 #1163453 7 and | H9002 HC unit "timber" x3 prefix
 #1163454 7 in/on/with | H9003 HR unit "timber" x3 prefix
 #1163455 8 gold | H2091 HNcmsa unit "gold" x3 head
 #1163456 8 and | H9002 HC unit "gold" x3 prefix
 #1163457 8 in/on/with | H9003 HRd unit "gold" x3 prefix
 #1163458 9 much | H3605 HNcmsc unit "much" x2 head
 #1163459 9 to/for | H9005 HR unit "much" x2 prefix
*#1163460 10 desired | H2656 HNcmsc
 #1163461 11 King | H4428G HNcmsa unit "King" x2 head
 #1163462 11 [the] | H9009 HTd unit "King" x2 prefix
 #1163463 12 Solomon | H8010 HNpm party=human
 #1163464 13 gave to | H5414G HVqi3ms unit "gave to" x3 content_part
 #1163465 13 his | H9023 HSp3ms unit "gave to" x3 suffix
 #1163466 13 gave to | H0227A HD unit "gave to" x3 content_part
 #1163467 14 Hiram | H2438G HNpm party=human unit "Hiram" x2 head
 #1163468 14 to/for | H9005 HR unit "Hiram" x2 prefix
 #1163469 15 twenty | H6242 HNcmpa
 #1163470 16 cities | H5892B HNcfsa
 #1163471 17 land | H0776G HNcfsc unit "land" x2 head
 #1163472 17 in/on/with | H9003 HR unit "land" x2 prefix
 #1163473 18 Galilee | H1551 HNpl unit "Galilee" x2 head
 #1163474 18 [the] | H9009 HTd unit "Galilee" x2 prefix

## Job 31:16 (Job.31.16)
“ If I have withheld anything that the poor desired, or have caused the eyes of the widow to fail,
 #1240889 0 If | H0518A HTc
 #1240890 1 withheld | H4513 HVqi1cs
 #1240891 2 poor | H1800 HAampa
*#1240892 3 desired | H2656 HNcmsc unit "desired" x2 head
 #1240893 3 from | H9006 HR unit "desired" x2 prefix
 #1240894 4 eyes | H5869A HNcfdc unit "eyes" x2 head
 #1240895 4 and | H9002 HC unit "eyes" x2 prefix
 #1240896 5 widow | H0490 HNcfsa
 #1240897 6 fail | H3615J HVpi1cs

## Psa 107:30 (Ps.107.30)
Then they were glad that the waters were quiet, and he brought them to their desired haven.
 #1264114 0 glad | H8055 HVqw3mp
 #1264115 1 quiet | H8367 HVqi3mp unit "quiet" x2 content_part
 #1264116 1 quiet | H3588A HTc unit "quiet" x2 content_part
 #1264117 2 brought | H5148 HVhw3ms
 #1264118 3 their | H9028 HSp3mp
*#1264119 4 desired | H2656 HNcmsc
 #1264120 5 haven | H4231 HNcmsc unit "haven" x3 content_part
 #1264121 5 them | H9038 HSp3mp unit "haven" x3 suffix
 #1264122 5 haven | H0413 HR unit "haven" x3 content_part

## Pro 3:15 (Prov.3.15)
She is more precious than jewels, and nothing you desire can compare with her.
 #1280565 0 precious | H3368 HAafsa
 #1280566 1 than | H1931 HPp3fs unit "than" x2 head
 #1280567 1 from | H9006 HR unit "than" x2 prefix
 #1280568 2 jewels | H6443 HNcmpa
 #1280569 3 nothing | H3605 HNcmsc unit "nothing" x3 content_part
 #1280570 3 and | H9002 HC unit "nothing" x3 prefix
 #1280571 3 nothing | H3808 HTn NEGATOR unit "nothing" x3 content_part
*#1280572 4 desire | H2656 HNcmpc
 #1280573 5 can compare | H7737A HVqi3mp unit "can compare" x2 head
 #1280574 5 your | H9021 HSp2ms unit "can compare" x2 suffix
 #1280575 6 in/on/with | H9003 HR unit "her" x2 prefix
 #1280576 6 her | H9034 HSp3fs unit "her" x2 suffix

## Pro 8:11 (Prov.8.11)
for wisdom is better than jewels, and all that you may desire cannot compare with her.
 #1280577 0 for | H3588A HTc
 #1280578 1 wisdom | H2451 HNcfsa
 #1280579 2 better | H2896A HAafsa
 #1280580 3 than | H9006 HR
 #1280581 4 jewels | H6443 HNcmpa
 #1280582 5 all | H3605 HNcmsc unit "all" x2 head
 #1280583 5 and | H9002 HC unit "all" x2 prefix
*#1280584 6 desire | H2656 HNcmpa
 #1280585 7 cannot | H3808 HTn NEGATOR
 #1280586 8 compare | H7737A HVqi3mp
 #1280587 9 in/on/with | H9003 HR unit "her" x2 prefix
 #1280588 9 her | H9034 HSp3fs unit "her" x2 suffix

## Pro 19:2 (Prov.19.2)
Desire without knowledge is not good, and whoever makes haste with his feet misses his way.
*#1280750 0 Desire | H1571 HD unit "Desire" x2 content_part
*#1280751 0 Desire | H5315J HNcfsa unit "Desire" x2 content_part
 #1280752 1 without | H3808 HTn NEGATOR unit "without" x2 head
 #1280753 1 in/on/with | H9003 HR unit "without" x2 prefix
 #1280754 2 knowledge | H1847 HNcfsa
 #1280755 3 not | H3808 HTn NEGATOR
 #1280756 4 good | H2896A HAamsa
 #1280757 5 makes haste | H0213 HVqrmsa
 #1280758 6 feet | H7272 HNcfda unit "feet" x2 head
 #1280759 6 in/on/with | H9003 HR unit "feet" x2 prefix
 #1280760 7 way | H2398 HVqrmsa

EXISTING OBSERVATIONS (nature evidence or unmarked) on this part's occurrences:
#15948 [prior-capture/statement/evidence, this run] In Pro 19:2, Isa 56:11 and Song 6:12 the nephesh word stands beside a want of knowing: desire said to be without knowledge, an appetite in shepherds said to have no understanding, and a desire that acted before the speaker was aware.
    nodes here: #1280751 #1280754 #1280756 #1289200 #1289201 #1280756; 9 elsewhere
#16996 [prior-capture/statement/evidence, this run] Data notes: Jer 4:19 I writhe in pain is tagged H3176G to wait (M68); the Kethiv and Qere allow yahal, wait, or hul, writhe [lexical; verify], and the ESV follows hul. 2Sa 18:14 waste time and heart of Absalom (literal heart; M68). Psa 58:2 deal out and Psa 78:50 made a path are tagged to envy (H6424 palas, weigh or level; M28). Pro 9:4, 16 turn in here (M11); Luk 4:1, 14 returned (travel, M11). High places taken away beside heart wholly true (1Ki 15:14; 2Ch 15:17; 20:33; 17:6; M11). Jon 1:4 the ship threatened, thought, to break up (H2803 devise, M64), a lexical curiosity. Lev 7:18 credited; Exo 35:35 and 36:8 designer and skillfully (M64), which tie back to wise of heart as skill (Batch B 2.1). Col 2:1 face and Gal 1:16 anyone (G4561 flesh behind idioms). Job 7:5 my skin hardens (literal body; M75). Flesh is meat and nephesh is appetite in the Deuteronomy meat laws (Deu 12:15, 20-21; 14:26): because you crave meat renders your nephesh desires (d0/d1); here nephesh is plainly appetite, kept in 1.1. Distance note: positions are in original-language word order [verify]; d0 means one token carries both tags (Deu 12:20 crave as nephesh and desire; 2Pe 2:10 lust as flesh and desire).
    nodes here: #1079459 #1079467 #1068247 #1068260 #1075495 #1068268 #1068261 #1068251 #1068255; 26 elsewhere
#16997 [prior-capture/statement/evidence, this run] Plain appetite: "because you crave meat [*your soul desires*], you may eat meat whenever you desire" (Deu 12:20, d0); "whatever your appetite craves" (Deu 14:26); "as much as you desire" (Deu 12:15, 21); "if the man said … take as much as you wish [*your soul desires*]" (1Sa 2:16)
    nodes here: #1079467 #1079468 #1075495 #1075497; 2 elsewhere
#17008 [prior-capture/statement/evidence, this run] Heart-desire toward sin: "Do not desire her beauty in your heart" (Pro 6:25); "everyone who looks at a woman with lustful intent has already committed adultery with her in his heart" (Mat 5:28); "God gave them up in the lusts of their hearts" (Rom 1:24); "flee youthful passions … call on the Lord from a pure heart" (2Ti 2:22)
    nodes here: #1280182 #1280184
#17039 [prior-capture/statement/evidence, this run] Unsatisfied soul: "a man to whom God gives wealth … so that he lacks nothing of all that he desires [*for his nephesh*], yet God does not give him power to enjoy them" (Ecc 6:2); "his soul is not satisfied with life's good things" (Ecc 6:3).
    nodes here: #1287491 #1287496 #1287498 #1287506 #1287512 #1287496 #1287498 #1287512; 2 elsewhere
#17041 [prior-capture/statement/evidence, this run] Desire without knowledge: "Desire [*nephesh*] without knowledge is not good" (Pro 19:2; Batch B §1.5).
    nodes here: #1280751 #1280754 #1280756 #1280756
#17446 [prior-capture/statement/evidence, this run] Worth and taste. *"More to be desired are they than gold, even much fine gold; sweeter also than honey"* (Psa 19:10).
    nodes here: #1263531 #1263536
#17550 [prior-capture/statement/evidence, this run] Pro 8:11 has the same shape as Pro 3:15, which group F placed in 10.6 *Precious*: what you desire measures wisdom's worth. Under the guide, both belong to the M16 read-back.
    nodes here: #1280578 #1280584 #1280565 #1280572
#17626 [prior-capture/statement/evidence, this run] On God himself, after envy: "there is nothing on earth that I desire besides you. My flesh and my heart may fail" (Psa 73:25–26), from the man who "was envious of the arrogant" (73:3).
    nodes here: #1264014; 5 elsewhere
#17800 [prior-capture/statement/evidence, this run] At Pro 3:15 wisdom is weighed against the things a person desires, not against jewels alone: the scale holds the wants of the person on its other side.
    nodes here: #1280572
#17871 [prior-capture/statement/evidence, this run] What the inner being does. The psalm does not command anyone to want life. It assumes the want and asks it as a question: *"What man is there who desires life and loves many days, that he may see good?"* (Psa 34:12). The want has an aim: "that he may see good". Days are wanted for what can be seen in them.
    nodes here: #1264078 #1264080 #1264081 #1264085 #1264080 #1264085
#17912 [prior-capture/statement/evidence, this run] The phrase recurs.: *"And God saw that it was good"* (Gen 1:25). After man is made: *"God saw everything that he had made, and behold, it was very good"* (1:31). The first seeing in Scripture is God's. It looks at what he made and approves it.; The trees he made are *"pleasant to the sight and good for food"* (Gen 2:9).; Then: *"So when the woman saw that the tree was good for food, and that it was a delight to the eyes, and that the tree was to be desired to make one wise, she took of its fruit and ate"* (3:6).
    nodes here: #994209 #994214 #994221 #994222 #994209 #994209; 4 elsewhere
#19472 [prior-capture/statement/evidence, this run] Paired: named alongside the choosing as a parallel act (10): Refuse: Isa 7:15, Isa 7:16; Reject: Job 34:33; Know: Job 34:4 (*"Let us choose what is right; let us know among ourselves what is good"*), Job 34:33; Envy: Pro 3:31 (*"Do not envy … and do not choose"*); Desire: Isa 1:29 (*"the oaks that you desired … the gardens that you have chosen"*); The soul's delight: Isa 66:3 (*"These have chosen their own ways, and their soul delights in their abominations"*); Hold fast: Isa 56:4 (*"who choose the things that please me and hold fast my covenant"*); Take care: Job 36:21
    nodes here: #1307342 #1307348; 28 elsewhere
#19594 [prior-capture/statement/evidence, this run] Outcome: Given as the reason, not narrated: *"wisdom is better than jewels, and all that you may desire cannot compare with her"* (v11).
    nodes here: #1280578 #1280579 #1280584 #1280579
#19659 [prior-capture/statement/evidence, this run] Choosing goes with desire and delight. It is paired with *"desired"* (1:29) and with the soul’s delight (66:3). In Isa 66 the delight word is the same on both sides, so the choice is a question of whose delight governs it.
    nodes here: #1307342; 1 elsewhere
#19686 [prior-capture/statement/evidence, this run] Proverbs 16:16 — "To get understanding is to be chosen rather than silver": The saying weighs one good against another: *"How much better to get wisdom than gold! To get understanding is to be chosen rather than silver."* "Better" is H2896A, and "to be chosen" is the choosing verb (H0977). To choose here is to prefer: to set one thing above another and take it. What is preferred is inward, wisdom and understanding, and what is passed over is wealth.; The same weighing is made at more length in Proverbs 3: *"the gain from her is better than gain from silver and her profit better than gold. She is more precious than jewels, and nothing you desire can compare with her"* (3:14–15). "Nothing you desire" uses the word for delight (H2656). Choosing wisdom means valuing her above everything a person delights in.; The saying stands among other sayings on how a person's ways are chosen and weighed. Each is its own saying, not an outcome of 16:16: *"All the ways of a man are pure in his own eyes, but the Lord weighs the spirit"* (16:2); *"The heart of man plans his way, but the Lord establishes his steps"* (16:9); *"There is a way that seems right to a man, but its end is the way to death"* (16:25); *"The lot is cast into the lap, but its every decision is from the Lord"* (16:33)
    nodes here: #1280565 #1280572; 9 elsewhere
#19845 [prior-capture/statement/evidence, this run] Desire and delight. Choosing comes paired with desire: *"the oaks that you desired … the gardens that you have chosen"* (Isa 1:29). It comes with the soul's delight: *"These have chosen their own ways, and their soul delights in their abominations"* (Isa 66:3).
    nodes here: #1307342 #1307348 #1307348; 8 elsewhere
#19848 [prior-capture/statement/evidence, this run] Preferring. To choose can be to weigh one good against another and set it above: *"How much better to get wisdom than gold! To get understanding is to be chosen rather than silver"* (Pro 16:16). Proverbs 3 sets the weighing against all desire: *"nothing you desire can compare with her"* (3:15).
    nodes here: #1280572; 6 elsewhere
#19873 [prior-capture/statement/evidence, this run] Shame at the thing chosen: *"they shall be ashamed of the oaks that you desired; and you shall blush for the gardens that you have chosen"* (Isa 1:29); *"you shall be put to shame"* (Isa 65:13); *"it is they who shall be put to shame"* (Isa 66:5).
    nodes here: #1307338 #1307342 #1307343 #1307348; 2 elsewhere
#25085 [lexical/term/evidence, this run] Gen 3:6 and Psa 19:10: chamad (to desire) as a Niphal participle: the object is described as desirable, the tree for making one wise and what the psalm praises above gold; no subject does the desiring in the clause.
    nodes here: #994221 #1263531
#25086 [lexical/term/evidence, this run] Psa 68:16: chamad (to desire) in the Qal perfect with God as subject: God desires the mount for his abode, and the many-peaked mountain looks on it with hatred.
    nodes here: #1263571
#25087 [lexical/term/evidence, this run] Isa 1:29: chamad (to desire) in the Qal perfect, second person plural: the people desired the oaks, set in parallel with the gardens they chose; the desire ends in shame and blushing.
    nodes here: #1307342
#25088 [lexical/term/evidence, this run] 1Ki 9:1: chaphets (to delight in, be pleased to do) in the Qal perfect with Solomon as subject and building as its aim; the ESV folds this verb and the noun chesheq (desire) into the one English word desired.
    nodes here: #1163425
#25089 [lexical/term/evidence, this run] 1Ki 5:10, 1Ki 9:11, 1Ki 10:13 and 2Ch 9:12: chephets (delight, desire) as a noun in construct with a suffix: the desire of the receiver sets the measure of what is supplied, Hiram to Solomon and Solomon to the queen of Sheba; the ESV renders the noun as a verb.
    nodes here: #1163439 #1163460 #1155309 #1202270
#25090 [lexical/term/evidence, this run] Job 31:16: chephets (desire) in construct with the poor: in his oath Job denies withholding what the poor desired, so their desire is what he owes to supply.
    nodes here: #1240892
#25091 [lexical/term/evidence, this run] Psa 107:30: chephets (desire) in construct with haven: the haven of their desire is the harbour the sailors long for, to which he brings them; the ESV renders the noun as the adjective desired.
    nodes here: #1264119
#25093 [lexical/term/evidence, this run] 1Ki 9:1 and 2Ch 8:6: chesheq (desire, thing desired) as a noun in construct with Solomon: his desire names the building he set out to do; its verb is chaphets at 1Ki 9:1 and chashaq at 2Ch 8:6, and the ESV renders noun and verb together as desired.
    nodes here: #1163424 #1211829
#25094 [lexical/face/evidence, this run] 1Ki 5:10: kol (the sum, entirety) in construct before chephets (desire): it gives the extent of the desire Hiram met; it is a quantifier with no sense of desiring of its own.
    nodes here: #1163441
#25096 [lexical/data-error/evidence, this run] 1Ki 5:10: the English word desired is stored on kol (H3605, the sum), a quantifier, while the noun of desire in the clause is chephets (H2656); the surface is placed on a code that does not carry it.
    nodes here: #1163441
#25100 [lexical/term/evidence, this run] 1Pe 3:10: thelo (to wish) as a present participle with an infinitive of loving life: the one who wants to love life and see good days is told to keep his tongue from evil; the wish is the condition the command answers.
    nodes here: #1508411
#25118 [lexical/term/evidence, this run] Ecc 6:2: avah (to desire) in the Hithpael imperfect: the man given wealth and honour lacks nothing he desires, and still the power to enjoy it is withheld and a stranger enjoys it; the desire is met in goods and not in enjoyment.
    nodes here: #1287506
#25120 [lexical/term/evidence, this run] Psa 34:12: chaphets (delighting in) as an adjective with life as its object, in parallel with loving many days: the psalm asks who wants life, and the want aims at seeing good.
    nodes here: #1264078
#25158 [lexical/term/evidence, this run] Deu 12:15, Deu 12:20 and Deu 12:21: avvah (desire) as a noun in construct with the soul: meat may be killed and eaten in the towns as the desire of the soul asks, away from the chosen place; the desire is allowed within the blessing given.
    nodes here: #1079468 #1068261 #1075497
#25161 [lexical/face/evidence, this run] Pro 19:2: gam (also, even) as a particle opening the proverb; it carries no sense of desiring of its own, and the ESV word Desire stands for the soul that lacks knowledge.
    nodes here: #1280750
#25162 [lexical/term/evidence, this run] Pro 6:25: chamad (to desire) in the Qal jussive, negated, with the beauty of the adulteress as object and the heart as its seat: the son is not to desire her, nor be captured by her eyelashes.
    nodes here: #1280182
#25163 [lexical/term/evidence, this run] Isa 53:2: chamad (to desire) in the Qal, first person plural, with the servant as object: he had no form, majesty or beauty that would draw the onlookers to desire him; the desire is denied for lack of anything to see.
    nodes here: #1307393
#25164 [lexical/data-error/evidence, this run] Pro 19:2: the English word Desire is stored on gam (H1571, also), a particle, while the word the ESV renders Desire is the soul of the clause; the surface is placed on a code that does not carry it.
    nodes here: #1280750
#25167 [lexical/term/evidence, this run] Psa 73:25: chaphets (to delight in) in the Qal perfect, first person, negated, with God as the one beside whom it seeks no other: the psalmist finds no delight on earth beside God, as he has no one in heaven but him.
    nodes here: #1264014
#25171 [lexical/term/evidence, this run] Pro 3:15 and Pro 8:11: chephets (thing desired) as a plural noun: the things a person desires cannot be weighed against wisdom; the noun names the objects of desire set on the scale.
    nodes here: #1280572 #1280584
#25173 [lexical/face/evidence, this run] Psa 73:25: lo (not) as the negator of chaphets (delight): it denies delight in anything on earth beside God, so the negation makes the desire of the psalmist exclusive.
    nodes here: #1264016
#25175 [lexical/face/evidence, this run] Pro 19:2: nephesh (soul, person) as the subject of the proverb: a soul without knowledge is not good, and haste misses the way; the ESV renders the soul as Desire, reading it as the appetite of the person.
    nodes here: #1280751
#25191 [lexical/data-error/evidence, this run] Psa 73:25: the English word desire is stored on lo (H3808, not), the negator, while the verb of desire in the clause is chaphets (H2654A); the surface is placed on a code that does not carry it.
    nodes here: #1264016
#25212 [layer-1/group/evidence, this run] Desirable: desire as a quality of an object that draws desire toward it, or the things desired set beside wisdom; it holds in Gen 3:6, Psa 19:10, Pro 3:15, Pro 8:11, Pro 19:22 and Isa 53:2.
    nodes here: #994221 #1263531 #1278399 #1307393 #1280572 #1280584; traces #25085 #25099 #25163 #25171
#25220 [layer-1/enrichment/evidence, this run] Wanting to do is borne out by G2309 thelo (to will, want to) and G1014 boulomai (to wish, intend) with an infinitive, as at Luk 14:28 and Act 22:30, and by H2654A chaphets (to be pleased to do) at Job 13:3 and Jer 42:22. At 1Ki 9:1 and 2Ch 8:6 the verb H2836A or H2654A stands with the noun H2837 chesheq (thing desired), so one surface carries both the act and its object. G0515 axioo (to deem fitting) at Act 28:22 adds a judgement, not a desire, and H0834A (which) at 1Ki 9:19 is a relative particle with no sense of wanting.
    nodes here: #1163424 #1163425 #1163884 #1163885 #1211828 #1211829 #1236506 #1236674 #1335685 #1431099 #1435785 #1438515 #1439743 #1462070 #1467659 #1467877 #1468247 #1483510 #1490488 #1490579 #1498571 #1498753 #1498825; traces #25208
#25224 [layer-1/enrichment/evidence, this run] Desirable is borne out by H2530A chamad in the Niphal, to be desirable, at Gen 3:6 and Psa 19:10, with the Qal at Isa 53:2 for a desire denied; by H2656 chephets in its sub-sense of what one takes delight in at Pro 3:15 and Pro 8:11; and by H8378 taavah as the thing desired at Pro 19:22. The three codes name the object desired, not the one who desires.
    nodes here: #994221 #1263531 #1278399 #1280572 #1280584 #1307393; traces #25212
#25226 [layer-1/enrichment/evidence, this run] Longing for a good yet to come is borne out by G1937 epithymeo (to long for) at Luk 17:22 and Luk 22:15, G3713 orego in the middle (to stretch oneself toward) at Heb 11:16, H0183 avah (wait longingly) at Amo 5:18 and Jer 17:16, and H2655 chaphets (desiring) at Psa 34:12. G2309 thelo at Luk 10:24, Heb 12:17 and Rev 22:17 gives a plain wish, which its range calls an unimpassioned act of the will; the longing there comes from the verse.
    nodes here: #1264078 #1325406 #1389644 #1431409 #1433964 #1436673 #1437267 #1502956 #1504011 #1508411 #1514898; traces #25214
#25234 [layer-2/face/evidence, this run] desire on H0185 avvah, a noun standing in construct with the soul, at Deu 12:15, Deu 12:20 and Deu 12:21 for eating meat in the towns and at 1Sa 23:20 for the wish of the king; the ESV renders the noun as a verb.
    nodes here: #1079468 #1068261 #1075497 #1131776; traces #25218 #25219
#25236 [layer-2/face/evidence, this run] desire on H5315J nephesh (soul: person) at Pro 19:2, opening the proverb; the ESV renders the soul as Desire, where the code names the person.
    nodes here: #1280751; traces #25216
#25241 [layer-2/face/evidence, this run] desire on H2530A chamad in the Qal with a person or a beauty as object, negated at Pro 6:25 and denied for lack of beauty at Isa 53:2.
    nodes here: #1280182 #1307393; traces #25210 #25212
#25257 [layer-2/face/evidence, this run] desired on H2530A chamad as a Niphal participle at Gen 3:6 and Psa 19:10: the word describes the object as desirable, with no one doing the desiring in the clause.
    nodes here: #994221 #1263531; traces #25212
#25258 [layer-2/face/evidence, this run] desired on H2530A chamad in the Qal perfect with a subject who desires: God and the mount at Psa 68:16, the people and the oaks at Isa 1:29.
    nodes here: #1263571 #1307342; traces #25209 #25210
#25260 [layer-2/face/evidence, this run] desired on H2656 chephets, a noun in construct with a suffix, rendered by the ESV as a verb or adjective: the measure of supply at 1Ki 5:10, 1Ki 9:11, 1Ki 10:13 and 2Ch 9:12, what the poor desired at Job 31:16, and the haven at Psa 107:30.
    nodes here: #1163439 #1163460 #1155309 #1202270 #1240892 #1264119; traces #25211 #25219
#25261 [layer-2/face/evidence, this run] desired on a verb with Solomon as subject and building as its aim: H2654A chaphets at 1Ki 9:1 and H2836A chashaq at 1Ki 9:19 and 2Ch 8:6.
    nodes here: #1163425 #1163884 #1211828; traces #25208
#25262 [layer-2/face/evidence, this run] desired also on H2837 chesheq, the noun of the thing desired, in construct with Solomon at 1Ki 9:1 and 2Ch 8:6, stored at the same position as the verb; one English word stands for verb and noun.
    nodes here: #1163424 #1211829; traces #25208
#25270 [layer-2/face/evidence, this run] desired is also stored on a function word at the position of its content code: the quantifier H3605 kol at 1Ki 5:10 and the relative particle H0834A at 1Ki 9:19 and Est 2:13; these codes carry no meaning of desire.
    nodes here: #1163441 #1163885 #1231772; traces #25208 #25219
#25278 [layer-2/face/evidence, this run] desires on H2655 chaphets at Psa 34:12, an adjective of delighting with life as its object, in a question of who.
    nodes here: #1264078; traces #25214
#25295 [layer-2/pairing/evidence, this run] A noun, adjective or possessive names whose desire it is: the poor at Job 31:16, the afflicted at Psa 10:17 and Isa 58:10, the living at Psa 145:16, those who fear at Psa 145:19, the righteous at Pro 10:24 and Pro 11:23, the sluggard at Pro 21:25, the great man at Mic 7:3, many prophets at Luk 10:24, the devil at Joh 8:44, his own at 1Cor 7:37, the younger widows at 1Ti 5:11, own at Jam 1:14 and 2Pe 3:3, and malcontents at Jude 16.
    nodes here: #1240892 #1261610 #1261572 #1262107 #1278654 #1278508 #1294111 #1393530 #1454286 #1498753 #1506396 #1509573 #1512255 #1240891 #1261611 #1261575 #1262108 #1278657 #1276166 #1278509 #1294108 #1393525 #1431405 #1454280 #1482996 #1498747 #1506389 #1506395 #1509572 #1512251; traces #25208 #25210 #25211 #25219
#25296 [layer-2/pairing/evidence, this run] A comparative or ranking word sets what is desired above another thing: more than gold and sweeter at Psa 19:10, more precious at Pro 3:15, better at Pro 8:11, far better at Phili 1:23, better at Heb 11:16, higher at 1Cor 12:31 and especially at 1Cor 14:1.
    nodes here: #1263531 #1494055 #1502956 #1483265 #1263535 #1263537 #1280565 #1280579 #1494062 #1494063 #1494064 #1502957 #1483266 #1483280; traces #25212 #25213 #25214 #25215
#25299 [layer-2/pairing/evidence, this run] A negator reaches the verb of comparing, with what is desired as subject, so the things desired are denied an equal to wisdom: Pro 3:15 and Pro 8:11.
    nodes here: #1280572 #1280584 #1280571 #1280585; traces #25212
#25301 [layer-2/pairing/evidence, this run] At Pro 19:2 a negator of lack (without) joins knowledge to the desire, and a negated predicate judges the desire so placed as not good.
    nodes here: #1280750 #1280751 #1280752 #1280755 #1280756; traces #25216
#25303 [layer-2/pairing/evidence, this run] At Ecc 6:2 a verb of lacking, negated in its clause, states that the desire is met in goods.
    nodes here: #1287506 #1287498; traces #25211
#25305 [layer-2/pairing/evidence, this run] At Isa 53:2 three negators deny form, majesty and beauty, the grounds on which the onlookers would desire him.
    nodes here: #1307393 #1307381 #1307383 #1307389; traces #25212
#25318 [layer-2/pairing/evidence, this run] In these verses the words near the subgroup word stand in another clause or reach another word (a parallel verb, the object, the speaker, a later saying); where the subgroup word has a qualifier of its own in one of them, a negator, a degree word or a comparative, it is recorded in the other qualifier findings of the subgroup, and otherwise it stands unqualified: Gen 3:6, Gen 4:7, Deu 5:21, Deu 12:15, Deu 12:21, Deu 14:26, Deu 18:6, Deu 18:16, 1Sa 18:25, 1Sa 23:20, 2Sa 19:38, 2Sa 23:5, 1Ki 9:11, Est 1:8, Job 13:3, Job 23:13, Job 33:32, Psa 35:25, Psa 68:16, Psa 132:14, Psa 140:8, Pro 6:25, Pro 13:2, Pro 13:19, Pro 19:22, Pro 21:10, Pro 23:6, Pro 24:1, Ecc 2:10, Ecc 6:2, Ecc 12:5, Isa 58:11, Jer 17:16, Jer 42:22, Jer 44:14, Eze 24:25, Amo 5:18, Mic 7:3, Mat 9:13, Mat 12:7, Mat 15:28, Mat 27:43, Mar 4:19, Luk 5:39, Luk 10:29, Luk 16:21, Luk 23:8, Luk 23:20, Joh 8:44, Act 22:30, Act 28:22, Rom 7:18, Rom 9:22, 1Cor 7:37, 1Cor 12:31, 1Cor 14:35, 1Cor 14:39, 2Cor 8:11, Gal 4:21, Gal 6:13, Eph 2:3, Eph 4:22, Phili 1:23, 1Th 2:8, 1Th 2:17, 1Ti 1:7, 1Ti 2:8, 1Ti 3:1, Heb 6:17, Heb 10:8, Heb 11:16, Heb 13:18, Jam 1:15, 1Pe 3:10, 2Pe 1:4, 2Pe 3:3, 1Jo 2:16, Jude 7, Jude 16, Rev 11:6 and Rev 22:17.
    nodes here: #994221 #993065 #993066 #1079468 #1075497 #1068269 #1068319 #1068321 #1068322 #1073826 #1125661 #1131776 #1144046 #1163460 #1233824 #1236506 #1240746 #1236674 #1263571 #1263518 #1276606 #1275755 #1278399 #1284867 #1294130 #1351947 #1351949 #1389644 #1407335 #1411906 #1435785 #1434191 #1438515 #1468247 #1474616 #1483510 #1483286 #1488745 #1488746 #1490579 #1490488 #1491913 #1492999 #1498571 #1503824 #1506795 #1509559 #1516640 #1514898 #994209 #994229 #993053 #993057 #993059 #993060 #1071301 #1079455 #1079476 #1079479 #1075468 #1068291 #1068318 #1073840 #1073851 #1073858 #1073859 #1073861 #1125655 #1131766 #1144035 #1145053 #1145055 #1163466 #1233809 #1236501 #1240737 #1236669 #1255200 #1263578 #1263513 #1263515 #1263516 #1260332 #1280187 #1276605 #1275762 #1275765 #1278403 #1278345 #1280147 #1280151 #1280159 #1284995 #1287519 #1287525 #1284854 #1284855 #1294138 #1294149 #1325398 #1325402 #1325416 #1335668 #1319437 #1319469 #1351929 #1389658 #1393513 #1393515 #1410196 #1410199 #1410201 #1412807 #1412809 #1407322 #1407329 #1411904 #1420484 #1430740 #1430745 #1430747 #1435795 #1434198 #1433958 #1438513 #1454293 #1454299 #1454308 #1462083 #1468259 #1468261 #1478326 #1478327 #1474622 #1474625 #1482988 #1483009 #1483271 #1483513 #1483519 #1483289 #1488738 #1490583 #1490483 #1490494 #1491905 #1491923 #1492990 #1492993 #1494053 #1497044 #1497045 #1497054 #1497257 #1498830 #1498833 #1498574 #1498579 #1499194 #1503826 #1503829 #1502539 #1502542 #1502955 #1502962 #1503564 #1503570 #1506794 #1508422 #1508426 #1509543 #1509545 #1509552 #1509562 #1509568 #1510186 #1512345 #1512357 #1512259 #1516618 #1516636 #1514902; traces #25208 #25209 #25210 #25211 #25212 #25213 #25214 #25215 #25216 #25218 #25219
#25320 [layer-2/pairing/evidence, this run] God is named as the one who desires or wills, the subject of the desire word, at Psa 68:16, Psa 132:13, Hos 6:6 (speaking in the first person), Rom 9:22, Heb 6:17 and Mat 27:43, and by pronoun at 1Ti 2:4 with people as those he wills to be saved.
    nodes here: #1263571 #1263505 #1386335 #1474616 #1503824 #1411906 #1499236 #1263570 #1263576 #1263500 #1386343 #1474615 #1503823 #1411901 #1411912 #1499238; traces #25209
#25321 [layer-2/pairing/evidence, this run] Where a human desires, the Lord, God or Christ is named as the one asked, sought, praised or granting, or the one whose presence, day or will the desire stands beside: Deu 12:15, Deu 12:20, Deu 12:21, Deu 14:26, Deu 18:6, Deu 18:16, 2Sa 23:5, 2Ch 15:15, Job 13:3, Job 21:14, Psa 10:3, Psa 10:17, Psa 37:4, Psa 140:8, Ecc 6:2, Isa 26:8, Isa 58:11, Amo 5:18, Luk 10:29, Luk 23:8, Luk 23:20, Rom 10:1, Rom 13:14, Gal 5:24, Phili 1:23, 1Th 2:8, 1Ti 5:11, 2Ti 3:12, Heb 11:16 and 1Jo 2:17, with the house of the Lord at 1Ki 9:1 and Jesus answering at Mat 15:28.
    nodes here: #1079468 #1068261 #1075497 #1068269 #1068319 #1068321 #1068322 #1073826 #1145078 #1207899 #1236506 #1238012 #1248502 #1248503 #1261610 #1264373 #1260330 #1287506 #1304303 #1294130 #1389644 #1435785 #1433964 #1438515 #1478213 #1475365 #1490413 #1494055 #1497039 #1498753 #1500128 #1502956 #1510699 #1079471 #1079472 #1068233 #1068234 #1075461 #1075462 #1075481 #1068294 #1068295 #1068328 #1073827 #1073830 #1073846 #1073847 #1145058 #1207902 #1236504 #1236508 #1238006 #1248509 #1261608 #1264370 #1260329 #1287486 #1287507 #1304293 #1294125 #1389648 #1389655 #1435790 #1433957 #1438517 #1478217 #1475356 #1475357 #1475358 #1490406 #1490407 #1494061 #1497047 #1498752 #1500132 #1500133 #1502961 #1502966 #1510703 #1163414 #1407323; traces #25208 #25210 #25211 #25213 #25214 #25215 #25216 #25217 #25218 #25219
#25322 [layer-2/pairing/evidence, this run] The human who desires is named or referred to: the woman at Gen 3:6 and Gen 3:16, Solomon at 1Ki 9:1, 1Ki 9:19 and 2Ch 8:6, Saul as the king with David as the one to fall at 1Sa 18:25, each man at Est 1:8, the man who desires life at Psa 34:12, the slaves at Jer 34:16, Israel at Jer 50:19, the mother and brothers at Luk 8:20, the disciples at Luk 17:22, the women at 1Cor 14:35, the old self at Eph 4:22 and those who would be rich, with the people they ruin, at 1Ti 6:9.
    nodes here: #994221 #979796 #1163424 #1163425 #1163884 #1163885 #1211828 #1211829 #1125661 #1233824 #1264078 #1319422 #1319488 #1431099 #1436673 #1483510 #1492999 #1499203 #1499215 #994204 #979781 #1163406 #1163423 #1163867 #1163883 #1211809 #1211827 #1125653 #1125657 #1125676 #1125679 #1233821 #1233822 #1264076 #1319416 #1319428 #1319494 #1431096 #1436669 #1483520 #1492991 #1499218; traces #25208 #25210 #25211 #25212 #25213 #25214 #25216 #25219
#25325 [layer-2/relation/evidence, this run] From God toward what he wills: God is the subject and the object is a place, an offering, a person, the saving of people or the showing of his purpose or wrath, at Psa 68:16, Psa 132:13, Hos 6:6, Mat 27:43, 1Ti 2:4, Rom 9:22 and Heb 6:17.
    nodes here: #1263571 #1263570 #1263576 #1263505 #1263500 #1386335 #1386343 #1411906 #1411901 #1411912 #1499236 #1499238 #1474616 #1474615 #1503824 #1503823; traces #25209
#25328 [layer-2/relation/evidence, this run] From God toward the human desire: God hears, grants, satisfies, allows by his blessing or chosen place, or takes away what is desired, at Deu 12:15, Deu 12:20, Deu 12:21, Deu 14:26, Deu 18:6, 2Sa 23:5, Psa 10:17, Psa 37:4, Ecc 6:2, Isa 58:11, Jer 50:19 and Eze 24:25.
    nodes here: #1079468 #1079471 #1079472 #1068261 #1068233 #1068234 #1075497 #1075461 #1075462 #1075481 #1068269 #1068294 #1068295 #1068319 #1068321 #1068322 #1068328 #1145078 #1145058 #1261610 #1261608 #1264373 #1264370 #1287506 #1287486 #1287507 #1287518 #1294130 #1294125 #1319488 #1319494 #1351947 #1351949 #1351928; traces #25211 #25216 #25218
#25329 [layer-2/relation/evidence, this run] From a human toward an act, a state or a life of their own: building at 1Ki 9:1, 1Ki 9:19 and 2Ch 8:6, life at Psa 34:12, drinking as each wished at Est 1:8, freedom at Jer 34:16, justifying oneself at Luk 10:29, learning at 1Cor 14:35, riches at 1Ti 6:9, marriage at 1Ti 5:11, a godly life at 2Ti 3:12, the flesh and its desires at Rom 13:14, Gal 5:24 and Eph 4:22, the world at 1Jo 2:17, violence at Pro 13:2, the soul acting at Song 6:12, and appetite failing at Ecc 12:5.
    nodes here: #1163424 #1163425 #1163406 #1163414 #1163423 #1163884 #1163885 #1163867 #1163883 #1211828 #1211829 #1211809 #1211827 #1264078 #1264076 #1233824 #1233821 #1233822 #1319422 #1319416 #1319428 #1435785 #1435790 #1483510 #1483520 #1499203 #1499215 #1499218 #1498753 #1498752 #1500128 #1500132 #1500133 #1475365 #1475356 #1475357 #1475358 #1490413 #1490406 #1490407 #1492999 #1492991 #1510699 #1510703 #1276606 #1276603 #1289201 #1289206 #1284867 #1284871; traces #25208 #25210 #25214 #25215 #25216 #25218
#25330 [layer-2/relation/evidence, this run] From a human toward another person or a thing that is not theirs: the woman toward the tree at Gen 3:6 and toward her husband at Gen 3:16, toward the goods of a neighbor at Deu 5:21, toward a captive woman at Deu 21:11, Saul toward the fall of David at 1Sa 18:25, toward evil men at Pro 24:1, the wicked toward evil at Pro 21:10, toward what is looked for in a man at Pro 19:22, the apostle toward the readers at 1Th 2:8, 1Th 2:17 and 1Ti 2:8, and the readers told to desire prophecy at 1Cor 14:39.
    nodes here: #994221 #994204 #979796 #979781 #1071309 #1071304 #1071305 #1071310 #1071314 #1071330 #1081735 #1081734 #1081739 #1125661 #1125653 #1125657 #1125676 #1125679 #1280166 #1280162 #1278340 #1278343 #1278399 #1278400 #1278407 #1497039 #1497047 #1497263 #1497252 #1498571 #1498576 #1483286 #1483285; traces #25208 #25210 #25212 #25213 #25215 #25219
#25344 [layer-2/pairing/evidence, this run] At Isa 53:2 beauty (appearance) stands directly before desire and is denied, so the desire is denied with it.
    nodes here: #1307393 #1307392; traces #25212
#25350 [layer-2/pairing/evidence, this run] At Deu 12:15 blessing stands two words after desire as its measure: the meat eaten as one desires is according to the blessing given by the Lord.
    nodes here: #1079468 #1079470; traces #25218
#25355 [layer-2/pairing/evidence, this run] Build stands directly after desired as its infinitive, with Solomon as the one who builds: H1129 at 1Ki 9:19 and 2Ch 8:6, and H6213H (to do) rendered build at 1Ki 9:1.
    nodes here: #1163424 #1163425 #1163884 #1163885 #1211828 #1211829 #1163426 #1163428 #1163886 #1211830; traces #25208
#25384 [layer-2/pairing/evidence, this run] At 1Pe 3:10 deceit stands seventeen words after desires: keeping the lips from deceit is set as what the one who desires good days must do.
    nodes here: #1508411 #1508428; traces #25214
#25386 [layer-2/pairing/evidence, this run] At Gen 3:6 delight stands three words before desired and is stored on H8378 taavah, the noun of desire: the tree is a desire to the eyes and to be desired, two words of desire in one verse.
    nodes here: #994221 #994214 #994215; traces #25212
#25405 [layer-2/pairing/evidence, this run] At Isa 53:2 dry stands nine words before desire, in the picture of a root out of dry ground that comes before the denial of beauty to desire.
    nodes here: #1307393 #1307379; traces #25212
#25419 [layer-2/pairing/evidence, this run] At Ecc 6:2 evil stands twelve words after desires, closing the verse as the judgment on desires met in goods without the power to enjoy them.
    nodes here: #1287506 #1287526; traces #25211
#25420 [layer-2/pairing/evidence, this run] At 1Pe 3:10 evil stands eleven words after desires, as what the tongue is to be kept from by the one who desires good days.
    nodes here: #1508411 #1508422; traces #25214
#25435 [layer-2/pairing/evidence, this run] A word of finishing stands with the desire to build: finished eight words before desired at 1Ki 9:1, and complete eleven words after desiring at Luk 14:28 as what the counting of cost must assure.
    nodes here: #1163424 #1163425 #1439743 #1163407 #1163409 #1439754; traces #25208
#25453 [layer-2/pairing/evidence, this run] At Pro 6:25 heart stands two words after desire as the place of the desiring that is forbidden.
    nodes here: #1280182 #1280184; traces #25210
#25458 [layer-2/pairing/evidence, this run] At Ecc 6:2 honor stands six words before desires, among the goods God gives the man, which leave him lacking nothing he desires.
    nodes here: #1287506 #1287494; traces #25211
#25459 [layer-2/pairing/evidence, this run] At Isa 1:29 ashamed stands three words before desired and blush directly after: shame is the outcome set around the desiring of the oaks.
    nodes here: #1307342 #1307338 #1307343; traces #25210
#25477 [layer-2/pairing/evidence, this run] Knowing is what the desire acts without: knowledge two words after desire at Pro 19:2, and the soul acting before awareness at Song 6:12, aware directly before desire.
    nodes here: #1280750 #1280751 #1289201 #1280754 #1289200; traces #25216
#25483 [layer-2/pairing/evidence, this run] At Ecc 6:2 grievous stands eleven words after desires, qualifying the evil of having what one desires without the power to enjoy it.
    nodes here: #1287506 #1287525; traces #25211
#25492 [layer-2/pairing/evidence, this run] Love stands directly or two words after the desire word with life or days as its object, in parallel with the desiring: Psa 34:12 and 1Pe 3:10.
    nodes here: #1264078 #1508411 #1264081 #1508412; traces #25214
#25495 [layer-2/pairing/evidence, this run] Precious stands before the desire word, valuing what is set beside it: wisdom more precious than jewels at Pro 3:15, four words before, and the precious promises at 2Pe 1:4, sixteen words before.
    nodes here: #1280572 #1509559 #1280565 #1509543; traces #25210 #25212
#25496 [layer-2/pairing/evidence, this run] At Psa 68:16 hatred stands five words before desired: the many-peaked mountain looks with hatred at the mount God desired.
    nodes here: #1263571 #1263564; traces #25209
#25501 [layer-2/pairing/evidence, this run] At Isa 53:2 majesty stands four words before desire and is denied with form and beauty, the grounds of desiring.
    nodes here: #1307393 #1307387; traces #25212
#25507 [layer-2/pairing/evidence, this run] A word of quiet or rest names the settled place the desire reaches: the waters quiet before the desired haven at Psa 107:30, and the resting place of the Lord at Psa 132:14, four words before desired.
    nodes here: #1264119 #1263518 #1264115 #1264116 #1263512; traces #25209 #25211
#25522 [layer-2/pairing/evidence, this run] At Ecc 6:2 vanity stands nine words after desires, as the verdict on desires met in goods but not enjoyed.
    nodes here: #1287506 #1287523; traces #25211
#25543 [layer-2/pairing/evidence, this run] At 1Pe 3:10 keep stands seven words after desires, as the command to the one who desires life: keep the tongue.
    nodes here: #1508411 #1508418; traces #25214
#25550 [layer-2/pairing/evidence, this run] Poor stands with the desire: as its owner directly before at Job 31:16, and three words after in the other half of the proverb at Pro 19:22.
    nodes here: #1240892 #1278399 #1240891 #1278402; traces #25212 #25219
#25572 [layer-2/pairing/evidence, this run] A prior giving by God stands in the verse as the setting of the desire: the blessing and the herd given at Deu 12:15 and Deu 12:21, the wealth given at Ecc 6:2, rest given at 2Ch 15:15, and those given to the Son and his glory at Joh 17:24.
    nodes here: #1079468 #1075497 #1287506 #1207899 #1454895 #1079475 #1075482 #1287490 #1207903 #1454899 #1454912; traces #25209 #25211 #25217 #25218
#25573 [layer-2/pairing/evidence, this run] At Gen 3:6 gave stands six words after desired: the fruit of the tree to be desired is taken and given to the husband.
    nodes here: #994221 #994230; traces #25212
#25583 [layer-2/pairing/evidence, this run] Take stands directly or two words after the desire word as the act that follows from it: the woman took the fruit at Gen 3:6, the man would take the captive as wife at Deu 21:11, the young woman would take what she named at Est 2:13, and the one who desires is to take the water of life at Rev 22:17.
    nodes here: #994221 #1081735 #1231771 #1231772 #1514898 #994224 #1081736 #1231773 #1514899; traces #25212 #25213 #25214 #25219
#25591 [layer-2/pairing/evidence, this run] Fail stands in a clause after the desire word with another subject: the eyes of the widow at Job 31:16, three words after, and the waters that do not fail at Isa 58:11, twelve words after.
    nodes here: #1240892 #1294130 #1240897 #1294150; traces #25211 #25219
#25596 [layer-2/pairing/evidence, this run] Supplied stands five or seven words before desired with Hiram as subject: the timber and gold supplied to Solomon are measured by his desire, at 1Ki 5:10 and 1Ki 9:11.
    nodes here: #1163439 #1163441 #1163460 #1163431 #1163445; traces #25219
#25610 [layer-2/pairing/evidence, this run] At Deu 12:15 unclean and clean stand seven and eight words after desire: the meat eaten as one desires may be eaten by both.
    nodes here: #1079468 #1079476 #1079479; traces #25218
#25614 [layer-2/pairing/evidence, this run] At Gen 3:6 one wise stands directly after desired: making one wise is what the tree is desired for.
    nodes here: #994221 #994222; traces #25212
#25615 [layer-2/pairing/evidence, this run] At Pro 8:11 wisdom stands five words before desire: what one may desire is weighed against wisdom and does not compare.
    nodes here: #1280584 #1280578; traces #25212
