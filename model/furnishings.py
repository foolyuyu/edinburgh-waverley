"""Small-scale fixtures along the route. Collection masters are modelled close to the origin in SI."""
from promenade import *
from gateway import flag
from bridge import panel
from ground import sidewalks,lanes
T='16  Outside the shops'
def plant(name,mode=0):
    group(LIB+name)
    tones=['Holly','Leaves B','Leaves D','Leaves A','Lime','Sycamore','Ivy','Foliage']
    flowers=['Red flower','Petals','Red flower','Petals','Heather'] if not mode else ['Heather','Flower','White flower','White flower','Petals']
    for j in range(48):
        a=j*2.399+rng.uniform(-.21,.22)
        r=rng.uniform(.038,.281)
        h=rng.uniform(.092,.392)*(.77 if mode else 1.)
        root=(r*.58*cos(a),r*.58*sin(a),-.055)
        p=(r*cos(a),r*sin(a),h*.57)
        q=offset(p,rng.uniform(.02,.143),a,h*.47)
        if j%7==0:q=offset(p,.26,a,-h-.185)
        pipe('Ivy',[root,p,q],.005,4,'Stems')
        for i in range(5):
            u=along(p,q,(i+.25)*.2)
            for s in [-1,1]:
                axis_leaf(rng.choice(tones),u,a+s*rng.uniform(.65,1.626),rng.uniform(.054,.163),rng.uniform(.041,.092),rng.uniform(-.81,.81),rng.uniform(-1.,1.),'Leaves',True)
        if j%2==0 and (mode!=2):
            col=rng.choice(flowers)
            for i in range(5):
                v=a+i*tau/5
                axis_leaf(col,q,v,rng.uniform(.029,.047),.042,.422,.1,'Blossom',True)
            ball('Ochre',q,.008,5,'Blossom')
def planter():
    group(LIB+'Station planter')
    for u in (-.579,.579):
        for v in (-.328,.328):box('Iron green',u,v,.123,.068,.067,.274,0,IRON)
    box('Grey',0,0,.441,1.218,.724,.739,0,WALL)
    for a in range(4):
        w,h=(1.296,.389) if a%2==0 else (.783,.641)
        g=post_at(0,0,a*pi*.5)
        for t in (.079,.792):g.b('Council black',0,h,t,w,.05,.063,IRON)
        for u in np.linspace(-w*.48,w*.48,7 if a%2==0 else 5):
            g.b('Hinges',u,h,.439,.029,.069,.724,IRON)
    box('Mulch',0,0,.815,1.216,.736,.036,0,INT)
    # Leaf clusters are located per planter so the display remains editable.
def put_planter(x,y,a=0.,typ=0,w=1.,k=0):
    z=pavement(x,y)
    copygroup(LIB+'Station planter',(x,y,z-.018),incline(x,y,a,.6,.33),(w,1.,1.))
    f=post_at(x,y,a)
    for i,q in enumerate((-.425,.0,.431)):
        u=rng.uniform(.82,1.22)
        copygroup(LIB+['Window geranium','Hanging heather','Trailing ivy'][(typ+i)%3],f.p(q*w,(-.071 if i==1 else .083),z+.795),a+q*7.5,(u,u,u*1.097))
    if k:
        spindle('Wood B',x,y,[(z+.8,.036),(z+1.639,.022)],7,key='Saps')
        for j in range(4):copygroup(LIB+'Trailing ivy',f.p(.117*cos(j*2.4),.136*sin(j*2.4),z+1.29+.124*j),j*2.4,(.612,.612,1.26))
def basket(f,x,z,kind=0,d=.614):
    a=f.p(x,d,z)
    f.b('Hinges',x,.169,z+.614,.069,.088,.53,IRON)
    f.b('Iron',x,(d+.233)*.5,z+.83,.046,d-.085,.051,IRON)
    beam('Cast',f.p(x,.15,z+.463),f.p(x,d-.026,z+.816),.029,.024,IRON)
    for j in (-1.,1.):
        tube('Chain',f.p(x,d,z+.827),f.p(x+j*.257,d,z+.06),.008,6,key=IRON)
    spindle('Tarnish',*a[:2],[(z-.17,.091),(z-.096,.146),(z+.027,.222),(z+.093,.268)],12,key=TRIM)
    spindle('Iron',*a[:2],[(z+.044,.259),(z+.091,.274),(z+.118,.267)],12,key=IRON)
    for p,q in circle(10):
        beam('Iron',(a[0]+.09*p,a[1]+.09*q,z-.173),(a[0]+.263*p,a[1]+.263*q,z+.071),.018,.012,IRON)
    copygroup(LIB+['Hanging heather','Window geranium','Trailing ivy'][kind%3],f.p(x,d,z+.09),f.a+x,(.784,.769,.85))
def shelter():
    group(S+'/05  Iron railings and the north abutment')
    # Continue the west parapet to the wrought-iron fence on the embankment.
    f=Frame((-9.38,122.282),(-9.38,130.162))
    panel(f,zside(*f.p(0)),zside(*f.p(f.L)))
    for y0 in np.arange(130.118,196.821,3.974):
        f=Frame((-9.458,y0),(-9.443,y0+3.977))
        z0,z1=zside(*f.p(0)),zside(*f.p(f.L))
        beam('Coping',f.p(0,0,z0-.091),f.p(f.L,0,z1-.091),.38,.518,WALL)
        railing(f,[z0+.181,z1+.181],1.21,.0,'Iron green',.147,1)
        f.b('Soot',.056,0,z0+.611,.273,.271,1.338,WALL)
        f.b('Cap',.056,0,z0+1.27,.319,.317,.172,TRIM)
    # The capped termination of the station parapet, visible behind the telephone.
    for x,y in [(12.011,123.118),(12.021,135.858),(12.021,144.936),(12.205,112.106)]:
        z=zside(x,y)
        for m,h,r in [('Base',.041,1.11),('Weather',.182,.99),('Sill',1.071,1.16),('Soot',1.195,1.276),('Band',1.367,1.152),('Granite',1.548,.996)]:
            box(m,x,y,z+h,r,r,.172,0,TRIM)
        box('Weather',x,y,z+.601,.949,.951,.821,0,WALL)
        p=[(x+a*.533,y+b*.533,z+1.634) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        q=[(x+a*.311,y+b*.311,z+1.894) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        ribbon('Coping',p,q,True,key=TRIM);face('Sill',q,key=TRIM)
    a=Frame((12.138,135.829),(12.138,123.168));z0=zside(*a.p(0));z1=zside(*a.p(a.L))
    railing(a,[z0+1.173,z1+1.173],.539,.048,'Iron green',.118,0)
    # The old market steps return around the outer corner and along the retaining wall.
    f=Frame((13.416,166.437),(13.686,150.201))
    f.pane('Granite',0,f.L,.137,6.105,0,WALL)
    for l,r,h in [(0,1.3,6.11),(1.3,7.928,3.142),(7.928,f.L,6.11)]:
        g=f.offset(l,r,.001)
        for j in np.arange(0.,g.L,1.45):
            g.b('Sill',j,.053,(h+3.)*.5,.045,.077,max(.2,h-3.05),TRIM)
    ledge(f,5.96,'Coping',.231,.418)
    railing(f,6.161,1.044,.0,'Iron green',.197,1)
    for j in range(14):
        x=(j+.5)*f.L/14
        circ(f,x,.201,6.687,.389,.028,'Cast',20,IRON)
        circ(f,x,.201,6.687,.127,.016,'Cast',16,IRON)
        for q in (-1,1):f.line('Iron',x-.346,6.687+q*.294,x+.346,6.687-q*.294,.186,.023,.022,IRON)
    for u in [1.37,4.13,6.907]:
        f.b('Black',u,.191,3.478,2.606,.291,2.913,IRON)
        f.b('Iron',u,.298,4.737,2.517,.155,.267,IRON)
        for i in np.arange(2.147,4.587,.157):f.b('Gunmetal',u,.342,i,2.462,.045,.033,IRON)
    f.b('Milk',9.373,.173,4.651,2.34,.162,.723,TRIM)
    f.ring('Coal',9.373,4.651,.26,2.263,.659,.033,.016,TRIM)
    for s in (-1,1):f.txt('WAVERLEY' if s==1 else 'BRIDGE',9.376,4.641+.142*s,.286,.34,'Black','Condensed',2.064)
    # Posters pinned behind the glazed advertising cases.
    for j in range(5):
        y=128.129+j*1.29;f=post_at(12.,y,-pi/2)
        z=zside(12,y)
        f.b('Charcoal',0,.243,z+.658,1.127,.052,.825,IRON)
        f.b(['Petrol','Ink blue','Petrol','Worn red','Indigo'][j],0,.276,z+.663,1.063,.018,.743,'Posters')
        f.txt(['FESTIVAL','CHAMBER','THE  CITY','EDINBURGH','OLD TOWN'][j],0,z+.846,.292,.153,'Cream','Roman',.934)
        f.txt(['FRINGE','MUSIC','WALKS','THEATRE','TOURS'][j],0,z+.574,.293,.19,'White','Condensed',.927)
        for t in [-.389,-.161,.247]:f.b('Ochre',t,.291,z+.395,.138,.007,.029,'Posters')
        f.pane('Wet glass',-.524,.524,z+.291,z+1.029,.316,GLASS)
    group(S+'/06  The station steps')
    # Top landing flanked by wrought-iron railings and finials.
    for u,v in [(59.341,63.386),(76.321,80.64),(102.601,108.484)]:
        f=Frame((12.111,v),(12.111,u))
        z0,z1=zside(*f.p(0)),zside(*f.p(f.L))
        railing(f,[z0,z1],2.048,.14,'Hinges',.145,1)
        for y in np.arange(u,v,.148):
            z=zside(12.11,y)
            spindle('Hinges',11.971,y,[(z+1.99,.016),(z+2.07,.048),(z+2.219,.006)],5,key=IRON)
    for y in [63.45,76.256]:
        x=12.11;z=zside(x,y)
        for h,w in [(.246,.521),(1.437,.361),(2.294,.453),(2.475,.398)]:
            box('Iron green',x,y,z+h,w,w,2.14 if h==1.437 else .224,0,IRON)
        ball('Gunmetal',(x,y,z+2.693),.17,12,IRON)
    # Waverley Station hanging basket brackets.
    f=Frame((12.712,102.343),(12.851,81.194))
    for j in range(6):basket(f,(j+.18)*f.L/6,2.862,j,.859)
    for i,(x,y,a,typ,w,k) in enumerate([(2.264,74.151,.044,1,1.111,1),(-2.18,74.163,-.03,2,1.249,1),(2.276,104.19,.054,0,1.192,1),(-2.186,104.258,-.061,1,1.146,1),(-8.257,157.81,pi/2,2,1.52,1),(7.878,29.458,pi/2,0,1.46,0),(7.928,31.334,pi/2,1,1.43,1),(-8.147,49.182,pi/2,0,1.224,1)]):
        put_planter(x,y,a,typ,w,k)
def k6():
    group(LIB+'K6 • 1935')
    # Stationary K6, red glazing bars and three-over-eight panes on the three glazed faces.
    m='GPO red'
    box('Coal',0,0,.062,.966,.963,.188,0,WALL)
    box('Cabin',0,0,.169,.897,.897,.052,0,TRIM)
    for j in range(4):
        g=post_at(0,0,j*pi/2)
        for x in [-.411,.411]:
            g.b(m,x,.411,1.169,.104,.102,2.189,IRON)
            g.b('Post red',x,.458,1.171,.031,.024,2.036,TRIM)
        for z,w,h in [(.162,.942,.152),(.243,.874,.051),(2.091,.917,.083),(2.36,.943,.092),(2.423,.982,.052)]:
            g.b(m,0,.414,z,w,.098,h,IRON)
        if j==2:
            g.b(m,0,.434,1.071,.8,.063,2.038,IRON)
            g.ring('Post red',0,1.123,.472,.659,1.668,.041,.026,IRON)
        else:
            g.b(m,0,.414,.314,.786,.117,.216,IRON)
            g.pane('Wet glass',-.375,.375,.416,2.098,.409,GLASS)
            for x in (-.351,-.227,.227,.351):g.b(m,x,.439,1.201,.048,.067,1.743,IRON)
            for j1 in range(9):
                g.b('Post red',0,.439,.416+j1*.201,.774,.071,.039,IRON)
            if j==0:
                g.b('Stainless',.349,.477,1.252,.064,.039,.31,IRON)
                g.b('Black rubber',.349,.518,1.251,.051,.043,.153,IRON)
        g.b('Opal',0,.432,2.235,.817,.062,.256,IRON)
        g.txt('TELEPHONE',0,2.239,.467,.153,'Black','Condensed',.748,.004)
        g.ring(m,0,2.234,.451,.847,.22,.031,.042,IRON)
        g.b(m,0,.406,2.495,.865,.073,.124,IRON)
        # A cast crown with five raised points below the bell roof.
        g.panel('Gilt',[(-.099,2.464),(-.115,2.536),(-.065,2.512),(-.047,2.56),(0,2.518),(.037,2.56),(.062,2.51),(.116,2.533),(.091,2.464)],.463,.475,IRON)
        g.b('Gilt',0,.471,2.451,.203,.023,.018,IRON)
        for v in [-.08,0.,.08]:ball('Brass',g.p(v,.473,2.56),.015,7,IRON)
    prev=None
    for h,w in [(2.389,.473),(2.43,.483),(2.49,.45),(2.541,.409),(2.594,.336),(2.634,.213),(2.647,.06)]:
        p=[(u*w,v*w,h)for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        if prev:ribbon(m,prev,p,True,True,IRON)
        prev=p
    face(m,prev,key=IRON)
    box('Silver',0,.275,1.421,.548,.167,.771,0,INT)
    box('Bakelite',0,.177,1.571,.434,.113,.366,0,INT)
    box('Nickel',0,.081,1.427,.22,.101,.218,0,INT)
    for a in np.linspace(0,tau,10):
        tube('Charcoal',(.078*cos(a),.039,1.414+.078*sin(a)),(.078*cos(a),.014,1.414+.078*sin(a)),.017,7,key=INT)
    pipe('Bakelite',[(-.174,.032,1.72),(-.141,.082,1.72),(-.025,.105,1.72),(.143,.082,1.72),(.176,.032,1.72)],.032,7,INT)
    for q in (-1,1):ball('Bakelite',(q*.176,.028,1.711),.063,8,INT)
    ball('Porcelain globe',(0,0,2.199),.096,8,INT)
def pillar():
    group(LIB+'Pillar box')
    spindle('Black',0,0,[(-.062,.314),(.051,.321),(.066,.309),(.094,.293),(.191,.29),(.225,.306),(.251,.299)],22,key=WALL)
    spindle('Post red',0,0,[(.231,.285),(1.165,.285),(1.214,.304),(1.236,.311),(1.266,.284),(1.282,.307),(1.321,.328),(1.357,.343),(1.404,.342),(1.429,.314),(1.442,.281),(1.49,.114),(1.495,.041)],24,smooth=True,key=WALL)
    f=post_at(0,0)
    f.b('GPO red',0,.273,1.123,.422,.139,.133,TRIM)
    f.b('Cavity',0,.346,1.108,.351,.008,.068,TRIM)
    f.b('Post red',0,.34,1.173,.393,.069,.054,TRIM)
    f.b('Paper',0,.288,.924,.179,.018,.188,TRIM)
    f.ring('Black',0,.924,.303,.204,.214,.011,.011,TRIM)
    for t in np.arange(.854,.978,.023):f.b('Charcoal',0,.302,t,.147,.008,.006,TRIM)
    f.txt('POST  OFFICE',0,.731,.301,.061,'Black','Condensed',.278)
    f.txt('E  R',0,.544,.298,.103,'Gilt','Roman',.226)
    for x in [-.149,.149]:
        f.b('GPO red',x,.249,.709,.063,.04,.976,TRIM)
        for h in [.438,.833]:ball('Black',f.p(x,.275,h),.011,6,IRON)
def cycle_master(name,m,step=False,basket=False):
    group(LIB+name)
    f=post_at(0,0)
    # Aligned spokes radiate from staggered left and right flanges. Heights include both tyres.
    def p(x,z,d=0):return x,-d,z
    def rod(mat,a,b,r=.016,n=7):
        tube(mat,p(*a),p(*b),r,n,key='Frame',smooth=True)
    def tyre(cx,cz,r,t,m,n=28):
        rings=[]
        for u,v in circle(n):
            rings.append([(cx+(r+t*b)*u,t*a,cz+(r+t*b)*v)for a,b in circle(7)])
        for a,b in cycle(rings):ribbon(m,a,b,True,True,'Wheels')
    for c in [-.554,.536]:
        tyre(c,.349,.329,.02,'Black rubber',36)
        tyre(c,.349,.301,.012,'Nickel')
        disk(f,c,.099,.349,.037,'Steel',.197,12,'Wheels')
        for j,(u,v)in enumerate(circle(28)):
            d=(-1 if j%2 else 1)*.04
            rod('Chain',(c-.028*v,.349+.028*u,d),(c+.3*u,.349+.3*v),.0023,4)
        for a in [-.697,2.442]:
            rod('Ochre',(c+.16*cos(a),.349+.16*sin(a)),(c+.23*cos(a),.349+.23*sin(a)),.009,5)
        pipe('Gunmetal',[p(c+.366*cos(a),.349+.366*sin(a)) for a in np.linspace(.043 if c<0 else .878,3.24,17)],.013,5,'Frame')
    rod(m,(-.126,.324),(-.256,.87),.024);rod(m,(-.126,.324),(.327,.758),.026)
    rod(m,(-.249,.824 if not step else .534),(.306,.827 if not step else .697),.021)
    rod(m,(.345,.671),(.285,.93),.024);rod('Steel',(.285,.88),(.257,.987),.02)
    for j in [-1,1]:
        d=.059*j
        rod(m,(-.554,.349,d),(-.126,.324,.032*j),.013)
        rod(m,(-.554,.349,d),(-.239,.835),.012)
        rod(m,(.536,.35,d),(.34,.762,.044*j),.019)
        rod('Chain',(-.125,.34,.091*j),(-.055,.34+.124*j,.091*j),.012)
        rod('Hinges',(-.055,.34+.124*j,.144*j),(-.055,.34+.124*j,.092*j),.017)
    rod('Steel',(-.256,.851),(-.272,.945))
    ball('Leather' if step else 'Black',p(-.238,.951),(.136,.096,.038),11,'Frame')
    pipe('Nickel',[p(.257,.987),p(.308,.994),p(.331,1.046)],.017,7,'Frame')
    pipe('Nickel',[p(.254,1.069,-.29),p(.334,1.045,-.135),p(.331,1.046,.144),p(.254,1.069,.29)],.014,7,'Frame')
    for q in (-1,1):
        rod('Black rubber',(.261,1.067,.291*q),(.321,1.053,.186*q),.022)
        rod('Black',(.291,1.047,.18*q),(.351,1.032,.24*q),.009)
    circ(f,-.126,.079,.324,.102,.014,'Steel',18,'Gearing')
    for y in [.22,.423]:rod('Chain',(-.547,.351+(y-.325)*.478,.078),(-.126,y,.078),.006,5)
    rod('Reflector',(-.811,.659),(-.821,.712),.022,6)
    rod('Sash',(.422,.808),(.453,.81),.032,7)
    if basket:
        for z in (.774,.939):
            for y in [-.153,.153]:
                rod('Cushion',(.419,z,y),(.641,z,y),.012,4)
            for x in [.419,.641]:rod('Cushion',(x,z,-.153),(x,z,.153),.012,4)
        for v in np.linspace(-.153,.153,9):
            for x in [.419,.641]:rod('Cushion',(x,.774,v),(x,.939,v),.009,4)
        for a in np.linspace(.419,.641,7):
            for v in [-.153,.153]:rod('Cushion',(a,.774,v),(a,.939,v),.009,4)
    for d in [-.066,.066]:
        rod('Steel',(-.554,.349,d),(-.626,.771,d),.01)
        rod('Steel',(-.389,.764,d),(-.735,.764,d),.01)
def park_rack(x,y,a,count=4):
    g=post_at(x,y,a)
    for j in range(count):
        f=g.offset(-.5,.5,(j-(count-1)*.5)*.944)
        z=pavement(*f.p(.5))
        pts=[(.09,-.113),(.09,.717),(.11,.78),(.166,.812),(.832,.812),(.884,.79),(.916,.711),(.916,-.112)]
        pipe('Iron dark',[f.p(t,0,z+h)for t,h in pts],.031,8,IRON)
        for u in (.09,.916):
            f.cyl('White',u,0,z+.558,z+.649,.034,9,IRON)
        if j%4==2:continue
        pos=f.p(.558,.199 if j%2==0 else -.194)
        copygroup(LIB+['Touring bicycle','Shopper','Town bicycle'][j%3],xyz(pos,pavement(*pos)-.005),incline(*pos,a+(j%2)*pi+.032*(j%3-1),.56,.126))
def chair(name,m):
    group(LIB+name)
    for s in (-1,1):
        d=.202*s
        tube('Cast',(d,-.18,.01),(d,.161,.477),.017,6,key=IRON)
        tube('Cast',(d,.18,.01),(d,-.17,.493),.017,6,key=IRON)
        tube('Cast',(d,.147,.401),(d,.208,.898),.017,6,key=IRON)
        ball('Iron',(d,0,.249),.022,7,IRON)
        for q in (-1,1):ball('Black rubber',(d,.186*q,.019),.021,6,IRON)
    for j in range(5):box(m,0,-.151+j*.076,.468,.439,.061,.029,0,TIMBER)
    for j in range(2):box(m,0,.191+j*.012,.748+j*.094,.457,.03,.077,0,TIMBER)
def cafe_table():
    group(LIB+'Bistro')
    spindle('Cast',0,0,[(.018,.264),(.04,.257),(.062,.196),(.093,.074),(.165,.043),(.624,.037),(.691,.116),(.722,.14)],13,key=IRON,smooth=True)
    spindle('Wood B',0,0,[(.719,.333),(.739,.351),(.761,.349),(.768,.339)],38,key=TIMBER)
    spindle('Nickel',0,0,[(.736,.352),(.749,.352)],38,key=IRON)
    spindle('Porcelain',.16,.08,[(.768,.036),(.773,.046),(.78,.081),(.786,.079),(.788,.045),(.792,.034),(.802,.038),(.836,.048),(.848,.05),(.85,.047)],24,key=SHOP)
    spindle('Café',.16,.08,[(.847,.045),(.848,.046)],24,key=SHOP)
    spindle('Coffee sack',.16,.08,[(.8486,.044),(.849,.038),(.8492,.033)],21,key=SHOP)
    for j in range(4):
        a=j*.37
        ball('Opal',(.16+.015*sin(a),.08+.015*cos(a),.8494),(.008,.015,.0003),8,SHOP)
    pipe('Porcelain',[(.121-.022*sin(pi*i/10),.08,.823-.017*cos(pi*i/10)) for i in range(11)],.0043,6,SHOP)
    tube('Stainless',(.24,.038,.774),(.208,.104,.79),.003,7,key=SHOP)
    ball('Nickel',(.207,.104,.791),(.008,.014,.003),8,SHOP)
    spindle('Bottle',-.08,-.02,[(.769,.038),(.778,.039),(.865,.038),(.88,.034),(.898,.016),(.933,.014),(.936,.019),(.945,.018)],15,key=SHOP)
    for n,(u,v,z0) in enumerate([(-.11,.012,1.043),(-.121,-.068,1.067),(-.034,-.017,1.016)]):
        tube('Ivy',(-.08,-.02,.914),(u,v,z0),.0026,5,key=SHOP)
        for d in range(7):
            axis_leaf('White flower' if n!=1 else 'Petals',(u,v,z0),d*tau/7,.022,.018,.428,.1,SHOP,True)
        ball('Ochre',(u,v,z0+.002),(.007,.007,.007),7,SHOP)
        for j in range(3):
            axis_leaf('Holly',along((-.08,-.02,.927),(u,v,z0),.33+.182*j),n*1.76+j*.888,.057,.022,.517,.13,SHOP,True)
    # A crease and a short shadow at the edge of the folded napkin.
    box('Cotton',-.029,.173,.771,.13,.076,.006,.34,SHOP)
    box('Parchment',-.031,.172,.774,.124,.071,.0011,.34,SHOP)
def seats(f,u,d=1.367,n=2):
    x,y=f.p(u,d);z=pavement(x,y)
    copygroup(LIB+'Bistro',(x,y,z-.014),incline(x,y,rng.uniform(-.57,.53),.27,.27))
    for j in range(n):
        a=(j-.5)*pi+rng.uniform(-.26,.26) if j<2 else .16
        w=.702+rng.uniform(-.11,.057);p=f.p(u+sin(a)*w,d+cos(a)*w)
        copygroup(LIB+rng.choice(['Bistro chair','Terrace chair']),xyz(p,pavement(*p)-.009),incline(*p,f.a+a+pi+rng.uniform(-.26,.26),.19,.19))
def festoons(a,b,colors):
    L=hypot(*sub(b,a))
    def p(t):
        x,y,z=along(a,b,t)
        return x,y,z-.061*L*sin(t*pi)
    ps=[p(u)for u in np.linspace(0.,1.,33)]
    pipe('Chain',ps,.009,5,IRON)
    n=round(L/.462)
    for j in range(n):
        u=(j+.314)/n
        v=(j+.862)/n
        w=(v+u)*.5
        x,y,z=p(w)
        col=rng.choice(colors)
        tip=(x+rng.uniform(.041,.17),y+rng.uniform(-.135,.04),z-rng.uniform(.219,.352))
        k=(x+.046,y-.055,z-.016)
        face(col,[p(u),k,tip],key='Bunting');face(col,[k,p(v),tip],key='Bunting')
def bench():
    group(LIB+'Garden bench')
    for s in [-1.,1.]:
        x=.739*s
        pipe('Cast',[(x,-.256,.042),(x,-.172,.298),(x,-.179,.421),(x,.153,.422),(x,.145,.298),(x,.249,.042)],.041,7,IRON)
        pipe('Cast',[(x,.132,.411),(x,.239,.638),(x,.305,.911)],.031,7,IRON)
        pipe('Cast',[(x,-.174,.429),(x,-.188,.559),(x,-.109,.639),(x,.21,.648)],.024,7,IRON)
        for q in [-1.,1.]:box('Iron',x,.253*q,.032,.144,.102,.064,0,IRON)
    for i in range(5):box('Wood B',0,-.211+.087*i,.473,1.976,.067,.048,0,TIMBER)
    for i in range(4):box('Wood B',0,.168+.026*i,.583+.089*i,1.981,.05,.071,0,TIMBER)
    box('Brass',0,.211,.849,.253,.017,.058,0,TRIM)
def arrange():
    group(T+'/01  Kiosks and the Royal Mail')
    for x,y in [(102.319,-144.697),(104.633,-145.013),(107.138,-145.211)]:
        copygroup(LIB+'K6 • 1935',(x,y,pavement(x,y)-.014),pi-.02)
    for x,y,a in [(34.344,-8.191,3.11),(154.225,-130.831,.018),(-77.158,-141.342,pi),(8.116,190.612,1.666)]:
        x,y=on_walk(x,y,.665);copygroup(LIB+'Pillar box',(x,y,pavement(x,y)-.025),a)
    group(T+'/02  Bicycles')
    for x,y,a,n in [(8.231,25.291,.064,5),(37.224,1.081,pi/2,3),(133.441,-145.496,pi/2+.062,5),(8.858,47.353,.042,4),(-7.844,70.846,.091,3),(84.891,-49.947,-.244,1),(119.562,-62.683,-.421,2),(24.622,-44.043,-.451,1)]:
        park_rack(x,y,a,n)
    group(T+'/03  Pavement service')
    for a,b,arr in [((17.7,-29.),(21.8,-33.246),[1.286,3.14]),((27.36,-37.425),(37.2,-41.71),[1.73,3.905,7.825]),((37.2,-41.71),(57.42,-44.95),[1.712,3.65,7.61,14.793,17.222]),((99.101,-68.574),(69.949,-61.813),[11.035,13.36,15.543,24.155]),((139.22,-67.08),(149.23,-72.7),[2.618,7.771]),((155.998,-75.012),(162.331,-80.198),[1.902,5.876]),((170.127,-90.594),(173.339,-97.814),[1.424,3.277]),((52.174,-9.473),(35.688,-10.839),[1.043,3.469,11.821])]:
        g=Frame(a,b)
        for j,u in enumerate(arr):
            seats(g,u,1.748 if a[0]<30 and a[0]>20 else 1.599,3 if j==1 else 2)
        for v in (.433,g.L-.4):basket(g,v,zside(*g.p(v))+2.749,int(v*3),.711)
    for x,y,a in [(62.037,-49.253,-.271),(73.073,-49.129,-.19),(94.381,-54.109,-.29),(120.151,-72.998,-.31),(135.462,-68.697,-.381),(143.369,-73.503,-.576),(166.684,-93.124,-1.169),(33.014,-126.877,-.16),(-10.591,-125.848,-.1)]:
        x,y=on_walk(x,y,.796);put_planter(x,y,a,int(x)%3,1.052)
    for x,y,a in [(46.121,-155.646,-.21),(57.328,-143.014,pi),(-49.816,-140.253,pi),(9.139,15.637,1.6),(-8.335,35.34,-pi/2),(-8.383,59.526,-pi/2),(-8.432,142.374,-pi/2)]:
        x,y=on_walk(x,y,.788)
        if y< -153:continue
        copygroup(LIB+'Garden bench',(x,y,pavement(x,y)-.017),incline(x,y,a,.78,.197))
    group(T+'/04  Above the closes')
    for a,b in [((159.031,-110.719,24.421),(175.28,-111.126,24.528)),((158.319,-115.443,24.63),(175.31,-114.803,24.635)),((159.067,-121.482,25.286),(175.614,-118.772,25.165)),((136.122,-65.742,19.834),(130.717,-81.865,20.118)),((131.076,-64.471,19.483),(124.139,-79.336,19.719))]:
        festoons(a,b,['Saltire','Saltire','Milk','White','Indigo','Tour'])
    for i,(a,b) in enumerate([((102.112,-52.121),(111.87,-55.972)),((123.628,-78.427),(116.264,-74.61)),((35.791,-10.828),(52.163,-9.329)),((72.845,-61.653),(96.116,-67.412))]):
        f=Frame(a,b) if i<2 else Frame(b,a)
        z=zside(*f.p(1.6))+4.419
        p=f.p(1.628,.24,z)
        q=f.p(1.636,1.777,z+1.412)
        tube('Iron',p,q,.04,9,key=IRON)
        ball('Brass',q,.064,7,IRON)
        # Small projecting Scottish saltire.
        ff=post_at(q[0],q[1],f.a+.124)
        flag(ff,.0,.0,q[2]-.075,.075,.741)
def build():
    rng.seed(3570807)
    for j,s in enumerate(['Window geranium','Hanging heather','Trailing ivy']):plant(s,j)
    planter();bench();k6();pillar()
    cycle_master('Touring bicycle','Cycle');cycle_master('Shopper','Bottle green',True,True);cycle_master('Town bicycle','Prussian')
    chair('Bistro chair','Wood B');chair('Terrace chair','Forest');cafe_table()
    shelter();arrange()
    world.status()
