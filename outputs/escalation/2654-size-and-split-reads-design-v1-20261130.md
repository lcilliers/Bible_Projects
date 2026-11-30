# #2654: size a subgroup before its run, and read an oversize package in parts (design v1, 2026-11-30)

For the researcher's decision (B:105). Nothing here is built. The build is a Developer Mode task.

## 1. The researcher's words, verbatim

> previously I ruled that you need to size a subgroup before starting, and then split it into packets if needed. you abviously did not build this into package. Why not?

Then, on the offer to record the ruling and design the split:

> Yes, record and design

## 2. Why it was not built

- **The ruling was never recorded as config.** I searched the escalation records of #2538, #2609, #2637, #2644 and #2645, and `cfg_behaviour_rule`. None of them holds a rule to size before starting. The package reads its rules only from config, so a ruling held only in chat could not reach the code.
- **The build made the opposite choice.** #2538 v61 built ReadSenses as one package for the whole subgroup. Its reason: "each occurrence goes in exactly one sense, so it cannot be split". #2609 then raised the 3.1 cap (`elements.package_max_chars` from 160,000 to 400,000) rather than split ReadElements.
- **That reason does not hold.** The rule that each occurrence sits in exactly one sense is a check on the **whole answer**. It does not require a whole **packet**. The answer is already assembled in the database from staged items (`lib/readanswer.py`, `read_answer`), so it can gather items from several packets before the check runs.

The ruling is now proposed as a behaviour rule, `unit-sized-before-its-loop-and-read-in-parts` (configmaint.propose, waiting for approval; see #2654).

## 3. What the package does today

| read | step | unit answered | when over the limit | limit (`layer.read_types`) |
|---|---|---|---|---|
| ReadWords | S1 | one ledger row per word | batches the words to the limit | `limits` 40,000 (a single word may exceed it) |
| ReadSenses | 1.1 | one row for the subgroup, recorded whole | **refuses** (PC-06) | 100,000 |
| ReadEnrichment | 1.2 | one row for the subgroup, recorded whole | **refuses** | 110,000 |
| ReadStructure | 2.1 | rows per item and partner | batches (`batch_rows` 15) | 60,000 |
| ReadEvidence | gate | the evidence of the subgroup | refuses | 60,000 |
| ReadElements | 3.1 | one row for the subgroup, recorded whole | **refuses** | 400,000 (raised in #2609) |
| ReadBehaviours | 3.2 | one row for the collection | **refuses** | 400,000 |

Nothing sizes the later reads before S1. The block on #2645 surfaced only at 1.1, after S1 of the subgroup was already done: 101,153 characters against 100,000.

## 4. The design

### P1. Size before the loop opens (LayerNext)

When LayerNext names a subgroup at S1, it adds a size line for each read of the loop. Example:

`size: S1 6 packets; 1.1 ~118,000 of 100,000 -> 2 parts; 1.2 ~95,000 of 110,000 -> 1; 2.1 batched; 3.1 ~210,000 of 400,000 -> 1`

- **The estimate** uses only data that exist before S1: the occurrences and verses of the subgroup, the lexicon of its codes, and the older observations on its occurrences. It adds an allowance per occurrence for the observations the earlier steps will write. The allowance is a new setting, `layer.read_types <read>.size_allowance` (characters per occurrence), set from the runs measured so far.
- **Every read measures its real package again when it is served**, and follows P2 when it is over. The estimate only warns in advance; it does not stop anything.
- **The same line is printed at every LayerNext of the subgroup**, with the steps already closed left out.

### P2. A read over its limit is served in parts, not refused

All four one-package reads follow the same pattern. The unit stays one ledger row, recorded once.

1. **Parts.** The read divides its material into parts, each within `package_max_chars`. The division never separates what one judgement needs:

   | read | part by | kept together |
   |---|---|---|
   | ReadSenses (1.1) | lettered Strong's code (the grain, RG-21), packed greedily | the S1 readings of a code with their occurrences and the older observations on them |
   | ReadEnrichment (1.2) | sense | a sense with the lexicon of its codes |
   | ReadElements (3.1) | sense (the evidence observations taken up under each sense) | an observation with the occurrences it covers |
   | ReadBehaviours (3.2) | subgroup | the 3.1 findings of a subgroup |

   A single code (or sense) larger than the limit by itself is split by verse order. This is the one case that must be said in the packet.

2. **Each packet says `part k of n`.** Parts after the first also show what was staged in the earlier parts, kept compact: for 1.1, each sense's key, text, codes and occurrence count; for 3.1, each finding's key, kind and text. A later part can then add to an existing sense or finding instead of writing it again (RW-03).

3. **Answer items.** A sense or finding staged in one part can be extended from a later part by naming its key. 1.1 gains one item, `extend`, which adds carries or occurrences to a sense staged earlier. For 3.1 and 3.2, findings already carry a key. The items go in `layer.answer_items`.

4. **Staging across packets.** `read_packet` gains `unit_key`, `part` and `parts`. Answer stages each item on its own packet, as now. `assemble` for a split unit joins the staged items of every part's packet into one answer.

5. **Checks.**
   - CheckAnswer on any part runs the checks an item can have alone, plus a running count of what is still uncovered.
   - CheckAnswer on the last part runs the checks of the whole answer: each occurrence in exactly one sense, every S1 reading carried, every observation taken up rested on or declared not used, RW-13. They run exactly as they run today on a single packet.
   - Record is allowed only on the last part and writes the whole unit in one transaction, as now.

6. **Refusal for size alone ends.** PC-06 refuses only a single indivisible piece over the limit (one verse of one code), names it, and points to its escalation.

### P3. Rules and config

- B:139 (proposed) gains a `cfg_rule_scope` row, `ps Collection-Build.ps1`, so it reaches the session at the first LayerNext. It is also added to `layer.run_start rules`, so a run session restates it.
- `layer.read_types` gains `part_by` and `size_allowance` for each of the four reads.
- The refusal texts of PC-06 are reworded to match P2.

### P4. Test (B:138)

- **Unaided live run:** the blocked subgroup itself, desire; desired; desires; desiring; desirous, from 1.1 to its gate in a run session. Its 1.1 package is over the limit, so it exercises the split. The run is audited with Cycle.
- **Copy tests:** a subgroup that fits in one part, to confirm nothing changes for small units; and a test with a hand-lowered limit for 3.1, since no live 3.1 is over 400,000.

## 5. Decisions asked

- **D1. The split for 1.1.**
  - (a) *Recommended:* part by lettered Strong's code, as in P2. A code's readings stay whole, which is the grain the senses are drawn from.
  - (b) Part by S1 packet order.
- **D2. The limits raised instead of a split (3.1, 3.2 at 400,000).**
  - (a) *Recommended:* keep them for now; the split applies above them.
  - (b) Lower them back to 160,000 once P2 is built.
- **D3. The blocked subgroup in the meantime** (#2645 v32).
  - (a) Wait for this build.
  - (b) *Recommended:* raise `senses.package_max_chars` to 110,000 now, as a one-off with its reason in the setting's `use` text, so the run of desire continues. The build then follows for want and will, which will be larger.

## 6. What this does not change

The run gates stay as they are: CheckAnswer before Record, the refusal rules, the evidence gate, the Cycle audit and the compliance file. ReadWords and ReadStructure keep their batching.
