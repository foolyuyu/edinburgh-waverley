"""Granite from the Lawnmarket to the Esplanade, and the scarp at Castle Rock."""
from hillplan import *
from stonework import *
from ground import paving
from bowground import yellow
from scipy.ndimage import gaussian_filter,distance_transform_edt
T='25  Castlehill/02  The three streets'
U='26  Castle Rock/01  The Esplanade'
def shoulders():
    # Retain the 8 m vertices of the existing margin. The new mesh includes
    # the ditch beneath the bridge, the crag and the foot of the southern wall.
    import horizon,land
    group('26  Castle Rock/00  Crag')
    g=lo.copy()
    invalid=~np.isfinite(g)
    if np.any(invalid):
        g[invalid]=g[tuple(v[invalid]for v in distance_transform_edt(invalid,return_distances=False,return_indices=True))]
    g=gaussian_filter(g,.821)
    def v(x,y):
        if x==-368:return x,y,land.elevation(x,y)
        if x==-704 or y in (-232,8):
            a=floor((y if x==-704 else x)/8)*8
            b=a+8
            def old(u):return horizon.height_at(x,u)if x==-704 else horizon.height_at(u,y)
            return x,y,lerp(old(a),old(b),((y if x==-704 else x)-a)/8)
        h=float(g[(y+235)*2,(x+750)*2])
        h=lower(x,y,h)
        if -512<x< -484 and -148<y< -123:
            h=min(h,43.962+.058*(y+134.)+max(0,x+491.)*.91)
        return (x,y,h)
    points={}
    for y in range(-232,9):
        for x in range(-704,-367):
            if x%2 or y%2:
                if x==-368 or (y>-42 or x<-634 or (x>-487 and y>-98)):continue
            points[x,y]=v(x,y)
    from scipy.spatial import Delaunay
    xy=np.array(list(points.keys()))
    tris=Delaunay(xy).simplices
    ps=list(points.values())
    for i,j,k in tris.tolist():
        a,b,c=ps[i],ps[j],ps[k]
        x,y=a[:2]
        steeprock=max(abs(a[2]-b[2]),abs(b[2]-c[2]),abs(c[2]-a[2]))>1.286
        m='Grass' if y>-111 or y<-155 or x<-487 else 'Walk'
        if steeprock and x< -479:m='Rock face'
        if x< -502 and y> -172 and y< -98 and a[2]>48.3:m='Weather'
        face(m,[a,b,c],smooth=not steeprock,key='Exposed rock' if steeprock else 'Slopes')
    world.status()
def grate(f,ground,sign,h=.032):
    def pos(u,v,a=0.):
        p=f.p(u,v*sign)
        return xyz(p,ground(*p)+h+a)
    face('Joint',[pos(u,v)for u,v in [(.0,-.448),(.633,-.448),(.633,-.002),(.0,-.002)]],key='Drainage')
    for v in (-.426,-.217,-.036):
        beam('Tarnish',pos(.025,v,.007),pos(.61,v,.007),.023,.016,'Drainage')
    for u in np.linspace(.032,.60,12):
        beam('Iron dark',pos(u,-.418,.016),pos(u,-.042,.016),.024,.021,'Drainage')
def kerb(p):
    for r in [p.exterior]+list(p.interiors):
        line=LineString(r.coords)
        n=max(1,round(line.length/.972))
        pts=[line.interpolate(i/n,normalized=True).coords[0]for i in range(n+1)]
        for i,(p,q) in enumerate(pairs(pts)):
            x,y=along(p,q,.5)
            if dist(p,q)<.09 or x>=-233.822 or (x<=-364.725 and y>-173.) or y>-74.441:continue
            f=Frame(p,q)
            s=-1 if carriage.contains(Point(f.p(f.L*.5,.175))) else 1
            lift=rng.uniform(.134,.153)
            m=rng.choices(['Kerb','Kerb B','Kerb C'],[6,1,2])[0]
            segments=[]
            for u in (.004,f.L-.004):
                cols=[]
                for d,z in [(-.002,-.223),(-.002,lift-.027),(.021,lift),(.242,lift),(.267,-.083)]:
                    a,b=f.p(u,s*d)
                    cols.append((a,b,fork(a,b)+z))
                segments.append(cols)
            if s==-1:segments.reverse()
            face(m,segments[0][::-1]);face(m,segments[1])
            ribbon(m,*segments,True)
            if i%18==3 and f.L>.65 and x>-409:
                grate(f,fork,s)
def tiles(a,start,end,r,fn):
    # The two wheel tracks are a little lower and shinier. Each chipped edge
    # is a real bevel above wet cement rather than part of the stone texture.
    p0=a.pos
    def p(s,d,h):
        x,y=p0(s)
        u,v=unit(sub(p0(s+.57),p0(s-.57)))
        x+=d*v;y-=d*u
        return x,y,fn(x,y)+h
    s=start
    j=0
    while s<end-.043:
        if j%185==0:layer('Coursed granite, chainage %03d'%int(s))
        length=min(end-s,rng.uniform(.146,.209))
        d=-r
        while d<r-.07:
            w=rng.uniform(.236,.357)
            if d+w>r-.092:w=r-d
            d1,d2=d+.005,d+w-.005
            l1,l2=s+.004,s+length-.004
            color=rng.choices(['Sett A','Sett B','Sett C','Sett D','Sett E'],[6,5,3,4,2])[0]
            h=.015-.005*exp(-7*(abs(d)-1.017)**2)+.003*sin(d*.6+s*.88)+rng.uniform(-.002,.002)
            a0=[p(l,u,-.007)for l,u in ((l1,d1),(l1,d2),(l2,d2),(l2,d1))]
            ed=rng.uniform(.004,.008)
            b0=[p(l,u,h+rng.uniform(-.002,.002))for l,u in [(l1+ed,d1+ed),(l1+ed,d2-ed),
                  (l2-ed,d2-ed),(l2-ed,d1+ed)]]
            face(color,b0)
            ribbon(color,a0,b0,True)
            d+=w
        s+=length;j+=1
def curbz(x,y):
    return fork(x,y)+.137
def junction():
    group(T+'/01  Lawnmarket fork')
    asphalt=LineString([john.pos(s)for s in np.linspace(12.62,john.L,317)]).buffer(5.413,cap_style='flat')
    cobbles=carriage.difference(asphalt)
    paving(cobbles,'Setts',fork,.536,k='Setts and mortar',side=True)
    paving(carriage.intersection(asphalt),'Asphalt',fork,.88,k='Johnston Terrace',side=True)
    walks=west_foot.difference(carriage.buffer(.127))
    # Field of the forecourt is capped by flagstones in highkirk.
    walks=walks.difference(extent(-278.12,-172.275,-253.614,-151.934))
    paving(walks,'Walk',curbz,.718,k='Footways',side=True)
    group(T+'/02  Copings and gutters')
    for part in segments(carriage):kerb(part)
    for side in (-1.,1.):
        for u in [3.092,3.221]:
            for lo,hi in [(10.,46.),(46.01,79.),(91.,125.1)]:
                yellow(hill,lo,hi,u,fork,.052,side,.029)
        for u in (3.864,3.997):
            yellow(john,11.8,182.42,u,fork,.061,side,.012)
    for u in np.arange(13.831,john.L-4.,7.351):
        yellow(john,u,u+3.471,.0,fork,.089,1,.011,'White paint')
    group(T+'/03  Castlehill')
    tiles(hill,7.41,127.316,3.286,fork)
    group(T+'/04  Ramsay Lane')
    tiles(ramsay,4.376,26.524,2.314,fork)
    group(T+'/05  At the entrance to Johnston Terrace')
    tiles(john,5.122,12.589,4.066,fork)
    world.status()
def foreland():
    group(U+'/01  Parade')
    # The ramp to the toilets, at the left when approaching, is lower than
    # the parade. A screen retains the southern edge of the tarred surface.
    limit=espl.difference(Polygon([(-367.311,-145.28),(-370.375,-150.548),(-372.772,-163.256),
          (-376.965,-169.16),(-357.,-173.),(-355.,-146.291)]))
    lip=Polygon([(-366.627,-131.271),(-364.792,-132.701),(-364.792,-149.941),(-368.36,-147.623),(-369.,-136.)])
    p=limit.union(lip)
    paving(p,'Asphalt',parade,.971,k='Sloping esplanade',side=True)
    # Repairs on the large paved field. Align the long saw cuts with its axis.
    for j in range(4):
        line=Frame((-373.556,-152.519+j*9.135),(-474.28,-148.917+j*9.135))
        for k in range(77):
            if rng.random()<.29:continue
            a,b=[line.p(line.L*t/77.)for t in (k,k+1)]
            beam('Road joint',xyz(a,parade(*a)+.006),xyz(b,parade(*b)+.006),.022,.006,'Repairs')
    for j in range(66):
        x,y=rng.uniform(-483.,-377.),rng.uniform(-163.,-118.)
        f=frame_at(x,y,pi-.033,1.)
        a,b=rng.uniform(.19,1.972),rng.uniform(.16,1.28)
        p1=Polygon([f.p(.5+u*a,v*b)for u,v in [(-1.,-1.),(-1.,.819),(-.861,1.),(1.,.956),(.961,-1.)]])
        if p.contains(p1):paving(p1,'Surface repair',lambda x,y:parade(x,y)+.004,.348,k='Repairs')
    world.status()
def build():
    rng.seed(1745)
    shoulders()
    junction()
    foreland()
