"""Northern front of the valley. Scott's open spire and the great station hotel."""
from crown import *
from crossing import dome
from market import screen
import land
T='11  Princes Street'
def dial(f,x,z,r,d=.12):
    for gap,s,m in [(.091,1.141,'Band'),(.168,1.104,'Dressed'),(.237,1.011,'Gunmetal'),(.251,.961,'Clock face')]:
        tube(m,f.p(x,d-.13,z),f.p(x,d+gap,z),s*r,40,key=ORN)
    for j in range(60):
        a=j*pi/30.;q=.744 if j%5==0 else .871
        f.line('Sash black',x+q*r*sin(a),z+q*r*cos(a),x+.928*r*sin(a),z+.928*r*cos(a),d+.277,.039,r*(.057 if j%5==0 else .014),ORN)
    # Both hands are physical: late afternoon, including the station clock's characteristic advance.
    for a,l in [(4.236*pi/6.,.579),(14*pi/30.,.781)]:
        f.line('Sash black',x-.14*r*sin(a),z-.14*r*cos(a),x+l*r*sin(a),z+l*r*cos(a),d+.324,.037,.058*r,ORN)
    tube('Gilt',f.p(x,d+.29,z),f.p(x,d+.386,z),r*.094,14,key=ORN)
def balmoral_clock():
    group(T+'/01  The Balmoral · clock tower')
    x,y=166.746,201.268
    box('Royal',x,y,42.511,11.133,10.986,24.241,.026,WALL)
    p=regular(x,y,7.939,4,pi/4+.026)
    for a,b in cycle(p):
        f=Frame(a,b);L=f.L
        f.pane('North',0,L,28.327,53.614,0,WALL)
        dial(f,L*.5,47.508,2.894,.273)
        for z,d,h in [(38.316,.36,.47),(41.546,.61,.57),(42.106,.445,.233),(52.438,.803,.641),(53.181,.512,.268)]:
            ledge(f,z,'Sill',d,h,-.236,L+.236,2)
        for u in (1.026,L-1.026):
            pilaster(f,u,42.375,52.588,.64,.46,'Royal')
            for z in np.arange(43.,52.08,.946):f.b('Dressed',u,.321,z,.871,.424,.417,TRIM)
            for z in (37.511,40.125):window(f,u,z,.743,1.62,'Sash dark','Band',1,-1,0,False)
        pediment(f,L*.5,52.97,L*.54,1.989,'Royal',.714,True)
        gable(f,L*.5,53.155,L*.353,3.851,'Royal',.693,'peak',.168,'Band',False,False)
        finial(f.p(L*.5,.053,56.873),1.15,'Band')
        roundtower(*f.p(.041,.0),39.024,54.634,.926,'Royal','Band',3.75,8)
        for u in [2.433,8.747]:pinnacle(*f.p(u,.18),53.236,2.474,.311,'Dressed',False)
    spindle('Leaded',x,y,[(53.118,6.213),(54.771,5.637),(57.491,4.183),(58.957,3.334),(59.32,3.194)],8,key=ROOF,offset=pi/8)
    # Open lantern, colonnettes, domed lead cap and the little weather vane above.
    for dx,dy in circle(8,pi/8):
        a=x+dx*2.553;b=y+dy*2.553
        spindle('Band',a,b,[(58.86,.478),(59.642,.387),(59.913,.312),(62.593,.251),(62.857,.426),(63.236,.437)],9,key=TRIM)
    spindle('Sill',x,y,[(58.822,3.286),(59.112,3.381),(59.38,3.119)],12,key=ROOF)
    spindle('Band',x,y,[(62.961,2.923),(63.287,3.111),(63.417,3.021)],12,key=ROOF)
    dome((x,y),63.44,3.206,3.791,'Leaded',16)
    spindle('Gunmetal',x,y,[(67.03,.133),(68.835,.116),(69.032,.277),(69.32,.233),(69.436,.086),(72.761,.061)],9,key=IRON)
    beam('Gold',(x-1.267,y,71.28),(x+1.083,y,71.28),.084,.121,ORN)
    t=frame_at(x,y,0.,2.338)
    t.panel('Gilt',[(.017,71.281),(.629,71.549),(.63,71.03)],-.044,.044,ORN)
    t.b('Gilt',2.087,0,71.273,.561,.106,.632,ORN)
def hotel():
    group(T+'/02  North British Hotel · station front')
    pts=[(139.352,150.38),(194.464,150.207),(194.061,207.023),(138.49,205.175)]
    h=30.23
    for j,(a,b) in enumerate(cycle(pts)):
        g=Frame(a,b);L=g.L
        if j==0:
            # retaining podium visible over the train shed
            facade(g,-11.436,8.479,'Smoke',[(1.688,1.128,2.283),(5.262,1.322,2.184)],16,0,'Sash dark','Band',0,2,.042)
            for z in [1.1,4.569,7.868]:ledge(g,z,'Band',.264,.419)
            for i in range(15):
                u=(i+.5)*L/15
                arch(g,u,3.966,1.181,.277,.374,'Band',.614,9)
                archfill(g,u,3.959,1.166,.144,'Coal',.611,9)
        for k,(l,r) in enumerate([(0,.124),(.124,.37),(.37,.63),(.63,.876),(.876,1.)]):
            ev=h+.043*(k%2);n=2 if k in (0,4) else 4
            part=g.offset(l*L,r*L,.801 if k%2==0 else 0.)
            w=part.L/n
            if k%2==0:
                for u in [l*L,r*L]:
                    t=Frame(g.p(u,0),g.p(u,.802));t.pane('North',0,t.L,-8.116,h+.52,0,WALL)
            levels=[(8.323,1.8,3.113),(13.024,1.511,2.398),(17.078,1.489,2.483),(20.895,1.447,2.515),(24.792,1.289,2.302),(28.142,1.218,1.425)]
            facade(part,-9.443,ev,'Royal' if j in (0,3) else 'North',levels,n,1 if j<1 or j==3 else 0,'Sash','Sill',0,2,.096)
            for z,d,h0 in [(7.88,.57,.443),(11.781,.576,.364),(16.44,.374,.338),(24.218,.52,.409),(27.573,.293,.276)]:ledge(part,z,'Band' if z<10 else 'Sill',d,h0)
            cornice(part,ev-.259,.54,.567,'Dressed',j in (0,3))
            for u in [0,part.L]:pilaster(part,u,8.117,29.814,.464,.304,'Band')
            for u in [.5+q for q in range(n)]:
                x=w*u
                if k%2==1 or j==0:
                    arch(part,x,11.13,.924,.261,.209,'Royal',.533,10)
                    for z in (20.035,23.794):
                        if (k+int(u))%2:pediment(part,x,z,1.714,.488,'Dressed',.173,int(u)%2==0)
                if k%2:
                    dormer(part,x,ev+.193,1.779,2.041,-.597,'North','round' if int(u)%2 else 'peak','Sash',0,3.882)
            if k%2==0:
                top=ev+(4.351 if k==2 else 3.796)
                part.b('Royal',part.L*.5,-1.84,(ev+top)*.5,part.L,3.76,top-ev+.109,WALL)
                for i in range(n):
                    window(part,(i+.5)*w,ev+.81,1.143,2.208,'Sash','Sill',1,3,1,False)
                ledge(part,top,'Dressed',.547,.462)
                gable(part,part.L*.5,top,part.L,4.121 if k==2 else 3.318,'North',.664,'peak',.411,'Royal',False,True)
                pediment(part,part.L*.5,top+1.24,part.L*.373,1.332,'Dressed',.704,True)
                for xx in [.298,part.L-.299]:finial(part.p(xx,.23,top+.051),2.521,'Royal')
        pitch(g,h,15.227,5.627,'Roof','North',True)
        for q in [1.054,7.209,14.163,20.772,31.11,37.565,45.72,L-1.673]:
            summit=rng.uniform(36.546,39.987)
            if j==0 and 27<q<39:summit-=5.619
            chimney(*g.p(q,-7.433),summit,g.a+pi*.5,3.176,1.569,9.818,5,'Royal',0)
        if j==0:
            f=g.offset(L*.347,L*.653,1.01)
            f.b('Band',f.L*.5,.284,14.537,f.L,.521,1.712,TRIM)
            f.txt('T H E   B A L M O R A L',f.L*.5,14.559,.599,1.036,'Gilt','Roman',f.L-.561,.028)
    for x,y in [(142.639,154.),(191.19,154.438),(190.633,201.335),(142.796,201.456)]:
        roundtower(x,y,30.117,36.19,2.294,'Royal','Band',0.,8)
        dome((x,y),36.141,2.367,2.873,'Leaded',12)
    # Two projecting bay towers and freely standing octagonal cupola on the south elevation
    for x,y in [(165.296,153.2),(143.427,177.496),(190.624,180.016)]:
        roundtower(x,y,30.154,38.734,3.661,'Royal','Dressed',0,8,True)
        for dx,dy in circle(8,pi/8):
            t=frame_at(x+3.393*dx,y+3.393*dy,atan2(dx,-dy),2.9)
            window(t,1.45,34.186,1.251,3.366,'Sash','Dressed',1,1,1,False)
            pediment(t,1.45,37.819,1.764,.476,'Sill',.388)
        dome((x,y),38.669,3.962,4.078,'Leaded')
    slab('Leaded',pts,27.062,30.118,ROOF)
    group(T+'/03  Waverley Market roof and north wall')
    p=footprint(-1113940,.521)
    triangulated('Walk',p,6.139,ROOF)
    for a,b in cycle(polyps(p)):
        f=Frame(a,b)
        if f.L>.406:f.pane('Basalt',0,f.L,-11.472,6.219,0,WALL)
        ledge(f,6.046,'Coping',.269,.467)
        if f.L>3.5:railing(f,6.12,1.139,-.314,'Iron green',.186,0)
        if f.L>35 and f.y<150.9:
            for u in np.arange(1.64,f.L,3.87):
                f.b('Band',u,.2,-1.617,.61,.53,15.879,TRIM)
                f.pane('Pane blue',u+.65,u+3.114,1.55,4.124,.091,GLASS)
    for x0,x1,y0,y1 in [(26.,110.,151.41,161.26),(17.18,32.,182.21,187.04),(110.,127.,157.,184.),(60.,86.,181.,199.),(18.6,27.,154.,170.)]:
        if x0<20 and y0<178:y1=166.
        box('Coping',(x0+x1)*.5,(y0+y1)*.5,6.779,x1-x0,y1-y0,1.28,0,TRIM)
        box('Grass',(x0+x1)*.5,(y0+y1)*.5,7.425,x1-x0-.368,y1-y0-.348,.12,0,WALL)
    for x in [26.87,37.46,48.1,60.41,94.53,106.48]:
        box('Zinc',x,172.441,6.732,4.362,5.,1.314,0,ROOF)
        for b in [171.15,173.433]:
            spindle('Leaded',x,b,[(7.342,.962),(7.622,.992)],12,key=ROOF)
            spindle('Iron',x,b,[(7.612,.753),(7.668,.758)],12,key=ROOF)
    for q in [(14.311,152.192),(14.722,179.541),(21.799,197.164)]:
        x,y=q;box('Gunmetal',x,y,5.89,4.055,6.997,4.218,0,WALL)
        screen(Frame((x-2.058,y+3.489),(x-2.058,y-3.48)),3.828,3.972,7,2,d=.031)
    f=Frame((13.946,164.116),(14.112,150.519))
    screen(f,.86,5.366,8,2,d=.251)
    f.b('Iron green',f.L*.5,.434,6.52,12.99,.449,1.234,SHOP)
    f.txt('WAVERLEY   MARKET',f.L*.5,6.524,.698,.853,'White','Sans',12.334)
    # 19th-century north abutment below Princes Street
    f=Frame((138.333,149.69),(16.942,149.576))
    f.pane('Whinstone',0,f.L,-11.69,6.27,0,WALL)
    world.status()
def pointed(f,z,s,h,w,m='Smoke',d=0.,th=.42):
    # Open ogive. All archivolts are modelled on both sides so they are visible against the sky.
    x=f.L/2
    for q in (-1,1):
        for k in range(3):
            r=w*.5+k*th*.629
            u=d+(k*.73-.52)*th
            a=f.p(x+q*r,u,z)
            t=f.p(x+q*r,u,s)
            tube(m,a,t,th*(.69-k*.089),8,key=TRIM)
            p=[f.p(x+q*r*(1-v**1.89),u,s+(h-s+.534*k*th)*v) for v in np.linspace(0,1,11)]
            for a,b in pairs(p):beam('Whinstone' if k==2 else m,a,b,th*.965,th*(1.26-k*.21),TRIM)
def scott():
    group(T+'/04  Scott Monument · four open arches')
    X,Y=-72.786,187.793;z=5.556
    def anchor(a,b):return X+a*.9993-b*.039,Y+a*.039+b*.9993
    for i in range(5):
        w=19.2-1.159*i
        box('Granite',X,Y,z+.154*i-.913,w,w,1.989,.039,WALL)
    for i in range(4):
        a=pi/2*i+.039
        x=X+6.19*sin(a);y=Y-6.19*cos(a)
        f=frame_at(x,y,a,12.396)
        pointed(f,z+.52,15.7,23.644,9.447,'Soot',0,.718)
        pointed(f,z+.82,15.687,24.327,10.328,'Whinstone',.613,.318)
        for q in [-1.,1.]:
            for t in np.linspace(.06,.916,11):
                x0=f.L*.5+q*5.67*(1-t**1.89);h=15.703+9.476*t
                beam('Soot',f.p(x0,.591,h),f.p(x0+.396*q,.698,h+.567),.32,.31,ORN)
            for u in np.arange(.12,.95,.121):
                a0=f.p(f.L*.5+q*(6.-u*3.),-.707*u,18.654+u*8.51)
                b0=f.p(f.L*.5+q*(6.32-u*3.),-.707*u,19.251+u*8.51)
                tube('Smoke',a0,b0,.141,6,.037,key=ORN)
        t=f.offset(0,1)
        p=f.p(0,-.002)
        spindle('Soot',*p,[(4.917,2.165),(7.614,2.247),(7.942,2.38),(8.085,1.985),(14.423,1.798),(14.528,2.117),(15.22,1.856),(20.079,1.523),(22.875,1.228),(24.965,.983)],8,key=WALL,offset=pi/8)
        for a1,b1 in circle(8,pi/8):
            spindle('Whinstone',p[0]+a1*1.665,p[1]+b1*1.665,[(6.369,.483),(7.611,.41),(8.062,.308),(13.78,.244),(14.197,.321),(14.547,.38)],8,key=TRIM)
        pinnacle(*p,23.52,11.864,1.19,'Soot')
        for b1 in [-1.,1.]:
            p0=(p[0]+1.726*cos(a)*b1,p[1]+1.726*sin(a)*b1)
            pinnacle(*p0,14.678,8.343,.624,'Soot',False)
            p0=(p[0]+1.67*sin(a)*b1,p[1]-1.67*cos(a)*b1)
            pinnacle(*p0,15.267,9.411,.627,'Smoke',False)
        for d in [-1.,1.]:
            p0=f.p(.01,.25*d,21.65)
            p1=f.p(3.662,-3.375+.21*d,29.327)
            beam('Soot',p0,p1,.706,.768,TRIM)
        pinnacle(*f.p(f.L*.5,-.041),23.698,5.381,.527,'Soot')
    # Upper octagon and arcaded stair turret
    spindle('Soot',X,Y,[(19.232,3.885),(22.937,5.261),(23.536,5.128),(23.897,5.677),(24.157,5.7),(26.,4.463),(26.81,4.107),(31.367,3.756),(36.195,3.226),(36.654,3.73),(37.13,3.713),(37.474,2.855),(42.543,2.146),(44.377,2.276)],8,key=WALL,offset=pi/8)
    for j in range(8):
        a=j*pi*.25+.039
        f=frame_at(X+4.091*sin(a),Y-4.091*cos(a),a,3.227)
        lancet(f,1.619,26.076,1.783,7.148,.064,'Smoke','Cavity',False)
        pinnacle(*f.p(.077,-.326),23.791,16.83,.713,'Soot',False)
        g=f.offset(0,f.L,-1.519)
        lancet(g,1.622,37.371,1.137,4.749,.146,'Smoke','Cavity',False)
        pinnacle(*g.p(.461,-.156),36.693,11.384,.431,'Soot',False)
        for z0,z1,r,r2 in [(44.048,57.834,2.392,1.021),(57.834,64.597,1.021,.154)]:
            beam('Whinstone',f.p(1.617,r-4.091,z0),f.p(1.617,r2-4.091,z1),.23,.26,ORN)
            for u in np.linspace(.1,.968,11):
                h=lerp(z0,z1,u);d=lerp(r,r2,u)-4.091
                tube('Soot',f.p(1.617,d,h),f.p(1.616,d+.365,h+.472),.127,5,.04,key=ORN)
    spindle('Soot',X,Y,[(44.219,2.529),(44.552,2.636),(46.757,2.128),(53.448,1.374),(60.425,.677),(64.685,.116)],8,key=ROOF,offset=pi/8)
    finial((X,Y,64.117),2.71,'Soot')
    # Pale statue and base set back inside the arches
    spindle('Pumice',X,Y,[(6.139,2.263),(6.578,2.263),(6.676,1.643),(8.821,1.554),(8.897,1.731),(9.151,1.729)],8,key=ORN)
    box('Whitewash',X,Y-.204,10.153,1.858,1.427,1.892,.041,ORN)
    ball('Pumice',(X,Y,11.03),(.877,.713,1.196),10,ORN)
    ball('Whitewash',(X,Y,12.482),(.461,.501,.568),12,ORN)
    for d in [-1,1]:
        pipe('Pumice',[(X+.466*d,Y,10.321),(X+.671*d,Y+1.236,10.397),(X+.792*d,Y+1.223,9.163)],.343,9,ORN)
    world.status()
def build():
    rng.seed(1903);balmoral_clock();hotel();scott()
