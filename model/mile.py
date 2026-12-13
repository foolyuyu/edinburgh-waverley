"""High Street. Cut the pends right through the ridge lots, with separate splayed ceilings and pastern doors."""
from crown import *
H='04  The Royal Mile'
trades={
 288813517:[('K I L T A N E','Sash dark','books')],
 69907223:[('ROYAL MILE WHISKIES','Oxblood','bar'),('MARCHBRAE','Pine','books')],
 288813519:[('JAMES   PRINGLE   WEAVERS','Blue','books'),('N E S S','Claret','books')],
 288813518:[('ANTIQUE   JEWELLERS','Forest','books'),('THISTLE   DO   NICELY','Claret','books'),('Angels with Bagpipes','Charcoal','cafe')],
 69907224:[('L U C K E N B O O T H S','Indigo','bar')],
 70870593:[('FILLING   STATION','Carmine','cafe'),('MERCHANTS   TAVERN','Black','bar')],
 288924185:[('THE   WHISKY   TRAIL','Wood','bar')],
 70870586:[('CREST   OF   EDINBURGH','Forest','books')],
 70870592:[('HOUSE  OF  EDINBURGH','Pine','books'),('B U B B A    Q','Carmine','cafe')],
 288924179:[('BALMORAL','Blue','books'),('THE   ALBANACH','Charcoal','bar')],
 289766261:[('THE  WOOLLEN  MILL','Claret','books')],
 289766259:[('BELLA   ITALIA','Petrol','cafe')],
 290684078:[('BURGERS   &   BEERS','Sash dark','bar'),('C A F F È   N E R O','Blue','cafe')],
 42438191:[('SCOTTISH   EXPERIENCE','Forest','books')],
 42438192:[('TASTE   OF   SCOTLAND','Blue','books'),('HOUSE  OF  CASHMERE','Pine','books'),('EDINBURGH  FESTIVAL  FRINGE','Black','gallery')],
 42438193:[('ROYAL   MILE','Oxblood','books')],
 290709849:[('ROYAL   CASHMERE','Forest','books')],
 290709847:[('CLAMSHELL','Carmine','cafe'),('COPPER   STILL','Charcoal','bar')],
 291358177:[('SCOTTISH   EXPERIENCE','Blue','books'),('COFFEE   HOUSE','Pine','cafe')],
 42402002:[('M U R P H Y ’ S','Oxblood','bar'),('OLD  TOWN  WHISKY','Wood','books')],
 291358175:[('C O F F E E','Pine','cafe')]}
# North side in order from west to east. Coordinates are ground-level entries in walls spanning the closes.
pend={288813518:[(-24.737,3.216,'ADVOCATE’S CLOSE')],69907224:[(18.054,2.937,'WARRISTON’S CLOSE')]}
def highface(i,f):
    if i not in trades or f.L<3.17:return False
    x,y=f.p(f.L*.5);a,b=f.p(f.L*.5,2.)
    return abs(y-yhigh(x))<18.43 and abs(b-yhigh(a))<abs(y-yhigh(x))-1.49
def ridge_face(i,f,top,stone,north,entry=False):
    tones=['Sash','Sash B','Sash','Sash dark','Sash'];trim=rng.choice(tones)
    z=zhigh(f.p(f.L*.5)[0])+.144
    alt=rng.choice(['Sill','Dressed','Band','Pallor'])
    # Sixteen to twenty five metres of close-grained tenements rise from the ridge.
    storeys=max(2,round((top-z-4.124)/3.563))
    w=f.L
    ht=z+clamp((top-z)-storeys*3.507,3.826,4.694)
    step=(top-ht)/storeys
    bays=max(1,round(w/rng.uniform(2.706,3.119)))
    row=[]
    for j in range(storeys):
        h=min(2.199,step*.59);wide=min(1.236,(w/bays)*.519)
        row.append((ht+step*(j+.207),wide-.021*j,h-.064*j,dict(style=3 if j==0 and i%4==2 else 0,detail=1)))
    facade(f,ht,top,stone,row,bays,1,trim,alt,0,2,.147,bays>3 and i%6==0)
    for j in range(storeys):
        if j==0 or i%2==0 or j==storeys-1:ledge(f,ht+j*step+.117,alt,.261 if j==0 else .135,.229 if j==0 else .164)
    cornice(f,top-.206,.441,.357,alt,w>11)
    gutter(f,top-.07)
    free=[(0.,w)]
    for at,wid,name in pend.get(i,[]):
        c=(at-f.x)/f.u
        if c<-.5 or c>w+.5:continue
        low=max(0.,c-wid*.5);high=min(w,c+wid*.5)
        free=[(a,b) for a,b in [(0,low),(high,w)] if b-a>.035]
        t=f.offset(low,high);r=t.L*.5
        # The backs of the pends have space above the vault, but no wall at walking height.
        bt=zhigh(at)+.109
        s=bt+2.567
        arch(t,r,s,max(.417,r-.152),.203,.297,alt,.62,19,True,-1.436)
        for j in range(14):
            l=t.L*j/14;r0=t.L*(j+1)/14
            lvl=s+.616*sqrt(max(0.,(t.L*.5-.018)**2-((l+r0)*.5-t.L*.5)**2))
            t.b(stone,(l+r0)*.5,-.555,(ht+lvl)*.5,t.L/14+.013,1.23,max(.061,ht-lvl),TRIM)
        for d in (0,t.L):pilaster(t,d,bt-.113,s,.252,.324,alt)
        plaque(t,t.L*.5,ht+.244,name,min(2.376,t.L-.063),.181)
    for a,b in free:
        if b-a<2.87:
            f.pane(stone,a,b,z-2.918,ht,.0,WALL);continue
        t=f.offset(a,b);lst=trades[i]
        n=min(len(lst),max(1,int(t.L/3.811)))
        for j in range(n):
            g=t.offset(j*t.L/n,(j+1)*t.L/n)
            floor=zhigh(g.p(g.L*.5)[0])+.162
            nm,paint,kind=lst[j]
            if i==288813518 and a>0:nm,paint,kind=lst[min(j+1,len(lst)-1)]
            if i==69907224 and f.x< -3:nm,paint,kind='L A W N','Forest','cafe'
            ink='Cream' if paint in ['Carmine','Petrol','Blue'] else 'Gilt'
            shopfront(g,floor,ht,nm,paint,ink,kind,[-1,0,1][(i+j)%3],True,i%6==1,'ALES' if kind=='bar' else False,1,'Italic' if 'Angels' in nm else 'Roman')
            if (j+i)%3:wall_lamp(g,.21,ht+.126,.683,.534)
    # Roof articulation, chimney tails and gabled dormers.
    for j in range(bays):
        x=(j+.5)*w/bays
        if j==bays//2 and i%5==1 and w/bays>2.43:
            gable(f,x,top-.17,min(4.919,w/bays*1.325),3.618,stone,.318,'step',.204,alt,True,True)
        elif j%2==i%2 or bays<3:dormer(f,x,top-.12,min(1.692,w/bays*.759),1.589,-.45,'Zinc','flat' if i%3 else 'peak',trim)
    pipework(f,.183,z-.193,top-.052,.093,.066)
def undercroft(i,poly):
    group(H+('/05  Advocate’s pend' if i==288813518 else '/06  Warriston’s pend'))
    at,wid,name=pend[i][0]
    if at<0:
        a,b=(-24.835,-123.441),(-25.302,-110.659)
        z0,z1=27.46,25.128
    else:
        a,b=(18.37,-123.728),(18.012,-112.371)
        z0,z1=26.68,26.514
    f=Frame(a,b);w=f.L
    for sign in (-1.,1.):
        t=f.offset(0,w,sign*wid*.5)
        if sign>0:t=Frame(t.p(t.L),t.p(0))
        t.b('Close',w*.5,-.316,27.7,w,.622,6.255,WALL)
        t.b('Soot',w*.5,.016,26.43,w,.161,.81,TRIM)
        ledge(t,29.362,'Band',.169,.196)
    for j in range(18):
        a0=j*pi/18;b0=(j+1)*pi/18
        ps=[f.p(u,cos(a)*wid*.5,29.329+.707*sin(a)*wid*.5) for u,a in [(0,a0),(0,b0),(w,b0),(w,a0)]]
        face('Damp' if j%3 else 'Close',ps,key=WALL)
    triangulated('Close',poly,30.983,WALL)
    for x in (2.127,8.673):
        tube('Iron',f.p(x,0,29.911),f.p(x,0,30.562),.031,8,key=IRON)
        ball('Gas',f.p(x,0,29.793),.143,11,IRON)
        light('Vault',f.p(x,0,29.512),(1.,.666,.346),79,.291)
    for u in (0,w):
        v=f.offset(0,w).p(u,wid*.5)
        h=f.offset(0,w).p(u,-wid*.5)
        if u==w:v,h=h,v
        t=Frame(v,h);arch(t,wid*.5,29.329,wid*.5,.206,.21,'Band',.707,16)
def mercat_cross():
    group(H+'/07  Mercat Cross')
    x,y=34.126,-152.823;z=25.941
    for dz,r,m in [(0,2.593,'Coping'),(.186,2.386,'Kerb B'),(.379,2.223,'Sill')]:
        spindle(m,x,y,[(z+dz-.391,r),(z+dz+.187,r)],8,key=WALL,offset=pi/8)
    spindle('Weather',x,y,[(z+.49,2.084),(z+.979,2.17),(z+1.067,2.026),(z+2.914,2.001),(z+3.029,2.212),(z+3.221,2.249)],8,key=WALL,offset=pi/8)
    for j in range(8):
        a=j*pi*.25
        t=frame_at(x+1.91*sin(a),y-1.91*cos(a),a,1.51)
        for d,r,m in [(.161,.592,'Band'),(.213,.51,'Dressed'),(.225,.413,'Smoke')]:tube(m,t.p(.755,.012,z+2.117),t.p(.755,d,z+2.117),r,16,key=ORN)
        t.b('Royal',.755,.247,z+2.11,.367,.08,.473,ORN)
        t.b('Royal',.755,0,z+3.594,1.79,.396,.794,WALL)
        for k in range(3):t.b('Sill',k*.596+.173,.018,z+4.087,.234,.451,.484,TRIM)
    spindle('Pallor',x,y,[(z+2.83,.47),(z+3.84,.42),(z+4.41,.337),(z+9.35,.157),(z+9.63,.312),(z+9.84,.281)],10,key=ORN)
    # Small gilded unicorn silhouette on the shaft
    ball('Whitewash',(x,y,z+10.43),(.292,.158,.39),10,ORN)
    beam('Whitewash',(x+.141,y,z+10.5),(x+.315,y,z+10.964),.178,.224,ORN)
    ball('Whitewash',(x+.389,y,z+10.992),(.207,.123,.139),9,ORN)
    tube('Gold',(x+.418,y,z+11.052),(x+.657,y,z+11.428),.05,8,.007,key=ORN)
    for q in [-1,1]:
        pipe('Whitewash',[(x-.106,y+.089*q,z+10.257),(x-.268,y+.14*q,z+10.067),(x-.124,y+.133*q,z+9.803)],.064,7,ORN)
        pipe('Whitewash',[(x+.134,y+.088*q,z+10.559),(x+.39,y+.092*q,z+10.673),(x+.527,y+.153*q,z+10.515)],.049,7,ORN)
def kirk():
    group(H+'/08  Tron Kirk · Hunter Square')
    p=footprint(42400728);x,y=192.15,-152.36
    slab('Whinstone',polyps(p),12.52,31.72,WALL)
    f=Frame((202.63,-150.14),(182.47,-150.884))
    pitch(f,31.774,19.76,7.624,'Roof','Silver',True)
    for u in (1.786,5.363,15.152,18.37):
        lancet(f,u,22.43,1.976,8.031,.363,'Sill')
    ledge(f,31.658,'Sill',.67,.583)
    for a,b in [((182.472,-150.9),(183.,-171.109)),((202.593,-170.57),(202.184,-150.13))]:
        f=Frame(a,b)
        for j in range(4):lancet(f,(j+.5)*f.L/4.,21.74,2.608,8.315,.172,'Sill')
        ledge(f,31.72)
    box('Smoke',x,y,27.018,6.852,6.873,20.437,0.,WALL)
    spindle('Stuart',x,y,[(36.71,3.593),(39.318,3.579),(40.315,3.244),(41.118,3.14),(42.465,2.658),(46.521,2.465)],8,offset=pi/8,key=WALL)
    for j in range(4):
        a=.5*pi*j;t=frame_at(x+3.439*sin(a),y-3.439*cos(a),a,6.875)
        for z in (23.55,28.39,33.859,36.94):ledge(t,z,'Band',.303,.342)
        lancet(t,3.438,29.177,2.016,3.649,.169,'Sill','Coal',False)
        for d,r,m in [(.24,1.719,'Royal'),(.316,1.431,'Gold'),(.335,1.294,'Charcoal')]:
            tube(m,t.p(3.438,.053,35.364),t.p(3.438,d,35.364),r,32,key=ORN)
        for l in range(12):ball('Gilt',t.p(3.438+sin(l*pi/6)*1.133,.357,35.364+cos(l*pi/6)*1.133),.048,7,ORN)
        for dx,dz in [(.621,.821),(-.731,.019)]:t.line('Gilt',3.438,35.364,3.438+dx,35.364+dz,.369,.022,.072,ORN)
        if j==2:
            door(t,3.434,19.082,2.938,3.551,'Wood','Sill',False)
            arch(t,3.434,22.643,1.557,.467,.274,'Dressed',.881)
            t.txt('T R O N   K I R K',3.428,25.058,.166,.551,'Gilt','Roman')
        pinnacle(*t.p(.216,.009),36.733,5.777,.455,'Band',False)
    for j in range(8):
        a=j*tau/8
        t=frame_at(x+2.56*sin(a),y-2.56*cos(a),a,2.101)
        lancet(t,1.051,42.617,1.074,3.25,.045,'Sill','Coal',False)
        pinnacle(*t.p(0,.01),46.21,3.86,.281,'Band',False)
    cone(x,y,46.272,2.743,19.536,'Copper',8)
    finial((x,y,65.784),1.813,'Gold')
def mile_details():
    mercat_cross();kirk()
    group(H+'/09  High Street · cast iron and paving')
    for x in np.arange(-155,210,3.507):
        y=yhigh(x)
        for d in (-1.,1.):
            if abs(x-166)<10 or abs(x-41)<9 or abs(x-122)<6 or abs(x+122)<8.2:continue
            u,v=x,y+5.991*d
            z=zside(u,v)
            spindle('Cast',u,v,[(z-.04,.136),(z+.059,.148),(z+.122,.122),(z+.566,.076),(z+.637,.116),(z+.66,.102)],9,key=IRON)
            ball('Iron',(u,v,z+.739),.095,8,IRON)
    for x,y in [(165.68,-145.714),(131.193,-143.312),(98.79,-143.081),(66.71,-142.201),(23.07,-142.018),(2.32,-139.527),(-45.45,-141.83),(-85.593,-143.)]:
        z=zside(x,y)
        for q in (-1.,1.):
            v=y if q<0 else 2*yhigh(x)-y
            if q>0 and x>155:continue
            spindle('Cast',x,v,[(z-.181,.171),(z+.31,.193),(z+.924,.161),(z+1.112,.116),(z+1.219,.077),(z+4.662,.067),(z+4.768,.149),(z+4.947,.073)],12,key=IRON)
            spindle('Gas',x,v,[(z+4.949,.214),(z+5.611,.362)],6,key=IRON)
            spindle('Cast',x,v,[(z+5.574,.402),(z+5.665,.418),(z+5.866,.143),(z+5.914,.132)],6,key=IRON)
            finial((x,v,z+5.913),.316,'Iron')
            for u,w in circle(6):tube('Cast',(x+.208*u,v+.208*w,z+4.916),(x+.368*u,v+.368*w,z+5.638),.019,6,key=IRON)
            light('High Street lamp',(x,v,z+4.808),(1.,.67,.308),129.,.26)
    world.status()
