"""Street alignments, horizontal sections and elevation controls."""
from mesh import *
from scipy.interpolate import PchipInterpolator,CubicSpline
from scipy.spatial import cKDTree
from scipy.ndimage import map_coordinates
from bisect import bisect_left
from functools import lru_cache
plan=json.loads((ROOT/'survey/plan.json').read_text())
ways={int(k):v for k,v in plan['ways'].items()}
ways.update({int(k):v for k,v in json.loads((ROOT/'survey/context.json').read_text())['ways'].items()})
steps=[]
points=plan['points'].values()
height=np.load(ROOT/'survey/height.npz')
dsm=height['surface'];dem=height['ground']
def level(x,y,ground=True):
    n=1 if ground else 2;a=dem if ground else dsm
    v=a[int(clamp(round((270+y)*n),0,540*n)),int(clamp(round((270+x)*n),0,540*n))]
    return (0 if not np.isfinite(v) else float(v))
def footprint(i,tol=.03):
    ps=ways[i][0];p=Polygon(ps)
    if not p.is_valid:p=p.buffer(0)
    return orient(p.simplify(tol),sign=1)
def polyps(p):return [tuple(q) for q in list(p.exterior.coords)[:-1]]
def building(i,tol=.03):return polyps(footprint(i,tol))
def row(i):return [tuple(p) for p in ways[i][0]]
def joinways(ids):
    ps=[]
    for i in ids:
        pts=row(abs(i))[::1 if i>0 else -1];ps.extend(pts if not ps or ps[-1]!=pts[0] else pts[1:])
    return ps
def sample(seq,x):
    if x<=seq[0][0]:return seq[0][1]
    if x>=seq[-1][0]:return seq[-1][1]
    i=bisect_left(seq,(x,));a,b=seq[i-1],seq[i]
    return lerp(a[1],b[1],(x-a[0])/(b[0]-a[0]))
def smooth(seq,ds=.5):
    fn=PchipInterpolator(*zip(*seq))
    return list(zip([float(q)for q in np.arange(seq[0][0],seq[-1][0]+ds,ds)],map(float,fn(np.arange(seq[0][0],seq[-1][0]+ds,ds)))))
def section(pts,step=.7):
    points=[pts[0]]
    for p in pts[1:]:
        if dist(p,points[-1])>.15:points.append(p)
    u=np.r_[0.,np.cumsum([dist(a,b) for a,b in pairs(points)])]
    return list(map(tuple,CubicSpline(u,points,bc_type='natural')(np.linspace(0.,u[-1],ceil(u[-1]/step)+1)).tolist()))
class Alignment:
    def __init__(self,ps,zpoints=None):
        self.ps=ps;self.line=LineString(ps);self.L=self.line.length
        self.lengths=[0.]
        self.angles=[]
        for a,b in pairs(ps):
            self.lengths.append(self.lengths[-1]+dist(a,b))
            self.angles.append(turn(a,b))
        self.tree=cKDTree(ps)
        self.profile=zpoints or [(0,0),(self.L,0)]
    def seg(self,s):return max(0,min(len(self.angles)-1,bisect_left(self.lengths,s)-1))
    def pos(self,s,d=0):
        i=self.seg(s);t=self.angles[i];x,y=self.ps[i];l=s-self.lengths[i]
        return x+l*cos(t)+d*sin(t),y+l*sin(t)-d*cos(t)
    def proj(self,x,y):
        h,j=self.tree.query((x,y))
        k=min(j,len(self.angles)-1);a=self.angles[k];u,v=self.ps[j]
        return self.lengths[j]+(x-u)*cos(a)+(y-v)*sin(a),(x-u)*sin(a)-(y-v)*cos(a)
    def elevation(self,s):return sample(self.profile,s)
    def frame(self,s,w,d=0):
        a=self.pos(s-w*.5,d);b=self.pos(s+w*.5,d)
        return Frame(a,b)
# Original centreline is mildly offset in the bridge mouth. Fit the symmetric kerbs.
bridge=Alignment(section([(0.,-.5),(.2,12),(.15,33),(.15,66),(.1,94),(.0,128),(.0,176),(.1,214)]))
market=Alignment(section(joinways([3908331,4235348])))
high=Alignment(section(joinways([-2956310,4791807,2956321,4827442,355968075,1325614179,4791806,1103529518])))
cb0=joinways([-1498438113,-4235347])
cbz=[.78,1.26,1.42,1.72,1.90,2.36,2.67,2.93,3.47,3.88,4.36,4.70,5.20,5.55,6.,7.09,8.27,8.78,9.76,10.53,10.74,11.83,12.8,13.76,14.44,14.87,15.48,16.12,16.38,16.61,17.02,17.46,17.79,20.]
assert len(cb0)==len(cbz),len(cb0)
cock=Alignment(section(cb0,.35))
cock.profile=smooth([(cock.line.project(Point(p)),z) for p,z in zip(cb0,cbz)])
bz=smooth([(-10,1.3),(0,.78),(7.3,.44),(11,.29),(25.9,-.22),(34,-.28),(58,-.37),(72,-.34),(85,-.18),(95,-.02),(108,.15),(120,.4),(135,1.02),(150,1.7),(170,2.9),(184,4.247),(193,5.298),(199,5.94),(208,6.033),(217,6.041),(230,6.04)])
mz=smooth([(-245,20),(-220,17.94),(-194,16.35),(-157.4,13.22),(-53.8,4.53),(-31,2.8),(-22.6,2.21),(-13.3,1.61),(-6.6,1.14),(0,.78),(7.9,.48),(14,.18),(20.4,-.19),(28.4,-.64),(40.2,-1.51),(49,-2.03),(59.3,-2.62),(80.8,-3.57),(90,-3.48),(106,-3.11),(117.7,-2.9),(180,-1.63),(225,-.79),(252,-.71)])
hz=smooth([(-247,34.6),(-215,33.163),(-178,32.048),(-145,30.7),(-75,28.47),(-45,27.9),(-11,27.33),(18,26.57),(42,25.86),(95,23.48),(115,22.46),(147,20.86),(165,20.),(205,18.05),(245,16.)])
myl=[(p[0],p[1])for p in market.ps];hyl=[(p[0],p[1])for p in high.ps]
def zbridge(y):return sample(bz,y)
def zmarket(x):return sample(mz,x)
def zhigh(x):return sample(hz,x)
# The edge of the Lawnmarket shop walk lies above the drainage channel. The
# kerb line and the four broad risers are separate from the tenement bases.
def lawn_drop(x):
    return sample([(-250.,.718),(-238.,.609),(-229.,.417),(-216.,.349),(-198.,.412),
              (-182.,.492),(-172.6,.423),(-158.,.37),(-149.,.334),(-136.,.258),
              (-122.,.167),(-112.,.09),(-103.,0.)],x)
def ridgebase(x):return zhigh(x)-lawn_drop(x)
def apron_s(x):
    return sample([(-212.,4.158),(-205.5,4.144),(-190.,5.184),(-179.,6.018),(-169.,6.207),(-153.,6.131),(-150.,6.094)],x)
def southz(x,y):
    d=yhigh(x)-y
    base=zhigh(x)-.01*min(6.,abs(d))-(1.-smoothstep((d-4.282)/4.169))*lawn_drop(x)
    cross=sample([(-240.,.018),(-211.,.103),(-185.,.291),(-173.,.253),(-161.,.158),(-149.,.069),(-140.,.0)],x)
    # The pavement below the south steps stays low all the way to their first nosing.
    if -211.<x< -146. and d>3.8:
        z=zhigh(x)-.01*min(6.,d)-(1.-smoothstep((d-apron_s(x)-.57)/2.613))*lawn_drop(x)
        return lerp(base,z,smoothstep(min((x+211.)/4.,(-146.-x)/4.)))
    return base-smoothstep((-d-4.34)/2.7)*cross
def ymarket(x):return sample(myl,x)
def yhigh(x):return sample(hyl,x)
# Fast nearest-segment searches around the two sweeps of Cockburn Street.
cp=cock.ps
distances=cock.lengths
directions=[(cos(a),sin(a))for a in cock.angles]+[(0,-1)]
gy,gx=np.mgrid[-174:31,-70:227]
lookup=cock.tree.query(np.stack([gx,gy],axis=-1))[1].tolist()
def prc(x,y):
    i=lookup[min(204,max(0,round(y)+174))][min(296,max(0,round(x)+70))]
    u,v=directions[i];a,b=cp[i]
    return distances[i]+(x-a)*u+(y-b)*v,(x-a)*v-(y-b)*u
def smoothstep(t):
    t=clamp(t);return t*t*(3.-2.*t)
def zc(x,y):
    s,d=prc(x,y)
    return cock.elevation(s)-.013*min(abs(d),6.)
def zroad(x,y):
    by=zbridge(y)-.011*min(7.,abs(x))
    my=ymarket(x)
    ma=zmarket(x)-.011*min(6.,abs(y-my))
    if y>3:
        # Beyond the abutment use bridge levels right out to the railings. No transverse drop to Market St.
        wet=smoothstep((y-3)/9.)*(1-smoothstep((abs(x)-8)/5.)*(1-smoothstep((y-11.)/9.)))
        return lerp(ma,by,wet)
    if y>-6:return ma
    if y>-15 and (x< -18 or x>25):return ma
    if y<-111:
        if x<-103:return southz(x,y)
        top=zhigh(x)-.01*min(6.,abs(y-yhigh(x)))
        if abs(x-166)>17 or y<-139:return top
        # The Mile falls towards the Tron, the last part of Cockburn rises to meet it.
        weight=smoothstep((17.-abs(x-166))/10.5)
        return lerp(top,zc(x,y),weight*smoothstep((y+139)/11.))
    if x< -39:return ma
    if y> -31:
        c0=zc(x,y)+.022*max(-9,min(14,2-x))
        if x< -4:c0=max(c0,zmarket(x)+.093)
        # The fan at the foot of Cockburn Street. Its eastern pavement drops to the pub steps.
        alpha=smoothstep((-y-4.-max(0.,x-5.5)*.66)/9.6)
        if x>17:alpha*=smoothstep((-y-14.)/10.)
        alpha=lerp(alpha,1.,smoothstep((-y-20.)/9.))
        c0=lerp(c0,zc(x,y),smoothstep((-y-24.)/7.))
        return lerp(ma,c0,alpha)
    z=zc(x,y)
    if -50<y<-37 and 5<x<17:
        z+=.658*smoothstep((-y-39.8)/5.89)*smoothstep((6.-abs(x-10.98))/3.1)
    if -36<y<-30 and -8<x<4:
        z+=.326*smoothstep((-y-30.)/1.6)*smoothstep((4.-x)/3.4)
    return z
def zside(x,y):return zroad(x,y)+.137
def gnd(x,y):
    if abs(x)<14 and y>=3:return zbridge(y)
    if abs(y-ymarket(x))<10:return zmarket(x)
    if abs(y-yhigh(x))<13:return zhigh(x)
    if -34<x<191 and y<-6:
        s,d=prc(x,y)
        if abs(d)<12:return cock.elevation(s)
    return level(x,y)
def bounds(i):
    p=footprint(i);x0,y0,x1,y1=p.bounds
    x,y=np.meshgrid(np.arange(ceil(x0)+.1,x1,.63),np.arange(ceil(y0)+.1,y1,.63))
    mask=sh.contains_xy(p,x,y)
    if not np.any(mask):return 0,0,0,0
    x=np.clip(x[mask].round().astype(int)+270,0,540)
    y=np.clip(y[mask].round().astype(int)+270,0,540)
    a=dem[y,x];b=dsm[2*y,2*x]
    lo,z=np.nanpercentile(a,[5,60]);e,r=np.nanpercentile(b,[45,93])
    if not np.isfinite(e):e=r=z+16
    if not np.isfinite(z):lo=z=e-15
    return float(lo),float(z),float(e),float(r)
if __name__=='__main__':
    print('Ascend',cock.L,[(round(s), tuple(round(j,2)for j in cock.pos(s)),round(cock.elevation(s),2))for s in range(0,int(cock.L)+1,20)])
