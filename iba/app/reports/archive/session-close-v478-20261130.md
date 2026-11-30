# Session close (#1875, rebuilt #2173)

> Generated 2026-11-30T15:44:30Z by `session.close` (#1875, rebuilt #2173). Detection only; remediation is Claude's (`.claude/commands/session-close.md`). A finding is cleared by fixing it, or by a disposition in the compliance file's `## Close dispositions` that the check accepts. **The commit is blocked while any finding is open.**

- session: `11f7c20b-1023-4f50-b9a4-2d108a91a1b7` (CLAUDE_CODE_SESSION_ID; mode developer); started 2026-11-30T15:19:57Z; window base commit `0972438e5340b9a0b0891c056a4d42e60f8d755a`
- compliance file: `Logs/compliance/COMPLIANCE-20261130-11f7c20b.md`; session log: `--`
- **open findings: 55**; cleared by disposition: 0


## Contents

- [Summary](#summary)
- [SC1](#sc1-session-and-window)
- [SC2](#sc2-spine-fatal)
- [SC3](#sc3-researchers-words-recorded)
- [SC4](#sc4-open-items-in-the-register)
- [SC5](#sc5-analysis-integrity)
- [SC6](#sc6-rule-compliance)
- [SC8](#sc8-session-log)
- [SC9](#sc9-decisions-reached-their-targets)
- [SC10](#sc10-buildmd-coverage)
- [SC12](#sc12-publish)
- sc15
- sc16
- sc17
- sc18

<a id="summary"></a>
## Summary

55 open finding(s); SC3 9, SC6 41, SC8 1, SC15 3, SC17 1

<a id="sc1-session-and-window"></a>
## SC1 Session and window

_no finding_

<a id="sc2-spine-fatal"></a>
## SC2 Spine (FATAL)

_no finding_

<a id="sc3-researchers-words-recorded"></a>
## SC3 Researcher's words recorded

- **OPEN** `SC3:643bccc5`: researcher message 2026-11-30T15:22 is too short to be matched; name where it is recorded: "Start with #2642"
- **OPEN** `SC3:9aab1678`: researcher message 2026-11-30T15:28 is too short to be matched; name where it is recorded: "2652 option a"
- **OPEN** `SC3:f9a9634b`: researcher message 2026-11-30T15:32 is too short to be matched; name where it is recorded: "Approve both"
- **OPEN** `SC3:2a9e0264`: researcher message 2026-11-30T15:32 is too short to be matched; name where it is recorded: "Start with #2651"
- **OPEN** `SC3:3e74b784`: researcher message 2026-11-30T15:37 is too short to be matched; name where it is recorded: "Start with #2649"
- **OPEN** `SC3:536a5e8d`: researcher message 2026-11-30T15:40 is too short to be matched; name where it is recorded: "Approve #2649"
- **OPEN** `SC3:a2542980`: researcher message 2026-11-30T15:41 is too short to be matched; name where it is recorded: "Start with #2653"
- **OPEN** `SC3:3ea1f76f`: researcher message 2026-11-30T15:43 is too short to be matched; name where it is recorded: "Approve #2653"
- **OPEN** `SC3:0ae2ff86`: researcher message 2026-11-30T15:44 is too short to be matched; name where it is recorded: "Run session close"

<a id="sc4-open-items-in-the-register"></a>
## SC4 Open items in the register

_no finding_

<a id="sc5-analysis-integrity"></a>
## SC5 Analysis integrity

Chapters changed: none; quote parts checked: 0; register check findings now: 42.

_no finding_

<a id="sc6-rule-compliance"></a>
## SC6 Rule compliance

- **OPEN** `SC6:G:governance.escalation.scope`: engaged, with no evidence
- **OPEN** `SC6:G:governance.past_precedent_investigation_signals_missing_config`: engaged, with no evidence
- **OPEN** `SC6:G:governance.primary_responsibility`: engaged, with no evidence
- **OPEN** `SC6:G:governance.project_change_rule`: engaged, with no evidence
- **OPEN** `SC6:G:governance.project_operations`: engaged, with no evidence
- **OPEN** `SC6:G:governance.rules_must_be_config_driven`: engaged, with no evidence
- **OPEN** `SC6:G:governance.scope_iba_app`: engaged, with no evidence
- **OPEN** `SC6:G:governance.scope_project`: engaged, with no evidence
- **OPEN** `SC6:G:governance.study_status`: engaged, with no evidence
- **OPEN** `SC6:B:1`: engaged, with no evidence
- **OPEN** `SC6:B:2`: engaged, with no evidence
- **OPEN** `SC6:B:4`: engaged, with no evidence
- **OPEN** `SC6:B:10`: engaged, with no evidence
- **OPEN** `SC6:B:16`: engaged, with no evidence
- **OPEN** `SC6:B:17`: engaged, with no evidence
- **OPEN** `SC6:B:18`: engaged, with no evidence
- **OPEN** `SC6:B:19`: engaged, with no evidence
- **OPEN** `SC6:B:20`: engaged, with no evidence
- **OPEN** `SC6:B:21`: engaged, with no evidence
- **OPEN** `SC6:B:22`: engaged, with no evidence
- **OPEN** `SC6:B:23`: engaged, with no evidence
- **OPEN** `SC6:B:24`: engaged, with no evidence
- **OPEN** `SC6:B:25`: engaged, with no evidence
- **OPEN** `SC6:B:27`: engaged, with no evidence
- **OPEN** `SC6:B:31`: engaged, with no evidence
- **OPEN** `SC6:B:34`: engaged, with no evidence
- **OPEN** `SC6:B:36`: engaged, with no evidence
- **OPEN** `SC6:B:40`: engaged, with no evidence
- **OPEN** `SC6:B:44`: engaged, with no evidence
- **OPEN** `SC6:B:83`: engaged, with no evidence
- **OPEN** `SC6:B:97`: engaged, with no evidence
- **OPEN** `SC6:B:98`: engaged, with no evidence
- **OPEN** `SC6:B:99`: engaged, with no evidence
- **OPEN** `SC6:B:100`: engaged, with no evidence
- **OPEN** `SC6:B:101`: engaged, with no evidence
- **OPEN** `SC6:B:102`: engaged, with no evidence
- **OPEN** `SC6:B:105`: engaged, with no evidence
- **OPEN** `SC6:B:123`: engaged, with no evidence
- **OPEN** `SC6:B:137`: engaged, with no evidence
- **OPEN** `SC6:E:4`: engaged, with no evidence
- **OPEN** `SC6:E:5`: engaged, with no evidence

<a id="sc8-session-log"></a>
## SC8 Session log

- **OPEN** `SC8:log`: no session log in Logs/ names this session (11f7c20b-1023-4f50-b9a4-2d108a91a1b7); write it (governance.session_log_required_content)

<a id="sc9-decisions-reached-their-targets"></a>
## SC9 Decisions reached their targets

_no finding_

<a id="sc10-buildmd-coverage"></a>
## SC10 BUILD.md coverage

_no finding_

<a id="sc12-publish"></a>
## SC12 Publish

- narrative copy: not needed (no chapter changed)
- threads register export: not needed (no thread row changed)

- **OPEN** `SC15:.claude/commands/start-run.md:7:Collection-Build.ps1`: `.claude/commands/start-run.md` line 7 names `Collection-Build.ps1`, which does not resolve
- **OPEN** `SC15:iba/app/GOVERNANCE.md:158:close-run.md`: `iba/app/GOVERNANCE.md` line 158 names `close-run.md`, which does not resolve
- **OPEN** `SC15:iba/app/USER-GUIDE.md:108:Session-Close.ps1`: `iba/app/USER-GUIDE.md` line 108 names `Session-Close.ps1`, which does not resolve

_no finding_

- **OPEN** `SC17:mechanism_task_completed`: a task completed that BUILD.md names as built this session, and `iba/docs/project-map.md` did not change: #2642 Copy tests write taste exports into the live folder; #2653 Lean copy tests assume their migrations unapplied

_no finding_
