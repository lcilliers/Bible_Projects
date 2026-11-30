# #2637 -- closing the helper gaps of the strive run, and the not-built list

Developer Mode, 2026-11-29. Status: design for approval (B:105, B:17). Nothing built.

## 1. What the strive run actually did

The Cycle audit of the strive run (#2638, `_analytics/surfaces/exports/collection-cycle-strive-v2-20261129.md`)
passed: no stray file, no unstated refusal, no crash. It passed because the audit counts files only.
The session transcript of that run (`3d283b80`, from 2026-11-26T15:37:09Z, the run's start) shows
189 shell commands that are not a package command. Counted by what they did (one command may do several):

| what the inline code did | commands |
|---|---|
| find the newest package file (`Get-ChildItem ... Sort-Object LastWriteTime`) | 124 |
| write the answer into the package JSON (`ConvertFrom-Json`, set `answer`, `ConvertTo-Json`, `Set-Content`) | 91 |
| parse the package JSON to read parts of it | 59 |
| slice the readable view with `Select-String` and line ranges | 13 |
| generate answers in a loop | 8 |
| other (listing files, reading reports) | 24 |

Example of the loop kind (2026-11-29T07:54:34, ReadEvidence, contention): every observation of the
package was given `verdict='true'` with one identical `why` text, in a `ForEach-Object`. That is the
templated, one-pass answering that B:127 forbids. The other seven loop commands are at 15:50:45,
16:16:49, 16:17:01, 16:17:09 (2026-11-26) and 07:54:26, 07:54:44, 07:56:27 (2026-11-29).

So the package still needs helper code. The routines are not complete under B:138, although
#2637 v22 and #2638 recorded them as passed. Why the package forces it:

- **G1. The answer lives inside the package.** Every Read writes one JSON holding the evidence and an
  `answer` form (`iba/app/lib/readcommands.py`, "fill the `answer` part of the package"). The JSON
  runs to thousands of lines, so no tool can fill it except a script.
- **G2. No command names the file to act on.** The paths carry a timestamp and the reader has to
  find the newest one.
- **G3. The view does not keep a row with its evidence.** The verses and the rows are separate
  sections, so the reader slices them to put each row beside its verses.
- **G4. The audit cannot see inline code.** `iba/app/lib/cycleview.py` checks refusals, crashes and
  files. A command typed into the shell leaves no file behind.
- **G5. Templated answers are not refused.** Nothing in CheckAnswer or Record stops one reason text
  being repeated across a whole answer.

## 2. Proposed fixes (one build, tested on a copy)

| # | fix | where |
|---|---|---|
| F1 | Each Read writes the answer form as its own small file, `<package>.answer.json`, beside the package. The file names its package. The reader fills it with the file tools (Write or Edit), never a script. CheckAnswer and every Record take `-File <answer file>` and load the package it names. An answer still inside the package is refused [PC-01], so the old route cannot come back. | `iba/app/lib/readcommands.py`, `iba/app/handlers/collectionbuild.py` |
| F2 | Each Read ends by printing the view path(s), the answer path and the two next commands ready to run: CheckAnswer and Record, with full paths. No search for the newest file is needed. | `iba/app/handlers/collectionbuild.py` |
| F3 | The view writes each row as one block that holds its verses and occurrences. The parts are still split by `limits.view_max_chars`, but never inside a row, so each part can be read whole with the Read tool. | `iba/app/lib/readcommands.py` view |
| F4 | Cycle `-Since` also audits the Claude Code transcript of the session(s) in the window. The transcript folder is a new `cfg_setting` row. The audit lists every tool call that is not one of: a package command (`Collection-Build.ps1`, `Escalation.ps1` with parameters only, no pipes, no `;`, no variables); a Write or Edit of an answer file; a Read of a package view or answer file. Any listed call fails the audit, named with its time and command. B:138 is amended to name this check. | `iba/app/lib/cycleview.py`, config |
| F5 | CheckAnswer and every Record refuse an answer where the same free text (`why`, `reason`, `obs_text`, `finding`) repeats across more than a set number of items. The number is a new `limits.max_repeated_text` in `layer.read_types`. The refusal is keyed to B:127 and printed in each packet's `refused_when`. | `iba/app/lib/refusalrules.py`, recorders |

## 3. The not-built list carried in #2637 (BUILD.md 603)

| # | gap | proposed |
|---|---|---|
| C6 | An older observation cannot be consumed until its later occurrences in the subgroup have nodes. | The answer to such an observation is held: the recorder keeps it open with action `carry`, and the next package of the subgroup offers it again until the occurrences are covered. |
| C7 | Older-observation classes (process notes, pointer notes, count notes, table fragments, a bare label, a heading) are judged afresh each time. | A config list of the classes with the action each takes (a `cfg_setting` in `layer.reading`). The package marks each candidate with its class. The reader confirms or overrides it. |
| C8 | A data error can only be named in the text at S1 and 2.1. | The `flag` finding (type `data_quality`) is allowed at S1 and 2.1, as it is at 3.1. |
| E1 | Partner position, side and distance are not in the 2.1 package. | The package gives position, side and distance for each partner occurrence, from `verse_lexical` word order. |
| E4 | A partner used only grammatically ("in order to") has no disposition except a pairing finding. | A disposition `form_only` at 2.1, with its reason, that closes the row and writes no pairing. |
| F2 | Validation action parameters | Already built (K7, #2637 v21: the evidence package lists every action with its parameters). Closed. |
| F3 | Superlatives and universal words are not flagged. | CheckAnswer lists each `obs_text` containing a word of a configured list (most, never, always, no verse, every, all), for the reader to confirm with `confirmed_universal: true` plus the evidence. Unconfirmed is refused [B:36]. |
| K10 | A locked file or database crashes the run. | A retry on lock with a configured count and wait, then a named refusal. |

## 4. The data the loop answers touched

The eight loop-generated answers wrote evidence verdicts for strive (subgroups exertion toward an
end, going after, contention, joint striving) that were not read one by one. This is study data,
not code, and is raised as its own escalation, for a standard session. After F1-F5 are built, the
verdicts written by those eight commands are re-read through the package.

## 5. Done-test

As B:138 now reads, plus F4: the next unread unit (a subgroup not yet read) is run in a standard
session from its first Read to its gate. The Cycle audit, transcript included, finds no tool call
outside the allowed set. Before that, the build is tested on a `dbsnapshot.copy_db` copy with
cases for each fix, printing failures only (B:20). The copy tests prove the commands. They do not
prove the routine (B:138).

## 6. Decision

- [ ] Approve F1-F5 and the section 3 list as the scope of this build. Decision: ______
