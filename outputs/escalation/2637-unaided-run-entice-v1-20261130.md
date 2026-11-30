# #2637: the unaided run on collection entice (271), and what it found

Session 380d2db1, 2026-11-30. Escalation of the reading: #2643. Researcher, verbatim: "proceed with collection 'entice' (271)".

## The run

- **Window:** #2643 raised 2026-11-30T06:03:10Z. Step 3.2 was recorded at 06:55:35Z.
- **Path:** the run went GroupPull, then S1, 1.1, 1.2, 2.1 (with the sweep and the evidence check) and 3.1, for each of the three subgroups in turn: putting to the test, luring astray and being tempted. It ended with 3.2 for the collection. The last LayerNext printed 3.1=closed for every subgroup, and 3.2 validated.
- **Commands:** only Collection-Build.ps1 and Escalation.ps1. Every answer went item by item through `-Action Answer`, and every Record came after a CheckAnswer that passed.
- **Packets:** 25 to 64.
- **Result:** 3 subgroups, 35 3.1 elements, 4 behaviours, 2 relating findings at 3.2.
- **Data flags written:** 10. Repairs made at the evidence check: 9.

### Refusals in the window (all name a rule the packet stated)

| rule | where | what it was |
|---|---|---|
| B:36 | packets 26 and 30 | "every" and "all" in a text; reworded |
| RG-03 | packet 40 | three 3.1 findings had only object nodes; the role was changed to characteristic |
| RW-04 | packet 32 | a direction text copied a run of 1Ti 6:9; reworded |
| LR-02 | packet 50 | grounds were not an exact run of 1Ki 22:22; corrected |
| VA-04 | packet 55 | delete_neither on 16132, which is marked evidence; the action was withdrawn and the verdict set to true |
| PC-03 | packet 48 | my own probe with a wrong parent ledger row; it was unneeded and is kept as a refusal |

One command failed before it ran. A typographic apostrophe in a `-Set` value broke the PowerShell parse, so the command never reached the package. It was re-sent without that character.

### Audit (Collection-Build.ps1 -Action Cycle)

| -Since | report | verdict | flagged calls |
|---|---|---|---|
| 06:03:00Z | `_analytics/surfaces/exports/collection-cycle-entice-v1-20261130.md` | FAIL | 1: a Read of `iba/app/USER-GUIDE.md` at 06:03:02, my lookup of the Raise syntax just before the run began |
| 06:03:10Z (the raise) | `_analytics/surfaces/exports/collection-cycle-entice-v2-20261130.md` | FAIL | 2: Grep calls at 06:55:50 and 06:56:02, made after the 3.2 gate to read the audit report and the history of #2643 |

In both reports: 0 unstated refusals, 0 crashes, 0 other files.

Between 06:03:10Z and 06:55:35Z the reports name no call outside the package.

## Open decisions (decision_required, B:105: nothing below is built)

**G4: the audit window has no end.** Cycle reads every transcript call from `-Since` up to the moment it runs. So any read of the audit's own report, and the audit command itself, fall inside the window.
- a) Add `-Until <ISO time>` to Cycle, with the default set to the time of the last Record of the collection.
- b) Leave the window open, and add a rule that nothing outside the package may be read until Cycle has run.
- Recommendation: a. Decision: ______

**Does this run count as the B:138 pass for #2637?** The tool printed FAIL twice. Inside the run's own window (raise to 3.2 gate) it names no outside call.
- a) Accept it as passed once G4(a) is built and Cycle has been re-run with `-Until`.
- b) Treat it as failed, and run another collection after G4.
- Decision: ______

**G5: the 3.1 packet shows no definition for its subgroup.** Packet 40 printed `definition_of_the_subgroup: null`. The 3.2 packet (64) shows the definition recorded at GroupRecord (packet 25) for each subgroup. ReadElements does not read where GroupRecord writes.
- Fix: read the definition from the same place ReadBehaviours does.
- Decision: ______

**G6: the evidence check skips the 2.1 data flags.** ReadEvidence offered the S1 flag 24549. It did not offer these 2.1 flags: 24617, 24699, 24700, 24701, 24729, 24745, 24762, 24763 and 24786. All are stage layer-2, tag data-error, nature evidence, deleted 0 (iba.db, read-only query).

One of them, 24700, is partly wrong. It says "invited" in Judg 14:15 is stored on lo "and not on the verb of calling". The 2.1 pairing packet shows "invited" stored on both H3808 lo and H7121G qara at position 13. Because it was never offered, it could not be repaired.
- a) ReadEvidence takes in the data flags of every step of the subgroup.
- b) The data flags get a check of their own.
- Recommendation: a. With either option, 24700 is then restated through the package. Decision: ______

**G7: no route for a party or link between humans.** B:72 gives A (another being in its own right), B (another being with the human inner being) and C (no bearing). It names no value for a person acting on another person (Deu 13:6, Pro 16:29, 2Pe 2:14) or for a chain inside one person (Job 31:9 heart, then act). In this run I wrote such findings as operation or role, which take no route, and used party and route B only where God, a spirit or the devil acts.
- a) State in B:72 which route applies when a human acts on a human.
- b) Confirm the practice used here.
- Decision: ______
