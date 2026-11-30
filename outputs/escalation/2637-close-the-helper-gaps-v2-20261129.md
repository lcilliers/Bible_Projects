# #2637 -- closing the helper gaps of the strive run, and the not-built list

Developer Mode, 2026-11-29. Status: design for approval (B:105, B:17). Nothing built.
v2 replaces F1 with the researcher's direction (#2637 v24): answers are written to the database
through a command, not to files.

## 1. What the strive run actually did

The Cycle audit of the strive run (#2638, `_analytics/surfaces/exports/collection-cycle-strive-v2-20261129.md`)
passed because it counts files only. The session transcript (`3d283b80`, from the run's start at
2026-11-26T15:37:09Z) shows 189 shell commands that are not a package command. Counted by what they
did (one command may do several):

| what the inline code did | commands |
|---|---|
| find the newest package file | 124 |
| write the answer into the package JSON | 91 |
| parse the package JSON to read parts of it | 59 |
| slice the readable view | 13 |
| generate answers in a loop | 8 |
| other (listing files, reading reports) | 24 |

The loop kind: at 2026-11-29T07:54:34 (ReadEvidence, contention) every observation was marked
`true` with one identical reason. That is templated answering, which B:127 forbids. It is raised
as #2639.

Causes:
- **G1.** The answer is a JSON form inside a package of thousands of lines, so only a script can fill it.
- **G2.** No command names the file to act on next.
- **G3.** The view keeps the rows apart from their verses.
- **G4.** The audit cannot see inline code.
- **G5.** Nothing refuses repeated text.

## 2. Why v1 put the answer in files, and why the table is better

v1 kept a JSON answer because the recorders already take one. That was the smallest change to the
code, not the best design for the process. The researcher's direction is better on every count
that matters to the study:

| | answer files (v1) | answer table (v2) |
|---|---|---|
| form of an answer | a JSON shape the reader must get right each time | the same command and parameters every run; the shape is fixed by the code |
| when a fault is found | at CheckAnswer, after the whole answer is written | at once, on the item being written |
| what is kept | files that pile up and must be archived | one table holding every read and its result, queryable |
| use afterwards | parse files | query: every reading of a verse, a word, a subgroup, with its result, for forming the observations and for learning |
| audit | must tell an answer-file edit apart from a script | every action is a package command; anything else fails |

The costs, stated honestly:
- **One command per answer item.** A reading the size of strive needs several hundred calls. Each
  one is small and plain, and they replace the 189 helper commands and the edits they made.
  The number is an estimate, not counted.
- **Text goes in as a command parameter.** An apostrophe inside a single-quoted PowerShell string
  must be doubled. The Answer command's usage says so, and a fault shows at once on that item.
- **Schema change.** Two new tables, registered in `cfg_table` and `cfg_column` (B:123), built by
  a migration under a named snapshot.

## 3. Proposed fixes

| # | fix |
|---|---|
| F1a | **`read_packet` table**, one row for each Read run: read type, collection, subgroup, the ledger rows (`collection_layer_item`) and observations it served, when it was served, and its state (open, recorded, superseded). A new Read of the same unit supersedes the open packet. The evidence itself stays where it is in the database; the packet records what was served. |
| F1b | **`read_answer` table**, one row for each answer item: packet, ledger row, item kind (reading, sense, enrichment, finding, older, verdict, repair, element, behaviour), target (word, subject or observation id) and the answer fields. The fields are action, kind, basis, verdict, obs_text, grounds, occurrences, nature, into, reason and the 3.1/3.2 parts. Each row also holds its state (staged, refused, recorded, superseded), its refusal keys, the observation it became, and when it was written. Which fields each read takes is config (`layer.read_types`, answer fields), printed in the packet. |
| F1c | **`Collection-Build.ps1 -Action Answer -Packet <id> -Ledger <id> -Item <kind> [-Target ...] -Text '...' -Grounds '...' -Occurrences 1,2 -Basis stated ...`** stages one item. The item's own rules run at once (verse copy, grounds, allowed values, occurrences within the unit), and a refused item names its rule keys. `-AnswerId <id>` with new values supersedes a staged item and keeps the old row. |
| F1d | **`-Action AnswerList -Packet <id>`** shows what is staged, refused and still missing for each ledger row: the reader's checklist, from the table. |
| F1e | **`CheckAnswer -Packet <id>` and `Record<Read> -Packet <id>`** run the whole-answer rules on the staged rows (coverage, merges, consume, F5) and write through the existing recorders in one transaction. The recorders get the answer assembled from the table inside the code; the reader never sees or touches JSON. A JSON `-File` answer is refused [PC-01], so the old route cannot come back. |
| F2 | Each Read ends by printing the packet id, the view path and the next command ready to run. No search for the newest file. |
| F3 | The view (`.md`, for reading the evidence) writes each row as one block with its verses and occurrences. Parts are split by `limits.view_max_chars`, never inside a row. The package JSON is no longer written (the packet is in the table). When its packet is recorded, the view moves to `archive/`, so working files do not pile up. |
| F4 | Cycle `-Since` audits the Claude Code transcript of the window. The transcript folder is a new `cfg_setting` row. Allowed calls are: a package command (`Collection-Build.ps1` or `Escalation.ps1`, parameters only, no pipe, no `;`, no variable) and a Read of a view. Anything else fails the audit, named with its time and command. B:138 is amended to name this check. |
| F5 | An answer whose same free text (reason, why, obs_text, finding) repeats across more than `limits.max_repeated_text` items is refused at Record, keyed to B:127. The Answer command warns on the second repeat. |

## 4. The not-built list carried in #2637 (BUILD.md 603)

| # | gap | proposed |
|---|---|---|
| C6 | An older observation cannot be consumed until its later occurrences in the subgroup have nodes. | Item action `carry`: the item stays staged on the subgroup and is offered again in the next packet until its occurrences are covered. |
| C7 | Older-observation classes (process notes, pointer notes, count notes, table fragments, bare label, heading) are judged afresh each time. | The classes and the action for each go in config (`layer.reading`). The packet marks each candidate with its class; the reader confirms it or overrides it. |
| C8 | A data error can only be named in the text at S1 and 2.1. | A `flag` item (type `data_quality`) is allowed at S1 and 2.1. |
| E1 | Partner position, side and distance are not in the 2.1 packet. | They are given for each partner occurrence, from `verse_lexical` word order. |
| E4 | No disposition for a partner used only grammatically. | Disposition `form_only` with its reason: it closes the row and writes no pairing. |
| F2 | Validation action parameters | Closed by K7 (#2637 v21). |
| F3 | Superlatives and universal words are not flagged. | The Answer command flags an `obs_text` with a configured word (most, never, always, no verse, every, all). The item takes `-ConfirmedUniversal` with its evidence; an unconfirmed flag is refused at Record [B:36]. |
| K10 | A locked file or database crashes the run. | Retry on lock, with the count and wait set in config, then a named refusal. |

## 5. Build order and test

1. Tables and config: migration under a named snapshot, registered, `apply_logged`.
2. The Answer, AnswerList and Record-from-table path, one read type at a time in loop order:
   grouping, ReadWords, ReadSenses, ReadEnrichment, ReadStructure, ReadSweep, ReadEvidence,
   ReadElements, ReadBehaviours.
3. F2, F3, F4, F5, then section 4.
4. Tests on a `dbsnapshot.copy_db` copy, printing failures only: for each read type, a packet
   answered item by item through the Answer command (no hand-built JSON), checked and recorded. The
   past refusals of the known-failures catalogue are replayed as regression cases.
5. Done only under B:138: the next unread subgroup, run live in a standard session from Read to
   gate. The Cycle audit, transcript included, must find nothing. The copy tests prove the commands;
   they do not prove the routine.

The size of this build means it may span more than one Developer Mode session. Where it stops,
#2637 records the point reached.

## 6. Decision

- [ ] Approve sections 3 to 5 as the scope of this build. Decision: ______
