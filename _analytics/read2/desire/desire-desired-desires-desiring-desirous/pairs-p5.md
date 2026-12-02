# read2 packet: desire / desire; desired; desires; desiring; desirous -- step 2.1 (what stands with the subgroup's words in each verse, read from the stored structure) -- part 5 of 8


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

AUTOMATIC SPLIT: the subgroup is over its caps (178 occurrences, 43 codes), so it is read in parts: one part holds whole meanings (the occurrences of a lettered code stay together) and a meaning too large for a part is cut in batches of verses. This part holds 13 of the 178 occurrences, on the codes G0515, G2206, G2442, H0834A, H2836A, H2837, H3824, H5315G, H8669; other occurrences in these verses are not yours to read in this part.
SUBGROUP 'desire; desired; desires; desiring; desirous' -- definition so far: Setting one's wish on something: the act of wanting, the thing wanted, and the state of being full of wanting. [judged from the meaning of the surfaces in context, packet 65, run RUN-20261130_101032_186-COLLECTIONBUILD]
surfaces: desire; desired; desires; desires to; desiring; desirous; earnestly desire; heart’s desire; sinful desire; who desire
13 occurrences in 11 verses

CODES (lettered code | surfaces here | gloss (a label) | sense head):
- G0515 | desire | to deem worthy | to deem worthy
- G2206 | earnestly desire | be eager | be eager
- G2442 | desirous | to desire | to desire
- H0834A | desired | which | which
- H2836A | desire, desired | to desire | to desire
- H2837 | desired | desire | desire
- H3824 | heart’s desire | heart | heart
- H5315G | heart’s desire | soul | soul
- H8669 | desire | desire | desire

DIFFERING SURFACES: these codes carry different surfaces within the subgroup; the lexicon is given for them only. State why the surfaces differ.
- H2836A surfaces ['desire', 'desired']; meaning tree: (Qal) to love, be attached to, long for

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
## 1Th 2:8 (1Thess.2.8)
So, being affectionately desirous of you, we were ready to share with you not only the gospel of God but also our own selves, because you had become very dear to us.
 #1497038 0 So | G3779 ADV
*#1497039 1 desirous | G2442 V-PNP-NPM
 #1497040 2 you | G5216 P-2GP
 #1497041 3 ready | G2106 V-IAI-1P
 #1497042 4 share | G3330 V-2AAN
 #1497043 5 you | G5213 P-2DP
 #1497044 6 not | G3756 PRT-N NEGATOR
 #1497045 7 only | G3440 A-ASN
 #1497046 8 gospel | G2098 N-ASN
 #1497047 9 God | G2316 N-GSM-T party=divine
 #1497048 10 but | G0235 CONJ
 #1497049 11 also | G2532 CONJ
 #1497050 12 own | G1438 F-1GPM
 #1497051 13 selves | G5590H N-APF
 #1497052 14 because | G1360 CONJ
 #1497053 15 become | G1096 V-2API-2P
 #1497054 16 dear | G0027 A-NPM
 #1497055 17 us | G2254 P-1DP

## Psa 35:25 (Ps.35.25)
Let them not say in their hearts, “ Aha, our heart’s desire!” Let them not say, “We have swallowed him up.”
 #1255193 0 not | H0408 HTn NEGATOR
 #1255194 1 say | H0559 HVqj3mp
 #1255195 2 hearts | H3820A HNcmsc unit "hearts" x2 head
 #1255196 2 in/on/with | H9003 HR unit "hearts" x2 prefix
 #1255197 3 Aha | H1889 HTj unit "Aha" x2 head
 #1255198 3 their | H9028 HSp3mp unit "Aha" x2 suffix
*#1255199 4 heart’s desire | H5315G HNcfsc
 #1255200 5 not | H0408 HTn NEGATOR unit "not" x2 head
 #1255201 5 our | H9025 HSp1bp unit "not" x2 suffix
 #1255202 6 say | H0559 HVqj3mp
 #1255203 7 swallowed him up | H1104 HVpp1cp unit "swallowed him up" x2 head
 #1255204 7 him | H9033 HSp3ms unit "swallowed him up" x2 suffix

## Psa 20:4 (Ps.20.4)
May he grant you your heart’s desire and fulfill all your plans!
 #1260797 0 grant | H5414G HVqi3ms
*#1260798 1 heart’s desire | H3824 HNcmsc unit "heart’s desire" x4 head
 #1260799 1 like/as | H9004 HR unit "heart’s desire" x4 prefix
 #1260800 1 to/for | H9005 HR unit "heart’s desire" x4 prefix
 #1260801 1 you | H9031 HSp2ms unit "heart’s desire" x4 suffix
 #1260802 2 fulfill | H4390 HVpi3ms unit "fulfill" x2 head
 #1260803 2 your | H9021 HSp2ms unit "fulfill" x2 suffix
 #1260804 3 all | H3605 HNcmsc unit "all" x3 head
 #1260805 3 and | H9002 HC unit "all" x3 prefix
 #1260806 3 your | H9021 HSp2ms unit "all" x3 suffix
 #1260807 4 plans | H6098 HNcfsc

## 1Cor 12:31 (1Cor.12.31)
But earnestly desire the higher gifts. And I will show you a still more excellent way.
 #1483264 0 But | G1161 CONJ
*#1483265 1 earnestly desire | G2206 V-PAM-2P
 #1483266 2 higher | G2908 A-APN-C
 #1483267 3 gifts | G5486 N-APN
 #1483268 4 And | G2532 CONJ
 #1483269 5 show | G1166 V-PAI-1S
 #1483270 6 you | G5213 P-2DP
 #1483271 7 still | G2089 ADV
 #1483272 8 more | G2596 PREP
 #1483273 9 excellent | G5236 N-ASF
 #1483274 10 way | G3598 N-ASF

## 1Cor 14:1 (1Cor.14.1)
Pursue love, and earnestly desire the spiritual gifts, especially that you may prophesy.
 #1483275 0 Pursue | G1377 V-PAM-2P
 #1483276 1 love | G0026 N-ASF
 #1483277 2 and | G1161 CONJ
*#1483278 3 earnestly desire | G2206 V-PAM-2P
 #1483279 4 spiritual gifts | G4152 A-APN
 #1483280 5 especially | G3123H ADV
 #1483281 6 that | G2443 CONJ
 #1483282 7 prophesy | G4395 V-PAS-2P

## 1Cor 14:39 (1Cor.14.39)
So, my brothers, earnestly desire to prophesy, and do not forbid speaking in tongues.
 #1483283 0 So | G5620 CONJ
 #1483284 1 my | G3450 P-1GS
 #1483285 2 brothers | G0080 N-VPM party=human
*#1483286 3 earnestly desire | G2206 V-PAM-2P
 #1483287 4 prophesy | G4395 V-PAN
 #1483288 5 and | G2532 CONJ
 #1483289 6 not | G3361 PRT-N NEGATOR
 #1483290 7 forbid | G2967 V-PAM-2P
 #1483291 8 speaking | G2980 V-PAN
 #1483292 9 tongues | G1100 N-DPF

## Deu 21:11 (Deut.21.11)
and you see among the captives a beautiful woman, and you desire to take her to be your wife,
 #1081729 0 see | H7200G HVqq2ms
 #1081730 1 captives | H7633 HNcfsa unit "captives" x2 head
 #1081731 1 in/on/with | H9003 HRd unit "captives" x2 prefix
 #1081732 2 beautiful | H3303 HAafsc unit "beautiful" x2 content_part
 #1081733 2 beautiful | H8389 HNcmsa unit "beautiful" x2 content_part
 #1081734 3 woman | H0802G HNcfsc party=human
*#1081735 4 desire | H2836A HVqq2ms
 #1081736 5 take | H3947G HVqq2ms unit "take" x3 head
 #1081737 5 in/on/with | H9003 HRd unit "take" x3 prefix
 #1081738 5 her | H9034 HSp3fs unit "take" x3 suffix
 #1081739 6 wife | H0802H HNcfsa party=human unit "wife" x4 head
 #1081740 6 to/for | H9005 HRd unit "wife" x4 prefix
 #1081741 6 to/for | H9005 HR unit "wife" x4 prefix
 #1081742 6 you | H9031 HSp2ms unit "wife" x4 suffix

## 1Ki 9:19 (1Kgs.9.19)
and all the store cities that Solomon had, and the cities for his chariots, and the cities for his horsemen, and whatever Solomon desired to build in Jerusalem, in Lebanon, and in all the land of his dominion.
 #1163860 0 all | H3605 HNcmsc unit "all" x3 content_part
 #1163861 0 all | H0853 HTo unit "all" x3 content_part
 #1163862 0 and | H9002 HC unit "all" x3 prefix
 #1163863 1 store | H4543 HNcfpa unit "store" x2 head
 #1163864 1 [the] | H9009 HTd unit "store" x2 prefix
 #1163865 2 cities | H5892B HNcmpc
 #1163866 3 that | H0834A HTr
 #1163867 4 Solomon | H8010 HNpm party=human unit "Solomon" x3 content_part
 #1163868 4 to/for | H9005 HR unit "Solomon" x3 prefix
 #1163869 4 Solomon | H1961 HVqp3cp unit "Solomon" x3 content_part
 #1163870 5 cities | H5892B HNcmpc unit "cities" x3 content_part
 #1163871 5 cities | H0853 HTo unit "cities" x3 content_part
 #1163872 5 and | H9002 HC unit "cities" x3 prefix
 #1163873 6 chariots | H7393G HNcmsa unit "chariots" x2 head
 #1163874 6 [the] | H9009 HTd unit "chariots" x2 prefix
 #1163875 7 cities | H5892B HNcmpc unit "cities" x3 content_part
 #1163876 7 cities | H0853 HTo unit "cities" x3 content_part
 #1163877 7 and | H9002 HC unit "cities" x3 prefix
 #1163878 8 horsemen | H6571B HNcmpa unit "horsemen" x2 head
 #1163879 8 [the] | H9009 HTd unit "horsemen" x2 prefix
 #1163880 9 whatever | H2837 HNcmsc unit "whatever" x3 content_part
 #1163881 9 whatever | H0853 HTo unit "whatever" x3 content_part
 #1163882 9 and | H9002 HC unit "whatever" x3 prefix
 #1163883 10 Solomon | H8010 HNpm party=human
*#1163884 11 desired | H2836A HVqp3ms unit "desired" x2 content_part
*#1163885 11 desired | H0834A HTr unit "desired" x2 content_part
 #1163886 12 build | H1129 HVqcc unit "build" x2 head
 #1163887 12 to/for | H9005 HR unit "build" x2 prefix
 #1163888 13 Jerusalem | H3389 HNpl unit "Jerusalem" x2 head
 #1163889 13 in/on/with | H9003 HR unit "Jerusalem" x2 prefix
 #1163890 14 Lebanon | H3844G HNpl unit "Lebanon" x3 head
 #1163891 14 and | H9002 HC unit "Lebanon" x3 prefix
 #1163892 14 in/on/with | H9003 HRd unit "Lebanon" x3 prefix
 #1163893 15 all | H3605 HNcmsc unit "all" x3 head
 #1163894 15 and | H9002 HC unit "all" x3 prefix
 #1163895 15 in/on/with | H9003 HR unit "all" x3 prefix
 #1163896 16 land | H0776G HNcfsc
 #1163897 17 his | H9023 HSp3ms
 #1163898 18 dominion | H4475 HNcfsc

## 2Ch 8:6 (2Chr.8.6)
and Baalath, and all the store cities that Solomon had and all the cities for his chariots and the cities for his horsemen, and whatever Solomon desired to build in Jerusalem, in Lebanon, and in all the land of his dominion.
 #1211799 0 Baalath | H1191H HNpl unit "Baalath" x3 content_part
 #1211800 0 Baalath | H0853 HTo unit "Baalath" x3 content_part
 #1211801 0 and | H9002 HC unit "Baalath" x3 prefix
 #1211802 1 all | H3605 HNcmsc unit "all" x3 content_part
 #1211803 1 all | H0853 HTo unit "all" x3 content_part
 #1211804 1 and | H9002 HC unit "all" x3 prefix
 #1211805 2 store | H4543 HNcfpa unit "store" x2 head
 #1211806 2 [the] | H9009 HTd unit "store" x2 prefix
 #1211807 3 cities | H5892B HNcmpc
 #1211808 4 that | H0834A HTr
 #1211809 5 Solomon | H8010 HNpm party=human unit "Solomon" x3 content_part
 #1211810 5 to/for | H9005 HR unit "Solomon" x3 prefix
 #1211811 5 Solomon | H1961 HVqp3cp unit "Solomon" x3 content_part
 #1211812 6 all | H3605 HNcmsc unit "all" x3 content_part
 #1211813 6 all | H0853 HTo unit "all" x3 content_part
 #1211814 6 and | H9002 HC unit "all" x3 prefix
 #1211815 7 cities | H5892B HNcmpc
 #1211816 8 chariots | H7393G HNcmsa unit "chariots" x2 head
 #1211817 8 [the] | H9009 HTd unit "chariots" x2 prefix
 #1211818 9 cities | H5892B HNcmpc unit "cities" x3 content_part
 #1211819 9 cities | H0853 HTo unit "cities" x3 content_part
 #1211820 9 and | H9002 HC unit "cities" x3 prefix
 #1211821 10 horsemen | H6571B HNcmpa unit "horsemen" x2 head
 #1211822 10 [the] | H9009 HTd unit "horsemen" x2 prefix
 #1211823 11 whatever | H3605 HNcmsc unit "whatever" x4 content_part
 #1211824 11 whatever | H0853 HTo unit "whatever" x4 content_part
 #1211825 11 and | H9002 HC unit "whatever" x4 prefix
 #1211826 11 whatever | H0834A HTr unit "whatever" x4 content_part
 #1211827 12 Solomon | H8010 HNpm party=human
*#1211828 13 desired | H2836A HVqp3ms unit "desired" x2 content_part
*#1211829 13 desired | H2837 HNcmsc unit "desired" x2 content_part
 #1211830 14 build | H1129 HVqcc unit "build" x2 head
 #1211831 14 to/for | H9005 HR unit "build" x2 prefix
 #1211832 15 Jerusalem | H3389 HNpl unit "Jerusalem" x2 head
 #1211833 15 in/on/with | H9003 HR unit "Jerusalem" x2 prefix
 #1211834 16 Lebanon | H3844G HNpl unit "Lebanon" x3 head
 #1211835 16 and | H9002 HC unit "Lebanon" x3 prefix
 #1211836 16 in/on/with | H9003 HRd unit "Lebanon" x3 prefix
 #1211837 17 all | H3605 HNcmsc unit "all" x3 head
 #1211838 17 and | H9002 HC unit "all" x3 prefix
 #1211839 17 in/on/with | H9003 HR unit "all" x3 prefix
 #1211840 18 land | H0776G HNcfsc
 #1211841 19 his | H9023 HSp3ms
 #1211842 20 dominion | H4475 HNcfsc

## Song 7:10 (Song.7.10)
I am my beloved’s, and his desire is for me.
 #1290185 0 I | H0589 HPp1bs
 #1290186 1 beloved’s | H1730G HNcmsc unit "beloved’s" x2 head
 #1290187 1 to/for | H9005 HR unit "beloved’s" x2 prefix
 #1290188 2 his | H9023 HSp3ms
*#1290189 3 desire | H8669 HNcfsc unit "desire" x2 head
 #1290190 3 me | H9030 HSp1bs unit "desire" x2 suffix
 #1290191 4 for | H5921A HR unit "for" x3 head
 #1290192 4 and | H9002 HC unit "for" x3 prefix
 #1290193 4 my | H9020 HSp1bs unit "for" x3 suffix

## Act 28:22 (Acts.28.22)
But we desire to hear from you what your views are, for with regard to this sect we know that everywhere it is spoken against.”
 #1468246 0 But | G1161 CONJ
*#1468247 1 desire | G0515 V-PAI-1P
 #1468248 2 hear | G0191 V-AAN
 #1468249 3 from | G3844 PREP
 #1468250 4 you | G4675 P-2GS
 #1468251 5 what | G3739 R-APN
 #1468252 6 views | G5426 V-PAI-2S
 #1468253 7 for | G1063 CONJ
 #1468254 8 regard | G4012 PREP
 #1468255 9 to | G3303 PRT
 #1468256 10 this | G3778 D-GSF
 #1468257 11 sect | G0139 N-GSF
 #1468258 12 we | G2254 P-1DP
 #1468259 13 know | G1110 A-NSN
 #1468260 14 that | G3754G CONJ
 #1468261 15 everywhere | G3837 ADV
 #1468262 16 is | G1510 V-PAI-3S
 #1468263 17 spoken against | G0483 V-PPI-3S

EXISTING OBSERVATIONS (nature evidence or unmarked) on this part's occurrences:
#17052 [prior-capture/statement/evidence, this run] 1.13 Longing for the spiritual: "long for the pure spiritual milk" (1Pe 2:2); "earnestly desire the spiritual gifts" (1Co 14:1); "eager for manifestations of the Spirit" (1Co 14:12) [D2]; "I long to see you, that I may impart … some spiritual gift" (Rom 1:11); "The Spirit and the Bride say, 'Come.' … let the one who is thirsty come; let the one who desires take the water of life" (Rev 22:17) [D2]; "things into which angels long to look" (1Pe 1:12) — beside "the Holy Spirit sent from heaven" [D1]
    nodes here: #1483278 #1483279 #1514886 #1514896 #1514898 #1514901 #1514886 #1514901; 7 elsewhere
#17080 [prior-capture/statement/evidence, this run] Toward the Spirit: "eager to maintain the unity of the Spirit" (Eph 4:3) [D2]; "earnestly desire the spiritual gifts" (1Co 14:1).
    nodes here: #1483278 #1483279
#17439 [prior-capture/statement/evidence, this run] The case of the captive woman begins with seeing: the man sees a beautiful woman among the captives and becomes attached to her, to take her as wife (Deu 21:11); its end is the case where he no longer delights in her (21:14).
    nodes here: #1081735; 1 elsewhere
#23187 [layer-2/pairing/evidence, this run] In Act 28:22 desire (G0515) stands seven words before with regard to: the leaders desire to hear Paul's views, and the link names the sect spoken against.
    nodes here: #1468254 #1468247; traces #22889
#24164 [layer-2/pairing/evidence, this run] In 1Cor 14:1 'earnestly desire' (zeloo, G2206) is the second command after 'Pursue love', with the spiritual gifts as its object.
    nodes here: #1483275 #1483278; traces #24110
#25092 [lexical/term/evidence, this run] 1Ki 9:19 and 2Ch 8:6: chashaq (to be attached to, long for) in the Qal perfect with Solomon as subject and building as its aim; at 2Ch 8:6 it stands with its own noun chesheq (desire) under the one English word desired.
    nodes here: #1163884 #1211828
#25129 [lexical/face/evidence, this run] Act 28:22: axioo (to deem fitting) in the present, first person plural, with an infinitive of hearing: the Jews of Rome think it right to hear the views of Paul; the ESV renders the judging as desire, so the English hides that the wish is a judgement of what is fitting.
    nodes here: #1468247
#25172 [lexical/term/evidence, this run] Deu 21:11: chashaq (to be attached to) in the Qal perfect with a consecutive sense, second person, after seeing: the man who sees a beautiful captive becomes attached to her and would take her as wife; the attachment follows the sight.
    nodes here: #1081735
#25190 [lexical/term/evidence, this run] Song 7:10: teshuqah (desire, longing) with the beloved as its owner and the speaker as its aim: she belongs to him and his desire is for her; no rule is named beside it.
    nodes here: #1290189
#25201 [lexical/term/evidence, this run] 1Th 2:8: homeiromai (to yearn for) as a present participle with the readers as object: the apostles, yearning for them, were ready to share the gospel and their own selves, for the readers had become dear to them; the longing is for persons.
    nodes here: #1497039
#25202 [lexical/term/evidence, this run] 1Cor 12:31, 1Cor 14:1 and 1Cor 14:39: zeloo (to be zealous for) in the present imperative, second person plural, with the higher or spiritual gifts and prophecy as object: the readers are commanded to set their zeal on them, beside pursuing love.
    nodes here: #1483265 #1483278 #1483286
#25203 [lexical/face/evidence, this run] Psa 20:4: levav (heart) as a noun in construct with a suffix: the blessing asks that God grant the king according to his heart, in parallel with fulfilling his plans; the ESV renders the heart as desire, reading it as its intent.
    nodes here: #1260798
#25204 [lexical/face/evidence, this run] Psa 35:25: nephesh (soul) in an exclamation of the enemies, our soul: they would gloat that their appetite is met when they have swallowed the psalmist up; the ESV renders the soul as desire.
    nodes here: #1255199
#25208 [layer-1/group/evidence, this run] Wanting to do: desire as a wish or intention of a person to carry out an act, given by a verb of willing with an infinitive or an aim; it holds in 1Ki 9:1, 1Ki 9:19, Job 13:3, Jer 42:22, Luk 14:28, Act 22:30, Luk 23:20, Gal 4:21 and 1Ti 2:8.
    nodes here: #1163885 #1163425 #1163884 #1211828 #1163424 #1211829 #1468247 #1498571 #1490488 #1490579 #1483510 #1498753 #1236506 #1236674 #1335685 #1462070 #1467659 #1431099 #1438515 #1467877 #1435785 #1498825 #1439743; traces #25088 #25092 #25093 #25129 #25130 #25145 #25146 #25149 #25165 #25192 #25193 #25194 #25195 #25196
#25242 [layer-2/face/evidence, this run] desire on H2836A chashaq at Deu 21:11, a verb of attachment following the seeing of the captive and followed by an infinitive of taking her as wife.
    nodes here: #1081735; traces #25213
#25254 [layer-2/face/evidence, this run] desire on G0515 axioo (to deem fitting) at Act 28:22, a first person plural verb with an infinitive of hearing; the ESV renders the judgement as desire.
    nodes here: #1468247; traces #25208
#25288 [layer-2/face/evidence, this run] heart desire on H3824 levav (heart) at Psa 20:4, a noun with a suffix in a blessing of granting, in parallel with plans; the ESV adds desire to the heart.
    nodes here: #1260798; traces #25211
#25289 [layer-2/face/evidence, this run] heart desire on H5315G nephesh (soul) at Psa 35:25, a noun with a suffix in the exclamation the enemies would make; the ESV renders the soul as desire.
    nodes here: #1255199; traces #25210
#25294 [layer-2/pairing/evidence, this run] An adjective, adverb or substantive names the quality of what is desired, the object or the act aimed at: beautiful at Deu 21:11, good at Psa 34:12 and 1Pe 3:10, evil at Pro 21:10 and 1Cor 10:6, sickness at Jer 17:16, other at Mar 4:19, new at Luk 5:39, one of the days at Luk 17:22, the real reason at Act 22:30, right at Rom 7:18, spiritual at 1Cor 14:1, noble at 1Ti 3:1, godly at 2Ti 3:12, heavenly at Heb 11:16 and honorably at Heb 13:18.
    nodes here: #1081735 #1264078 #1278340 #1420476 #1462070 #1499199 #1483278 #1500128 #1503566 #1508411 #1081732 #1264085 #1278341 #1325410 #1420478 #1430742 #1436675 #1462072 #1478339 #1483260 #1483279 #1499200 #1500130 #1502959 #1503568 #1508416; traces #25208 #25210 #25213 #25214 #25215
#25298 [layer-2/pairing/evidence, this run] A negator of the jussive reaches the verb of saying or granting whose object is the desire: Let them not say at Psa 35:25, Grant not at Psa 140:8.
    nodes here: #1255199 #1260330 #1255193 #1260328; traces #25210
#25314 [layer-2/pairing/evidence, this run] An adverb or adjective of degree qualifies the longing itself: so at 1Th 2:8, more eagerly and great at 1Th 2:17.
    nodes here: #1497039 #1497263 #1497038 #1497260 #1497262; traces #25213
#25343 [layer-2/pairing/evidence, this run] At Deu 21:11 beautiful stands two words before desire, stored on two codes for the beautiful form of the captive the man sees; the seeing of beauty comes before the desire.
    nodes here: #1081735 #1081732 #1081733; traces #25213
#25434 [layer-2/pairing/evidence, this run] At Psa 20:4 fulfill stands directly after heart desire, in parallel with grant: the plans fulfilled stand beside the desire granted.
    nodes here: #1260798 #1260802; traces #25211
#25447 [layer-2/pairing/evidence, this run] Hearing is the object of the desire: directly after it at Act 28:22, and at Luk 10:24 nine to fourteen words after, where the hearing desired is denied.
    nodes here: #1468247 #1431409 #1468248 #1431418 #1431420 #1431423; traces #25208 #25214
#25493 [layer-2/pairing/evidence, this run] At 1Cor 14:1 love stands two words before earnestly desire, as the first command: love is pursued and the gifts desired after it.
    nodes here: #1483278 #1483276; traces #25215
#25508 [layer-2/pairing/evidence, this run] Still at 1Cor 12:31 (an adverb of degree, a still more excellent way) and rest at Eph 2:3 (the rest of mankind) are used only grammatically, with no sense of stillness or rest.
    nodes here: #1483265 #1491913 #1483271 #1491923; traces #25210 #25215
#25519 [layer-2/pairing/evidence, this run] Prophesy stands after earnestly desire as what is to be desired: four words after with especially at 1Cor 14:1, and directly after as its infinitive at 1Cor 14:39.
    nodes here: #1483278 #1483286 #1483282 #1483287; traces #25215
#25561 [layer-2/pairing/evidence, this run] At Act 28:22 spoken against stands sixteen words after desire, giving what the Jews of Rome know of the sect they desire to hear Paul on.
    nodes here: #1468247 #1468263; traces #25208
#25570 [layer-2/pairing/evidence, this run] Give or grant stands directly or two words before desire with the Lord as giver and the desire as what is given or withheld: Psa 20:4, Psa 21:2 (with withheld negated after it), Psa 37:4, and Psa 140:8 where the granting is asked not to be done.
    nodes here: #1260798 #1264347 #1264373 #1260330 #1260797 #1264344 #1264348 #1264372 #1260327; traces #25210 #25211
#25574 [layer-2/pairing/evidence, this run] At 1Th 2:8 share stands three words after desirous: the longing for the readers makes the apostles ready to share themselves.
    nodes here: #1497039 #1497042; traces #25213
#25589 [layer-2/pairing/evidence, this run] At 1Cor 14:1 pursue stands three words before earnestly desire, with love as its object, set first.
    nodes here: #1483278 #1483275; traces #25215
#25599 [layer-2/pairing/evidence, this run] At Act 28:22 regard stands seven words after desire and is stored on G4012 (concerning), a grammatical use with no sense of thought.
    nodes here: #1468247 #1468254; traces #25208
#26365 [layer-1/group/evidence, this run] Desire as affectionate longing directed at a person: the apostles are desirous of the Thessalonians (1Th 2:8) and the beloved's desire is for the speaker in Song 7:10; the person desired is named in the verse and the desire is warm, not an act.
    nodes here: #1497039 #1290189
#26366 [layer-1/group/evidence, this run] The desire of the heart as what a person hopes to have: the enemies' gloating over a hoped-for fall is quoted in Psa 35:25, and the king's heart's desire is asked of God in Psa 20:4; the desire is the heart's own wish, held by others against a man in one verse and granted to him in the other.
    nodes here: #1255199 #1260798
#26367 [layer-1/group/evidence, this run] Desire as a charge to seek eagerly: Paul tells the Corinthians to seek the higher gifts, the spiritual gifts and prophecy with earnestness (1Co 12:31, 1Co 14:1, 1Co 14:39); the desire is commanded and its object is named after the verb.
    nodes here: #1483265 #1483278 #1483286
#26368 [layer-1/group/evidence, this run] Desire for a person as a wife: in Deu 21:11 the man who sees a beautiful captive and desires to take her is addressed, and the verse goes on to what he may do; the desire is aimed at a woman and an act of taking.
    nodes here: #1081735
#26369 [layer-1/enrichment/evidence, this run] G2442, head to desire, bears the participle of 1Th 2:8 and H8669, head desire, the noun of Song 7:10; both heads name desire and the person who is its object comes from the verse.
    nodes here: #1497039 #1290189; traces #26365
#26370 [layer-1/enrichment/evidence, this run] H5315G, head soul, and H3824, head heart, render the one expression heart's desire in two verses; the two heads name the soul and the heart as the seat of the wish and the sense of a desire is read from the surface and the verse.
    nodes here: #1255199 #1260798; traces #26366
#26371 [layer-1/enrichment/evidence, this run] G2206, head be eager, bears the imperative in three verses; the head names eagerness, so the earnest desire is zeal in seeking.
    nodes here: #1483265 #1483278 #1483286; traces #26367
#26372 [layer-1/enrichment/evidence, this run] H2836A, head to desire, bears the verb of Deu 21:11; the head names desire and the wife as its object comes from the clause.
    nodes here: #1081735; traces #26368
