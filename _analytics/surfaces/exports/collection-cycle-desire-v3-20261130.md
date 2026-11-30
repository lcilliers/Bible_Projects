# Reading cycle -- desire

Window: since 2026-11-30T10:56:07Z. Read-only view (Collection-Build.ps1 -Action Cycle; #2637 X6, X7).

## Steps

- ambition: S1 closed, 1.1 closed, 1.2 closed, 2.1 closed, 3.1 closed -- complete
- appetite: S1 closed, 1.1 closed, 1.2 closed, 2.1 closed, 3.1 closed -- complete
- crave; craved; craves; craving: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- debauchery: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- defiling passion: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- desirable: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- desire; desired; desires; desiring; desirous: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- eager; eagerness: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- fervent: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- incline; inclined: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- longed; longing; longs: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- lust; lusted; lusts: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- pant: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- passion; passions: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- sensual; sensuality: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- want; wanted; wants: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- wanton: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- will; willing; willingly; wills: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- wished; wishing: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- worldly standards: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- yearned; yearning; yearns: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- moved; moves: S1 none, 1.1 none, 1.2 none, 2.1 none, 3.1 none
- the collection: 3.2 none, 3.3 none

## Ledger

- 1.1 observed validated: 2
- 1.2 observed validated: 2
- 2.1 observed validated: 40
- 3.1 observed validated: 2
- S1 observed validated: 24

## Packets served (read_packet)

- packet 75 2026-11-30T10:57:22Z ReadWords / appetite: recorded
- packet 76 2026-11-30T10:59:34Z ReadSenses / appetite: recorded
- packet 77 2026-11-30T10:59:59Z ReadEnrichment / appetite: recorded
- packet 78 2026-11-30T11:00:21Z ReadStructure / appetite (double-meaning): recorded
- packet 79 2026-11-30T11:01:07Z ReadStructure / appetite (qualifier): recorded
- packet 80 2026-11-30T11:01:37Z ReadStructure / appetite (entity): recorded
- packet 81 2026-11-30T11:01:52Z ReadStructure / appetite (direction): recorded
- packet 82 2026-11-30T11:02:09Z ReadStructure / appetite (pairing): recorded
- packet 83 2026-11-30T11:02:59Z ReadStructure / appetite (pairing): recorded
- packet 84 2026-11-30T11:03:22Z ReadSweep / appetite (sweep): recorded
- packet 85 2026-11-30T11:03:44Z ReadEvidence / appetite (evidence-validation): recorded
- packet 86 2026-11-30T11:04:41Z ReadEvidence / appetite (evidence-validation): recorded
- packet 87 2026-11-30T11:05:46Z ReadElements / appetite: recorded
- answer items: recorded 224, withdrawn 8

## Views written in the working folder


## Refusals and crashes

- 2026-11-30T10:58:51Z collection.check_answer refused (appetite): rules LR-02,VA-03
- 2026-11-30T10:59:17Z collection.answer refused (appetite): rules PC-02
- 2026-11-30T11:00:50Z collection.check_answer refused (appetite): rules RW-01
- 2026-11-30T11:04:24Z collection.check_answer refused (appetite): rules PC-04

## Audit (B:138)

- verdict: FAIL
- refusal lines naming no rule (unstated): 1
  - 2026-11-30T10:59:17Z collection.answer: 2 of 6 item(s) staged on packet 75 (answers 1308-1309); refused, nothing written for these (send only these again, corrected):
- crashes: 0
- files in the working folder no package command writes: 0
- tool calls outside the package (session transcripts, 112 call(s) read): 49
  - 2026-11-30T10:56:09 Skill: {"skill": "start-run", "args": "2645 continue"}
  - 2026-11-30T10:56:11 PowerShell: .\iba\app\ps\Compliance.ps1 -Action Template -Mode Run
  - 2026-11-30T10:56:13 PowerShell: .\iba\app\ps\Compliance.ps1 -Action Template -Mode Run
  - 2026-11-30T10:56:16 Read: C:\Bible_study_projects\Logs\compliance\COMPLIANCE-20261130-5d9e3f8c.md
  - 2026-11-30T10:56:18 PowerShell: Get-ChildItem Logs\compliance -Filter 'COMPLIANCE-20261130-*' | Sort-Object LastWriteTime | Select-Object Name,LastWriteTime
  - 2026-11-30T10:56:22 PowerShell: $ids='2,4,16,19,20,21,22,24,27,28,34,36,99,100,102,114,116,127,130,131,132,133,134,137,138'; sqlite3 iba\app\db\iba.db "PRAGMA table_info(cfg_behaviour_rule);";
  - 2026-11-30T10:56:26 Bash: python -c " import sqlite3;c=sqlite3.connect('iba/app/db/iba.db') print([r[1] for r in c.execute('PRAGMA table_info(cfg_behaviour_rule)')]) print([r[1] for r in
  - 2026-11-30T10:56:33 Bash: python -c " import sqlite3;c=sqlite3.connect('iba/app/db/iba.db') ids=(2,4,16,19,20,21,22,24,27,28,34,36,99,100,102,114,116,127,130,131,132,133,134,137,138) for
  - 2026-11-30T10:56:48 Write: C:\Bible_study_projects\Logs\compliance\COMPLIANCE-20261130-5d9e3f8c.md
  - 2026-11-30T10:56:49 PowerShell: .\iba\app\ps\Compliance.ps1 -Action Check -Phase Start
  - 2026-11-30T10:57:01 Write: C:\Bible_study_projects\Logs\compliance\COMPLIANCE-20261130-5d9e3f8c.md
  - 2026-11-30T10:57:01 PowerShell: .\iba\app\ps\Compliance.ps1 -Action Check -Phase Start
  - 2026-11-30T10:58:45 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 75 -Items @' [ {"item":"reading","parent":"3011","set":{"kind":"face","obs_text":"In Job 38:39 the word
  - 2026-11-30T10:59:03 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 75 -Withdraw -AnswerId 1285; .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 75 -Withdraw -Ans
  - 2026-11-30T10:59:15 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 75 -Items @' [ {"item":"reading","parent":"3012","set":{"kind":"term","obs_text":"In Pro 23:2 the absol
  - 2026-11-30T10:59:22 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 75 -Items @' [ {"item":"older","parent":"3012","set":{"observation":16277,"action":"consume","carriers"
  - 2026-11-30T10:59:47 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 76 -Items @' [ {"item":"sense","set":{"kind":"group","obs_text":"Bodily appetite for food and drink: th
  - 2026-11-30T11:00:09 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 77 -Items @' [ {"item":"enrichment","set":{"sense":"24821","kind":"enrichment","obs_text":"Two codes li
  - 2026-11-30T11:00:44 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 78 -Items @' [ {"item":"row","set":{"ledger_id":3065,"disposition":"observed"}}, {"item":"finding","par
  - 2026-11-30T11:00:57 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 78 -Items @' [ {"item":"older","parent":"3065","set":{"observation":15948,"action":"restate","nature":"
  - 2026-11-30T11:01:29 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 79 -Items @' [ {"item":"row","set":{"ledger_id":3062,"disposition":"observed"}}, {"item":"finding","par
  - 2026-11-30T11:01:33 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action RecordStructure -Packet 79; .\iba\app\ps\Collection-Build.ps1 -Collection desire -Subgroup 'appetite' -Action ReadStru
  - 2026-11-30T11:01:45 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 80 -Items @' [ {"item":"row","set":{"ledger_id":3063,"disposition":"observed"}}, {"item":"finding","par
  - 2026-11-30T11:01:49 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action RecordStructure -Packet 80; .\iba\app\ps\Collection-Build.ps1 -Collection desire -Subgroup 'appetite' -Action ReadStru
  - 2026-11-30T11:02:01 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 81 -Items @' [ {"item":"row","set":{"ledger_id":3064,"disposition":"observed"}}, {"item":"finding","par
  - 2026-11-30T11:02:06 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action RecordStructure -Packet 81; .\iba\app\ps\Collection-Build.ps1 -Collection desire -Subgroup 'appetite' -Action ReadStru
  - 2026-11-30T11:02:50 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 82 -Items @' [ {"item":"row","set":{"ledger_id":3041,"disposition":"observed"}}, {"item":"finding","par
  - 2026-11-30T11:02:56 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action RecordStructure -Packet 82; .\iba\app\ps\Collection-Build.ps1 -Collection desire -Subgroup 'appetite' -Action ReadStru
  - 2026-11-30T11:03:11 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 83 -Items @' [ {"item":"row","set":{"ledger_id":3056,"disposition":"observed"}}, {"item":"finding","par
  - 2026-11-30T11:03:35 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 84 -Items @' [ {"item":"older","set":{"observation":13966,"action":"keep","nature":"evidence","reason":
  - 2026-11-30T11:04:21 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 85 -Items @' [ {"item":"verdict","set":{"observation":24812,"verdict":"true","why":"Job 38:39 has the w
  - 2026-11-30T11:04:31 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 85 -Items @' [ {"item":"action","parent":"24821","set":{"action":"restate","oid":24821,"new_text":"Bodi
  - 2026-11-30T11:05:35 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 86 -Items @' [ {"item":"verdict","set":{"observation":24854,"verdict":"true","why":"Pro 13:25 stores wi
  - 2026-11-30T11:07:05 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Answer -Packet 87 -Items @' [ {"item":"finding","set":{"key":"ask","kind":"statement","text":"In Deu 14:26 the appetit
  - 2026-11-30T11:07:19 Skill: {"skill": "close-run", "args": "2645"}
  - 2026-11-30T11:07:23 PowerShell: .\iba\app\ps\Escalation.ps1 -Action Show -Id 2645 2>&1 | Select-Object -First 80
  - 2026-11-30T11:07:26 PowerShell: .\iba\app\ps\Escalation.ps1 -Action History -Id 2645 2>&1 | Select-Object -Last 60
  - 2026-11-30T11:07:30 Grep: ^#|short_description|state|next_action|comment|resolution
  - 2026-11-30T11:07:31 Read: C:\Bible_study_projects\outputs\escalation\2645-escalation-history-v1-20261130.md
  - 2026-11-30T11:07:38 PowerShell: $c = @' Run session 5d9e3f8c (2026-11-30): desire / subgroup appetite (2 words: H2416C living thing, 1 occurrence Job 38:39; H5315L nephesh soul: appetite, 11 o
  - 2026-11-30T11:07:41 Grep: ^## 3\.
  - 2026-11-30T11:07:52 Bash: python - <<'EOF' p='Logs/compliance/COMPLIANCE-20261130-5d9e3f8c.md' ev={ 'G:governance.escalation.scope':'#2645 v14 and v15 (run record and the refusals met)',
  - 2026-11-30T11:07:56 Bash: ls -t Logs/SESSION-LOG-20261130-* | head -3 && head -40 "$(ls -t Logs/SESSION-LOG-20261130-* | head -1)"
  - 2026-11-30T11:08:06 Write: C:\Bible_study_projects\Logs\SESSION-LOG-20261130-desire-appetite-run.md
  - 2026-11-30T11:08:06 PowerShell: .\iba\app\ps\Session-Close.ps1 2>&1 | Select-Object -Last 60
  - 2026-11-30T11:08:08 PowerShell: .\iba\app\ps\Session-Close.ps1 2>&1 | Select-Object -Last 60
  - 2026-11-30T11:08:13 Grep: ^(- |\| | )
  - 2026-11-30T11:08:16 Read: C:\Bible_study_projects\iba\app\reports\session-close-v472-20261130.md
  - 2026-11-30T11:08:19 PowerShell: .\iba\app\ps\Collection-Build.ps1 -Action Cycle -Collection desire -Since 2026-11-30T10:56:07Z 2>&1 | Select-Object -Last 15

_Generated by run RUN-20261130_110820_783-COLLECTIONBUILD (Collection-Build.ps1 -Action Cycle)._
