"""Check figures in a compiled scene against the street and other figures.

Run in Blender background mode with --python-exit-code 1. Tests for central
ground contact and uses conservative envelopes for coats, luggage and canopies.
"""
from pathlib import Path
import os,json,bpy
from math import cos,sin,tau,hypot

root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
p=next(c for c in s.collection.children if c.name.startswith('18 '))
initial=p.hide_viewport
p.hide_viewport=True
bpy.context.view_layer.update()
deps=bpy.context.evaluated_depsgraph_get()
manifest=Path(os.environ.get('WV_BUILD',root/'build'))/'cast.json'
cast=json.loads(manifest.read_text())
assert len(cast)==s['Travellers']==len(p.all_objects)
def probe(p,vec=(0,0,-1),d=2.1):
    hit,co,normal,j,ob,ma=s.ray_cast(deps,p,vec,distance=d)
    if not hit:return None,None
    return co,ob.get('district_path','').split('/')[-1]+'/'+ob.get('part',ob.name)
rain=(5,8,14,15,19)
def check(k,i,x,y,z,a,h,loc):
    found=[]
    def local(u=0,v=0,w=0):
        return x+h*(u*cos(a)-v*sin(a)),y+h*(u*sin(a)+v*cos(a)),z+h*w
    co,n=probe(local(w=.47))
    if not co or abs(co.z-z)>.035:
        found.append(('height',round(co.z-z,3) if co else 'air',n))
    tests=[(0,0,.49,.197),(0,0,.98,.227),(.055,0,1.31,.236),(.09,0,1.58,.127)]
    if i in rain:tests+=[(.153,.047,1.844,.668)]
    if i in (4,17):tests+=[(-.597,-.352,.346,.202)]
    for u,v,w,r in tests:
        for q in range(10):
            co,n=probe(local(u,v,w),(cos(tau*q/10.),sin(tau*q/10.),0),r*h)
            if co:
                found.append(('touch',w,n))
                break
        co,n=probe(local(u,v,w+.122),d=.252)
        if co:found.append(('inside',w,n))
    for m,(j,b,c,*rest) in enumerate(cast[:k]):
        dis=hypot(b-x,c-y)
        if dis<(1.41 if i in rain and j in rain else .67):found.append(('close',m,round(dis,2)))
    if found:print(k,'id',i,round(x,3),round(y,3),found,flush=True)
    return int(bool(found))
problems=sum(check(k,*entry)for k,entry in enumerate(cast))
print('Tested',len(cast),'figures. Possible conflicts',problems)
p.hide_viewport=initial
bpy.context.view_layer.update()
assert problems==0
