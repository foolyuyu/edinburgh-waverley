"""Check and collect the two walks' 16 bit plates without re-encoding."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZIP_STORED
from PIL import Image
import argparse
from plates import VIEWS,verify

NOTICE='''EDINBURGH    /    AFTER RAIN

The photographs in this folder are Cycles renders from a model of the Old Town.
The number before each title is a camera frame in Waverley.blend. The eastern
views were made before the extension to the West Bow and Castlehill. See the
field guide and the in-file text 02 Survey for the full reconstruction notes.

Map data © OpenStreetMap contributors, ODbL 1.0
https://www.openstreetmap.org/copyright
Contains public sector information licensed under the Open Government Licence v3.0.
Contains OS data © Crown copyright and database right 2016.
Scottish Government LiDAR Phase 5. Poly Haven and MakeHuman assets under CC0.
'''

def gallery(plates,folder,west):
    group='West' if west else 'East'
    archive=folder/('Plates-'+group+'.zip')
    temp=archive.with_suffix('.part')
    files=[]
    for frame,title,ev,focus in VIEWS:
        if (frame>20000)!=west:continue
        f=plates/f'{frame:02d}-{title}.png'
        verify(f,3600,2194)
        with Image.open(f) as im:im.verify()
        files.append(f)
    assert len(files)==(26 if west else 22)
    hashes={p.name:sha256(p.read_bytes()).hexdigest()for p in files}
    with ZipFile(temp,'w',compression=ZIP_STORED) as z:
        for f in files:z.write(f,f.name)
        z.writestr('README.txt',NOTICE)
        z.writestr('SHA256SUMS.txt',''.join(f'{digest}  {name}\n' for name,digest in hashes.items()))
    with ZipFile(temp) as z:
        for name,digest in hashes.items():assert sha256(z.read(name)).hexdigest()==digest
    assert temp.stat().st_size<2_000_000_000
    temp.replace(archive)
    print(archive.name,len(files),archive.stat().st_size,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('plates',type=Path)
    p.add_argument('dest',type=Path)
    p.add_argument('group',choices=['East','West','Both'],nargs='?',default='Both')
    a=p.parse_args();a.dest.mkdir(exist_ok=True,parents=True)
    if a.group!='West':gallery(a.plates,a.dest,False)
    if a.group!='East':gallery(a.plates,a.dest,True)
