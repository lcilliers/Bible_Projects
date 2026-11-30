---
description: Close a run session — the run's escalation, the audit of the run window, the session log and git (#2637 L2)
---

# Close Run — the close of a session started with /start-run

## 1. The run's escalation

Update it with:
- the unit read (collection, subgroup, steps, packets)
- what LayerNext names next
- the researcher's words of this session, verbatim

Complete it when the subgroup's loop is through, or hand it to the researcher with
`-NextAction ready_for_approval -AssignedTo Researcher` and a resolution stating what is asked (rule 63).

## 2. Compliance evidence

For each engaged rule in the run's compliance file, write the evidence: the escalation id, the
packet, the command or the commit.

## 3. Session log

Write the session log as `/session-close` section 3 describes (`governance.session_log_dir`).

## 4. Detect

```powershell
.\iba\app\ps\Session-Close.ps1
```

The compliance file says `Mode: run`, so the close:
- skips the checks named in `layer.run_start close_skip`
- runs SC18: the Cycle audit (B:138) of every collection the session served a packet of, from the
  session's start

Fix each finding as `/session-close` section 2 describes, then run the close again until it is
clean.

## 5. Commit and push

Commit and push as `/session-close` section 6 describes. Then report the commit and the next unit
in two lines.
