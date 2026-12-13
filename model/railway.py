"""Station throats, varying-width island platforms, stone abutments and Mound portals."""
from ridge import *
from land import rail_s,rail_n
D='05  Waverley Bridge'
def headwall():
    # The tunnel tags in the rail survey start at the east face of the Mound.
    group(D+'/12  The Mound tunnels')
    f=Frame((-208.097,51.716),(-208.912,86.362))
    lo=-10.993;h=-6.714;ht=-1.683
    cur=0.
    for at,r in [(62.08,2.751),(71.091,4.897),(79.288,2.649)]:
        x=at-51.716
        l=x-r;a=x+r
        f.b('Base',(l+cur)*.5,-1.388,(lo+ht)*.5,l-cur+.021,2.915,ht-lo,WALL)
        ratio=(3.278 if r>4. else 3.08)/r
        arch(f,x,h,r,.417,.259,'Smoke',ratio,23,True,-1.931)
        for j in range(25):
            u=-r+(j+.5)*r*2/25
            z=h+sqrt(max(0.,(r+.092)**2-u*u))*ratio
            f.b('Weather',x+u,-1.297,(ht+z)*.5,2*r/25+.013,2.675,ht-z+.021,WALL)
        # A real lined bore behind each opening extends into the excavated landform.
        p=[(-r,lo)]+[(r*cos(t),h+ratio*r*sin(t))for t in np.linspace(pi,0,25)]+[(r,lo)]
        for (u,z),(v,b) in pairs(p):
            face('Tunnel',[f.p(x+u,-1.86,z),f.p(x+u,-25.9,z),f.p(x+v,-25.9,b),f.p(x+v,-1.86,b)],key=WALL)
        f.pane('Cavity',x-r,x+r,lo,-2.44,-23.59,WALL)
        for q in [-1,1]:
            pilaster(f,x+q*(r+.266),lo,h,.513,.313,'Smoke')
            for d in [-6.,-13.,-22.]:
                f.b('Porcelain globe',x+q*(r-.084),d,h-.34,.089,.184,.091,IRON)
        cur=a
    f.b('Base',(f.L+cur)*.5,-1.383,(lo+ht)*.5,f.L-cur+.053,2.913,ht-lo,WALL)
    f.b('Stuart',f.L*.5,-.857,-.561,f.L+.111,1.745,2.216,WALL)
    for z in [-2.416,-2.023,-1.418,.436]:ledge(f,z,'Coping',.293,.264)
    railing(f,.538,1.395,.03,'Iron green',.153,0,1.812)
    f.b('Grass',f.L*.5,-13.879,.178,f.L+6.923,28.42,.691,WALL)
    # Eastern projection, portico and pediment above the tracks. Seen through the gantries from the deck.
    g=Frame((-236.73,45.816),(-238.245,91.546))
    g.b('Royal',g.L*.5,-2.73,9.841,g.L,6.21,12.033,WALL)
    for q in (4.892,12.686,14.936,15.912):ledge(g,q,'Sill',.796,.427)
    for x in np.arange(2.711,g.L-1.,3.849):
        g.b('Band',x,.321,9.681,.51,.375,8.87,TRIM)
        g.b('Pallor',x,.396,14.271,.79,.532,.31,TRIM)
    w=17.12;c=g.L*.5
    g.b('Whinstone',c,.508,10.797,w-.478,.271,8.91,WALL)
    g.b('Dressed',c,1.168,15.191,w,2.79,.841,WALL)
    for u in np.linspace(-w*.43,w*.43,6):
        spindle('Dressed',*g.p(c+u,2.151),[(5.522,.681),(5.825,.68),(5.952,.456),(14.483,.409),(14.735,.659)],16,key=TRIM)
        g.b('Pallor',c+u,2.133,14.761,1.356,1.376,.198,TRIM)
    pediment(g.offset(0,g.L,2.414),c,15.67,w,2.67,'Dressed',.343)
    for x,y,h in [(-217.,55.4,9.9),(-218.,63.7,8.43),(-212.,56.8,8.1),(-214.,80.1,7.7),(-215.,86.5,9.1),(-224.,73.7,7.6),(-224.,59.1,7.1)]:
        s=h/12.
        copygroup('Library/Arboretum/Park elm',(x,y,.241),rng.uniform(0,tau),(s,s,s),'Trees on the Mound')
    # Gantry walkway and southern lineside booth.
    f=Frame((-207.3,54.466),(-184.1,51.162))
    f.b('Stuart',8.014,.587,-3.763,15.87,2.163,3.07,WALL)
    f.b('Zinc',8.013,.68,-2.199,16.364,2.59,.273,TRIM)
    for j in range(11):
        x=(j+.5)*1.421
        f.pane('Pane grey',x-.651,x+.651,-4.411,-2.686,1.701,GLASS)
        f.b('Slate paint',x-.679,1.721,-3.587,.089,.178,1.988,TRIM)
    for u in (3.,9.17,15.95):
        f.b('Coping',u,.042,-6.413,.972,1.12,8.489,WALL)
        beam('Band',f.p(u,.0,-6.198),f.p(u,1.614,-5.07),.302,.414,TRIM)
def gantry(x,ys,ye,m='Steel',posts=()):
    # Tubular lattice bridge with proper bounds following the walls of the cutting.
    for y in [ys,ye]+list(posts):
        box('Granite',x,y,-10.384,1.18,.987,1.386,0,WALL)
        for k in [-1,1]:
            box(m,x+k*.084,y,-5.769,.056,.266,8.373,0,IRON)
            for j in range(6):box('Charcoal',x+k*.139,y,-9.357+j*.211,.106,.197,.054,0,IRON)
        box(m,x,y,-5.799,.139,.037,8.373,0,IRON)
        box(m,x,y,-9.569,.458,.517,.459,0,IRON)
        if y!=ye:beam(m,(x,y,-3.724),(x,y+1.794,-2.017),.161,.086,IRON)
        if y!=ys:beam(m,(x,y,-3.724),(x,y-1.794,-2.017),.161,.086,IRON)
    for k in [-1,1]:
        for z in [-1.805,-2.485]:box(m,x+k*.147,(ys+ye)*.5,z,.097,ye-ys+.168,.091,0,IRON)
        n=round((ye-ys)/.654)
        for j in range(n):
            beam(m,(x+k*.147,lerp(ys,ye,j/n),-2.485+.68*(j%2)),(x+k*.147,lerp(ys,ye,(j+1)/n),-2.485+.68*((j+1)%2)),.048,.048,IRON)
    for y in np.arange(ys+1.913,ye-.983,4.176):
        spindle('Porcelain',x,y,[(-3.357,.031),(-2.891,.054),(-2.812,.106),(-2.746,.057),(-2.627,.119),(-2.497,.044)],8,key=IRON)
        beam(m,(x,y,-3.36),(x,y+1.662,-4.163),.047,.037,IRON)
        beam('Gunmetal',(x,y+.37,-2.424),(x,y+1.85,-3.426),.037,.041,IRON)
def platforms():
    group(D+'/13  Waverley · island platforms')
    tracks=[]
    for i,(pts,t) in ways.items():
        if t.get('railway')=='rail' and len(pts)>1:
            g=LineString(pts)
            if g.intersects(extent(-155,13,214,149)):tracks.append(g)
    # Accurate clearance envelope along the rail fan. Reduce the sharp tips of the islands.
    lines=unary_union(tracks)
    guard=lines.buffer(1.683,quad_segs=5)
    area=Polygon([(-108,39.8),(-69,36.883),(-24,30.042),(45.,26.85),(119.,20.891),(192.,18.26),(195.,137.321),(17.,135.274),(-21.,122.691),(-109.,104.882)])
    regions=area.difference(guard)
    for segment in segments(regions):
        if segment.area<85.:continue
        p=segment.buffer(-.829,quad_segs=4).buffer(.777,quad_segs=4).simplify(.093)
        for r in segments(p):
            triangulated('Tarmac dark',r,-9.352,WALL)
            for ring in [r.exterior]+list(r.interiors):
                for a,b in pairs(list(ring.coords)):
                    if dist(a,b)<.031:continue
                    t=Frame(a,b);inside=1 if r.contains(Point(t.p(t.L*.5,.167))) else -1
                    t.b('Base',t.L*.5,inside*.107,-10.068,t.L+.019,.216,1.329,WALL)
                    t.b('Granite',t.L*.5,inside*.172,-9.397,t.L+.079,.39,.149,TRIM)
                    if t.L<.297:continue
                    for d,w,z,col in [(.031,.124,-9.316,'White rail'),(.521,.124,-9.337,'Ochre paint'),(.781,.307,-9.351,'Tan paving')]:
                        t.b(col,t.L*.5,inside*d,z,t.L+.088,w,.019,TRIM)
    for y0,y1,x1,x2 in [(57.691,56.34,-64.,31.),(70.,70.8,-64.,31.),(97.481,100.196,-47.,-25.),(107.191,117.282,-61.,-.33)]:
        t=Frame((x1,y0),(x2,y1));u=t.u;v=t.v
        for x in np.arange(.99,t.L,7.757):
            p=t.p(x)
            if lines.distance(Point(p))<2.051:continue
            f=t.offset(x-.224,x+.224)
            f.b('Iron green',.224,0,-6.822,.177,.186,5.29,IRON)
            for sign in [-1.,1.]:
                a,b=f.p(.224,0,-6.043),f.p(.224,sign*1.736,-4.262)
                beam('Iron green',a,b,.11,.119,IRON)
                f.b('Warm',.224,.875*sign,-4.753,1.63,.116,.096,IRON)
        for sign in [-1.,1.]:
            for x in np.arange(.087,t.L,.533):
                top=-3.633+.018*sin(x*4)
                a=t.p(x,sign*2.001,top);b=t.p(min(x+.533,t.L),sign*2.001,top)
                p=t.p(x,0,-4.527);q=t.p(min(x+.533,t.L),0,-4.527)
                face('Leaded' if x%5<3.9 else 'Rail glass',[p,q,b,a],key=ROOF)
                beam('Zinc',p,a,.044,.037,ROOF)
            beam('Zinc',t.p(0,2.*sign,-3.671),t.p(t.L,2.*sign,-3.671),.126,.126,ROOF)
    # Luminaires, blue enamel platform boards, cabinets and island fences.
    for x in np.arange(-83.,187.,13.617):
        for y in (31.671,43.78,56.57,72.311,89.967,103.567,115.391,125.431):
            if not area.contains(Point(x,y)) or lines.distance(Point(x,y))<2.238:continue
            if y>65.1 and y<74.1 and 11.46<x<48.31:continue
            spindle('Iron green',x,y,[(-9.481,.121),(-9.236,.124),(-9.117,.061),(-5.321,.056)],8,key=IRON)
            box('Zinc',x,y,-5.251,1.279,.283,.088,0,IRON)
            box('Porcelain globe',x,y,-5.314,1.108,.223,.094,0,IRON)
            if int(x)%3:
                box('Blue enamel',x,y,-6.344,.103,1.231,.564,0,SHOP)
                f=Frame((x+.069,y-.576),(x+.069,y+.576))
                f.txt(str(1+round((y-31)/8)),.576,-6.338,.003,.616,'White','Sans',1.01,.002)
            if x<-12 or int(y)%2:continue
            box('Iron green',x,y,-8.687,1.219,.299,1.378,0,IRON)
def details():
    group(D+'/14  Droppers and points')
    for i,x in enumerate([-42.,-76.,-112.,-149.,-182.,-203.6]):
        a,b=sample(rail_s,x)+.879,sample(rail_n,x)-.736
        mid=[69.78,68.34,68.591,68.20,66.48,65.517][i]
        gantry(x,a,b,'Steel' if i%2 else 'Grey',(mid,))
    for i in range(32):
        x=rng.uniform(-205.,-78.67)
        y=rng.choice([sample(rail_s,x)+1.233,sample(rail_n,x)-1.247])
        box('Signal box',x,y,-9.838,.713,.422,1.69,.0,IRON)
        box('Ochre',x,y-.231,-9.441,.237,.026,.113,0.,IRON)
    for i,(pts,t) in ways.items():
        if t.get('railway')!='rail':continue
        for a,b in pairs(pts):
            if not (-218.<a[0]<61. and 15.<a[1]<146.):continue
            f=Frame(a,b)
            if f.L<1.:continue
            for x in np.arange(.361,f.L,5.67):
                f.cyl('Gunmetal',x,0.,-4.576,-3.948,.009,4,IRON)
                if x>3.99 and rng.random()<.153:
                    f.b('Ochre',x,.043,-10.171,.241,.408,.146,IRON)
            beam('Steel',f.p(0,0,-3.948),f.p(f.L,0,-3.948),.012,.012,IRON)
def build():
    rng.seed(1876)
    headwall();platforms();details();world.status()
