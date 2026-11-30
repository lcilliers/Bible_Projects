# Session log -- 2026-11-30 -- harden read live as the B:138 unaided run of #2637

Session id: bf435b31-608f-4460-827f-50cf04cb9297 (standard)

## 1. Scope

2026-11-30. Standard session: start (the previous Developer Mode session 7b25f7f5 had left 63 paths uncommitted, with no close), then on "run 2637 E:4 then complete commit" the B:138 unaided live run of #2637: collection harden, never grouped or read, taken through the analytic package from GroupPull to 3.2 in the live iba.db, one subgroup hardening. The Cycle audit since 2026-11-30T04:54:42Z failed on six tool calls outside the package; three gaps were put to the researcher. Then session close, committing the earlier Developer Mode work with this session's.

## 2. Escalations

- #2637: updated v33 (in-progress on the researcher's instruction), v34 (the researcher's direction on live processing, verbatim), v35 (the harden run and its failed audit; G1 to G3 put for decision, ready_for_approval with follow-up), v36 (the researcher's question whether the run was live or testing, verbatim), v37 (the researcher approved G1 to G3 as recommended, verbatim; back to Claude for a Developer Mode build).

## 3. Files

- Logs/compliance/COMPLIANCE-20261130-bf435b31.md
- Logs/SESSION-LOG-20261130-harden-b138-run.md
- iba/app/BUILD.md (section 608)
- _analytics/surfaces/exports/collection-groups-harden-v1-20261130.md
- _analytics/surfaces/exports/collection-cycle-harden-v1-20261130.md
- _analytics/surfaces/working_files/layers/ (the group, readwords, readsenses, readenrichment, readstructure, readsweep, readevidence, readelements and readbehaviours views of harden)
- outputs/escalation/ (list, thread-audit, context and history reports of this session)
- iba/app/reports/session-close-v455-20261130.md
- iba/app/db/iba.db (the harden grouping, observations, nodes, ledger rows, read packets and answers; the escalation rows)
- Committed with this session, from the Developer Mode sessions before it (BUILD.md 606 to 608): iba/app/handlers/collectionbuild.py, iba/app/lib/collectiongroup.py, iba/app/lib/cycleview.py, iba/app/lib/layerloop.py, iba/app/lib/layerreading.py, iba/app/lib/readcommands.py, iba/app/ps/Collection-Build.ps1, iba/app/GOVERNANCE.md, iba/app/USER-GUIDE.md, the 2637 migrations and tests, and the archive moves.

## 4. Decisions

- Researcher: run #2637 now, then close and commit (#2637 v33).
- Researcher: no snapshot; process live, test on limited batches only (#2637 v34).
- Claude, within the approved run: harden as the unread unit and its grouping into one subgroup (_analytics/surfaces/exports/collection-groups-harden-v1-20261130.md).
- Claude, within the approved run: the readings, senses, structure findings, evidence verdicts with five repairs, 23 elements and two behaviours of harden (_analytics/surfaces/exports/collection-cycle-harden-v1-20261130.md).
- Claude: the party finding of 3.1 written as an operation finding because the answer item takes no route; the gap put for decision rather than built (#2637 v35).
- Claude: the run reported as failed per B:138 and the routine left open; G1 to G3 offered with options (#2637 v35).
- Researcher: G1 to G3 approved as recommended (#2637 v37).

## 5. Open items

- #2637 (Claude): build G1, G2 and G3 as approved (option a each, v37) in a Developer Mode session, test on a copy, then a fresh unaided run of an unread unit in a standard session.
- #2619, #2639, #2529, #2530: on hold, unchanged this session.

## 6. Git

- branch: main
- commit: 4dcc948f171272df3c96c260405b18262b2afe7e (session 20261130: harden read live as the B:138 unaided run of #2637 ...)
- push: `To https://github.com/lcilliers/Bible_Projects.git` / `dfa200db..4dcc948f  main -> main`
- second close: commit eac2c0d005fb3b910736a1f801c7836714467e0a (#2637 v37 recorded); push `a197bf43..eac2c0d0  main -> main`
- not committed: iba/app/db/archive/iba-pre-rollback-thought-rerun-20261125.db and iba/app/db/archive/iba-restore-point-20261124T152322Z.db (about 1 GB each, from earlier sessions; database files are not tracked)
