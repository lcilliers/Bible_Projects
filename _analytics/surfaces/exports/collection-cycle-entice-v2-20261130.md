# Reading cycle -- entice

Window: since 2026-11-30T06:03:10Z. Read-only view (Collection-Build.ps1 -Action Cycle; #2637 X6, X7).

## Steps

- putting to the test: S1 closed, 1.1 closed, 1.2 closed, 2.1 closed, 3.1 closed -- complete
- luring astray: S1 closed, 1.1 closed, 1.2 closed, 2.1 closed, 3.1 closed -- complete
- being tempted: S1 closed, 1.1 closed, 1.2 closed, 2.1 closed, 3.1 closed -- complete
- the collection: 3.2 closed, 3.3 none

## Ledger

- 1.1 observed validated: 3
- 1.2 observed validated: 3
- 2.1 none validated: 3
- 2.1 observed validated: 113
- 3.1 observed validated: 3
- 3.2 observed validated: 1
- S1 observed validated: 33

## Packets served (read_packet)

- packet 25 2026-11-30T06:03:21Z GroupPull: recorded
- packet 26 2026-11-30T06:04:41Z ReadWords / putting to the test: recorded
- packet 27 2026-11-30T06:07:07Z ReadSenses / putting to the test: recorded
- packet 28 2026-11-30T06:07:49Z ReadEnrichment / putting to the test: recorded
- packet 29 2026-11-30T06:08:29Z ReadStructure / putting to the test (double-meaning): recorded
- packet 30 2026-11-30T06:09:01Z ReadStructure / putting to the test (qualifier): recorded
- packet 31 2026-11-30T06:11:26Z ReadStructure / putting to the test (entity): recorded
- packet 32 2026-11-30T06:12:09Z ReadStructure / putting to the test (direction): recorded
- packet 33 2026-11-30T06:12:55Z ReadStructure / putting to the test (pairing): recorded
- packet 34 2026-11-30T06:14:50Z ReadStructure / putting to the test (pairing): recorded
- packet 35 2026-11-30T06:16:46Z ReadStructure / putting to the test (pairing): recorded
- packet 36 2026-11-30T06:18:41Z ReadSweep / putting to the test (sweep): recorded
- packet 37 2026-11-30T06:19:01Z ReadEvidence / putting to the test (evidence-validation): recorded
- packet 38 2026-11-30T06:21:55Z ReadEvidence / putting to the test (evidence-validation): recorded
- packet 39 2026-11-30T06:24:17Z ReadEvidence / putting to the test (evidence-validation): recorded
- packet 40 2026-11-30T06:25:34Z ReadElements / putting to the test: recorded
- packet 41 2026-11-30T06:28:07Z ReadWords / luring astray: recorded
- packet 42 2026-11-30T06:30:05Z ReadWords / luring astray: recorded
- packet 43 2026-11-30T06:30:19Z ReadSenses / luring astray: recorded
- packet 44 2026-11-30T06:30:59Z ReadEnrichment / luring astray: recorded
- packet 45 2026-11-30T06:31:34Z ReadStructure / luring astray (double-meaning): recorded
- packet 46 2026-11-30T06:32:41Z ReadStructure / luring astray (qualifier): recorded
- packet 47 2026-11-30T06:34:10Z ReadStructure / luring astray (entity): recorded
- packet 48 2026-11-30T06:34:57Z ReadStructure / luring astray (direction): recorded
- packet 49 2026-11-30T06:35:47Z ReadStructure / luring astray (pairing): recorded
- packet 50 2026-11-30T06:38:00Z ReadStructure / luring astray (pairing): recorded
- packet 51 2026-11-30T06:40:09Z ReadStructure / luring astray (pairing): recorded
- packet 52 2026-11-30T06:42:07Z ReadStructure / luring astray (pairing): recorded
- packet 53 2026-11-30T06:42:34Z ReadEvidence / luring astray (evidence-validation): recorded
- packet 54 2026-11-30T06:45:08Z ReadEvidence / luring astray (evidence-validation): recorded
- packet 55 2026-11-30T06:47:37Z ReadEvidence / luring astray (evidence-validation): recorded
- packet 56 2026-11-30T06:49:54Z ReadElements / luring astray: recorded
- packet 57 2026-11-30T06:51:54Z ReadWords / being tempted: recorded
- packet 58 2026-11-30T06:52:09Z ReadSenses / being tempted: recorded
- packet 59 2026-11-30T06:52:24Z ReadEnrichment / being tempted: recorded
- packet 60 2026-11-30T06:52:40Z ReadStructure / being tempted (qualifier): recorded
- packet 61 2026-11-30T06:53:05Z ReadStructure / being tempted (pairing): recorded
- packet 62 2026-11-30T06:53:28Z ReadEvidence / being tempted (evidence-validation): recorded
- packet 63 2026-11-30T06:54:07Z ReadElements / being tempted: recorded
- packet 64 2026-11-30T06:54:33Z ReadBehaviours: recorded
- answer items: recorded 632, superseded 9, withdrawn 1

## Views written in the working folder


## Refusals and crashes

- 2026-11-30T06:05:53Z collection.answer refused (putting to the test): rules B:36
- 2026-11-30T06:10:39Z collection.answer refused (putting to the test): rules B:36
- 2026-11-30T06:12:42Z collection.check_answer refused (putting to the test): rules B:131,RW-04
- 2026-11-30T06:27:36Z collection.check_answer refused (putting to the test): rules RG-03
- 2026-11-30T06:35:08Z collection.answer refused (luring astray): rules PC-03
- 2026-11-30T06:39:54Z collection.check_answer refused (luring astray): rules LR-02
- 2026-11-30T06:49:32Z collection.check_answer refused (luring astray): rules VA-04

## Audit (B:138)

- verdict: FAIL
- refusal lines naming no rule (unstated): 0
- crashes: 0
- files in the working folder no package command writes: 0
- tool calls outside the package (session transcripts, 893 call(s) read): 2
  - 2026-11-30T06:55:50 Grep: outside the package|FAIL|tool call
  - 2026-11-30T06:56:02 Grep: T0[56]:\d\d:\d\d

_Generated by run RUN-20261130_065605_216-COLLECTIONBUILD (Collection-Build.ps1 -Action Cycle)._
