"""North bank. Model the street walls of Princes Street from their registered edges."""
from shop import *
from market import screen
from crossing import dome
from land import yp,zp
from princes import dial
from council import urn
T='11  Princes Street'
retail={
 188190500:['J E N N E R S'],
 289545756:['THE  OLD  WAVERLEY','CITY  GIFTS'],
 81357301:['B O O T S','P R I N C E S   S T R E E T','S C O T L A N D','C A F É   3 4'],
 289545757:['T H E   A R C A D E','HIGHLAND  WEAR','Nº  2 5'],
 289545761:['B O O K W O R L D'],289203052:['HIGH  STREET  GIFTS'],289077682:['THE WATERLOO'],289203054:['THE  TEA  ROOMS'],
 289077671:['P R I N C E S','S T U D I O','EDINBURGH  STORES','ATELIER']}
# Distinct groups of windows, including postwar glazing nearer the bridge.
def modern(f,z,e,n,accent):
    w=f.L/n
    f.pane('Pallor',0,f.L,z,e,0,WALL)
    levels=max(2,round((e-z)/3.488))
    h=(e-z)/levels
    for i in range(n):
        g=f.offset(w*i,w*(i+1))
        if (i%6==0 or i%6==5) and accent:
            for j in range(1,levels):
                g.b('Sill',w*.5,.044,z+j*h,w-.01,.222,.039,TRIM)
            continue
        for j in range(levels):
            a=z+j*h
            t=g.offset(.071,w-.068,.31 if i%4 in [1,2] else .126)
            screen(t,a+.642,h-.823,2,2,mat=['Pane','Pane grey','Pane pale','Pane blue'])
            t.b('Zinc',t.L*.5,-.092,a+.264,w,.272,.707,WALL)
        for u in [.077,w-.077]:g.b('Slate paint',u,.163,(z+e)*.5,.107,.424,e-z,TRIM)
    ledge(f,e,'Leaded',.41,.213)
def streetfront(i,f,e,mat):
    if i not in retail:return False
    x,y=f.p(f.L*.5)
    if f.L<5.6 or y>yp(x)+21 or f.u<.77:return False
    state=rng.getstate();rng.seed(i)
    L=f.L;z=zp(x)+.121
    top=z+(5.688 if i in [188190500,289077671] else 4.337)
    if i==188190500:
        jenners(f,top,e,z)
    else:
        if i in [81357301,289545761]:modern(f,top,e,max(4,round(L/2.767)),i==289545761)
        else:
            scot=i in [289545756,289077682]
            n=max(2,round(L/(3.433 if scot else 2.924)))
            rows=max(2,round((e-top)/4.107))
            dz=(e-top)/rows
            op=[(top+dz*(j+.159),1.383,dz*(.61 if j!=rows-1 else .536))for j in range(rows)]
            facade(f,top,e,'Pale' if i==289077671 else mat,op,n,1,'Sash B' if scot else 'Sash dark','Sill',2,2,.11,scot)
            for j in range(rows):
                ledge(f,top+dz*(j+.101),'Sill',.292 if j%2 else .442,.211)
                if not scot:
                    for k in range(n):
                        a=(k+.5)*L/n
                        if j==0:pediment(f,a,top+.81*dz,1.773,.406,'Sill',.225,k%2==1)
                        if j%3==1:f.b('Pallor',a,.01,top+dz*(j+.89),1.363,.166,.369,TRIM)
            if scot:
                for k in [0,n-1] if n>3 else [1]:
                    a=(k+.5)*L/n
                    gable(f,a,e-.06,3.762,3.374,mat,.51,'peak',.34,'Sill',True,True)
                    oriel(f,a,top+.376,e-.556,3.101,.871,'Sill','Sash dark',rows,True,3)
            if i==289077671:
                railing(f.offset(.28,L-.31),top+.394,.914,.586,'Iron',.119,1)
                roundtower(*f.p(L-.74,-.205),top+.276,e+.77,1.996,'Pale','Sill',0.,12)
                dome(f.p(L-.74,-.205),e+.712,2.121,2.076,'Leaded',12)
                for a in [f.a-.211,f.a+.566,f.a+1.306]:
                    px,py=f.p(L-.74,-.205)
                    b=frame_at(px+1.999*sin(a),py-1.999*cos(a),a,1.293)
                    for h,w,v in op:window(b,.646,h,.891,v,'Sash','Sill',2,1,1,False)
            for a in [.32,L-.31]:
                pilaster(f,a,top+.44,e-.36,.526,.294,'Band')
            cornice(f,e-.212,.487,.483,'Sill')
            for j in range(n):
                if not scot and j%2==0:dormer(f,L*(j+.5)/n,e-.117,1.478,1.573,-.525,'Zinc','flat','Sash',0)
        # Timber and glass ground floors have returns at each end and differently lit display bays.
        names=retail[i]
        for j,name in enumerate(names):
            a=L*j/len(names);b=L*(j+1)/len(names)
            color=['Prussian','Charcoal','Sash dark','Pine','Claret','Cream'][(i+j)%6]
            t=f.offset(a,b);w=t.L;mid=w*.5
            ink='Iron dark' if color=='Cream' else 'Gilt' if 'WAVERLEY' in name else 'Milk'
            t.b(color,mid,.152,top-.561,w,.388,1.121,SHOP)
            t.b('Steel',mid,.357,top-.024,w,.111,.051,SHOP)
            t.txt(name,mid,top-.537,.359,.658,ink,'Roman' if i%2 else 'Sans',w-.617,.016)
            if 'WAVERLEY' in name:awning(t,.56,w-.537,top-.978,2.128,'Charcoal',None,'THE OLD WAVERLEY HOTEL')
            for u in [.137,w-.137]:
                t.b('Sill',u,.017,(top+z)*.5,.347,.603,top-z+.169,SHOP)
            t.b('Silver',mid,-.183,z-.471,w,.533,1.043,WALL)
            back=t.offset(.25,w-.25,-1.497)
            screen(back,z+.04,top-z-1.053,max(3,round(w/1.944)),1,mat=['Pane warm','Soft','Interior','Curtain glow'])
            slots=max(3,round(w/2.193))
            for k in range(slots):
                l=.273+(w-.545)*k/slots;r=.273+(w-.545)*(k+1)/slots;c=(l+r)*.5
                t.b('Steel',l,.011,(top+z-1.)*.5,.071,.112,top-z-.891,SHOP)
                if k==slots//2:
                    t.pane('Pane',l,r,z,top-1.,.04,GLASS)
                    for q in [-1,1]:t.b('Nickel',c+q*.141,.131,z+1.287,.031,.047,.911,SHOP)
                else:
                    t.pane('Shop glass',l,r,z,top-1.,.034,GLASS)
                    t.b('Base',c,-.341,z+.018,r-l,.924,.631,SHOP)
                    t.b('Wood',c,-.624,z+.541,r-l-.167,.659,.441,SHOP)
                    copygroup('Library/Windows/'+rng.choice(['Lambswool','Prints • rail','Lambswool','Single origins']),t.p(c,-.587,z+.762),t.a,(1.136,)*3)
                    if k%3==1:t.b('Shop light',c,-.531,top-1.411,r-l-.277,.144,.064,INT)
            for a in [.265,w-.265]:t.b('Coal',a,-.739,(top+z-1.)*.5,.095,1.648,top-z-.91,INT)
            for zz in [z+.09,top-1.077]:t.b('Steel',mid,.031,zz,w,.145,.123,SHOP)
    f.b('Band',L*.5,-.334,z-2.098,L,.818,4.325,WALL)
    rng.setstate(state)
    return True
def jenners(f,top,e,z):
    L=f.L;w=L/6.;m='Royal'
    f.pane(m,0,L,z-.071,e,0,WALL)
    for j in range(6):
        x=w*(j+.5)
        arch(f,x,z+3.874,2.122,.532,.177,'Royal',.854,17)
        archfill(f,x,z+3.874,2.119,.062,'Pane grey',.857,17)
        f.pane('Pane blue',x-2.119,x+2.119,z,z+3.876,.058,GLASS)
        for q in [-1,1]:
            pilaster(f,x+q*2.43,z,top-.221,.51,.42,'Royal')
            f.pane('Honey' if j in [1,2,4] else 'Interior',x+q*1.018-.858,x+q*1.018+.858,z+.27,z+3.,.073,INT)
        f.b('Iron',x,.101,z+3.126,4.173,.156,.291,SHOP)
        f.txt('J E N N E R S',x,z+3.127,.194,.222,'Gilt','Roman',3.349)
        for k in range(4):
            g=top+.771+k*(e-top-.873)/4;h=(e-top-.893)/4
            f.ring('Sill',x,g+h*.422,.069,w-.767,h*.721,.116,.36,TRIM)
            for p in [-.891,.891]:
                window(f,x+p,g+.47,1.443,h*.592,'Sash dark','Sill',2,1,1,False)
        pilaster(f,x-w*.5,top,e,.624,.433,'Band',True)
        if j in (0,2,4,5):
            ledge(f,e-.098,'Band',.773,.614,x-2.789,x+2.789)
            pediment(f,x,e+.332,5.312,2.693,m,.719)
            finial(f.p(x,.347,e+2.831),1.73,'Band')
            urn(f,x-2.297,e+.652,1.67)
            urn(f,x+2.297,e+.652,1.67)
            f.b('Royal',x,-.612,e+.833,3.76,1.924,1.836,WALL)
    for h in range(5):ledge(f,top+.57+(e-top-.621)*h/4,'Sill',.485,.334)
    f.txt('J E N N E R S',L*.5,e+.681,.979,1.396,'Gilt','Roman',18.)
    for j in range(5):
        u=L-.2-j*.218
        spindle('Royal',*f.p(u,-1.276),[(e-3.127,.306),(e+2.092,.298)],9,key=ORN)
    roundtower(*f.p(L-.059,-.631),top+.716,e+3.051,2.43,'Royal','Sill',3.712,12)
def postal(f,n,z,e,front):
    h=e-z;w=f.L/n
    for i in range(n):
        a=i*w;b=a+w;x=(a+b)*.5
        port=front and abs(i-n//2)<=1
        post=(i<3 or i>=n-3 or abs(i-n//2)<=1)
        g=f.offset(a,b,.33 if post else .079)
        g.pane('Royal',0,w,z-11.,e,.0,WALL)
        for j in range(11):
            g.b('Band' if j%3==0 else 'Sill',w*.5,.039,z+j*.538+.257,w+.005,.136,.489,TRIM)
        pilaster(g,.061,z,e-.287,.46 if post else .173,.414 if post else .244,'Sill')
        if port:
            g.b('Piano',w*.5,.122,z+2.286,w-.866,.231,4.499,SHOP)
            for d in [-.821,.821]:g.b('Gilt',w*.5+d,.247,z+2.121,.046,.127,4.112,SHOP)
            g.pane('Pane warm',.374,w-.374,z+.132,z+4.,.254,GLASS)
            ledge(g,z+.031,'Sill',.811,.163)
        else:
            g.b('Coal',w*.5,.148,z+2.755,1.773,.254,3.601,TRIM)
            gg=g.offset(0,w,.289)
            window(gg,w*.5,z+1.293,1.366,2.793,'Black','Band',2,0,1,False)
        archfill(g,w*.5,z+4.287,w*.244,.213,'Pane grey',.853,13)
        arch(g,w*.5,z+4.321,w*.244,.299,.35,'Dressed',.851,13)
        for k in range(3):
            j=[z+6.378,z+11.069,z+15.391][k]
            height=[3.296,2.936,2.787][k]
            window(g,w*.5,j,1.597,height,'Sash dark','Pallor',2,3 if not k else 1,1,False)
            if k==1 or k==0 and i%2:pediment(g,w*.5,j+height+.069,2.088,.516,'Sill',.324,i%2==1)
            if k==2:arch(g,w*.5,j+height,.857,.222,.179,'Band',.77,13)
        if post:
            g.b('Band',.126,.181,z+10.263,.681,.483,.241,TRIM)
            pilaster(g,.181,z+5.776,e-1.691,.479,.442,'Royal')
        for zz in [5.819,10.419,14.853]:
            ledge(g,z+zz,'Sill',.461,.269,-.081,w+.058)
        if i in [2,n-3]:
            pipework(g,w-.238,z+.51,e-.322,.226,.066)
    cornice(f,e-.344,.764,.988,'Dressed')
    for i in [1,n//2,n-2]:
        g=f.offset((i-1)*w,(i+2)*w,.29)
        g.b('Stuart',1.5*w,-1.577,e+1.562,g.L,3.014,3.209,WALL)
        for j in range(3):
            window(g,(j+.5)*w,e+.419,1.312,1.947,'Sash dark','Pallor',2,3,1,False)
            pilaster(g,j*w,e,e+3.133,.356,.369,'Band')
        cornice(g,e+3.131,.441,.536,'Sill')
        parapet=g.offset(.072,g.L-.117,.17)
        railing(parapet,e+3.215,.863,.019,'Band',.251,0)
        for u in (0,g.L):urn(g,u,e+3.322,1.788)
        if front and i==n//2:g.txt('W A V E R L E Y    G A T E',g.L*.5,z+5.678,.56,.322,'Gilt','Sans',g.L*.873)
def postoffice():
    group(T+'/06  Waverley Gate · former General Post Office')
    z=7.217;e=26.952
    # North portico and western return to North Bridge.
    p,q,r=(276.717,210.311),(217.262,205.309),(218.692,149.992)
    postal(Frame(p,q),15,z,e,True)
    postal(Frame(q,r),15,z,e,False)
    t=Frame(r,(278.345,153.008))
    facade(t,-10.431,e,'Stuart',[(u,1.322,2.436)for u in np.arange(-5.,24.041,4.)],15,1,'Sash','Sill',1,2,.061)
    for u in [-1.,6.85,12.39,21.72]:ledge(t,u,'Sill',.34,.271)
    cornice(t,e-.213,.527,.56)
    f=Frame((278.345,153.008),p)
    facade(f,0,e,'Silver',[(u,1.412,2.416)for u in [8.,12.117,16.273,20.392]],12,0)
    f=Frame(q,r)
    # Bridge-side pavement changes height by eight decimetres beside the post office.
    for i in range(14):
        a=f.L*i/14;b=f.L*(i+1)/14
        g=f.offset(a,b,.481)
        zz=lerp(7.014,7.726,i/14)
        g.b('Walk',g.L*.5,.297,zz-.112,g.L+.026,1.928,.281,TRIM)
    box('Leaded',247.145,178.681,e-.168,59.981,56.137,.361,.041,ROOF)
    pts=regular(247.,178.,30.1,4,pi*.25+.041)
    for a,b in cycle(pts):
        g=Frame(a,b)
        screen(g,26.91,5.78,19,3,'Leaded',['Pane pale','Skylight','Pane grey'])
    slab('Zinc',pts,32.626,32.867,ROOF)
    for j in range(7):
        box('Silver',239+j*2.611,175.,33.43,1.616,3.382,1.191,.036,ROOF)
def register():
    group(T+'/07  General Register House')
    z=7.415
    pts=[(175.434,250.638),(236.796,252.391),(235.451,300.312),(173.781,298.291)]
    for j,(a,b) in enumerate(cycle(pts)):
        g=Frame(a,b)
        if j!=0:
            facade(g,4.1,21.054,'Royal',[(z+.92,1.611,3.1),(z+7.891,1.514,3.632)],11,0)
            cornice(g,20.838,.584,.491)
            continue
        f=g;w=f.L/15
        for i in range(15):
            x=w*(i+.5);mid=i in (6,7,8);end=i in (0,1,13,14)
            t=f.offset(i*w,(i+1)*w,.796 if mid else .156 if end else -.393)
            t.b('Pale',w*.5,-.784,13.716,w+.015,1.57,13.856,WALL)
            for k in range(13):
                t.b('Sill',w*.5,.083,z+.211+.437*k,w,.229,.408,TRIM)
            if i==7:door(t,w*.5,z,1.987,4.37,'Dark leather','Dressed',True,'',.209)
            else:window(t.offset(0,w,.259),w*.5,z+1.079,1.804,3.193,'Iron dark','Band',3,1,1,False)
            arch(t,w*.5,z+4.279,1.118,.372,.243,'Pale',.924,13)
            window(t,w*.5,z+7.276,1.901,3.81,'Iron dark','Sill',3,3,1,False)
            ledge(t,z+5.993,'Pallor',.444,.334)
            if mid:
                for u in [0,w]:pilaster(t,u,z+6.081,z+12.57,.611,.67,'Pale',True)
            cornice(t,z+13.126,.641,.648,'Sill')
        pediment(f,f.L*.5,z+13.386,w*3.317,3.317,'Pallor',1.754)
        dial(f,f.L*.5,z+14.671,.69,1.064)
        for i in (1,14):
            u,v=f.p(i*w,-2.991)
            box('Dressed',u,v,21.894,4.974,5.16,3.72,f.a,ORN)
            for a in [f.a,f.a+pi*.5,f.a+pi,f.a+pi*1.5]:
                t=frame_at(u+2.622*sin(a),v-2.622*cos(a),a,4.977)
                dial(t,2.485,21.946,1.243,.047)
                ledge(t,23.491,'Pallor',.364,.291)
            dome((u,v),23.573,2.483,2.475,'Leaded',12)
        for k in range(7):
            h=6.759+k*.104
            f.b('Kerb',f.L*.5,3.211-k*.317,h,15.407-.241*k,1.44,.35,TRIM)
    slab('Roof',pts,20.462,20.961,ROOF)
    dome((205.417,273.741),20.747,11.139,8.826,'Leaded',24,finial_scale=.167)
    f=Frame(pts[0],pts[1])
    for a,b in [(0,22.91),(38.391,61.317)]:
        t=f.offset(a,b,5.567)
        t.b('Base',t.L*.5,-.148,6.999,t.L,.775,.891,WALL)
        railing(t,7.45,1.631,.056,'Iron',.147,0,1.741)
    for u in (21.461,39.641):
        for r in [0,pi*.5,pi,pi*1.5]:
            p=f.p(u,6.741,11.465)
            tube('Iron',p,add(p,(.486*cos(r),.486*sin(r),.17)),.036,6,key=IRON)
            ball('Porcelain globe',add(p,(.486*cos(r),.486*sin(r),.322)),.143,8,IRON)
        f.cyl('Iron',u,6.741,6.84,11.919,.093,9,IRON)
        ball('Porcelain globe',f.p(u,6.741,12.11),.197,10,IRON)
    f.b('Walk',f.L*.5,6.962,6.813,65.11,16.161,.385,TRIM)
def build():
    state=rng.getstate();rng.seed(1774)
    postoffice();register()
    rng.setstate(state)
