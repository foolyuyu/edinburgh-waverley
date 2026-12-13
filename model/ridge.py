"""The southward sightline. The tall rear of the City Chambers, two closes and the cathedral crown."""
from gateway import *
import council
C='03  City Chambers and the closes'
def stair(name,A,B,z0,z1,n,w,m='Kerb B',hand=True,sides=True,land=0):
    steps.append((A,B,z0,z1,w))
    f=Frame(A,B);dz=(z1-z0)/n
    # place a brief landing between runs without altering the upper threshold
    extra=(n-1)//land if land else 0
    dx=(f.L-extra*.57)/n
    for j in range(n):
        x=j*dx+(j//land*.57 if land else 0)
        length=dx+(.57 if land and (j+1)%land==0 and j<n-1 else 0.)
        z=z0+(j+1)*dz
        f.b(m if j%9 else 'Kerb',x+length/2,0,z-dz*.53-.081,length+.011,w,dz*1.06+.162,WALL)
        f.b('Sill' if j%7 else 'Granite',x+.018,0,z-.024,.051,w+.012,.056,TRIM)
        f.b('Damp',x+length/2,0,z-.65,length+.03,w-.008,1.18,WALL)
    if sides:
        for d in [-w/2,w/2]:
            a,b=f.p(0,d,z0-.38),f.p(f.L,d,z1-.38)
            beam('Damp',a,b,.23,1.185,TRIM)
            beam('Coping',add(a,(0,0,.592)),add(b,(0,0,.592)),.294,.135,TRIM)
    if hand:
        nleg=round(f.L/1.69)
        for d in ([0] if w<5.9 else [-.26,.26]):
            line=[]
            for j in range(nleg+1):
                x=lerp(.105,f.L-.126,j/nleg)
                z=lerp(z0,z1,x/f.L)
                p=f.p(x,d,z+1.00);line.append(p)
                tube('Iron',f.p(x,d,z-.16),p,.031,8,key=IRON)
                ball('Iron',p,.062,7,IRON)
                f.cyl('Cast',x,d,z-.02,z+.179,.057,7,IRON)
            pipe('Iron',line,.043,9,IRON)
def warriston():
    group(C+'/01  Warriston’s Close · 98 risers')
    stair('Warriston', (10.993,-45.73),(9.973,-81.839),4.606,19.386,98,5.108,'Kerb',True,True,24)
    def landing(a,b,z0,z1,w):
        steps.append((a,b,z0,z1,w))
        f=Frame(a,b)
        beam('Walk',xyz(a,z0-.108),xyz(b,z1-.108),w,.237,WALL)
    landing((10,-81.557),(9.81,-91.881),19.37,20.92,5.18)
    stair('Warriston south',(9.81,-91.76),(9.524,-100.01),20.92,23.705,22,4.14,'Kerb',True,True)
    landing((9.5,-99.88),(9.3,-111.81),23.71,24.74,4.64)
    stair('Return',(11.41,-110.887),(17.239,-111.08),24.72,26.538,12,2.464,'Flag',False,False)
    landing((17.994,-109.762),(18.068,-112.571),26.508,26.54,1.837)
    landing((18.068,-112.507),(18.414,-125.88),26.54,26.754,2.842)
    # Local retaining cheek and the pedestal to the east of the first risers.
    f=Frame((8.446,-45.75),(7.44,-82.421))
    for i in range(13):
        x=i*f.L/13;z=lerp(4.614,19.431,(i+.7)/13)
        f.b('Close',x+f.L/26,-.154,z-2.94,f.L/13+.01,.743,6.197,WALL)
    f=Frame((13.613,-45.71),(12.537,-82.477))
    for i in range(18):
        x=i*f.L/18;z=lerp(4.66,19.436,(i+.5)/18)
        f.b('Damp',x+f.L/36,-.37,z-2.71,f.L/18+.012,1.05,6.34,WALL)
    steps.extend([((-7.744,-31.975),(-27.589,-32.524),6.21,6.357,3.619),
                  ((-27.352,-47.3),(-27.35,-61.813),9.955,11.744,2.91),
                  ((-25.3,-112.74),(-24.74,-127.08),25.38,27.698,3.762)])
    # The lane a little further west rises immediately after the Hotel.
    group(C+'/02  Advocate’s Close')
    stair('Turn',(.224,-31.689),(-7.89,-31.994),3.079,6.21,21,3.558,'Kerb B',False,False)
    beam('Walk',(-7.744,-31.975,6.095),(-27.589,-32.524,6.242),3.549,.4,WALL)
    stair('Advocate',(-27.429,-32.422),(-27.352,-47.696),6.328,9.877,23,2.649,'Kerb',False)
    beam('Walk',(-27.352,-47.3,9.816),(-27.35,-61.813,11.612),2.91,.38,WALL)
    stair('High',(-27.35,-61.584),(-25.3,-112.871),11.73,25.383,76,3.102,'Kerb',False,True,18)
    beam('Walk',(-25.3,-112.74,25.27),(-24.74,-127.41,27.564),4.368,.284,WALL)
    for p,q,z in [((-.381,-32.681),(.716,-32.76),4.784),((5.705,-39.439),(6.43,-40.24),5.27)]:
        f=Frame(p,q);wall_lamp(f,.476,z+1.713,.54,.61)
def lowhouse():
    group(C+'/03  The tenement below Warriston’s Close')
    a=(-13.41,-33.987);b=(.525,-33.374);c=(8.268,-42.267);d=(7.915,-62.337);e=(-13.491,-62.477)
    f=Frame(c,b)
    # Short, crooked, crow-stepped tenement at the bend. Bay rhythms differ by storey.
    op=[]
    for j,x in enumerate([1.334,4.066,7.044,10.266]):
        for n,z in enumerate([8.21,11.406]):
            if j in (1,3):
                for q in [-1,1]:op.append((x+q*.494,z,.754,1.912,dict(panes=1)))
            else:op.append((x,z,.989,1.911))
    pierce(f,op,7.307,14.473,'Whinstone',3,'Sash B','Band',1,0)
    f.pane('Close',0,f.L,1.547,7.307,0,WALL)
    door(f,3.11,4.21,1.27,2.591,'Charcoal','Band',True,'7')
    for xx in [1.13,5.58,7.007,9.858,11.099]:
        window(f,xx,4.559,.981,1.774,'Sash B','Stuart',1,1,1,False)
    ledge(f,7.259,'Band',.153,.213);ledge(f,10.894,'Band',.101,.134)
    ledge(f,14.215,'Sill',.214,.184)
    gable(f,4.017,14.284,5.922,4.557,'Whinstone',.435,'step',.032,'Band',False,True)
    for x in [3.528,4.527]:
        window(f.offset(0,f.L,.056),x,14.817,.736,1.796,'Sash','Sill',1,0,1,False)
    pediment(f,4.04,16.866,1.984,.608,'Band',.165,True)
    for x in (7.748,10.477):dormer(f,x,14.307,1.548,1.767,-.112,'Band','spire')
    pitch(f,14.43,9.48,3.778,'Blue slate','Smoke')
    for x in [.196,6.339,11.344]:pipework(f,x,3.487,14.359)
    for x in [2.588,9.962]:chimney(*f.p(x,-4.19),19.281,f.a+pi/2,1.463,.75,3.277,4,'Smoke')
    wall_lamp(f,6.949,7.474,.64,.56)
    plaque(f,1.394,6.893,'WARRISTON’S CLOSE',1.805,.131)
    g=Frame(b,a)
    facade(g,0,14.542,'Smoke',[(7.966,.957,1.641),(11.389,1.081,1.93)],4,2,'Sash','Band',1,2)
    for x in [2.821,7.138,11.748]:door(g,x,6.137 if x>7 else 4.8,1.124,2.34,'Forest','Band',True)
    ledge(g,14.329,'Band',.261,.276)
    gable(g,4.78,14.4,6.21,3.803,'Smoke',.314,'peak',win=True)
    pipework(g,5.798,5.103,14.348)
    g=Frame(d,c)
    g.pane('Close',0,g.L,-3.118,14.846,0,WALL)
    for j in range(6):
        x=(j+.5)*g.L/6
        for z in [7.531,11.326]:
            if z>4.45+(g.L-x)*.413:window(g,x,z,.994,1.784,'Sash B','Whinstone',2,0,1,False)
    ledge(g,14.776,'Band',.186,.31)
    pipework(g,g.L*.41,8.211,14.736)
    for j in range(5):
        x=g.L*j/5
        g.b('Close',x+g.L*.1,-.324,5.143,g.L*.2,.705,12.628,WALL)
    wall_lamp(g,12.368,11.573,.496,.57)
    # Roof behind the gables, with flashing and the stone wall returning west
    infill([e,d,(7.984,-52.697),(-9.929,-45.191),a],11.21,17.914,'Smoke')
    triangulated('Roof',Polygon([a,b,c,d,e]),14.346,key=ROOF)
    for i in range(5):box('Zinc',-7.361+i*2,-53.465,18.202,1.4,1.2,.638,-.03,ROOF)
    group(C+'/04  Roxburgh Court and the western skyline')
    # High gable visible between the old hotels.
    f=Frame((7.983,-62.501),(-1.245,-62.511))
    rows=[(19.682,1.38,2.069),(22.969,1.303,2.043),(26.029,1.334,2.047),(29.091,1.267,1.858),(31.888,1.257,1.745)]
    facade(f,10.779,34.921,'Royal',rows,3,1,'Sash','Sill',1,2)
    for z in [22.518,28.669]:ledge(f,z,'Sill',.168,.173)
    gable(f,f.L*.5,34.817,f.L,3.755,'Dressed',.34,'step',.092,'Pallor')
    pitch(f,34.847,24.,2.107,'Roof','Stuart')
    for p,q in [((-1.245,-62.511),(-13.59,-62.57)),((-13.59,-62.57),(-13.291,-88.821)),((-13.291,-88.821),(7.49,-89.099)),((7.49,-89.099),(7.983,-62.501))]:
        t=Frame(p,q)
        facade(t,4.938,34.91,'Smoke' if p[0]<0 else 'Stuart',rows+[(13.198,.981,1.812),(16.382,1.061,1.851)],max(2,round(t.L/3.04)),1,panes=2)
        ledge(t,34.702,'Band',.216,.274)
        if p[0]>0:
            for x in [1.618,10.914,21.631]:pipework(t,x,10.72,34.68)
            wall_lamp(t,16.173,17.671,.654,.584)
        if p[1]>-63 and q[1]>-63:
            for a0 in [.993,4.34,8.93]:oriel(t,a0+1.027,19.127,31.472,1.86,.633,'Charcoal','Iron',4,False,2)
    council.roxburgh()
    box('Zinc',-5.,-75.46,34.914,11.9,26.96,.413,0,ROOF)
    wall=Frame((-13.458,-34.017),(-26.139,-34.332))
    facade(wall,3.561,19.089,'Stuart',[(7.096,1.077,2.127),(10.948,1.116,1.945),(14.65,1.107,2.017)],4,1,panes=1)
    ledge(wall,18.781)
    for n in range(4):dormer(wall,(n+.5)*wall.L/4,18.513,1.603,1.471,0.,'Whinstone')
    pitch(wall,19.11,15.61,4.)
    for u in [.44,5.89,11.714]:chimney(*wall.p(u,-7.469),24.751,.09,1.765,.788,4.,5)
    infill([(-26.,-34.38),(-15.53,-34.1),(-14.548,-52.65),(-26.1,-52.666)],2.,18.88,'Whinstone')
    for j,(y0,y1,z)in enumerate([(-52.,-71.,29.156),(-71.,-91.,35.563),(-91.,-108.,36.919)]):
        p=[(-13.801,y0),(-25.544,y0-.195),(-24.54,y1),(-13.292,y1)]
        for a,b in cycle(p):
            q=Frame(a,b)
            facade(q,3.,z,'Silver' if j==2 else 'Stuart',[(v,1.241,1.83)for v in np.arange(z-2.88,10.,-3.41)],max(2,round(q.L/3.371)),1,trim='Sash B',panes=2)
            ledge(q,z-.15)
        pitch(Frame(p[1],p[2]),z,11.23,2.956,'Roof','Ashlar',True)
    world.status()
def civil_order(f):
    # The three principal bays. Medallions, paired pilasters and pediment sit above the rusticated base.
    n=3;step=f.L/n
    win=[]
    for i in range(n):
        x=(i+.5)*step
        for z,w,h,style in [(6.116,1.406,1.342,0),(9.771,1.453,2.526,1),(14.336,1.441,2.179,0),(18.107,1.361,2.184,0),(21.803,1.351,2.33,2),(25.7,1.331,2.043,2),(29.231,1.318,2.108,2),(35.671,1.498,3.668,3)]:
            win.append((x,z,w,h,dict(style=style,panes=2 if z<34 else 3)))
    pierce(f,win,2.5,41.631,'Ashlar',2,'Milk','Sill',2,1,.042)
    # Lower masonry projects in individually rusticated blocks with a fine-grained drafted margin.
    for j in range(20):
        z=8.009+j*.522
        w=1.278
        for x in np.arange(-w*.5*(j%2),f.L,w):
            l,r=max(0.,x),min(f.L,x+w)
            for cc in range(3):
                mid=step*(cc+.5)
                ok=z<9.342 or (z>13.614 and z<13.948) or z>16.793 and z<17.6
                gap=(1.21 if z<13.834 else .966)
                if not ok:
                    if mid-gap<=l and r<=mid+gap:r=l;break
                    if l<mid-gap<r:r=mid-gap
                    if l<mid+gap<r:l=mid+gap
            if r-l<.063:continue
            f.b('Band',(l+r)*.5,.057,z,r-l-.02,.161,.493,TRIM)
            f.b('Rubble',(l+r)*.5,.147,z,r-l-.086,.046+rng.uniform(-.007,.008),.423,TRIM)
    for i in range(n):
        x=(i+.5)*step
        for q in [-1,1]:
            f.b('Dressed',x+q*.859,.125,11.,.314,.372,2.838,TRIM)
            for v in [9.887,10.901,11.894]:f.b('Royal',x+.993*q,.203,v,.482,.325,.41,ORN)
        ledge(f,9.614,'Sill',.41,.341,x-1.267,x+1.267,2)
        arch(f,x,12.678,.923,.469,.343,'Dressed',.784,17)
        archfill(f,x,12.679,.923,.173,'Coal',.716,19,ORN)
        arch(f,x,12.681,.853,.096,.292,'Sill',.744,15,False)
        f.b('Dressed',x,.251,12.638,.267,.33,.615,ORN)
        for z in [17.411,20.926,24.729,28.345,32.138]:ledge(f,z,'Sill',.148,.197,x-.995,x+.995)
        council.garland(f,x,33.728,.753)
        arch(f,x,39.155,1.,.2,.293,'Sill',.531,11)
        for q in [-1,1]:
            f.b('Band',x+q*1.003,.231,37.449,.212,.343,4.253,TRIM)
        ledge(f,35.589,'Dressed',.683,.326,x-1.439,x+1.439,2)
        railing(f.offset(x-1.361,x+1.361),35.784,.871,.639,'Iron',.122,1)
    for z,d,h in [(5.74,.615,.386),(8.197,.71,.69),(12.607,.48,.34),(17.483,.36,.33),(21.436,.46,.494),(28.591,.29,.271),(32.292,.52,.412),(35.124,.41,.277),(40.342,.53,.519)]:
        if z==12.607:
            for x in np.arange(0,f.L+.01,f.L/3):
                ledge(f,z,'Sill',d,h,x-.991,x+.991,2)
        else:ledge(f,z,'Sill',d,h,-d*.7,f.L+d*.7,2)
    # Tall paired columns and embellished parapet
    for i in range(4):
        x=i*step
        for off in (-.295,.295):
            v=x+off
            spindle('Royal',*f.p(v,.391),[(35.175,.33),(35.37,.348),(35.47,.257),(35.622,.268),(35.681,.232),(39.745,.196),(39.792,.233),(39.862,.275),(40.069,.326),(40.162,.332)],12,key=ORN)
        for z in (35.37,40.17,41.634):f.b('Dressed',x,.282,z,1.45,1.15,.225,ORN)
        pilaster(f,x,32.47,35.167,.622,.363,'Band')
        f.b('Dressed',x,.088,41.57,.785,.899,1.142,ORN)
        finial(f.p(x,.172,41.918),1.35,'Band')
    cornice(f,40.836,.579,.876,'Sill',True)
    pediment(f,f.L*.5,41.217,6.761,2.074,'Royal',.792)
    archfill(f,f.L*.5,41.398,.721,.526,'Coal',1.,16,ORN)
    arch(f,f.L*.5,41.402,.736,.112,.621,'Dressed',1.,13,True)
    council.statuary(f)
def chambers():
    group(C+'/05  City Chambers · west pavilion')
    a=(13.798,-53.107);b=(26.596,-53.992);c=(26.293,-58.173);d=(32.548,-58.615);e=(31.914,-68.647);v=(66.954,-68.417)
    f=Frame(b,a);civil_order(f)
    q=Frame((32.661,-68.618),(31.914,-68.647))
    q.b('Ashlar',.33,-.261,25.301,1.386,.844,31.826,WALL)
    q=Frame(a,(11.787,-99.269))
    # Blockwork west side along the stairs. Full-height openings above the receding ground.
    rows=[(9.776,1.316,2.429),(14.32,1.241,2.12),(18.056,1.216,2.192),(21.708,1.294,2.434),(25.659,1.249,2.156),(29.41,1.267,2.109),(33.248,1.275,2.331),(36.762,1.288,2.763)]
    os=[]
    for j in range(12):
        x=(j+.5)*q.L/12
        for z,w,h in rows:
            if z>6.+min(16.348,x*.396):os.append((x,z,w,h,dict(style=2 if z>34 else 0,detail=2 if j<7 and z<25 else 1)))
        if j in [0,5,11]:pilaster(q,x-1.769,7.62,40.372,.721,.291,'Sill')
    pierce(q,os,2.515,41.406,'Whinstone',1,'Sash B','Sill',3)
    for z in [8.262,12.537,17.476,21.412,28.591,32.227,35.116,40.378]:ledge(q,z,'Sill',.318,.317)
    cornice(q,40.853,.536,.659)
    for x in [8.146,22.841,40.834]:
        pipework(q,x,7.+x*.32,40.547,.139,.085)
    for j in range(9):chimney(*q.p((j+.5)*q.L/9,-3.42),44.951,q.a+pi/2,1.736,.693,4.17,4,'Stuart')
    t=Frame(c,b);facade(t,3.726,41.371,'Royal',rows,1,1,panes=3)
    for z in [8.12,17.419,21.419,28.52,32.403,35.131,40.48]:ledge(t,z,'Sill',.29,.35)
    cornice(t,40.898)
    pitch(f,41.531,12.254,2.853,'Roof','Royal',True)
    pitch(q.offset(7.473,q.L-.069),41.327,12.492,3.264,'Roof','Royal',True)
    group(C+'/06  Chambers · recessed stair tower')
    g=Frame(d,c)
    facade(g,3.504,41.258,'Sand',rows,2,1,panes=3)
    for z in [10.314,17.447,25.079,32.37]:ledge(g,z,'Band',.182,.259)
    cornice(g,41.253)
    h=Frame(e,d);facade(h,3.618,41.3,'Ashlar',rows,3,1,panes=2)
    for z in [17.447,25.079,32.37]:ledge(h,z)
    pitch(g,41.35,12.805,3.144,'Roof','Royal',True)
    # Eastern wall follows the actual graded street. Stone terrace with piers, iron and a recessed door.
    group(C+'/07  Chambers · low terrace on Cockburn Street')
    g=Frame((66.146,-61.167),(32.68,-56.275))
    for a,b in [(0,9.16),(9.16,17.349),(17.349,25.559),(25.559,g.L)]:
        t=g.offset(a,b)
        z=zside(*t.p(t.L/2))
        t.pane('Damp',0,t.L,3.42,10.472,0,WALL)
        for i in range(4):
            x=t.L*(i+.5)/4
            if a>16 and i==2:door(t,x,z,1.064,2.359,'Forest','Ashlar',True)
            elif z<8.447:
                window(t,x,8.629,.837,1.184,'Iron','Band',2,1,1,False,'Pane grey')
                for j in range(5):t.cyl('Iron',x-.41+j*.205,.15,8.594,9.89,.017,6,IRON)
        ledge(t,10.458,'Coping',.395,.367)
        railing(t,10.657,.786,.159,'Iron',.158,2)
        for x in [0,t.L]:pilaster(t,x,5.127,10.818,.51,.39,'Coping')
        t.b('Weather',t.L/2,-5.192,10.74,t.L+.1,10.552,.156,ROOF)
    infill([(26.492,-53.993),(32.714,-56.285),(31.891,-67.994),(25.638,-65.948)],2.371,9.368,'Damp')
    g=Frame((32.701,-56.287),(26.5,-54.039))
    door(g,3.314,5.763,1.762,3.067,'Iron green','Royal')
    arch(g,3.314,8.673,1.009,.286,.286)
    wall_lamp(g,4.819,8.182)
    group(C+'/08  Chambers · high eastern range')
    # Tall rear range is set back a further ten metres. Altered bay depths break up the skyline.
    rowsR=[(11.733+3.378*i,1.391 if i<9 else 1.216,2.053 if i<9 else 1.743)for i in range(10)]
    for i,(a1,b1,n,base)in enumerate([((67,-68.41),(59.058,-67.617),3,45.748),((59.058,-67.617),(58.79,-70.47),1,45.71),((58.79,-70.47),(50.352,-69.764),3,45.78),((50.352,-69.764),(42.18,-69.346),2,45.836),((42.18,-69.346),(31.914,-68.647),3,45.82)]):
        f=Frame(a1,b1)
        rr=rowsR[:]
        if i==3:rr=rr[:4]+[(25.45,1.224,3.635),(29.686,1.274,6.918)]+rr[8:]
        facade(f,8.628,base,'Weather' if i==3 else 'Silver' if i in [0,2] else 'Whinstone',rr,n,1,'Milk','Band',-1,2,.041)
        gutter(f,base-.104)
        if i==3:
            for x0 in [0,f.L]:
                f.b('Stuart',x0,.417,29.37,.674,1.266,32.519,TRIM)
                ledge(f,45.593,'Band',1.189,.416,x0-.469,x0+.469)
                pipework(f,x0-.456,11.2,45.469,.126,.082)
        if i!=1:
            for j in range(n):
                x0=(j+.5)*f.L/n
                for z0,wid,ht in rr:
                    f.b('Sill',x0,.027,z0-.057,wid+.233,.194,.125,TRIM)
                    if ht>3:
                        for u0 in range(1,round(ht/1.548)):
                            f.b('Milk',x0,-.119,z0+ht*u0/round(ht/1.548),wid,.069,.051,TIMBER)
            for q0 in [11.26,24.58]:
                f.b('Damp',f.L*.5,.09,q0,f.L,.241,.188,TRIM)
                f.b('Stone moss',f.L*.5,.149,q0+.094,f.L,.126,.054,TRIM)
        for z in [11.342,24.692,35.092,41.967]:ledge(f,z,'Band',.092,.159)
        cornice(f,45.471,.558,.436,'Band')
        pipework(f,.119,11.35,45.462,.176,.084)
        if i!=1:
            pitch(f,base,11.777,3.723,'Roof','Stuart',i==0)
            for x in [f.L*.43]:
                f.b('Zinc',x,-3.741,48.15,.966,1.338,.327,ROOF)
        if i==0:
            finial(f.p(0,.121,45.91),2.524,'Band')
            finial(f.p(f.L,.121,45.91),2.524,'Band')
    g=Frame((65.04,-89.864),v)
    facade(g,3.719,45.79,'Stuart',rowsR,6,1,'Sash','Sill',1,3)
    cornice(g,45.567)
    g=Frame((64.758,-126.338),(65.04,-89.864))
    facade(g,8.172,46.191,'Royal',rowsR[3:],9,1,'Sash','Sill',0,3)
    cornice(g,45.975)
    # High Street front wraps the real courtyard with an arcaded entrance.
    h=Frame((19.38,-123.603),(63.8,-126.771))
    rowsH=[(32.437,1.51,2.614),(36.716,1.46,2.498),(41.015,1.341,2.169)]
    for l,r in [(0,10.02),(h.L-10.2,h.L)]:
        t=h.offset(l,r)
        facade(t,21.45,44.647,'Royal',rowsH+[(28.17,1.39,2.166)],3,1,panes=3)
        cornice(t,44.44);pitch(t,44.68,12.26,3.812,'Roof','Royal',True)
    o=h.offset(10.,h.L-10.18);w=o.L/5
    for j in range(5):
        x=(j+.5)*w
        arch(o,x,29.194,w/2-.476,.436,.318,'Royal',.877,17,True,-1.222)
        for q in (-1,1):pilaster(o,x+q*(w/2-.172),24.379,29.228,.59,.321,'Royal')
        o.b('Royal',x,-.533,31.687,w,1.76,1.14,WALL)
    ledge(o,32.129,'Dressed',.477,.534)
    railing(o,32.443,.93,.069,'Iron',.18,1)
    o.txt('C I T Y    C H A M B E R S',o.L/2,31.593,.364,.424,'Brass','Roman',12.1)
    for t in [h.offset(7.98,h.L-8.29,-30.043),Frame(h.p(10,-30.04),h.p(10)),Frame(h.p(h.L-10.18),h.p(h.L-10.18,-30.04))]:
        facade(t,22.536,44.603,'Sand',rowsH+[(28.162,1.41,2.159)],round(t.L/3.34),1,panes=3)
        cornice(t,44.28)
        pitch(t,44.62,11.125,3.43,'Roof','Royal',True)
    door(h.offset(8.,h.L-8.,-29.951),14.045,26.755,2.145,3.813,'Door')
    box('Walk',41.84,-108.39,26.378,26.94,33.301,.518,h.a,WALL)
    p=footprint(26564164);cut=Polygon([h.p(a,b)for a,b in [(10,1),(h.L-10.18,1),(h.L-10.18,-30.04),(10,-30.04)]])
    triangulated('Roof',p.difference(cut),41.217,key=ROOF)
    for i in [(-18.15,-117.749),(48.873,-78.69)]:
        spindle('Silver',*i,[(42.,.056),(56.,.043)],9,key=IRON)
    flag(Frame((45.848,-78.247),(49.623,-77.044)),3.0,.682,45.5,10.644,1.2)
    council.roofs()
    world.status()
