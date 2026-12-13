"""Reduce the CC0 hm08 to vertex tables for a head and a left hand. Nothing else is imported."""
from pathlib import Path
from hashlib import sha256
import numpy as np,sys
path=Path(sys.argv[1])
if sha256(path.read_bytes()).hexdigest()!='8e761e6624b8f54536409135d1636da63b32486a90d4897f84e121d144f6fb4c':
    raise ValueError('hm08 differs from the reference asset')
V=[];F=[];group=''
for l in path.read_text().splitlines():
    p=l.split()
    if not p:continue
    if p[0]=='v':V.append([float(n) for n in p[1:]])
    if p[0]=='g':group=p[1]
    if p[0]=='f' and group=='body':F.append([int(k.split('/')[0])-1 for k in p[1:]])
V=np.asarray(V);F=np.asarray(F)
C=V[F].mean(1);x,y,z=C.T
out={}
def store(k,mask,v):
    faces=F[mask]
    indices,local=np.unique(faces.ravel(),return_inverse=True)
    out[k+'_f']=local.reshape(-1,4).astype(np.int32)
    out[k+'_v']=v[indices].astype(np.float32)
    print(k,len(faces),len(indices))
store('head',(y>5.821)&(abs(x)<1.0),(V[:,[2,0,1]]-[.46,0,7.29])*[.098,.098,.098])
wrist=V-[4.312,2.452,1.757]
def norm(a):return a/np.linalg.norm(a)
ext=norm(np.array([.45,-1.14,1.254]))
knuckles=norm(np.array([.249,-.201,-.522]))
palm=norm(np.cross(ext,knuckles))
knuckles=np.cross(palm,ext)
# Long direction runs down -Z, thumb towards +X. The hand is mirrored for the right sleeve.
hand=.097*(wrist@np.stack([-knuckles,palm,-ext],axis=1))
store('hand',(x>3.43)&(hand[F].mean(axis=1)[:,2]<.031)&(y<3.),hand)
root=Path(__file__).resolve().parents[1]
np.savez_compressed(root/'assets/people/hm08-details.npz',**out)
