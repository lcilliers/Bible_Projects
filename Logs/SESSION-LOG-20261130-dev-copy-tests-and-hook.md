# Session log -- 2026-11-30 -- Developer Mode: copy-test isolation, Answer -AnswerId, rules hook per session

Session id: 11f7c20b-1023-4f50-b9a4-2d108a91a1b7 (developer)

## 1. Scope

2026-11-30. Developer Mode session (/developer-mode as the first prompt). The researcher chose, one at a time, the items assigned to Claude that Developer Mode can carry: #2642 (copy tests writing into the live exports folder), #2651 (Answer crashing on a list in -AnswerId), #2649 (rules hook state shared across sessions), and the two items those surfaced, #2652 and #2653 (copy tests expecting migrations not yet applied). Each was built, tested on a copy made with dbsnapshot.copy_db, approved by the researcher and completed. No study reading was done.

Second part (2026-11-30 to 2026-12-01, after the first close): the size block of the desire run (#2645). #2655, the researcher's ruling that a subgroup is sized before its run, encoded as cfg_behaviour_rule 139. #2654, the read in parts: one processing unit of 100,000 characters, a package over it served in ceil(size / 100,000) parts, each part judged on its own at 1.1 and 1.2. #2656, raised from the researcher's question why subgroups are large: the makeup of the subgroups at grouping, the screen of pairs that are not the collection's word, the review of a subgroup before S1 (split only, never consolidated), repeated phrases at S1 and the shared codes at 3.2. Each was tested on copies and applied live by migration. #2657 raised (a stale grouping test).

## 2. Escalations

- #2642: updated v4 (in-progress), v5 (ready_for_approval with test results), v6 (correction: G3c did read the folder setting), v7 (approved, the researcher's words verbatim), v8 (completed).
- #2652: raised v1 (stale cases in the g1g3 and data-flag harnesses), v2 (ready_for_approval, options a and b), v3 (approved option a), v4 (correction: reopened, my missing -NeedsFollowup), v5 (ready_for_approval with test results), v6 (approved, completed).
- #2651: resolved v2 (ResolveSelfCorrectable, completed).
- #2649: updated v2 (in-progress), v3 (ready_for_approval with test results), v4 (approved, completed).
- #2650: closed v2 as a duplicate of #2649.
- #2653: raised v1 (the lean harnesses' M1), v2 (in-progress), v3 (ready_for_approval with test results), v4 (approved, completed).
- #2655: v3 (approved, the researcher's words verbatim), v4 (completed: rule 139 by migration).
- #2654: v3 (rule recorded, build decisions D1 to D3 handed over), v4 (the researcher's ruling verbatim: one unit, split by ceil), v5 (build handed for approval), v6 and v7 (the researcher's questions on bulk and targeted reads, verbatim, with the measured facts), v8 (approved with parts judged each on its own), v9 (completed).
- #2656: raised v1 (large subgroups, the researcher's question verbatim), v2 (code correction), v3 (design offer), v4 (approved to design), v5 (design v1 handed), v6 (the researcher's direction: no consolidation), v7 (design v2 handed), v8 (approved), v9 (completed).
- #2645: v35 (the next run step: the screen of the desire subgroup), v36 (the researcher's question on #2655, verbatim).
- #2657: raised (the grouping test 2509 stale since the packets moved to the database).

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
- iba/app/BUILD.md (sections 614 to 618; 620 to 623)
- iba/app/lib/readcommands.py, iba/app/lib/readanswer.py, iba/app/lib/collectionindex.py, iba/app/lib/layerreading.py, iba/app/lib/layerloop.py, iba/app/lib/collectiongroup.py, iba/app/lib/subgroupreview.py (new) (#2654, #2656)
- iba/app/ps/Collection-Build.ps1 (ReadReview, RecordReview, #2656)
- iba/app/migration/archive/encode_2655_sizing_rule_v1_20261130.py, encode_2654_read_in_parts_v1_20261130.py, encode_2654_parts_alone_v1_20261130.py, encode_2656_subgroup_review_v1_20261130.py (new, applied live)
- iba/app/tools/temp_2655_sizing_rule_test_run.py, temp_2654_read_in_parts_test_run.py, temp_2656_subgroup_review_test_run.py (new); temp_2637_answer_table_test_run.py and temp_2637_data_flag_test_run.py (the review step, #2656)
- outputs/escalation/2656-subgroup-makeup-and-review-design-v2-20261130.md (new; v1 in outputs/escalation/archive/)
- iba/app/USER-GUIDE.md (one answer id per call, #2651; a full path at line 108; the read in parts, #2654; ReadReview and the GroupPull row, #2656)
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
- Researcher: encode the sizing rule ("pickup and do 2655"), recorded on #2655 v3; cfg_behaviour_rule 139.
- Researcher: one processing unit of 100,000, a package split in ceil(size / 100,000) parts; D1 to D3 rejected; recorded on #2654 v4; cfg_setting layer.read_types.
- Researcher: a subgroup not made large by accident; reviewed above a size (#2656 v1); design written (#2656 v4).
- Researcher: no consolidation of what renderings differentiate; a large subgroup split along its own differences; subgroups read together at 3.2; recorded on #2656 v6; cfg_method_rule GP-05.
- Researcher: approve with the volume check and the split kept, parts not consolidated at the verse-reading steps; recorded on #2654 v8 and #2656 v8; cfg_behaviour_rule 139, cfg_setting layer.answer_items.
- Claude: the screen placed in the review read of each subgroup, not in GroupPull, so a grouped collection takes it without regrouping (#2656 v9; iba/app/BUILD.md section 623).
- Claude, own slips corrected: the hand-over of #2652 without -NeedsFollowup (#2652 v4); the claim that no failing case read the folder settings (#2642 v6; iba/app/BUILD.md).

## 5. Open items

- #2657 (the stale grouping test 2509) is open with Claude, for a Developer Mode session.
- Under B:138, the unaided runs of the read in parts and the review come in run sessions of #2645: first the screen of the desire subgroup (17 pairs), then the review of will.
- No other item opened in this session is left open. The items assigned to Claude that this session did not touch stay as they were: #2619 (step 3.3, gated on the partner collections), #2637 and #2645 (the run programme, for run sessions), #2639 (strive evidence re-read, study work); #2641 is with the researcher.

## 6. Git

- Branch: main
- Commit: 3b36ba45d6b54ef72629c2c989271c2c305a9f37 (session 20261130: Developer Mode fixes ... session log and close)
- Push: `To https://github.com/lcilliers/Bible_Projects.git` / `0972438e..3b36ba45  main -> main`
- Session-Close.ps1: 0 open findings (iba/app/reports/session-close-v480-20261130.md); publish (SC12) not needed.
- Second close (2026-12-01): commit 55bbefc85c72fec1f40ccc2cddc4b303ece69b9d (session 20261130: #2655 rule 139; #2654 read in parts; #2656 subgroup makeup, screen and review before S1; #2657 raised; session log and close)
- Push: `To https://github.com/lcilliers/Bible_Projects.git` / `9e447498..55bbefc8  main -> main`
- Session-Close.ps1: 0 open findings (iba/app/reports/session-close-v491-20261201.md); publish (SC12) not needed.
- Left out of the commit: Logs/compliance/COMPLIANCE-20261201-0ca1df83.md (another session's, run mode, still open) and iba/app/db/dataset/ (untracked before this session).
