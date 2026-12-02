# read2 packet: desire / will; willing; willingly; wills -- step 2.1 (what stands with the subgroup's words in each verse, read from the stored structure) -- part 6 of 8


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

AUTOMATIC SPLIT: the subgroup is over its caps (232 occurrences, 69 codes), so it is read in parts: one part holds whole meanings (the occurrences of a lettered code stay together) and a meaning too large for a part is cut in batches of verses. This part holds 42 of the 232 occurrences, on the codes G1013, G1014, G1242, G2106, G2307, G2308, G2309, G2532, G3195, G3361, G3739, H0014, H0413, H1288, H2654A, H2655, H2656, H5068, H5071, H5081G, H5921A, H6213A, H6310I, H7522, H7592; other occurrences in these verses are not yours to read in this part.
SUBGROUP 'will; willing; willingly; wills' -- definition so far: Choosing or consenting: the will, being ready, acting by consent, and willing as a verb. [judged from the meaning of the surfaces in context, packet 65, run RUN-20261130_101032_186-COLLECTIONBUILD]
surfaces: will; willing; willing to; willingly; wills
42 occurrences in 39 verses

CODES (lettered code | surfaces here | gloss (a label) | sense head):
- G1013 | will | plan | plan
- G1014 | will, wills | to plan | to plan
- G1242 | will | covenant | covenant
- G2106 | willing | to delight | to delight
- G2307 | will | will/desire | will/desire
- G2308 | will | will | will
- G2309 | will | to will/desire | to will/desire
- G2532 | will | and | and
- G3195 | will | to ensue | to ensue
- G3361 | will | not | not
- G3739 | will | which | which
- H0014 | willing | be willing | be willing
- H0413 | wills | to[wards] | to[wards]
- H1288 | will | to bless | to bless
- H2654A | will, willing | to delight in | to delight in
- H2655 | willing | delighting | delighting
- H2656 | willing | pleasure | pleasure
- H5068 | willingly | be willing | be willing
- H5071 | willingly | freewill offering | freewill offering
- H5081G | willing | noble: willing | willing
- H5921A | will | upon | upon
- H6213A | will | to make: do | do/perform
- H6310I | will | lip: word | word/command
- H7522 | will, wills | acceptance | acceptance
- H7592 | will | to ask | to ask

DIFFERING SURFACES: these codes carry different surfaces within the subgroup; the lexicon is given for them only. State why the surfaces differ.
- G1014 surfaces ['will', 'wills']; meaning tree: to wish, will, desire; to choose, determine, plan / <b>to be willing, disposed,</b> <ref='Mrk.15.15'>Mk. 15:15</ref>; <ref='Act.25.20'>Acts 25:20;</ref> 28:18; <b>to intend,</b> <ref='Mat.1.19'>Mt. 1:19</ref>; <ref='Act.5.28'>Acts 5:28;</ref> 12:4; <ref='2Co.1.15'>2Cor. 1:15;</ref> <b>to desire,</b> <ref='1Ti.6.9'>1Tim. 6:9;</ref> <b>to choose, be pleased,</b> <ref='Jhn.18.39'>Jn. 18:39</ref>; <ref='Act.18.15'>Acts 18:15;</ref> <ref='Jas.3.4'>Jas. 3:4;</ref> <b>to will, decree, appoint,</b> <ref='Luk.22.42'>Lk. 22:42</ref>; <ref='Jas.1.18'>Jas. 1:18;</ref> <ref='1Co.12.11'>1Cor. 12:11;</ref> <ref='1Ti.2.8'>1Tim. 2:8;</ref> 5:14; <greek>ἐβουλόμην</greek>, <b>I could wish,</b> <ref='Act.25.22'>Acts 25:22</ref>
- H2654A surfaces ['will', 'willing']; meaning tree: to delight in, take pleasure in, desire, be pleased with / (Qal) / of men / 1a1a) to take pleasure in, delight in / 1a1b) to delight, desire, be pleased to do / of God / 1a2a) to delight in, have pleasure in / 1a2b) to be pleased to do
- H7522 surfaces ['will', 'wills']; meaning tree: pleasure, delight, favour, goodwill, acceptance, will / goodwill, favour / acceptance / will, desire, pleasure, self-will

PAIRINGS (WordNet, subgroup surface with a partner surface of this collection; partner stands in these verses of the part):
- willing ~ inclined (similar, weight 1); in: none of this part

VERSES (* = occurrence of the subgroup; each word #id, position, surface | code morph):
## Jam 1:18 (Jas.1.18)
Of his own will he brought us forth by the word of truth, that we should be a kind of firstfruits of his creatures.
*#1506885 0 will | G1014 V-AOP-NSM
 #1506886 1 us | G2248 P-1AP
 #1506887 2 forth | G0616 V-AAI-3S
 #1506888 3 word | G3056 N-DSM
 #1506889 4 truth | G0225 N-GSF
 #1506890 5 that | G1519 PREP
 #1506891 6 we | G2248 P-1AP
 #1506892 7 be | G1511 V-PAN
 #1506893 8 kind | G5100 X-ASF
 #1506894 9 firstfruits | G0536 N-ASF
 #1506895 10 his | G0846 P-GSM
 #1506896 11 creatures | G2938 N-GPN

EXISTING OBSERVATIONS (nature evidence or unmarked) on this part's occurrences:
#20126 [prior-capture/statement/evidence, this run] God's will (route A, for 13.1): *"Of his own will he brought us forth"* (Jam 1:18); *"not wishing that any should perish"* (2Pe 3:9); *"when God desired to show more convincingly … the unchangeable character of his purpose"* (Heb 6:17), where will and purpose stand in one sentence; *"who can resist his will?"* (Rom 9:19); the Spirit *"apportions to each one individually as he wills"* (1Co 12:11)
    nodes here: #1506885 #1478164 #1478166 #1483391 #1483396; 2 elsewhere
