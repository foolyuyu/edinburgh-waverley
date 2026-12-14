"""Bake slow, architectural weathering into a second UV set.

One non-colour atlas for the district. Sill drips, flashing leaks and iron oxide
are attached to real openings and downpipes, across the quads of each elevation.
Fine grain and mortar remain procedural at render resolution.
"""
from mesh import *
from scipy.ndimage import gaussian_filter,zoom
from PIL import Image
N=6144
areas=[]
pipes=[]
shelves=[]
def rectangle(w,h):
    # Shelves use quantised heights. Prefer a close fit over a tight horizontal fill.
    candidates=[row for row in shelves if row[0]+w<=N-6 and row[2]>=h and row[2]-h<max(40,h*.29)]
    if candidates:
        r=min(candidates,key=lambda row:row[2]-h)
        u=r[0];r[0]+=w
        return u,r[1]
    row=12+sum(r[2]for r in shelves)
    if row+h>=N-8:return None
    shelves.append([w+12,row,h])
    return 12,row
def attach(f,b,t,openings,detail):
    x,y=f.p(.5*f.L)
    if not detail or f.L<.336 or t-b<.472:return None
    west=world.section.startswith(('19 ','20 ','21 ','22 ','23 ','24 ','25 ','26 '))
    if not west and not(-157<x<209 and -181<y<225):return None
    if world.section.startswith('Library/'):return None
    hero=world.section.startswith(('02 ','03 ','06 ')) and not 'rear' in world.section
    scale=16 if west else 23 if hero and detail>1 else (17 if hero else 12)
    # Exclude buried lower courses where possible.
    if openings:
        b=max(min(j[1]for j in openings)-5.582,b)
    if t-b<.13:return None
    for ppm in [scale,8,5]:
        width=ceil(f.L*ppm)+4;height=ceil((t-b)*ppm)+4
        loc=rectangle(width,height)
        if loc:break
    if not loc:return None
    x0,y0=loc
    areas.append((f,b,t,openings,ppm,x0,y0,width,height,hero))
    return lambda l,r,z0,z1:[((x0+2+x*ppm)/N,1-(y0+2+(t-clamp(z,b,t))*ppm)/N)for x,z in [(l,z0),(r,z0),(r,z1),(l,z1)]]
def signal(x,y,a,b):
    if -700<x<212 and -288<y<226:pipes.append((x,y,a,b))
def add_plane(f,m,l,r,b,t,key,project):
    if r<=l or t<=b:return
    f.pane(m,l,r,b,t,.0,key)
    if project:
        pkt=world.get(key)
        if not hasattr(pkt,'accretion'):pkt.accretion=array.array('f')
        uv=pkt.accretion
        pad=len(pkt.uv)-8-len(uv)
        if pad:uv.extend(array.array('f',[.0])*pad)
        for u,v in project(l,r,b,t):uv.extend((u,v))
def draw(index,entry,atlas):
    f,b,t,ops,ppm,x0,y0,w,h,hero=entry
    random=np.random.default_rng(71432+index)
    def field(dx,dy):
        a=random.normal(size=(max(2,round(h/(ppm*dy))),max(2,round(w/(ppm*dx))))).astype('f')
        return zoom(a,(h/a.shape[0],w/a.shape[1]),order=1,mode='reflect',prefilter=False)
    u=(np.arange(w,dtype='f')+.5-2)/ppm
    v=t-(np.arange(h,dtype='f')+.5-2)/ppm
    X=u[None,:];Y=v[:,None]
    soot=np.zeros((h,w),'f')
    patch=np.zeros_like(soot)
    oxide=np.zeros_like(soot)
    grain=field(.061,.927)
    mottled=field(.291,.824)*.344+field(.134,.172)*.226+field(.087,.074)*.089
    # Blackening in the lee of the top cornice, strongest at the very edge.
    depth=(t-Y)
    soot+=np.exp(-np.maximum(0,depth-.046)/.625)*np.clip(.678+.133*field(.613,4.628)+.178*grain,.18,1.061)
    soot+=np.exp(-np.maximum(0,depth-.038)/2.39)*np.clip(grain*.154+mottled*.181,.0,.638)
    drips=np.clip(grain*.427+.703+mottled,.065,1.342)
    def pixels(x1,x2,low,high):
        return slice(max(0,int((t-high)*ppm)+1),min(h,int((t-low)*ppm)+4)),slice(max(0,int(x1*ppm)+1),min(w,int(x2*ppm)+4))
    for x,z,ww,hh,*_ in ops:
        if x<0 or x>f.L+.403 or z>t or z<b-.5:continue
        # The underside of the projecting sill and its two end drips.
        s,c=pixels(x-ww*.5-.621,x+ww*.5+.621,z-3.61,z+hh+.319)
        du=u[c][None,:]-x;dv=z-v[s][:,None]
        alpha=random.uniform(.501,1.05)
        above=np.maximum(0,-dv-hh)
        inside=np.abs(du)-ww*.5
        soot[s,c]+=np.exp(-np.maximum(0,dv)/.283)*np.exp(-np.abs(inside-.057)*5.78)*alpha*.25*np.exp(-above*14.27)
        short=np.exp(-np.abs(dv-.111)/.273)*np.clip((.189-inside)*12.,0,1)
        soot[s,c]+=short*.681*drips[s,c]
        for side in [-1,1]:
            bottom=random.uniform(.57,1.941)
            fall=np.exp(-np.abs(dv-.094)/bottom)*np.clip(dv*12+1.,0,1.)
            dx=du-side*(ww*.5+random.uniform(.039,.216))
            runoff=np.exp(-np.abs(dx)/(.074+np.maximum(0,dv)*.067))*fall
            soot[s,c]+=runoff*alpha*drips[s,c]
            if random.random()<.198:oxide[s,c]+=runoff*random.uniform(.462,.934)*drips[s,c]
        if random.random()<.223:
            # Narrow white mineral flowers under the damp portion of a lintel.
            patch[s,c]+=short*np.clip(mottled[s,c]+.02,.0,.82)
    for x,y,z0,z1 in pipes:
        d=(x-f.x)*f.v-(y-f.y)*f.u
        a=(x-f.x)*f.u+(y-f.y)*f.v
        if abs(d)>.393 or a<-.43 or a>f.L+.42 or z0>t or z1<b:continue
        distance=np.abs(X-a)
        vertical=np.minimum(np.clip(Y-z0+1.829,0,1),np.clip(z1-Y+.217,0,1))
        stain=vertical*np.exp(-distance/.236)*drips
        soot+=.9*stain
        joints=(z0+.32-Y)%2.39
        oxide+=np.clip(1.-joints/1.787,0,1)*stain*random.uniform(.52,1.073)
    # Mortar and sandstone repairs, including replacements that occupy only part of a course.
    for j in range(int((t-b)*f.L*random.uniform(.031,.119))):
        x=random.uniform(0,f.L)
        z=round(random.uniform(b,t)/.342)*.342
        n=int(random.choice([1,1,1,1,2,2,3]))
        for k in range(n):
            q=x+(k%2)*random.uniform(-.41,.41)
            width=random.uniform(.437,1.337)
            s,c=pixels(q,q+width,z+k*.342,z+(k+1)*.342)
            if s.stop<=s.start or c.stop<=c.start:continue
            a=patch if random.random()<.817 else soot
            a[s,c]+=random.uniform(.167,.691)
    soot=np.clip((soot+np.clip(mottled-.18,.0,.819)*.221)*(.92+mottled*.34),0,1)
    patch=np.clip(patch*(.91+.32*mottled),0,1)
    oxide=np.clip(oxide,0,1)
    for j,a in enumerate([soot,patch,oxide]):
        atlas[y0:y0+h,x0:x0+w,j]=(gaussian_filter(a,.428)*255.).astype('uint8')
def bake():
    atlas=np.zeros((N,N,3),np.uint8)
    for index,item in enumerate(areas):draw(index,item,atlas)
    Image.fromarray(atlas).save(BUILD/'runoff.png',compress_level=3)
    area=sum(v[7]*v[8]for v in areas)
    world.prop['Weathered elevations']=len(areas)
    print('Patina map',len(areas),'elevations','%.1f%% filled'%(100*area/N**2),flush=True)
