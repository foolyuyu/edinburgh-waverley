"""The passages between the railway and the Mile, including the rear court of the chambers."""
from crown import *
Z='03  City Chambers and the closes'
def iron_grip(a,b,z0,z1,side=1.,wall=None,colour='Iron'):
    # Swept iron grip with turned ends and returned wall sockets.
    f=Frame(a,b)
    n=max(2,round(f.L/1.53))
    line=[]
    for i in range(n+1):
        x=i*f.L/n
        z=lerp(z0,z1,i/n)
        p=f.p(x,side,z+.998)
        line.append(p)
        if wall is None:
            tube(colour,f.p(x,side,z-.029),p,.023,8,key=IRON)
            f.cyl('Cast',x,side,z-.083,z+.103,.051,8,IRON)
        else:
            beam(colour,add(p,(0,0,-.083)),f.p(x,wall,z+.915),.039,.039,IRON)
            tube(colour,add(p,(0,0,-.099)),p,.014,6,key=IRON)
        ball(colour,p,.032,8,IRON)
    pipe(colour,line,.026,9,IRON)
    for p,s in [(line[0],-1),(line[-1],1)]:
        q=(p[0]+s*f.u*.068,p[1]+s*f.v*.068,p[2]-.07)
        tube(colour,p,q,.027,10,key=IRON)
        ball('Brass',q,.037,8,IRON)
def lamp(post,u,z,d=.57,h=.61):
    wall_lamp(post,u,z,d,h)
    pipe('Iron',[post.p(u,.067,z+.591),post.p(u,.201,z+.721),post.p(u,d-.116,z+.576),post.p(u,d,z+.32)],.014,6,IRON)
    f=post
    for sign in (-1,1):
        tube('Iron',f.p(u+sign*.05,.109,z+.47),f.p(u+sign*.05,.112,z+.557),.016,6,key=IRON)
    light('Graded wall light',post.p(u,d,z-.163),(1.,.71,.441),24.,.279)
def nameplate(f,u,z,text,w=1.94):
    f.b('Iron',u,.198,z,w+.042,.079,.261,SHOP)
    f.b('Cream',u,.235,z,w,.02,.233,SHOP)
    f.b('Iron dark',u,.25,z,w-.041,.014,.199,SHOP)
    f.txt(text,u,z,.262,.159,'Cream','Condensed',w-.084,.002)
    for q in [-1,1]:ball('Gilt',f.p(u+q*w*.487,.264,z),.018,7,SHOP)
def screen(f,z0,z1,n,m='Royal'):
    # Late-Georgian wings set around a much older close.
    row=[]
    for j in range(5):
        z=z1-j*3.441-2.847
        if z>z0+.377:row.append((z,1.19-.031*(j%2),1.944+.082*(j%3)))
    facade(f,z0-3.21,z1,m,row,n,2,'Sash B','Sill',1,3,.102)
    for j in (1,3):
        if j<len(row):ledge(f,row[j][0]-.391,'Band',.113,.186)
    cornice(f,z1-.121,.269,.329,'Band')
    gutter(f,z1-.079)
    pipework(f,.213,z0-.416,z1-.042)
def court():
    group(Z+'/09  Warriston’s Close · upper court')
    # The U of the west wing returns above the little rear staircase.
    t=Frame((11.766,-99.197),(23.949,-100.004))
    screen(t,23.33,41.371,4,'Whinstone')
    door(t,3.281,24.037,1.457,2.918,'Forest','Sill',True,'8')
    wall_lamp(t,4.224,26.796)
    g=Frame((23.949,-100.004),(23.47,-107.915))
    screen(g,23.41,41.362,2)
    g=Frame((23.474,-107.915),(20.61,-107.643))
    screen(g,23.41,41.362,1)
    g=Frame((20.61,-107.643),(19.39,-123.61))
    screen(g,25.,44.61,5,'Silver')
    for x in (1.65,5.18):door(g,x,26.547,1.334,2.863,'Indigo','Dressed',True)
    lamp(g,2.829,29.892)
    # The tenements on the Mile bridge the pend. Fill only their wall below the high rooms.
    g=Frame((16.584,-112.216),(7.015,-111.626))
    g.pane('Close',0,g.L,19.841,31.03,0,WALL)
    ledge(g,30.832,'Sill',.241,.342)
    for j in range(3):
        x=(j+.5)*g.L/3
        window(g,x,27.842,1.1,1.94,'Sash B','Dressed',2,1,2,False)
    door(g,7.012,24.712,1.274,2.571,'Claret','Sill')
    pipework(g,.346,25.526,31.27)
    nameplate(g,6.976,27.581,'WARRISTON’S CLOSE',1.825)
    lamp(g,5.902,27.54,.65,.587)
    g=Frame((7.028,-111.557),(7.386,-105.111))
    g.pane('Rubble',0,g.L,16.184,31.008,0,WALL)
    for u in [1.17,3.06,4.74]:
        window(g,u,25.52,.883,1.787,'Sash B','Band',2,0,2,False)
    ledge(g,30.566,'Dressed',.326,.271)
    g=Frame((7.421,-105.426),(-10.21,-104.356))
    g.pane('Stuart',0,g.L,15.229,31.093,.0,WALL)
    ledge(g,30.793,'Sill',.208,.213)
    for i in range(6):
        x=(i+.5)*g.L/6
        if i==1:door(g,x,22.362,1.652,3.123,'Claret','Sill')
        else:window(g,x,23.441,1.251,1.913,'Sash','Band',3,1,2,False)
        window(g,x,27.313,1.361,2.06,'Sash','Band',2,1,2,False)
    pipework(g,.432,22.093,30.981)
    # Northern gallery of the small court. Avoid any wall crossing the line of the stair.
    g=Frame((-10.09,-104.447),(-10.641,-88.627))
    screen(g,21.85,34.927,4,'Stuart')
    g=Frame((-13.461,-92.712),(-10.391,-92.241))
    screen(g,20.521,34.918,1)
    # The court drops away to the west. Retain the passage with a coping, ramp and rail.
    g=Frame((7.153,-105.514),(7.436,-89.06))
    for j in range(14):
        x=(j+.5)*g.L/14;z=24.192-.2251*x
        g.b('Damp',x,-.176,z-3.373,g.L/14+.009,.409,6.783,WALL)
    for d in [0,.03]:
        beam('Coping',g.p(0,d,24.284),g.p(g.L,d,20.578),.534,.163,TRIM)
    iron_grip(g.p(.14),g.p(g.L-.14),24.233,20.582,-.056)
    for j in range(11):
        v=lerp(-105.33,-88.812,(j+.5)/11)
        box('Walk',-1.537,v,22.224-(v+105.)*.165,17.48,1.515,.492,0.,WALL)
    # Soft brass light at each turn and a small gate shelter within the rear entrance.
    lamp(Frame((12.4,-85.24),(11.77,-99.3)),6.817,24.06,.707)
    lamp(Frame((7.481,-89.109),(7.88,-63.5)),4.994,22.92,.716)
    for i in range(5):
        x=11.704+2.459*i
        z=23.214+(x-11.704)*.129
        box('Walk',x,-104.41,z,2.464,9.318,.363,0,WALL)
    g=Frame((20.443,-107.749),(11.672,-108.098))
    g.b('Base',g.L*.5,-.125,22.017,g.L,.571,3.974,WALL)
    ledge(g,23.973,'Coping',.441,.238)
    railing(g,24.07,1.138,.111,'Rail',.122,1)
    # Lighting gives the close relief even without flat ambient occlusion.
    light('Yard lantern',(.14,-97.624,26.01),(1.,.655,.342),97.,1.316)
    light('Warriston • passage',(12.271,-108.88,27.131),(1.,.762,.487),57.,.845)
def doors(f,x,z):
    for i in range(2):
        a=x+i*1.587
        for j in range(8):
            f.b('Ochre' if j%3 else 'Wood B',a+(j-3.5)*.149,.091,z+1.024,.147,.09,2.008,SHOP)
        f.b('Charcoal',a,.0,z+.998,1.274,.118,2.148,SHOP)
        for sign in (-1,1):
            f.b('Royal',a+sign*.703,.124,z+1.062,.224,.317,2.261,TRIM)
            f.b('Pallor',a+sign*.616,.228,z+1.017,.084,.132,2.176,TRIM)
        f.b('Weather',a,.102,z+2.283,1.643,.34,.519,TRIM)
        ledge(f,z+2.546,'Band',.429,.112,a-.861,a+.861)
        for j in (.287,1.839):
            f.b('Iron',a,.151,z+j,1.167,.055,.059,IRON)
            for q in range(5):ball('Iron dark',f.p(a+(q-2)*.243,.188,z+j),.019,6,IRON)
        f.b('Iron dark',a-.391,.196,z+.922,.046,.077,.191,IRON)
        f.txt(['C • C      A • B','S • G       M • B'][i],a,z+2.348,.277,.129,'Soot','Roman',1.427,.004)
        f.txt(['SPES ALTERA VITÆ   1590','BLISSIT BE GOD OF AL HIS GIFTS'][i],a,z+2.199,.277,.117,'Coal','Roman',1.434,.005)
def advocate():
    group(Z+'/10  The lamps of Advocate’s Close')
    # Filigree street lantern in the sightline to the Scott Monument, behind the shade of the pend.
    g=Frame((-27.163,-110.53),(-27.06,-106.374))
    g.b('Royal',g.L*.5,-.199,27.667,g.L+.145,.476,9.48,WALL)
    for z in [27.,30.4]:window(g,1.23,z,1.033,1.79,'Sash B','Band',2,1,2,False)
    nameplate(g,2.631,26.513,'ADVOCATE’S CLOSE',1.746)
    f=Frame((-23.708,-106.8),(-23.64,-111.283))
    f.b('Rubble',f.L*.5,-.121,27.141,f.L,.417,8.029,WALL)
    lamp(f,3.591,28.355,.882,.789)
    t=Frame((-23.169,-106.43),(-23.6,-111.31))
    door(t,1.981,24.677,1.183,2.609,'Forest','Dressed',True,'2')
    g=Frame((-23.416,-116.211),(-23.18,-122.067))
    doors(g,1.108,26.443)
    # Wall-mounted rail. The east wall of the pend is the right-hand face on the descent.
    iron_grip((-24.877,-123.067),(-25.26,-110.78),27.251,25.413,-1.349,-1.622)
    iron_grip((-25.311,-111.91),(-26.04,-93.34),25.243,20.315,-1.294)
    iron_grip((-26.098,-92.98),(-27.312,-61.842),20.174,11.929,-1.28)
    # Low retaining walls beside the changed levels of the little courtyard to the west.
    f=Frame((-28.878,-61.605),(-28.799,-47.449))
    for i in range(9):
        x=(i+.5)*f.L/9;z=lerp(12.064,10.329,x/f.L)
        f.b('Damp',x,-.241,z-1.221,f.L/9+.018,.542,3.106,WALL)
    beam('Coping',f.p(0,-.112,12.51),f.p(f.L,-.112,10.677),.684,.184,TRIM)
    for i in range(11):
        u=lerp(.213,f.L-.21,i/10)
        z=lerp(12.51,10.677,u/f.L)
        f.cyl('Iron',u,-.147,z+.041,z+.748,.023,7,IRON)
    beam('Iron',f.p(.18,-.147,13.24),f.p(f.L-.154,-.147,11.459),.077,.087,IRON)
    # At the bend the wall is deliberately broken up with a doorway and a timber gallery.
    f=Frame((-28.846,-47.301),(-28.807,-42.03))
    f.b('Rubble',f.L*.5,-.221,12.532,f.L,.454,10.411,WALL)
    door(f,1.177,9.692,1.29,2.27,'Forest','Band',True,'6')
    for u in (1.317,3.868):
        for z in (13.203,16.303):window(f,u,z,1.203,1.832,'Sash B','Pallor',2,1,2,False)
    ledge(f,17.941,'Band',.237,.311)
    lamp(f,3.99,12.382)
    # The last turn into Cockburn Street is framed by three suspended lamps and wrought signs.
    f=Frame((-25.927,-33.698),(-26.015,-52.521))
    lamp(f,3.176,10.601,.682)
    lamp(f,13.829,13.423)
    pipework(f,6.223,7.816,18.647,.147,.067)
    pipework(f,15.336,9.571,18.571,.147,.067)
    for u in [1.041,9.739,12.188]:
        window(f,u,10.396+u*.208,1.04,1.878,'Sash dark','Band',1,1,2,False)
    f=Frame((-13.37,-34.053),(-25.948,-34.262))
    lamp(f,7.581,9.688)
    board(f,2.96,9.061,'THE DEVIL’S|ADVOCATE','Black','Cream',.928,.691,'Roman')
    f=Frame((-7.977,-30.146),(.184,-29.981))
    lamp(f,1.6,8.493)
    nameplate(f,6.98,6.269,'ADVOCATE’S CLOSE',1.553)
    for j in range(4):
        u=-27.669+.021*j;y=-87.106+7.615*j
        p=Frame((u-.431,y-2.),(u-.534,y+2.))
        lamp(p,1.388,21.017-j*2.019,.453,.489)
def station_pend():
    group('05  Cockburn Street/28  Fleshmarket Close · station arch')
    a=(156.989,-10.165);b=(153.707,-10.131);f=Frame(a,b);r=f.L*.5
    z=-2.027;h=z+3.273
    # Ground portal below a bridge of masonry with narrow paired lights.
    arch(f,r,h,1.343,.303,.244,'Band',.956,21,True,-1.113)
    for q in (-1,1):
        pilaster(f,r+q*1.545,z-.271,h,.381,.228,'Silver')
        pilaster(f,r+q*1.383,z-.221,h,.109,.324,'Band')
        pipework(f,r+q*1.774,z-.193,9.797)
    for i in range(23):
        x=(i+.5)*f.L/23
        low=h+.956*sqrt(max(0.,1.538**2-(x-r)**2))
        f.b('Silver',x,-.485,(low+3.413)*.5,f.L/23+.007,1.181,3.42-low,WALL)
    t=f.offset(-.151,f.L+.38)
    facade(t,3.35,13.293,'Silver',[(3.872,1.013,1.89),(7.233,1.033,1.886),(10.594,.997,1.784)],2,2,'Sash B','Band',1,2,.21)
    for hh in [3.411,6.695,9.93,13.301]:ledge(t,hh,'Band',.268,.231)
    n=Frame(f.p(f.L,-2.707),f.p(0,-2.707))
    n.pane('Ashlar',0,n.L,3.319,13.41,0,WALL)
    n.b('Close',n.L*.5,-1.399,3.26,n.L+.041,2.774,.261,WALL)
    n.b('Roof',n.L*.5,-1.399,13.389,n.L+.223,2.912,.263,ROOF)
    nameplate(f,r,2.297,'FLESHMARKET CLOSE',1.682)
    for v in (.064,.279,.494,.709):
        tube('Iron',f.p(.048,-.176,1.95+v),f.p(f.L-.03,-.171,1.948+v),.016,6,key=IRON)
    # Flush street-side notices beneath the arch.
    k=Frame((153.856,-12.484),(153.852,-10.407))
    k.b('Iron',.811,.237,.021,.772,.061,1.73,SHOP)
    k.b('Paper',.811,.281,.021,.699,.059,1.648,SHOP)
    for i,t in enumerate(['MARKET','STREET','•','EDINBURGH','OLD TOWN','ASSEMBLY','THEATRE']):
        k.txt(t,.812,.584-i*.191,.314,.197 if i%2==0 else .091,'Oxblood','Condensed',.614,.001)
    light('Under the arch',f.p(r,-1.68,2.578),(1.,.685,.417),49.,.29)
def flesh():
    station_pend()
    # Cast-iron pipes and junction boxes march up both party walls.
    group('05  Cockburn Street/29  Fleshmarket · the pub stair')
    for i,(a,b,z0,z1,d) in enumerate([
       ((153.847,-30.55),(153.832,-12.754),4.475,-1.244,.245),
       ((157.092,-11.355),(157.247,-31.43),-1.938,4.629,.128),
       ((154.232,-45.54),(154.483,-31.561),7.778,4.587,.043),
       ((157.259,-31.284),(157.411,-45.731),4.649,7.772,.164),
       ((153.342,-69.166),(154.05,-46.291),13.537,7.918,.175),
       ((157.233,-46.24),(156.133,-69.943),7.897,13.718,.217)]):
        g=Frame(a,b);f=g.offset(0,g.L,d)
        def height(x):return lerp(z0,z1,x/f.L)
        if i in [0,1,4,5]:
            for q in (.084,.628,.916):
                x=f.L*q;z=height(x)
                pipework(f,x,z-.134,z+8.64,.134,.065,'Pipe')
                for u in range(2):
                    f.cyl('Iron dark',x+.147+u*.062,.189,z-.139,z+8.26,.013,5,IRON)
                f.b('Iron green',x+.281,.159,z+1.491,.336,.183,.444,IRON)
                f.b('Milk',x+.281,.254,z+1.589,.093,.016,.069,IRON)
            for j in range(3):
                pts=[f.p(t,.16,height(t)+3.392+.096*j+.118*sin(t*1.79)) for t in np.arange(.076,f.L,.293)]
                pipe('Iron dark',pts,.02,5,IRON)
        u=f.L*(.319 if i%2==1 else .484)
        lamp(f,u,height(u)+3.267,.49,.52)
        if i in (0,5):
            u=f.L*.341
            g=f.offset(u-.751,u+.751,.193)
            door(g,.77,height(u),1.159,2.359,'Forest' if i==0 else 'Claret','Dressed',True,'4')
        if i in (2,3):
            sign=(i==2)
            u=f.L*.47;z=height(u);wood='Petrol' if sign else 'Forest'
            f.b(wood,u,.045,z+1.534,5.991,.211,3.587,SHOP)
            f.b('Forest',u,.184,z+3.279,6.12,.182,.531,SHOP)
            f.txt('J I N G L I N G   G E O R D I E' if sign else 'THE HALFWAY HOUSE',u,z+3.307,.285,.322,'Cream','Roman',5.419,.004)
            for j in range(3):
                v=u-1.903+j*1.932
                if j==1:
                    door(f,v,height(v),1.343,2.696,wood,'Sill',True,'8',.192)
                    continue
                f.b(wood,v,.118,height(v)+1.39,1.923,.226,3.159,SHOP)
                f.pane('Lit' if j==2 else 'Pane warm',v-.8,v+.8,z+.74,z+2.892,.245,GLASS)
                for xx in np.linspace(v-.817,v+.817,5):f.b(wood,xx,.282,z+1.777,.051,.07,2.189,SHOP)
                for zz in (z+.714,z+1.41,z+2.119,z+2.891):f.b(wood,v,.281,zz,1.712,.073,.061,SHOP)
            board(f,u-2.838,z+3.299,'JINGLING|GEORDIE' if sign else 'THE HALFWAY|HOUSE','Iron green' if sign else 'Oxblood','Cream',.742,.801)
        if i==4:
            board(f,f.L*.253,height(f.L*.253)+3.21,'YUM YUM|TAKE AWAY','Oxblood','Cream',.921,.632,'Condensed')
            board(f,f.L*.818,height(f.L*.818)+3.05,'ALES|AND FOOD','Pine','Gilt',.704,.641)
            nameplate(f,f.L*.11,16.001,'FLESHMARKET CLOSE',1.782)
    iron_grip((155.571,-14.021),(155.68,-30.378),-.751,4.427,-1.035)
    iron_grip((155.586,-46.079),(154.398,-73.433),7.919,14.601,-.903)
    # Channels below the old stone gutters on the sloping landing.
    for d in [-.73,.74]:
        beam('Cover',(155.61+d,-30.88,4.611),(155.53+d,-45.731,7.847),.127,.065,IRON)
def build():
    rng.seed(1881)
    court();advocate();flesh()
    world.status()
