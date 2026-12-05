#!/usr/bin/env python3
"""Check coverage and exact CSV projection; not evidence of live owner integration."""
import csv, json, hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[1]
m=json.loads((R/'contracts/owner-matrix.json').read_text()); rows=m['rows']
assert m['preserve_original_microslices']==12
required='ha-state ha-event normalize device-registry virtual-control result sah monitor diagnose benchmark network pineal cluster stack camera detect track schedule trigger automata approval table cck historia aot makeway oh-negative act-v5 voice homekit sensor recover container gitthat gittalk getthat five-star'.split()
assert {r['id'] for r in rows}=={'home-assistant.'+k for k in required} and len(rows)==len(required)
for r in rows:
    assert all(r[x] for x in ['input','output','settings','refusal','recovery','acceptance','owner','microslice'])
    assert r['primary_target']=='Oh Negative' and r['supported_target']=='ACT V5' and r['particular_frequency_coordinates'] is None
    assert r['owner_ingestion_verified'] is False and r['live_verified'] is False and r['five_star_delivery']=='HOLD'
    assert r['source_state'] in ('fixture-tested','partial','held')
    if r['runtime']!='held':
        for part in r['runtime'].split(';'):
            assert (R/part.split(':')[0]).is_file(), part
with (R/'contracts/owner-matrix.csv').open(newline='') as f:
    actual=list(csv.DictReader(f))
assert actual==[{k: '' if v is None else str(v) for k,v in r.items()} for r in rows]
b=(R/'contracts/sah-observation.schema.json').read_bytes();assert hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()=='dcf88811393bf344286555b17b66f7a87e9392d4'
print(f'PASS: {len(rows)} owner obligations, individual contracts, exact CSV and pinned SAH schema. No owner receiving claim.')
