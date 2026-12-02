# read2 packet: desire / will; willing; willingly; wills -- step 2.1 (what stands with the subgroup's words in each verse, read from the stored structure) -- part 8 of 9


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

AUTOMATIC SPLIT: the subgroup is over its caps (232 occurrences, 69 codes), so it is read in parts: one part holds whole meanings (the occurrences of a lettered code stay together) and a meaning too large for a part is cut in batches of verses. This part holds 60 of the 232 occurrences, on the codes G0846, G1096, G1437, G1510, G1715, G2192, G2307, G2309, G3195, G3361, G3739, G4289, G4459, H0014, H0310A, H0518A, H0518I, H1961, H2009, H3644G, H3808, H3820A, H5068, H5081G, H7470; other occurrences in these verses are not yours to read in this part.
SUBGROUP 'will; willing; willingly; wills' -- definition so far: Choosing or consenting: the will, being ready, acting by consent, and willing as a verb. [judged from the meaning of the surfaces in context, packet 65, run RUN-20261130_101032_186-COLLECTIONBUILD]
surfaces: will; willing; willing to; willingly; wills
60 occurrences in 54 verses

CODES (lettered code | surfaces here | gloss (a label) | sense head):
- G0846 | will | it/s/he | it/s/he
- G1096 | will | to be | to be
- G1437 | will | if | if
- G1510 | will | to be | to be
- G1715 | will | before | before
- G2192 | will | to have/be | to have/be
- G2307 | will | will/desire | will/desire
- G2309 | will, willing, willing to | to will/desire | to will/desire
- G3195 | will | to ensue | to ensue
- G3361 | Will | not | not
- G3739 | will | which | which
- G4289 | willing | eager | eager
- G4459 | will | how?! | how?!
- H0014 | willing | be willing | be willing
- H0310A | will | after | after
- H0518A | willing | if | if/whether or/though
- H0518I | will | if: surely yes | surely yes
- H1961 | will | to be | to be
- H2009 | will | behold | behold
- H3644G | will | like | like
- H3808 | will | not | not
- H3820A | will | heart | heart
- H5068 | willingly | be willing | be willing
- H5081G | willing | noble: willing | willing
- H7470 | will | pleasure | pleasure

DIFFERING SURFACES: these codes carry different surfaces within the subgroup; the lexicon is given for them only. State why the surfaces differ.
- G2309 surfaces ['will', 'willing', 'willing to']; meaning tree: to will, decide, want to; wish, desire / <b>to exercise the will,</b> properly by an unimpassioned operation; <b>to be willing, wish</b> <ref='Mat.17.4'>Mt. 17:4</ref>; <b>to be inclined, disposed,</b> <ref='Rom.13.3'>Rom. 13:3;</ref> <b>to choose, decide</b> <ref='Luk.1.62'>Lk. 1:62</ref>; <b>to intend, design,</b> <ref='Luk.14.28'>Lk. 14:28</ref>; <b>to will,</b> <ref='Jhn.5.21; 21:22'>Jn. 5:21; 21:22</ref>; <greek>ἤθελον</greek>, <b>I could wish,</b> <ref='Gal.4.20'>Gal. 4:20</ref>

PAIRINGS (WordNet, subgroup surface with a partner surface of this collection; partner stands in these verses of the part):
- willing ~ inclined (similar, weight 1); in: none of this part

VERSES (* = occurrence of the subgroup; each word #id, position, surface | code morph):
## Job 1:11 (Job.1.11)
But stretch out your hand and touch all that he has, and he will curse you to your face.”
 #1244728 0 But | H0199 HD unit "But" x2 head
 #1244729 0 and | H9002 HC unit "But" x2 prefix
 #1244730 1 stretch | H7971K HVqv2ms
 #1244731 2 hand | H3027G HNcbsc unit "hand" x2 content_part
 #1244732 2 hand | H4994 HTj unit "hand" x2 content_part
 #1244733 3 touch | H5060 HVqv2ms unit "touch" x2 head
 #1244734 3 your | H9021 HSp2ms unit "touch" x2 suffix
 #1244735 4 all | H3605 HNcmsa unit "all" x2 head
 #1244736 4 in/on/with | H9003 HR unit "all" x2 prefix
 #1244737 5 that | H0834A HTr
*#1244738 6 will | H3808 HTn NEGATOR unit "will" x4 content_part
 #1244739 6 to/for | H9005 HR unit "will" x4 prefix
 #1244740 6 him | H9033 HSp3ms unit "will" x4 suffix
*#1244741 6 will | H0518I HTc unit "will" x4 content_part
 #1244742 7 curse | H1288 HVpi3ms unit "curse" x2 head
 #1244743 7 your | H9021 HSp2ms unit "curse" x2 suffix
 #1244744 8 you | H9031 HSp2ms
 #1244745 9 face | H6440H HNcmpc unit "face" x2 content_part
 #1244746 9 face | H5921A HR unit "face" x2 content_part

EXISTING OBSERVATIONS (nature evidence or unmarked) on this part's occurrences:
none
