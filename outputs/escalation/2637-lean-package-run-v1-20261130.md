# #2637: a lean session for running the analytic package (v1, 2026-11-30)

Developer Mode session fc38474b. For the researcher's decision (B:105): nothing here is built yet.

## 1. The researcher's direction, verbatim

> in the previous session I challenged the amount of data that is unnecssarily carried in the chat
> session, and the surpurflous data that is passed through to the reader. my understanding is that a
> standard session project-start does an elaborate check and rerun of the config. It may be necessary
> to have a special project-start routine that is specifically geared towards running the package.
> the package must run super efficient, without compromising quality and control. things lake passing
> through to the reader only the rules that is application to the reading operation (and not every
> reader is the same) and not carrying stuff in the chat that is accessble through the database. The
> whole intension is to write out in small packets and only read what is necessary for the next read,
> and clearing out memory to the minimum to run the specific session should be the priority.

## 2. What the entice run actually cost (measured)

The source is the transcript of standard session 380d2db1. That session read entice (271) from grouping to 3.2, packets 25 to 64. The figures come from its usage records and tool results.

| measure | value |
|---|---|
| assistant turns | 1,123 |
| tool calls | 957, of which 648 were `Collection-Build.ps1 -Action Answer` (one item each) |
| text added to context by all tool results | 971,204 characters (about 0.25M tokens) |
| input tokens re-read from cache over the session | 503,597,888 (about 448,000 per turn on average) |
| output tokens | 2,244,786 |

Where the 971k characters of tool results came from:

| source | characters | share | calls |
|---|---|---|---|
| Read of packet views | 302,442 | 31% | 39 |
| Grep (mostly of views) | 168,413 | 17% | 50 |
| `Answer` | 156,664 | 16% | 648 |
| Read of `iba/app/USER-GUIDE.md` | 55,865 | 5% | 2 |
| `LayerNext` | 47,509 | 4% | 6 |
| start routine, escalation list, other | about 240,000 | the rest | |

The packet views of entice hold 1,925,849 characters across 49 views. Of these, 952,243 characters (49%) are the three instruction sections: "The rules", "Refused when" and "What to do". These sections repeat from packet to packet. Among the 40 views that carry "The rules", there are only 9 distinct versions of that section, and one version appears 17 times.

**What this shows.** The data itself is not the main cost. The cost is the number of turns multiplied by the size of the context that each turn re-reads. Each of the 648 one-item Answer calls is a turn that re-reads everything carried so far. That includes the start routine, every view already read and every refusal. (Inferential: the per-turn split between the start, the views and the answers is estimated from the totals above, not measured turn by turn.)

So there are three levers:
- fewer turns
- a smaller context at the start
- a context that does not keep growing during the run

## 3. The design: five parts

Each part keeps every gate as it is:
- CheckAnswer before Record
- the refusal rules
- the evidence gate
- the Cycle audit
- the compliance file

Nothing is read by hand that the package does not supply.

### L1. A run-start routine (`/start-run`) instead of `/start-project` for a package session

It prints only what a package run needs:
- `governance.study_status`
- the unit to be run, and where it stands (LayerNext)
- the run's escalation id
- the rules for reading

It does **not** print or run any of these:
- the full rule set (119 active rules, 69,135 characters)
- the escalation list
- the thread audit
- the config re-check
- USER-GUIDE reads

Those stay in `/start-project` for standard sessions.

- **Option a (recommended):** add a new `deliver_when` value `package_run` to `cfg_behaviour_rule`. It is delivered together with the reading rules that `cfg_rule_scope` ties to the step. `Compliance.ps1 -Action Template -Mode Run` writes a compliance file holding only those rules, and Check works as today. The lists of what the routine prints and skips are a `cfg_setting` (`layer.run_start`), so they are config, not prose.
- **Option b:** keep `/start-project` and add a `-Lean` switch that skips the escalation and thread sections. This is smaller to build but saves less, because all rules are still printed.

### L2. One unit per session, and nothing carried that the DB holds

A package session runs one unit, then closes with a short close: the run record, a commit, and nothing else. The next unit starts in a fresh session. The DB already holds where a collection stands (LayerNext), so nothing has to be remembered between sessions.

- **Option a (recommended):** the unit is one subgroup through all its steps, S1 to 3.2.
- **Option b:** the unit is one step of one subgroup. This keeps the smallest context, but means more sessions and more starts.

L2 needs a lean close (`Session-Close.ps1 -Mode Run`). It checks only:
- the run's own escalation
- the Cycle audit of the run window
- git

### L3. Rules once per step, not once per packet

The read commands write the step's instruction sections ("The rules", "Refused when", "What to do") once, into a step-rules view for each step of the run. Each packet view then carries only its data and a one-line pointer to that file and its version. The reader reads the step rules once, and each packet only for its data. Per reader: the rules file is built from the rules `cfg_rule_scope` ties to that step's command, so the 3.1 reader does not receive the 2.1 sweep rules. On entice, this would have removed about 49% of the view text.

- **Option a (recommended):** step-rules views written by the read commands, with the pointer checked by `CheckAnswer`. CheckAnswer refuses an answer if the step-rules version it was read against is not current, so control is kept.
- **Option b:** leave the views as they are and only stop repeating the sections inside a split view (part-1 and part-2). This is a smaller saving.

### L4. One Answer call per packet, not one per item

`Answer` takes all of a packet's items in one call: a JSON array passed in a single-quoted here-string (B:27). The array goes through the same item checks as today, and any refusals come back together. This changes 648 calls into about 45 on a run the size of entice. That is the biggest single cut in turns, and with it the biggest cut in re-read context.

- **Option a (recommended):** `-Items` alongside today's one-item form, staged exactly as now. The Cycle audit allows it through a `layer.cycle allowed_shell` entry.
- **Option b:** an answer file written with the Write tool and passed as `-File`. This is the form the researcher objected to on boast (scratch files between pull and record), so it is not recommended.

### L5. Terse command output

These commands print one line each (counts and the next command) instead of echoing what was staged:
- `Answer`
- `CheckAnswer` on a pass
- `Record`
- `LayerNext`

Failures still print in full (B:20). The full text stays in the DB and in the run's report, where it can be read if needed.

## 4. What stays as it is (control)

- Every write goes through the package's Record commands, after a passing CheckAnswer.
- The Cycle audit still fails the run on any read or call outside the package.
- The compliance file is still written and checked, with the run's rules only.
- B:138: the first session on the lean routine is an unaided run, judged the same way as harden and entice.

## 5. Estimated effect (inferential)

On a run the size of entice:
- L4 cuts the turns from about 1,100 to about 450.
- L1 to L3 cut the context each turn re-reads from about 450k tokens to roughly 60k to 120k (a fresh session per subgroup, a small start, no repeated rules).

Together, the tokens re-read would fall by roughly 10 to 20 times. This is to be measured on the first run, the same way as section 2.

## 6. Decisions sought

1. L1: option a or b.
2. L2: option a (one subgroup per session) or b (one step).
3. L3: option a or b.
4. L4: option a or b.
5. L5: yes or no.
6. Build order. Recommended: L4 and L5 first (the biggest cut, small and contained), then L3, then L1 and L2 together.

On approval, each part is built in Developer Mode, tested on a database copy, and then proven by an unaided run of an unread subgroup (B:138).
