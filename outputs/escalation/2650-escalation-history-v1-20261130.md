# Escalation deep history

## #2650 — Rules hook state shared across concurrent sessions
type=issue source=researcher

**v1** (2026-11-30T10:47:43Z, Claude) state=raised next_action=review assigned_to=Researcher
> **short description (set this version):** Rules hook state shared across concurrent sessions
> **comment (set this version):** Sessions 3494eebe (run #2645) and 0f56f524 ran at once on 2026-11-30. .claude/hooks/rules_at_point_of_use.py keeps one state file (.claude/.rules-shown.json) and resets it whenever the session_id differs, so each session wiped the other's shown list and every Write/Edit/command was denied again; the run could start only after the researcher paused the other session. Fix: key the state per session (for example one file per session id).
