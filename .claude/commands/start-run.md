---
description: Start a run session — one subgroup of a collection through the analytic package, with the least carried in the session (#2637 L1)
---

# Start Run — a session that runs the analytic package

For a session that only runs the analytic package (`iba/app/ps/Collection-Build.ps1`: LayerNext, the reads,
Answer, CheckAnswer, the records) on ONE subgroup of a collection. Any other work is a standard
session (`/start-project`); building or fixing the app is Developer Mode. Argument: the collection,
and the subgroup where the researcher names one.

Run these steps in order and nothing else from `/start-project`. Do not run the bootstrap, the
escalation list or the thread audit, and do not read USER-GUIDE.md: the commands print what comes
next, and the database holds the state (`cfg_setting layer.run_start` sets what this session is
given).

## 1. Rules: the run's compliance file

```powershell
.\iba\app\ps\Compliance.ps1 -Action Template -Mode Run
.\iba\app\ps\Compliance.ps1 -Action Check -Phase Start
```

Fill the file as `/start-project` step 3 describes (the acknowledgement, then each rule in your own
words, or `not engaged` with the reason). It holds only the rules `layer.run_start rules` names,
including `governance.study_status`. The start is not complete until Check passes. In this session
the point-of-use hook leaves out what `layer.run_start point_of_use_drop` names: the method rules
(each read gives them in its rules file) and the USER-GUIDE lines.

## 2. The run's escalation

Each run is one escalation. If the researcher named one, move it to in-progress with their words
verbatim (`Escalation.ps1 -Action Update -Id <id> -State in-progress -Comment '...' -AnsweredBy Claude`).
Otherwise raise one (`Escalation.ps1 -Action Raise`) for this collection and subgroup.

## 3. Where the unit stands

```powershell
.\iba\app\ps\Collection-Build.ps1 -Action LayerNext -Collection <name>
```

Then follow what it prints, one command at a time.

## 4. How the run is worked

- The first packet of each read names its rules file
  (`<layer.working_dir>/rules/rules-<command>-<version>.md`). Read that file once. A later packet
  that names the same file needs no second reading. Read each packet view for its data.
- Answer a packet in one call where you can (`Answer -Packet <n> -Items '[...]'`). Each item is
  checked as its own Answer, and a refusal lists only the items to send again.
- Carry nothing in the chat that the database holds. After any break, run LayerNext.
- Make no tool call outside the package commands and the reading of their views. The Cycle audit
  (B:138) fails the run on one.
- One subgroup per session. When LayerNext names the next subgroup (or a collection step),
  stop and run `/close-run`.

## 5. Report and run

State in three lines:
- that the compliance file passes
- the run's escalation
- the unit and the command LayerNext gave

Then run it.
