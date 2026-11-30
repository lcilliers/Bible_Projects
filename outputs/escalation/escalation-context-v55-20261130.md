# What the open escalations point to

> Generated 2026-11-30T04:53:31Z by `Escalation.ps1 -Action Context` (#2173 P1). Every file named in any field of any version of each open escalation (raised, in-progress, re-assigned), resolved to its latest live version. **Read the resolved file**, not the one named. Findings: `missing` = no live version exists (the escalation points at nothing); `bare` = a bare filename (cfg_escalation rule 7).

- escalation #2637; findings: **19**


## Contents

- [Escalations](#open-escalations-and-their-files)

<a id="open-escalations-and-their-files"></a>
## Open escalations and their files

### #2637 -- Read commands need helpers Claude improvised on boast

state `re-assigned`, next action `approved`, assigned Claude

| named | where named | read this (latest live) | status | size / changed |
|---|---|---|---|---|
| `boast/boasting (#2620): every pull, check, write and gate ran through the package (Collection-Build.ps1` | comment v1 | -- | **missing** -- no live version exists | -- |
| `.json` | comment v1, comment v21 | -- | **missing** -- no live version exists | -- |
| `occmap.py` | comment v1 | -- | **missing** -- no live version exists | -- |
| `build_elems.py` | comment v1 | -- | **missing** -- no live version exists | -- |
| `resolve.ps1` | comment v1 | -- | **missing** -- no live version exists | -- |
| `mkreport.py` | comment v1 | -- | **missing** -- no live version exists | -- |
| `iba/app/ps/Collection-Build.ps1` | context v1, context v3, context v5, context v6 … | `iba/app/ps/Collection-Build.ps1` | current | 18448 B, 2026-11-29 12:56 |
| `iba/app/lib/readcommands.py` | context v1, context v3, context v5, context v6 … | `iba/app/lib/readcommands.py` | current | 120449 B, 2026-11-30 04:35 |
| `iba/app/lib/layerinner.py` | context v1, context v3, context v5, context v6 … | `iba/app/lib/layerinner.py` | current | 49496 B, 2026-11-26 14:59 |
| `outputs/escalation/2620-boast-boasting-loop-v1-20261126.md` | context v1 | `outputs/escalation/2620-boast-boasting-loop-v1-20261126.md` | current | 8084 B, 2026-11-26 11:04 |
| `outputs/escalation/2637-manual-interventions-boast-boasting-v1-20261126.md` | comment v3, context v3, context v5, context v6 | `outputs/escalation/2637-manual-interventions-boast-boasting-v1-20261126.md` | current | 11901 B, 2026-11-26 11:16 |
| `iba/app/lib/layerreading.py` | context v3, context v5, context v6, comment v10 … | `iba/app/lib/layerreading.py` | current | 116700 B, 2026-11-30 04:35 |
| `iba/app/lib/observationrecord.py` | context v3, context v5, context v6, comment v10 … | `iba/app/lib/observationrecord.py` | current | 39143 B, 2026-11-26 15:28 |
| `BUILD.md` | comment v5, comment v9, comment v12, comment v13 … | `iba/app/BUILD.md` | **bare** -- bare filename (rule 7); resolved by its unique name | 2132021 B, 2026-11-30 04:42 |
| `outputs/escalation/2637-build-plan-v1-20261126.md` | comment v5, context v5, resolution v5, comment v6 … | `outputs/escalation/2637-build-plan-v3-20261126.md` | newer -- a newer version than the one named exists | 10038 B, 2026-11-26 11:56 |
| `outputs/escalation/2637-known-failures-catalogue-v1-20261126.md` | comment v9 | `outputs/escalation/2637-known-failures-catalogue-v1-20261126.md` | current | 3444 B, 2026-11-26 11:56 |
| `iba/app/tools/temp_2637_failure_log_test_run.py` | comment v9 | -- | **missing** -- no live version exists | -- |
| `iba/app/lib/buildvalidate.py` | comment v10 | `iba/app/lib/buildvalidate.py` | current | 35621 B, 2026-11-26 14:43 |
| `iba/app/lib/refusalrules.py` | comment v12, context v12, context v13, context v23 … | `iba/app/lib/refusalrules.py` | current | 10695 B, 2026-11-26 14:35 |
| `handlers/collectionbuild._logged keys each line of a refused message ([PC-02] ...), and read_failure keeps the keys. Design per #2637 v10: the registry is in config, not keys written into the code. Tests iba/app/tools/temp_2637_refusal_keys_test_run.py` | comment v12, context v12, comment v27, comment v29 | `iba/app/tools/temp_2637_refusal_keys_test_run.py` | current | 10540 B, 2026-11-29 12:55 |
| `USER-GUIDE.md` | comment v12, comment v13 | `iba/app/USER-GUIDE.md` | **bare** -- bare filename (rule 7); resolved by its unique name | 186044 B, 2026-11-30 04:42 |
| `GOVERNANCE.md` | comment v12 | `iba/app/GOVERNANCE.md` | **bare** -- bare filename (rule 7); resolved by its unique name | 13347 B, 2026-11-30 04:42 |
| `iba/app/handlers/collectionbuild.py` | context v12, context v13, context v21, context v23 … | `iba/app/handlers/collectionbuild.py` | current | 82195 B, 2026-11-29 12:59 |
| `iba/app/migration/archive/encode_2637_refusal_keys_v1_20261126.py` | context v12 | -- | **missing** -- no live version exists | -- |
| `iba/app/db/snapshots/kept/iba-20261126T143916Z-pre-2637-checkanswer-apply.db): cfg_step collection.check_answer with routing and grants. The refusal registry gains site_reads, so it is rebuilt from config by refusalrules.build (317 sites). The archived X4 migration now writes the registry only where absent: re-run on a copy, it had replaced the X3 registry. Tests iba/app/tools/temp_2637_check_answer_test_run.py` | comment v13 | -- | **missing** -- no live version exists | -- |
| `iba/app/lib/collectionvalidate.py` | context v13 | `iba/app/lib/collectionvalidate.py` | current | 22524 B, 2026-11-26 14:36 |
| `iba/app/tools/temp_2637_check_answer_test_run.py` | context v13 | -- | **missing** -- no live version exists | -- |
| `iba/app/migration/archive/encode_2637_check_answer_v1_20261126.py` | context v13 | -- | **missing** -- no live version exists | -- |
| `iba/app/tools/temp_2637_view_form_test_run.py` | comment v14, context v14, context v16, context v19 | -- | **missing** -- no live version exists | -- |
| `iba/app/lib/cycleview.py` | comment v16, context v16, context v23, context v24 … | `iba/app/lib/cycleview.py` | current | 9355 B, 2026-11-29 12:40 |
| `iba/app/tools/temp_2637_cycle_test_run.py` | context v16, comment v27, comment v29 | `iba/app/tools/temp_2637_cycle_test_run.py` | current | 4649 B, 2026-11-26 14:58 |
| `_analytics/surfaces/exports/collection-cycle-strive-v1-20261126.md` | comment v20, comment v22 | `_analytics/surfaces/exports/collection-cycle-strive-v2-20261129.md` | newer -- a newer version than the one named exists | 18835 B, 2026-11-29 07:57 |
| `_analytics/surfaces/exports/validate-pull-strive-v1-20261126.md` | comment v20 | `_analytics/surfaces/exports/validate-pull-strive-v1-20261126.md` | current | 1867 B, 2026-11-26 15:51 |
| `_analytics/surfaces/working_files/layers/validate-strive.json` | comment v20 | `_analytics/surfaces/working_files/layers/validate-strive.json` | current | 85888 B, 2026-11-26 15:51 |
| `Manifest-Rebuild.ps1` | comment v20 | `iba/app/ps/Manifest-Rebuild.ps1` | **bare** -- bare filename (rule 7); resolved by its unique name | 1926 B, 2026-11-06 13:59 |
| `iba/app/lib/manifest.py` | comment v21, context v21 | `iba/app/lib/manifest.py` | current | 22994 B, 2026-11-26 15:57 |
| `iba/app/tools/temp_2637_run2_fixes_test_run.py` | comment v21, context v21 | -- | **missing** -- no live version exists | -- |
| `iba/app/lib/collectiongroup.py` | context v21 | `iba/app/lib/collectiongroup.py` | current | 19106 B, 2026-11-29 12:38 |
| `outputs/escalation/2637-close-the-helper-gaps-v1-20261129.md` | comment v23, context v23, resolution v23, comment v24 … | `outputs/escalation/2637-close-the-helper-gaps-v2-20261129.md` | newer -- a newer version than the one named exists | 8764 B, 2026-11-29 09:25 |
| `outputs/escalation/2637-c8-data-flag-options-v1-20261129.md` | comment v27, context v27, resolution v27, comment v28 … | `outputs/escalation/2637-c8-data-flag-options-v1-20261129.md` | current | 1811 B, 2026-11-30 04:33 |
| `iba/app/tools/temp_2637_answer_table_test_run.py` | comment v27, context v27, comment v29 | `iba/app/tools/temp_2637_answer_table_test_run.py` | current | 26685 B, 2026-11-30 04:40 |
| `iba/app/lib/readanswer.py` | context v27 | `iba/app/lib/readanswer.py` | current | 30935 B, 2026-11-29 12:53 |
| `temp_2637_data_flag_test_run.py` | comment v29, context v29 | `iba/app/tools/temp_2637_data_flag_test_run.py` | **bare** -- bare filename (rule 7); resolved by its unique name | 17183 B, 2026-11-30 04:38 |
| `iba/app/migration/archive/encode_2637_data_flag_v1_20261130.py` | context v29 | -- | **missing** -- no live version exists | -- |
