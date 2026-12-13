"""The long views down George IV Bridge and back towards the Grassmarket.

The ground below the bridge does not follow the bridge deck. The fall to
the Grassmarket is fitted from points on both sides of the square.
"""
from bowmasonry import *
from crossing import dome
T='24  South of the ridge'
data=json.loads((ROOT/'survey/gate.json').read_text())['ways']
lots={int(i):v for i,v in data.items() if 'building'in v[1]}
def westend(y):
    return sample([(-518.,-109.),(-483.,-107.),(-447.35,-102.34),(-410.6,-105.33),(-345.02,-109.34),
                   (-333.99,-110.04),(-308.92,-111.61),(-287.92,-112.93),(-267.4,-114.212)],y)
def bridge_z(x,y):
    if y>=-319.:return gz(x,y)
    z=sample([(-530.,25.909),(-490.,25.041),(-447.31,23.571),(-410.63,23.23),(-369.4,23.86),
              (-345.02,24.34),(-333.99,24.45),(-319.,24.652)],y)
    return z-.009*min(6.814,abs(x-westend(y)))
def values(i):
    p,_,h=data[str(i)]
    return [(a,b,z) for (a,b),z in zip(p,h)]
north,south=values(2956314)[::-1],values(2956313)
def grassz(x,y):
    def at(p):
        return sample([(a,b)for a,b,c in p],x),sample([(a,c)for a,b,c in p],x)
    y0,z0=at(south);y1,z1=at(north)
    v=clamp((y-y0)/max(5.,y1-y0),-.147,1.27)
    height=lerp(z0,z1,v)
    if x>-317.:height=lerp(height,vz(x,y),smoothstep((x+317.)/18.66))
    return height
def cow_z(x,y):
    return sample([(-272,9.89),(-250.,10.198),(-229.,10.799),(-210.207,11.24),(-189.,10.84),(-178.,10.711),
        (-146.278,10.48),(-113.163,10.245),(-93.018,10.01),(-68.,9.692),(-26.,9.604)],x)
def cow_y(x):
    return sample([(-267.,-285.224),(-252.82,-286.213),(-227.012,-294.823),(-210.207,-296.653),(-201.,-292.02),
           (-194.,-290.18),(-178.97,-287.86),(-162.,-285.5),(-146.28,-283.),(-125.64,-281.74),(-93.,-279.847),(-27.,-277.5)],x)
def cap(x,y,z):
    # Same limiter for detailed terrain and the less densely sampled terrain outside its edge.
    if y< -305 and -520<y and abs(x-westend(y))<16.781:z=min(z,bridge_z(x,y)-.649)
    if -303<y< -271 and -266<x< -35 and abs(y-cow_y(x))<8.:z=min(z,cow_z(x,y)-.42)
    if x<-263 and -343<y< -257 and x> -478 and abs(y-(-278.5+.157*(x+271)))<21.2:z=min(z,grassz(x,y)-.57)
    return z
def paving_limits(xx,yy,z):
    k=(((yy< -305)&(xx> -141)&(xx<-79)) | ((yy<-271)&(yy>-305)&(xx<-35)) | ((xx<-263)&(yy<-253)&(yy>-344)))
    z[k]=np.asarray([cap(x,y,t) for x,y,t in zip(xx[k],yy[k],z[k])])
    k=(xx<-85)&(xx>-106.7)&(yy< -194.)&(yy>-209.439)
    z[k]=np.minimum(21.86,z[k])
def bridge_road():
    group(T+'/01  The lower street and bridge')
    p=[(westend(y),y)for y in np.arange(-320.2,-495.1,-1.9)]
    a=LineString(p)
    zone=a.buffer(11.851,cap_style=2)
    u=a.buffer(6.08,cap_style=2)
    paving(u,'Asphalt',bridge_z,1.543,k='Southbound',side=True)
    paving(zone.difference(u),'Walk',lambda x,y:bridge_z(x,y)+.131,1.874,k='Pavements',side=True)
    for j,(p,q) in enumerate(pairs(p)):
        f=Frame(p,q)
        for sign in (-1.,1.):
            for s,m,w,h in [(6.187,'Kerb',.207,.058),(5.581,'Old lines',.066,.008),(5.707,'Old lines',.066,.009)]:
                if -426<f.y< -399 and sign<0:continue
                a,b=f.p(0,s*sign),f.p(f.L,s*sign)
                beam(m,xyz(a,bridge_z(*a)+h),xyz(b,bridge_z(*b)+h),w,.166 if m=='Kerb' else .013,TRIM)
        if j%4==1:
            a,b=f.p(0),f.p(f.L)
            beam('White paint',xyz(a,bridge_z(*a)+.017),xyz(b,bridge_z(*b)+.012),.112,.024,TRIM)
    # Recess the Cowgate road considerably below the deck. The barrel is in libraries.py.
    p=[(x,cow_y(x))for x in np.arange(-266.,-52.,1.294)]
    a=LineString(p)
    paving(a.buffer(4.979,cap_style=2).difference(a.buffer(3.118,cap_style=2)),'Walk',lambda x,y:cow_z(x,y)+.417,1.172,k='Cowgate bedding',side=True)
    paving(a.buffer(3.143,cap_style=2),'Asphalt',lambda x,y:cow_z(x,y)+.317,1.12,k='Cowgate',side=True)
    # Break the paving at the kerb line for the footway.
    for j in range(2):
        q=Frame((-125.04+j*23.014,-285.78),(-125.67+j*23.014,-274.97))
        for sign in [-1,1]:
            x,y=q.p(q.L*.5+sign*4.13,.947)
            wall_lamp(q,q.L*.5+sign*4.191,14.368,.891,.553)
def grassmarket():
    group(T+'/02  Foot of the West Bow')
    a,b=[data[str(i)][0] for i in [2956313,2956314]]
    p=Polygon(a+b).buffer(0)
    mask=road.buffer(.116)
    v=unary_union([LineString(a).buffer(3.571),LineString(b).buffer(2.97)])
    v=v.intersection(extent(-464.,-361.,-266.51,-239.))
    p=p.buffer(9.61).intersection(extent(-462.,-372.,-265.742,-236.))
    paving(p.difference(mask).difference(v),'Flagstone',lambda x,y:grassz(x,y)+.125,1.471,k='The old market',side=True)
    paving(v.difference(mask),'Setts',grassz,1.431,k='Heap of stone',side=True)
    for row in (a,b):
        for p,q in pairs(row):
            f=Frame(p,q)
            if f.x< -431 or f.x> -285:continue
            for x in np.arange(.861,f.L,2.076):
                u,v=f.p(x,3.799);z=grassz(u,v)
                spindle('Cast',u,v,[(z-.116,.073),(z+.726,.057),(z+.824,.103),(z+.883,.097)],8,key=IRON)
    for j,x in enumerate(np.arange(-428.,-276.,11.98)):
        y=-279.217+.157*(x+271)
        if j%2:y-=1.466
        z=grassz(x,y)
        spindle('Cast',x,y,[(z-.413,.161),(z+.36,.178),(z+.84,.116),(z+4.292,.056),
                 (z+4.386,.128),(z+4.576,.097)],10,key=IRON)
        spindle('Gas',x,y,[(z+4.568,.223),(z+5.211,.331)],6,key=IRON)
        spindle('Cast',x,y,[(z+5.192,.419),(z+5.267,.381),(z+5.491,.065)],6,key=IRON)
        if j%3!=2:
            for side in (-1,1):
                a=x+side*2.684;b=y-1.3
                z0=grassz(a,b)+.144
                spindle('Wood',a,b,[(z0,.043),(z0+3.083,.04)],6,key=TRIM)
                spindle(['Putty','Cream','Whitewash'],a,b,[(z0+2.131,1.943),(z0+2.437,1.926),(z0+2.621,1.141),
                                             (z0+3.073,.021)],8,key=TRIM)
                for u,v in [(-.714,.653),(.789,.646),(-.427,-.868)]:
                    spindle('Wood',a+u,b+v,[(z0,.077),(z0+.684,.057),(z0+.699,.38),(z0+.758,.392)],7,key=SHOP)
def masonry(f,b,e,m,hero=False,trade=None):
    # These elevations are compact enough to retain in 360-degree views.
    c=f.L;step=f.L/max(1,round(f.L/2.98));n=round(c/step)
    y=f.p(.5*f.L)[1]
    low=b+3.781 if hero else b
    h=max(1,round((e-low)/3.486));s=(e-low)/h
    f.pane(m,0,c,min(b-8.,5.631),e,0.,WALL)
    for j in range(h):
        z=e-(j+.807)*s
        for k in range(n):
            q=(k+.5)*step;w=min(step*.446,1.189)
            f.pane('Band',q-w*.5-.091,q+w*.5+.091,z-.094,z+s*.578+.071,.026,TRIM)
            f.pane(wglass(.064),q-w*.5,q+w*.5,z,z+s*.577,.049,GLASS)
            f.pane('Sash B',q-w*.5,q+w*.5,z+s*.311,z+s*.325,.074,TRIM)
            if hero and k%2:
                f.pane('Sash B',q-.027,q+.027,z,z+s*.571,.067,TRIM)
            if hero:f.b('Pallor',q,.071,z-.081,w+.177,.203,.123,TRIM)
    if trade and e-b>6.:
        a=rng.choice(['Forest','Sash black','Charcoal','Oxblood','Petrol','Indigo','Wood'])
        f.b(a,c*.5,.093,b+1.563,c,.238,4.421,SHOP)
        n=max(1,round(c/2.057))
        for i in range(n):
            u=(i+.5)*c/n;w=c/n
            f.pane('Pane warm' if i%3 else 'Pane grey',u-w*.408,u+w*.408,b+.535,b+2.981,.226,GLASS)
            if i==1 or n<2:
                f.b(a,u,.243,b+1.448,w*.48,.166,2.918,SHOP)
                f.pane('Pane grey',u-w*.177,u+w*.177,b+.79,b+2.636,.333,GLASS)
            else:
                f.pane(a,u-w*.401,u+w*.401,b+2.437,b+2.528,.282,TRIM)
                if n<10:f.b('Warm',u,.276,b+2.223,.196,.062,.128,INT)
        if trade!=' ':
            f.txt(trade,c*.5,b+3.362,.25,.317,'Cream','Roman',c-.411)
        ledge(f,b+3.664,a,.33,.121)
    if hero:
        ledge(f,e-.291,'Band',.391,.376)
        ledge(f,b+4.01,'Band',.191,.187)
        pipework(f,.121,b-.316,e-.118)
    elif f.L>4:f.b('Band',c*.5,.038,e-.136,c,.186,.221,TRIM)
def row_context(covered):
    buildings={
        42920951:'P H A R M A C Y',42934944:'GEORGE  IV  BRIDGE',42861300:'THE  FRANKENSTEIN',
        286472852:' ',42861305:' ',300162510:' ',300162508:' ',42861302:' ',
        285240605:' ',285240606:' ',285240607:' ',188191411:' ',285240598:' ',
        42969083:' ',42969084:' ',42969085:' ',42969086:' ',42969087:' ',
    }
    count=0
    for i,(ps,t,z) in lots.items():
        if i in covered or i in (42861308,42580755,1593033377):continue
        g=Polygon(ps).buffer(0).simplify(.511)
        if g.is_empty or g.geom_type!='Polygon':continue
        x,y=g.centroid.coords[0]
        if y> -227 and x>-302 or x> -31 or y<-531:continue
        if x<-419 or x<-185 and y< -365:continue
        if g.area<26 or (g.area<97 and y< -361 and not -165<x< -64):continue
        g=orient(g)
        ground,mid,top,cap0,spire=z
        if mid-ground<4 and g.area<70:continue
        if count%12==0:group(T+'/03  Flanking streets/Range %02d'%(count//12+1))
        count+=1
        near=(abs(x-westend(y))<31. and y<-283.)
        grass=x<-232. and y>-329
        crest=near or grass
        b=bridge_z(x,y) if near else grassz(x,y) if grass and x< -278 else ground
        e=max(b+5.636,min(mid-.676,top-1.743))
        height=clamp(cap0-e,.791,4.447)
        m=rng.choice(['Stuart','Royal','Whinstone','Silver','Smoke','Ashlar','North','Pale'])
        faces=[]
        for a,v in cycle(polyps(g)):
            if dist(a,v)<.193:continue
            f=Frame(a,v)
            u,d=f.p(f.L*.5)
            front=(near and abs(u-westend(d))<15 and (u-westend(d))*f.v<-.751) or (
                 grass and (d+281+.157*(-u-267))*f.u>1.56 and abs(d+281+.157*(-u-267))<24.6)
            faces.append((f.L*(2 if front else 1),f))
            if f.L<2.341:
                f.pane(m,0,f.L,1.895,e,0.,WALL)
                continue
            at=bridge_z(u,d)+.119 if near else grassz(u,d)+.084 if grass else ground
            if near and d>-335 and not front:at=ground
            if not front and not crest and g.area<142 and f.L<8:
                f.pane(m,0,f.L,3.205,e,0.,WALL)
                continue
            masonry(f,min(at,e-3.51),e,m,front and f.L>3.25,buildings.get(i) if front else None)
        if not faces:continue
        q=max(faces,key=lambda r:r[0])[1]
        triangulated('Roof',g,e-.058,key=ROOF)
        if g.area>58:
            dep=min(g.area/q.L,14.12)
            pitch(q,e,dep,height,'Roof',m,True)
            if q.L>5.6:
                for s in np.arange(.971,q.L-.331,8.683):
                    a,b=q.p(s,-dep*.561)
                    box('Smoke',a,b,e+height,1.521,.767,4.118,q.a+pi*.5,CHIM)
                    box('Band',a,b,e+height+1.972,1.677,.872,.339,q.a+pi*.5,CHIM)
                    for j in [-1,0,1]:
                        spindle('Pot',a+j*.136,b+j*.343,[(e+height+2.1,.122),(e+height+2.639,.144)],7,key=CHIM)
    world.prop['South approach buildings']=count+3
def kirk():
    group(T+'/04  Augustine United Church')
    x=-95.015;y=-353.461;a=.051
    f=frame_at(-97.347,-353.638,-pi*.5+a,16.651)
    z=24.385
    f.b('Smoke',8.312,-12.834,26.063,16.862,25.621,21.519,WALL)
    pitch(f,35.708,24.721,4.301,'Blue slate','Stuart',True)
    for u in (2.474,14.294):
        for level in (25.055,29.873):
            ironlight(f,u,level+2.512,level,1.002,'Sash dark','Band','Pane chapel')
        for k in [-1.694,1.694]:
            pilaster(f,u+k,z,35.898,.643,.462,'Band')
    q=f.offset(4.977,11.796,1.337);u=q.L*.5
    q.b('Whinstone',u,-3.194,34.731,6.912,6.571,21.727,WALL)
    ironlight(q,u,26.583,24.474,1.454,'Iron','Band','Cavity')
    for i in [0,1,2]:
        ironlight(q,u+(i-1)*1.137,33.294,30.492,.53,'Iron dark','Coping','Pane chapel')
    arch(q,u,33.323,1.947,.41,.421,'Band')
    for j in range(4):
        h=a+pi*.5*j
        p=frame_at(x+sin(h)*3.48,y-cos(h)*3.484,h,6.87)
        for i in (-1.,1.):
            d=3.42+i*1.249
            ironlight(p,d,42.722,38.136,.791,'Iron dark','Coping','Coal')
            for k in range(8):p.b('Iron',d,.181,38.367+k*.553,1.531,.127,.152,ORN)
        for hi in [36.621,37.547,44.848,45.776]:cornice(p,hi,.517,.473,'Band')
        pilaster(p,.238,35.812,45.357,.521,.462,'Whinstone')
        pinnacle(*p.p(.074,.121),45.807,3.162,.512,'Band',True)
    for k,(lo,hi,r) in enumerate([(45.727,50.991,2.062),(51.493,54.614,1.378),(55.286,57.614,.915)]):
        spindle('Smoke',x,y,[(lo-.787,r*.847),(lo,r),(hi,r*.761),(hi+.258,r*1.184)],8,key=ROOF)
        for u,v in circle(8):
            spindle('Royal',x+r*u,y+r*v,[(lo,.151),(hi,.124),(hi+.341,.203)],8,key=ORN)
        dome((x,y),hi+.348,r*1.154,1.324,'Band',12,.44)
    finial((x,y,58.748),1.729,'Brass')
    group(T+'/05  Chambers Street and the end of the view')
    f=frame_at(-94.486,-498.937,pi+.084,19.277)
    f.b('Whinstone',9.638,-11.361,30.667,19.641,23.288,15.829,WALL)
    gable(f,9.638,37.914,19.683,8.841,'Smoke',.687,'peak',.21,'Band',False,True)
    pitch(f,37.927,24.,8.416,'Blue slate','Whinstone',False)
    gothic(f,9.638,27.897,8.206,15.316,.341,5)
    for u in [.851,3.731,15.455,18.746]:
        pilaster(f,u,25.532,38.643,.839,.893,'Band')
        pinnacle(*f.p(u,.493),38.456,4.891,.712,'Sill')
    g=Polygon(lots[1593033377][0]).buffer(0).simplify(.61)
    for a,b in cycle(polyps(orient(g))):
        if dist(a,b)<.12:continue
        f=Frame(a,b);f.pane('Dressed',0,f.L,14.861,42.459,0.,WALL)
        if f.L>2.:
            f.pane('Pane blue',0,f.L,36.579,37.786,.014,GLASS)
            ledge(f,41.87,'Sill',.339,.382)
    x,y=-86.47,-427.65
    spindle('Dressed',x,y,[(20.317,6.42),(38.338,6.42),(38.346,6.51),(42.511,6.51),(42.656,6.72)],40,key=WALL)
    for i in range(16):
        u,v=cos(i*.393),sin(i*.393)
        f=frame_at(x+6.486*u,y+6.486*v,pi*.5+i*.393,2.586)
        f.pane('Pane grey',0,f.L,36.654,37.876,.041,GLASS)
    triangulated('Roof',g,42.361,key=ROOF)
def build(covered=()):
    rng.seed(1869)
    bridge_road()
    grassmarket()
    row_context(covered)
    kirk()
    world.status()
