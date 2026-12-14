"""Castlehill from the former Highland Kirk to the castle esplanade.

Street elevations of the Assembly Hall, the Outlook Tower, the reservoir
and the tenements are independent from the low-detail perimeter model.
"""
from hillplan import *
from bowmasonry import *
from highkirk import inked,hood
from gateway import flag
from lawnmarket import rowlights
from highkirk import AZ
from hillground import curbz
C='25  Castlehill'
north_sites={43365583,288667738,288667737,288667736,279451603,43013024}
south_sites={42997991,279449795,303970698,279449796,42997995,42997996,42997997,279449793,288701490,303970704}
sites=north_sites|south_sites
def ground_at(f,x):
    return curbz(*f.p(x,.51))
def plainback(i,keep,b,t,m,windows=(),light=.093,roof=True):
    frames=edges(i)
    for j,g in enumerate(frames):
        if j in keep:continue
        if g.L<2.06 or j not in windows:
            g.pane(m,0.,g.L,b-3.83,t,.0,WALL)
            continue
        n=max(1,round(g.L/2.898))
        rows=[(v,1.086,1.817)for v in np.arange(t-2.631,b,-3.391)]
        facade(g,b-4.331,t,m,rows,n,1,'Sash B','Band',1,2,light)
        ledge(g,t-.173,'Band',.29,.247)
        if g.L>4.4:pipework(g,.302,b,t)
    if roof:triangulated('Blue slate',parcel(i),t-.04,ROOF)
    return frames
def capwall(f,z,height=.729,w=2.412,m='Lothian stone',cap='Weather'):
    n=max(1,round(f.L/w))
    step=f.L/n
    f.b(m,f.L*.5,-.284,z-.364,f.L,.561,.741,WALL)
    for j in range(n):
        x=(j+.5)*step
        span=step*.539
        f.b(m,x,-.274,z+height*.5,span,.574,height+.016,WALL)
        f.b(cap,x,-.247,z+height,span+.129,.721,.126,TRIM)
        for k in [-1,1]:
            a=x+.25*k*(step+span)
            f.b(cap,a,-.238,z,(step-span)*.5+.023,.699,.136,TRIM)
def reed(f,x,z,r,tone='Band',d=.087):
    # Leaf drops cut into the fillet below a hood mould.
    for i in [-1,1]:
        f.line(tone,x,z-.181,x+r*i,z+.113,d,.098,.056,ORN)
        ball(tone,f.p(x+r*i,d,z+.121),.068,6,ORN)
    ball(tone,f.p(x,d,z-.176),.071,7,ORN)
def hall_light(f,x,z,w,h,n=3,m='Band',raised=False):
    u=x-w*.5
    t=z+h
    # Three tall, individually leaded windows recessed behind ashlar mouldings.
    f.pane('Soot',u,u+w,z,t,.021,GLASS)
    for j in range(n):
        a=u+w*(j+.5)/n
        width=w/n-.097
        v=t-.37
        if raised:v+=.382 if j==1 else .19
        f.pane('Pane chapel',a-.469*width,a+.469*width,z+.048,v,.062,GLASS)
        for k in range(3):
            f.b('Iron dark',a+width*(k-1)*.285,.1,(z+v)*.5,.021,.023,v-z,IRON)
        for k in np.arange(z+.334,v,.347):
            f.b('Iron dark',a,.108,k,width,.022,.021,IRON)
        for k in [-1,1]:
            f.line(m,a+k*.5*width,v-.119,a,v+.257,.158,.149,.07,TRIM)
            f.line(m,a+k*.476*width,v-.182,a+k*.126*width,v-.103,.145,.112,.043,TRIM)
        f.b(m,a,.174,z+.097,width+.102,.231,.121,TRIM)
    for j in range(n+1):
        a=u+w*j/n
        f.b(m,a,.131,z+h*.5,.114,.226,h+.058,TRIM)
        f.b('Weather',a,.241,z+h*.5,.051,.061,h+.074,TRIM)
    for i in (-1,1):
        f.b(m,x+i*(w*.5+.094),.057,z+h*.5,.157,.244,h+.168,TRIM)
        f.b('Soot',x+i*(w*.5+.213),.011,z+h*.5,.038,.058,h+.267,TRIM)
    if raised:
        hood(f,x,t-.136,t-.136,w*.5+.173,.134,.123,'Band',.66)
        hood(f,x,t-.11,t-.11,w*.5+.264,.178,.087,'Sill',.718)
        for side in [-1,1]:
            for k in range(5):
                v=(k+.21)/5
                reed(f,x+side*(w*.5+.225)*(1-v**1.829),t+.051+v*w*.438,.081,'Weather',.197)
        finial(f.p(x,.203,t+w*.466),.66,'Band')
    else:
        ledge(f,t+.18,'Sill',.216,.162,u-.24,u+w+.24)
        for q in [u-.209,u+w+.209]:reed(f,q,t-.074,.1)
    ledge(f,z-.1,'Band',.261,.191,u-.197,u+w+.197)
def hall_door(f,x,z,w=2.53,h=2.871):
    r=w*.5
    t=z+h
    section=f.offset(x-r-.361,x+r+.361)
    # Double oak leaves in a basket arch. The recessed approach is deliberately uneven.
    x=section.L*.5
    g=section
    cutround(g,x,r,z-.733,t,39.451,'Pale ashlar',-.651,r*.702)
    archfill(g,x,t,r,-.618,'Honey whisky',.703,23,k=SHOP)
    g.b('Ochre lime',x,-.656,z+h*.5,w,.105,h,SHOP)
    for j in range(20):
        d=(j-9.5)*w/20
        reach=r*.697*sqrt(1.-(d/r)**2)
        g.b('Ochre lime',x+d,-.592,z+.5*(h+reach),w/20-.006,.063,h+reach,SHOP)
    g.b('Band',x,-.564,t,w,.12,.052,SHOP)
    for side in (-1,1):
        g.b('Honey whisky',x+.012*side,-.547,z+h*.5,.018,.033,h,SHOP)
        g.b('Brass',x+.082*side,-.532,z+1.121,.044,.092,.361,IRON)
        ball('Brass',g.p(x+.08*side,-.464,z+1.118),.061,7,ORN)
    for k in range(4):
        d=-.476+k*.193
        m=['Weather','Band','Plinth','Pale ashlar'][k]
        arch(g,x,t,r+k*.049,.099,d,m,.704,19,False,d-.231,False)
        for side in [-1.,1.]:
            g.b(m,x+side*(r+k*.051),d-.089,z+h*.5,.095,.251,h+.073,TRIM)
    g.b('Granite',x,-.113,z-.061,w+.17,1.322,.171,TRIM)
    return section
def assembly():
    group(C+'/03  General Assembly Hall/Castlehill parapet')
    fs=edges(43365583)
    for j,f in enumerate(fs[1:4]):
        L=f.L
        z=[45.814,45.359,45.297][j]
        m='Pale ashlar' if j==2 else 'Lothian stone'
        if j==0:
            bays=[(2.071,2.126,2.813,3),(6.971,2.216,2.846,3),(11.93,1.985,2.88,3)]
            doors=[(3.786,36.191,1.542)]
        elif j==1:
            bays=[(2.637,2.333,2.933,3),(7.756,2.193,2.958,3)]
            doors=[]
        else:
            bays=[(3.873,1.591,2.689,2),(9.089,2.673,3.384,3),(14.451,1.611,2.682,2)]
            doors=[(15.46,34.477,2.438)]
        inked(f,39.45,z,[(x,40.97,w,h)for x,w,h,n in bays],m)
        left=.0
        for x,b,w in doors:
            lo=x-w*.5-.361
            f.pane(m,left,lo,27.,39.451,.0,WALL)
            hall_door(f,x,b,w,2.151 if j==0 else 2.664)
            left=x+w*.5+.361
        f.pane(m,left,L,27.,39.451,.0,WALL)
        if j==0:
            for x in [1.229,6.22,11.956]:
                window(f,x,36.981,1.161,2.038,'Sash','Sill',2,0,2,False,'Pane grey')
        elif j==1:
            for x in [1.31,5.173,9.372]:
                window(f,x,36.434,1.194,2.281,'Sash','Sill',2,0,2,False,'Pane')
        else:
            x=5.122
            tracery(f,x,35.903,2.088,2.779,'Band','Pane smoked',3,.033)
            arch(f,x,37.477,1.433,.091,.303,'Band',.941,17,False,.03,False)
            for a,b in [(.0,3.61),(6.593,13.741),(17.191,L)]:
                ledge(f,37.322,'Band',.124,.185,a,b)
            f.b('Oxide green',9.847,.069,38.151,.746,.123,1.343,SHOP)
            f.ring('Cream',9.847,38.151,.137,.691,1.289,.022,.028,SHOP)
            f.txt('ASSEMBLY',9.847,38.364,.169,.105,'Cream','Roman',.567)
            f.txt('HALL',9.847,38.196,.17,.134,'Cream','Roman',.487)
            f.txt('EDINBURGH',9.847,37.831,.17,.067,'Cream','Roman',.481)
            plaque(f,L-.982,38.234,'CASTLEHILL',1.863,.172)
            plaque(f,L-.773,38.621,'ROYAL MILE',1.472,.171)
        for k,(x,w,h,n) in enumerate(bays):
            raised=(k==1 and j==2)
            hall_light(f,x,40.647-.47*raised,w,h,n,'Band',raised)
        if j<2:ledge(f,39.549,'Band',.176,.173)
        for u in ([.234,9.11] if j==0 else [2.85]if j==1 else [.174]):
            pipework(f,u,ground_at(f,u),z+.18,.158,.071,'Cast',.177)
            f.b('Cast',u,.156,z-.136,.347,.213,.485,PIPE)
            ledge(f,z+.073,'Pipe',.314,.103,u-.227,u+.226)
        capwall(f,z,.553 if j!=2 else .679,3.179 if j!=2 else 4.561,m,'Band')
        pitch(f.offset(0,L,-.294),z-.742,9.243,1.772,'Blue slate',m,True)
    group(C+'/03  General Assembly Hall/Spirelets and roofs')
    # The east staircase tower sits behind the parapet. Only its upper
    # storeys rise over the roof line as seen from the main street.
    for j in [0,4,5,6,7,8,9,10,11]:
        g=fs[j]
        z=44.731 if j in (0,4) else 40.181
        if g.L>5.:
            facade(g,24.614,z,'Lothian stone',[(n,1.171,1.904)for n in np.arange(z-2.781,30.,-3.38)],max(2,round(g.L/2.964)),1,'Sash B','Royal',0,3)
        else:g.pane('Lothian stone',0.,g.L,24.614,z,0.,WALL)
        ledge(g,z,'Coping',.292,.348)
    triangulated('Leaded',parcel(43365583),39.367,ROOF)
    for k in range(5):
        f=Frame((-282.71,-131.614+4.02*k),(-249.134,-128.31+4.02*k))
        pitch(f,39.38,3.963,.784,'Zinc','Whinstone')
        for i in range(16):
            f.b('Skylight',1.229+i*2.071,-1.566,40.151,1.41,1.197,.213,ROOF)
    a=.141;c=(-244.142,-128.988);w=6.472
    box('Lothian stone',*c,46.6,w,w,16.72,a,WALL)
    for j in range(4):
        r=a+j*pi*.5
        f=frame_at(c[0]+sin(r)*w*.5,c[1]-cos(r)*w*.5,r,w)
        for h in [45.243,49.23,53.873]:
            ledge(f,h,'Band',.381,.472)
        for t in (45.584,49.661):
            hall_light(f,w*.5,t,2.514,2.842,3,'Band')
        capwall(f,54.911,.782,1.556)
        pilaster(f,.327,41.,55.612,.803,.381,'Lothian stone')
        pinnacle(*f.p(.16,.188),55.16,3.71,.602,'Band')
    for t in [2.41,6.74,11.491]:
        chimney(*fs[1].p(t,-5.857),47.671,fs[1].a,1.341,.731,2.431,3,'Lothian stone')
    group(C+'/04  The Witchery Shop and Pronto')
    for i,j,b,e,t,k,m in [(288667738,11,36.735,45.609,48.41,2,'Lothian stone'),
               (288667737,1,37.311,50.163,51.415,3,'Castle stone')]:
        f=plainback(i,[j],30.161,e,m,[0,2,3,9,10,12])[j]
        h=b+3.447
        L=f.L
        for l,r,name,paint in ([(.0,L,'THE   WITCHERY   SHOP','Charcoal')] if i==288667738 else
                 [(0.,6.864,'P R O N T O','Oxide green'),(6.864,L,'PIZZA','Claret')]):
            q=f.offset(l,r)
            z=ground_at(q,q.L*.5)
            shopfront(q,z,h,name,paint,'Gilt','cafe' if i==288667737 else 'books',1 if r<L else 0,True,False,('PRONTO' if i==288667737 else 'THE|WITCHERY')if l==0. else False,2,'Roman')
            q.b('Band',q.L*.5,-.074,z-.419,q.L,.542,.851,TRIM)
            wall_lamp(q,q.L-.414,h-.531,.552,.41)
        rowlights(f,h,e,4 if k==3 else 3,k,m,1,2,1.024,'Sash' if k==3 else 'Sash black','Band')
        pipework(f,.268,b,e)
        gutter(f,e)
        ledge(f,e-.106,'Coping',.341,.271)
        pitch(f,e,8.761,t-e,'Blue slate',m)
        for u in [1.517,L-1.36]:
            chimney(*f.p(u,-4.312),t+1.361,f.a+pi*.5,1.911,.746,3.31,4,m)
        if k==2:
            for x in [1.981,5.581]:dormer(f,x,e-.511,1.36,1.427,-.368,m,'peak','Sash B')
        else:
            oriel(f,2.41,h+.22,e-.517,2.733,.786,'Wood B','White',k,False,2)

def corbels(f,z,step=.569):
    ledge(f,z,'Band',.467,.243,style=2)
    ledge(f,z+.191,'Stone moss',.478,.087)
    n=round(f.L/step)
    for j in range(n):
        u=(j+.5)*f.L/n
        f.mould('Coping',u-.137,u+.137,z,
                [(-.04,-.553),(.123,-.553),(.149,-.381),(.258,-.327),(.361,-.251),(.394,-.077),(-.04,-.077)],ORN)
def watch(f,u,v,z,r=.917):
    # The lookout has three miniature corner turrets on successive stone corbels.
    x,y=f.p(u,v)
    roundtower(x,y,z-1.962,z,r,'Pale ashlar','Coping',0.,20,True)
    for dx,dy in circle(7,f.a):
        box('Pale ashlar',x+r*.83*dx,y+r*.83*dy,z+.207,r*.444,r*.32,.421,atan2(dy,dx)+pi*.5,TRIM)
        box('Coping',x+r*.83*dx,y+r*.83*dy,z+.419,r*.508,r*.387,.074,atan2(dy,dx)+pi*.5,TRIM)
def outlook():
    group(C+'/05  Camera Obscura/The lower tower')
    fs=plainback(288667736,[0,14,15,16,17],32.51,51.674,'Pale ashlar',[2,4,5,7,10,11])
    f=fs[17];L=f.L
    base=38.497
    # The street-level rooms are limewashed. Five vertical pairings continue up in stone.
    for j,m in enumerate(['Writers white','Pale ashlar']):
        a,b=(32.621,49.314)if j==0 else (49.314,56.552)
        ops=[]
        for h in ([39.673,43.032,46.463] if not j else [49.988,53.214]):
            for k,x in enumerate([1.63,3.529,6.621,9.812,12.934]):
                if not j and h<40 and k in (1,4):continue
                ops.append((x,h,1.139 if not j else 1.294,1.797 if not j else 2.178))
        pierce(f,ops,a,b,m,2,'Sash B','Sill',2 if not j else 3,0,.12)
    g=fs[14]
    x0=g.L*.546
    for j in [0,14,15,16]:
        q=fs[j]
        if q.L>3:
            opts=[]
            for b in ([42.675,45.992,49.811,53.282]if j==14 else [46.92,50.019,53.381]):
                for u in ([q.L*.4]if j==14 else [1.467,5.377,8.284]):
                    opts.append((u,b,1.179,2.231))
            if j==14:opts.append((x0,41.673,1.16,.577))
            pierce(q,opts,32.414,56.552,'Pale ashlar',2,'Sash','Pale',3,0,.11)
            pipework(q,q.L-.327,35.753,56.086)
        else:q.pane('Pale ashlar',0,q.L,32.416,56.554,.0,WALL)
    h=ground_at(g,x0)
    f0=g.offset(.341,g.L-.083,.082)
    f0.b('Band',f0.L*.5,.129,h+3.174,f0.L,.721,.625,SHOP)
    for side in [-1,1]:
        f0.b('Pale ashlar',f0.L*.5+side*1.675,.197,h+1.478,.365,.642,3.01,TRIM)
    f0.pane('Sash black',.016,f0.L-.016,h-.327,h+2.966,.032,SHOP)
    door(f0,f0.L*.5,h,1.672,2.821,'Prussian','Pale ashlar',False,'549',.108)
    capwall(f0.offset(.11,f0.L-.121,.483),h+3.464,.351,1.263,'Pale ashlar','Coping')
    f0.b('Ink blue',f0.L*.5,.547,h+3.16,f0.L,.141,.527,SHOP)
    f0.txt('CAMERA OBSCURA',f0.L*.5,h+3.267,.632,.293,'White light','Condensed',4.751,.008)
    f0.txt('AND  WORLD  OF  ILLUSIONS',f0.L*.5,h+3.032,.632,.143,'Gas','Sans',4.514)
    for x in [.57,f0.L-.57]:
        wall_lamp(f0,x,h+2.91,.873,.49)
        q=f0.offset(x-.43,x+.43,.516)
        q.b('Ink blue',.43,.0,h+1.373,.816,.128,1.718,SHOP)
        q.b('Daylight',.43,.083,h+1.39,.711,.032,1.442,SHOP)
        for k in range(9):
            y=h+1.391+sin(3*k)*.085
            a=k*.73
            q.line(['Bow blue','Vermilion','Ink blue'][k%3],.43,y,.43+.301*cos(a),y+.597*sin(a),.106,.022,.023,SHOP)
    door(f,3.529,38.622,1.258,2.742,'Sash black','Pumice',True)
    f.b('Gunmetal',12.934,.056,39.782,1.571,.209,2.517,SHOP)
    for k in range(12):f.b('Steel',12.934,.154,38.857+k*.137,1.541,.036,.062,IRON)
    for x in [.159,L-.321]:pipework(f,x,37.869,56.168)
    group(C+'/05  Camera Obscura/Turrets and observation deck')
    # Shallow rear block behind the white tower. Top walk is open between the bartizans.
    p=Frame(g.p(0),fs[0].p(fs[0].L))
    for t in [p,g,f,fs[0]]:
        if t is p:t.pane('Pale ashlar',0.,t.L,51.658,56.734,.0,WALL)
        corbels(t,56.341)
        t.b('Pale ashlar',t.L*.5,.177,56.923,t.L+.291,.393,1.018,WALL)
        t.b('Coping',t.L*.5,.169,57.431,t.L+.321,.512,.149,TRIM)
        railing(t,57.486,.437,.076,'Iron dark',.654)
    slab('Leaded',[f.p(0),f.p(L),fs[0].p(fs[0].L),g.p(0),g.p(g.L)],56.218,56.731,ROOF)
    watch(f,.361,.058,58.426,1.061)
    watch(f,L-.401,.016,58.32,.951)
    watch(g,.106,.147,58.334,.936)
    flag(g,1.118,-.148,57.773,4.871,.736)
    flag(f,L-1.174,-.61,57.734,3.796,.717)
    group(C+'/05  Camera Obscura/Octagonal lantern')
    a=f.a;X,Y=-312.22,-140.17
    for z0,z1,r,n,m in [(56.562,61.332,2.314,8,'Writers white'),(61.21,62.53,2.606,8,'Writers white'),
                        (62.5,63.233,1.982,12,'Belfry stone')]:
        spindle(m,X,Y,[(z0,r),(z1,r)],n,key=ROOF,offset=a+pi/n)
        for j in range(n):
            ang=a+j*tau/n
            q=frame_at(X+r*sin(ang)*cos(pi/n),Y-r*cos(ang)*cos(pi/n),ang,2*r*sin(pi/n))
            for u in [.043,q.L-.043]:
                q.b('Charcoal',u,.08,(z0+z1)*.5,.104,.187,z1-z0+.032,TRIM)
            q.b('Charcoal',q.L*.5,.074,z1,q.L+.213,.207,.157,TRIM)
            if z0<57.:
                for v in [z0+.527,z0+1.842,z0+3.146]:q.b('Charcoal',q.L*.5,.009,v,q.L,.091,.059,TRIM)
                q.b('Charcoal',q.L*.5,.041,z1-.202,.157,.388,.441,ORN)
            elif z0<62. and j%2==1:
                q.b('Skylight',q.L*.5,.037,z1-.641,q.L*.861,.124,.782,GLASS)
                q.ring('Charcoal',q.L*.5,z1-.652,.119,q.L*.901,.82,.064,.081,TIMBER)
    from crossing import dome
    dome((X,Y),63.114,1.921,2.276,'Roof',24,.363)
    tube('Zinc',(X,Y,65.214),(X,Y,65.931),.111,9,key=ROOF)
    # Small public telescope behind the upper terrace rail.
    g=fs[14]
    g.cyl('Cast',4.88,-.68,56.747,58.184,.119,10,IRON)
    tube('Gunmetal',g.p(4.687,-.833,58.183),g.p(5.321,.341,58.423),.136,12,.218,key=IRON)
def weaving():
    group(C+'/06  The former Castlehill reservoir')
    fs=plainback(279451603,[4,5,6],31.742,45.315,'Lothian stone',[0,2,7])
    f=fs[5];L=f.L
    floor0=41.376
    ops=[(3.037+3.401*k,42.856,1.143,1.937)for k in range(10) if k>3]
    f.pane('Pale ashlar',0.,1.126,32.521,41.544,.0,WALL)
    f.b('Lothian stone',7.987,-.111,40.248,13.82,.293,3.138,WALL)
    pierce(f.offset(14.852,L),[(x-14.852,z,w,h)for x,z,w,h in ops],41.531,45.535,'Pale ashlar',2,'Sash','Sill',2,0,.04)
    f.pane('Lothian stone',14.852,L,32.416,41.544,0.,WALL)
    for b,t in [(35.,37.25),(37.25,38.167),(38.167,39.084),(39.084,39.971),(39.971,40.863),(40.863,41.51)]:
        ledge(f,t,'Band',.079,.058,14.811,L,0)
    for z,ht,d in [(41.59,.42,.276),(41.287,.158,.212),(45.262,.328,.316),(45.649,.177,.443)]:
        ledge(f,z,'Band',d,ht)
    k=f.offset(1.121,14.94)
    shopfront(k,41.826,44.97,'TARTAN  WEAVING  MILL','Prussian','White','books',-1,True,False,False,2,'Condensed')
    f.pane('Pale ashlar',0.,14.852,44.975,45.611,.0,WALL)
    f.pane('Pale ashlar',0.,1.127,41.521,44.982,.0,WALL)
    # Tall attic sign on the east end of the mill.
    f.b('Lothian stone',L*.5,-.208,46.517,L,.42,1.811,WALL)
    f.b('Coping',L*.5,-.133,47.451,L+.162,.809,.166,TRIM)
    x=L-9.518
    f.b('Ink blue',x,.052,46.432,15.737,.241,1.281,SHOP)
    f.ring('White',x,46.432,.189,15.671,1.178,.051,.031,SHOP)
    f.txt('Tartan Weaving Mill & Exhibition',x,46.42,.218,.937,'White','Condensed',14.427,.015)
    for k in (-1,1):f.line('White',x-7.514,46.45+k*.269,x-6.918,46.45-k*.269,.224,.041,.047,ORN)
    for x in [1.563,13.285,23.6,34.781]:
        pipework(f,x,ground_at(f,x),45.773,.199,.079,'Pipe',.429)
    for x in [5.141,16.46,20.03,26.984]:
        basket(f,x,45.279,0,.652)
    for j in [4,6]:
        g=fs[j]
        if j==6:
            ops=[(1.341+3.077*k,t,1.158,1.877)for k in range(11)for t in (39.224,42.702)]
            pierce(g,ops,30.481,45.388,'Lothian stone',1,'Sash B','Pale',2,0)
        else:
            facade(g,30.448,45.388,'Pale ashlar',[(42.672,1.162,1.888)],8,1,'Sash','Band',0,3)
        for z in (41.738,45.437):ledge(g,z,'Band',.331,.42)
        g.b('Pale ashlar',g.L*.5,-.226,46.713,g.L,.566,2.316,WALL)
        g.b('Coping',g.L*.5,-.247,47.941,g.L,.657,.163,TRIM)
    for j in range(2):
        pitch(f.offset(.231,L-.229,-.483-j*13.994),45.413,13.989,3.642,'Blue slate','Pale ashlar',True)
    for x in [L-1.63,L-4.876,13.11]:
        flag(f,x,-.577,47.266,rng.uniform(3.497,4.418),1.033)
    door(f,13.401,41.244,2.551,3.251,'Bow blue','Dressed',True)
    # Corner drinking fountain. Dark patinated bronze relief below a shallow basin.
    g=fs[4]
    t=g.L-1.197
    z=42.472
    g.b('Band',t,.146,z+.851,1.596,.571,2.256,TRIM)
    g.b('Patinated bronze',t,.511,z+1.056,1.174,.139,.913,ORN)
    g.ring('Oxidised green',t,z+1.061,.598,1.125,.861,.047,.066,ORN)
    for j in (-1,1):
        ball('Patinated bronze',g.p(t+.134*j,.636,z+1.143),(.14,.109,.192),12,ORN)
        for a,b in circle(8):
            ball('Oxidised green',g.p(t+j*.384+.073*a,.64,z+1.186+.073*b),.045,6,ORN)
    g.b('Patinated bronze',t,.719,z+.321,1.406,.809,.412,ORN)
    g.b('Oxidised green',t,.731,z+.513,1.494,.842,.116,ORN)
    g.b('Mulch',t,.761,z+.581,1.346,.743,.048,ORN)
    for i in range(4):copygroup(LIB+'Hanging heather',g.p(t+.292*(i-1.5),.774,z+.62),g.a+i,(.84,.87,.677))
    g.txt('WITCHES’  WELL',t,z+.764,.65,.084,'Gilt','Roman',.939,.001)
    g.b('Bronze',t,.471,z+1.759,1.231,.056,.361,SHOP)
    g.txt('IN  MEMORIAM',t,z+1.813,.516,.074,'Gilt','Roman',.847)
    g.txt('CASTLEHILL    EDINBURGH',t,z+1.693,.521,.056,'Gilt','Roman',1.102)
def build():
    rng.seed(1894)
    assembly()
    outlook()
    weaving()
    world.status()
