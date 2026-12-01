# #2660 Run cost: each call returns only what that call needs (v2)

Developer Mode session c091db1d, 2026-12-01. The figures come from run session 3a987ad0's own record: its transcript and the packages that `read_packet` 182 to 198 kept.

Researcher, verbatim: "EACH CALL MUST ONLY PASS THE CONTEXT FOR THAT CALL BACK AND NEVER PASS THE ENTIRE CONTEXT BACK WHILE IT IS NOT REQUIRED FOR RUNNING THE PACKAGE."

## 1. What session 3a987ad0 sent and received (measured)

There were 258 tool calls: 1,242,854 characters came back to Claude and 329,904 went out. Each call also resends the whole conversation so far, so every character below was paid again on every later call.

| where | characters | needed by the call? |
|---|---|---|
| start routine (61 calls before the first ReadSweep) | 201,070 | partly. The run was started with `/start-project` (its compliance file says `Mode: standard`), not `/start-run` |
| rules hook refusals (32): the rules and USER-GUIDE text, then the refused call sent again | 146,755 refusal text + 54,984 resent | no. In a run session the hook drops the `M` rules and the usage text (`layer.run_start point_of_use_drop`), but this was not a run session. The first `Answer` (21,726 characters) was refused and sent twice |
| the same file read twice (sweep view part 1, evidence view, both rules files, compliance, session-close) | 152,061 | no |
| verse text already served in an earlier packet of the same gate (packets 183 to 198) | 151,989 of 222,113 verse characters (68%); 419 distinct verses | no: the text was already in the conversation |
| `AnswerList -Packet 182` echoing all 196 staged answers | 25,766 | no: a count and the unanswered items are enough |
| the views themselves (first reads) | about 830,000 | yes, except as options B and D (section 3) reduce what is read |

Some overlap: the start routine's 201,070 includes some hook refusals. In total, about 530,000 of the 1.57 million characters sent or received were not needed by the call that carried them. That is before the resend multiplier, which makes the true share larger, because the waste sat early in the conversation.

Within one packet the verses are already printed once. The repeat is across packets of the same gate (M2 below).

## 2. Design: one rule, five mechanisms

**Rule (new cfg_behaviour_rule, wording for your approval):** *A package call returns only what that call needs. Anything already served to the session is referred to by its id, never sent again. A call that confirms (Answer, CheckAnswer, Record, AnswerList) returns one line of counts and the problems only. The package refuses to run outside a run session, so the run's lean start and hook settings always apply.*

| # | mechanism | change | measured saving on 3a987ad0 |
|---|---|---|---|
| M1 | The read commands (`Read*`, `Answer`, `Record*`, `AnswerList`, `CheckAnswer` of `iba/app/ps/Collection-Build.ps1`) refuse in a session whose compliance file is not `Mode: run`, with one line naming `/start-run` | `iba/app/lib/readcommands.py`, with the session lookup that `.claude/hooks/rules_at_point_of_use.py` run_drop already uses; the run start passes the session id to the command | the hook refusals (about 200,000) and most of the standard start (`Start-Iba`, thread audit) |
| M2 | Verse text once per gate per run: a verse that an earlier packet of the same subgroup gate served since the run started is listed by reference only (`Deu 18:6 — packet 184`) | `iba/app/lib/readcommands.py` read_evidence and `_verses_of`; the run start time is read from the run's compliance file | 151,989 |
| M3 | `AnswerList` prints the counts, then only the unanswered, withdrawn or failing items; `-Full` gives all | `iba/app/lib/readanswer.py` answer_list | about 25,000 per call |
| M4 | A view is read once: each part is written below the Read tool's limit (a cfg_setting of characters and lines per part), and the run audit (`Collection-Build.ps1 -Action Cycle -Since`) fails the run on a second read of the same view or rules file, naming it | `iba/app/lib/readcommands.py` `_write` / `view` part size from config; the `layer.cycle` audit gains the check | 152,061 |
| M5 | The hook never refuses a package command in a run session. With M1, every package command is in a run, and its rules are in the rules file read once | `.claude/hooks/rules_at_point_of_use.py` already does this in run mode; M1 guarantees run mode | covered by M1 |

## 3. Options that cut what is read (open, separate decision)

These cut what is read, not what is passed back, and need rule changes. They are not part of this design.

| # | option | needs |
|---|---|---|
| A | One step, or a few packets, per fresh `/start-run` session | a working practice; M1 makes `/start-run` the only way in |
| B | The evidence validation reads in full only the older observations and those the code checks flag; the subgroup's own build observations are sampled, with a full read if the sample finds an error. Measured: 212,572 of the 276,537 observation characters in packets 183 to 198 were the subgroup's own S1 to 2.1 observations | B:136, the VA rules, ReadEvidence |
| D | The sweep defers by code an older observation with no node on the subgroup to the collection that holds its nodes | B:127 (a deferral is not a reading), ReadSweep |
| E | A cheaper model for the verification reads | how runs are started (B:20) |
| F | The evidence validation once per collection, after 3.1 | B:132, B:136, the gate of 3.1 |

## 4. Test (B:97, B:138)

Built on a `dbsnapshot.copy_db` copy. Each mechanism is shown with its before and after characters on the same unit. Then an unaided `/start-run` on a subgroup not read before, audited by `Cycle -Since`, with the characters per call recorded on #2660 and compared with section 1.

## 5. Decision

- [ ] Approve the rule wording in section 2 as a new cfg_behaviour_rule
- [ ] M1 [ ] M2 [ ] M3 [ ] M4 [ ] M5
- [ ] Section 3: A [ ] B [ ] D [ ] E [ ] F [ ] (or later)
- Researcher's notes:
