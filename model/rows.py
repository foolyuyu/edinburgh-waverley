"""Mapped lots and individually scheduled bays on Cockburn Street and Market Street."""
from crown import *
N='06  Cockburn Street'
K='07  Market Street'
# names reflect the reference survey, shop interiors are interpreted
A='Ashlar';V='Silver';W='Whinstone';S='Stuart';D='Dressed';P='Pale';M='Smoke'
# lot, street endpoints, eave, width in bays, floors above shop, stone, cap type, street order as seen
north=[
 (289919560,(27.36,-37.425),(37.20,-41.71),17.62,3,2,S,'coping',[('THE  MALT  SHOVEL','Forest','bar')]),
 (70836458,(37.20,-41.71),(57.42,-44.95),18.94,6,2,V,'gable',[('E C C O   V I N O','Claret','bar'),('BLUEPRINT   CAFÉ','Prussian','cafe')]),
 (289919563,(57.42,-44.95),(70.06,-46.71),19.711,4,2,W,'peak',[('S T I L L S','Charcoal','gallery'),('GURKHA  CAFÉ','Carmine','cafe')]),
 (289919559,(70.06,-46.71),(76.13,-47.5),22.241,2,3,A,'step',[('W. ARMSTRONG & SON','Bottle green','books')]),
 (289715734,(77.85,-47.41),(87.83,-49.66),21.521,3,2,S,'oriel',[('C O O K I E','Peacock','books'),('M Y S A','Cream','books')]),
 (70836479,(87.83,-49.66),(99.25,-52.34),22.736,4,2,P,'coping',[('EDEN','Violet','books'),('T A B A C','Indigo','books')]),
 (289715731,(100.94,-52.63),(112.39,-56.54),24.511,3,3,V,'gable',[('BARI-UMA','Carmine','cafe'),('THE  WALL','Blue','gallery')]),
 (289817593,(112.39,-56.54),(130.24,-63.23),25.97,5,3,S,'turret',[('PIE  IN  THE  SKY','Blue','books'),('CAVANAGH   ANTIQUES','Pine','books'),('TIME  &  TIDE','Sash dark','books')]),
 (289817596,(130.24,-63.23),(139.22,-67.08),26.37,3,2,A,'peak',[('EDINBURGH','Carmine','books'),('NATURAL  SKINCARE','Cream','books')]),
 (288924176,(139.22,-67.08),(149.23,-72.70),27.64,3,2,S,'end',[('LA  LOCANDA','Pine','cafe'),('THE  COO  CAFÉ','Turquoise','cafe')]),
 (288924187,(155.998,-75.012),(162.331,-80.198),34.082,3,4,W,'step',[('SOUTHERN  CROSS  CAFÉ','Oxblood','cafe')]),
 (289766260,(162.331,-80.198),(170.127,-90.594),35.169,4,4,A,'turret',[('PURE   SCOTTISH','Blue','books'),('S C R A N','Forest','cafe')]),
 (289766257,(170.127,-90.594),(173.339,-97.814),37.88,3,4,M,'peak',[('THE  SCOTSMAN’S  LOUNGE','Black','bar')]),
 (289940593,(173.339,-97.814),(175.47,-105.94),37.94,3,4,V,'gable',[('THE  OLD  PRESS','Charcoal','gallery')]),
 (289766258,(175.47,-105.94),(175.132,-114.907),38.42,3,4,S,'step',[('CLOSE   BOOKS','Sash dark','books')]),
 (289766261,(175.132,-114.907),(173.98,-128.93),39.81,4,4,W,'corner',[('THE  BRASS  KEY','Indigo','bar'),('HIGH  STREET','Blue','books')])]
south=[
 (70870591,(99.101,-68.574),(69.949,-61.813),24.883,8,3,S,'oriel',[('THE    INN    PLACE','Sash dark','hotel'),('EDINBURGH  PRESS  CLUB','Forest','cafe'),('C O F F E E','Pine','cafe')]),
 (288924191,(106.283,-71.095),(100.561,-69.268),22.718,2,2,V,'gable',[('CREW  2000','Teal','gallery')]),
 (70870595,(113.711,-73.723),(106.283,-71.095),24.699,2,2,A,'coping',[('COFFEE   N   MORE','Sash dark','cafe')]),
 (288924182,(126.94,-79.14),(113.711,-73.723),25.331,4,2,S,'peak',[('SCOTTISH   GIFTS','Carmine','books'),('LOCH   FYNE   WHISKIES','Oxblood','bar')]),
 (70870589,(136.9,-83.8),(126.94,-79.14),26.713,3,2,P,'oriel',[('HOUSE   OF   MINALIMA','Claret','books')]),
 (70870584,(142.61,-86.61),(136.9,-83.8),28.69,2,2,W,'peak',[('A R C A D E','Forest','bar')]),
 (288924174,(150.816,-91.611),(145.964,-88.511),27.476,2,2,V,'corner',[('S W I S H','Peacock','books')]),
 (288924175,(159.04,-111.869),(156.736,-98.47),29.33,4,2,S,'end',[('SCOTTISH   GIFTS','Indigo','books'),('THE MILKMAN','Piano','cafe')]),
 (288924179,(157.818,-130.209),(159.04,-111.869),36.874,5,3,A,'step',[('THE  ROYAL  MILE','Oxblood','bar'),('GALLERY','Forest','gallery')])]
pubs=[
 (288924181,(52.174,-9.473),(35.688,-10.839),15.413,6,3,S,'pubs',[('THE   DORIC','Black','bar'),('HEBRIDES   BAR','Oxblood','bar')]),
 (70836443,(60.198,-10.275),(52.174,-9.473),15.381,3,3,W,'oriel',[('JAKE’S   PLACE','Sash dark','cafe')]),
 (289919556,(64.124,-10.719),(60.198,-10.275),15.602,1,3,A,'step',[('INN','Peacock','hotel')]),
 (289919561,(79.537,-12.402),(64.124,-10.719),15.489,5,3,V,'gable',[('ST   CHRISTOPHER’S   INN','Indigo','hotel')]),
 (289728726,(173.148,-11.117),(157.031,-11.309),33.817,5,6,W,'turret',[('B R E W H E M I A','Iron green','bar')])]
def showname(s):return ' '.join(s.split())
def eaveblock(i,f,eave,mat,roof,mark=False):
    p=footprint(i,.234)
    q=polyps(p)
    # find the boundary along the street between the two supplied corners
    a=min(range(len(q)),key=lambda j:dist(f.p(0),q[j]))
    b=min(range(len(q)),key=lambda j:dist(f.p(f.L),q[j]))
    tail=(q+q)[b:a+1+(len(q) if a<b else 0)]
    if a==b or len(tail)<2:raise Exception(i)
    tail[0]=f.p(f.L);tail[-1]=f.p(0)
    poly=Polygon(tail)
    if not poly.is_valid:poly=poly.buffer(0)
    triangulated('Roof',poly,eave-.079,key=ROOF)
    for j,(u,v) in enumerate(pairs(tail)):
        if i==288924175 and j<4:continue
        t=Frame(u,v)
        k=t.L;h0=eave-4.154
        if i in (288924179,289766261):
            import mile
            if mile.highface(i,t):
                mile.ridge_face(i,t,eave,mat,True)
                continue
        d=LineString((u,v)).distance(cock.line)
        # Back courts, blind party walls and flank openings visible through a close
        if k>3.823:
            rows=[(h0-j*3.218,.928,1.688) for j in range(min(5,max(1,int((eave-3)/3.2))))]
            facade(t,-6.112,eave,mat if rng.random()<.51 else M,rows,max(1,round(k/3.79)),0,'Sash B',panes=1,lit=.073)
        else:t.pane(mat,0,k,-4.578,eave,0,WALL)
        if k>3.1:ledge(t,eave-.113,'Band',.147,.21,style=0)
    d=clamp(poly.area/f.L,6.32,10.918)
    if i in [288924174,70870584]:d=6.27
    if i==288924175:d=4.071
    dep=4.235 if roof in ('corner','turret','step') else rng.uniform(2.894,3.927)
    roofmat=rng.choice(['Blue slate','Roof'])
    if i==288924175:
        # The rear eaves follow the close rather than a rectangle overhanging it.
        a,b=f.p(-.11,.138,eave),f.p(f.L+.138,.138,eave)
        c,d1=(153.598,-98.422,eave),(152.517,-112.186,eave)
        p0,p1=(155.895,-108.541,eave+dep),(155.339,-100.671,eave+dep)
        for pt in [[a,p0,p1,b],[d1,c,p1,p0],[b,p1,c],[d1,p0,a]]:face(roofmat,pt,key=ROOF)
        for u,v in [(p0,p1),(a,p0),(b,p1),(c,p1),(d1,p0)]:beam('Flashing',u,v,.144,.121,ROOF)
    else:pitch(f,eave,d,dep,roofmat,mat,roof in ['corner','end'])
    n=1+round(f.L/8.24)
    for j in range(n):
        x=lerp(.593,f.L-.688,j/(n-1)) if n>1 else .63
        chimney(*f.p(x,-d*.482),eave+dep+rng.uniform(.775,1.625),f.a+pi*.5,rng.uniform(1.522,2.314),.734,6.01,rng.choice([3,4,5,5,6]),rng.choice(['Stuart','Smoke',mat]))
    # Occasional flush skylights
    for j in range(1,n):
        x=f.L*j/n-.766
        h=dep/(d*.5+.2)
        slate_panel(f.p(x,-d*.32,eave+h*(d*.32+.207)+.024),f.p(x+.637,-d*.32,eave+h*(d*.32+.207)+.024),f.p(x+.637,-d*.22,eave+h*(d*.22+.207)+.024),f.p(x,-d*.22,eave+h*(d*.22+.207)+.024),'Skylight')
def local_shop(f,top,d,idx,mark=False):
    name,paint,kind=d
    ink='Black' if paint=='Cream' else 'Gilt' if kind in ('books','bar') else 'Cream'
    w=f.L
    z=max(zside(*f.p(w*.44 if idx%2 else w*.53)),top-5.57)
    if mark:z=zmarket(f.p(w*.5)[0])+.143
    t=top
    if kind=='hotel':
        t=top
        f.pane('Base',0,w,z-2.64,t,.0,WALL)
        door(f,w*.5,z,min(w*.376,1.805),min(3.058,t-z-1.02),paint,'Pallor',True,'')
        f.b(paint,w*.5,.079,t-.569,w,.308,.94,SHOP)
        f.txt(name,w*.5,t-.569,.256,.368,'White','Sans',w-.45)
        for x in [w*.162,w*.841]:
            window(f,x,z+.744,w*.178,2.469,paint,'Silver',2,0,1,False)
        for x in [w*.286,w*.714]:wall_lamp(f,x,t-.755,.803,.66)
        awning(f,w*.317,w*.686,t-.928,1.717,paint,None,None)
        return
    sign=None
    if kind=='bar':sign='FREE|HOUSE' if 'DORIC' not in name else 'THE|DORIC'
    elif kind=='cafe' and idx%2:sign='CAFÉ'
    elif idx%4==2:sign=name.split()[0][:10]
    doorpos=(-1,1,0,1,0)[idx%5]
    if w<4:doorpos=(-1 if idx%2 else 1)
    active=idx%9!=6
    aw=(idx%5==2 or 'DORIC' in name or 'VINO' in name) and kind!='gallery'
    if idx%4==0:font='Condensed'
    else:font='Sans' if kind=='gallery' else 'Roman'
    if 'MILKMAN' in name:
        font='Sans';aw=False;sign=False;doorpos=-1;ink='Milk';active=True
    shopfront(f,z,t,name,paint,ink,kind,doorpos,active,aw,sign,1 if idx%3 else 2,font)
    # Raised threshold bridges the slope on the low side.
    dx=w*.5 if doorpos==0 else .29+clamp(w/4.1,.987,1.47)*.5 if doorpos<0 else w-.29-clamp(w/4.1,.987,1.47)*.5
    toe=zside(*f.p(dx,.413))
    dh=z+.091-toe
    for q in range(max(1,min(4,ceil(dh/.147)))):
        f.b('Kerb B',dx,.17+.264*q,z-.029-.133*q,1.461,.458,.218,TRIM)
    if idx%4==1:
        facepos=.706 if doorpos==1 else w-.711
        a_board(f,facepos,zside(*f.p(facepos,1.02)),1.02,'OPEN','LOCAL ALES' if kind=='bar' else 'WELCOME',paint)
    if idx%3==1 or kind=='bar':wall_lamp(f,.349,t+.311,.676,.527)
    if 'SCOTSMAN' in name:
        awning(f,.14,w-.14,t-.621,1.793,'Prussian',None,'The Scotsman’s Lounge')
        for x in [1.26,w-1.26]:
            wall_lamp(f,x,t+.173,.49,.591)
            for ix in [-1,1]:f.b('Gilt',x+.32*ix,.331,t-.327,.024,.031,.456,SHOP)
    elif kind=='bar' and w>5.0:
        # Traditional painted pub boards and the hand-gilded window line
        f.b('Cream',w*.5,.246,t+.473,w-.24,.088,.881,SHOP)
        f.b('Oxblood',w*.5,.298,t+.699,w-.385,.03,.291,SHOP)
        f.txt(name,w*.5,t+.692,.323,.237,'Cream','Roman',w-.612)
        f.txt('FINE  ALES    •    WINES    •    MALT  WHISKY',w*.5,t+.336,.307,.238,'Black','Roman',w-.702)
    if kind=='cafe' and idx%2==1:
        f.b('Wood',.463,.371,z+1.606,.499,.115,.881,SHOP)
        f.pane('Charcoal',.241,.686,z+1.204,z+2.008,.436,SHOP)
        for j,t1 in enumerate(['MENU','—','SOUP','COFFEE','TEA   •   CAKES']):
            f.txt(t1,.459,z+1.879-.136*j,.443,.094 if j==0 else .065,'Cream','Roman',.396)
def streetlot(spec,idx,mark=False):
    i,a,b,ev,n,count,m,roof,shops=spec
    f=Frame(a,b);w=f.L
    group((K if mark else N)+'/%02d  '%idx+showname(shops[0][0]).title())
    eaveblock(i,f,ev,m,roof,mark)
    zmid=zside(*f.p(w/2)) if not mark else zmarket(f.p(w/2)[0])+.15
    header=zmid+min(4.482,max(3.642,ev-zmid-count*3.57))
    if i==70870591:header=13.994
    if mark and i==288924181:header=3.056
    if header>ev-count*2.997:header=ev-count*2.997
    level=(ev-header)/count;step=w/n
    alt=rng.choice(['Sill','Band','Pallor','Sill'])
    pair=(idx%4==1 and step>3.08)
    rows=[]
    for j in range(count):
        h=min(level*.625,2.307)-j*.049
        wid=min(1.292,rng.uniform(.987,1.174)*(h/1.907))
        z=header+level*j+level*.243
        if j==0 and any(s[2]=='bar' for s in shops):z=max(z,header+1.11)
        style=2 if idx%4==3 else (0 if idx%3==1 else 1)
        if j==count-1 and roof=='turret':style=4
        rows.append((z,wid,h,dict(style=style,detail=2 if j==0 or idx<4 else 1)))
    trim=rng.choice(['Sash','Sash','Sash B','Sash dark'])
    facade(f,header,ev,m,rows,n,1,trim,alt,1,2 if idx%3==1 else 1,.16,pair)
    for j in range(1,count):
        if idx%3!=0 or j==1:ledge(f,header+j*level+.211,alt,.138,.189)
    ledge(f,header+.097,alt,.252,.237)
    if roof in ['pubs','oriel']:cornice(f,ev-.236,.438,.307,alt,idx%2==0)
    else:ledge(f,ev-.264,alt,.168,.273)
    gutter(f,ev-.081)
    for l in np.arange(.142,w,12.72):pipework(f,l,zside(*f.p(l))-.065,ev-.096,.166,.064)
    for j in range(len(shops)):
        end=w*(j+1)/len(shops);begin=w*j/len(shops)
        if i==288924181:end=w*.611 if j==0 else w;begin=0 if j==0 else w*.611
        if i==288924175 and j==1:
            end-=1.492
            t=f.offset(end,w)
            for zz in [16.584,20.555]:t.b('Stuart',.721,.013,zz,1.511,.142,.624,TRIM)
            t.b('Band',.728,-.12,21.615,1.589,.264,1.674,WALL)
            t.pane('Shop glass',.02,t.L,16.886,20.294,-.047,GLASS)
            t.b('Sash black',.741,.041,20.249,t.L,.159,.332,SHOP)
            for xx in [0,.74,t.L]:t.b('Milk',xx,.044,18.544,.071,.099,3.354,TIMBER)
            for zz in [18.876,19.58]:t.b('Milk',.743,.043,zz,t.L,.11,.06,TIMBER)
        local_shop(f.offset(begin,end),header,shops[j],idx*2+j,mark)
    # Canted bays, steep gables and bartizans have a separate rhythm from the shops.
    centers=[step*(j+.5) for j in range(n)]
    blocked=set()
    if roof in ('gable','step','corner','end','turret','oriel'):
        j=0 if roof in ('corner','oriel') else n//2
        x=centers[j]
        size=min(5.21,max(2.739,step*(1.22 if j and j<n-1 else .976)))
        gable(f,x,ev-.318,size,rng.uniform(3.384,4.678),m,.389,'step' if roof in ('step','corner','end') else 'peak',.136,alt,True,True)
        blocked.add(j)
        if roof in ('oriel','gable'):
            oriel(f,x,header+.362,header+level*(count-1)+.012,min(2.844,step*.815),.666,alt,trim,count-1,idx%2==0,3)
        if i==288924175:
            import corner
            state=rng.getstate()
            corner.cafe()
            rng.setstate(state)
            blocked.add(n-1)
        elif roof in ('turret','corner','end'):
            x0=.258 if roof=='turret' else w-.263
            px,py=f.p(x0,.113)
            r=.971 if roof=='turret' else 1.263
            bottom=ev-6.341
            roundtower(px,py,bottom,ev+1.829,r,m,alt,5.563,16,True)
            for angle in (-1.,.0,1.):
                a0=angle+f.a;g=frame_at(px+r*sin(a0),py-r*cos(a0),a0,1.24)
                for z in [bottom+.802,bottom+4.39]:
                    window(g,.62,z,.53,1.311,'Sash B','Band',1,0,1,False)
            blocked.add(0 if roof=='turret' else n-1)
    for j,x in enumerate(centers):
        if j in blocked:continue
        if roof=='pubs' and j%2==0:
            slate_panel(f.p(x-.433,-3.136,ev+2.472),f.p(x+.433,-3.136,ev+2.472),f.p(x+.433,-2.127,ev+1.821),f.p(x-.433,-2.127,ev+1.821),'Pane')
        elif idx%5!=3 or j%2==0:
            dormer(f,x,ev-.168,min(step*.771,1.755),rng.uniform(1.357,1.72),-.276,m if idx%4 else 'Zinc','round' if idx%7==2 else 'spire' if idx%3 else 'flat',trim)
    if roof=='pubs':
        for x in [2.381,7.954,13.661]:
            f.b('Coping',x,.237,header+.234,1.446,.572,.168,TRIM)
            f.b('Wood',x,.34,header+.322,1.34,.486,.264,TRIM)
            for j in range(16):
                ball(rng.choice(['Leaves','Holly','Leaves B','Heather','Flower']),f.p(x+rng.uniform(-.66,.66),rng.uniform(.274,.604),header+rng.uniform(.336,.691)),rng.uniform(.073,.156),6,ORN)
    if idx%4==3:
        plaque(f,.974,header+.477,'MARKET STREET' if mark else 'COCKBURN STREET',1.644,.154)
    if i==288924176:
        # Chamfered gabled end looking straight down the lane at Fleshmarket Close.
        t=Frame((149.23,-72.70),(152.947,-70.581))
        gable(t,t.L*.5,ev-.148,t.L,4.067,'Stuart',.379,'step',.252,'Sill',True,True)
        oriel(t,t.L*.5,zmid+4.712,ev-.381,2.489,.833,'Sill','Sash B',2,False,3)
        t.b('Violet',t.L*.5,.276,zmid+2.313,t.L,.382,4.657,SHOP)
        t.pane('Pane warm',.27,t.L-.27,zmid+.567,zmid+3.801,.494,GLASS)
        t.txt('S O U T H E R N   C R O S S',t.L*.5,zmid+4.121,.51,.341,'Gilt','Roman',t.L-.411)
def close_steps():
    group(N+'/27  Fleshmarket Close')
    steps.extend([((155.618,-30.94),(155.53,-45.73),4.54,7.776,2.737),
                  ((154.34,-73.731),(153.554,-80.469),14.622,15.356,3.464)])
    stair('Station',(155.327,-10.155),(155.618,-30.93),-2.061,4.539,39,2.817,'Kerb B',False,True,17)
    beam('Walk',(155.618,-30.94,4.414),(155.53,-45.62,7.652),2.737,.31,WALL)
    stair('Fleshmarket',(155.53,-45.66),(154.34,-73.731),7.76,14.598,38,2.746,'Kerb',False,True,19)
    beam('Walk',(154.34,-73.731,14.47),(153.554,-80.469,15.277),3.469,.32,WALL)
    for x,y,sign in [(76.998,-47.15,1),(100.029,-52.444,1),(99.842,-68.953,-1),(144.296,-87.35,-1),(67.817,-61.395,-1)]:
        z=zside(x,y)
        if sign==1:stair('North',(x+.5,y+14),(x,y),z-5.121,z,29,1.662,'Kerb',False)
        else:stair('South',(x,y),(x-2.51,y-15.272),z,z+5.25,31,1.741,'Kerb',False)
    for a,b,n in [((76.123,-47.51),(77.809,-47.41),'CLOSE'),((99.247,-52.338),(100.961,-52.622),'CLOSE'),((145.99,-88.516),(142.612,-86.644),'JACKSON’S CLOSE')]:
        f=Frame(a,b);z=zside(*a)
        f.b('Smoke',f.L*.5,-.634,z+4.407,f.L+.082,1.424,1.742,TRIM)
        arch(f,f.L*.5,z+2.785,f.L*.5-.126,.239,.162,'Band',.79,13)
        plaque(f,f.L*.5,z+4.183,n,f.L*.883,.224)
def build():
    rng.seed(1861)
    for j,a in enumerate(north+south):streetlot(a,j+1)
    close_steps();world.status()
    for j,a in enumerate(pubs):streetlot(a,j+1,True)
    world.status()
