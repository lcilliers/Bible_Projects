# #2660 Run cost: where the allowance went, and options to cut it

Session 3a987ad0, 2026-12-01, collection desire, subgroup desire; desired; desires; desiring; desirous (#2645).

Researcher, verbatim: "I am greatly concerned. this session, in 25 minutes, consumed 51% of a 5 hour allowance. This is the second day for this collection, and my estimate is that it is less than 25% completed. This is one of the mid size collections and there are approx 164 collections still to do. This means that it will take more than a year to complete all the collections. In my view, that is a really bad prognosis of the value that AI is adding to this project."

## 1. What the session did (checked, from the command output)

| step | packets | characters served | items read | changed |
|---|---|---|---|---|
| sweep | 182 | 149,520 | 196 older observations | 29 kept here; the rest deferred to other collections or deleted |
| evidence validation | 183 to 198 | 923,909 | 637 observations | 17 restated (2.7%) |

Of the 637 evidence observations, about 540 were written by this subgroup's own steps (S1 to 2.1) on 2026-11-30 and 2026-12-01 and had already passed the recorder's checks; 12 of them were restated. The other 97 or so were older observations; 5 of them were restated.

Of the 196 sweep items, most had no node on this subgroup: they were read only to name the collection that owns them.

The collection stands at 22 subgroups: 6 through 3.1, this one through 2.1 and its evidence gate, 15 not started (LayerNext, this session). Steps 3.2 and 3.3 of the collection follow.

## 2. Where the allowance went (inferential: the session has no token meter)

1. **One long session.** Each tool call resends the whole conversation. This session made over a hundred calls on top of the start routine, and the context grew to several hundred thousand tokens, so each later call cost many times what an early one did. This is the largest single factor, and it needs no code change.
2. **Reading what was just checked.** About 97% of the evidence validation confirmed observations the build had produced and checked the day before.
3. **Repeated verse text.** The evidence packets print a verse's full text under every observation that names it (Deu 18:6 and Ecc 6:2 appear dozens of times; observation 25318 alone printed 80 verses).
4. **Reading other collections' items in the sweep** only to defer them.
5. **Rules shown at first use.** In a standard session the hook shows the USER-GUIDE text of each operation (the Collection-Build text was about 20,000 characters); run mode leaves it out.

## 3. Options

Each is a decision for the researcher (B:105); none is built.

| # | option | effect (inferential) | needs |
|---|---|---|---|
| A | One step, or a few packets, per fresh `/start-run` session, never a long one | the largest cut: per-call cost stays small | no change; a working practice |
| B | The evidence validation reads in full only the older observations and anything the code checks flag; the subgroup's own build observations are sampled (for example 1 in 5), with a full read if the sample finds an error | about 637 to about 200 reads here | a change to B:136 and the VA rules, and to ReadEvidence |
| C | Each verse printed once per packet, with observations pointing to it | packets roughly halved | ReadEvidence change, Developer Mode |
| D | The sweep defers by code an older observation with no node on this subgroup to the collection that holds its nodes; Claude reads only those with nodes here | about 196 to about 40 reads here | ReadSweep change; a B:127 check (a deferral is not a reading) |
| E | A cheaper model for the verification reads (sweep and evidence), the current model for the reading steps (S1, 1.1, 1.2, 2.1, 3.1) | lower cost per read | B:20 allows it; how runs are started |
| F | The evidence validation once per collection, after 3.1, on flagged items, not once per subgroup | removes one pass per subgroup | a change to B:132, B:136 and the gate of 3.1 |

## 4. Recommendation

A at once (no change needed), then B, C and D together in one Developer Mode session, since they act on the two steps that took this session's allowance and changed least. E and F are larger questions of method, for the researcher's decision.

## 5. Decision

- [ ] A
- [ ] B
- [ ] C
- [ ] D
- [ ] E
- [ ] F
- Researcher's notes:
