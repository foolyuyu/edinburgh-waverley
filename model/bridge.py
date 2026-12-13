"""The iron deck above Waverley, butter-coloured cast panels and station throat."""
from ridge import *
B='05  Waverley Bridge'
def lamp(x,y,z,sign=1,h=7.86,on=True,mat='Cast'):
    # Inverted acorn pendant on a fluted shaft. Arm points back over the carriageway.
    u=sign;f=Frame((x,y),(x+u,y));S=h/7.86
    prof=[(-.19,.231),(.066,.239),(.103,.263),(.154,.246),(.202,.233),(.232,.207),(.86,.195),(.938,.225),(.999,.237),(1.085,.23),(1.121,.211),(1.232,.196),(1.354,.133),(1.469,.124),(1.498,.159),(1.529,.154),(1.656,.114),(2.192,.103),(5.17,.087),(6.616,.079),(6.701,.132),(6.805,.152),(6.866,.134),(6.906,.115),(7.085,.125),(7.104,.151),(7.163,.142),(7.215,.089),(7.48,.073),(7.559,.124),(7.627,.143),(7.652,.062)]
    spindle(mat,x,y,[(z+a*S,b*S)for a,b in prof],16,key=IRON,smooth=True)
    for a,r in [(.33,.212),(.862,.214),(1.064,.244),(1.551,.152),(6.827,.141),(7.134,.149)]:
        spindle('Edge',x,y,[(z+(a-.019)*S,r*S),(z+a*S,(r+.012)*S),(z+(a+.036)*S,r*S)],16,key=IRON)
    for i,j in circle(10):
        tube('Iron green',(x+.101*i,y+.101*j,z+1.645*S),(x+.08*i,y+.08*j,z+6.635*S),.014,5,key=IRON)
        tube('Iron dark',(x+.199*i,y+.199*j,z+.374*S),(x+.191*i,y+.191*j,z+.825*S),.012,5,key=IRON)
    for i,j in circle(4,pi/4):spindle('Steel',x+i*.229,y+j*.229,[(z+.063,.027),(z+.109,.025)],6,key=IRON)
    ball('Iron green',(x,y,z+7.724*S),.122,10,IRON)
    finial((x,y,z+7.76*S),.359,'Iron',IRON)
    def rod(pts,r=.037):pipe(mat,[f.p(a*S,0,z+b*S)for a,b in pts],r*S,8,IRON)
    rod([(-.218,7.276),(.296,7.276),(.82,7.26),(1.46,7.242),(1.697,7.22),(1.784,7.119),(1.784,6.986)],.046)
    rod([(.073,6.597),(.221,6.627),(.371,6.75),(.46,6.923),(.639,7.117),(.859,7.2),(1.326,7.249)])
    rod([(.017,7.589),(.513,7.426),(1.065,7.275)],.025)
    # Cast scrolls, leaf tips and two beaded edges turn the triangular web into open work.
    rod([(.143,7.209),(.143,6.529),(.389,6.781),(.682,6.982),(1.164,7.207)],.022)
    rod([(.089,7.185),(.587,7.177),(1.243,7.179),(1.428,7.229)],.019)
    for a,b,r in [(.274,6.946,.137),(.506,7.068,.085),(.477,6.865,.049),(.825,7.102,.047),(.225,6.713,.071),(.933,7.389,.081)]:
        rod([(a+cos(q)*r,b+sin(q)*r)for q in np.linspace(0,2*pi,16)],.022)
    for a,b in [(.23,6.959),(.513,7.097),(.927,7.372)]:
        for j in range(5):
            t=j*tau/5
            ball(mat,f.p((a+.041*cos(t))*S,0,z+(b+.041*sin(t))*S),.032,6,IRON)
    p=f.p(1.784*S,0)
    spindle('Iron',*p,[(z+a*S,b*S)for a,b in [(6.588,.496),(6.618,.501),(6.666,.434),(6.704,.381),(6.731,.325),(6.821,.254),(6.901,.26),(6.927,.225),(6.934,.12),(7.043,.112)]],18,key=IRON)
    spindle('Mantle light' if on else 'White rail',*p,[(z+a*S,b*S)for a,b in [(6.302,.071),(6.321,.131),(6.372,.182),(6.441,.233),(6.485,.267),(6.599,.285)]],16,key='Opal glass',smooth=True)
    spindle('Iron',*p,[(z+6.276*S,.061),(z+6.299*S,.096),(z+6.323*S,.081)],12,key=IRON)
    if on:light('Acorn lamp',xyz(p,z+6.107*S),(1,.673,.347),158,.31)
def panel(f,z0,z1,mat='White rail',kind=0):
    L=f.L;n=max(1,round(L/2.389))
    def g(t):return lerp(z0,z1,t/L)
    def band(m,l,r,a,b,d0,d1,key):
        q=[f.p(x,d,g(x)+h) for d in [d1,d0]for x,h in [(l,a),(r,a),(r,b),(l,b)]]
        face(m,q[:4],key=key);face(m,q[4:][::-1],key=key);ribbon(m,q[4:],q[:4],True,key=key)
    for i in range(n):
        l=i*L/n;r=(i+1)*L/n
        if kind==0:
            band(mat,l,r,-.15,1.243,-.199,.026,WALL)
            band(mat,l+.033,r-.033,.018,1.216,.024,.064,TRIM)
            for a,b in [(.039,.195),(1.041,1.151),(1.174,1.244)]:
                band(mat,l,r,a,b,.055,.154,TRIM)
            for a,b in [(.226,.248),(.981,1.02),(.31,.352),(.874,.906)]:band(mat,l+.24,r-.24,a,b,.062,.091,TRIM)
            for x in [l+.214,r-.214]:
                band(mat,x-.063,x+.063,.164,1.145,.032,.139,TRIM)
                band(mat,x-.039,x+.039,.215,1.035,.123,.157,TRIM)
            # Raised central panel
            band(mat,l+.371,r-.371,.371,.853,.063,.082,TRIM)
            for x in [l+.349,r-.349]:band(mat,x-.031,x+.031,.308,.905,.062,.094,TRIM)
            band('Pumice',l,r,1.236,1.301,-.226,.163,TRIM)
            band('Band',l,r,-.067,.056,-.231,.164,TRIM)
        else:
            band('Weather',l,r,-.38,1.073,-.311,.211,WALL)
            band('Coping',l,r,1.059,1.226,-.336,.258,TRIM)
            for x in np.arange(l+.213,r-.11,.49):ball('Bronze',f.p(x,.225,g(x)+.281),.023,6,IRON)
        if i%5==0 or not kind:
            d=0
            f.b(mat if not kind else 'Band',l,d,g(l)+.628,.204,.446,1.343,TRIM)
            f.b(mat if not kind else 'Coping',l,d,g(l)+1.26,.274,.512,.108,TRIM)
            f.b(mat if not kind else 'Coping',l,d,g(l)+1.325,.214,.42,.068,TRIM)
            if not kind:
                for z in [.297,.934]:tube('Tin',f.p(l,.222,g(l)+z),f.p(l,.238,g(l)+z),.024,7,key=IRON)
def parapets():
    group(B+'/01  Enamelled panels and stone parapets')
    for a,b,x,t in [(13.3,31,-9.38,1),(31,62,-9.38,0),(62,83,-9.38,0),(83,122.282,-9.38,0),(22.67,34.471,12.12,1),(34.471,60.944,12.12,0),(60.944,63.42,12.12,1),(76.39,81.212,12.12,1),(102.32,122.282,12.12,1),(125,145.,12.12,1)]:
        f=Frame((x,b),(x,a)) if x>0 else Frame((x,a),(x,b))
        panel(f,zside(*f.p(0)),zside(*f.p(f.L)),kind=t)
    for x,a,b in [(12.367,5.,63.571), (12.367,76.346,157.),(-9.539,12.,123.)]:
        for y in np.arange(a,b,.98):
            z=zside(x,y)
            box('Base',x+(.115 if x>0 else 0),y,z-.198,.944,1.018,.381,0,'Bed')
    group(B+'/02  Lamps')
    for (x,y),t in points:
        if t.get('highway')=='street_lamp' and -9<=x<10 and 14<=y<203:lamp(x,y,zside(x,y),1 if x<0 else -1,7.84,True)
    for x,y in [(11.83,6.814),(-19.08,3.71)]:lamp(x,y,zside(x,y),-1 if x>0 else 1,7.397)
    # Painted crossing poles with Belisha beacons.
    group(B+'/03  Crossing')
    for x in [-5.771,5.854]:
        for y in [9.192,14.225]:
            z=zside(x,y)
            spindle('Cast',x,y,[(z-.11,.103),(z+.23,.101),(z+.326,.068)],10,key=IRON)
            for i in range(9):spindle('White' if i%2 else 'Cast',x,y,[(z+.29+.266*i,.066),(z+.29+.266*(i+1),.066)],10,key=IRON)
            spindle('Cast',x,y,[(z+2.667,.058),(z+2.805,.147)],10,key=IRON)
            ball('Beacon',(x,y,z+2.915),.174,13,IRON)
            if y>11.5:light('Crossing',(x,y,z+2.915),(1,.37,.051),6.,.216)
    for x in [-3.95,4.153]:
        for y in [8.86,14.61]:
            for q in range(6):
                for r in range(7):
                    a=(1 if x>0 else -1)*(5.78+r*.101);b=y+q*.112-.307
                    z=zside(a,b)
                    spindle('Ochre paint',a,b,[(z+.002,.026),(z+.019,.021)],6,key='Tactiles')
def deck():
    group(B+'/04  Ironwork under the bridge')
    for j,y in enumerate(np.arange(15.9,156.,4.01)):
        z=zbridge(y)
        # Incline the upper deck with the road. A flat four metre bay would emerge through the asphalt.
        for j0 in range(2):
            y0=y-2.022+2.022*j0
            obox('Granite',(1.55,y0+1.011,zbridge(y0+1.011)-.697),(11.0465,0,0),(0,1.012,(zbridge(y0+2.022)-zbridge(y0))*.5),(0,0,.478),WALL)
        for x in (-9.38,12.45):
            box('Iron green',x,y,z-1.025,.227,4.013,1.378,0,IRON)
            for h in [-.355,-1.538]:box('Iron',x,y,z+h,.531,4.021,.125,0,IRON)
        box('Iron green',1.53,y,z-1.283,21.558,.186,.91,0,IRON)
        box('Iron dark',1.53,y,z-1.709,21.711,.461,.114,0,IRON)
    for y in [26.914,56.627,80.583,107.576,138.354]:
        for x in [-7.12,1.58,10.096]:
            if y==80.583 or y==107.576 and x<5.:continue
            z=zbridge(y)
            spindle('Iron green',x,y,[(-10.9,.462),(-9.55,.478),(-9.387,.374),(z-2.92,.342),(z-2.516,.468),(z-2.037,.641),(z-1.736,.682)],10,key=IRON)
            for d in [-1,1]:beam('Iron green',(x,y,z-3.781),(x,y+d*2.572,z-1.441),.25,.37,IRON)
            box('Granite',x,y,-10.32,1.312,1.272,1.525,0,WALL)
    # Stepped pedestrian drop between the station roofs
    h=zside(12.45,69.782)
    box('Walk',13.43,69.482,h-.19,2.482,12.875,.37,0,WALL)
    for a in [63.476,76.203]:
        railing(Frame((12.398,a),(23.,a)),[h,h-1.36],1.179,m='Iron green')
    stair('Station',(45.397,69.889),(14.164,69.889),-9.408,h,59,8.428,'Granite',True)
    # Westward fan of actual tracks, under the bridge.
    group(B+'/05  Waverley · permanent way')
    box('Trackbed',0,79.2,-10.898,564.,109.74,.551,0,WALL)
    for i,(pts,t) in ways.items():
        if t.get('railway')!='rail':continue
        if not any(-233<x<246 and 20<y<149 for x,y in pts):continue
        for p,q in pairs(pts):
            if dist(p,q)<.05:continue
            f=Frame(p,q)
            if abs(f.y-79.)>98 or abs(f.x)>335:continue
            z=-10.396
            f.b('Ballast',f.L*.5,0,z-.19,f.L+.04,3.37,.262,WALL)
            for d in [-.7175,.7175]:
                f.b('Rust',f.L*.5,d,z+.059,f.L+.095,.096,.14,IRON)
                f.b('Rail',f.L*.5,d,z+.151,f.L+.075,.072,.061,IRON)
            if abs(f.x)<222:
                for t0 in np.arange(.44,f.L,.86):f.b('Wood',t0,0,z-.041,.237,2.519,.159,WALL)
            beam('Tin',f.p(0,0,z+5.85),f.p(f.L,0,z+5.85),.019,.019,IRON)
def sawtooth():
    group(B+'/06  Waverley · glazed train shed')
    # North and south runs span a central access ramp. Leaded glazing sits over open iron trusses.
    for y0,y1,x0,x1,base in [(35.84,62.336,13.344,169.88,-1.54),(74.605,111.17,30.324,168.93,-1.075),(111.295,149.713,22.417,169.519,-1.048),(32.754,151.211,168.7,291.,-.517)]:
        L=x1-x0;N=round(L/6.581);width=L/N
        for j in range(N):
            x=x0+width*j;peak=base+1.434;mid=x+width*.5
            for d in [-1,1]:
                xx=mid+d*width*.5
                slate_panel((mid,y0,peak),(mid,y1,peak),(xx,y1,base),(xx,y0,base),'Skylight','Glass')
                for y in [y0,y1]:
                    beam('White rail',(mid,y,peak+.033),(xx,y,base+.033),.128,.155,IRON)
                    beam('Iron green',(mid,y,peak-.231),(xx,y,base-.311),.128,.146,IRON)
                    beam('Iron green',(mid,y,base-.76),(xx,y,base-.73),.159,.164,IRON)
                for xj in np.linspace(mid,xx,6)[1:-1]:
                    hi=lerp(peak,base,abs((xj-mid)*2/width))
                    box('Leaded',xj,(y0+y1)/2,hi+.015,.052,y1-y0,.044,0,IRON)
                for y in np.arange(y0+1.68,y1,1.68):
                    beam('Zinc',(mid,y,peak+.026),(xx,y,base+.019),.051,.059,IRON)
                for y in np.arange(y0+.127,y1,9.5):
                    beam('Iron green',(mid,y,peak-.148),(xx,y,base-.202),.161,.17,IRON)
            box('White rail',mid,(y0+y1)*.5,peak+.085,.179,y1-y0,.148,0,IRON)
            box('Iron green',x,(y0+y1)*.5,base,.285,y1-y0,.382,0,IRON)
            if j%2==0:
                for y in np.arange(y0+.326,y1,12.59):
                    if 35.<y<40. or 77.<y<87. or 88.<y<104. or y>123. and y<141.:continue
                    spindle('Iron green',x,y,[(-10.732,.204),(base-1.33,.129),(base-.541,.411),(base,.525)],9,key=IRON)
        for x in [x0,x1]:
            box('Zinc',x,(y0+y1)*.5,base-.18,.21,y1-y0,.59,0,IRON)
            for y in np.arange(y0,y1-.5,2.547):beam('Iron green',(x,y,base-.161),(x,min(y1,y+2.547),base-1.018),.106,.127,IRON)
    world.status()
def arcade(f,z,top,n,stone='Station',trim='Pumice',entry=-1,lit=True):
    w=f.L/n
    for i in range(n):
        x=(i+.5)*w;g=f.offset(i*w,(i+1)*w);r=w*.361;s=top-r-.663;cx=w*.5
        foot=z(x) if callable(z)else z
        g.pane(stone,0,w,foot-1.93,top,.0,WALL)
        g.pane('Pane warm' if not lit else 'Pane',cx-r,cx+r,foot+.312,s,.047,GLASS)
        archfill(g,cx,s,r,.047,'Pane grey',1,21)
        arch(g,cx,s,r,w*.068,.165,trim,1.,19,True)
        for q in [-1,1]:
            g.b(trim,cx+q*r,.091,(s+foot+.165)*.5,.183,.195,s-foot+.26,TRIM)
        for q in np.linspace(0.,pi,9)[1:-1]:
            g.line('Sash B',cx,s,cx+cos(q)*r,s+sin(q)*r,.068,.037,.029,TIMBER)
        g.b('Sash B',cx,.079,s,.741*w,.078,.072,TIMBER)
        ledge(g,s-.074,trim,.171,.101)
        if i==entry:
            g.b('Charcoal',cx,.128,(s+foot)*.5,w*.717,.213,s-foot,SHOP)
            for q in [-1,1]:
                g.pane('Pane warm',cx+q*w*.157-w*.138,cx+q*w*.157+w*.138,foot+.32,s-.178,.246,GLASS)
                g.b('Steel',cx+q*.099,.322,foot+1.179,.037,.066,.621,SHOP)
            g.b('Gilt',cx,.231,s-.119,w*.72,.098,.127,SHOP)
        else:
            for j in [-1,0,1]:g.b('Sash B',cx+j*r*.5,.091,(s+foot)*.5,.033,.042,s-foot-.244,TIMBER)
            for a in [foot+.99,s-.508]:g.b('Sash B',cx,.092,a,r*2,.041,.043,TIMBER)
            g.b(trim,cx,.051,foot+.165,r*2+.051,.171,.333,TRIM)
        pilaster(g,.014,foot-.159,s+.087,.367,.267,trim)
    cornice(f,top-.152,.374,.324,trim,False)
    f.b('Coping',f.L/2,-.1,top+.114,f.L+.2,.775,.198,ROOF)
def rail_sign(f,x,z):
    f.b('White',x,.457,z,.832,.166,.718,SHOP)
    f.b('Sign blue',x,.449,z-.487,.824,.154,.233,SHOP)
    f.txt('Waverley',x,z-.487,.536,.142,'White','Sans',.669)
    for h in [-1,1]:
        f.b('Signal red',x,.549,z+h*.105,.712,.025,.066,SHOP)
        f.line('Signal red',x-h*.125,z+.286*h,x+h*.205,z+.105*h,.55,.032,.07,SHOP)
        f.line('Signal red',x+h*.205,z+h*.105,x-h*.125,z-.097*h,.55,.032,.07,SHOP)
    f.b('Iron',x,.041,z,.045,.69,.089,IRON)
def station():
    group(B+'/07  South screen · round corner')
    # The old parcels depot on the left of the bridge.
    f=Frame((12.949,22.876),(13.019,7.375))
    arcade(f,.35,5.359,4,'Station','Pumice',2)
    f.txt('T R A V E L H U B',9.632,3.949,.287,.321,'White','Sans',3.158)
    g=Frame((13.019,7.375),(16.881,4.15))
    arcade(g,.285,5.359,1,'Pale','Pumice',0)
    g.b('Carmine',g.L*.5,.33,3.43,3.73,.106,.65,SHOP)
    g.txt('L O T H I A N',g.L*.5,3.44,.401,.327,'White','Sans',3.117)
    f=Frame((27.,21.752),(12.949,22.876))
    arcade(f,-.145,5.338,4,'Stuart','Band',-1,False)
    rail_sign(f,f.L-1.013,4.179)
    rail_sign(Frame((13.419,22.877),(12.944,14.544)),1.146,4.68)
    f=Frame((16.881,4.15),(44.76,5.418))
    arcade(f,lambda q:zside(*f.p(q)),5.393,7,'Station','Dressed',3)
    for i in [2.062,10.11,17.939,25.986]:
        f.b('Black',i,.206,2.251,2.639,.294,.61,SHOP)
        f.txt('D U N G E O N',i,2.23,.371,.277,'Carmine','Condensed',2.391)
    for i in range(4):
        a,b=[(13.06,22.99),(27.,21.752),(44.727,21.934),(44.76,5.418),(16.881,4.15)][i:i+2]
        g=Frame(a,b)
        g.pane('Whinstone',0,g.L,-10.417,-1.16,0,WALL)
        if i==1:facade(g,-1.16,5.278,'Stuart',[(.769,1.896,2.992)],5,1,panes=3)
    triangulated('Leaded',Polygon([(13.019,7.375),(12.949,22.876),(44.74,21.941),(44.76,5.418),(16.881,4.15)]),5.362,key=ROOF)
    # Roof balusters, service intake louvres and ventilation stacks
    railing(Frame((13.222,7.37),(13.149,22.812)),5.37,.66,-.452,'Iron green',.158)
    for x in [19.21,29.86,35.85,42.18,51.36,58.27,67.15]:
        box('Zinc',x,13.865,5.778,2.476,2.183,1.15,0,ROOF)
        for a in range(6):box('Iron',x,14.988,5.561+a*.129,2.31,.061,.053,0,ROOF)
        spindle('Tin',x+2.22,16.832,[(5.189,.172),(6.366,.157),(6.447,.32),(6.59,.27)],10,key=ROOF)
    group(B+'/08  Roof of the Market Street galleries')
    f=Frame((44.76,5.42),(79.91,4.12))
    facade(f,-7.921,5.291,'Station',[(-1.471,1.563,2.309),(1.46,1.563,2.318)],10,2,'Sash dark','Granite',1,3)
    cornice(f,5.212,.368,.29,'Band')
    ledge(f,1.021,'Sill',.21,.228)
    for x in [1.,11.012,23.26,33.81]:pipework(f,x,-2.678,5.258)
    for x,name in [(7.112,'S T   C H R I S T O P H E R ’ S'),(23.3,'B E L U S H I ’ S')]:
        f.b('Black',x,.163,.343,6.81,.167,.793,SHOP)
        f.txt(name,x,.355,.26,.341,'White','Sans',6.433)
    for x in [4.99,24.689]:door(f,x,zside(*f.p(x)),1.69,3.088,'Blue','Sill')
    f=Frame((79.91,4.12),(140.485,3.451))
    for l,r,j in [(0.,26.52,4),(26.54,36.64,2),(36.67,f.L,4)]:
        t=f.offset(l,r)
        if j==2:
            shopfront(t,-2.902,2.263,'F R U I T M A R K E T','Charcoal','White','books',-1,True,False,False,1,'Sans')
            t.pane('Pumice',0,t.L,2.263,5.194,0,WALL)
        else:
            facade(t,-6.,5.194,'Pumice',[(-2.121,3.633,4.794)],j,1,'Iron','Pallor',0,2)
            t.txt('FRUITMARKET' if l==0 else 'CAFÉ     BOOKSHOP',t.L*.5,3.728,.19,.681,'Black','Sans',t.L*.75)
        cornice(t,5.08,.328,.274,'Leaded',False)
    for p0,p1 in [((140.48,3.45),(140.551,18.976)),((140.551,18.976),(80.052,20.57)),((80.052,20.57),(44.708,21.941))]:
        f=Frame(p0,p1);facade(f,-10.763,5.164,'Silver',[(-2.717,1.616,3.245),(.956,1.7,2.183)],round(f.L/4.51),0,panes=3)
    triangulated('Leaded',Polygon([(44.76,5.42),(79.91,4.12),(140.485,3.451),(140.551,18.976),(80.052,20.57),(44.708,21.941)]),5.217,key=ROOF)
    group(B+'/09  The Booking Office')
    f=Frame((12.712,102.343),(12.851,81.194))
    arcade(f,.01,4.387,6,'Render','Whitewash',2)
    for u in np.linspace(.044,f.L-.073,7):
        for off in (-.227,.227):
            pilaster(f,u+off,-.134,3.872,.246,.196,'Whitewash')
    for j in range(7):
        a,b=f.p(j*f.L/6,-.223)
        spindle('Iron green',a,b,[(5.213,.12),(5.38,.111),(5.415,.092),(5.491,.074),(5.612,.054),(6.507,.031),(6.594,.069),(6.682,.071),(6.721,.109)],10,key=IRON)
        ball('Porcelain globe',(a,b,6.886),.199,14,IRON)
    ledge(f,5.315,'Whitewash',.376,.236)
    ledge(f,5.487,'Cap',.418,.152)
    for x in [5.291,12.279,15.892]:
        f.b('Iron green',x,.198,2.817,2.711,.179,.576,SHOP)
        f.txt('THE  BOOKING  OFFICE',x,2.826,.31,.224,'Gilt','Roman',2.484)
    ledge(f,4.395,'Iron green',.236,.171)
    f.b('Iron green',f.L*.5,.155,4.944,f.L-.3,.18,.644,SHOP)
    f.txt('T H E    B O O K I N G    O F F I C E',f.L*.5,4.941,.254,.624,'Gilt','Roman',f.L*.86,.012)
    for a,b in [((12.709,102.341),(21.223,102.279)),((21.223,102.279),(21.137,110.792)),((21.137,110.792),(30.033,110.894)),((30.033,110.894),(30.355,74.47)),((30.355,74.47),(23.244,74.53)),((23.244,74.53),(23.188,81.204)),((23.188,81.204),(12.851,81.194))]:
        g=Frame(b,a)
        if a==(12.709,102.341):
            g.pane('Render',0,g.L,-2.,5.326,0,WALL)
            for q in (g.L-.215,g.L-1.041,g.L-3.486,g.L-4.198,g.L-6.761,g.L-7.354):
                pilaster(g,q,-.53,4.144,.332,.171,'Whitewash')
            for q in (g.L-2.259,g.L-5.501):
                g.pane('Pane',q-.864,q+.864,.481,2.912,.089,GLASS)
                archfill(g,q,2.912,.864,.089,'Pane grey')
                # Radial casements and secondary glazing behind the abutment at the station.
                for a0 in np.linspace(0.,pi,11)[1:-1]:
                    g.line('Sash B',q,2.912,q+.859*cos(a0),2.912+.859*sin(a0),.129,.029,.026,TIMBER)
                arch(g,q,2.912,.292,.035,.128,'Iron green',1.,11,False,.104,False,TIMBER)
                g.pane('Pane pale',q-.801,q+.801,.582,2.881,.095,GLASS)
                for j in range(2):
                    g.b('Sash B',q,.124,1.356+j*.767,1.71,.037,.042,TIMBER)
                for u in (-1,1):
                    g.b('Coal',q+u*.884,.19,2.891,.281,.184,.116,TRIM)
                arch(g,q,2.912,.864,.118,.15,'Whitewash')
                g.b('Sash',q,.104,2.906,1.727,.071,.094,TIMBER)
                for d0 in (-.418,.418):
                    g.b('Sash',q+d0,.113,1.693,.038,.037,2.414,TIMBER)
                ledge(g,.482,'Whitewash',.21,.156,q-1.112,q+1.112)
            for z0,d0 in [(4.164,.257),(4.381,.191),(5.313,.322),(5.467,.369)]:ledge(g,z0,'Whitewash',d0,.169)
        else:arcade(g,-.248,4.386,max(2,round(g.L/3.485)),'Silver','Sill',-1,False)
        g.pane('Base',0,g.L,-10.612,-1.134,0,WALL)
    triangulated('Leaded',footprint(377738789),4.359,key=ROOF)
    for x in (16.634,20.617,24.697):
        box('Leaded',x,91.842,4.662,1.202,13.051,.51,0,ROOF)
    # Bronze caps and gilded letters face the descent south from Princes Street.
    f=Frame((21.223,102.279),(12.709,102.341))
    f.b('Render',f.L/2,.123,4.871,f.L,.156,.681,SHOP)
    f.txt('THE  BOOKING  OFFICE',f.L/2,4.864,.219,.409,'Coal','Roman',f.L-.44,.018)
    # Green weathered copper coping, painted frames and an intermediate moulding.
    for a0,z0 in [(.104,5.58),(.199,4.197)]:
        f.b('Iron green',f.L*.5,a0,z0,f.L+.084,.441,.052,TRIM)
    for u in np.linspace(.16,f.L-.146,19):f.b('Whitewash',u,.148,4.107,.151,.136,.147,TRIM)
    for x in [1.805,8.106,14.263,19.557]:wall_lamp(Frame((12.712,102.343),(12.851,81.194)),x,3.666,.787,.52)
    world.status()
def build():
    rng.seed(1902);parapets();deck();sawtooth();station()
