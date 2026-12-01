# #2657 — GroupPull reads the verse text in the database: decision

Developer Mode session cd1cef13, 2026-12-01. Escalation #2657.

## What the test found

`iba/app/tools/temp_2509_grouping_test_run.py` now uses the packet form: the package is read from `read_packet`, and the grants are checked as the set of 9. It passes 28 of 29 on a copy (`Logs/devmode/2657-grouping-20261201.log`).

The one failure is case P3. While the pull runs, the test makes SQLite refuse any read of `verse.text`. Under that guard the pull completes, but each surface's codes come back empty and the package carries `makeup_fault: "the makeup could not be read: access to verse.text is prohibited"`.

This is the path that reads the text:

- `collectiongroup._pull` calls `subgroupreview.surface_codes` (#2656 G1: each surface's codes, with count, gloss and rendering share).
- `surface_codes` calls `layerreading.load(conn, cfg, name)` for the **whole collection**.
- That calls `collectionevidence.build_collection`, which reads every occurrence, and its verse, in every subgroup.

`surface_codes` uses only `surface`, `strong` and `index_state` of each occurrence. It never uses the verse text.

The package itself carries no verse (case P1 passes: no row has `verses`). So the reader is not shown any verse. The database read happens in the code only.

## The rule it is checked against

- #2538 (researcher, 2026-11-24, recorded in `collectiongroup._pull`'s docstring): the grouping pulls the surfaces and what WordNet says of them, and does not read the verses, which come in the subgroup loop.
- From the same date, in `layerreading.load`'s docstring: the read of the base data is as targeted as possible.
- Before #2637 and #2656 changed the pull, P3 refused reads of both `verse_lexical` and `verse`. #2656 G1 (approved) needs `verse_lexical` for the codes. The open question is whether the verse text may also be read.

## Options

**(a) Keep the code; the test checks what the reader is served.**
P3 becomes "the package holds no verse text". The pull may read `verse.text` in the database as a side effect of the code count. There is no code change, but the whole collection's evidence, verse text included, is still built for every GroupPull. On a large collection (desire has 40 subgroups) that is the heaviest part of the pull.

**(b) The code count reads no verse text (recommended).**
`surface_codes` counts each surface's codes with one set-based query over `verse_lexical` for the collection's member surfaces. It no longer builds the whole collection's evidence. P3 keeps its database guard on `verse.text`, and the pull goes back to not reading the verses, as targeted as possible.
This is a code change in `iba/app/lib/subgroupreview.py`. It would be tested on a copy:
- `temp_2509` 29 of 29;
- `temp_2656_subgroup_review_test_run.py`, whose G1 cases check the codes and counts;
- the answer-table harness.

The counts must come out identical to the current ones.

## Decision

- [ ] (a)
- [ ] (b)
- [ ] other: ____
