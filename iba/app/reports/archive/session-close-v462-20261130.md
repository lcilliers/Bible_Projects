# Session close (#1875, rebuilt #2173)

> Generated 2026-11-30T10:11:31Z by `session.close` (#1875, rebuilt #2173). Detection only; remediation is Claude's (`.claude/commands/session-close.md`). A finding is cleared by fixing it, or by a disposition in the compliance file's `## Close dispositions` that the check accepts. **The commit is blocked while any finding is open.**

- session: `0f56f524-75a3-4205-b5e6-d7008d6dfb8b` (CLAUDE_CODE_SESSION_ID; mode run); started 2026-11-30T10:04:01Z; window base commit `4ea958b9129fad1c411cb969e738956f961b9581`
- compliance file: `Logs/compliance/COMPLIANCE-20261130-0f56f524.md`; session log: `Logs/SESSION-LOG-20261130-desire-grouping-run.md`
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

4 open finding(s); SC3 1, SC4 2, SC18 1

<a id="sc1-session-and-window"></a>
## SC1 Session and window

_no finding_

<a id="sc2-spine-fatal"></a>
## SC2 Spine (FATAL)

_no finding_

<a id="sc3-researchers-words-recorded"></a>
## SC3 Researcher's words recorded

- **OPEN** `SC3:f9118c76`: researcher message 2026-11-30T10:04 is too short to be matched; name where it is recorded: "start-run"

<a id="sc4-open-items-in-the-register"></a>
## SC4 Open items in the register

- **OPEN** `SC4a:807e0fc7`: `Logs/SESSION-LOG-20261130-desire-grouping-run.md` line 29: open item names no OT-nn.n or #nnnn: "- Desire subgroup ambition, step S1 (words) and every subgroup after it: the next run (LayerNext)."
- **OPEN** `SC4a:907e9dd2`: `Logs/SESSION-LOG-20261130-desire-grouping-run.md` line 30: open item names no OT-nn.n or #nnnn: "- worldly standards: placement uncertain, settled when its verses are read in its subgroup run; listed in the scrutiny report."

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

_no finding_

_no finding_

- **OPEN** `SC18:desire`: the Cycle audit of desire since 2026-11-30T10:04:01Z is FAIL: 1 unstated refusal(s), 0 crash(es), 0 other file(s), 28 call(s) outside the package (2026-11-30T10:04:02 Skill: {"skill": "start-run"}; 2026-11-30T10:04:06 PowerShell: .\iba\app\ps\Compliance.ps1 -Action Template -Mode Run; 2026-11-30T10:04:08 PowerShell: .\iba\app\ps\Compliance.ps1 -Action Template -Mode Run)
