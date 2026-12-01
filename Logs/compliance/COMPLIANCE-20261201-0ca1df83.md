# Session compliance -- 20261201 -- session 0ca1df83-ddac-4634-aee0-7b30833962d6

Mode: run

> Escalation #2173 P2. Written by Claude at session start, checked by `Compliance.ps1 -Action Check -Phase Start`; evidence added during the session and checked at close (`Session-Close.ps1`, SC6). One row per rule: what it requires of me in THIS session, in my own words, or `not engaged` with the reason. Never copy the rule text. The `|` character may not be used inside a cell.

## Acknowledgement

I have read the governance settings, behaviour rules and escalation rules, and will comply with them.

## Rules

| id | status | requires / reason | evidence |
|---|---|---|---|
| G:governance.escalation.scope | engaged | Any open item, anomaly or blocker met in this run goes into the escalation table, on #2645 or a new item, not left in chat. | The record defect raised as #2658 v1; the open 2.1 row recorded on #2645 v39 |
| G:governance.study_status | engaged | The study is active; this run's reading of the desire subgroup is done only through the collection package commands. | Review and senses answered only through Collection-Build.ps1 on packets 137 and 138 (#2645 v38) |
| B:2 | engaged | I report a packet or step done only after the package has confirmed its write (Answer and CheckAnswer output). | Review reported done only after RecordReview wrote it; step 1.1 reported not recorded (#2645 v38) |
| B:4 | engaged | Anything I conclude in a reading without direct grounding in the packet data is marked inferential. | The suspected cause of the record defect and of the open 2.1 row marked inferential: #2658 v1, #2645 v39 |
| B:16 | engaged | No question tool; any question goes in plain chat or as an escalation hand-over. | No question tool used; the open decision handed over on #2645 v40 |
| B:19 | engaged | I answer only from the verse and lexical data the packets give; where data is missing I flag it rather than guess. | Senses built from the readings and lexicon of packet 138 only; the record failure stopped, not guessed past (#2658 v1) |
| B:20 | engaged | I take the cheapest route: one package command per call, packet views read for their data only, no subagents. | One package command per call, no subagents; each packet answered in one Answer call (#2645 v38) |
| B:21 | engaged | An open item raised in chat this run becomes an escalation in the same turn. | The 2.1 anomaly put by the starting session recorded the same turn on #2645 v39 |
| B:22 | engaged | The run is already approved; I carry it through packet by packet without asking to continue. | Review and senses carried through without asking to continue (#2645 v38) |
| B:24 | engaged | When I report run state I give the command output it rests on, and keep a structural pass apart from fitness. | CheckAnswer pass kept apart from the refused record, with the refusal output quoted on #2658 v1 |
| B:27 | engaged | Any multi-line string I pass to PowerShell is a here-string, never a bash heredoc. | No multi-line strings passed; every PowerShell call used single-line arguments (#2645 v40) |
| B:28 | not engaged | No terminal error has been pasted by the researcher; if one is, I diagnose and fix it. |  |
| B:34 | engaged | Claims about the run's state are cited to the package output or the #2645 record, not memory. | Run state cited to LayerNext and record output on #2645 v39 |
| B:36 | engaged | No superlative about the data unless every candidate was checked. | No superlative written in the senses or the records (#2645 v38) |
| B:99 | engaged | I read the instruction against the #2645 record and LayerNext output before asking anything they already answer. | The next step taken from LayerNext output, nothing asked that it answered (#2645 v38) |
| B:100 | engaged | Step codes and rule ids I write carry their names. | Step and rule codes named in the records: GP-05 review, LR-02 grounds check, step 1.1 senses (#2658 v1) |
| B:102 | engaged | The run report carries checked facts with context and states its limits; open items go to the register. | Limits stated and open items registered: #2658 v1, #2645 v40 |
| B:114 | not engaged | No synergy or narrative work in this run; engaged only if a package step asks for it. |  |
| B:116 | engaged | Each verse I read in a packet is read for what it says in its context, not by keyword. | Each screen pair judged on its verses in context (packet 137, #2645 v38) |
| B:127 | engaged | The subgroup is read item by item through the package, never by bulk analysis. | Each of the 127 readings placed in a sense by its content (packet 138, #2645 v38) |
| B:130 | engaged | Any node the package writes from my answers keeps one surface per node, soft deletes and its collection. | No node written this run: the senses record was refused before writing (#2658 v1) |
| B:131 | engaged | Observations I give are each founded on the data, not duplicated, and only soft-deleted. | Each staged sense carries its basis and lexicon grounds; none recorded yet (#2645 v38) |
| B:132 | engaged | I follow the package's stage and step order and leave each step closed before the next. | Review recorded before step 1.1 opened, as LayerNext ordered (#2645 v38) |
| B:133 | engaged | I keep the lexical reading of a word apart from what it says of the inner being. | Sense texts state meaning in context only, nothing of the inner being (packet 138, #2645 v38) |
| B:134 | engaged | Every aspect the ledger opens in a step is closed by an observation or by a permitted none. | Ledger row 3449 of step 1.1 left open with its blocker recorded, not closed by force (#2645 v40) |
| B:137 | engaged | Any step I take outside the package methods is to be encoded back into the package before the run counts as done; I aim to take none. | No step taken outside the package after LayerNext; the record defect sent for a package fix (#2658 v1) |
| B:138 | engaged | The run is audited by Cycle; each call is one package command or the reading of its views, so the audit can pass. | Calls after LayerNext were package commands or the reading of their views and rules; audited by SC18 at this close (#2645 v40) |
| E:5 | engaged | The researcher's words on #2645 are recorded verbatim on it in the same turn. | The researcher's words, Close the run, recorded verbatim on #2645 v40 |

## Conflicts and rules not followed

_(one line per rule: `- <id>: <the conflict, both sides named / why it is not or cannot be followed>`; every rule listed by the start check as naming a retired thing must be here)_

## Close dispositions

_(session-close: one line per finding still open: `- <finding key> :: fixed` | `:: carried OT-nn.n` / `:: carried #nnnn` | `:: no record needed: <reason>` (SC3 only) | `:: in register OT-nn.n` / `#nnnn` (SC4))_

- SC3:8cadb99b :: no record needed: the task brief sent by the starting session local_ea244719, not a message typed by the researcher; its instruction start-run 2645 continue is recorded on #2645 v37
- SC3:35f9501c :: recorded in #2645 v40
- SC16:Escalation.ps1_-Action_Raise :: fixed: my own usage slips, a Raise sent without its parameters to see them and a title over 60 characters; the shortened title was raised as #2658; no tool fault
- SC18:desire :: carried #2645
- SC3:e8068175 :: recorded in #2645 v42
- SC3:b14f9e36 :: recorded in #2645 v43

