# Session log 20261202 — read2 live run: desire collection, subgroups will and desire

Session id: 89346bc9-891d-45e1-9c57-990529672343 (run session, started from the session "Build reading package v2 (#2665)").

## 1. Scope

Ran the new reading package `iba/app/ps/Read.ps1` on the live database for the last two subgroups of the collection desire, one after the other: `will; willing; willingly; wills` (read 5 parts, pairs 9 parts, sweep, check, inner) and `desire; desired; desires; desiring; desirous` (read 6 parts, pairs 8 parts, sweep, check, inner 3 parts). Collection-level moves were not run. No package code or config was changed.

## 2. Escalations

- #2673 raised (defect: `Record -Dry` committed to the live database); fixed by the build session in `iba/app/lib/read2/record.py`; this session then withdrew the two dry-run sets (ids 26159-26213) and recorded part 1 for real.
- #2674 raised (read2 packets: stale part notes, growing part counts, second senses not visible in a part); open, assigned to the researcher.
- #2665 read as the governing item; its old-method companions #2619, #2637, #2639, #2645, #2660 left on hold as instructed.

## 3. Files

- `_analytics/read2/desire/will-willing-willingly-wills/` and `_analytics/read2/desire/desire-desired-desires-desiring-desirous/`: the packets and the answer files (`read-p*`, `pairs-p*`, `sweep-p1`, `inner-p*`).
- `_analytics/read2/desire/state.json`: both subgroups complete in every move.
- `Logs/compliance/COMPLIANCE-20261202-89346bc9.md`, this log, `iba/app/reports/session-close-v519-20261202.md`.
- `iba/app/db/iba.db` (live data, not in git).

## 4. Decisions

- Old observations that copy more than 7 verse words and are flagged by the evidence check were soft-deleted for these subgroups (nodes held elsewhere stay): recorded in `_analytics/read2/desire/will-willing-willingly-wills/sweep-p1.answer.json` and the sweep records of the run.
- In `desire`, the senses written by the read move for occurrences already placed in an older sense were withdrawn (an occurrence lies in one sense): recorded as soft deletes in `ib_observation_change` of the live database, and in #2674 v1.
- Older inner-being observations of `desire` were kept as they stand (they trace to evidence): recorded in `_analytics/read2/desire/desire-desired-desires-desiring-desirous/inner-p1.answer.json`.
- Measurement per subgroup (wall clock from the run ids): will about 17 minutes including the defect handling; desire about 7 minutes. Tokens were not measured by this session; recorded in `_analytics/read2/desire/state.json` (move completion) and #2674 v1.

## 5. Open items

- #2674: the packet and part-count defects, for the researcher.
- #2665: the build-scope files changed by the build session this window are named in no BUILD.md entry of this session (SC10, carried).
- #2665: the collection-level moves (sweep_rest, check_inner, gather, across) were not run, as instructed.
- #2665: the subgroup `want; wanted; wants` still shows the read move not marked done in `_analytics/read2/desire/state.json`; it was not part of this task.

## 6. Git

Branch main. Commit c51aa6005270e762ca53b31ca4ba2cbc78e9da8d, pushed: `64efb9a2..c51aa600  main -> main` to https://github.com/lcilliers/Bible_Projects.git. Only the files of this session were staged; the uncommitted work of the sibling sessions was left untouched.
