# ReadElements -- desire / desire; desired; desires; desiring; desirous -- step 3.1 -- packet 201

**Part 3 of 8** of this unit: its package is 345173 characters, over the limit of 100000 (cfg_setting layer.read_types package_max_chars), so it is served in 8 parts, packets 199, 200, 201, 202, 203, 204, 205, 206. Judge this part on its own and answer on its packet the elements it shows; nothing is carried from another part. Senses alike across parts stay as they are: they are pulled together at the inner-being steps (3.1, 3.2; #2654 v8). A finding of 3.1 or 3.2 may rest on what another part shows. CheckAnswer and the Record take any one of the packets and check and record the whole unit, once every part is answered.

(continued, part 2)

- finding: one element finding: key, kind, text, basis, parts.<part>=value, rests_on (observation ids), role, roles.<occurrence>=role. route: on a party or link finding only, A, B or C (RG-06; meaning B:72). Fields: key (str), kind (str), text (text), basis (str), parts (map), rests_on (ints), role (str), roles (map), route (str).
  Collection-Build.ps1 -Action Answer -Packet 201 -Item finding -Set 'key=...','kind=...','text=...'
- read_back: a verse read back for a finding, where an occurrence lies outside the observations it rests on. Fields: verse (str), why (text).
  Collection-Build.ps1 -Action Answer -Packet 201 -Item read_back -Parent <key> -Set 'verse=...','why=...'
- not_used: a stage 3 observation no element rests on, with why. Fields: observation (int), reason (text).
  Collection-Build.ps1 -Action Answer -Packet 201 -Item not_used -Set 'observation=...','reason=...'
- older: the answer to one older observation of the form (keep, restate, merge, consume, delete_neither, carry, defer), with the fields its action takes. Fields: observation (int), action (str), nature (str), reason (text), new_text (text), checked (text), into (int), carriers (strs), mapping (text), to (str), collection (str), finding (text), uncarried (map).
  Collection-Build.ps1 -Action Answer -Packet 201 -Item older -Set 'observation=...','action=...','nature=...'
- existing: an earlier reading: accept, modify (set.<field>=value), delete, merge (into) or leave, with its reason. Fields: observation (int), action (str), reason (text), into (int), set (map).
  Collection-Build.ps1 -Action Answer -Packet 201 -Item existing -Set 'observation=...','action=...','reason=...'

Every item in one call (#2637 L4), each checked as its own Answer, in order; the staged ones stay, the refused ones are listed by place: Collection-Build.ps1 -Action Answer -Packet 201 -Items '[{"item":"<item>","parent":"<where it sits under one>","set":{"<field>":"<value>"}}, ...]' (one JSON array in single quotes; an apostrophe in a value is doubled)

What is staged and what is still unanswered: Collection-Build.ps1 -Action AnswerList -Packet 201
Every check of the whole answer, nothing written: Collection-Build.ps1 -Action CheckAnswer -Packet 201
Then: Collection-Build.ps1 -Action RecordElements -Packet 201

The answer form the items fill (for reference; it is assembled from the items):

```json
{
 "command": "ReadElements",
 "collection": "desire",
 "subgroup": "desire; desired; desires; desiring; desirous",
 "ledger_id": 3804,
 "findings": [
  {
   "key": "f1",
   "kind": "",
   "text": "",
   "basis": "read | stated",
   "parts": {
    "item": "role | polarity | object | enactment | party | circumstance | operation | chain | flag",
    "grounds": ""
   },
   "rests_on": [
    "<ids of the observations it rests on>"
   ],
   "role": "<the node role of the words they cover>",
   "roles": {},
   "route": "A | B | C",
   "read_back": []
  }
 ],
 "not_used": {},
 "older": [],
 "existing": []
}
```
