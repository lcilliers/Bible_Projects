# Pick-up notes: read2 live run, desire collection, subgroups will and desire (2 Dec 2026; to resume after 20 Jan 2027)

Written by run session 89346bc9-891d-45e1-9c57-990529672343. Everything below is also on escalation #2674 (comment) and pointed to from #2673, #2665, #2619, #2637, #2639, #2645, #2660.

## State at close (2 Dec 2026, about 08:15 UTC)

- `_analytics/read2/desire/state.json`: subgroups `will; willing; willingly; wills` and `desire; desired; desires; desiring; desirous` are complete in read, pairs, sweep, check and inner. 20 other subgroups were done earlier by the build session (report `_analytics/read2/desire/RUN-REPORT-v1-20261202.md`).
- NOT done: subgroup `want; wanted; wants` shows `read` with done [] and complete false in state.json (pairs, sweep, check, inner are complete). Read.ps1 -Action Next -Collection desire currently names that subgroup first. Look at it before anything else: either its read was recorded outside the state file, or it is a state bug (not mine; unchecked).
- NOT run, as instructed: collection-level moves sweep_rest, check_inner, gather, across for desire.
- Commits: c51aa600 (work) and 9720890e (session log git section), pushed to main. Close report `iba/app/reports/session-close-v522-20261202.md`, 0 open findings. Session log `Logs/SESSION-LOG-20261202-run-read2-desire-will-desire.md`. Compliance file `Logs/compliance/COMPLIANCE-20261202-89346bc9.md`.
- Rollback snapshot of the live run: `iba/app/db/snapshots/kept/` (made by the build session before its first live Record; it predates all of this session's writes, so restoring it would drop both subgroups and the 20 earlier ones).

## What was written (counts at 2 Dec 08:10)

Live observations created since 07:43: 135 (29 group, 29 enrichment, 1 data-error, 48 pairing, 14 relation, 9 statement, 2 link, 3 party); live nodes 1,218; 288 soft deletes logged (includes 55 dry-run observations ids 26159-26213 and 26 own duplicate groups in desire). Nothing hard-deleted.

- will: new senses (groups gA..gN, qA..qP, sA..sC, uA, vA..vC with enrichments), data-error dA (surface "will" on particle codes), 14 inner-being findings f1..f14 (ids from 26333 up), pairing observations from the pairs parts.
- desire: the subgroup already had older layer-1 senses (ids 25208-25219), layer-1 enrichments, layer-2 pairings and layer-3.1 inner-being observations from the old method. This run kept them (bulk keep), added two pairings (Song 7:10, Psa 73:25), and withdrew its own new senses because they put 35 occurrences in two senses. Older observations that copy more than 7 verse words were soft-deleted from the subgroup's scope (63 ids); nodes held elsewhere stay.

## Defects and decisions waiting (all on #2674, assigned to the researcher)

1. The AUTOMATIC SPLIT note in each part packet is the same text in every part (names the read split, not the part). Example: "This part holds 91 of the 178 occurrences" in desire read parts 1 and 2 (they show 51 and 40 occurrences); "67 of 232" in will pairs part 1 (shows 45).
2. The part count of a move grows while it is recorded (will pairs 7, 8, 9; desire read 5, 6; desire pairs 7, 8) because the packet carries the existing observations the earlier parts wrote. A part number from an earlier Pull may no longer match. After a Record, run Next or re-Pull the last part to learn whether another part appeared.
3. A part packet lists only the older senses (layer-1 groups) whose nodes lie in that part. In desire, occurrences already in a sense of another part looked uncovered, so new senses were written and the check reported "occurrence in 2 senses" for 35 occurrences. Decision needed: show all senses of an occurrence in its part, or make the check/recorder refuse a new sense for an occurrence already in a sense.
4. Next does not give a part number; a second Pull of a part overwrites its packet.
5. A delete item on an observation that has nodes elsewhere withdraws only the nodes here (the observation stays live); the Record counts say "deleted N" for fewer than the ids sent. This is probably by design (B:131/B:130) but is not stated in the move text.
6. SC18 ("a run session served no packet since ...") fired because read2 packets are not registered in the packet register the session close reads. Dispositioned `carried #2674`.
7. #2673 (Record -Dry committed to the live database) was fixed by the build session (BEGIN before the item loop in `iba/app/lib/read2/record.py`, test T17). Check after any change to record.py that -Dry still rolls back: run a -Dry Record with one new item and count `ib_observation` rows before and after.

## How this run was done (for the next run session)

- Order per subgroup: read parts, pairs parts, sweep, check, inner. After sweep, run Pull -Move check: it lists observations that copy more than 7 consecutive verse words and occurrences in two senses. Fix them with a Record -Move sweep -File <scratch answer.json> (delete items), then Pull check again until "0 problem(s)".
- Always Dry first (now safe), then the real Record. Use `-File` with an answer file under the session scratchpad when an answer is not a part's own.
- Texts are refused for the words all, every, never, always, most, no (the whole word); more than 7 consecutive verse words; grounds not found in the verse (curly apostrophes in the verse text break a straight-apostrophe ground); `of` pointing at an item that was refused; basis read with no grounds on an update that changes text.
- Existing observations with nodes in a part are listed in that part's packet and may simply be kept in bulk: {"action":"keep","ids":[...],"nature":"evidence"} (inner: nature inner_being).
- This session also used Bash/Python to read packets and to build answer files; the unaided-run audit (B:138) may therefore fail on this run. A cleaner repeat should use only Read/Grep of the packet and Write of the answer.
- Time: will about 17 minutes wall (including the #2673 handling); desire about 7 minutes (older material was kept in bulk). Tokens not measured.

## To do after 20 Jan 2027, in order

1. Read #2674 and #2665 (Escalation.ps1 -Action Context -Id 2674) and the researcher's answers.
2. Check state.json for `want; wanted; wants` (read not complete) and run `Read.ps1 -Action Next -Collection desire`.
3. Decide whether the older inner-being observations of desire (244, kept as they stand, 143 evidence observations not traced by inner-being findings: "unrested_evidence 143") need new 3.1 findings or only the old ones.
4. Run the collection-level moves of desire (sweep_rest, check_inner, gather; across only when `read2.complete_statuses` lists the status of the partner collections).
5. The old-method items #2619, #2637, #2639, #2645, #2660 stay on hold until the researcher decides on them; read their comments for the pointer to this note.
6. SC10: 19 build-session files are named in no BUILD.md entry (carried #2665): `iba/app/lib/read2/*.py`, the encode_2665/2660 migrations, four `iba/app/tools/temp_25*_test_run.py`. The build session or a developer session owes the BUILD.md entry.
