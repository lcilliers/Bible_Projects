# Session close (#1875, rebuilt #2173)

> Generated 2026-12-01T05:24:03Z by `session.close` (#1875, rebuilt #2173). Detection only; remediation is Claude's (`.claude/commands/session-close.md`). A finding is cleared by fixing it, or by a disposition in the compliance file's `## Close dispositions` that the check accepts. **The commit is blocked while any finding is open.**

- session: `0ca1df83-ddac-4634-aee0-7b30833962d6` (CLAUDE_CODE_SESSION_ID; mode run); started 2026-12-01T05:15:22Z; window base commit `9e447498880548d9403bf0d097f83102333777c9`
- compliance file: `Logs/compliance/COMPLIANCE-20261201-0ca1df83.md`; session log: `Logs/SESSION-LOG-20261201-run-2645-desire-senses.md`
- **open findings: 4**; cleared by disposition: 0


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

4 open finding(s); SC3 2, SC16 1, SC18 1

<a id="sc1-session-and-window"></a>
## SC1 Session and window

_no finding_

<a id="sc2-spine-fatal"></a>
## SC2 Spine (FATAL)

_no finding_

<a id="sc3-researchers-words-recorded"></a>
## SC3 Researcher's words recorded

- **OPEN** `SC3:8cadb99b`: researcher message 2026-12-01T05:15 is in no escalation comment written this session: "Task (from the session that started this one):
Background (from the session that started this one):
Escalation #2645 runs the desire collection through the anal"
- **OPEN** `SC3:35f9501c`: researcher message 2026-12-01T05:23 is too short to be matched; name where it is recorded: "Close the run"

<a id="sc4-open-items-in-the-register"></a>
## SC4 Open items in the register

_no finding_

<a id="sc5-analysis-integrity"></a>
## SC5 Analysis integrity

Chapters changed: none; quote parts checked: 0; register check findings now: 42.

_no finding_

<a id="sc6-rule-compliance"></a>
## SC6 Rule compliance

_no finding_

<a id="sc8-session-log"></a>
## SC8 Session log

_no finding_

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

_no finding_

- **OPEN** `SC16:Escalation.ps1_-Action_Raise`: Escalation.ps1 -Action Raise failed 2 times this session: Raise refused, 3 problem(s):; error: short_description is 82 chars, over the 60-char title limit. It must read like a title/subject naming the topic -

_no finding_

- **OPEN** `SC18:desire`: the Cycle audit of desire since 2026-12-01T05:15:22Z is FAIL: 0 unstated refusal(s), 0 crash(es), 0 other file(s), 38 call(s) outside the package (2026-12-01T05:15:29 Skill: {"skill": "start-run", "args": "2645 continue"}; 2026-12-01T05:15:32 PowerShell: .\iba\app\ps\Compliance.ps1 -Action Template -Mode Run; 2026-12-01T05:15:34 PowerShell: .\iba\app\ps\Compliance.ps1 -Action Template -Mode Run)
