"""Granite, the bridge approach, and the two walks through Victoria Street."""
from bowplan import *
from ground import paving,lanes,sidewalks
from stonework import *
B='19  Victoria Street'
def kerb(line,fn,stone='Kerb',raiseby=.151):
    n=max(1,round(line.length/.885))
    protected=lanes.buffer(.23)
    for i in range(n):
        p,q=[line.interpolate((i+t)/n,normalized=True).coords[0] for t in (.006,.994)]
        if dist(p,q)<.25:continue
        x,y=along(p,q,.5)
        if protected.contains(Point(x,y))or y>-31.611:continue
        f=Frame(p,q)
        s=1 if not road.contains(Point(f.p(.25,.15))) else -1
        if y>-194. and x< -192. and y< -179.9:continue
        m=rng.choices([stone,'Kerb B','Kerb C'],[9,2,1])[0]
        r=[]
        for u in (0.,f.L):
            w=[]
            for v,z in ((0.,-.257),(0.,raiseby-.026),(.024,raiseby),(.247,raiseby),(.249,-.132)):
                a,b=f.p(u,v*s)
                w.append((a,b,fn(a,b)+z))
            r.append(w)
        if s<0:r.reverse()
        ribbon(m,r[0],r[1],True)
        face(m,r[0][::-1]);face(m,r[1])
        if i%16!=2 or x<-271 or y>-153.:continue
        def slot(u,v,z=.021):
            a,b=f.p(u,v*s)
            return(a,b,fn(a,b)+z)
        face('Cover',[slot(.08,-.032),slot(.563,-.032),slot(.563,-.351),slot(.08,-.351)],key='Cast gullies')
        for v in (-.039,-.172,-.341):
            beam('Tarnish',slot(.09,v,.028),slot(.55,v,.028),.023,.014,'Cast gullies')
        for j in range(11):
            u=.082+.046*j
            beam('Iron dark',slot(u,-.038,.035),slot(u,-.339,.035),.022,.015,'Cast gullies')
def ribbons(a,s,w,side=1):
    return [a.pos(t,side*w)for t in s]
def yellow(a,start,end,d,zfun,w=.067,side=1,bias=.01,mat='Old lines'):
    for i in range(round((end-start)/.81)):
        u=start+i*.81
        if i%61==33:continue
        q=[]
        for t,dd in [(u,d),(u+.816,d),(u+.816,d+w),(u,d+w)]:
            x,y=a.pos(t,dd*side)
            q.append((x,y,zfun(x,y)+bias))
        face(mat,q if side<0 else q[::-1],key='Old street markings')
def surface():
    group(B+'/01  George IV Bridge, Bank Street and the West Bow')
    paving(road.difference(lanes).intersection(york),'Asphalt',depth,.714,k='Blacktop',side=True)
    from hillplan import west_cut
    other=road.difference(lanes).difference(york).difference(west_cut)
    paving(other,'Setts',depth,.692,k='Granite paving',side=True)
    outer=foot.difference(sidewalks).difference(lanes).difference(road.buffer(.146))
    # Area under the stairs is excavated. The upper walk rests on retaining walls of its own.
    lower=outer.difference(west_cut).difference(pendwalk).difference(extent(-216.6,-194.19,-202.97,-181.84))
    paving(lower,'Walk',lambda x,y:depth(x,y)+.144,.739,k='Pavement',side=True)
    for p in segments(road):
        for r in [p.exterior]+list(p.interiors):kerb(LineString(r.coords),depth)
    paving(unary_union([extent(-234.,-136.88,-132.,-117.95),extent(-233.,-155.7,-138.,-137.3).difference(extent(-192.,-156.,-149.,-149.3)),
           extent(-257.,-157.,-228.,-132.)]).difference(sidewalks.union(road.buffer(.127)).union(foot)).difference(lanes).difference(west_cut),
        'Walk',zside,.928,k='Lawnmarket aprons',side=True)
    for sign in (-1,1):
        for a,b in ((13.33,55.),(76.4,139.6),(163.9,208.4)):
            for u in (5.824,5.939):yellow(g4,a,b,u,gz,.073,sign)
        for start,end in ((16.8,84.),(92.16,178.42)):
            for u in (3.495,3.613):yellow(bow,start,end,u,vz,.064,sign,.017)
    for start in np.arange(79.,202.,7.7):
        if 138<start<167:continue
        yellow(g4,start,start+3.33,-.05,gz,.106,-1,.009,'White paint')
    for s in [57.17,74.93,143.92,160.65]:
        a=g4.pos(s,-5.88);b=g4.pos(s,5.88)
        for k in (0.,.163):
            q=[]
            for u,v in [(s+k,-5.93),(s+k+.091,-5.93),(s+k+.091,.12),(s+k,.12)]:
                x,y=g4.pos(u,v)
                q.append((x,y,gz(x,y)+.019))
            face('White paint',q[::-1],key='Stop bars')
    # The old streets above the arch run diagonally across the survey grid.
    group(B+'/02  Cambers and laid cobbles')
    setts()
    group(B+'/03  Cast iron access covers')
    for s,dx in [(18.1,-1.),(35.,2.4),(89.53,.24),(110.1,-1.74),(132.,1.3),(171.27,-1.21),(187.4,-.33)]:
        x,y=bow.pos(s,dx)
        def gp(u,v,h):return(x+u,y+v,vz(x+u,y+v)+h)
        for radius,h,m in [(.414,.028,'Rust'),(.377,.033,'Cover'),(.337,.035,'Iron dark')]:
            r=[gp(a*radius,b*radius,h) for a,b in circle(32)]
            face(m,r,key='Inspection plates')
        for j in range(-6,7):
            a=.051*j;v=sqrt(.322**2-a*a)
            beam('Iron',gp(a,-v,.041),gp(a,v,.041),.026,.009)
    group(B+'/04  Lanes above the retaining wall')
    paving(deck,'Walk',terracez,.691,k='The upper pavement',side=True)
    # A continuous bed beneath the four-metre-wide east link covers the
    # hairline gap between the Delaunay paving and the bridge abutments.
    paving(Polygon([(-139.,-214.939),(-136.,-215.25),(-126.547,-214.727),(-126.89,-210.735),(-137.814,-211.422)]),
           'Walk',lambda x,y:terracez(x,y)-.029,.462,k='Eastern bedding',side=True)
    # Carry the stepped cut around both corners. No stair surface intersects the pavement above.
    stairs()
    lining()
    banister()
def setts():
    # Segment offsets use the tangent at each station, with a millimetre-scale chamfer.
    def p(s,d,h):
        a,b=bow.pos(s)
        x1,y1=bow.pos(s+.231);x2,y2=bow.pos(s-.231)
        u,v=unit((x1-x2,y1-y2))
        x,y=a+d*v,b-d*u
        return(x,y,vz(x,y)+h)
    s=13.047;j=0
    while s<198.56:
        if j%182==0:layer('Courses at %03d m'%int(s))
        h=rng.uniform(.157,.216)
        d=-3.722
        while d<3.704:
            w=rng.uniform(.225,.375)
            if d+w>3.59:w=3.721-d
            a,b=d+.004,d+w-.004
            lo,hi=s+.004,s+h-.004
            if w<.04 or a>=b:break
            wear=.011+.004*sin(.674*s+d*.51)+rng.uniform(-.002,.004)
            wear+=max(-.003,min(.006,.006*(abs(d)-1.58)**2-.003))
            stone=rng.choices(['Sett A','Sett B','Sett C','Sett D','Sett E'],[5,4,3,4,1])[0]
            top=[p(t,u,wear+rng.uniform(-.002,.003))for t,u in [(lo+.007,a+.007),(lo+.007,b-.007),(hi-.007,b-.007),(hi-.007,a+.007)]]
            face(stone,top)
            if (35<s<72 or 118<s<192) and abs(d)<3.41 and j%4!=0:
                bottom=[p(t,u,-.008)for t,u in [(lo,a),(lo,b),(hi,b),(hi,a)]]
                ribbon(stone,bottom,top,True)
            d+=w
        s+=h;j+=1
def fence(a,b,z0,z1,offset=.0):
    # Each baluster is cast with two collars and a broadened foot.
    g=Frame(a,b)
    n=max(1,round(g.L/.146))
    for z,r in ((.079,.052),(.931,.038),(1.001,.061)):
        beam('Iron',g.p(0,offset,z0+z),g.p(g.L,offset,z1+z),r+.013,r,'Balcony rails')
    for j in range(n):
        t=j/n;z=lerp(z0,z1,t);x,y=g.p(t*g.L,offset)
        full=j%8==0
        r=.038 if full else .016
        box('Iron dark',x,y,z+.483,r*1.44,r*1.44,.939,g.a,'Balusters')
        if j%2==0:box('Iron',x,y,z+.818,.056,.056,.052,g.a,'Cast collars')
        if full:
            box('Cast',x,y,z+.146,.089,.089,.272,g.a,'Cast collars')
            box('Cast',x,y,z+.874,.078,.078,.158,g.a,'Cast collars')
            ball('Iron',g.p(t*g.L,offset,z+1.052),.047,5,'Cast collars')
def banister():
    group(B+'/05  Victoria Terrace · wrought iron')
    for j,(a,b)in enumerate(pairs(fa)):
        g=Frame(a,b)
        def side(q):
            x,y=g.p(q,-.105);z=terracez(x,y)
            return(x,y,z+.103)
        p,q=side(0),side(g.L)
        beam('Granite',p,q,.305,.215,'Coping')
        beam('Band',g.p(0,.067,p[2]-.174),g.p(g.L,.067,q[2]-.174),.285,.145,'Coping')
        fence(p,q,p[2]+.103,q[2]+.103)
    for a,b in [((-212.74,-190.74),(-206.34,-190.02)),((-206.34,-190.02),(-206.1,-191.803)),
                ((-204.24,-191.743),(-204.4,-189.2)),((-209.648,-187.978),(-204.56,-187.443))]:
        fence(a,b,terracez(*a),terracez(*b))
def lining():
    # Extend the upper surfaces right to the edges of the stairwell. The narrow north fillet
    # and the strip at the foot of the church are visible through the open cast iron.
    group(B+'/08  The intrados and upper turns')
    face0=Frame(turns[0][0],turns[0][1])
    mouth=Polygon([(-217.462,-192.917),(-213.786,-194.231),(-202.579,-194.136),
                   (-201.931,-183.576),(-202.308,-180.327),(-218.226,-180.597)])
    opening=Polygon([(-205.875,-191.782),(-204.086,-191.782),(-204.221,-189.393),
                     (-204.436,-187.367),(-209.662,-187.739),(-209.962,-186.221),
                     (-211.944,-186.479),(-211.964,-190.059),(-206.291,-189.731)])
    def ramp(x,y):
        a=terracez(x,y)
        t=smoothstep((y+191.481)/5.565)
        h=lerp(a,uz(x,y)+.026,t)
        return lerp(h,uz(x,y)+.026,smoothstep((x+210.375)/1.173)*smoothstep((y+188.74)/1.339))
    filler=mouth.difference(deck.buffer(-.041)).difference(opening).difference(road.buffer(-.046))
    paving(filler,'Flag C',ramp,.328,k='Church landing',side=True)
    # Stone sides to the exposed cuts at the stair corners.
    for j,(a,b) in enumerate(cycle(polyps(opening))):
        if j in (0,4):continue
        p,q=[xyz(u,ramp(*u)) for u in (a,b)]
        if j not in [1,2,3,5,6,7,8]:continue
        face('Close',[xyz(a,20.092),xyz(b,20.092),q,p],key='Well lining')
        beam('Band',p,q,.095,.114,'Well capping')
    # Rear faces of the lower shops have stone back walls, kept clear of the vaulted entrance.
    for a,b in [((-214.912,-192.829),(-212.886,-190.386)),((-212.886,-190.386),(-206.297,-189.723)),
                ((-204.206,-189.389),(-191.395,-189.036))]:
        f=Frame(a,b)
        f.b('Whinstone',f.L*.5,0,23.42,f.L,.146,7.672,'Stone lining')
    for a,b in [((-209.63,-187.973),(-209.841,-186.362)),((-212.09,-187.802),(-212.128,-186.471))]:
        f=Frame(a,b)
        f.b('Whinstone',f.L*.5,0,26.024,f.L,.226,3.676,'Flight returns')
    f=Frame((-212.101,-187.918),(-211.868,-186.412))
    railing(f,(27.751,27.958),1.037,0,'Iron',.132,0)
    # A curb closes the little gap below the wall lantern.
    face0.b('Close',3.526,.045,27.127,.53,1.821,.342,'Spandrel')
    # Lateral fillets at the bottom keep the kerb and the two jambs on the same base.
    paving(Polygon([(-206.33,-194.61),(-203.29,-194.28),(-202.826,-199.87),(-205.746,-200.014)]),
           'Flag B',lambda x,y:bfoot(x,y)-.106,.415,k='Bedding',side=True)
def stairs():
    group(B+'/06  Through the Bow · 36 steps')
    t=turns
    def cap(ps,z,key):
        slab('Flagstone',ps,20.073,z,key=key)
        for a,b in cycle(ps):
            beam('Band',xyz(a,z-.118),xyz(b,z-.118),.121,.218,'Wall foot')
    for j,(a,b,z0,z1,n)in enumerate(t):
        f=Frame(a,b);w=[1.824,1.936,2.042][j]
        for i in range(n):
            z=lerp(z0,z1,(i+1)/n)
            q=f.L*i/n;p=f.L*(i+1)/n
            f.b('Granite' if i%4 else 'Sill',(p+q)*.5,0,(z+20.663)*.5,p-q+.003,w,z-20.663,'Worn steps')
            beam('Kerb B',f.p(q-.011,-.5*w,z-.031),f.p(q-.011,.5*w,z-.031),.049,.061,'Nosing')
        for s in (-1,1):
            d=s*(.5*w+.084)
            if j==0:
                f.b('Close',f.L*.5,d,(19.92+27.57)/2,f.L,.234,27.57-19.92,'Inside the vault')
            if j==1:
                f.b('Stuart',f.L*.5,d,24.72,f.L,.201,5.764,'Inner turn')
            v=s*(w*.5-.098)
            beam('Pipe',f.p(0,v,z0+1.078),f.p(f.L,v,z1+1.078),.054,.063,'Handrails')
            for u in np.linspace(0.,1.,4):
                x,y=f.p(u*f.L,v)
                z=lerp(z0,z1,u)
                box('Cast',x,y,z+.483,.043,.043,1.183,f.a,'Handrails')
    from shop import wall_lamp
    r=Frame(turns[1][0],turns[1][1])
    r=r.offset(0.,r.L,-.92)
    wall_lamp(r,1.141,27.847,.309,.354)
    light('Half landing',r.p(1.16,.501,27.507),(1.,.658,.374),53.,.274)
    cap([(-206.33,-189.864),(-204.346,-189.662),(-204.534,-187.526),(-206.417,-187.731)],24.852,'Lower landing')
    cap([(-211.938,-190.071),(-210.442,-190.014),(-210.61,-187.789),(-211.972,-187.907)],27.221,'Upper landing')
    cap([(-211.144,-187.969),(-209.515,-187.834),(-209.852,-186.325),(-211.936,-186.522)],27.221,'Upper landing edge')
    # Close the sides of the well, except the exit at the head of each run.
    for a,b in [((-204.259,-190.741),(-204.624,-187.282)),((-204.64,-187.282),(-209.55,-187.78)),
                ((-212.012,-190.31),(-211.918,-187.73)),((-210.19,-190.106),(-206.274,-189.778))]:
        f=Frame(a,b)
        f.b('Close',f.L*.5,0,24.04,f.L,.218,6.879,'Closes of the stair')
    a,b=turns[0][0],turns[0][1]
    f=Frame(a,b)
    f.b('Close',1.872,0.,26.976,3.839,2.275,.293,'Arch soffit')
    p=Polygon([(-205.828,-195.173),(-203.74,-195.029),(-203.41,-198.732),(-205.61,-198.896)])
    def threshold(x,y):
        return lerp(bfoot(x,y),21.236,smoothstep((y+197.24)/1.91))
    paving(p,'Flag B',threshold,.25,k='Stair threshold',side=True)
    light('Under the terrace',f.p(.289,0.,26.477),(1.,.559,.235),41.,.21)
    spindle('Gas',*f.p(.12,0.),[(26.323,.101),(26.601,.164)],6,key='Light')
def makars():
    group('22  The Lawnmarket/01  Makars’ Court · ground')
    q=Polygon([(-185.821,-127.465),(-139.421,-127.446),(-139.147,-90.672),(-143.75,-82.527),
               (-180.747,-82.562),(-184.7,-102.54)])
    q=q.difference(extent(-184.92,-83.627,-173.396,-82.365))
    paving(q,'Setts',courtz,.52,k='Courtyard paving',side=True)
    def walk(p0,p1,w):
        g=Frame(p0,p1)
        n=max(1,round(g.L/.742))
        for i in range(n):
            s,t=g.L*i/n+.003,g.L*(i+1)/n-.003
            for j in range(2):
                q=[g.p(u,v)for u,v in [(s,-w*.5+j*w*.5+.004),(s,(j+1)*w*.5-w*.5-.003),(t,(j+1)*w*.5-w*.5-.003),(t,-w*.5+j*w*.5+.004)]]
                pts=[xyz(p,courtz(*p)+.018) for p in q]
                face(rng.choice(['Flag','Flag C','Flag B','Paving repair']),pts,key='Sandstone runs')
    for i in [5197450,467226692,288701487]:
        for a,b in pairs(locrow(i)):walk(a,b,1.733)
    walk((-174.,-99.62),(-149.467,-101.173),1.792)
    walk((-149.989,-100.997),(-149.867,-111.71),1.684)
def build():
    rng.seed(1829)
    surface()
    makars()
    world.status()
