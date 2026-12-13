"""The former Royal Exchange seen from High Street and from within the quadrangle."""
from gateway import *
from council import parapet,urn
import land
from ground import paving,sidewalks

def passage(f,n,base,sp,back,inner=False):
    width=f.L/n
    r=width*.5-.497
    ratio=1.062 if not inner else .932
    e=sp+(r+.431)*ratio
    for j in range(n):
        t=f.offset(j*width,(j+1)*width)
        x=.5*width
        arch(t,x,sp,r,.42,.418,'Dressed',ratio,15,True,-back-.061)
        # Wedge-shaped spandrels and parallel rusticated bands over the impost
        for k in range(15):
            a=pi*k/15;b=pi*(k+1)/15
            u=x+x*cos(a);v=x+x*cos(b)
            t.panel('Royal',[(v,sp+(r+.151)*sin(b)*ratio),(u,sp+(r+.151)*sin(a)*ratio),(u,e+.158),(v,e+.158)],-back,.089,WALL)
        for s in [-1,1]:
            x0=x*(1+s)
            for i in range(5):
                h=(i+.659)*.338
                w=min(x,x-(max(.01,(r+.389)**2-(h/ratio)**2))**.5)
                if w>.04:t.b('Pallor',x0-.5*s*w,.18,sp+h,w-.011,.319,.306,TRIM)
        if j%2==1:
            t.cyl('Iron green',x,-back*.5,e-.831,e-.268,.034,8,IRON)
            t.b('Cast',x,-back*.5,e-.926,.312,.312,.472,IRON)
            t.b('Gas',x,-back*.5,e-.929,.328,.323,.385,IRON)
            for u in [-1,1]:
                for v in [-1,1]:t.cyl('Iron',x+u*.163,-back*.5+.157*v,e-1.17,e-.644,.02,6,IRON)
            t.b('Cast',x,-back*.5,e-.623,.506,.461,.078,IRON)
            t.b('Cast',x,-back*.5,e-1.198,.392,.36,.081,IRON)
    for j in range(n+1):
        x=width*j
        t0=base(x) if callable(base) else base
        height=sp-t0-.313
        f.b('Royal',x,-back*.5,(t0+sp)*.5-.306,.912,back+.42,sp-t0+.711,WALL)
        f.b('Whinstone',x,-back*.5,t0-.114,1.189,back+.935,.858,TRIM)
        for k in range(8):
            f.b('Dressed',x,-back*.5,t0+.314+(k+.5)*height/8.,.989,back+.792,height/8.-.028,TRIM)
        f.b('Band',x,-back*.5,sp-.178,1.186,back+.94,.133,TRIM)
        f.b('Sill',x,-back*.5,sp-.044,1.233,back+1.091,.145,TRIM)
    f.b('Royal',f.L*.5,-back*.5,e+.329,f.L+.614,back+.458,.625,WALL)
    ledge(f,e+.261,'Pallor',.512,.276)
    ledge(f,e+.529,'Dressed',.681,.243)
    parapet(f.offset(0,f.L,.246),.043,f.L-.042,e+.632)
    for j in range(n+1):
        x=j*width
        f.b('Pallor',x,.301,e+.991,.626,.574,1.075,TRIM)
        f.b('Band',x,.321,e+1.582,.748,.686,.148,TRIM)
        if j in (1,n-1):urn(f,x,e+1.614,.788)
    return e
def crest(f,x,z):
    # Low tympanum with shield and two stone supporters.
    f.b('Pale',x,.356,z+.608,6.114,.587,1.281,ORN)
    pediment(f,x,z+1.195,6.123,1.011,'Royal',.874)
    for q in (-1,1):
        for j in range(6):
            a=j*.418
            ball('Whinstone',f.p(x+.138*q+q*(.714+.682*cos(a)),1.003,z+1.158+.374*sin(a)),(.276,.182,.187),8,ORN)
        for j in range(4):
            f.line('Sill',x+.419*q,z+1.698,x+q*(1.861+j*.221),z+.536+j*.178,1.016,.128,.151,ORN)
    f.panel('Band',[(x-.386,z+1.964),(x+.437,z+1.964),(x+.291,z+1.032),(x,z+.711),(x-.312,z+1.012)],1.011,1.238,ORN)
    for q in (-1,1):f.line('Sill',x-.246*q,z+1.681,x+.206*q,z+1.123,1.241,.082,.086,ORN)
    f.txt('CITY   CHAMBERS',x,z+.205,.854,.251,'Brass','Roman',4.841)
def plinth(f):
    # Alexander and Bucephalus. A small silhouette study on a coursed sandstone base.
    x=f.L*.5;d=-14.571
    for i in range(4):f.b('Granite',x,d,26.198+i*.133,4.364-i*.239,3.422-i*.236,.172,TRIM)
    f.b('Whinstone',x,d,27.512,3.014,2.063,1.917,TRIM)
    f.b('Band',x,d,28.45,3.174,2.201,.264,TRIM)
    f.b('Sill',x,d,28.649,3.451,2.332,.164,TRIM)
    f.b('Patinated bronze',x,d,28.789,3.315,2.02,.149,ORN)
    f.b('Bronze',x,d+1.045,27.526,1.791,.086,.844,ORN)
    f.txt('A L E X A N D E R',x,27.568,d+1.094,.162,'Gilt','Roman',1.494)
    m='Patinated bronze'
    def q(a,b,h):return f.p(x+a,d+b,h+28.863)
    def form(p):
        for (a,b,c,r),(e,g,h,r1) in pairs(p):
            tube(m,q(a,b,c),q(e,g,h),r,11,r1,key=ORN,smooth=True)
            ball(m,q(e,g,h),r1,10,ORN)
    # The horse rears to one side of a standing handler.
    ball(m,q(.504,-.221,1.417),(.694,.408,.612),14,ORN)
    form([(.674,-.221,1.336,.427),(-.081,-.214,1.891,.417),(-.37,-.148,2.476,.288),(-.752,-.059,2.638,.191),(-1.032,-.042,2.261,.129)])
    form([(1.061,-.241,1.627,.144),(1.338,-.171,1.201,.117),(1.249,.054,.689,.153),(1.381,.148,.083,.092)])
    for s in (-1,1):
        form([(.754,-.201+.221*s,1.419,.239),(.456+.131*s,-.221+.221*s,.916,.157),(.825+.198*s,-.216+.225*s,.615,.081),(.685+.291*s,-.233+.214*s,.061,.079)])
        form([(-.165,-.198+s*.213,1.786,.176),(-.662,-.159+s*.28,1.628+.183*s,.079),(-.694,-.141+s*.29,1.226+.237*s,.073),(-.841,-.173+s*.263,1.273+.238*s,.096)])
        tube(m,q(-.623,-.076+.091*s,2.669),q(-.546,-.104+.115*s,2.928),.067,7,.009,key=ORN)
        pipe(m,[q(-1.046,-.032+s*.142,2.286),q(-.8,.281,2.126),q(-.485,.481,1.94)],.029,7,ORN)
        form([(-.271,.516,1.111,.138),(-.278+.31*s,.459,.543,.116),(-.273+.49*s,.551,.049,.084),(-.379+.49*s,.613,.068,.091)])
        form([(-.251+s*.207,.509,1.678,.117),(-.493+s*.277,.479,1.768,.085),(-.696+s*.174,.361,1.993+.118*s,.065)])
    form([(-.233,.491,1.063,.213),(-.201,.497,1.394,.186),(-.298,.518,1.635,.251),(-.288,.527,1.902,.097)])
    ball(m,q(-.31,.504,1.993),(.142,.149,.177),14,ORN)
    for j in range(8):
        form([(-.167,.518,1.68,.099),(.172,.614,1.369,.128),(.615+j*.068,.572,.761-.047*j,.061)])
def build():
    state=rng.getstate();rng.seed(1753)
    group('03  City Chambers and the closes/10  Royal Exchange · the High Street screen')
    h=Frame((19.38,-123.603),(63.8,-126.771))
    f=h.offset(10.,h.L-10.18)
    e=passage(f,7,lambda x:zside(*f.p(x)),29.521,2.196)
    crest(f,f.L*.5,e+.579)
    flag(f,f.L*.5,-.322,e+.593,6.019,.931)
    flag(f,3.55,-.263,e+.631,4.461,.89)
    flag(f,f.L-3.44,-.263,e+.631,4.469,.91)
    # Rear of the stone parapet and cap blocks over the archway.
    f.b('Coping',f.L*.5,-1.311,e+.632,f.L,2.466,.144,TRIM)
    for j in range(8):
        u=j*f.L/7
        f.b('Pallor',u,-2.177,e+1.103,.728,.576,.946,TRIM)
    parapet(f.offset(0,f.L,-2.184),.053,f.L-.053,e+.662)
    # Relay the ground to the existing sloping footway at all seven arch positions.
    p=Polygon([f.p(u,d)for u,d in [(-.345,.551),(f.L+.272,.551),(f.L+.272,-30.52),(-.345,-30.52)]])
    def z(x,y):
        d=(x-f.x)*f.v-(y-f.y)*f.u
        return lerp(zside(x,y)+.018,26.204,smoothstep(-d/7.891))
    paving(p,'Setts',z,.593,k='Forecourt setts',side=True)
    paving(p,'Base',lambda x,y:z(x,y)-.334,1.117,k='Subgrade',side=True)
    for j in range(1,7):
        u=j*f.L/7
        for i in range(7):
            a=f.p(u,-.502-i*.792);b=f.p(u,-1.294-i*.792)
            beam('Kerb B',xyz(a,z(*a)-.06),xyz(b,z(*b)-.06),.241,.139,TRIM)
    group('03  City Chambers and the closes/11  Inside the quadrangle')
    plinth(f)
    back=f.offset(0,f.L,-27.738)
    e=passage(back,7,26.181,29.248,1.767,True)
    # Articulated giant order around the five central bays.
    back.b('Royal',back.L*.5,-1.551,38.589,back.L,1.761,13.342,WALL)
    bf=back.offset(0,back.L,-.628)
    w=bf.L/7
    for i in range(7):
        for j,(zz,hh) in enumerate([(32.553,2.389),(36.971,2.592),(41.452,1.744)]):
            window(bf,(i+.5)*w,zz,1.481,hh,'Milk','Dressed',3,4 if j==0 and i==3 else 3 if j!=2 else 1,1,False)
    for i in [2,3,4,5]:
        u=w*i
        pilaster(bf,u,32.285,41.497,.812,.291,'Pallor')
        for j in range(6):bf.b('Dressed',u-.307+.122*j,.231,36.571,.066,.202,7.408,TRIM)
        for j in range(4):ball('Band',bf.p(u-.319+.205*j,.353,40.976),(.128,.189,.252),9,ORN)
    ledge(bf,41.292,'Pale',.473,.546)
    cornice(bf,44.512,.479,.613,'Pallor')
    pediment(bf,bf.L*.5,44.271,3.691*w,2.717,'Royal',.647)
    crest(bf,bf.L*.5,44.426)
    for j in [1.3,3.5,5.7]:urn(bf,w*j,44.823+(2.74 if j==3.5 else 0.),1.204)
    for side in (-1,1):
        g=Frame(f.p(0.),f.p(0.,-30.04)) if side<0 else Frame(f.p(f.L,-30.04),f.p(f.L))
        banded(g,26.093,31.526,'Silver',.417,1.688,.078)
        for x in np.linspace(g.L/18.,g.L-g.L/18.,9):
            q=g.offset(x-1.333,x+1.333,.094)
            if abs(x-15.)<1.1:door(q,1.333,26.195,1.646,3.138,'Charcoal','Dressed')
            else:window(q,1.333,26.944,1.388,2.648,'Milk','Royal',3,0,1,False)
            archfill(q,1.333,29.51,.744,.189,'Pane grey',.816,14)
            arch(q,1.333,29.517,.748,.266,.267,'Pallor',.82,15)
            for a in np.linspace(.08,pi-.08,8):q.line('Milk',1.333,29.511,1.333+.74*cos(a),29.517+.618*sin(a),.209,.028,.029,TIMBER)
            for h in [35.254,39.463]:ledge(q,h,'Pallor',.286,.15,.348,2.311)
        for a in [31.011,31.373,40.553,44.121]:ledge(g,a,'Band' if a==31.011 else 'Dressed',.416,.289)
        for u in [2.92,8.463,21.58,27.067]:
            chimney(*g.p(u,-5.298),49.03,g.a+pi*.5,2.699,1.018,5.515,6,'Stuart')
        for u in [5.766,12.281,17.748,23.61]:wall_lamp(g,u,29.918,.773,.448)
        for u in [5.514,8.943,12.147,18.01,21.179,24.461]:
            g.b('Wood B',u,1.211,26.523,1.041,1.041,.794,SHOP)
            g.b('Earth',u,1.211,26.946,1.013,1.017,.044,SHOP)
            for hh in [26.271,26.867]:g.b('Cast',u,1.211,hh,1.113,1.112,.061,SHOP)
            copygroup('Library/Arboretum/Holly',g.p(u,1.211,26.854),rng.random()*tau,(1.34,1.34,1.713))
    rng.setstate(state)
