# Session compliance -- 20261201 -- session 52b2eabd-55e1-4479-a070-3bad6e3ae5d0

Mode: run

> Escalation #2173 P2. Written by Claude at session start, checked by `Compliance.ps1 -Action Check -Phase Start`; evidence added during the session and checked at close (`Session-Close.ps1`, SC6). One row per rule: what it requires of me in THIS session, in my own words, or `not engaged` with the reason. Never copy the rule text. The `|` character may not be used inside a cell.

## Acknowledgement

I have read the governance settings, behaviour rules and escalation rules, and will comply with them.

## Rules

| id | status | requires / reason | evidence |
|---|---|---|---|
| G:governance.escalation.scope | engaged | This run is recorded on escalation #2645; any block or anomaly found in the run goes onto it as a new version, not into chat only. || #2645 v53, #2645 v54 |
| G:governance.study_status | engaged | The study is ACTIVE, so this run of the desire subgroup through the analytic package may proceed as study work. || #2645 v54 (run of study work while ACTIVE) |
| B:2 | engaged | A step of the subgroup is called done only when LayerNext or the command output shows the recorded result, not because the command ran. || RecordElements -Packet 199 (observed 213, nodes 1476, validated True); LayerNext 3.1=closed |
| B:4 | engaged | Readings I write in answers are my interpretation of the verse; I do not present them as confirmed beyond what the packet data shows. || #2645 v54; findings recorded with basis read or stated, packets 199-206 |
| B:16 | engaged | No AskUserQuestion; a blocker I cannot resolve goes onto #2645 or a plain chat question. || #2645 v54 (no AskUserQuestion used) |
| B:19 | engaged | I act only on what LayerNext, the packets and the #2645 record show; if 3.1 still refuses I stop rather than guess a way round. || ReadElements packets 199-206; #2645 v54 |
| B:20 | engaged | I take the package commands in their cheapest form and do not read whole files or dumps beyond the packet views. || packets 199-206 read in view ranges; CheckAnswer -Packet 199 |
| B:21 | engaged | Any block or open item met in this run is added to #2645 in the same turn. || #2645 v54 |
| B:22 | engaged | Once LayerNext names the next command I run it through without stopping to ask at each step. || packets 199-206 answered through to RecordElements -Packet 199 |
| B:24 | engaged | My report quotes the actual command output (refusal text, counts) rather than a smoothed summary. || #2645 v54 (refusal kinds and counts quoted) |
| B:27 | engaged | Any multi-line argument I pass to the package is a PowerShell single-quoted here-string. || Answer -Items calls on packets 199-206 |
| B:28 | engaged | If ReadElements refuses at 3.1 again with word_missing, I record it and close; I do not finish the step some other way. || #2645 v54 (block re-checked by ReadElements, not routed around) |
| B:34 | engaged | Claims about where the subgroup stands come from LayerNext output and the #2645 record, cited. || #2645 v54; LayerNext output |
| B:36 | engaged | No superlative or universal word stands unchecked in a finding; one text with every was reworded. | Answer -Packet 200 (B:36 refusal corrected) |
| B:99 | engaged | The researcher instruction start-run is read against the #2645 record of earlier runs (v49-v52) before acting. || #2645 v53, #2645 v54 |
| B:100 | engaged | Step codes and subgroup names are given with their names in the escalation comment and report. || #2645 v54 |
| B:102 | engaged | The close report gives only checked counts (subgroups closed of 22, verses of 617) and the block, each with context. || #2645 v54 |
| B:114 | engaged | Answers are built from the packet views the app writes, never from memory of earlier readings. || packets 199-206 |
| B:116 | engaged | Where a packet gives verses I read each verse in its passage before answering on it. || packets 199-206 |
| B:127 | engaged | The desire collection moves through the full path one subgroup at a time; no bulk or templated answers. || RecordElements -Packet 199 |
| B:130 | engaged | Observations I record through Answer carry nodes as the package requires; I touch no out-of-scope verse. || RecordElements -Packet 199 (nodes 1476) |
| B:131 | engaged | Any observation I write interprets its verse, does not copy it beyond the word limit, and is not a duplicate. || CheckAnswer -Packet 199 (RW-04 refusals corrected) |
| B:132 | engaged | Only the desire; desired; desires; desiring; desirous subgroup is worked, in step order, from 3.1 as LayerNext gives. || LayerNext (desire subgroup 3.1=closed) |
| B:133 | engaged | The 3.1 inner-being step is not mixed with lexical analysis; evidence layer passed before it. || RecordElements -Packet 199 |
| B:134 | engaged | Every ledger item the step demands is closed by an observation or a permitted none through Answer. || CheckAnswer -Packet 199 passes (IB-04 every observation rested on or declared) |
| B:137 | engaged | I make no repair beside the package; a fault in it is recorded for Developer Mode, not patched in this run. || #2645 v54 (no repair outside the package) |
| B:138 | engaged | Within the run I use only Collection-Build.ps1 and Escalation.ps1 with literal parameters, read only packet views and their rules files, and the run is audited by Cycle at close. || Session-Close.ps1 SC18 Cycle audit |
| E:5 | engaged | The run and any block it meets are actioned through escalation #2645. || #2645 v53, #2645 v54 |

## Conflicts and rules not followed

_(one line per rule: `- <id>: <the conflict, both sides named / why it is not or cannot be followed>`; every rule listed by the start check as naming a retired thing must be here)_

## Close dispositions

- SC3:b0d0a781 :: recorded in #2645 v53
- SC4b:b0d0a781 :: in register #2645
- SC18:desire :: carried #2645
- SC10:iba/app/migration/archive/encode_2660_enforcement_fix_v1_20261201.py :: carried #2660
- SC10:iba/app/tools/archive/temp_2538_validate_step_test_run.py :: carried #2660
- SC10:iba/app/tools/temp_2505_layers_test_run.py :: carried #2660
- SC10:iba/app/tools/temp_2526_stage4_test_run.py :: carried #2660
- SC10:iba/app/tools/temp_2538_old_observations_test_run.py :: carried #2660
- SC10:iba/app/tools/temp_2538_subgroup_loop_test_run.py :: carried #2660
