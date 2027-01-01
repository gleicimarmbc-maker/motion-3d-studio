"""Validate a local Motion 3D Studio asset catalog, without downloading anything."""
import json, hashlib, sys, pathlib
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'assets')
catalog=json.loads((root/'catalogo.json').read_text())
seen=set();fail=[]
for a in catalog:
    if a['id'] in seen:fail.append(a['id']+': duplicate')
    seen.add(a['id'])
    if a['license']!='CC0-1.0' or not a.get('source'):fail.append(a['id']+': licensing')
    records=a.get('files') or [a]
    for f in records:
        p=root/f['file']
        if not p.is_file() or p.stat().st_size!=f['bytes'] or hashlib.sha256(p.read_bytes()).hexdigest()!=f['sha256']:
            fail.append(f['file']+': missing/invalid')
print(f'Assets catalogados: {len(catalog)}; falhas: {len(fail)}')
for f in fail:print(f)
sys.exit(bool(fail))
