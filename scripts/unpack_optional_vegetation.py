"""Reassemble optional, heavy foliage data downloaded with the repository."""
from pathlib import Path
import json, hashlib, zipfile, tempfile, shutil
root=Path(__file__).resolve().parents[1]/'assets'
for a in json.loads((root/'optional_heavy.json').read_text()):
    name=a['id'];parts=sorted((root/'optional_vegetacao').glob(name+'.zip.part*'))
    if not parts:raise FileNotFoundError(name)
    with tempfile.TemporaryDirectory() as td:
        z=Path(td)/'asset.zip'
        with z.open('wb') as out:
            for p in parts:
                with p.open('rb') as f:shutil.copyfileobj(f,out)
        with zipfile.ZipFile(z) as arc:
            assert arc.testzip() is None
            for member in arc.namelist():
                dest=(root/'vegetacao'/member).resolve()
                assert dest.is_relative_to((root/'vegetacao'/name).resolve())
            arc.extractall(root/'vegetacao')
    for f in a['files']:
        p=root/f['file'];assert p.stat().st_size==f['bytes'] and hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256']
    print('OK',name)
