"""Geometry toolkit. All dimensions are SI. Facade normals face the right of each directed edge."""
from math import sin,cos,atan2,hypot,sqrt,pi,ceil,tau,radians,floor,exp,log
from pathlib import Path
from collections import defaultdict
import array,random,time,json,os,zipfile
from functools import lru_cache
import numpy as np
import shapely as sh
from shapely.geometry import Polygon,Point,LineString,box as extent
from shapely.ops import triangulate,unary_union
from shapely.geometry.polygon import orient
import mapbox_earcut

ROOT=Path(__file__).resolve().parents[1]
BUILD=Path(os.environ.get('WV_BUILD', ROOT/'build')).resolve()
BUILD.mkdir(exist_ok=True,parents=True)
rng=random.Random(1856)
SEED=1856
def clamp(x,a=0.,b=1.):return min(b,max(a,x))
def lerp(a,b,t):return a+(b-a)*t
def along(a,b,t):return tuple(lerp(a[i],b[i],t) for i in range(len(a)))
def dist(a,b):return hypot(b[0]-a[0],b[1]-a[1])
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def unit(a):
    l=hypot(*a) or 1.
    return tuple(x/l for x in a)
def cross(a,b):return a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]
def turn(p,q):return atan2(q[1]-p[1],q[0]-p[0])
def yzprofile(pts,m):return [(a,b*m) for a,b in pts]
def pairs(seq):return zip(seq,seq[1:])
def cycle(seq):return zip(seq,seq[1:]+seq[:1])
def xyz(p,z):return p[0],p[1],z
def segments(p):
    if p.is_empty:return
    if p.geom_type=='Polygon':
        if p.area>.000004:yield p
    elif hasattr(p,'geoms'):
        for j in p.geoms:yield from segments(j)

@lru_cache(None)
def circle(n,offset=0.):
    return [(cos(i*tau/n+offset),sin(i*tau/n+offset)) for i in range(n)]

class Packet:
    def __init__(self,name):
        self.name=name
        self.verts=array.array('f')
        self.tri=array.array('I')
        self.sides=array.array('I')
        self.uv=array.array('f')
        self.mat=array.array('H')
        self.smooth=array.array('B')
        self.mats={}
        self.indices={}
    def vid(self,p):
        idx=self.indices.get(p)
        if idx is None:
            idx=len(self.verts)//3
            self.indices[p]=idx
            self.verts.extend(p)
        return idx
    def face(self,m,pts,uv=None,smooth=False):
        if m is None:return
        if not isinstance(pts,(tuple,list)):pts=list(pts)
        if len(pts)<3:return
        idx=[self.vid(p) for p in pts]
        if len(set(idx))!=len(idx):
            good=[i for i,v in enumerate(idx) if v not in idx[:i]]
            if len(good)<3:return
            pts=[pts[i] for i in good];idx=[idx[i] for i in good]
            if uv is not None:uv=[uv[i] for i in good]
        self.sides.append(len(self.tri))
        self.tri.extend(idx)
        self.mat.append(self.mats.setdefault(m,len(self.mats)))
        self.smooth.append(smooth)
        if uv is not None:
            for u,v in uv:self.uv.extend((u,v))
            return
        a,b,c=pts[0],pts[1],pts[-1]
        u,v,w=b[0]-a[0],b[1]-a[1],b[2]-a[2]
        r,s,t=c[0]-a[0],c[1]-a[1],c[2]-a[2]
        nx,ny,nz=v*t-w*s,w*r-u*t,u*s-v*r
        h=hypot(nx,ny)
        if h<abs(nz)*.3 or h<.00000001:
            for x,y,z in pts:self.uv.extend((x,y))
        else:
            tx,ty=-ny/h,nx/h
            for x,y,z in pts:self.uv.extend((tx*x+ty*y,z))
    def write(self):
        if not self.sides:return
        i=len(world.index)
        name=self.name
        if any(a['name']==name for a in world.index):raise ValueError('Duplicate object '+name)
        world.index.append(dict(name=name,mats=list(self.mats),faces=len(self.sides),verts=len(self.verts)//3))
        for k in ('verts','tri','sides','uv','mat','smooth'):
            world.z.writestr(str(i)+'/'+k,getattr(self,k).tobytes())
        if hasattr(self,'accretion'):
            n=len(self.uv)-len(self.accretion)
            self.accretion.extend(array.array('f',[0])*n)
            world.index[i]['runoff']=True
            world.z.writestr(str(i)+'/runoff',self.accretion.tobytes())
        world.total+=len(self.sides)

class Scene:
    def __init__(self):
        self.index=[];self.active={};self.total=0;self.text=[];self.lights=[];self.dupes=[];self.cams=[];self.prop={}
        self.section='';self.default='Body';self.t=time.time()
    def start(self):
        self.z=zipfile.ZipFile(BUILD/'city.wv','w',compression=zipfile.ZIP_STORED,allowZip64=True)
    def flush(self):
        for v in self.active.values():v.write()
        self.active.clear()
    def group(self,name):
        self.flush()
        self.section=name;self.default='Masonry'
    def layer(self,name):
        self.default=name
    def get(self,key=None):
        k=key or self.default
        if k not in self.active:self.active[k]=Packet(self.section+'/'+k)
        return self.active[k]
    def status(self):
        self.flush()
        print('%6.1fs  %5d objects  %9d polygons   %s'%(time.time()-self.t,len(self.index),self.total,self.section),flush=True)
    def done(self):
        self.status()
        self.z.writestr('index.json',json.dumps(dict(mesh=self.index,text=self.text,lights=self.lights,dupes=self.dupes,cams=self.cams,properties=self.prop),ensure_ascii=False))
        self.z.close()
world=Scene()
group,layer=world.group,world.layer
def face(m,ps,uv=None,smooth=False,key=None):
    world.get(key).face(m,ps,uv,smooth)
def ribbon(m,p,q,loop=False,smooth=False,key=None):
    f=world.get(key).face
    for i in range(len(p) if loop else len(p)-1):
        j=(i+1)%len(p)
        f(m,(p[i],p[j],q[j],q[i]),smooth=smooth)
def tube(m,a,b,r,n=8,r2=None,cap=True,key=None,smooth=False):
    if r2==None:r2=r
    dx,dy,dz=b[0]-a[0],b[1]-a[1],b[2]-a[2]
    if abs(dx)+abs(dy)<1.e-6:
        if abs(dz)<1.e-5:return
        return spindle(m,a[0],a[1],[(a[2],r),(b[2],r2)] if dz>0 else [(b[2],r2),(a[2],r)],n,cap,key,smooth)
    w=unit((dx,dy,dz));u=unit((-w[1],w[0],0));v=cross(w,u)
    p=[];q=[]
    for x,y in circle(n):
        h=x*u[0]+y*v[0],x*u[1]+y*v[1],y*v[2]
        p.append((a[0]+r*h[0],a[1]+r*h[1],a[2]+r*h[2]))
        q.append((b[0]+r2*h[0],b[1]+r2*h[1],b[2]+r2*h[2]))
    if cap:
        face(m,p[::-1],key=key);face(m,q,key=key)
    ribbon(m,p,q,True,smooth,key)
def pipe(m,p,r,n=7,key=None,smooth=True):
    for a,b in pairs(p):tube(m,a,b,r,n,cap=True,key=key,smooth=smooth)
def spindle(m,x,y,profile,n=12,cap=True,key=None,smooth=False,offset=0):
    old=None
    for i,(z,r) in enumerate(profile):
        p=[(x+r*dx,y+r*dy,z)for dx,dy in circle(n,offset)]
        if old:ribbon(m if isinstance(m,str) else m[i-1],old,p,True,smooth,key)
        elif cap:face(m if isinstance(m,str) else m[0],p[::-1],key=key)
        old=p
    if cap:face(m if isinstance(m,str) else m[-1],p,key=key)
def ball(m,p,r,n=10,key=None):
    rx,ry,rz=(r,r,r)if isinstance(r,(int,float)) else r
    old=None
    for j in range(1+n//2):
        a=(2*j/(n//2)-1)*pi/2
        ring=[(p[0]+rx*u*cos(a),p[1]+ry*v*cos(a),p[2]+rz*sin(a)) for u,v in circle(n)]
        if old:ribbon(m,old,ring,True,True,key)
        old=ring
def obox(m,c,u,v,w,key=None):
    x,y,z=c;a,b,d=u;e,f,g=v;h,i,j=w
    v0=(x-a-e-h,y-b-f-i,z-d-g-j);v1=(x+a-e-h,y+b-f-i,z+d-g-j)
    v2=(x+a+e-h,y+b+f-i,z+d+g-j);v3=(x-a+e-h,y-b+f-i,z-d+g-j)
    v4=(x-a-e+h,y-b-f+i,z-d-g+j);v5=(x+a-e+h,y+b-f+i,z+d-g+j)
    v6=(x+a+e+h,y+b+f+i,z+d+g+j);v7=(x-a+e+h,y-b+f+i,z-d+g+j)
    emit=world.get(key).face
    emit(m,(v3,v2,v1,v0));emit(m,(v4,v5,v6,v7))
    emit(m,(v0,v1,v5,v4));emit(m,(v1,v2,v6,v5))
    emit(m,(v2,v3,v7,v6));emit(m,(v3,v0,v4,v7))
def box(m,x,y,z,sx,sy,sz,a=0.,key=None):
    u,v=cos(a)*.5,sin(a)*.5
    obox(m,(x,y,z),(sx*u,sx*v,0),(-sy*v,sy*u,0),(0,0,sz*.5),key)
def beam(m,a,b,w,h=None,key=None):
    if h is None:h=w
    le=hypot(b[0]-a[0],b[1]-a[1])
    if le<.00001:
        box(m,a[0],a[1],(a[2]+b[2])*.5,w,h,abs(b[2]-a[2]),key=key);return
    t=unit(sub(b,a));v=(-t[1],t[0],0.);v=unit(v);up=cross(t,v)
    obox(m,along(a,b,.5),tuple((x-y)*.5 for x,y in zip(b,a)),tuple(x*w*.5 for x in v),tuple(x*h*.5 for x in up),key)
def regular(x,y,r,n,offset=0):return [(x+dx*r,y+dy*r) for dx,dy in circle(n,offset)]
def slab(m,ps,lo,hi,key=None,cap=True):
    if len(ps)<3:return
    ps=list(ps)
    if ps[0]==ps[-1]:ps.pop()
    if sum(x*v-u*y for (x,y),(u,v) in cycle(ps))<0:ps.reverse()
    p=[(x,y,lo)for x,y in ps];q=[(x,y,hi)for x,y in ps]
    ribbon(m,p,q,True,key=key)
    if cap:face(m,q,key=key);face(m,p[::-1],key=key)
def triangulated(m,poly,z,key=None,uvfn=None):
    for p in segments(poly):
        rings=[p.exterior]+list(p.interiors)
        edges=np.cumsum([len(r.coords)-1 for r in rings]).astype('uint32')
        arr=np.vstack([np.asarray(r.coords)[:-1,:2] for r in rings])
        tris=mapbox_earcut.triangulate_float64(arr,edges)
        pts=[(float(x),float(y),z(x,y)if callable(z) else z) for x,y in arr]
        uvs=[uvfn(x,y) for x,y in arr] if uvfn else None
        for ii,jj,kk in tris.reshape(-1,3):
            face(m,(pts[ii],pts[jj],pts[kk]),(uvs[ii],uvs[jj],uvs[kk]) if uvs else None,key=key)
def label(body,pos,a,height,mat='Gilt',font='Roman',maxlen=0,extrude=.003,align='CENTER',key='Lettering'):
    world.text.append([world.section+'/'+key,body,pos,a,height,mat,font,maxlen,extrude,align])
def light(name,p,color,energy,radius=.1,kind='POINT',target=None,dim2=None):
    world.lights.append([world.section,name,p,color,energy,radius,kind,target,dim2])
def copygroup(source,loc,ang=0.,scale=(1,1,1),name=None):
    world.dupes.append([world.section,source,loc,ang,scale,name or source.split('/')[-1]])
class Frame:
    """X = to viewer's right. D = towards viewer. Z = global up."""
    def __init__(self,A,B):
        self.x,self.y=A[:2];self.L=dist(A,B)
        self.u=(B[0]-A[0])/self.L;self.v=(B[1]-A[1])/self.L
        self.a=atan2(self.v,self.u)
    def p(self,x,d=0.,z=None):
        u=self.x+self.u*x+self.v*d;v=self.y+self.v*x-self.u*d
        if z is None:return u,v
        return u,v,z
    def offset(self,start=0,end=None,d=0):
        return Frame(self.p(start,d),self.p(end if end is not None else self.L,d))
    def b(self,m,x,d,z,w,depth,h,k=None):
        if w<.00005 or depth<.00005 or h<.00005:return
        u,v=self.u*.5,self.v*.5
        obox(m,self.p(x,d,z),(w*u,w*v,0),(-depth*v,depth*u,0),(0,0,h*.5),k)
    def pane(self,m,l,r,b,t,d=0,k=None,uv=None):
        if r<=l or t<=b:return
        face(m,[self.p(l,d,b),self.p(r,d,b),self.p(r,d,t),self.p(l,d,t)],uv,key=k)
    def panel(self,m,profile,d0,d1,k=None):
        p=[self.p(x,d0,z) for x,z in profile];q=[self.p(x,d1,z) for x,z in profile]
        if sum(x*v-y*u for (x,y),(u,v) in cycle(profile))<0:p.reverse();q.reverse()
        ribbon(m,p,q,True,key=k)
        face(m,q,key=k);face(m,p[::-1],key=k)
    def line(self,m,x1,z1,x2,z2,d,w,h=None,k=None):
        beam(m,self.p(x1,d,z1),self.p(x2,d,z2),w,h,k)
    def cyl(self,m,x,d,z0,z1,r,n=8,k=None):
        p=self.p(x,d)
        spindle(m,*p,[(z0,r),(z1,r)],n,key=k)
    def txt(self,body,x,z,d,h,m='Gilt',font='Roman',limit=0,extrude=.002,k='Lettering'):
        label(body,self.p(x,d,z),self.a,h,m,font,limit,extrude,key=k)
    def mould(self,m,l,r,z,prof,k=None):
        # Trace a profile in the depth / height plane, from bottom to top.
        p=[self.p(l,d,z+h) for d,h in prof];q=[self.p(r,d,z+h) for d,h in prof]
        ribbon(m,q,p,True,key=k)
        face(m,p,key=k);face(m,q[::-1],key=k)
    def ring(self,m,x,z,d,w,h,border,depth,k=None):
        self.b(m,x,d,z+h/2-border/2,w,depth,border,k)
        self.b(m,x,d,z-h/2+border/2,w,depth,border,k)
        for a in [-1,1]:self.b(m,x+a*(w-border)*.5,d,z,border,depth,h-2*border,k)
def frame_at(x,y,angle,w):return Frame((x-w*.5*cos(angle),y-w*.5*sin(angle)),(x+w*.5*cos(angle),y+w*.5*sin(angle)))
