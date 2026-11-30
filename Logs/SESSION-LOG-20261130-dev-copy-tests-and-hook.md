# Session log -- 2026-11-30 -- Developer Mode: copy-test isolation, Answer -AnswerId, rules hook per session

Session id: 11f7c20b-1023-4f50-b9a4-2d108a91a1b7 (developer)

## 1. Scope

2026-11-30. Developer Mode session (/developer-mode as the first prompt). The researcher chose, one at a time, the items assigned to Claude that Developer Mode can carry: #2642 (copy tests writing into the live exports folder), #2651 (Answer crashing on a list in -AnswerId), #2649 (rules hook state shared across sessions), and the two items those surfaced, #2652 and #2653 (copy tests expecting migrations not yet applied). Each was built, tested on a copy made with dbsnapshot.copy_db, approved by the researcher and completed. No study reading was done.

## 2. Escalations

- #2642: updated v4 (in-progress), v5 (ready_for_approval with test results), v6 (correction: G3c did read the folder setting), v7 (approved, the researcher's words verbatim), v8 (completed).
- #2652: raised v1 (stale cases in the g1g3 and data-flag harnesses), v2 (ready_for_approval, options a and b), v3 (approved option a), v4 (correction: reopened, my missing -NeedsFollowup), v5 (ready_for_approval with test results), v6 (approved, completed).
- #2651: resolved v2 (ResolveSelfCorrectable, completed).
- #2649: updated v2 (in-progress), v3 (ready_for_approval with test results), v4 (approved, completed).
- #2650: closed v2 as a duplicate of #2649.
- #2653: raised v1 (the lean harnesses' M1), v2 (in-progress), v3 (ready_for_approval with test results), v4 (approved, completed).

## 3. Files

- iba/app/tools/temp_2637_answer_table_test_run.py (scratch_folders, #2642)
- iba/app/tools/temp_2637_g1g3_test_run.py (#2642, #2652)
- iba/app/tools/temp_2637_data_flag_test_run.py (#2642, #2652)
- iba/app/tools/temp_2637_lean_l1l2_test_run.py (#2649, #2653)
- iba/app/tools/temp_2637_lean_l3_test_run.py (#2653)
- iba/app/tools/temp_2637_lean_l4l5_test_run.py (#2653)
- iba/app/tools/temp_2651_answer_id_test_run.py (new, #2651)
- iba/app/tools/temp_2649_rules_hook_sessions_test_run.py (new, #2649)
- iba/app/handlers/collectionbuild.py (#2651)
- .claude/hooks/rules_at_point_of_use.py (#2649)
- .gitignore (.claude/rules-shown/, #2649)
- _analytics/surfaces/discarded/collection-groups-taste-v1-20261129.md to collection-groups-taste-v19-20261130.md (19 test reports moved from _analytics/surfaces/exports and its archive, #2642)
- iba/app/BUILD.md (sections 614 to 618)
- iba/app/USER-GUIDE.md (one answer id per call, #2651; a full path at line 108)
- iba/app/GOVERNANCE.md (a full path at line 158)
- .claude/commands/start-run.md (a full path at line 7)
- iba/docs/project-map.md (section 4: copy tests and the per-session rules hook)
- Logs/compliance/COMPLIANCE-20261130-11f7c20b.md
- Logs/SESSION-LOG-20261130-dev-copy-tests-and-hook.md
- outputs/escalation/ (the List and History outputs read this session)
- iba/app/db/iba.db (the escalation rows only)

## 4. Decisions

- Researcher: take #2642 first ("Start with #2642"), building option a approved earlier on #2642 v3; recorded on #2642 v4.
- Researcher: #2652 option a ("2652 option a"), recorded on #2652 v3.
- Researcher: approve #2642 and #2652 ("Approve both"), recorded on #2642 v7 and #2652 v6.
- Researcher: take #2651 ("Start with #2651"), recorded on #2651 v2.
- Researcher: take #2649 and approve it ("Start with #2649", "Approve #2649"), recorded on #2649 v2 and #2649 v4.
- Researcher: take #2653 and approve it ("Start with #2653", "Approve #2653"), recorded on #2653 v2 and #2653 v4.
- Claude, self-correctable: the -AnswerId refusal keyed by the existing PC-03 entry, no config change (#2651 v2; iba/app/handlers/collectionbuild.py).
- Claude: the 19 taste test reports moved to surfaces.discarded_root, not deleted (#2642 v5; iba/app/BUILD.md).
- Claude: the rules hook state kept as one file per session, following .claude/session-boundary/ (#2649 v3; .claude/hooks/rules_at_point_of_use.py).
- Claude: #2653 raised as a task applying the #2652 decision rather than a new question (#2653 v1).
- Claude, own slips corrected: the hand-over of #2652 without -NeedsFollowup (#2652 v4); the claim that no failing case read the folder settings (#2642 v6; iba/app/BUILD.md).

## 5. Open items

- No item opened in this session is left open. The items assigned to Claude that this session did not touch stay as they were: #2619 (step 3.3, gated on the partner collections), #2637 and #2645 (the run programme, for run sessions), #2639 (strive evidence re-read, study work); #2641 is with the researcher.

## 6. Git

- Branch: main
- Commit: 3b36ba45d6b54ef72629c2c989271c2c305a9f37 (session 20261130: Developer Mode fixes ... session log and close)
- Push: `To https://github.com/lcilliers/Bible_Projects.git` / `0972438e..3b36ba45  main -> main`
- Session-Close.ps1: 0 open findings (iba/app/reports/session-close-v480-20261130.md); publish (SC12) not needed.
