"""Western skyline. The banking hall, the New College crown and upper Lawnmarket."""
from crown import *
from crossing import dome
T='12  The Mound'
def bank():
    group(T+'/01  Bank of Scotland · garden elevation')
    # The garden side is substantially taller than the street front at the head of Bank Street.
    a,b=(-100.876,-31.016),(-133.753,-28.631)
    f=Frame(a,b);L=f.L
    house=[a,b,(-134.533,-40.31),(-143.931,-41.243),(-145.079,-54.847),(-94.786,-58.933),(-92.24,-45.307),(-101.691,-42.638)]
    triangulated('Leaded',Polygon(house),40.457,ROOF)
    # Lower north retaining terrace
    for a0,b0 in [((-80.636,-27.279),(-153.108,-21.479)),((-153.108,-21.479),(-153.923,-50.716)),((-84.77,-54.7),(-80.636,-27.279))]:
        t=Frame(a0,b0)
        t.pane('Weather',0,t.L,-2.42,21.693,0,WALL)
        for u in np.arange(1.87,t.L,4.076):
            t.b('Band',u,.192,13.631,1.12,.623,15.91,TRIM)
            if t.L>50:
                window(t,u+1.864,16.552,1.312,2.644,'Sash dark','Sill',1,0,1,False)
        ledge(t,19.742,'Band',.451,.42);ledge(t,21.574,'Sill',.612,.374)
        railing(t,21.774,1.246,.192,'Iron',.173)
        for u in np.arange(.16,t.L,8.274):
            t.b('Royal',u,.073,22.334,.86,.89,1.6,TRIM)
            t.b('Sill',u,.094,23.148,1.161,1.161,.223,TRIM)
            ball('Band',t.p(u,.07,23.539),.304,9,ORN)
    slab('Walk',[(-80.734,-27.29),(-153.1,-21.506),(-154.,-44.932),(-82.155,-53.621)],19.115,21.645,TRIM)
    row=[(22.591,1.424,2.821),(27.264,1.527,2.937),(32.184,1.572,4.761),(38.791,1.304,1.734)]
    for j,(a0,b0) in enumerate(cycle(house)):
        t=Frame(a0,b0);n=max(2,round(t.L/3.942))
        facade(t,9.43,41.387,'Bank',row,n,1 if j in (0,2,4,6) else 0,'Sash','Dressed',1,2,.067)
        for z,h,d in [(21.623,.632,.712),(26.654,.576,.743),(31.59,.35,.494),(38.044,.817,1.083),(41.253,.561,.672)]:
            ledge(t,z,'Dressed',d,h,-.198,t.L+.198,2)
        cornice(t,41.327,.57,.665,'Royal',True)
        if n>=3:
            for i in range(n+1):
                x=i*t.L/n
                if j in (0,4):
                    t.b('Royal',x,.151,26.178,.787,.654,9.765,TRIM)
                    for z in np.arange(22.,31.,.581):t.b('Band',x,.521,z,.941,.344,.093,TRIM)
                    spindle('Dressed',*t.p(x,.644),[(31.428,.49),(31.67,.583),(31.857,.475),(32.066,.435),(37.461,.387),(37.669,.49),(37.948,.591)],12,key=ORN)
                    t.b('Sill',x,.588,37.966,1.26,1.29,.249,TRIM)
                elif i in (0,n):pilaster(t,x,21.716,40.931,.946,.674,'Dressed')
                if i<n and j in (0,2,4,6):
                    u=x+t.L/n*.5
                    pediment(t,u,37.294,2.036,.436,'Dressed',.274,i%3==0)
                    arch(t,u,25.438,.818,.194,.181,'Royal',.686,11)
                    archfill(t,u,25.438,.818,.088,'Pane grey',.649)
                    ledge(t,30.638,'Band',.327,.283,u-1.182,u+1.182)
        if t.L>13: pitch(t,41.449,min(13.13,t.L*.51),3.447,'Roof','Royal',True)
    for x,y in [(-141.724,-44.354),(-96.075,-48.234),(-140.7,-52.219),(-98.723,-54.136)]:
        roundtower(x,y,31.11,43.715,2.78,'Royal','Sill',0.,8)
        dome((x,y),43.689,2.797,4.274,'North',16)
    for j in [0,1]:
        g=f if j==0 else Frame((-144.32,-54.922),(-94.805,-58.886))
        t=g.offset(g.L*.5-5.682,g.L*.5+5.682,1.067)
        t.b('Royal',5.682,-.929,37.919,11.356,1.88,15.291,WALL)
        for u in [1.481,5.682,9.879]:
            window(t,u,32.676,1.847,4.523,'Sash','Dressed',2,2,1,False)
            pediment(t,u,37.858,2.496,.59,'Sill',.233)
            window(t,u,39.65,1.473,2.11,'Sash','Dressed',2,0,1,False)
        for u in [.072,3.373,7.997,11.254]:
            for d in [-.302,.302]:
                pilaster(t,u+d,31.333,42.328,.545,.678,'Dressed',True)
        cornice(t,42.711,.961,.902,'Sill')
        pediment(t,5.682,43.165,10.614,3.738,'Dressed',.939)
        for d,r,m in [(.723,1.041,'Band'),(.853,.832,'Pallor'),(.879,.608,'Pane grey')]:
            tube(m,t.p(5.682,.04,44.263),t.p(5.682,d,44.263),r,21,key=ORN)
        for x in [.383,10.976]:finial(t.p(x,.098,43.348),1.831,'Royal')
    group(T+'/02  The banking hall · copper dome')
    x,y=-118.91,-44.919
    box('Royal',x,y,42.063,13.072,12.999,10.093,-.082,WALL)
    spindle('Bank',x,y,[(44.865,7.736),(45.437,7.95),(46.303,7.298),(49.08,7.283),(49.363,7.847),(49.821,7.421)],12,key=WALL)
    for i in range(12):
        a=i*pi/6-.086
        t=frame_at(x+7.073*sin(a),y-7.073*cos(a),a,3.705)
        for u in [.517,3.197]:pilaster(t,u,45.918,49.69,.424,.421,'Dressed')
        t.pane('Pane',1.146,2.561,46.362,48.15,.068,GLASS)
        arch(t,1.85,48.15,.728,.301,.236,'Royal',.88,13,False)
        archfill(t,1.85,48.15,.727,.056,'Pane grey',.86)
    dome((x,y),49.697,7.528,9.158,'Copper',24)
    for dx,dy in circle(12):
        pipe('Leaded',[(x+7.55*u*dx,y+7.55*u*dy,49.83+9.11*z) for u,z in [(1.,.052),(.92,.35),(.782,.54),(.497,.804),(.274,.931)]],.128,6,ROOF)
    spindle('Royal',x,y,[(57.634,1.844),(58.124,2.038),(58.663,1.576),(60.332,1.51),(60.61,1.74)],12,key=ROOF)
    for dx,dy in circle(8):spindle('Sill',x+dx*1.682,y+dy*1.713,[(58.38,.15),(60.653,.132)],8,key=ORN)
    dome((x,y),60.633,1.826,1.912,'Copper')
    finial((x,y,62.57),1.958,'Gilt')
    for x in [6.814,L-6.814]:flag(f,x,-1.028,41.217,7.074,1.113)
def new_college():
    group(T+'/03  New College and the Hub')
    # Eastern and western projecting towers on Mound Place. Crow-stepped wings, paired lancets.
    for j,(x,y,roof,side) in enumerate([(-243.758,-58.089,48.445,6.581),(-270.822,-57.931,50.797,7.14),(-262.029,-58.249,49.409,6.214),(-229.452,-83.793,53.332,5.441)]):
        box('Whinstone',x,y,(roof+17)*.5,side,side,roof-17.,.042,WALL)
        for q in range(4):
            a=q*pi/2+.042;t=frame_at(x+sin(a)*side*.5,y-cos(a)*side*.5,a,side)
            for z in (roof-2.931,roof-.174):ledge(t,z,'Band',.394,.498)
            for u in (.382,.617):
                lancet(t,side*u,roof-15.232,.944,11.642,.053,'Band','Pane',False)
            pilaster(t,.231,24.06,roof,.657,.581,'North')
            pinnacle(*t.p(.191,.11),roof-.31,7.141,.553,'Whinstone')
            for n in range(5):t.b('Band',(n+.5)*side/5,.0,roof+.406,.666,.624,.942,TRIM)
    # Doric porticoes of the National Gallery and the Academy
    group(T+'/04  The galleries')
    for i,a,b,ht in [(5182746,(-240.963,105.3),(-272.152,104.394),16.741),(5182745,(-287.,132.52),(-258.931,133.841),15.572),(5182746,(-274.093,28.12),(-241.69,29.53),16.389)]:
        f=Frame(a,b);z=5.849
        f.b('Royal',f.L*.5,.057,z+.193,f.L+1.33,7.817,1.39,TRIM)
        f.b('Royal',f.L*.5,.2,ht-.393,f.L+.521,7.244,1.521,TRIM)
        for u in np.linspace(.95,f.L-.95,8):
            spindle('Dressed',*f.p(u,2.693),[(z+.663,.931),(z+.974,.882),(ht-1.674,.703),(ht-1.576,.83),(ht-1.431,.998)],14,key=TRIM)
            f.b('Pallor',u,2.693,ht-1.213,2.14,2.114,.365,TRIM)
        pediment(f.offset(0,f.L,3.704),f.L*.5,ht+.152,f.L*.944,3.481,'Royal',.551)
    world.status()
def build():
    rng.seed(1806);bank();new_college()
    south_entry(Frame((-145.079,-54.847),(-94.786,-58.933)))

def south_entry(street):
    """Five bays on Bank Street. The outer two sit back behind the central portico."""
    from shop import door, wall_lamp
    from bowplan import bstreet
    group(T+'/05  Head office · entrance on Bank Street')
    g=street.offset(street.L*.5-9.869,street.L*.5+9.869,.846)
    x=g.L*.5
    for s in (-1,1):
        side=g.offset(x-9.78,x-5.431) if s<0 else g.offset(x+5.431,x+9.78)
        u=side.L*.5
        side.b('Bank',u,-.427,32.537,side.L,.879,17.588,WALL)
        for z in [25.822,31.181,37.557,41.195]:ledge(side,z,'Royal',.492,.356,style=2)
        for z,h in [(27.241,2.97),(32.296,4.053)]:
            window(side,u,z,1.775,h,'Sash B','Dressed',3,3,3,False)
            pediment(side,u,z+h+.381,2.722,.632,'Sill',.432)
        cornice(side,41.531,.672,.566,'Dressed')
        for u in [.137,side.L-.162]:pilaster(side,u,31.347,37.281,.498,.281,'Royal',True)
        for u in [x+4.051*s,x+8.713*s]:
            g.b('Royal',u,.041,28.531,.667,.541,5.326,TRIM)
            wall_lamp(g.offset(0,g.L,.303),u,29.456,.777,.639)
        rail=street.offset(.631,street.L*.5-6.007,1.927) if s<0 else street.offset(street.L*.5+6.007,street.L-.631,1.927)
        z0,z1=[bstreet(*rail.p(t))+.165 for t in [0.,rail.L]]
        beam('Band',rail.p(0,0,z0+.16),rail.p(rail.L,0,z1+.16),.385,.484,TRIM)
        railing(rail,(z0+.33,z1+.33),1.09,m='Iron',spacing=.124,ornate=1)
        for u in [0.,rail.L]:
            base=bstreet(*rail.p(u))+.131
            rail.b('Royal',u,0,base+.721,.682,.697,1.477,TRIM)
            rail.b('Sill',u,0,base+1.419,.859,.849,.179,TRIM)
            finial(rail.p(u,0.,base+1.513),.712,'Cast')
    g.b('Bank',x,-.249,28.167,11.208,1.047,6.226,WALL)
    for i in range(8):
        h=25.996+i*.631
        for u in [-4.782,-1.628,1.628,4.782]:g.b('Royal',x+u,.241,h,.963,.14,.598,TRIM)
    for a in [-3.296,0,3.296]:
        u=x+a;t=29.102
        arch(g,u,t,1.225,.336,.517,'Dressed',.982,15,True,.19)
        archfill(g,u,t,1.215,.381,'Cavity',.986)
        for aa in np.arange(0.,pi+.002,pi/12):g.line('Cast',u,t,u+1.242*cos(aa),t+1.19*sin(aa),.449,.071,.036,IRON)
        for r in [.385,.841,1.193]:
            pipe('Cast',[g.p(u+r*cos(aa),.466,t+r*.986*sin(aa))for aa in np.linspace(0,pi,25)],.027,6,IRON)
        door(g,u,26.198,2.318,2.798,'Sash black','Dressed',False,'',.381)
        for p in [-1,1]:
            for k in range(7):g.b('Iron dark',u+p*(.135+k*.149),.551,27.573,.034,.062,2.753,IRON)
            for z in [26.574,27.337,28.651]:g.b('Cast',u+.561*p,.559,z,1.116,.046,.041,IRON)
    for j in range(4):
        u=x+(j-1.5)*3.381
        spindle('Royal',*g.p(u,1.202),[(25.95,.519),(26.315,.541),(26.355,.427),(26.499,.48),(26.59,.383),
            (30.012,.329),(30.116,.361),(30.208,.344),(30.27,.477),(30.379,.512)],20,key=TRIM)
        for h in (26.283,30.433):g.b('Sill',u,1.196,h,1.147,1.114,.193,TRIM)
        for aa in np.arange(0,tau,.3927):
            g.line('Band',u+.354*cos(aa),26.711,u+.322*cos(aa),29.955,1.21+.334*sin(aa),.036,.046,TRIM)
    for i in range(3):g.b('Dressed',x,1.405,26.14-.145*i,11.589+.32*i,1.812+.648*i,.173,TRIM)
    g.b('Royal',x,.95,30.946,11.712,2.074,.851,TRIM)
    ledge(g,30.589,'Sill',2.112,.141,x-5.924,x+5.924)
    g.txt('B A N K   O F   S C O T L A N D',x,30.989,1.998,.339,'Gilt','Roman',9.517,.013)
    cornice(g.offset(x-6.,x+6.,1.711),31.503,.622,.591,'Dressed')
    # Small iron balcony and the deep central arched window above the entablature.
    railing(g.offset(x-5.726,x+5.726,1.908),31.817,1.116,m='Cast',spacing=.129,ornate=1)
    g.b('Royal',x,.416,35.016,3.398,.299,6.014,TRIM)
    g.b('Cavity',x,.596,34.22,2.371,.123,4.116,GLASS)
    window(g.offset(0,g.L,.688),x,32.269,2.286,3.761,'Sash B','Dressed',4,2,3,False)
    archfill(g,x,36.069,1.156,.718,'Pane grey',1.)
    arch(g,x,36.069,1.174,.189,1.012,'Dressed',1.,19,True,.568)
    for s in (-1.,1.):
        pilaster(g,x+1.594*s,32.077,37.576,.344,.684,'Dressed',True)
        pilaster(g,x+5.31*s,31.986,37.589,.519,.459,'Sill',True)
        pipework(street,street.L*.5+11.591*s,25.625,41.297,.833,.074,'Pipe',.874)
