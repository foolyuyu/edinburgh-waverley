"""India Buildings, the southern shops, West Bow gables and the carved well."""
from bowmasonry import *
from terrace import terrace_table
from furnishings import festoons
from promenade import incline
from math import atan2
S='21  West Bow'
sites={42967587,642262947,642262948,42967588,42967589,42967591,285089627,42967607,
       285089634,42967598,285089618,42967597,285089619,285089621,
       286277046,285021814,285021803,42969080,285021818,285021801}

def split_gable(f,lo,h,a,b,twins=True,m='Ashlar',style='step'):
    g=f.offset(a,b);L=g.L
    gable(g,L*.5,lo,L,h,m,.617,style,.156,'Sill',False,True)
    for k in [-1,1]if twins else [0]:
        x=L*(.5+.117*k)
        window(g.offset(0,L,.176),x,lo+.196,min(.911,L*.181),min(1.84,h*.473),
               'Sash B','Sill',2,0,1,False,lit=.11)

def stone_bay(f,x,z0,z1,w,m='Stuart',levels=2):
    # Splayed upper turret window. A stack of progressively corbelled plinths carries the bay.
    shape=[(-.5,0.),(-.294,.763),(.294,.763),(.5,0.)]
    def pts(scale=1.):
        return [f.p(x+w*a*scale,b*scale) for a,b in shape]
    for j in range(5):
        slab('Band',pts(.611+j*.082),z0-.48+j*.097,z0-.37+j*.097,TRIM)
    for i,(a,b) in enumerate(pairs(pts())):
        g=Frame(a,b)
        n=2 if i==1 else 1
        sh=(z1-z0)/levels
        ops=[]
        for j in range(levels):
            for k in range(n):
                ops.append(((k+.5)*g.L/n,z0+(j+.183)*sh,.718*g.L/n,sh*.722))
        pierce(g,ops,z0,z1,m,2,'Sash B','Sill',1,1,.124)
        for j in range(levels+1):ledge(g,z0+j*sh-.033,'Coping',.158,.197)
    slab('Leaded',pts(1.04),z1,z1+.186,TRIM)
    pediment(f.offset(0,f.L,.719),x,z1+.192,w*.631,.659,'Band',.199)
    finial(f.p(x,.727,z1+.87),.409,'Band')
def floret(f,x,z,w,stone='Band'):
    for u in [-.326,.326]:
        c=x+w*u
        for j in range(3):
            v=.163*(j+1)
            f.b(stone,c,.108,z+.081+j*.056,.034+v*.081,.163,.237-j*.033,ORN)
            for a in (-1.,1.):
                f.line(stone,c,z+.02,c+a*(.094+.031*j),z+.061+j*.079,.189,.066,.049,ORN)
    g=f.offset(0,f.L,.092)
    scallop(g,x,z+.204,.151,.113,5,stone,True)
    finial(f.p(x,.143,z+.261),.309,'Band')
    for a in [-1.,1.]:
        f.line(stone,x,z+.353,x+a*w*.41,z+.023,.136,.129,.091,ORN)
        f.b(stone,x+a*w*.466,.08,z+.063,.091,.211,.168,ORN)

def compressed_arc(f,x,z,r,rise,band,m='Band',d=.133,gl='Pane pale',bars=0):
    # A shallow segmental head has a deliberately different profile to the semicircles opposite.
    archfill(f,x,z,r,.034,gl,rise/r)
    arch(f,x,z,r,band,d,m,rise/r,13,False,-.103,True)
    arch(f,x,z,r+band*.972,.068,d+.037,'Sill',rise/r,13,False,-.047,False)
    for i in range(1,bars+1):
        a=-1+2*i/(bars+1)
        dz=rise*sqrt(1.-a*a)
        f.b('Sash dark',x+r*a,.083,z+dz*.5,.038,.047,dz,TIMBER)
def india_window(f,x,b,h,w,level):
    if level==1:
        r=w*.5
        f.pane('Pane grey',x-r,x+r,b,b+h,.037,GLASS)
        sashes(f,x,b,w,h,.057,'Sash B',1,None,1,.181)
        for a in [-1.,1.]:f.b('Coping',x+a*(r+.082),.063,b+h*.5,.172,.169,h+.024,TRIM)
        ledge(f,b-.064,'Band',.239,.153,x-r-.196,x+r+.196)
        compressed_arc(f,x,b+h,r,.269,.239,'Band',.163,'Pane grey',0)
    else:
        window(f,x,b,w,h,'Sash B','Band',1,2,1,False)
        ledge(f,b+h+.217,'Sand',.283,.177,x-w*.5-.317,x+w*.5+.317,2)
        floret(f,x,b+h+.296,w+.372,'Band')
def india_floor(f,z0,t,n,shop,m='Sand',paint='Forest',deep=1):
    x=f.L*.5;z=bfoot(*f.p(x))+.063
    head=t-.944
    for i in range(n):
        g=f.offset(i*f.L/n,(i+1)*f.L/n)
        u=g.L*.5;r=min(1.114,u-.342)
        b=bfoot(*g.p(u))+.076;h=head-.46
        cutround(g,u,r,b-1.821,h,t,m,-.433,.416)
        arch(g,u,h,r,.174,.127,'Band',.416/r,13,False,-.068,True)
        lightfan(g,u,h,r,-.204,paint,'Pane',.413,4)
        for a in [-1.,1.]:
            d=u+(r+.097)*a
            g.b('Band',d,-.121,(b+h)*.5,.189,.439,h-b+.063,TRIM)
            for k in range(7):
                g.b(m,d,.024,b+(k+.51)*(h-b)/7,.21,.129,(h-b)/7-.023,TRIM)
        g.b('Base',u,-.096,b-.717,r*2+.022,.179,1.563,SHOP)
        if i==0:
            q=g.offset(u-r,u+r,-.21)
            q.b(paint,r,-.116,(b+h)*.5,2*r,.267,h-b+.067,SHOP)
            for k in (-1.,1.):
                xx=r+k*r*.491
                q.pane('Pane grey',xx-.349*r,xx+.349*r,b+.883,h-.493,.027,GLASS)
                q.ring(paint,xx,b+.518,.039,.739*r,.592,.049,.065,SHOP)
                q.b('Brass',xx-k*.326*r,.072,b+1.284,.045,.056,.517,SHOP)
            q.b('Sill',r,.15,b+.071,2*r,.626,.167,TRIM)
        else:
            q=g.offset(0,g.L,-.237)
            shop_room(q,u-r,u+r,b,h-.125,'cafe' if deep else 'gallery',True,2.149,1,shop)
            q.b(paint,u,.029,b+.297,r*2,.178,.616,SHOP)
            q.pane('Shop glass',u-r,u+r,b+.586,h,.038,GLASS)
            q.b(paint,u,.047,h-.617,2*r,.109,.093,SHOP)
            q.b(paint,u,.049,h-.279,.051,.075,.576,SHOP)
            q.b('Sill',u,.162,b+.641,r*2+.081,.429,.112,TRIM)
    f.b(paint,x,.073,t-.423,f.L,.236,.662,SHOP)
    f.txt(shop,x,t-.456,.199,.354,'Gilt' if paint!='Bow blue' else 'White','Roman',f.L-.831)
    for i in range(max(1,round(f.L/2.18))):spot(f,f.L*(i+.5)/max(1,round(f.L/2.18)),t-.043)
    ledge(f,t-.062,'Band',.261,.214)

def india():
    group(S+'/01  India Buildings/01  Commons Club')
    frames=backing(42967587,[8,9,10,11,12],24.081,42.445,46.497,'Sand',True,[0,1,4],[5,6])
    f=Frame(frames[8].p(0),frames[12].p(frames[12].L))
    t=29.21;e=42.409
    india_floor(f,24.261,t,5,'T H E   C O M M O N S   C L U B','Royal','Charcoal')
    f.pane('Sand',0,f.L,t-.042,e,0,WALL)
    for j in range(5):
        x=f.L*(j+.5)/5
        india_window(f,x,t+.931,2.987,1.627,1)
        india_window(f,x,35.606,2.727,1.484,2)
        dormer(f,x,40.124,2.125,2.114,.073,'Ashlar','peak','Sash B',2,3.587)
        finial(f.p(x,-.037,43.533),.481,'Coping')
    for h in [29.201,34.271,39.828]:cornice(f,h,.378,.341,'Band',h==34.271)
    for i in range(28):
        x=(i+.5)*f.L/28.
        f.b('Stuart',x,.097,33.922,.257,.299,.387,TRIM)
        f.b('Band',x,.024,33.773,.182,.28,.196,TRIM)
    a,b=f.p(0),f.p(f.L)
    for c in [a,b]:chimney(*c,46.306,f.a+.5*pi,2.113,.782,6.384,5,'Royal')
    for u in [.13,f.L-.164]:pipework(f,u,23.281,e,.198,.067,'Pipe')
    group(S+'/01  India Buildings/02  Victorian tower')
    frames=backing(642262947,[2,3,4],23.731,43.022,46.617,'Ashlar',True,[0,1,6,7],[5])
    f=Frame(frames[2].p(0),frames[4].p(0));L=f.L;u=L*.5
    f.b('Whinstone',u,-1.923,38.088,L,4.078,26.386,WALL)
    g=f.offset(-.065,L+.051,.116)
    banded(g,23.155,32.417,'Ashlar',.423,1.416,.148)
    g.pane('Stuart',0,g.L,32.368,50.76,.0,WALL)
    z=bfoot(*f.p(u))+.314
    steps_to(g,u,z,3.295,.417,3)
    door(g.offset(0,g.L,.184),u,z,2.721,3.761,'Charcoal','Band',True,'',.092)
    g.b('Charcoal',u,.327,z+3.531,2.611,.174,.683,SHOP)
    g.txt('V I R G I N   H O T E L S',u,z+3.532,.424,.187,'Cream','Roman',2.36)
    for a in [.461,L-.468]:
        wall_lamp(g,a,27.172,.978,.764)
        pilaster(g,a,28.111,32.457,.546,.322,'Stuart')
    for sign in [-1.,1.]:window(g.offset(0,g.L,.157),u+sign*.448,29.193,.806,1.854,'Sash B','Sill',1,0,1,False)
    arch(g,u,30.973,1.484,.297,.329,'Band',.407,15,True,-.126)
    for v in [33.754,38.379]:
        for a in [-1,0,1]:
            for k in [0,1]:
                window(g,u+a*.931,v+k*1.697,.835,1.461,'Sash B','Band',1,0,1,False)
        ledge(g,v-.161,'Band',.413,.312,.589,L-.617,2)
    for a in [-1.,1.]:
        pilaster(g,u+1.687*a,32.059,42.294,.274,.179,'Coping')
        window(g,u+a*.786,44.596,.876,1.246,'Sash','Band',2,0,1,False)
    for h in [32.122,38.137,42.041,48.733,50.894]:cornice(g,h,.436,.404,'Band',True)
    for j in range(5):
        x=L*(j+.5)/5
        g.b('Coping',x,.042,51.279,.821,.477,.814,ORN)
        g.b('Band',x,.063,51.691,.756,.589,.106,ORN)
    # Two unequal bartizans. The western one turns to a square watch room at its head.
    for j,a in enumerate([.029,L-.092]):
        x,y=g.p(a,.062)
        for k in range(8):
            d=.208+k*.103
            spindle('Coping' if k%2==0 else 'Stuart',x,y,
                    [(44.123+k*.211,d-.052),(44.251+k*.211,d+.04),(44.329+k*.211,d+.056)],14,key=TRIM)
        if j:
            spindle('Band',x,y,[(45.687,.958),(47.628,.953),(48.017,1.035),(48.214,1.067)],16,key=TRIM)
            cap=frame_at(x,y,g.a,2.088)
            cap.b('Royal',1.044,-.358,51.038,2.119,2.162,5.782,ORN)
            for q in range(4):
                ang=g.a+q*pi/2
                b0=frame_at(x+1.088*sin(ang)-.358*sin(g.a),y-1.088*cos(ang)+.358*cos(g.a),ang,2.203)
                window(b0,b0.L*.5,50.105,.534,1.152,'Sash B','Band',1,0,1,False)
                for h in [48.347,53.338,53.852]:ledge(b0,h,'Band',.197,.237)
        else:
            spindle('Ashlar',x,y,[(45.683,.958),(48.502,.997),(48.716,1.127),(48.979,1.116)],16,key=ORN)
            for p,q in circle(10):box('Band',x+p*.922,y+q*.922,49.266,.353,.33,.713,atan2(q,p),ORN)
            cone(x,y,49.022,.972,1.839,'Blue slate',12)
    scallop(g,u,47.251,.779,.173,7,'Band')
    g.b('Coping',u,.179,47.444,.837,.239,.964,ORN)
    g.txt('1 8 6 4',u,47.742,.314,.181,'Gilt','Roman',.721)
    group(S+'/01  India Buildings/03  The curve')
    # Two adjacent three-bay fronts, one taller than the next.
    f=frames[4]
    frames2=backing(642262948,[1,2,3,4],23.332,39.988,43.118,'Sand',True,[0,5],[6])
    fs=[(f,41.973,'STRATHBERRY','Bow blue'),(Frame(frames2[1].p(0),frames2[4].p(0)),39.172,'BLANK STREET','Forest')]
    for j,(t,e,word,ink) in enumerate(fs):
        b=bfoot(*t.p(t.L*.5));z=28.412-.483*j
        india_floor(t,b,z,3,word,'Sand' if j else 'Bow blue',ink,j)
        t.pane('Royal',0,t.L,z-.052,e,.0,WALL)
        for i in range(3):
            u=(i+.5)*t.L/3.
            india_window(t,u,z+.751,2.337,1.257,1)
            india_window(t,u,z+5.088,2.347,1.236,2)
            if not j:
                india_window(t,u,z+9.242,2.082,1.216,2)
                if i!=1:gable(t,u,e-.693,t.L*.433,2.719,'Sand',.439,'peak',.141,'Band',True,True)
            elif i!=1:dormer(t,u,e-.993,2.126,1.957,.057,'Sand','peak','Sash B',2,3.086)
        for h in [z+3.983,z+8.03,e-.203]:
            ledge(t,h,'Band',.483 if h==z+3.983 else .168,.291)
        for u in np.linspace(.516,t.L-.516,4):
            for a in range(3):t.b('Coping',u,.117,z+3.576+.113*a,.2+.047*a,.315+.11*a,.139,ORN)
        pipework(t,.143,b-.249,e,.144,.072,'Tarnish')
    g=frames2[4]
    g.b('Ashlar',g.L*.5,.141,30.917,g.L,.662,22.647,WALL)
    stone_bay(g.offset(0,g.L,.478),g.L*.5,28.558,39.64,g.L*.98,'Ashlar',3)
    door(g.offset(0,g.L,.488),g.L*.5,22.818,1.955,3.793,'Bow ink','Sill')
    gable(g,g.L*.5,40.524,g.L,3.316,'Sand',.631,'peak',.351,'Band',True,True)
    group(S+'/01  India Buildings/04  Baroque oriel')
    frames=backing(42967588,[0,1],22.605,36.888,40.786,'Ashlar',True,[4],[2])
    f=Frame(frames[0].p(0),frames[1].p(frames[1].L));u=f.L*.5
    india_floor(f,22.364,27.152,3,'K N O O P S','Sand','Sash black')
    pierce(f,[(x,z,1.233,2.212)for x in [1.231,8.688]for z in (27.981,31.492,34.189)],27.105,36.947,'Sand',2,
           'Sash B','Band',1,3,.22)
    stone_bay(f,u,27.67,36.799,4.392,'Sand',3)
    for h in [27.317,31.078,36.811]:cornice(f,h,.279,.341,'Band',False)
    gable(f,u,36.817,6.059,5.881,'Sand',.624,'step',.14,'Band',True,True)
    for x in [1.286,8.619]:dormer(f,x,36.711,1.764,2.149,-.116,'Ashlar','peak','Sash',2)
    pipework(f,.134,21.82,36.881)

def scrollgable(f,x,z,w,rise,m='Stuart',eyes=False):
    # Curvilinear gable profile. The red house and Bertie's have different shoulders.
    data=[(.5,0),(.471,.027),(.436,.109),(.407,.204),(.392,.316),(.37,.419),(.339,.473),
          (.301,.493),(.295,.611),(.273,.728),(.236,.835),(.184,.914),(.111,.966),(.078,1.)]
    if not eyes:data=[(.5,0),(.481,.015),(.467,.061),(.46,.162),(.423,.205),(.397,.243),(.361,.322),
          (.341,.45),(.333,.567),(.297,.576),(.263,.636),(.236,.761),(.205,.841),(.107,.949),(.076,1)]
    p=[(x-w*a,z+b*rise) for a,b in data]
    edge=p+[(2*x-u,v) for u,v in p[::-1]]
    f.panel(m,[(x-.5*w,z-.261),(x+.5*w,z-.261)]+edge[::-1],-.692,.093,ROOF)
    for (a,b),(c,d) in pairs(edge):
        f.line('Band',a,b,c,d,-.202,.711,.128,ROOF)
        f.line('Sill',a,b+.061,c,d+.061,-.196,.831,.071,ROOF)
    for v in (-1.,1.):
        if eyes:scallop(f,x+.086*w*v,z+.524*rise,.228,.214,4,'Band',True)
        else:finial(f.p(x+.462*w*v,-.109,z+.112*rise),.863,'Sill')
    chimney(*f.p(x,-.423),z+rise+.746,f.a,1.138,.818,1.53,2,m)
def music():
    group(S+'/02  Music rooms/01  A narrow front with a curved pediment')
    frames=backing(42967589,[0,1,2,3,4],20.964,32.392,35.914,'Whinstone',True,[5,6],[7])
    f=frames[2];L=f.L;c=L*.5
    z=bfoot(*f.p(c));h=z+3.733;t=34.377
    cutround(f,c,1.746,z-2.56,h,t,'Stuart',-1.036)
    for r,d in [(1.743,.083),(1.859,.164),(1.987,.091)]:
        arch(f,c,h,r,.115,d,'Band',1.,22,False,-.138,False)
        for a in (-1.,1.):f.b('Band',c+a*(r+.068),-.057,(h+z)*.5,.131,d+.276,h-z+.058,TRIM)
    archfill(f,c,h,1.721,-.559,'Sash black')
    g=f.offset(0,L,-.853)
    g.b('Blue box',c,-.087,(z+h)*.5,3.401,.292,h-z+.021,SHOP)
    for a in [-1.,1.]:
        x=c+.671*a
        g.pane('Pane warm',x-.586,x+.586,z+.472,h-.443,.077,GLASS)
        g.ring('Bow ink',x,(h+z)*.5,.131,1.314,h-z-.311,.066,.074,SHOP)
        g.b('Stainless',x-.421*a,.144,z+1.134,.063,.078,.436,SHOP)
    f.b('Granite',c,-.303,z-.066,3.548,1.788,.227,TRIM)
    f.b('Charcoal',c,-.273,h-.093,3.467,.514,.981,SHOP)
    f.txt('BERTIE’S',c,h+.203,.024,.722,'Bow red','Sans',3.129,.077)
    f.txt('P R O P E R   F I S H   &   C H I P S',c,h-.319,.046,.168,'Mantle light','Sans',3.136,.021)
    for a in [-1,1]:
        x=c+a*2.926
        f.b('Charcoal',x,.109,z+1.44,.644,.096,1.219,SHOP)
        f.ring('Gilt',x,z+1.44,.172,.588,1.143,.022,.025,SHOP)
        for j,k in enumerate(['BERTIE’S','SEAFOOD','•','LUNCH','& DINNER','•','EDINBURGH']):
            f.txt(k,x,z+1.913-.141*j,.189,.072 if j else .117,'White','Roman',.536)
        wall_lamp(f,x,h-.333,.427,.481)
        b=Frame(f.p(x,.124),f.p(x,1.033))
        b.b('Bone white',b.L*.5,0,28.494,b.L,.079,3.123,SHOP)
        for v in [b,Frame(b.p(b.L),b.p(0.))]:
            for j,ch in enumerate('BERTIE’S'):
                v.txt(ch,v.L*.47,29.777-j*.367,.049,.418,'Bow red','Sans',.678)
        for t0 in [26.884,30.108]:b.b('Black',b.L*.5,.013,t0,b.L+.088,.07,.038,IRON)
    worn_stones(f,z,t,.541,-1,'Sill')
    worn_stones(f,z,t,.541,1,'Sill')
    for x in [-1.166,-.391,.391,1.166]:
        window(f,c+x,27.307,.739,2.707,'Charcoal','Sill',1,0,1,False)
    ledge(f,30.382,'Band',.417,.447,c-1.986,c+1.986,2)
    ledge(f,27.189,'Sill',.391,.222,c-1.974,c+1.974)
    for i in range(3):trough(f,c+(i-1)*1.194,27.234,1.186,i)
    scrollgable(f,c,t-.128,L,4.638,'Stuart')
    f.b('Shadows',c,.106,32.815,2.587,.129,3.041,GLASS)
    for y in np.arange(31.426,34.274,.083):
        f.b('Sash dark',c,.169,y,2.471,.088,.044,TIMBER)
    f.ring('Band',c,32.795,.171,2.988,3.289,.194,.232,TRIM)
    for x in [c-.435,c+.435]:f.b('Band',x,.233,32.822,.111,.096,2.973,TIMBER)
    for q in [frames[1],frames[3]]:
        q.pane('Whinstone',0,q.L,18.734,t,0.,WALL)
        worn_stones(q,21.137,t,.416,-1)
    for j in [0,4]:
        a=frames[j]
        b=bfoot(*a.p(a.L*.5))+.071
        pierce(a,[(a.L*.5,27.219,1.76,2.709)],24.91,32.418,'Stuart',2,'Sash B','Band',2,3,.167)
        m='Forest' if j==0 else 'Grape'
        threshold(a,b,bfoot)
        shopfront(a,b,25.071,'FINNEGAN’S WAKE' if not j else 'THE   LIQUID   ROOM',m,'Cream' if j else 'Gilt',
                  'bar' if not j else 'gallery',1 if j else 0,True,False,'IRISH PUB' if not j else 'LIVE|MUSIC')
        cornice(a,32.363,.471,.344,'Band',True)
        for k in [-1,1]:
            xx=a.L*(.5+.341*k)
            finial(a.p(xx,.128,32.469),1.454,'Sill')
            # A pair of scrolls in the parapet, modelled as carved volutes.
            pts=[]
            for v in np.linspace(.024,1.,24):
                r=.048+.263*v
                pts.append(a.p(xx-k*(.387+r*cos(-v*tau*1.15)),.113,32.824+r*sin(-v*tau*1.15)))
            pipe('Coping',pts,.061,6,ORN)
    a=frames[0]
    q=a.offset(.311,a.L-.368,1.167)
    railing(q,bfoot(*q.p(1.))+.181,.921,0,'Iron dark',.132,2,1.47)
    a_board(f,1.507,bfoot(*f.p(1.507,.748)),.748,'BERTIE’S','HADDOCK','Bow ink')

def block(i,front,z1,eaves,ridge,m,bays,storeys,shops,detail=2,gables=None,style=0,stone='Sill',
          trim='Sash B',zbase=bfoot,secondary=(),porch=False,roof=True):
    group(S+'/03  The descent/'+str(i)+'  '+shops[0][0])
    frames=backing(i,front,zbase,eaves,ridge,m,roof,(),secondary)
    f=Frame(frames[front[0]].p(0),frames[front[-1]].p(frames[front[-1]].L))
    n=len(shops);L=f.L
    b=zbase(*f.p(.5*L));dh=(eaves-z1)/storeys
    w=min(1.188,.542*L/bays)
    holes=[]
    for k in range(storeys):
        for j in range(bays):
            if i==285021803 and k==storeys-1 and j==1:continue
            x=(j+.5)*L/bays
            if i==285021803 and k==storeys-1:x=(.337 if j==0 else .672)*L
            h=min(2.004,.61*dh) if k<storeys-1 else min(1.913,.585*dh)
            holes.append((x,z1+dh*(k+.197),w,h,{'style':style if k!=storeys-1 else 0}))
    pierce(f,holes,z1-.047,eaves,m,detail,trim,stone,3 if bays>=3 else 2,style,.142)
    for k,(word,paint,kind) in enumerate(shops):
        g=f.offset(k*L/n,(k+1)*L/n);x=g.L*.5
        z=zbase(*g.p(x))+.093
        threshold(g,z,zbase)
        ink='Cream' if paint in ('Carmine','Bow red','Leith red','Bow blue','Books blue','Petrol') else 'Gilt'
        if paint in ('Bone white','Ochre lime','Marmalade'):ink='Bow ink'
        sign=word.replace('THE ','').replace(' ','|',1) if word in ('BOW BAR','CUBITS','MARIACHI','CANDLES','ISLANDER') else False
        shopfront(g,z,z1,word,paint,ink,kind,0 if i%2 else (1 if k%2 else -1),True,False,sign,2,'Roman')
        if word in ['CUBITS','MARIACHI','BOW BAR','CASTLE & CROWN','HULA','THE MUTTS NUTS','ISLANDER']:
            for u in (.434,g.L-.434):
                wall_lamp(g,u,z1-.811,.679,.52)
        if word in ('MARIACHI','CUBITS','BOW BAR','LA BARANTINE','MUSSEL & STEAK BAR'):
            basket(g,.536,z1-.978,1)
            spot(g,x,z1+.036)
        if word=='BOW BAR':
            u=g.L*.527
            a_board(g,u,zbase(*g.p(u,.784)),.784,'THE BOW','REAL ALE','Bow ink')
        if word=='HULA':awning(g,0,g.L,z1-.271,1.239,'Red','Bone white')
    ledge(f,z1+.103,'Band',.196,.241)
    if i in [285021803,285021814]:
        for j in range(1,storeys):ledge(f,z1+j*dh,'Band',.087,.102)
    if i in [42967591,285089627,42967607,285089634,42967597]:
        for a in (-1,1):worn_stones(f,z1,eaves,.462,a,stone)
    if not gables or gables[0][3]!='scroll':cornice(f,eaves-.156,.339,.235,'Band',False)
    gutter(f,eaves-.038)
    if gables:
        for centre,width,rise,typ in gables:
            if typ=='scroll':scrollgable(f,centre*L,eaves-.033,width*L,rise,m,True)
            elif typ in ['twin','single']:
                split_gable(f,eaves-.12,rise,(centre-width*.5)*L,(centre+width*.5)*L,typ=='twin',m)
            elif typ=='hood':
                gable(f,centre*L,eaves-.293,width*L,rise,m,.414,'peak',.156,'Band',False,False)
            elif typ=='party':
                gable(f,centre*L,eaves-.721,width*L,rise,m,.763,'peak',.179,'Band',False)
                chimney(*f.p(centre*L,-.268),eaves+rise-.125,f.a,1.232,.716,2.313,3,'Stuart')
    elif i not in (285089619,285089621):
        for j in range(bays):
            dormer(f,(j+.5)*L/bays,eaves-.182,min(w*1.186,1.66),1.447,-.489,'Zinc','flat' if i%2==0 else 'peak',trim,1)
    pipework(f,.138,b-.636,eaves,d=.127,r=.06)
    if L>9.3:branch(f,L-.174,b-.593,eaves,True,False,'Pipe')
    return f

def south():
    group(S+'/03  The descent')
    block(42967591,[6],24.526,34.634,37.112,'Royal',3,3,[('MARIACHI','Carmine','cafe')],2,[(.5,.826,3.14,'twin')],1,secondary=(5,))
    g=block(285089627,[1],23.821,33.774,36.283,'Sand',3,3,[('THE  ENCHANTED  GALAXY','Oxblood','gallery')],2,
            [(.185,.211,1.829,'hood'),(.494,.211,1.854,'hood'),(.822,.207,1.841,'hood')],0)
    plaque(g,1.347,23.982,'VICTORIA STREET',2.133,.207)
    block(42967607,[3],22.927,32.071,36.147,'Royal',4,3,
          [('BOW BAR','Bow ink','bar'),('S Q U I S H','Marmalade','larder')],2,style=0)
    # The return is articulated in small registered facets. It takes the red shop around the bend.
    g=block(285089634,[1],21.309,31.977,35.666,'Ashlar',3,3,
          [('THE CADIES','Black','gallery'),('CUBITS','Bow red','gallery')],2,[(.494,.763,3.784,'twin')],0,roof=False)
    frames=measured(285089634);e=31.977
    roofs(285089634,plot(285089634),frames[1],31.906,35.559,'Royal',1)
    for i in [2,3,4,5,6]:
        f=frames[i];z=bfoot(*f.p(f.L*.5))
        g=f.offset(0.,f.L,.113)
        for k in range(3):
            if g.L>1.54:
                window(g,g.L*.5,21.967+3.484*k,min(g.L*.517,1.143),2.006,'Sash B','Sill',2,0,1,False)
        g.b('Bow red',g.L*.5,.1,(z+21.313)*.5,g.L,.262,21.464-z,SHOP)
        if g.L>.9:
            g.pane('Pane warm',.113,g.L-.113,z+.462,20.424,.237,GLASS)
            g.ring('Bow red',g.L*.5,(z+.462+20.424)*.5,.251,g.L-.226,20.424-z-.462,.061,.054,SHOP)
        ledge(g,21.242,'Bow red',.411,.239)
        ledge(g,20.631,'Bow red',.327,.139)
        if i==6:g.txt('C U B I T S',g.L*.5,20.967,.236,.391,'Cream','Roman',g.L-.129)
    block(42967598,[1],19.921,29.836,34.613,'Royal',3,3,
          [('SCOTTISH SWEETS & TREATS','Forest','larder')],2,[(.5,.691,3.977,'twin')],0)
    block(285089618,[4],18.646,29.241,32.774,'Royal',5,3,[('CASTLE & CROWN','Pine','cloth'),('KNIGHTS VAULT','Charcoal','gallery')],2,
          [(.129,.16,1.27,'hood'),(.506,.384,3.737,'party'),(.867,.182,1.279,'hood')],0)
    f=block(42967597,[3],17.19,26.416,29.776,'Stuart',3,2,[('THE  MUTTS  NUTS','Leith red','gallery')],2,
          [(.5,1.,4.831,'single')],3,'Dressed')
    for x in [1.813,9.548]:
        pilaster(f,x,17.19,26.26,.614,.231,'Sill',False)
    stone_bay(f,f.L*.5,17.912,25.925,3.813,'Royal',2)
    block(285089619,[9],16.223,26.977,29.371,'Royal',3,3,[('MUSSEL & STEAK BAR','Sash black','cafe')],2,style=1)
    block(285089621,[1],15.787,27.696,30.819,'Stuart',4,3,[('AVESTRA BISTRO','Petrol','cafe')],1,
          [(.486,.817,3.521,'twin')],secondary=(2,))
    # East-facing gables above the narrowing West Bow, in the order seen walking downhill.
    block(286277046,[1],19.953,28.637,31.975,'Pale',2,3,[('CLARKSONS','Indigo','gallery')],2,
          [(.5,.862,3.468,'single')],trim='Sash B')
    block(285021814,[3],19.394,28.141,31.941,'Whinstone',3,3,[('LA  BARANTINE','Books blue','cafe')],2,
          [(.5,.984,4.812,'twin')],0,'Sill')
    f=block(285021803,[3],18.789,31.198,32.179,'Fired ochre',3,4,[('ISLE OF SKYE CANDLE CO.','Oxide green','gallery')],2,
          [(.5,1.,2.869,'scroll')],0,'Band','Sash B',roof=False)
    pitch(f,31.177,10.047,1.732,'Blue slate','Stuart',False,eave=.013)
    for q in [.219,.791]:chimney(*f.p(q*f.L,-7.267),33.167,f.a,1.681,.683,2.131,4,'Royal')
    f=block(42969080,[5],17.787,29.674,32.325,'Silver',5,4,[('CHALMERS TWEED','Carmine','cloth'),('ISLANDER','Forest','gallery')],2,
          [(.247,.4,2.315,'hood'),(.814,.214,3.212,'party')],0,'Pallor','Sash B',secondary=(4,))
    block(285021818,[1],16.478,25.609,28.315,'Pale',3,3,[('HULA','Bow red','cafe')],2,
          [(.5,.86,3.336,'twin')],0,secondary=(2,))
    f=block(285021801,[5],15.322,27.498,29.838,'Ashlar',3,4,[('GRASSMARKET HOTEL','Charcoal','bar')],1,
          [(.281,.457,2.052,'single')],secondary=(2,4))
    plaque(f,f.L-1.352,15.402,'WEST BOW',1.624,.274)

def crest(f,c,h):
    """A shallow, worn representation of the city arms above the basin."""
    # Dark stone backing and a narrow scalloped splay.
    f.b('Band',c,.017,h,1.295,.096,1.133,ORN)
    for j in (-1,0,1):
        x=c+j*.406
        arch(f,x,h+.419+.087*(j==0),.238,.067,.112,'Coping',.606,11,False,.037,False)
    f.b('Stuart',c,.086,h+.03,.431,.184,.557,ORN)
    f.panel('Coping',[(c-.215,h+.177),(c+.215,h+.177),(c+.143,h-.249),
            (c,h-.322),(c-.145,h-.249)],.089,.209,ORN)
    for j in (-1,0,1):
        x=c+j*.117
        t=h+.084+(j==0)*.075
        f.b('Sill',x,.22,(h-.126+t)*.5,.094,.086,t-h+.126,ORN)
        for k in [-1.,1.]:f.b('Sill',x+.031*k,.221,t+.024,.036,.091,.052,ORN)
        f.pane('Coal',x-.012,x+.012,h-.059,t-.032,.266,ORN)
    for sign in (-1,1):
        # Supporters and scroll are small masses, shaped in profile.
        x=c+sign*.346
        ball('Band',f.p(x,.157,h+.128),(.099,.066,.157),9,ORN)
        ball('Band',f.p(x-.022*sign,.169,h+.327),(.073,.061,.079),8,ORN)
        if sign>0:
            for k in [-1,1]:
                tube('Band',f.p(x,.16,h+.336),f.p(x+k*.049,.169,h+.463),.021,5,.008,key=ORN)
            ball('Coping',f.p(x+.099,.168,h-.064),(.093,.082,.121),9,ORN)
            for y in [-1,1]:
                pipe('Band',[f.p(x+.11,.157,h),f.p(x+.162+y*.047,.163,h-.27),
                             f.p(x+.116+y*.068,.19,h-.308)],.029,6,ORN)
            pipe('Band',[f.p(x+.097,.172,h+.033),f.p(x+.221,.148,h-.146),f.p(x+.237,.171,h-.231)],.021,6,ORN)
        else:
            spindle('Band',*f.p(x,.166),[(h-.329,.137),(h-.117,.106),(h+.051,.059)],10,key=ORN)
            for k in [-1,1]:beam('Coping',f.p(x+k*.031,.238,h+.007),f.p(x+k*.081,.251,h-.294),.031,.047,ORN)
        pipe('Band',[f.p(x,.172,h+.148),f.p(x-sign*.067,.187,h+.037),f.p(c+sign*.174,.227,h+.112)],.033,6,ORN)
        p=[f.p(c+sign*(.481-t*.403),.19,h-.319-.064*t+.019*sin(9.*t))for t in np.linspace(0.,1.,13)]
        pipe('Coping',p,.029,6,ORN)
    finial(f.p(c,.18,h+.276),.212,'Sill')
    f.txt('N I S I   •   D O M I N U S',c,h-.351,.249,.031,'Plinth','Roman',.48,.003)
def well():
    group(S+'/04  West Bow Well/01  Cistern')
    x,y=-272.079,-262.806;z=vz(x,y)+.094
    a=.203
    def cap(m,w,lo,hi,w2=0):
        p=[(x+w*u/sqrt(2.),y+w*v/sqrt(2.),z+lo)for u,v in circle(4,pi/4+a)]
        q=[(x+(w2 or w)*u/sqrt(2.),y+(w2 or w)*v/sqrt(2.),z+hi)for u,v in circle(4,pi/4+a)]
        ribbon(m,p,q,True,key=WALL)
        face(m,q,key=WALL)
    for mat,r,b,t,r2 in [('Flagstone',3.385,-.451,0.,0),('Coping',2.593,-.199,.207,0),
            ('Band',2.536,.213,.465,0),('Coping',2.465,.465,.612,0),('Sill',2.447,.616,.832,2.017),
            ('Stuart',1.97,.836,3.152,0),('Band',1.997,3.15,3.195,0),('Coping',2.057,3.197,3.269,0),
            ('Sill',2.075,3.271,3.342,2.24),('Band',2.321,3.337,3.511,0),('Coping',2.346,3.512,3.571,2.261),
            ('Sill',2.231,3.574,3.686,1.956),('Band',1.959,3.689,3.871,1.384),
            ('Band',1.379,3.869,4.086,.941),('Coping',.941,4.086,4.239,.806),
            ('Band',.819,4.241,4.327,0),('Sill',.95,4.324,4.411,.738)]:
        cap(mat,r,b,t,r2)
    group(S+'/04  West Bow Well/02  Fluted urn')
    spindle('Coping',x,y,[(z+4.403,.146),(z+4.548,.118),(z+4.621,.195),(z+4.758,.233),
             (z+4.941,.24),(z+4.989,.225),(z+5.026,.262),(z+5.068,.258),
             (z+5.084,.191),(z+5.121,.079),(z+5.161,.041)],19,key=ORN)
    for k,(u,v) in enumerate(circle(18)):
        beam('Band',(x+.183*u,y+.183*v,z+4.621),(x+.244*u,y+.244*v,z+4.872),.027,.039,ORN)
        ball('Band',(x+.237*u,y+.237*v,z+4.908+.023*sin(k*2)),.056,6,ORN)
    for j in range(4):
        group(S+'/04  West Bow Well/%02d  '%(j+3)+('Basin' if j%2==0 else 'Wall fountain'))
        h=a+j*pi*.5;c=1.013
        f=frame_at(x+.997*sin(h),y-.997*cos(h),h,2*c)
        for k in range(6):
            for q in [-1.,1.]:
                w=.354 if k%2 or j%2 else .382
                f.b('Band' if k in [0,1,4] else 'Stuart',c+(c-w*.5)*q,.036,z+1.03+k*.379,w-.005,.108,.373,TRIM)
        for x0 in np.linspace(.079,1.964,17):
            f.b('Band',x0,.099,z+3.439,.091,.202,.144,ORN)
            ball('Coping',f.p(x0,.158,z+3.448),(.055,.082,.068),6,ORN)
        if j%2==0:
            crest(f,c,z+2.088)
            # Two-part sandstone drinking bowl. The water sits below the eroded lip.
            tube('Cast',f.p(c,.007,z+1.118),f.p(c,.211,z+1.118),.122,13,key=IRON)
            tube('Cavity',f.p(c,.197,z+1.118),f.p(c,.215,z+1.118),.098,13,key=IRON)
            px,py=f.p(c,.351)
            spindle('Coping',px,py,[(z-.046,.43),(z+.256,.406),(z+.386,.363),(z+.429,.414),
                      (z+.441,.382),(z+.492,.442),(z+.679,.516),(z+.806,.576),(z+.834,.646),
                      (z+.874,.632),(z+.891,.547),(z+.851,.477),(z+.642,.377),(z+.59,.251)],28,key=TRIM)
            spindle('Wet glass',px,py,[(z+.733,.397),(z+.774,.435)],24,key=GLASS)
            spindle('Basalt',px,py,[(z+.57,.253),(z+.586,.233)],24,key=TRIM)
        else:
            g=Frame(f.p(.482,.153),f.p(1.554,.153));x0=g.L*.5
            arch(g,x0,z+2.04,.417,.082,.018,'Sill',1.,17,True,-.17)
            archfill(g,x0,z+2.04,.418,-.024,'Pallor')
            g.pane('Pallor',.125,g.L-.125,z+1.273,z+2.052,-.035,TRIM)
            for u in [.055,g.L-.055]:
                pilaster(g,u,z+1.26,z+2.055,.105,.117,'Band')
            ledge(g,z+1.242,'Coping',.321,.156)
            scallop(g,x0,z+1.996,.139,.018,4,'Band')
            ball('Brass',g.p(x0,.076,z+1.48),(.078,.069,.098),8,IRON)
            g.txt('WEST  BOW',x0,z+1.786,.024,.091,'Band','Roman',.596,.007)

def streetlife():
    group(S+'/05  Overhead')
    # The flags are limited to the lower run. Match the change in height on the return side.
    for j,(s0,s1)in enumerate([(114.34,109.172),(128.125,136.46),(143.57,144.42),(155.061,156.397),(170.953,165.657)]):
        a=bow.pos(s0,6.808 if j<3 else 5.393)
        b=bow.pos(s1,-7.638 if j<3 else -5.186)
        festoons(xyz(a,bfoot(*a)+5.286),xyz(b,bfoot(*b)+5.672),
                 ['Carmine','Faded buff','Bone white','Ochre','Peacock','Bottle green','Bow red','Ochre lime'])
    group(S+'/06  On the pavement')
    f=Frame(fa[9],fa[10]);terrace_table(f,1.961,.867,bfoot,1)
    g=measured(285089619)[9]
    for u in [1.138,3.49,6.183]:terrace_table(g,u,1.046,bfoot,2)
    g=measured(285021818)[1]
    for u in [1.628,5.496]:terrace_table(g,u,1.663,bfoot,2)
    g=measured(285021803)[3];plaque(g,g.L-.867,19.212,'WEST BOW',1.602,.147)
    g=measured(42967597)[3];plaque(g,1.181,17.868,'WEST BOW',1.487,.256)
    # Small cast bollards and leaning bicycles stand in the spill-out areas at the toe.
    for x,y in [(-274.368,-254.167),(-274.857,-256.489),(-275.114,-258.146),(-262.075,-252.851),
                 (-261.967,-255.011),(-261.454,-257.112)]:
        z=vz(x,y)+.109
        spindle('Cast',x,y,[(z-.117,.121),(z+.242,.089),(z+.739,.061),(z+.784,.092),(z+.823,.091),(z+.851,.039)],9,key=IRON)
        spindle('Cream',x,y,[(z+.571,.075),(z+.608,.076)],9,key=IRON)
    for g,x,d in [(measured(285021814)[3],1.229,1.173),(Frame(fa[10],fa[11]),5.149,1.193)]:
        a,b=g.p(x,d)
        copygroup(LIB+'Town bicycle',(a,b,bfoot(a,b)),incline(a,b,g.a+.087,.554,.13,bfoot))
        g.b('Pipe',x,d+.211,bfoot(a,b)+.419,.077,.093,1.043,IRON)

def build():
    rng.seed(1842)
    india()
    music()
    south()
    well()
    streetlife()
    world.status()
