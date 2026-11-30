# Escalation deep history

## #2649 — Rules hook state shared across concurrent sessions
type=issue source=researcher

**v1** (2026-11-30T10:45:18Z, Claude) state=on-hold next_action=review assigned_to=Claude
> **short description (set this version):** Rules hook state shared across concurrent sessions
> **comment (set this version):** Found in session 0f56f524 (2026-11-30): .claude/hooks/rules_at_point_of_use.py keeps what it has shown in one file, .claude/.rules-shown.json, holding a single session_id; when another Claude session runs at the same time each resets the other's list (state.get('session_id') != session), so every call of an operation with rules is refused again and again (Escalation.ps1 -Action Update refused five times; the file held session 3494eebe). Fix in Developer Mode: keep the shown list per session (a file or a key per session id). Not fixed here (a run session; the researcher, #2645 v6: fixes go to Developer Mode).
