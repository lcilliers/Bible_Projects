# #2656: keep a subgroup from being large by accident (design v1, 2026-11-30)

For the researcher's decision (B:105). Nothing here is built.

## 1. The researcher's words, verbatim

> your method works for small sub groups.  I don't know what would be the limit when it tips over.  maybe the answer is not in breaking up a subgroup, but preventing it from being large in the first place. take the two large sub groups of the current collection. Why are they so big,  is there a problem with building the subgroups for words with a high occurance? should a subgroup above a certain size be subjected to another review.  if 300 verses are saying exactly the same thing, is it not possible to identify that up front, rather than subject all 300 verses to the same reading.

Then: "yes, write the design for 2656".

## 2. What was measured

All figures come from a database copy, `layerreading.load`, over the six grouped collections: 44 subgroups, 1,446 occurrences. The scripts were scratch measurements. The design's report repeats them in code (G1, G2).

**Sizes.** The median subgroup has 9 occurrences, the 90th percentile 85, and the largest 232. Four subgroups are large:

| subgroup | occurrences | verses | Strong's codes |
|---|---|---|---|
| desire / will; willing; willingly; wills | 232 | 212 | 69 |
| thought / thinking and thought | 212 | 194 | 66 |
| desire / desire; desired; desires; desiring; desirous | 178 | 160 | 43 |
| strive / going after | 114 | 82 | 10 |

How big a read is: the 1.1 package of desire is 76,500 characters for 178 occurrences, about 430 characters per occurrence. A subgroup of about 230 occurrences therefore reaches the unit of 100,000 at 1.1.

**Cause 1: occurrences that are not the collection's word (noise).** The grouping takes an ESV surface with every Strong's code the ESV aligns to it. Where the ESV future auxiliary "will" is aligned to another word, that occurrence comes in. The test that finds these: how often the ESV renders the code by a word of the collection across the whole Bible (its *rendering share*, from `verse_lexical`, indexed by strong). At a cut of 5%:

- **will:** 66 of 232 occurrences, on 38 codes. Examples: G2532 *and* (8; 0.6% of 8,453), G1510 *to be* (7; 0.5%), H6213A *do* (3), G3361 *not* (3), H3808 *not* (2), G3739 *which* (2), H1961 *to be* (2).
- **desire:** 21 of 178, on 15 codes. Examples: H0834A *which* (4), H3605 *all* (2), H0853 the object marker (2), H0559 *to say* (1).
- **want:** 4 of 85. **thought** (thinking and thought): 67 of 212. **strive** (going after): 31 of 114.
- **All grouped occurrences:** 278 of 1,446 (19%).

The share is a pointer, not a verdict. In thought, H0559 *to say* holds 38 occurrences: "I said (in my heart)", which the ESV renders "I thought". That is thinking, and it stays. In strive, H0310A *after* holds 26 occurrences of "go after", which is a phrase of the collection. So each flagged pair needs a judgement, and the share only says where to look.

**Cause 2: one word split across subgroups by its English rendering.** In desire, G2309 thelo sits in want (62), desire (32) and will (29): 123 occurrences of one Greek verb, read in three subgroups. G1014, H7522, H2654A, H5315L and H2656 are each in two. The grouping is by English surface (GP-01), so a word follows its rendering.

**Cause 3: many words under one English surface.** will has 69 codes, desire 43, thought 66. If every flagged pair were excluded, will would keep 31 codes and desire 28.

**Repetition is a small lever.** Phrases were counted as the same code with the same two words on each side. Reading each repeated phrase once would cut:

| subgroup | readings now | with each phrase read once |
|---|---|---|
| will | 232 | 206 |
| want | 85 | 66 |
| desire | 178 | 171 |
| thinking and thought | 212 | 197 |

The largest clusters: "by the will of God" 6; "do you want me to" 7; "do not want you to" 7. Many repeats are parallel passages (Kings/Chronicles; Job 1:8 and 2:3) rather than formulas. No subgroup in these collections has hundreds of verses saying the same thing.

## 3. Why the grouping does not see this today

- `GroupPull` (`lib/collectiongroup.py`, `_pull`) pulls only the surfaces and the WordNet tables. Its docstring: "It does not read verse_lexical or the verses". The grouping row of a surface carries no code, no count and no occurrence. USER-GUIDE line 999 says the row holds "each Strong's code with its lexicon evidence, the occurrences"; that sentence is stale.
- GP-02 and GP-03 (researcher ruling, #2526): "a surface placed whole in one subgroup (never by Strong's code)"; its codes "are its hidden meanings, recorded in stage 1 and step 1.2". So the noise cannot be taken out at grouping. Each occurrence is read at S1 and flagged there one by one (the data flags on surfaces stored on function words, #2645 v33). That spends a reading on every noisy verse, and the subgroup's size at 1.1 and 3.1 carries them all.
- Nothing measures a subgroup before S1, and nothing asks for a review of a large one.

## 4. The design

### G1. The makeup of each subgroup, at grouping

GroupPull's package gains, for each surface, its codes in the collection. Each code shows its count, its short gloss (sense head and the first line of the meaning tree) and its rendering share. A `makeup` section follows, giving for each seed group or current subgroup:

- its occurrences and verses;
- its codes;
- the codes it shares with another subgroup, with counts.

The grouping still places surfaces whole (GP-01, GP-02). It now does so knowing the size and the makeup. GroupRecord's scrutiny report carries the same section. This reads `verse_lexical` by strong (an index lookup, chunked), once per collection.

### G2. A screen for occurrences that are not the collection's word

A *pair* is a surface with one of its codes in this collection. Every pair whose rendering share is under `group.screen.share_cut` (proposed 0.05) is listed in the package as a screen item. The reader answers each one, item by item, through Answer:

- `keep`, with a reason: the code carries the collection's meaning in this rendering (H0559 "thought").
- `exclude`, with a reason: the surface here is not the collection's word (the auxiliary "will" aligned to "and").

An excluded pair is stored as a row of `collection_subgroup_surface` for that surface and code with state `excluded` and its reason, as a `surface_event`. The table already holds a `strong` column for code rows. Its occurrences are not occurrences of the subgroup: they are not read at S1 or after, and they are not counted. They stay visible in the evidence report and in `IndexCheck`, marked excluded, so nothing is lost silently. A later grouping may reverse an exclusion, which retires the pair's row.

This is not a split of a surface by meaning. The surface stays whole in one subgroup, and every code that carries a meaning stays with it. It still touches the wording of GP-02 and GP-03, which is decision D1.

### G3. A review of a subgroup over a size

After GroupRecord, a subgroup is *large* when, counted without its excluded pairs, it has more than `group.review.max_occurrences` occurrences (proposed 120) or more than `group.review.max_codes` codes (proposed 25).

- **Why 120:** about half the 1.1 unit (120 × 430 ≈ 52,000 characters), so a large subgroup is looked at well before a read could tip over.
- **Why 25:** over 25 codes today are will (69), thinking and thought (66), weighing and taking account of (44; 78 occurrences, 19 of its codes flagged by the screen) and desire (43). Every other subgroup has 21 or fewer. A subgroup of many codes on few occurrences, like weighing, gathers many different words, and that is what a review is for.

Both values are settings and can be moved as more collections are measured.

A large subgroup cannot open S1 until its review is recorded. LayerNext names the review instead of ReadWords, and the order gate refuses S1 (new refusal, keyed PC-05). The review is a short read of its own (`ReviewPull` / `ReviewRecord`). Its package holds the subgroup's makeup from G1: its codes by count with their glosses, and the codes it shares with other subgroups. The answer is one of:

- `regroup`: move surfaces into a new or existing subgroup by meaning, through the same placement the grouping uses (GP-01 to GP-04 unchanged), and give each new subgroup its definition. Example: will's noun *will* (G2307, God's will, 60) and its *willing* forms (H0014, H5068, H5081G: volunteering) may be different kinds of meaning.
- `keep`, with a reason why the subgroup is one meaning however large it is.

A shared lexeme (G2309 in three subgroups) is answered in the same review: keep it apart (the English renderings mark different uses) or move surfaces so it is read together.

### G4. Repeated phrases, shown together at S1

ReadWords orders a word's occurrences so that those in the same phrase (same code, same two words either side) sit together, each marked `same phrase as` the first. One reading may hold them all, as a reading already may hold several occurrences. Every verse is still shown and every occurrence still sits in a reading (RW rules unchanged). This is the small lever measured in section 2; it costs little.

### G5. Rules, config, tests

**Config, by migration (B:75):**
- `group.screen` (share_cut) and `group.review` (max_occurrences, max_codes);
- the GroupPull answer items `screen` and the review items;
- the state `excluded` in the enum of `collection_subgroup_surface.state`;
- the new refusals keyed in `layer.refusals`;
- a `cfg_rule_scope` row so the review rule reaches Collection-Build.ps1.

**Rules:**
- GP-02 and GP-03 reworded for D1.
- A new method rule GP-05: a subgroup over the review size is reviewed before S1.
- Rule 139 is reworded: its pre-S1 sizing becomes G1 and G3, and the read in parts stays only as the guard for a single read over the unit.

**Tests on copies:**
- Desire regrouped with the screen and the review; the noise pairs of will listed and excluded; S1 refused for will until reviewed.
- Thought's H0559 kept with its reason and still read.
- A small collection (entice) unchanged: no screen item over the cut leaves it as it is, and no review.

**The live test (B:138)** is the will subgroup of desire, from its review to its S1 gate, in a run session.

## 5. Decisions asked

- **D1. Excluding a pair that is not the collection's word.**
  - (a) *Recommended:* allow it, item by item, with the reason, as in G2. GP-02 and GP-03 are reworded: a surface stays whole and its meanings are never split, but a code on which the surface is not the collection's word is excluded.
  - (b) Keep GP-03 as it is. The screen only marks the pairs, and S1 still reads them, with the mark shown.
- **D2. The review sizes.**
  - (a) *Recommended:* 120 occurrences or 25 codes, after exclusion, as settings.
  - (b) Other values you name.
- **D3. Where it applies first.** Desire's subgroups that have not opened S1 (will, want, incline and the smaller ones) can take the screen and the review now. The desire subgroup has its S1 recorded (227 rows), with 21 occurrences flagged.
  - (a) *Recommended:* apply G2 and G3 to desire's unopened subgroups. For the desire subgroup, apply the screen only: its excluded pairs' S1 readings are retired through the existing change procedure.
  - (b) Apply from the next collection only, and leave desire as grouped.

## 6. What this does not change

- The grouping by surface and by meaning (GP-01, GP-04).
- The subgroup loop and its gates.
- The reading of every verse of a subgroup's own words.
- The read commands of 1.1 to 3.2.
