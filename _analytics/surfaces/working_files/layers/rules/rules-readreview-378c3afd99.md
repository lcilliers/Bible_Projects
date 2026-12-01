# The rules of ReadReview -- version 378c3afd99

## What to do

The review of one subgroup before its S1 opens (#2656, GP-05): its size and makeup, the screen pairs to judge, and for a subgroup over cfg_setting group.review the decision to keep it or split it along its own differences. Nothing is consolidated: a code under several surfaces or subgroups stays apart; the subgroups are read together for their collective meaning at 3.2.

Read:
- Read `unit` (why the subgroup is reviewed), `surfaces` (each with its codes and counts) and `codes` (each code's gloss, its count here, its rendering share and the other subgroups that hold it).
- Each `screen` pair is a surface with a code the ESV seldom renders by a word of the collection; read its verses. Exclude it only where the surface is not the collection's word at all (the future auxiliary will aligned to and); where the code carries any sense of the collection in its verses, keep it. Where in doubt, keep.
- Over the review size, look for the natural split: the differences within the subgroup (a noun of one kind of meaning, a verb form of another; a sense one code carries and another does not) that let each part be judged on its own.

Write:
- Answer every `screen` pair: `answer` keep or exclude, with its `reason` in words.
- Over the review size, before the loop has started: `decision` keep (with the reason why it is one meaning however large) or split, and for split each new subgroup in `splits`: `name` (a new name, never an existing subgroup), `definition` (the meaning its surfaces share) and `surfaces` (surfaces of this subgroup, each in one split). The surfaces not named stay in this subgroup.
- Then: stage each item with Collection-Build.ps1 -Action Answer -Packet <packet> -Item <item> -Set 'field=value',...; -Action CheckAnswer -Packet <packet>; then -Action RecordReview -Packet <packet>.

## Refused when (by rule)

- DA-02: the nodes do not carry the collections
- GP-05: cannot be opened: it is reviewed first; is over the review size (cfg_setting group.review): the decision is keep or split; has started: a subgroup is split only before its S1 opens; a split is the review of a subgroup over the review size; splits are given only with the decision split; the decision split names at least one new subgroup; a review never moves a surface into an existing subgroup and never joins
- LR-01: is not closed (every row answered
- PC-02: answer (its `command` must be; named twice; : the reason says in words why (;  screen pair(s) not answered: ; : its reason says in words why (; : names no surface;  is placed twice
- PC-03: is not a screen pair of the subgroup;  is not a surface of the subgroup 
- PC-04: : the answer is keep or exclude, not 
- PC-05: partner collection ; is reviewed already: run LayerNext
- PC-07:  is missing
- RW-13: are still open in the ledger

## Limits

- grounds and every reason: characters at least: 10
- observation text: characters at least: 40
- consecutive verse words a text may copy, at most: 7

## The rules

- GP-01 meaning-from-the-dictionary: The surfaces of a collection are grouped into subgroups by their meaning in context. The unit is the surface (the ESV word); a word family is the default gathering and a form may go to another subgroup where its meaning differs. The meaning is read from the surface in its verses; a surface may carry a hidden meaning in the different Strong's codes used for it, so the codes are evidence, and the dictionary meaning (strong_sense, strong_meaning_tree, the lexicons) is a pointer and not the basis. The grouping is made first, from the WordNet tables (the network group and the pairs of each surface; a phrase or a surface with no pair joins the word family it is built on, and one that no family takes is a subgroup of its own, #2645) and reads no verse; the words are read afterwards, inside the subgroup (#2538). Membership of the collection is settled and is not re-judged. Nothing in the grouping judges what a word does for the inner being; a concept comes into play only in stage 4 (researcher, #2463 v16, #2515 v20, #2526 Q1 to Q6, 2026-11-21).
- GP-03 set-aside-by-meaning: A surface plainly not a member of the collection in meaning (a different word that happens to share the spelling, a preposition) is set aside in the index (state isolated) with the reason and is not grouped; the change procedure moves it out of the collection. A surface whose codes carry different meanings is NOT split and NOT set aside: it stays whole in one subgroup and its codes are its hidden meanings, recorded in stage 1 and step 1.2. Only a code on which the surface is not the collection's word at all (the ESV future auxiliary will aligned to and) is excluded, as a pair, by the review (GP-05, #2656); where in doubt it is kept. A word that is a function word in every occurrence needs no placement (RG-22).
- GP-04 uncertain-and-the-researchers-correction: A placement that is open between two subgroups is marked uncertain with what is unsettled and listed in the scrutiny report. The researcher's Subgroup instruction corrects a placement and wins over Claude's. A small collection is one subgroup by default; a split needs a stated difference in kind of meaning.
- GP-05 a-large-subgroup-is-reviewed-before-S1: Before a subgroup's S1 opens, its size and makeup are measured (lib/subgroupreview.py). A subgroup with a screen pair to judge, or with more occurrences or codes than cfg_setting group.review, is reviewed first (ReadReview). Each screen pair is kept or excluded with its reason; a pair is excluded only where the surface is not the collection's word at all, and kept where its code carries any sense of the collection, or where in doubt. A subgroup over the size is split along the differences within it into new subgroups, each judged on its own, or kept with the reason it is one meaning. A review never moves a surface into an existing subgroup and never joins subgroups; nothing is consolidated to reduce volume. A code rendered under several surfaces or subgroups stays apart: the subgroups are read together for their collective meaning at 3.2.
