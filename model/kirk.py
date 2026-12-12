"""Ridge church. Aisles, stepped buttresses, hood moulds, west door and the great east window."""
from crown import *
H='04  The Royal Mile'
def gothic(f,x,bottom,w,h,depth=.0,n=3,portal=False,rich=True):
    # Jambs, archivolts and tracery sit at successively greater depths.
    r=w/2; spring=bottom+h-r*1.528
    def ogive(cx,s,r,d,ratio=1.528,count=11):
        left=[f.p(cx-r*(1-t**1.825),d,s+r*ratio*t)for t in np.linspace(0.,1.,count)]
        right=[f.p(cx+r*(1-t**1.825),d,s+r*ratio*t)for t in np.linspace(1.,0.,count)]
        return left+right[1:]
    col='Cavity' if portal else 'Pane chapel'
    p=ogive(x,spring,r,depth+.043)
    face(col,([f.p(x-r,depth+.043,bottom)]+p+[f.p(x+r,depth+.043,bottom)])[::-1],key=GLASS)
    for i,(m,off,l) in enumerate([('Band',.026,.199),('Royal',.133,.097),('Sill',.242,.135),('Stuart',.349,.089)] if rich else [('Band',.03,.184),('Sill',.169,.104)]):
        d=depth+.174+.038*i
        p=ogive(x,spring,r+off,d)
        for a,b in pairs(p):beam(m,a,b,l*1.74,l,TRIM)
        for q in (-1,1):
            f.b(m,x+q*(r+off),d*.5,(bottom+spring)*.5,l,2*d,l+spring-bottom,TRIM)
            f.b('Sill',x+q*(r+off),d,spring,l*1.48,l*1.83,.169,TRIM)
    if portal:
        for q in (-1.,1.):
            a=x+r*q*.5
            f.b('Wood',a,depth+.087,bottom+1.965,r-.152,.113,3.958,SHOP)
            for j in range(9):
                u=a+(j-4)*(r-.172)/9
                f.b('Wood B' if j%4==2 else 'Wood',u,depth+.159,bottom+1.949,(r-.19)/9-.012,.066,3.772,SHOP)
            for z in (bottom+.477,bottom+2.156,bottom+3.427):
                f.b('Iron',a,depth+.209,z,r-.22,.065,.121,IRON)
                for u in [a-r*.33,a,a+r*.33]:ball('Brass',f.p(u,depth+.251,z),.032,6,IRON)
            f.b('Pallor',a,depth+.262,bottom+1.578,.447,.042,.664,ORN)
            f.txt('WELCOME',a,bottom+1.647,depth+.292,.081,'Coal','Sans',.384)
            f.txt('St Giles’',a,bottom+1.536,depth+.293,.091,'Coal','Italic',.358)
            arch(f,a,bottom+3.847,r*.5-.106,.163,depth+.324,'Band',.911,11)
            archfill(f,a,bottom+3.847,r*.5-.103,depth+.279,'Wood',.903)
        pilaster(f,x,bottom-.29,bottom+3.97,.244,depth+.299,'Band')
        return
    t=w/n
    for j in range(n+1):
        u=x-r+t*j
        f.b('Band',u,depth+.129,(spring+bottom)*.5,.123,.206,spring-bottom+.154,TRIM)
        if j<n:
            cx=u+t*.5
            shape=ogive(cx,spring,t*.5,depth+.136,1.728,6)
            for a,b in pairs(shape):beam('Sill',a,b,.137,.099,TRIM)
            if rich:
                m=rng.choice(['Pane chapel','Pane blue','Pane chapel','Pane chapel','Pane smoked'])
                f.pane(m,u+.095,u+t-.095,bottom+.046,spring,depth+.054,GLASS)
                f.b('Iron dark',cx,depth+.103,(spring+bottom)*.5,.031,.038,spring-bottom,IRON)
                for z in np.arange(bottom+.504,spring-.05,.593):
                    f.b('Iron dark',cx,depth+.104,z,t,.042,.036,IRON)
    if rich:
        for j in range(n//2):
            cx=x-r+t*(j*2+1)
            shape=ogive(cx,spring+.297,t,depth+.224,1.326,7)
            for a,b in pairs(shape):beam('Band',a,b,.143,.097,TRIM)
        z0=spring+r*.807
        for cx,zc,rad in [(x,z0,.259),(x-r*.347,spring+r*.579,.173),(x+r*.347,spring+r*.579,.173)]:
            ps=[f.p(cx+r*rad*a,depth+.224,zc+r*rad*b)for a,b in circle(18)]
            for a,b in cycle(ps):beam('Sill',a,b,.134,.096,TRIM)
            if rad>.21:
                for a,b in circle(6):beam('Band',f.p(cx,depth+.206,zc),f.p(cx+r*rad*a,depth+.206,zc+r*rad*b),.115,.054,TRIM)
    f.b('Sill',x,depth*.5+.116,bottom-.094,w+.827,depth+.549,.216,TRIM)
def buttress(f,x,top,z=23.41,w=1.01,hi=4.176):
    h=top-z
    for a,b,m,depth in [(0.,.391,'Stuart',1.701),(.391,.689,'Royal',1.373),(.689,.878,'North',1.062),(.878,1.,'Royal',.916)]:
        f.b(m,x,depth*.5-.19,z+h*(a+b)*.5,w,depth,h*(b-a)+.091,TRIM)
        f.b('Sill',x,depth*.5-.185,z+h*b,w+.16,depth+.139,.182,TRIM)
        for q in (-1,1):
            f.b('Band',x+(w*.5-.041)*q,depth-.166,z+h*(a+b)*.5,.126,.146,h*(b-a)-.134,TRIM)
        if b<1.:
            beam('Pallor',f.p(x,depth-.168,z+h*b+.081),f.p(x,depth-.571,z+h*b+.547),w+.157,.167,TRIM)
    pinnacle(*f.p(x,.253),top-.072,hi,w*.481,'Whinstone',False)
    if hi>5.4:
        for q in (-1,1):pinnacle(*f.p(x+.53*q,.558),top-.271,2.446,.187,'Band',False)
def corn(f,h):
    ledge(f,h,'Band',.327,.437)
    ledge(f,h-.421,'Sill',.249,.161)
    for u in np.arange(.15,f.L,.826):
        f.b('Band',u,.029,h+.221,.277,.379,.416,ORN)
        f.b('Pallor',u,.036,h+.419,.322,.433,.078,ORN)
def lead(f,h,d,rise):
    pitch(f,h,d,rise,'Leaded','North')
    for u in np.arange(.27,f.L,.867):
        for a in (.017,-d-.017):beam('Zinc',f.p(u,a,h+.111),f.p(u,-d*.5,h+rise+.052),.046,.064,ROOF)
def chapel(f,top,n,w,great=False):
    f.pane('Stuart',0,f.L,19.541,top,.0,WALL)
    for j in range(n):
        x=(j+.5)*f.L/n
        gothic(f,x,30.45 if not great else 31.94,min(w,f.L/n-.953),top-30.976 if not great else top-31.113,.018,n=3 if not great else 5,rich=great or n<=4)
    for j in range(n+1):buttress(f,j*f.L/n,top,hi=4.369 if not great else 5.198)
    corn(f,top)
    for h in [27.821,29.937]:ledge(f,h,'Sill',.294,.247)
def east_west(f,west):
    # Larger central bay and two different-height aisle ends with flanking stone pinnacles.
    c=f.L/2
    f.pane('Stuart',0,f.L,19.364,39.768,0,WALL)
    for q in (-1,1):
        xa,xb=sorted((c+5.62*q,c+12.77*q))
        t=f.offset(xa,xb)
        t.pane('North',0,t.L,21.143,40.033,.153,WALL)
        gothic(t,t.L*.5,30.436,3.828,8.176,.191,3)
        ledge(t,29.923,'Band',.389,.322)
        for u in [.138,t.L-.138]:buttress(t,u,40.112,24.074,.969,4.652)
        corn(t,40.086)
    t=f.offset(c-5.366,c+5.366,.662)
    t.b('Stuart',t.L*.5,-1.28,33.222,t.L,2.656,24.192,WALL)
    gable(t,t.L*.5,45.319,t.L+.356,2.24,'Stuart',.546,'peak',.117,'Sill',False,True)
    for j in [0,1]:
        u=.385 if j==0 else t.L-.385
        buttress(t,u,45.278,24.188,1.263,4.936)
        t.b('Sill',u,.196,39.945,1.572,1.39,.294,TRIM)
        t.b('Sill',u,.117,45.411,1.723,1.372,.231,TRIM)
    gothic(t,t.L*.5,33.281 if west else 30.227,6.434,11.57 if west else 14.628,.143,6)
    if west:
        gothic(t,t.L*.5,27.696,4.112,6.201,.471,2,True)
        for q in (-1.,1.):
            for off in [2.857,3.566]:
                u=t.L*.5+q*off
                pilaster(t,u,27.78,32.814,.391,.532,'Royal')
                pinnacle(*t.p(u,.604),32.83,1.935,.25,'Band',False)
        for j in range(4):
            t.b('Kerb B',t.L*.5,.523+j*.367,27.558-j*.144,6.958,.544,.298,TRIM)
    else:
        for u in (3.393,7.339):
            t.b('Smoke',u,.46,28.304,2.472,.811,2.817,WALL)
            t.b('Royal',u,.492,29.618,2.753,.986,.199,TRIM)
        ledge(t,29.893,'Sill',.644,.406)
    for h in (26.933,27.58,29.818):ledge(f,h,'Band',.463,.372)
def build(xy):
    group(H+'/02  St Giles · great east window')
    # The tower crosses a nave barely eleven metres wide, with lower aisles to either side.
    f=Frame((19.198,-173.162),(21.671,-148.031))
    east_west(f,False)
    f=Frame((-41.921,-138.83),(-44.68,-166.352))
    east_west(f,True)
    group(H+'/03  St Giles · nave and transepts')
    p=footprint(42407060,.294)
    triangulated('Leaded',p,39.264,ROOF)
    for a,b in cycle(polyps(p)):
        f=Frame(a,b)
        x,y=f.p(f.L*.5)
        if x>17. and y>-174. or x< -40.:continue
        if f.L<2.85:
            f.pane('North',0,f.L,19.367,39.349,0,WALL)
            continue
        if y<-163.91:
            chapel(f,39.33,max(1,round(f.L/5.89)),3.631)
        else:
            f.pane('North',0,f.L,19.347,39.353,0,WALL)
            ledge(f,39.329,'Band',.315,.264)
    for a,b in [((21.636,-148.048),(7.63,-146.701)),((7.66,-142.241),(-6.075,-140.796)),((-6.08,-140.724),(-29.681,-138.431)),((-29.872,-138.139),(-42.062,-137.946))]:
        t=Frame(a,b)
        if a[0]==7.66:
            t=t.offset(0,t.L,.38)
            t.b('North',t.L*.5,-2.039,35.731,t.L,4.072,20.154,WALL)
            gable(t,t.L*.5,45.685,t.L,2.103,'North',.593,'peak',.071,'Band',False,True)
            gothic(t,t.L*.5,32.41,6.534,12.191,.131,6)
            gothic(t,t.L*.5,26.431,3.376,5.682,.341,2,True)
            for u in [.675,t.L-.675]:
                buttress(t,u,45.668,22.615,1.349,6.532)
                pipework(t,u+.716,26.46,39.98)
            for u in (2.155,t.L-2.155):pinnacle(*t.p(u,.644),31.953,5.225,.394,'Band',False)
            ledge(t,32.112,'Band',.645,.351)
        else:
            n=max(2,round(t.L/5.647))
            t=t.offset(0,t.L,.741 if a[0]<0 else .642)
            chapel(t,39.937,n,3.473)
            lead(t,39.979,10.101,1.316)
            for j in range(n):pipework(t,(j+.866)*t.L/n,27.34,39.991,.169,.065)
    # Shallow lead roofs and clerestory. Narrow windows here sit above the lower roofline.
    for xa,xb in [(-31.199,-5.186),(5.23,31.795)]:
        f=Frame(xy(xb,5.178),xy(xa,5.178))
        lead(f,45.928,10.361,1.301)
        for t in [f,Frame(xy(xa,-5.18),xy(xb,-5.18))]:
            t.b('Royal',t.L*.5,-.561,42.111,t.L,1.164,7.83,WALL)
            for j in range(5):
                u=(j+.5)*t.L/5.
                lancet(t,u,41.663,1.223,3.269,.122,'Band','Pane chapel',False)
            corn(t,45.926)
    for y0,y1 in [(-24.04,-5.26),(5.19,16.159)]:
        f=Frame(xy(5.28,y0),xy(5.28,y1))
        lead(f,45.91,10.571,1.387)
        for dd in (f,Frame(xy(-5.26,y1),xy(-5.26,y0))):
            dd.b('Royal',dd.L*.5,-.626,42.423,dd.L,1.237,7.348,WALL)
            for u in np.arange(2.147,dd.L,4.019):lancet(dd,u,41.665,1.169,3.276,.137,'Sill','Pane chapel',False)
            corn(dd,45.993)
    t=Frame(xy(-5.322,-24.026),xy(5.302,-24.026))
    t.pane('Royal',0,t.L,24.567,46.145,.036,WALL)
    gothic(t,t.L*.5,31.887,5.72,12.517,.194,5)
    gable(t,t.L*.5,46.085,t.L,1.853,'Royal',.413,'peak')
    world.status()
