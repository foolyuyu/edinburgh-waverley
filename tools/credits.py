"""List the source assets and check their upstream digests."""
from pathlib import Path
from hashlib import md5
import json
root=Path(__file__).resolve().parents[1]
f=json.loads((root/'assets/library.json').read_text())
for name,e in f.items():
    p=root/'assets/tiles'/name
    if p.exists():
        if md5(p.read_bytes()).hexdigest()!=e['md5']:raise ValueError('Content differs from Poly Haven for '+name)
print('Verified textures')
