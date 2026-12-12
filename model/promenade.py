"""Civic street fittings. Positions on the bridge are fitted to the survey and to the north approach photograph."""
from stonework import *
from gardens import axis_leaf,branch_leaf,offset
from ground import paint,stroke,lanes
from bridge import rail_sign
S='15  Street furniture'
LIB='Library/Street fittings/'
def post_at(x,y,a=0.):
    return Frame((x,y),(x+cos(a),y+sin(a)))
def disk(f,x,d,z,r,m,depth=.017,n=32,k='Enamel'):
    tube(m,f.p(x,d-depth,z),f.p(x,d,z),r,n,key=k)
def circ(f,x,d,z,r,th=.01,m='Cast',n=24,k='Enamel'):
    seq=[f.p(x+r*a,d,z+r*b)for a,b in circle(n)]
    pipe(m,seq+[seq[0]],th,6,k)
def plaque(f,z,w,h,back='Charcoal',inner='Roadsign',d=.047,k='Enamel'):
    f.b(back,0,d,z,w,.046,h,k)
    f.b(inner,0,d+.025,z,w-.018,.007,h-.018,k)
def base_pin(x,y,z,r,h,m='Cast',k='Spindles'):
    spindle(m,x,y,[(z-.12,r*1.47),(z+.229,r*1.39),(z+.291,r),(z+h,r)],10,key=k)
    for t in (.25,h-.037):spindle('Steel',x,y,[(z+t-.025,r*1.117),(z+t+.025,r*1.117)],10,key=k)
def pavement(x,y):
    if lanes.contains(Point(x,y)):return zroad(x,y)+(.019 if y< -12 and y>-128 else 0.)
    return zside(x,y)+.008
def incline(x,y,a,dx,dy,surface=zroad):
    # Pitch and roll about a local centre, then turn in plan. Spans follow a support footprint.
    f=post_at(x,y,a)
    def slope(u,v):
        return (surface(*f.p(u,-v))-surface(*f.p(-u,v)))/(2*hypot(u,v))
    return [atan2(slope(0,dy),1.),-atan2(slope(dx,0),1.),a]
def on_walk(x,y,margin=.52):
    # Choose a position clear of the granite kerb, also when a mapped point lies in the gutter.
    q=Point(x,y);p=lanes.boundary.interpolate(lanes.boundary.project(q))
    inside=lanes.contains(q)
    if not inside and q.distance(p)>margin:return x,y
    u,v=unit((x-p.x,y-p.y))
    s=-margin if inside else margin
    return p.x+s*u,p.y+s*v
def payphone():
    group(S+'/01  Public telephone · Waverley Bridge')
    x,y=7.351,135.274;z=zside(x,y)
    # Kiosk on a rubber plinth with rounded black roof and perforated steel lower panels.
    box('Black rubber',x,y,z+.034,1.062,1.058,.176,0,WALL)
    for j in range(4):
        a=j*pi/2;f=post_at(x,y,a)
        f.b('Payphone',-.484,.481,z+1.244,.081,.093,2.39,IRON)
        f.b('Nickel',-.455,.531,z+1.23,.011,.014,2.261,IRON)
        f.b('Bakelite',0,.48,z+2.246,.951,.116,.243,IRON)
        f.b('Payphone',0,.49,z+2.402,1.073,.161,.086,IRON)
        f.ring('Nickel',0,z+2.26,.543,.879,.186,.0085,.009,IRON)
        f.txt('T E L E P H O N E',0,z+2.263,.548,.12,'Gilt','Condensed',.814)
        f.b('Bakelite',0,.481,z+1.018,.956,.071,.051,IRON)
        f.b('Bakelite',0,.471,z+.216,.955,.092,.158,IRON)
        f.b('Grey',0,.474,z+.599,.872,.045,.749,SHOP)
        for q in range(5):
            f.b('Gunmetal',0,.498,z+.344+.048*q,.611,.007,.013,IRON)
        if j!=3:
            f.pane('Wet glass',-.45,.45,z+1.039,z+2.176,.483,GLASS)
            f.ring('Black',0,z+1.596,.492,.9,1.154,.032,.042,IRON)
        if j==2:
            f.b('Bakelite',-.315,.542,z+1.266,.042,.046,.374,IRON)
            f.b('Nickel',-.315,.576,z+1.27,.027,.032,.286,IRON)
            f.b('Printed',.287,.514,z+1.875,.154,.006,.225,'Public notices')
            for q in range(5):f.b('Payphone',.28,.519,z+1.937-q*.022,.119 if q<4 else .067,.003,.009,'Public notices')
    p=[(x+u*.532,y+v*.532,z+2.435)for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    for h,w in [(2.463,.506),(2.504,.468),(2.574,.2),(2.587,.118)]:
        q=[(x+u*w,y+v*w,z+h)for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        ribbon('Payphone',p,q,True,key=IRON);p=q
    face('Payphone',p,key=IRON)
    f=post_at(x+.273,y,pi/2*3)
    for m,a,b,c,w,dep,h in [('Steel',0,0,1.236,.611,.216,.989),('Bakelite',0,.103,1.49,.586,.128,.583),('Black',.04,.176,1.67,.354,.039,.169),('Cool screen',.04,.205,1.67,.306,.018,.124),('Stainless',.056,.204,1.415,.221,.021,.278),('Gunmetal',0,.116,.965,.594,.228,.118)]:
        f.b(m,a,b,z+c,w,dep,h,INT)
    for i in range(12):
        f.b('Bakelite',.056+(i%3-1)*.056,.224,z+1.501-.064*(i//3),.037,.017,.039,INT)
    for h in (1.35,1.645):disk(f,-.178,.268,z+h,.066,'Bakelite',.094,12,INT)
    f.b('Bakelite',-.177,.223,z+1.498,.079,.066,.299,INT)
    pipe('Black rubber',[f.p(-.18+.227*t,.264,z+1.325-.21*t-1.434*t*(1-t))for t in np.linspace(0,1,21)],.011,6,INT)
def waste_bin():
    group(LIB+'Litter')
    z=0
    # A fluted cast bin with inclined deep litter apertures, a gilt band and stub plate.
    spindle('Council black',0,0,[(-.026,.293),(.04,.315),(.108,.31),(.142,.285),(.752,.296),(.797,.307),(.806,.31)],16,key=WALL)
    for a,b in circle(16,pi/16):
        tube('Hinges',(a*.284,b*.284,.13),(a*.293,b*.293,.747),.017,5,key=TRIM)
    for v in (.081,.735,1.033):
        spindle('Tarnish',0,0,[(v,.31),(v+.017,.309)],16,key=TRIM)
    spindle('Black',0,0,[(.797,.243),(.966,.24)],16,key=INT)
    for i in range(4):
        a=.7854+i*pi*.5
        box('Council black',cos(a)*.284,sin(a)*.284,.894,.067,.122,.211,a,IRON)
    spindle('Council black',0,0,[(.953,.307),(.976,.317),(1.06,.31),(1.126,.276),(1.18,.201),(1.193,.118)],16,key=WALL)
    spindle('Nickel',0,0,[(1.192,.119),(1.202,.12)],16,key=TRIM)
    for q in [-.055,-.022,.018,.055]:box('Cavity',q,0,1.204,.012,.126,.007,0,IRON)
    for a in (0,pi):
        f=post_at(0,0,a)
        f.b('Black',0,.302,.522,.313,.051,.155,IRON);f.ring('Tarnish',0, .522,.332,.292,.144,.009,.007,IRON)
        f.txt('L I T T E R',0,.523,.338,.062,'Gilt','Condensed',.268)
def grit(x,y,z,a=0):
    f=post_at(x,y,a)
    f.b('Barrier yellow',0,0,z+.242,.732,.79,.564,WALL)
    f.b('Ochre',0,.004,z+.536,.776,.81,.074,WALL)
    f.ring('Tarnish',0,z+.259,.413,.615,.379,.028,.022,TRIM)
    for c in (-1.,1.):
        f.b('Hinges',c*.24,.438,z+.479,.093,.039,.076,IRON)
    f.txt('G R I T',0,z+.256,.419,.111,'Damaged','Sans',.509)
def cone(x,y,z):
    spindle('Granite',x,y,[(z-.13,.192),(z+.041,.202),(z+.089,.189),(z+.487,.119),(z+.506,.111)],12,key=WALL)
    for a in [0.,pi]:
        f=post_at(x,y,a)
        f.b('Black',0,.129,z+.39,.043,.012,.033,IRON)
def casting(x,y,z,reflective=True):
    spindle('Cast',x,y,[(z-.09,.118),(z+.087,.119),(z+.116,.134),(z+.167,.124),(z+.206,.099),(z+.639,.079),(z+.684,.091),(z+.881,.097),(z+.901,.113),(z+.943,.103),(z+.974,.086),(z+1.036,.029)],12,key=IRON,smooth=True)
    if reflective:
        spindle('Pumice',x,y,[(z+.739,.097),(z+.828,.102)],12,key=IRON)
        for j in [0,pi]:
            disk(post_at(x,y,j),0,.108,z+.782,.036,'Reflector',.018,10,IRON)
def restriction(x,y,z,a,mode=0):
    f=post_at(x,y,a)
    base_pin(x,y,z,.036,3.233,'Steel')
    for h in (2.268,2.775,3.142):
        f.b('Stainless',0,.038,z+h,.361,.045,.036,IRON)
    for j in (0,1):
        g=post_at(x,y,a+j*pi)
        h=z+(2.874 if not j else 2.894)
        plaque(g,h,.61,.849,d=.085)
        if j:
            disk(g,0,.119,h+.177,.219,'Gunmetal')
            disk(g,0,.126,h+.177,.195,'Roadsign',.006)
            for q in (-.066,-.034,0,.034,.066):
                g.line('Black',-.158+q*.467,h+.026-q*.68,.154+q*.467,h+.334-q*.68,.136,.007,.011,IRON)
            for i,t in enumerate(['Pedestrian','and cycle','Zone','E N D S']):g.txt(t,0,h-.069-.093*i,.123,.102 if i<3 else .126,'Black','Sans',.523)
            continue
        for i,t in enumerate(['PEDESTRIAN','and CYCLE','Z O N E']):g.txt(t,0,h+.34-i*.107,.123,.105,'Black','Condensed',.547)
        disk(g,0,.132,h-.13,.231,'Signal red')
        disk(g,0,.137,h-.13,.183,'Roadsign',.006)
        g.b('Black',0,.146,h-.171,.194,.008,.064,IRON)
        g.b('Black',0,.144,h-.131,.132,.008,.053,IRON)
        for u in (-.073,.073):disk(g,u,.149,h-.215,.026,'Black',.012,9)
        for u in (-.072,.072):circ(g,u,.145,h-.025,.029,.007,'Black',12)
        g.line('Black',-.068,h-.031,.046,h+.021,.147,.009,.013)
        plaque(g,h-.627,.61,.419,d=.086)
        for i,t in enumerate(['Except for','loading and','access']):g.txt(t,0,h-.536-i*.098,.125,.109,'Black','Condensed',.523)
        plaque(g,h-.965,.61,.212,'Charcoal','Ochre',.085)
        g.txt('At any time',.076,h-.965,.123,.103,'Black','Condensed',.386)
        disk(g,-.188,.128,h-.963,.082,'Signal red');disk(g,-.188,.133,h-.963,.064,'Blue enamel',.005)
        g.line('Signal red',-.237,h-1.011,-.141,h-.917,.14,.012,.017)
def round_sign(x,y,a,mode='roundabout',r=.283,h=2.571):
    z=pavement(x,y)
    base_pin(x,y,z,.038,h+.152,'Steel')
    f=post_at(x,y,a)
    for h0 in (-.126,.13):
        f.b('Nickel',0,.063,z+h+h0,r*1.681,.046,.047,IRON)
    disk(f,0,.109,z+h,r+.009,'Grey',.033)
    disk(f,0,.119,z+h,r,'Roadsign',.015)
    disk(f,0,.129,z+h,r-.022,'Signal red' if mode in ('stop','20') else 'Blue enamel',.013)
    if mode=='20':
        disk(f,0,.139,z+h,r-.073,'Roadsign',.013)
        f.txt('20',0,z+h,.148,r*.993,'Black','Sans',r*1.32)
    if mode=='stop':f.b('Roadsign',0,.141,z+h,r*1.32,.014,r*.41,IRON)
    if mode=='left':
        f.panel('Roadsign',[(-.196,z+h),(-.031,z+h-.155),(-.031,z+h-.053),(.167,z+h-.053),(.167,z+h+.048),(-.031,z+h+.048),(-.031,z+h+.156)],.134,.148,IRON)
    if mode=='roundabout':
        for j in range(3):
            t=j*tau/3+.27
            q=[(r*.597*cos(t+v),z+h+r*.597*sin(t+v)) for v in np.linspace(.48,1.86,11)]
            for p,w in pairs(q):f.line('Roadsign',*p,*w,.145,.013,.043,IRON)
            u=t+.48;x0,y0=q[0]
            p=[(x0+.089*sin(u),y0-.089*cos(u))]+[(x0+a*.067*cos(u),y0+a*.067*sin(u))for a in (-1,1)]
            f.panel('Roadsign',p,.137,.151,IRON)
    if mode=='stop':
        plaque(f,z+h-.514,.54,.314,'Steel','Roadsign',.089)
        f.txt('Except cycles',0,z+h-.508,.131,.098,'Black','Condensed',.492)
def station_post(x,y,z):
    f=post_at(x,y,pi)
    spindle('Prussian',x,y,[(z-.081,.111),(z+.297,.112),(z+.367,.085),(z+3.813,.061)],12,key=IRON)
    for j in range(4):
        g=post_at(x,y,pi/2*j)
        g.b('Prussian',0,.348,z+3.071,.792,.102,.334,IRON)
        g.txt('Edinburgh',0,z+3.135,.411,.091,'White','Sans',.689)
        g.txt('Waverley',0,z+3.018,.411,.106,'White','Sans',.682)
        g.b('Roadsign',0,.33,z+3.593,.803,.136,.719,IRON)
        for u in [-1,1]:
            g.b('Signal red',0,.409,z+3.593+u*.105,.693,.014,.066,IRON)
            g.line('Signal red',-u*.174,z+3.593+u*.297,u*.187,z+3.593+u*.106,.417,.014,.063,IRON)
            g.line('Signal red',u*.187,z+3.593+u*.106,-u*.187,z+3.593-u*.104,.417,.014,.063,IRON)
    f.b('Prussian',0,0,z+3.954,.798,.797,.028,IRON)
    f.b('Indigo',0,0,z+1.56,.324,.31,1.219,IRON)
    plaque(f,z+1.577,.366,.688,'Cobalt','White',.153)
    for j,t in enumerate(['Way in','Station','& trains','↓']):f.txt(t,0,z+1.778-j*.126,.19,.085,'Cobalt','Sans',.306)
def information(x,y,z,a=0,kind=0):
    # A changeable six-sheet cabinet with original diagrams, masthead and cast frame.
    f=post_at(x,y,a)
    for u in (-.417,.417):
        f.cyl('Cast',u,0,z-.089,z+1.977,.04,8,IRON)
        ball('Cast',f.p(u,0,z+1.99),.064,8,IRON)
    f.b('Cast',0,0,z+1.111,.861,.126,1.671,IRON)
    f.b('Charcoal',0,0,z+1.953,.961,.159,.088,IRON)
    for s in [0,1]:
        g=post_at(x,y,a+s*pi)
        k=(kind+s)%3
        ink=['Ivory','Peacock','Cobalt'][k];m=['Blue','Paper','Printed'][k]
        g.b(m,0,.066,z+1.103,.778,.012,1.576,'Public notices')
        g.ring('Gunmetal',0,z+1.103,.083,.784,1.58,.021,.022,IRON)
        g.txt(['EDINBURGH','E D I N B U R G H','LOTHIAN'][k],0,z+1.734,.084,.144,ink,'Roman' if k==1 else 'Condensed',.659)
        g.txt(['ON  FOOT','Old  Town','Travel with us'][k],0,z+1.568,.084,.086,ink,'Italic' if k==1 else 'Sans',.613)
        if k!=1:
            for j in range(5):
                q=.521+.19*j
                g.b('Paper' if not k else 'New blue',0,.078,z+q,.658,.005,.013,'Public notices')
                disk(g,-.263,.081,z+q+.091,.046,['Tour','Brick','Teal','Ochre','Peacock'][j],.008,14,'Public notices')
                g.txt(['Galleries','Calton Hill','Holyrood','The Royal Mile','Waverley'][j],.026,z+q+.091,.084,.071,ink,'Sans',.439)
        else:
            for j in range(6):
                u=(j-2.4)*.101
                g.line('Amber',u-.05,z+.61,u+.013,z+1.44,.084,.008,.009,'Public notices')
            for j in range(5):
                g.line(ink,-.288,z+.516+.154*j,.29,z+.681+.169*j,.083,.006,.023,'Public notices')
            g.txt('The Royal Mile',0,z+.459,.089,.081,ink,'Italic',.49)
        g.pane('Wet glass',-.369,.369,z+.362,z+1.863,.098,GLASS)
def build():
    rng.seed(3576500)
    waste_bin();payphone()
    group(S+'/02  Pedestrian zone and direction signs')
    for x,y,a,t in [(-3.875,103.19,pi+.143,0),(3.749,105.21,pi-.117,0),(-3.847,73.62,.072,0),(4.603,73.99,-.034,1)]:
        z=pavement(x,y)
        grit(x,y,z,a);restriction(x,y,z+.213,a,t)
    for x,y in [(3.671,84.69),(-3.73,82.17),(-3.67,76.71),(3.749,99.741),(-3.698,95.0),(-5.864,110.111),(3.878,116.61),(5.189,116.616)]:
        cone(x,y,pavement(x,y))
    for x,y,a,what in [(6.781,7.432,pi-.143,'roundabout'),(-8.844,-8.538,-.219,'20'),(-6.581,-8.016,-.31,'roundabout'),(13.2,-9.53,1.276,'roundabout'),(5.817,-10.78,2.817,'stop'),(-6.334,18.083,.044,'20'),(7.104,58.423,pi+.075,'20'),(-6.545,61.722,.068,'20'),(157.082,-134.11,1.236,'left')]:
        round_sign(*on_walk(x,y,.454),a,what)
    group(S+'/03  Waverley · wayfinding')
    station_post(11.22,77.074,pavement(11.22,77.074))
    station_post(11.111,62.575,pavement(11.111,62.575))
    for i,(x,y,a) in enumerate([(7.008,113.67,3.32),(-6.603,98.771,-.355),(8.058,79.42,2.778),(10.417,23.702,2.863),(-8.149,21.65,.991),(11.525,148.247,1.787),(-6.442,152.65,2.737),(7.69,166.831,3.729)]):
        information(x,y,pavement(x,y),a,i)
    group(S+'/04  Litter and kerb ironwork')
    for j,(x,y) in enumerate([(7.043,134.198),(7.144,133.474),(7.406,154.259),(-6.12,146.627),(-6.194,119.522),(5.674,92.426),(5.697,91.738),(-4.003,86.478),(-5.819,65.625),(8.356,60.312),(9.168,16.142),(-7.972,16.122),(6.188,10.321),(8.402,-8.471),(-5.091,-9.543),(-34.611,-4.112),(38.121,1.49),(58.42,-7.113),(96.54,-6.476),(146.35,-7.97),(39.44,-56.38),(88.143,-53.699),(41.72,-46.06),(125.678,-65.825),(166.79,-93.42)]):
        x,y=on_walk(x,y,.548)
        copygroup(LIB+'Litter',(x,y,pavement(x,y)),.16 if j%4 else 1.74)
    for x,y in [(7.812,26.72),(-6.216,25.834),(-9.494,7.533),(8.548,7.522),(10.258,6.572),(-6.811,8.816),(10.138,-6.309),(-7.722,-8.27)]:
        x,y=on_walk(x,y,.344)
        casting(x,y,pavement(x,y))
    world.status()
