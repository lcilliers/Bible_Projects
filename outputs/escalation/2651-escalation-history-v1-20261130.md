# Escalation deep history

## #2651 — collection.answer crashed: invalid literal for int() with b…
type=run_error source=collection

**v1** (2026-11-30T12:02:56Z, Claude) state=raised next_action=review assigned_to=Claude
> **short description (set this version):** collection.answer crashed: invalid literal for int() with b…
> **comment (set this version):** uncaught exception — not a routed fail()/escalate() Outcome
> **context (set this version):** {"traceback": "Traceback (most recent call last):\n  File \"C:\\Bible_study_projects\\iba\\app\\run.py\", line 152, in run_step\n    outcome: Outcome = handler(ctx)\n                       ~~~~~~~^^^^^\n  File \"C:\\Bible_study_projects\\iba\\app\\handlers\\collectionbuild.py\", line 75, in wrapper\n    out = fn(ctx)\n  File \"C:\\Bible_study_projects\\iba\\app\\handlers\\collectionbuild.py\", line 677, in answer\n    r = ra.withdraw(conn, pid, aid)\n  File \"C:\\Bible_study_projects\\iba\\app\\lib\\readanswer.py\", line 396, in withdraw\n    r = conn.execute(\"SELECT id FROM read_answer WHERE id=? AND packet_id=? AND state='staged'\", (int(aid), p[\"id\"])).fetchone()\n                                                                                                  ~~~^^^^^\nValueError: invalid literal for int() with base 10: '1507,1510,1511,1514,1515,1516,1517,1518,1520,1521,1524,1525,1527,1528,1532,1533'\n", "full_message": "collection.answer crashed: invalid literal for int() with base 10: '1507,1510,1511,1514,1515,1516,1517,1518,1520,1521,1524,1525,1527,1528,1532,1533'"}
> **tried (set this version):** uncaught exception — not a routed fail()/escalate() Outcome
