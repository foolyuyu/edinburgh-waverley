"""Carriageways and footways built on a single fitted elevation surface, in metres."""
from siteplan import *
import triangle
from shapely import affinity
from scipy.ndimage import gaussian_filter, distance_transform_edt
M='01  Streets'
def paint(a,b,width,mat='White paint',z=.004):
    L=dist(a,b)
    if L<.0005:return
    d=(b[1]-a[1])*width*.5/L; e=(a[0]-b[0])*width*.5/L
    n=ceil(L/.65)
    for i in range(n):
        x,y=along(a,b,i/n);u,v=along(a,b,(i+1)/n)
        ps=[(x+d,y+e),(u+d,v+e),(u-d,v-e),(x-d,y-e)]
        face(mat,[(x,y,zroad(x,y)+z)for x,y in ps],key='Thermoplastic')
def stroke(ps,width,mat='White paint',z=.004):
    for a,b in pairs(ps):paint(a,b,width,mat,z)
def stripe(line,s1,s2,w=.1,mat='White paint',dash=0,space=0):
    s=s1
    while s<s2-.01:
        end=min(s+dash,s2) if dash>0 else s2
        stroke([line.interpolate(x).coords[0] for x in np.linspace(s,end,ceil((end-s)/.65)+1)],w,mat)
        s=end+space
def paving(poly,m,z,step=1.5,uvfn=None,k=None,side=False):
    for a in segments(sh.set_precision(sh.make_valid(poly),.004)):
        a=orient(a)
        if a.area<.002:continue
        a=sh.segmentize(a,step*1.25)
        if a.geom_type!='Polygon':
            for part in segments(a):
                if part.area>.002:paving(sh.set_precision(part,0),m,z,step,uvfn,k,side)
            continue
        coords=[];segs=[];holes=[]
        for i,ring in enumerate([a.exterior]+list(a.interiors)):
            l=list(ring.coords)[:-1]
            if i:holes.append(Polygon(l).representative_point().coords[0])
            old=len(coords);coords.extend(l);segs.extend([(old+j,old+(j+1)%len(l))for j in range(len(l))])
            if side:
                p=[(x,y,z(x,y)) for x,y in l]
                ribbon(m,[(x,y,h-.36)for x,y,h in p],p,True,key=k)
        x0,y0,x1,y1=a.bounds
        xx,yy=np.mgrid[x0+step*.5:x1:step,y0+step*.5:y1:step]
        mask=sh.contains_xy(a.buffer(-.16*step),xx,yy)
        coords.extend(zip(xx[mask],yy[mask]))
        args=dict(vertices=np.array(coords),segments=np.array(segs))
        if holes:args['holes']=holes
        r=triangle.triangulate(args,'pQ')
        if 'triangles' not in r: continue
        pts=[(float(x),float(y),z(float(x),float(y)))for x,y in r['vertices']]
        uv=[uvfn(x,y)for x,y,h in pts] if uvfn else None
        for i,j,n in r['triangles']:
            face(m,(pts[i],pts[j],pts[n]),(uv[i],uv[j],uv[n])if uv else None,key=k,smooth=True)
def region():
    # Curved kerb returns at the small roundabout and at the junction with the Mile.
    p=unary_union([bridge.line.buffer(5.36),market.line.buffer(4.14),Point(.0,.0).buffer(8.24),cock.line.buffer(3.41),high.line.buffer(4.25)])
    lanes=p.buffer(3.35,quad_segs=12).buffer(-3.35,quad_segs=12).simplify(.024)
    # Fitted using the northbound kerb, telephone and road markings as tie points.
    fan=Polygon([(-4.,51.),(4.96,51.),(5.782,108.),(5.749,175.),(5.376,190.),(-4.55,190.)])
    lanes=lanes.union(fan)
    # Kerb build-outs at the end of the pedestrian section. Include the taxi rank on its south side.
    for sgn,a,b in [(1,78.441,117.812),(-1,72.841,105.874)]:
        buildout=Polygon([(sgn*8.,a-1.21),(sgn*3.69,a+.08),(sgn*3.203,a+.822),(sgn*3.212,b-.62),(sgn*3.682,b),(sgn*7.6,b+.129)])
        lanes=lanes.difference(buildout.buffer(.28).buffer(-.28))
    side=unary_union([bridge.line.buffer(12.32),market.line.buffer(12.15),cock.line.buffer(11.86),high.line.buffer(13.48),Point(1,-40).buffer(12),extent(-31,-33.6,-1,-28.6),extent(0,-52,31,-33)])
    # Gaps for the rail cutting, the garden and the flights between the old closes.
    side=side.difference(extent(-45,14,-9.57,122)).difference(extent(12.94,22.5,31,128))
    side=side.difference(Polygon([(-228,-19),(-68,-4.5),(-30,-1.8),(-21,-.8),(-17,1),(-13,4),(-10,9),(-9.5,15),(-9.5,27),(-251,22)]))
    side=side.difference(Polygon([(8.2,-45.75),(13.91,-45.75),(13.7,-53.1),(10,-64),(8.2,-63)]))
    # Remove the raised walk across the lower end of the two pends and the far side of the station steps.
    side=side.difference(Polygon([(-27.04,-126.812),(-22.696,-126.812),(-22.71,-116.3),(-27.59,-116.3)]))
    side=side.difference(Polygon([(152.516,-76.85),(155.413,-76.85),(157.412,-54.11),(154.14,-54.11)]))
    # Continue the two cross streets through the old western footway.
    from bowplan import road
    side=side.difference(road.buffer(.129).difference(lanes.buffer(.149)))
    return lanes,side
lanes,sidewalks=region()
def limestone_kerbs():
    group(M+'/04  Granite kerbs')
    for j,ring in enumerate([lanes.exterior]+list(lanes.interiors)):
        cs=LineString(ring)
        n=round(cs.length/.95)
        def pt(t):return cs.interpolate((t%1)*cs.length).coords[0]
        for i in range(n):
            a,b=pt((i+.005)/n),pt((i+.995)/n)
            f=Frame(a,b)
            o=1 if not lanes.contains(Point(f.p(f.L*.5,.07))) else -1
            mat=rng.choices(['Kerb','Kerb B','Kerb C'],[7,2,1])[0]
            lift=.151+rng.uniform(-.004,.004)
            if a[1]<-114. and a[0]<-109. and (-129.21<a[0]<-115.86 or a[0]<-233.7):continue
            p=[]
            for t in (0,f.L):
                r=[]
                for d,h in [(0.,-.122),(0.,lift-.026),(.024,lift),(.253,lift),(.259,.021),(.243,-.075)]:
                    x,y=f.p(t,o*d);r.append((x,y,zroad(x,y)+h))
                p.append(r)
            if o<0:p.reverse()
            ribbon(mat,p[0],p[1],True)
            face(mat,p[0][::-1]);face(mat,p[1])
            if i%12==0 and dist(a,b)>.85 and -110<a[0]<125 and a[1]>-115:
                # drain grating cast into gutter stones
                g=Frame(f.p(.16,-o*.21),f.p(.8,-o*.21))
                def gp(t,u,z=0):
                    x,y=g.p(t,u);return (x,y,zroad(x,y)+z)
                ps=[gp(0,.19,.008),gp(.6,.19,.008),gp(.6,-.19,.008),gp(0,-.19,.008)]
                face('Iron dark',ps,key='Gully grates')
                for q in (0,.03,.57,.60):beam('Rust',gp(q,-.19,.019),gp(q,.19,.019),.023,.023,'Gully grates')
                for q in range(8):beam('Iron',gp(.04,q*.051-.179,.019),gp(.56,q*.051-.179,.019),.026,.019,'Gully grates')
def flagstones(s):
    # Full depth, arrised slabs with restrained sub-centimetre surface variation.
    group(M+'/05  Flagged footways')
    w=0
    def tiles(geom,ang,origin,spacing):
        nonlocal w
        if geom.is_empty:return
        reg=affinity.rotate(geom,-ang,origin=origin,use_radians=True)
        sh.prepare(reg)
        x0,y0,x1,y1=reg.bounds
        u,v=cos(ang),sin(ang);rx,ry=origin
        def rot(x,y):return rx+(x-rx)*u-(y-ry)*v,ry+(x-rx)*v+(y-ry)*u
        y=y0
        while y<y1:
            x=x0-rng.uniform(.05,1.1)
            while x<x1:
                a=rng.choice([.71,.86,.91,1.03,1.06,1.18,1.24,1.42])
                cell=extent(x+.003,y+.003,x+a-.003,y+spacing-.003)
                x+=a
                if not reg.intersects(cell):continue
                for p in segments(cell if reg.contains(cell) else cell.intersection(reg)):
                    if p.area<.008: continue
                    l=orient(p)
                    pts=[rot(m,n)for m,n in list(l.exterior.coords)[:-1]]
                    if len(pts)>11:continue
                    lift=rng.uniform(.0005,.006)
                    m=rng.choices(['Flag','Flag B','Flag C','Flag D'],[5,2,3,.65])[0]
                    top=[(a,b,zside(a,b)+lift) for a,b in pts]
                    low=[(a,b,h-.029)for a,b,h in top]
                    cx,cy=rot(l.centroid.x,l.centroid.y)
                    sf=rng.uniform(.976,.991)
                    surf=[(lerp(cx,a,sf),lerp(cy,b,sf),h+.006)for a,b,h in top]
                    ribbon(m,low,top,True);ribbon(m,top,surf,True);face(m,surf)
                    w+=1
            y+=spacing
    # Separate bonds follow changes in street direction. Less exposed areas use a scanned paving material.
    jobs=[(-11,5,13.5,196.3,pi/2,.66),(-54,-12,83,5,.055,.69),(-60,-22,-5,-12,.06,.66),(-5,-38,40,-12,-1.16,.63),(-6,-50,16,-38,-.69,.63),(16,-69,64,-38,-.28,.63),(64,-83,124,-38,-.28,.69),(124,-87,155,-53,-.48,.66),(155,-128,178,-53,-1.4,.65)]
    for a,b,c,d,rot,h in jobs:
        layer('Handset • %02d'%int(1+w//800))
        tiles(s.intersection(extent(a,b,c,d)),rot,(a,b),h)
def markings():
    group(M+'/06  Road paint')
    # dashed axial marking and the no-waiting lines
    stripe(LineString([(.06,42),(.06,72)]),1,27,.114,dash=3.6,space=5.7)
    stripe(LineString([(-.253,109),(-.371,183)]),1,68,.117,dash=3.6,space=5.7)
    for j in range(3):
        a=109.02+j*.172
        paint((-4.647,a),(3.077,a),.048,'Iron',.012)
    # Yellow paint from an earlier lane layout remains on the north approach.
    for j in range(10):
        a=109.673+j*3.43
        paint((-2.71,a),(-2.71,a+1.29),.083,'Old lines')
    for s in (-1,1):
        for d in (4.92,5.15):
            x=.09+s*d
            paint((x,25),(x,64),.077,'Ochre paint')
            x+=.361 if s==1 else 0.
            paint((x,118.2 if s==1 else 106.1),(x,186.8),.076,'Ochre paint')
        for x in (.20,4.49):
            stroke([(.1+s*(x+.39*(i%2-.5)),15.45+2.64*i) for i in range(10)],.092)
        paint((s*.25,15.15),(s*4.78,15.15),.22)
    for x in np.arange(-4.48,5.0,.98):
        stroke([(x,9.57),(x,13.64)],.488)
    for y in (9.22,13.94):
        for x in np.arange(-4.82,5.0,.88):paint((x-.049,y),(x+.049,y),.121,'Studs',.015)
    for i in range(38):
        a=i*tau/38
        face('White paint',[(x,y,zroad(x,y)+.009)for x,y in [(0,0),(1.52*cos(a),1.52*sin(a)),(1.52*cos(a+tau/38),1.52*sin(a+tau/38))]],key='Thermoplastic')
    for a in (0.,pi*.5,pi,pi*1.5):
        r=4.65
        def p(u):return (r*sin(a+u),r*cos(a+u))
        stroke([p(u) for u in np.arange(-.27,.28,.06)],.18)
        x,y=p(.26);dx,dy=cos(a+.26),-sin(a+.26)
        pts=[(x+dx*.67,y+dy*.67),(x-dy*.44-dx*.6,y+dx*.44-dy*.6),(x+dy*.44-dx*.6,y-dx*.44-dy*.6)]
        face('White paint',[(u,v,zroad(u,v)+.012) for u,v in pts],key='Thermoplastic')
    for f in [Frame((4.57,-10.78),(-2.2,-10.3)),Frame((10.39,-7.48),(12.7,-.6)),Frame((-11.0,-.13),(-9.1,-7.65))]:
        for x in np.arange(.1,f.L-.52,1.18):
            paint(f.p(x),f.p(x+.62),.184)
    for sign in (-1,1):
        for d in (3.67,3.9):
            for a,b in [(17,210),(-205,-19)]:
                stroke([(x,ymarket(x)+d*sign)for x in np.arange(a,b,.8)],.076,'Ochre paint')
        for d in (2.98,3.17):
            stroke([cock.pos(s,sign*d) for s in np.arange(14.,242.,.61)],.069,'Old lines',.009)
    for a,b in [(20.,200.),(-194.,-21.)]:
        for x in np.arange(a,b,7.9):
            stroke([(u,ymarket(u))for u in np.arange(x,x+2.9,.5)],.09)
def manholes():
    group(M+'/07  Cast covers')
    for i,(x,y,r) in enumerate([(1.65,73,.32),(-2.2,55,.365),(4.,23,.36),(1.2,-14,.32),(8.7,-33.1,.42),(34,-48,.32),(58,-54,.4),(72,-52,.32),(41.,-4.,.37),(-4.,100,.365),(106.,-61.,.39),(154,-86,.34),(166,-112,.29)]):
        def q(u,v,b=.012):
            return(x+u,y+v,zroad(x+u,y+v)+b)
        for radius,h,m in [(r+.058,.008,'Patch'),(r,.012,'Iron'),(r-.025,.014,'Iron dark'),(r-.049,.016,'Cover')]:
            ring=[q(u*radius,v*radius,h) for u,v in circle(32)]
            for a,b in cycle(ring):face(m,[a,b,q(0,0,h)])
        for y0 in np.arange(-r+.091,r-.07,.043):
            h=sqrt(max(0,(r-.069)**2-y0*y0))
            if h>.01:beam('Rust',q(-h,y0,.020),q(h,y0,.020),.014,.006)
def roads():
    group(M+'/01  Surface')
    from hillplan import west_cut
    # The cut between setts and bitumen is intentional at the street mouth.
    sets=lanes.intersection(unary_union([extent(-254,-253,255,-111),extent(-4,-124,210,-11.4)]))
    asphalt=lanes.difference(sets)
    sets=sets.difference(west_cut)
    for p in (asphalt,sets):
        if p.is_empty:continue
        if p is asphalt:
            cross=p.intersection(extent(-7.,72.7,7.,109.02))
            paving(p.difference(cross),'Asphalt',zroad,.78,k='Tarmac',side=True)
            paving(cross,'Crossing blocks',zroad,.592,k='Station crossing',side=True)
        else:
            def uvs(x,y):
                if y<-127 and (x<160 or x>172 or y<-134):return x,y
                s,d=prc(x,y)
                return d,s
            paving(p,'Setts',zroad,.63,uvs,'Granite setts',True)
    group(M+'/02  Footways')
    s=sidewalks.difference(lanes.buffer(.13)).difference(west_cut)
    paved=s.intersection(unary_union([extent(-11,5,13.5,196.3),extent(-54,-12,83,5),extent(-60,-22,-5,-12),extent(-5,-50,40,-12),extent(16,-69,64,-38),extent(64,-83,124,-38),extent(124,-87,155,-53),extent(155,-128,178,-53)]))
    paving(paved,'Grout',lambda x,y:zside(x,y)-.014,.86,k='Pointing',side=True)
    paving(s.difference(paved),'Walk',zside,1.02,k='Sandstone pavement',side=True)
    flagstones(paved.difference(lanes.buffer(.255)))
    limestone_kerbs();markings();manholes()
    world.status()
def granite_setts():
    group(M+'/08  Hand-laid granite setts')
    # Each row follows a transverse section of the curve. The mortar under the stones fills with water first.
    off=[(u,-v)for u,v in directions]
    vec=[(v,-u)for u,v in directions]
    def p(s,d,dh):
        i=cock.seg(s);x,y=cp[i];u,v=directions[i]
        t=(s-distances[i])/(distances[i+1]-distances[i])
        a=lerp(vec[i-1][0],vec[i+1][0],t*.5+.25);b=lerp(vec[i-1][1],vec[i+1][1],t*.5+.25)
        x=x+u*(s-distances[i])+d*a;y=y+v*(s-distances[i])+d*b
        return (x,y,zroad(x,y)+dh)
    s=12.029;j=0
    while s<244.25:
        h=rng.uniform(.152,.211)
        if j%133==0:layer('Dressed setts • %03d m'%int(s))
        d=-3.411
        while d<3.392:
            w=rng.uniform(.201,.365)
            if 3.41-d-w<.115:w=3.41-d
            l,r=d+.005,d+w-.005
            s0=s+.004;s1=s+h-.004
            u=d+w*.5
            wear=.0069*((abs(u)-1.53)**2-.22)
            high=.011+min(.007,wear)+rng.uniform(.001,.009)+sin(s*1.839+u*.63)*.003
            if abs(u)>2.962:high=.002
            m=rng.choices(['Sett A','Sett B','Sett C','Sett D','Sett E'],[8,4,5,2,1])[0]
            lo=[p(si,di,-.012)for si,di in [(s0,l),(s0,r),(s1,r),(s1,l)]]
            b=rng.uniform(.007,.015)
            top=[p(si,di,high+rng.uniform(-.003,.003))for si,di in [(s0+b,l+b),(s0+b,r-b),(s1-b,r-b),(s1-b,l+b)]]
            if s<139. or 179<s<222.:
                ribbon(m,lo,top,True)
                face(m,top)
            elif j%2==0 or rng.random()<.76:face(m,top)
            d+=w
        s+=h;j+=1
    world.status()
