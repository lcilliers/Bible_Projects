# #2637 C8 -- a data error found at S1 or 2.1: how it is recorded

Developer Mode, 2026-11-29. A decision for the researcher (B:44, B:105). Nothing is built.

## The gap

In the boast reading, a data error (Psa 10:3: the surface *boasts* also stored on H3588A, the conjunction *for*)
could only be written into a reading's text or grounds at S1 and 2.1. A `flag` finding exists only at 3.1.
RG-16 says data errors found while reading are flagged (tag `data-error`), not fixed in the reading. At S1 no
item carries that tag.

It needs a decision because the S1 recorder requires every occurrence of a word to sit in exactly one reading
(LR-02). A flag on an occurrence would be a second observation on it, so adding a flag changes that rule.

## Options

| | what | effect |
|---|---|---|
| a | A new answer item `data_flag` at S1 and 2.1: one observation of kind `flag`, tag `data-error`, nature evidence, with a node on each occurrence it flags. It is exempt from the one-reading-per-occurrence count, and its text says what is wrong in the stored data. | RG-16 is met where the error is seen. The flag is found through its nodes, like any observation. LR-02 gains a stated exception. |
| b | No new item. The recorder raises an escalation of its own whenever a reading's grounds or text names `data-error`. | No rule changes, but the flag lives in the escalation table, not on the occurrence. |
| c | Leave it as now: name the error in the text at S1 and 2.1, and flag it at 3.1. | No build. The error waits until 3.1 for its flag, and it is lost if no 3.1 finding touches it. |

Recommended: **a**. It records the error on the occurrence where it is found, as RG-16 asks, and the exception
to LR-02 is narrow (a flag is not a reading of the word).

## Decision

- [x] a -- researcher, 2026-11-30: "Option a"
