# Escalation deep history

## #2642 — Copy tests write taste exports into the live folder
type=task source=researcher

**v1** (2026-11-30T05:57:09Z, Claude) state=raised next_action=review assigned_to=Claude
> **short description (set this version):** Copy tests write taste exports into the live folder
> **comment (set this version):** Found 2026-11-30 (Developer Mode session fc38474b, building #2637 G1-G3). The copy test iba/app/tools/temp_2637_answer_table_test_run.py (and iba/app/tools/temp_2637_g1g3_test_run.py, iba/app/tools/temp_2637_data_flag_test_run.py, which run through it or the same GroupPull path) runs on a database copy, but GroupPull and GroupRecord write the groups report of the test collection taste to the live surfaces.exports_root (_analytics/surfaces/exports/collection-groups-taste-vN-*.md), and versioning moves the earlier one to archive. Each run leaves a report whose text says "Test answer 1 of the copy run" as the current taste groups export; v1 to v19 came this way, and v19 is committed. This session removed the four its own runs added (v20 to v23) and restored v19 as committed. Not fixed: the tests still write there, and taste has never been grouped live. Proposed fix: the test harness points the export root at a scratch folder for its run (and the earlier test reports v1 to v19 move out of the live folder).
> **context (set this version):** iba/app/tools/temp_2637_answer_table_test_run.py; iba/app/tools/temp_2637_g1g3_test_run.py; _analytics/surfaces/exports

**v2** (2026-11-30T05:58:47Z, Claude) state=re-assigned next_action=ready_for_approval assigned_to=Researcher
> **resolution (set this version):** Approval sought: how to stop the copy tests writing into the live exports folder. Option a (recommended): the copy-test harness (iba/app/tools/temp_2637_answer_table_test_run.py, which iba/app/tools/temp_2637_g1g3_test_run.py and iba/app/tools/temp_2637_data_flag_test_run.py run through) sets the export root to a scratch folder for the length of its run, so GroupPull and GroupRecord on the copy write nothing under _analytics/surfaces/exports; and the 19 test reports already there (collection-groups-taste-v1 to v19, all reading "Test answer ... of the copy run", taste never grouped live: no read_packet and no collection_layer_item rows for it) are moved out of the live folder, v19 from the current folder and v1 to v18 from its archive. Option b: leave the harness as it is and only remove the test reports after each run by hand (the leak recurs on every test run). On approval of a, Claude builds it in Developer Mode and tests it on a copy.

**v3** (2026-11-30T10:39:51Z, Researcher) state=re-assigned next_action=approved assigned_to=Claude
> **comment (set this version):**   approved
