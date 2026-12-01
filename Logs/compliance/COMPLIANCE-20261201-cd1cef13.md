# Session compliance -- 20261201 -- session cd1cef13-994d-4746-be45-536639e1035d

Mode: developer

> Escalation #2173 P2. Written by Claude at session start, checked by `Compliance.ps1 -Action Check -Phase Start`; evidence added during the session and checked at close (`Session-Close.ps1`, SC6). One row per rule: what it requires of me in THIS session, in my own words, or `not engaged` with the reason. Never copy the rule text. The `|` character may not be used inside a cell.

## Acknowledgement

I have read the governance settings, behaviour rules and escalation rules, and will comply with them.

## Rules

| id | status | requires / reason | evidence |
|---|---|---|---|
| G:governance.escalation.scope | engaged | Any open item, anomaly or clarification I hit while building or fixing the app goes into the escalation table through Escalation.ps1, not left in chat or a file. | Each open item went to the escalation table: #2658 v2, #2657 v4, the stale 2656 test raised as #2659 v1 |
| G:governance.past_precedent_investigation_signals_missing_config | engaged | If running a registered routine needs me to dig through BUILD.md or old outputs to work out how it was done, I stop and treat that as a missing cfg step or setting to register and build first. | Every routine run was told by its cfg row and USER-GUIDE.md entry; no precedent had to be reconstructed (iba/app/BUILD.md section 624) |
| G:governance.primary_responsibility | engaged | I own the code and its integrity: whatever I build or fix this session lands as app code and config, including pulling any outside operation I touch into the app. | The fixes were made in app code: iba/app/lib/layerreading.py, iba/app/lib/subgroupreview.py, iba/app/lib/collectionevidence.py (iba/app/BUILD.md section 624) |
| G:governance.programme_stages | engaged | I place any fix in its programme stage (base data, analysis stages 1 to 5, publishing) and do not treat stage 5 as defined. | The fixes sit in analysis stage 1 (step 1.1 grounds, #2658 v5) and stage 2 (the grouping pull, #2657 v5) |
| G:governance.project_change_rule | engaged | A change to how anything is done this session is made in the IBA app, and an older operation I find outside it is migrated in rather than run on the side. | Every change made in the app: iba/app/lib/readcommands.py and iba/app/lib/layerreading.py share served_meaning (#2658 v5) |
| G:governance.project_operations | engaged | Every development, investigation or script run I do this session counts as a project operation and falls under the app rules. | Every test run of the session ran through registered code on copies, logged under Logs/devmode/2658-grounds-20261201.log |
| G:governance.rules_must_be_config_driven | engaged | Before building I confirm the rules governing the task exist as cfg rows; a rule found only in a document or memory is escalated, and any rule I add lands as a cfg row. | The grounds rule LR-02 and the read settings were already in cfg_setting layer.read_types; the check now reads them (#2658 v5) |
| G:governance.scope_iba_app | engaged | The app is the control point: what I build is run through its PS scripts and recorded in its tables. | The code changes were run through the app modules and recorded in iba/app/BUILD.md section 624 |
| G:governance.scope_project | engaged | Config covers the whole project, so a fix affecting files outside iba/ is still config-governed. | The test logs and the decision file outside iba/app were registered with the work: outputs/escalation/2657-grouppull-reads-verse-text-v1-20261201.md |
| G:governance.study_status | engaged | The study is active, so study work goes only through Reading.ps1 and the analytic package; in this Developer session I build and fix the app and do no readings myself. | No study reading was done in this Developer Mode session; live state checked unchanged (#2645 run untouched, iba/app/BUILD.md section 624) |
| B:1 | engaged | I query the live DB (or the test copy) for any count, flag or existence I rely on before acting, not trusting earlier reports. | Live state was queried before acting: the desire review events and the 1.1 row read before the test reset (#2659 v3); the live write check answered to the researcher |
| B:2 | engaged | A build or fix step is done only when I have checked that its file, DB write or report exists and is right. | Every output was confirmed: the test logs Logs/devmode/2657-grouping-20261201.log and Logs/devmode/2659-subgroup-review-20261201.log were read for their counts |
| B:4 | engaged | Any classification or claim from my own, a subagent or a model output that I cannot ground in source data I label inferential. | The run session guess that CheckAnswer skipped the check was tested and found wrong, recorded as checked in #2658 v3 |
| B:10 | engaged | I never print, log or commit the API key value, test output included. | No API key was used, printed or committed; no Claude API call in this session (iba/app/BUILD.md section 624) |
| B:16 | engaged | The AskUserQuestion tool is denied; a judgement call goes to a review .md file with options, a short clarifying question goes in plain chat. | AskUserQuestion was not used; the P3 decision went to a review file: outputs/escalation/2657-grouppull-reads-verse-text-v1-20261201.md |
| B:17 | engaged | Before a non-trivial build I state the task as understood, the approach and files touched, and wait for the researcher to approve. | Each fix ran on the researcher instruction "fix #2658 and 2657" (#2658 v2) and "fix #2659" (#2659 v2); the open design choice was put first (#2657 v2) |
| B:18 | engaged | Designs, analyses and reports for this work are written to .md files; chat carries a short summary and the pointer. | The decision was written to outputs/escalation/2657-grouppull-reads-verse-text-v1-20261201.md and the build to iba/app/BUILD.md section 624 |
| B:19 | engaged | Where a fact I need for the build is missing I stop and ask in plain chat rather than assume. | Where the rule was unclear (P3, verse reads at the pull) work stopped for the researcher (#2657 v2) |
| B:20 | engaged | I use targeted queries and line ranges, one dry run then the run, failing-only test output, and no subagent where a direct query does; any dearer route I justify first. | The tests print only failures and counts; the long regression ran outside the session; one dry run per case (iba/app/tools/temp_2658_grounds_test_run.py) |
| B:21 | engaged | An open item or judgement call surfacing in chat this session gets its escalation in the same turn. | The stale test found in the regression was raised the same turn as #2659 v1; the researcher correction recorded the same turn (#2658 v4) |
| B:22 | engaged | Once the researcher approves a build plan I run its steps through without re-confirming each. | Once option b was approved (#2657 v3) it was built and tested through to hand-over without re-asking (#2657 v5) |
| B:23 | engaged | A fix task ends with the fix built, tested on a copy and the verified outcome reported, not only the diagnosis. | Each fix was built, tested and its verified result reported: #2658 v5, #2657 v5, #2659 v3 |
| B:24 | engaged | When I report DB state or test results I show the actual query and rows, and keep structural checks distinct from fitness of values. | The actual figures were reported: 169 collections 0 differ; 10 of 10; 57 of 57; 23 of 23 (iba/app/BUILD.md section 624) |
| B:25 | engaged | Read-only checks I run freely; DB or code changes stay inside an approved task. | Read-only checks ran freely; code changes stayed inside the approved items #2658 v2, #2657 v4, #2659 v2 |
| B:27 | engaged | Multi-line command strings in PowerShell use single-quoted here-strings, not bash heredocs. | Multi-line PowerShell arguments were single-quoted strings; no bash heredoc was passed to PowerShell (#2658 v5) |
| B:28 | engaged | A console error the researcher pastes is diagnosed and fixed or explained, never sidestepped. | The refusal the regression raised (an unkeyed refusal site) was diagnosed and fixed, not routed around (iba/app/BUILD.md section 624) |
| B:31 | engaged | Guidance or method changes the researcher gives this session are written into a cfg row or the owning document before close. | The researcher correction on the senses was captured on the item and in the project map: #2658 v4, iba/docs/project-map.md |
| B:34 | engaged | Statements about project state or past decisions cite the escalation, file or table they come from. | Claims about state cite their record: the live desire review run and 1.1 row named in #2659 v3 |
| B:36 | engaged | No most or best style claims unless I checked every candidate. | No superlative claim was made; the results are counts (iba/app/BUILD.md section 624) |
| B:40 | engaged | Findings from code review, tests or validation during the build become escalation rows, not silent fixes or code comments. | The stale 2656 test found in a regression was recorded as #2659 v1, not fixed silently |
| B:44 | engaged | A new design decision met mid-build stops that work and goes back as a decision_required item; my own slips against an approved design I correct and record. | The new decision (P3) went back to the researcher as decision_required (#2657 v2); my wrong first fix was corrected on the researcher word (#2658 v4) |
| B:83 | engaged | I work only from C:\Bible_study_projects; an outside file is used only if the researcher names it and it is brought in with approval. | Only files under C:/Bible_study_projects were used; test copies in the session scratchpad (iba/app/BUILD.md section 624) |
| B:97 | engaged | Only the configmaint.propose approval gate is lifted. Each task is checked as genuine app building or fixing, has an escalation, is tested on a dbsnapshot.copy_db copy with the result on its escalation, rollback by named snapshot, cfg writes through apply_logged and self-registering; every reply carries the banner. | Developer Mode: each task had its escalation (#2657, #2658, #2659), was tested on dbsnapshot.copy_db copies with results on the item (#2658 v5, #2657 v5, #2659 v3); no cfg row was written; every reply carried the banner |
| B:98 | engaged | A deviation from an established pattern in code I touch I fix directly rather than ask about. | The stale test checks were brought to the approved designs without asking (#2657 v5: grants set, codes, GP-01) |
| B:99 | engaged | I read each instruction against the whole conversation, the escalation record and session logs before asking anything. | The record of #2559 and the cfg_table use of verse_lexical were read before answering the researcher (#2658 v4) |
| B:100 | engaged | In reports and designs I give codes with their names, no bare or invented short codes. | Codes were given with names in reports and items (G2309 with its LSJ, step 1.1 senses) (#2658 v5) |
| B:101 | engaged | Any command the researcher must run I give as complete ready-to-run PowerShell in chat. | No command was left for the researcher to run in this session (iba/app/BUILD.md section 624) |
| B:102 | engaged | Status and close reports carry checked facts only, with context, grouped by the researcher framing, open items in the register. | The status reports gave checked figures with their limits (B:138 not met) on #2658 v5, #2657 v5, #2659 v3 |
| B:105 | engaged | A gap I diagnose goes to the researcher as a decision_required design before I build; build work is never logged self_correctable. | The P3 design went to the researcher before it was built (#2657 v2, built after #2657 v3) |
| B:114 | not engaged | No study phase work (scope, gaps, observe, claims, narrative) is done in this Developer session; code I change in those routines must keep them table-driven. |  |
| B:116 | not engaged | No verse reading in a Developer session; code I change must not gate or skip the reading of a verse. |  |
| B:123 | engaged | Before using a table or column in a count, design or code change I read its cfg_table and cfg_column use text and name it in my first message on that work; thin text is raised as a finding. | The recorded meaning of verse_lexical, strong_sense, strong_meaning_tree, read_packet, read_answer, read_failure and cfg_write_grant was read before use (#2658 v4) |
| B:124 | engaged | If my work touches an Ollama or other external call, the route comes from cfg_setting and the code checks the service first and refuses cleanly. | No external service was called in this session; no route to Ollama tried (iba/app/BUILD.md section 624) |
| B:125 | engaged | Any job I start that runs more than a few minutes is launched via Win32_Process Create with a log under Logs, and checked as outside the job object and progressing. | The answer-table regressions ran through Win32_Process Create with logs Logs/devmode/2658-answer-table-20261201.log and Logs/devmode/2657-answer-table-20261201.log |
| B:127 | not engaged | I take no collection through the study path here; code changes must keep that path traceable and free of bulk analysis. |  |
| B:129 | not engaged | No collection building here; code I touch must keep each surface in one collection with the base only a gathering instrument. |  |
| B:130 | not engaged | No node work as study; code touching nodes must keep the node rules (live observation, one surface, a node per variant). |  |
| B:131 | not engaged | I write no observations here; code I touch must keep observations founded, unique and node-linked. |  |
| B:132 | not engaged | No layer reading this session; code I change keeps the stage and step order per subgroup. |  |
| B:133 | not engaged | No lexical or claims reading; code I touch keeps the two readings separate and the 1.1 gate on S1. |  |
| B:134 | not engaged | No layer steps run; code changes keep every ledger aspect closed by an observation or a permitted none. |  |
| B:136 | not engaged | No collection validation run; code changes keep repair before delete and evidence before inner being. |  |
| B:137 | engaged | Any manual intervention I make is coded back into the package as repeatable code or config before called done; core code changed only for that. | No manual intervention on live data; the test reset is code in iba/app/tools/temp_2656_subgroup_review_test_run.py (#2659 v3) |
| B:138 | engaged | A reading-package routine I change is called complete only after an unaided run on an unread unit passes, on a dbsnapshot copy in this session, audited by Collection-Build Cycle. | RecordSenses and GroupPull are not called complete: their unaided runs are the next live runs (#2658 v5, #2657 v5) |
| E:4 | engaged | Open escalations assigned to Claude come before other work; I list them at start and report them. | The items assigned to Claude came first and were acknowledged each turn; #2657 worked to completion (#2657 v7) |
| E:5 | engaged | Work arrives from and is recorded in escalations; any deferred or left-as-is judgement I state gets its own escalation in the same turn. | The work came from and was recorded on escalations, the researcher words verbatim: #2658 v2, #2658 v4, #2657 v3, #2659 v2 |

## Conflicts and rules not followed

- B:97: iba/app/CHARTER.md section 4 points to memory feedback_developer_mode_vs_app_mode_operating_model for the full account; that memory was retired to archive on 2026-10-21 (#2184), so the document names a retired thing. The rule row governs.
- B:17: memory feedback_decide_dont_ask_b105_is_the_only_gate says decide and do not ask, while B:17 requires confirmation before non-trivial work and the memory index says memory holds no rule. B:17 and B:105 govern; the memory holds a rule outside cfg (governance.rules_must_be_config_driven).

## Close dispositions

- SC3:7bfc7326 :: recorded in #2657 v3
- SC3:156948cf :: no record needed: a question about whether the live database was written, answered in chat from read-only checks of the live tables; no decision or open work arose
- SC3:d2797698 :: recorded in #2659 v2
- SC3:e395c7a8 :: recorded in #2658 v6

