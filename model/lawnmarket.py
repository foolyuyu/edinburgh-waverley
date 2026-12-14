"""The top of the closes and the north shop walk of the Lawnmarket.

South face of the old burgh tenements, seen uphill at the top of Bank Street.
Both the east and the west pends have continuous paths into Makars' Court.
"""
from bowmasonry import *
from westbow import stone_bay,floret,scrollgable
from gateway import flag
from libraries import glazed,stonepanel
from market import screen
from furnishings import basket
from council import parapet
from wynds import iron_grip
from terrace import terrace_table
import accretion
H='22  The Lawnmarket'
sites={288781237,286632970,286632967,286632984,42967870,286632972,288781235,288781240,288781236,
       43365580,43365584,43367241,288352161,288512445,288662402,43367242,43367244,
       43367247,43367248,43367249,43367257,288512455,295108222,1242050872}
def toe(x):
    return sample([(-245.,-142.224),(-234.,-139.94),(-229.,-138.81),(-218.,-136.136),
                   (-209.,-134.434),(-199.,-132.637),(-187.,-130.307),(-172.62,-128.702),
                   (-163.,-128.115),(-154.,-127.994),(-145.,-128.262),(-137.,-128.46)],x)
def footlevel(x,y):
    return zside(x,toe(x))
def riser(x):
    return sample([(-244.,0.),(-232.,.042),(-222.,.433),(-209.,.641),(-196.,.749),(-183.,.793),
              (-172.6,.713),(-164.,.603),(-154.,.426),(-149.,.365),(-142.,.209),(-136.,.098),(-131.,.0)],x)
def walked(x,y):
    return footlevel(x,y)+smoothstep((y-toe(x)+.143)/1.509)*riser(x)
def sill(x,y):return footlevel(x,y)+riser(x)+.036
def steps():
    group(H+'/02  Four steps to the shop walk')
    # The nosing line bows out, gradually losing risers as it nears Bank Street.
    pts=list(np.arange(-241.56,-131.51,.604))+[-131.51]
    for j,(x0,x1) in enumerate(pairs(pts)):
        front0=toe(x0);front1=toe(x1)
        n=4
        for k in range(n):
            def side(x,y):
                t=footlevel(x,y)+riser(x)*(k+1)/n
                s=y+.364*k
                return [(x,s-.036,t-.278),(x,s-.036,t-.026),(x,s-.01,t),(x,s+.362,t-.001),(x,s+.362,t-.267)]
            a=side(x0+.0014,front0);b=side(x1-.0014,front1)
            m=rng.choices(['Flag B','Granite','Kerb','Kerb B','Flag D'],[1,5,2,1,1])[0]
            ribbon(m,a,b,True,key='Step blocks')
            face(m,a[::-1],key='Step blocks')
            face(m,b,key='Step blocks')
            beam('Coping',a[2],b[2],.023,.012,'Step blocks')
    # Small changes in the north edge keep this walk clear of the passage floors.
    front=[(x,toe(x)+1.389)for x in pts]
    back=[(-131.51,-121.112),(-145.617,-120.024),(-161.821,-120.329),(-169.701,-121.873),
          (-179.827,-121.466),(-196.3,-124.04),(-215.6,-127.802),(-229.,-132.081),(-241.56,-134.19)]
    q=Polygon(front+back)
    def shopheight(x,y):
        base=footlevel(x,y)+riser(x)-.006
        if -186.<x< -140.:return lerp(base,courtz(x,y)-.035,smoothstep((y+126.87)/3.716))
        return base
    paving(q,'Grout',lambda x,y:shopheight(x,y)-.032,.773,k='Under flags',side=True)
    for j in range(126):
        l=-241.56+j*.88
        for k in range(9):
            x=l+.418*(k%2);y=toe(x)
            u0=x+.004;u1=x+.876
            def pt(u,t):return (u,toe(u)+t)
            p=Polygon([pt(u,t)for u,t in [(u0,k*.622+1.435),(u1,k*.622+1.435),
                                          (u1,k*.622+2.049),(u0,k*.622+2.049)]])
            if not q.intersects(p):continue
            g=p.intersection(q)
            m=rng.choices(['Flag','Flag B','Flag C','Paving repair'],[9,4,2,1])[0]
            for v in segments(g):
                if v.area<.006:continue
                w=polyps(orient(v));top=[xyz(a,shopheight(*a))for a in w]
                face(m,top,key='York stone')
                ribbon(m,[add(a,(0,0,-.057))for a in top],top,True,key='York stone')
def pend(f,width,z,height,name='',texture='Close',lights=2,beamwork=False):
    """The axis points towards the courtyard. Two masonry walls are splayed at the outer portal."""
    w=width*.5;t=height;L=f.L
    for si in [-1,1]:
        a=f.offset(.0,L,w*si)
        if si>0:a=Frame(a.p(L),a.p(0))
        a.b(texture,L*.5,-.141,t-3.276,L,.275,6.564,WALL)
        a.b('Damp',L*.5,-.046,z-.361,L,.19,1.436,TRIM)
        a.b('Sill',L*.5,-.028,z+.36,L,.143,.154,TRIM)
        a.b('Coping',L*.5,.018,t-.108,L,.145,.171,TRIM)
        for i in range(6):
            u=(i+1)*L/7
            v=t-.24;h=z+.17
            a.b('Weather',u,.008,(h+v)*.5,.128,.106,v-h,TRIM)
        if si==1:
            pipework(a,1.355,z-.789,t-.117,.072,.035,'Pipe',.11)
            a.b('Charcoal',1.211,.088,z+1.477,.137,.098,.218,IRON)
    f.b('Soffit',L*.5,0.,t+.149,L,width+.67,.312,WALL)
    if beamwork:
        for k in range(32):
            f.b('Wood',L*(k+.5)/32,0.,t-.029,L/32-.016,width,.091,TRIM)
    else:f.b('Pumice',L*.5,0.,t+.012,L,width,.068,WALL)
    for k in range(lights):
        u=(k+.5)*L/lights
        f.b('Cast',u,.0,t-.101,.351,.351,.086,IRON)
        f.b('Mantle light',u,0.,t-.164,.234,.233,.061,IRON)
        light('Pend light',f.p(u,0.,t-.239),(1.,.649,.337),48.3,.254)
    if name:
        g=Frame(f.p(0,-w),f.p(0,w))
        g.b('Plinth',w,0,t+.161,width+.267,.251,.486,TRIM)
        g.b('Band',w,.086,t+.178,width,.19,.355,TRIM)
        g.txt(name,w,t+.176,.186,.174,'Bone white','Roman',width-.148,.004)
def doorend(f,z,top,m,n=1):
    f.pane(m,0,f.L,z-4.,top,0.,WALL)
    for j in range(n):
        x=(j+.5)*f.L/n
        if j==0:door(f,x,z,min(1.323,f.L*.616/n),min(top-z-.407,2.841),'Door','Band',True)
        else:window(f,x,z+.613,1.189,2.109,'Sash B','Sill',2,0,1,False)
def traders(f,tenants,h,surface=sill,detail=2):
    left=0.
    for j,(name,m,usage) in enumerate(tenants):
        right=(j+1)*f.L/len(tenants);g=f.offset(left,right)
        z=surface(*g.p(g.L*.5))+.026
        threshold(g,z,surface)
        top=h+.017
        sign='WHISKY' if usage=='bar' and j==0 else False
        ink='Charcoal' if m in ['Bone white','Cream','Sash B']else 'Cream' if m in ('Claret','Sash black','Oxide green')else 'Gilt'
        shopfront(g,z,top,name,m,ink,usage,0 if j==0 else 1,True,False,sign,detail,'Roman')
        left=right
def rowlights(f,h,e,n,k,m='Stuart',style=0,panes=2,w=1.263,trim='Sash B',stone='Sill',pair=False):
    pitch0=(e-h)/k
    rows=[(h+(j+.226)*pitch0,w,min(2.209,pitch0*(.558 if j==k-1 else .612)))for j in range(k)]
    facade(f,h,e,m,rows,n,2,trim,stone,style,panes,.137,pair)
    ledge(f,h-.022,stone,.211,.23)
    cornice(f,e-.101,.286,.314,'Coping',False)
    gutter(f,e+.073)
def smoke(f,e,z0,pipes=True):
    if pipes:
        branch(f,.203,z0,e+.013,False)
        pipework(f,f.L-.128,z0-.296,e+.007,.177,.047,'Cast',.234)
    for j in [0,1]:
        x=lerp(.328,f.L-.337,j)
        chimney(*f.p(x,-3.737),e+3.011,f.a+pi*.5,1.981,.824,3.753,5,'Whinstone')
def long_row():
    # Tight 18th-century sash grid at the head of James' Court.
    elev=[
        (43365580,0,37.382,53.191,56.937,'Whinstone',5,[('E N S I G N    E W A R T','Sash black','bar'),('CURIO  SHOP','Forest','books')]),
        (43365584,3,37.217,52.727,56.241,'Stuart',4,[('ROYAL  CASHMERE','Claret','cloth')]),
        (43367241,3,37.216,52.083,54.683,'Silver',3,[('HOUSE OF SCOTLAND','Cream','cloth')]),
        (288352161,7,36.839,52.682,55.193,'Royal',3,[('THISTLE  DO  NICELY','Forest','gallery')]),
        (288512445,4,36.786,52.303,54.394,'Whinstone',2,[('M A R C H B R A E','Sash black','cloth')]),
        (288662402,0,36.514,52.381,54.838,'Ashlar',3,[('PRINGLE  OF SCOTLAND','Indigo','cloth')]),
        (43367242,1,36.388,52.347,55.361,'Stuart',4,[('HARRIS TWEED','Sash black','cloth'),('TASTE OF SCOTLAND','Forest','gallery')])]
    for j,(i,k,h,e,pk,m,n,tenants) in enumerate(elev):
        group(H+f'/03  James’ Court and Milne’s Court/{j+1:02d}  '+tenants[0][0].title())
        fs=backing(i,[k],32.881,e,pk,m,True,[],[3] if j==6 else [])
        f=fs[k]
        rowlights(f,h,e,n,5,m,(j%3)-1,3,1.087+(j%4)*.06,'Sash' if j%2 else 'Sash B','Band')
        if j in [0,3,6]:
            g=f.offset(1.716)
            u=f.offset(0.,1.722)
            z=sill(*u.p(.8))+.024
            # A short recess at the boundary between the separate shop tenancies.
            cutround(u,.852,.694,z-1.,z+2.009,h,m,-.758,.582)
            arch(u,.852,z+2.011,.692,.172,.143,'Band',.842,13,False,-.148)
            u.b('Shadows',.86,-1.981,h-2.624,1.91,.288,6.356,INT)
            u.b('Close',.86,-.862,z+2.76,1.932,1.91,.401,TRIM)
            for s in (-1.,1.):u.b('Close',.86+s*.726,-1.269,z+.646,.168,1.369,4.164,TRIM)
            u.b('Granite',.86,-.99,z-.167,1.481,2.342,.379,TRIM)
            if j==0:u.txt('MILNE’S  COURT',.867,z+2.959,.131,.14,'Cream','Roman',1.482)
        else:g=f
        traders(g,tenants,h)
        for k in range(n):
            if (j+k)%3!=2 and j!=4:
                dormer(f,(k+.5)*f.L/n,e-.202,1.422,1.544,-1.112,'Zinc','flat','Sash B',1)
        if j==6:
            worn_stones(f,h,e,.371,1,'Royal')
            gable(f,7.771,e-.031,4.417,3.737,'Whinstone',.439,'step',.179,'Sill',True,True)
        if j in (1,2,5):
            ledge(f,h+3.101,'Coping',.148,.094)
        smoke(f,e,sill(*f.p(.131))-.081,j%3!=2)
def gladstone():
    group(H+'/04  Gladstone’s Land/01  The gabled upper rooms')
    f=backing(43367244,[0],31.806,48.278,51.542,'Whinstone',False,[1,11],[10])[0]
    L=f.L;z=32.494;h=36.736;e=48.276
    pts=[(1.406,37.728,1.027,1.595),(4.343,37.728,1.033,1.595),
         (1.439,40.506,.977,1.806),(4.362,40.504,.965,1.814)]
    for k in range(4):pts.append((.979+k*1.376,44.135,1.014,1.769))
    pierce(f,pts,h,e,'Stuart',2,'Sash B','Band',2,1,.127)
    for j in range(2):
        q=f.offset(j*L/2,(j+1)*L/2);u=q.L*.5
        gable(q,u,e-.101,q.L,3.338,'Ashlar',.683,'peak',.103,'Band',False,True)
        window(q.offset(0,q.L,.196),u,e+.151,.839,1.304,'Sash B','Band',2,0,2,False)
        gable(q,u,46.192,q.L,1.941,'Stuart',.77,'peak',.105,'Coping')
        dormer(q,u,46.372,1.449,1.373,.081,'Whinstone','peak','Sash',2)
        pitch(q,e+.07,10.577,2.761,'Blue slate','Stuart',False,eave=.046)
        for k in [-1.,1.]:pipework(q,u+k*(u-.103),h+.171,e-.06,.264,.053,'Cast',.264)
    for j in (0,1):
        x=lerp(.073,L-.023,j)
        chimney(*f.p(x,-2.709),50.526,f.a+pi*.5,2.467,.967,4.613,5,'Stuart')
        f.b('Whinstone',x,.066,48.389,.588,.609,6.177,TRIM)
    f.b('Coping',L*.5,.456,h-.107,L,.586,.291,TRIM)
    group(H+'/04  Gladstone’s Land/02  Arcade')
    for j in range(2):
        q=f.offset(j*L/2,(j+1)*L/2,.423);u=q.L*.5;r=u-.258
        cutround(q,u,r,z-1.323,35.036,h,'Ashlar',-.551,1.453)
        arch(q,u,35.031,r,.283,.231,'Sill',1.456/r,17,False,-.141)
        arch(q,u,35.029,r+.279,.077,.193,'Coping',1.119,19,False,-.094,False)
    for x in [0.,L*.5,L]:
        p=f.p(x,.21)
        spindle('Pallor',*p,[(z-.372,.351),(z+.178,.374),(z+.228,.304),(z+.406,.253),(34.637,.209),
             (34.833,.288),(34.901,.318),(34.944,.294),(35.036,.387)],12,key=TRIM)
    f.b('Soffit',L*.5,-1.16,h-.062,L,3.177,.189,TRIM)
    for j in range(9):
        f.b('Wood',L*(j+.5)/9,-1.165,h-.156,.134,3.182,.22,TRIM)
    for x in [.034,L-.037]:
        f.b('Stuart',x,-1.279,34.262,.177,3.143,4.611,WALL)
    g=f.offset(0,L,-2.41)
    shopfront(g,z,h-.124,'G L A D S T O N E ’ S    L A N D','Wood','Gilt','cafe',0,True,False,False,2)
    f.b('Flag B',L*.5,-1.037,z-.11,L,2.784,.191,TRIM)
    a_board(f,2.441,sill(*f.p(2.441,1.147)),1.147,'OPEN','CAFÉ','Charcoal')
    f.b('Cast',4.793,1.029,32.886,1.073,.682,.541,IRON)
    ball('Cast',f.p(5.235,1.025,32.845),(.285,.283,.226),10,IRON)
    # Gilded bird suspended between the two chimney stacks.
    for j in range(3):
        f.b('Iron dark',L*.5,.529,h+.738+j*.266,.073,1.357,.092,IRON)
        f.b('Cast',L*.5,1.078,h+.654+j*.276,.047,.092,.415,IRON)
    f.b('Pine',L*.5,1.163,h+.054,1.252,.082,.318,IRON)
    f.txt('Gladstone’s Land',L*.5,h+.069,1.216,.137,'Gilt','Italic',1.168)
    ball('Gilt',f.p(L*.5,1.188,h+.458),(.165,.148,.289),9,ORN)
    for si in [-1,1]:
        x=L*.5;f.panel('Gilt',[(x,h+.368),(x+si*.627,h+.842),(x+si*.497,h+.511),
                                (x+si*.194,h+.315)],1.143,1.217,ORN)

def lady():
    group(H+'/05  Lady Stair’s Close/01  The double entrance')
    i=43367247;fs=measured(i);f=fs[1];L=f.L;m='Stuart';h=35.983
    # The adjacent flight at the former lodging is outside the vaulted close.
    g=f.offset(0.,L-1.423);z=sill(*g.p(g.L*.5))
    traders(g,[('Olde  Edinburgh','Bow ink','cloth')],36.043)
    pts=[(x,z,w,t) for z in (37.221,40.77) for x,w,t in [(1.223,1.187,1.813),(4.203,.987,1.917),(6.137,.866,1.764)]]
    pts+=[(1.304,43.739,1.052,1.511),(3.412,43.739,1.,1.511),(5.341,43.739,.862,1.522)]
    pierce(f,pts,h,46.08,m,2,'Sash B','Sill',2,1,.087)
    for a in (36.09,42.786,45.936):ledge(f,a,'Band',.213,.234)
    f.pane(m,0.,L,45.991,46.11,0,WALL)
    gable(f,2.791,46.061,5.897,2.839,'Whinstone',.681,'step',.174,'Coping',False,True)
    dormer(f,5.967,44.259,1.246,1.643,.481,'Band','peak','Sash B',2,3.441)
    pitch(f,46.138,10.834,2.48,'Blue slate','Ashlar')
    for u in (0,L):
        chimney(*f.p(u,-2.941),48.61,f.a+pi*.5,2.081,.911,5.753,4,'Smoke')
    # Uncut upper lot, then the lower court return on each side of the passage.
    for k,q in enumerate(fs):
        if k==1:continue
        if k==2:q.pane('Close',0.,q.L,35.886,46.121,0.,WALL)
        elif k==3:
            q.pane('Whinstone',0.,q.L,34.197,46.128,0,WALL)
            arch(q,q.L*.5,33.776,.71,.114,.136,'Band',.74,13,False,-.256)
        elif k==4:
            q.pane('Stuart',0,q.L,27.511,46.189,0,WALL)
            door(q,2.51,courtz(*q.p(2.51)),1.201,2.34,'Wood','Band',True)
            for b in (34.421,37.669,40.942,43.737):window(q,.899,b,.985,1.683,'Sash','Coping',2,1,1,False)
            pipework(q,1.754,30.217,45.834)
        elif k==5:
            facade(q,22.214,46.12,'Ashlar',[(32.01+3.008*j,1.03,1.782)for j in range(5)],3,1)
            branch(q,.167,30.364,46.077)
        else:q.pane('Whinstone',0.,q.L,21.91,46.12,0,WALL)
    triangulated('Blue slate',plot(i),46.047,key=ROOF)
    f.b('Stuart',L-.71,-.079,35.447,1.433,.608,1.191,WALL)
    f.b('Iron',L-1.501,.151,36.795,1.746,.22,.842,TRIM)
    for j,body in enumerate(['IN  A  HOUSE','ON  THE  EAST  SIDE  OF  THIS  CLOSE','ROBERT  BURNS','LIVED  DURING  HIS  FIRST  VISIT','TO  EDINBURGH,  1786']):
        f.txt(body,L-1.5,37.067-.144*j,.269,.163 if j==2 else .092,'Gilt','Roman',1.64,.003)
    f.ring('Brass',L-1.505,36.788,.276,1.658,.758,.024,.034,TRIM)
    group(H+'/05  Lady Stair’s Close/02  The pend')
    a=Frame((-173.292,-123.933),(-173.707,-114.781))
    pend(a,1.387,31.807,34.818,'LADY  STAIR’S  CLOSE','Close',2)
    # Cover the acute join between the original facade and the projecting lamp moulding.
    for j in [-1,1]:
        a.b('Band',.031,j*.727,33.37,.238,.113,2.98,TRIM)
    group(H+'/05  Lady Stair’s Close/03  The outer stair')
    g=Frame((-171.987,-125.516),(-172.081,-123.083))
    a=32.019;t=34.31;w=1.057
    for j in range(12):
        u=(j+.5)/12*g.L;top=lerp(a,t,(j+1)/12.)
        g.b('Flag B',u,.0,(top+31.)*.5,g.L/12+.012,w,top-31.,TRIM)
        g.b('Sill',u-g.L/24.,0,top-.028,.033,w+.012,.061,TRIM)
    for si in [-1,1]:
        railing(g,(a+.192,t+.037),.866,si*.511,'Iron',.192)
        g.b('Coping',g.L+.211,si*.589,t-.951,1.583,.217,2.113,TRIM)
    g.b('Wood',g.L+.524,.015,t+.915,.131,1.11,1.964,SHOP)
    g.b('Sill',g.L+.28,.0,t-.156,.786,w,.338,TRIM)
    g.b('Coping',g.L+.277,0,36.217,.937,w+.48,.263,TRIM)
    for j in [-1,1]:g.b('Coping',g.L+.372,j*.62,35.345,.853,.161,2.353,TRIM)
    g.b('Band',g.L+.242,.0,36.466,1.462,.093,.097,TRIM)

def drake(f,x,z,sign,scale=1.,aged=False):
    """One of the little winged castings supporting the outer corners of the pend."""
    tone='Oxidised green' if aged else 'Dragon blue'
    edge='Dragon edge' if not aged else 'Copper'
    dark='Dragon shadow'
    def p(a,h,d=.253):
        return f.p(x+scale*sign*a,d,z-scale*h)
    def sweep(seq,widths,m,bins=10,d=.257):
        # Smooth taper at the tail and the curled neck using a parametric cubic.
        ps=np.array(seq)
        q=np.r_[.0,np.cumsum(np.linalg.norm(np.diff(ps,axis=0),axis=-1))]
        a=CubicSpline(q,ps,bc_type='natural')
        r=PchipInterpolator(q,widths)
        u=np.linspace(0.,q[-1],len(q)*3)
        ring=None
        for t in u:
            c,h=a(t)
            ra=r(t)
            da,dh=unit(a(t,1))
            row=[p(c+v*ra*dh,h-v*ra*da,d+.92*w*ra*scale)for v,w in circle(bins)]
            if ring is not None:ribbon(m,ring,row,True,True,ORN)
            ring=row
    f.b(dark,x,.126,z-.38*scale,.067,.231,.747*scale,IRON)
    swipe=[(.061,.698),(.041,.548),(.139,.506),(.267,.526),(.371,.449),(.414,.268),
           (.399,.163),(.456,.092),(.552,.081),(.611,.136),(.597,.182),(.571,.179)]
    sweep(swipe,[.005,.023,.037,.052,.074,.093,.068,.051,.048,.041,.028,.008],tone)
    sweep([(.372,.413),(.288,.497),(.188,.578),(.185,.646),(.252,.676),(.292,.652),(.316,.696)],
          [.072,.039,.029,.021,.023,.011,.006],tone,7,.297)
    sweep([(.469,.106),(.54,.137),(.592,.166),(.606,.232),(.65,.254),(.678,.222)],
          [.038,.045,.047,.053,.016,.002],tone,9,.27)
    for s in [-1,1]:
        d=.259+.048*s
        ball(edge,p(.582,.157,d),.019*scale,7,ORN)
        ball(dark,p(.585,.159,d+.015*s),.009*scale,6,ORN)
        sweep([(.573,.143),(.538,.138),(.573,.073)],[.018,.009,.002],edge,6,d)
    for j in range(6):
        ball(edge,p(.404+.027*j,.132-.054*sin(.52*j)-.04,.279),.014*scale,6,ORN)
    for j in range(5):
        q=.587+j*.014
        ball('Sill',p(q,.219+.009*j,.318),.008*scale,6,ORN)
    wing=[(.318,.457),(.178,.342),(.045,.126),(.01,.009),(.098,.061),(.212,.196),(.358,.25),(.383,.344)]
    f.panel(tone,[(x+scale*sign*u,z-h*scale)for u,h in wing],.309,.378,ORN)
    for k in range(6):
        a=.024+k*.029
        sweep([(.377-k*.009,.291+k*.02),(.218,.226+.017*k),(a,.087+k*.052)],[.025,.02,.007],edge,6,.387)
    for k in range(3):
        for j in range(3-k):
            ball(tone,p(.311-k*.038-j*.036,.37-.061*k-.023*j,.395),(.03,.021,.021),6,ORN)
    for j in range(3):
        sweep([(.207,.429),(.091,.472),(.042,.455+j*.026)], [.039,.018,.005],tone,6,.292)
    sweep([(.264,.224),(.284,.171),(.218,.134),(.202,.18)],[.012,.009,.01,.006],edge,6,.386)
def bay(f,u,b,h,w=2.683):
    xy=[(-.5,-.018),(-.378,.655),(.379,.655),(.5,-.018)]
    def pts(s):return [f.p(u+a*w*s,v*s)for a,v in xy]
    for j in range(5):
        t=.756+j*.051
        slab('Red stone',pts(t),b-.237+j*.057,b-.172+j*.057,TRIM)
    for k,(p,q) in enumerate(pairs(pts(1.))):
        g=Frame(p,q);n=2 if k==1 else 1
        cells=[]
        for i in [0,1]:
            for j in range(n):
                cells.append(((j+.5)*g.L/n,b+(i+.203)*h*.5,g.L*.752/n,h*.333))
        pierce(g,cells,b,b+h,'Dumfries',2,'Sash B','Pink sandstone',2 if k==1 else 1,0,.073)
        for t in [.046,.5,.583,.983]:ledge(g,b+h*t,'Red stone',.108,.167)
        # small carved blocks below the upper lights
        if k==1:
            for u0 in (.293,.508,.718):g.ring('Red stone',u0*g.L,b+h*.552,.027,.377,.446,.034,.092,ORN)
    slab('Zinc',pts(1.031),b+h-.073,b+h+.012,ROOF)
def brodies_land():
    group(H+'/06  The triple gable/01  Stone and harl')
    fs=measured(43367248);f=fs[2];L=f.L;z=35.477
    h=45.178
    for i,g in enumerate(fs):
        if i in (0,1,2,4):continue
        b=34.198 if i in [3,21]else 27.018
        if i in [3,21]or g.L<1.783:
            g.pane('Stuart',0,g.L,b,48.456,0.,WALL)
        else:
            n=max(1,round(g.L/2.664))
            m='Ashlar' if i in [7,9] else 'Stuart'
            facade(g,b,48.422,m,[(32.104+k*3.282,1.102,1.936)for k in range(5)],n,1,'Sash B','Band',0,3)
            if i%3:branch(g,.14,30.088,48.208)
            cornice(g,48.324,.311,.217,'Coping',False)
    g=fs[4]
    g.pane('Whinstone',0,g.L,33.137,34.341,0,WALL)
    g.pane('Whinstone',0,.517,27.021,33.169,0.,WALL)
    g.pane('Whinstone',3.012,g.L,27.021,33.169,0.,WALL)
    facade(g,34.237,48.404,'Whinstone',[(35.118+k*3.107,1.316,1.917)for k in range(4)],2,2,'Sash B','Sill',1,3)
    branch(g,g.L-.134,29.56,48.22)
    for j in range(3):
        q=f.offset(L*j/3,L*(j+1)/3);u=q.L*.5
        cells=[]
        for k in range(3):
            for c in range(4):
                if c in (1,2) and k>0:continue
                cells.append((u+(.5*c-.75)*2.177 if c in (1,2) else (.117 if c==0 else .884)*q.L,
                              z+.628+k*3.263,1.051 if c in (1,2) else .872,2.108))
        # one pair of openings rather than a thick mullion on the bottom storey
        pierce(q,cells,z,h,'Silver',2,'Sash B','Red stone',2,0,.151)
        bay(q,u,z+3.162,6.607,2.816)
        # Two scrolls take the centre of each cantilevered oriel.
        for sign in [-1,1]:
            a=z+2.857
            x=u+sign*.222
            scroll=[q.p(x+.142*sign*cos(t)*min(1,t),.113+.371*t/8.875,
                   a-.152*sin(t)*min(1,t)-.359+.041*t) for t in np.linspace(0.,8.875,27)]
            pipe('Cast',scroll,.026,6,ORN)
            q.b('Cast',x,.278,a-.034,.119,.561,.056,IRON)
            beam('Iron',q.p(x,.511,a),q.p(x,.028,a-.427),.061,.059,ORN)
        ball('Iron',q.p(u,.147,z+2.628),(.096,.133,.152),8,ORN)
        g=q.offset(0,q.L,.792)
        g.b('Dumfries',u,-.519,h+.219,g.L,1.117,.521,WALL)
        x0=4 if j==0 else 5
        facade(g,h+.334,48.688,'Pink sandstone',[(46.104,1.031,1.836)],x0,2,'Red stone','Dumfries',2,2,.108)
        gable(g,u,48.552,g.L+.132,3.834,'Dumfries',.413,'peak',.089,'Red stone',False,False)
        g.b('Red stone',u,.287,50.014,2.181,.133,.981,TRIM)
        for a in (-.5,.5):
            window(g.offset(0,g.L,.37),u+a,.0+49.584,.896,.781,'Sash B','Red stone',2,-1,1,False)
        for side in [-1,1]:
            beam('Red stone',g.p(u,.274,52.553),g.p(u+side*(u+.097),.274,48.737),.227,.212,TRIM)
            beam('Zinc',g.p(u,.171,52.629),g.p(u+side*(u+.093),.171,48.779),.126,.258,TRIM)
        # Slate slopes rise away from the front gables.
        pitch(g,48.779,11.419,3.811,'Blue slate','Red stone',False,eave=.076)
        ledge(g,45.335,'Red stone',.288,.152)
        ledge(g,45.124,'Sill',.189,.084)
        if j>0:
            branch(q,.134,35.38,45.083)
            chimney(*q.p(.126,-3.116),51.614,g.a+pi*.5,2.604,.743,5.214,6,'Whinstone')
    triangulated('Roof',plot(43367248),48.405,key=ROOF)
    a=fs[0]
    a.pane('Whinstone',0,a.L,36.217,46.287,0,WALL)
    a.b('Stuart',a.L*.5,-.049,46.803,a.L,.131,2.96,WALL)
    f.b('Coping',.724,.154,36.387,1.613,.375,.183,TRIM)
    for x in [0.,f.L]:
        f.b('Whinstone',x,.44,37.377,.113,.922,15.762,WALL)
        f.b('Red stone',x,.393,47.067,.236,1.043,3.691,WALL)
    group(H+'/06  The triple gable/02  Cashmere windows')
    to=L-2.919;g=f.offset(0,to)
    for i,(l,r,name) in enumerate([(0.,12.984,'HERITAGE  OF  SCOTLAND'),(12.984,to,'THE  LAWNMARKET')]):
        q=g.offset(l,r)
        b=sill(*q.p(q.L*.5))
        shopfront(q,b,35.004,"",'Bone white','Charcoal','cloth',0,True,False,False,2)
        q.b('Sash black',q.L*.5,.227,34.741,q.L,.121,.701,TRIM)
        q.txt(name,q.L*.5,34.762,.302,.479,'Cream' if i==0 else 'Gilt','Roman',q.L-.74,.006)
        for j in range(4 if not i else 2):
            u=(j+.5)*q.L/(4 if not i else 2)
            spot(q,u,35.021)
    f.b('Red stone',L*.5,.109,35.177,L,.357,.168,TRIM)
    for j in range(67):
        t=L*(j+.5)/67
        spindle('Dumfries',*f.p(t,.103),[(35.188,.136),(35.232,.131),(35.324,.082),(35.412,.116),
                    (35.538,.061),(35.614,.116),(35.647,.133)],6,key=TRIM)
    ledge(f,35.669,'Red stone',.289,.142)
    # Wardrop's Court is cut right through the building at the right end of the shop.
    group(H+'/06  The triple gable/03  Wardrop’s Court · dragons')
    c=L-1.538;u=1.177
    a=f.p(c,.041);b=(-149.97,-110.524)
    path=Frame(a,b)
    pend(path,2*u,30.669,34.085,'',"Ashlar",3,True)
    for k in [-1.,1.]:
        x=c+k*(u+.143)
        pilaster(f,x,30.741,34.303,.303,.293,'Red stone')
        drake(f,c+k*u,34.039,-k,.974,True)
    f.b('Pink sandstone',c,.042,34.619,2.92,.426,1.119,TRIM)
    ledge(f,34.203,'Red stone',.389,.161,to,L)
    f.b('Band',c,.273,34.645,1.781,.124,.268,TRIM)
    f.txt('WARDROP’S    COURT',c,34.632,.354,.161,'Cream','Roman',1.654,.004)
    q=Frame(path.p(path.L,u),path.p(path.L,-u))
    for k in [-1,1]:drake(q,u+k*1.152,33.89,-k,.788,False)
    q.b('Pallor',u,-.218,33.834,2.623,.431,.491,TRIM)
    g=Frame(f.p(to,.17),f.p(to,1.413))
    board(g,.727,33.603,'CASHMERE','Wood','Gilt',.617,.485)

def split_sign(f,x,z):
    """The tavern trades both ways. A different relief under each face of the hanging sign."""
    for u in [-.011,.061]:
        f.b('Iron',x+u,.659,z+.756,.027,1.307,.063,IRON)
        f.b('Iron',x+u,.103,z+.657,.059,.119,.647,IRON)
    for a in [.471,1.134]:
        f.cyl('Cast',x,a,z+.386,z+.954,.021,6,IRON)
    s=Frame(f.p(x,.322),f.p(x,1.289))
    for j,g in enumerate([s,Frame(s.p(s.L),s.p(0))]):
        u=g.L*.5
        g.panel('Black',[(0,z+.588),(0,z-.493),(u,z-.643),(g.L,z-.493),(g.L,z+.588)],-.038,.062,SHOP)
        g.b('Cobalt' if j else 'Peacock',u,.066,z+.077,g.L-.08,.046,.903,SHOP)
        g.ring('Gilt',u,z,.086,g.L-.04,1.136,.024,.043,TRIM)
        m='Claret' if j else 'Highland'
        g.panel(m,[(u-.192,z-.263),(u-.189,z+.163),(u-.082,z+.211),(u+.096,z+.214),
             (u+.232,z+.099),(u+.261,z-.262)],.077,.153,ORN)
        g.panel('Ochre' if j else 'Umber',[(u-.083,z-.137),(u-.083,z+.171),(u+.057,z+.18),
                                           (u+.121,z-.113)],.149,.17,ORN)
        ball('Faded buff' if j else 'Pallor',g.p(u,.167,z+.3),(.104,.056,.133),10,ORN)
        g.panel('Black',[(u-.207,z+.37),(u-.052,z+.478),(u+.093,z+.471),(u+.199,z+.376)],.092,.225,ORN)
        for sign in [-1.,1.]:
            ball('Sash black',g.p(u+sign*.041,.218,z+.327),.012,6,ORN)
            h=z+.083*sign*(-1 if j else 1)
            g.line(m,u+sign*.148,z+.147,u+sign*.221,z-.091,.157,.081,.101,ORN)
            g.line(m,u+sign*.221,z-.091,u+sign*.297,h,.157,.081,.074,ORN)
            ball('Pallor',g.p(u+sign*.304,.161,h),.047,7,ORN)
            if sign==1:
                g.cyl('Gilt' if j else 'Brass',u+sign*.304,.162,h,h+.169,.024,7,ORN)
        for a,b in [('DEACON BRODIE’S',-.366),('T A V E R N',-.486)]:
            g.txt(a,u,z+b,.111,.101,'Gilt','Roman',.837,.002)
        for sign in (-1,1):
            p=[g.p(u+sign*(.348-.35*a),.012,z+.593+.056*sin(6*a)+a*.224)for a in np.linspace(0,1.,18)]
            pipe('Iron',p,.021,6,IRON)
def brodie():
    group(H+'/07  The tavern/01  Quartered sash windows')
    fs=backing(43367257,[1,2],29.198,49.061,51.374,'Stuart',True,[0],[3])
    for j,f in enumerate(fs[1:3]):
        L=f.L;h=36.422;z=30.22 if j==0 else 29.86
        if j==0:
            rowlights(f,h,49.05,4,4,'Stuart',0,2,1.187,'Sash B','Royal')
        else:
            # The street return is a broad, streaked party gable.
            f.pane('Stuart',0,L,h,49.061,0,WALL)
            worn_stones(f,h,49.021,.611,-1,'Ashlar')
            for u in [L-1.216]:
                for k in range(4):window(f,u,37.227+3.147*k,.876,1.813,'Sash','Sill',2,0,2,False)
            gable(f,L*.5,49.001,L,2.391,'Stuart',.412,'peak',.087,'Band')
            pipework(f,L-.194,29.768,49.067,.114,.063,'Pipe')
            for u in [.161,L-.317]:chimney(*f.p(u,-1.077),51.376,f.a,2.184,.891,4.423,5,'Smoke')
        group(H+'/07  The tavern/0%d  '%(2+j)+('Three brass arches' if j==0 else 'Bank Street'))
        g=f.offset(0,L,.081)
        g.b('Pumice',L*.5,-.096,z+3.151,L,.168,h-z+.124,WALL)
        b=33.691
        ledge(g,b+.124,'Charcoal',.496,.268,0,L,2)
        ledge(g,36.382,'Charcoal',.414,.298,0,L,2)
        for u in [0,L]:
            pilaster(g,u,z-.213,33.779,.507,.339,'Sash black',True)
            g.b('Sash black',u,.147,35.211,.357,.34,2.429,TRIM)
        n=3;w=L/n
        for k in range(n):
            q=g.offset(k*w,(k+1)*w)
            u=q.L*.5
            if not j or k:
                r=min(u-.24,1.136);t=32.013 if not j else 31.99
                # The timber arches are backed by the pub's dark glazed screens.
                q.b('Sash black',u,.051,30.978,q.L,.108,4.512,SHOP)
                if not j:
                    lightfan(q,u,t,r,.202,'Wood B','Pane warm',r*.839,5)
                    arch(q,u,t,r,.169,.289,'Brass',.838,17,False,.105,False)
                    arch(q,u,t,r+.177,.074,.324,'Gilt',.83,17,False,.154,False)
                else:archfill(q,u,t,r,.184,'Pane',.873)
                q.b('Charcoal',u,.127,z-.541,q.L,.251,1.325,SHOP)
                if k!=2 or j:
                    q.b('Sash black',u,.18,z+.486,2*r+.235,.333,.92,SHOP)
                    screen(q.offset(u-r,u+r),z+.897,t-z-.87,3,1,'Charcoal','Pane warm',.205)
                    basket(q,u,32.337,2,.815)
                else:
                    door(q,u,z,1.411,1.956,'Sash black','Charcoal',False,'',.282)
                    for dx in [-.326,.326]:q.b('Pane warm',u+dx,.366,31.358,.577,.038,1.239,GLASS)
                if not j:
                    screen(q.offset(.167,w-.174),34.011,2.161,3,1,'Bone white','Pane grey',.057)
                    trough(q,u,33.987,w*.948,k)
            else:
                g.b('Charcoal',u,.103,z+.353,q.L,.216,1.222,TRIM)
                g.b('Forest',u,.139,31.621,2.131,.133,1.696,TRIM)
                archfill(g,u,32.471,1.059,.202,'Forest',.846,k=TRIM)
                arch(g,u,32.469,1.059,.058,.251,'Brass',.846,16,False,.094,False)
                g.txt('DEACON  BRODIE',u,32.671,.235,.154,'Gilt','Roman',1.823,.003)
                g.txt('1741    •    1788',u,32.461,.231,.114,'Cream','Roman',1.321,.003)
                g.b('Parchment',u,.213,31.619,.984,.048,1.246,TRIM)
                for l in range(13):
                    g.b('Bronze',u,.247,31.173+.076*l,.789 if l%3 else .596,.009,.012,ORN)
                ledge(q,z+.8,'Sash black',.343,.195)
            for sign in [-1.,1.]:
                q.b('Charcoal',u+sign*(u-.076),.153,31.925,.168,.352,3.141,TRIM)
                q.b('Brass',u+sign*(u-.073),.336,33.164,.029,.045,.344,TRIM)
        g.b('Charcoal',L*.5,.229,33.538,L,.215,.506,SHOP)
        g.txt('DEACON  BRODIE’S  TAVERN',L*.5,33.501,.365,.341,'Gilt','Roman',L-.818,.01)
        if j:plaque(g,.951,35.39,'BANK STREET',1.157,.314)
        else:plaque(g,L-.815,33.995,'LAWNMARKET',1.185,.497)
        split_sign(g,.491 if j else L-.436,33.039)
    a_board(fs[1],4.39,sill(*fs[1].p(4.39,1.255)),1.255,'TAVERN','FOOD','Sash black')
def bank_street():
    group(H+'/08  Bank Street/01  Jamie Scott’s')
    f=backing(43367249,[4],30.017,48.979,51.859,'Silver',True,[3,5],[0,2])[4]
    rowlights(f,34.733,48.943,4,4,'Royal',1,3,1.239,'Sash','Sill')
    ledge(f,45.719,'Band',.229,.179)
    traders(f,[('JAMIE  SCOTT’S  MILLSHOP','Cream','cloth')],34.733)
    for x in [1.36,4.611,7.816]:dormer(f,x,48.824,1.667,1.512,-.673,'Leaded','flat','Sash B')
    smoke(f,48.877,30.584)
    for j in range(2):
        x,y=f.p(6.727-j*1.187,2.382)
        copygroup(LIB+'K6 • 1935',(x,y,walked(x,y)-.019),f.a-.02)
    group(H+'/08  Bank Street/02  Trading fronts')
    f=backing(288512455,[4],29.657,48.081,51.048,'Whinstone',True,[3,5],[0,1,2])[4]
    rowlights(f,33.311,48.048,7,4,'Whinstone',1,3,1.266,'Sash B','Sill')
    def base(x,y):return gz(x,y)+.143
    for i,(name,paint,kind) in enumerate([('THE  WEE  SHOP','Forest','cloth'),('I  LOVE  SCOTLAND','Oxblood','books'),('CAFE','Sash black','cafe')]):
        g=f.offset(f.L*i/3.,f.L*(i+1)/3.)
        traders(g,[(name,paint,kind)],33.346,base,1)
    smoke(f,48.076,29.133)
    for x in [2.183,8.612,16.382]:dormer(f,x,48.018,1.621,1.509,-.706,'Smoke','flat','Sash B')
    plaque(f,2.021,33.659,'BANK STREET',1.677,.216)
    group(H+'/08  Bank Street/03  Rounded corner and stepped sash lines')
    fs=backing(295108222,[2,3,4,5,6,7,8],26.619,48.852,51.261,'Stuart',True,[1,10],[0,9])
    for j,n in [(2,5),(8,3)]:
        f=fs[j]
        f.pane('Ashlar',0.,f.L,19.817,30.784,0,WALL)
        rowlights(f,30.731,48.77,n,5,'Ashlar',1,3,1.223)
        if j==2:
            traders(f,[('ZEBRA  COFFEE  Co.','Bow ink','cafe'),('ITALIAN  ON  THE  MOUND','Forest','cafe')],30.836,base,1)
        else:traders(f,[('NORTH BANK STREET','Sash black','books')],30.941,lambda x,y:26.61,1)
        branch(f,.171,26.347,48.625)
        cornice(f,48.746,.416,.349,'Sill')
    for j in range(3,8):
        f=fs[j]
        f.pane('Charcoal',0.,f.L,21.11,30.923,0,WALL)
        if j==5:
            for h in [28.23,31.452,34.972,38.571,42.183,45.714]:
                window(f,f.L*.5,h,1.246,1.898,'Sash','Sill',2,1,1,False)
        elif j in (3,7):f.pane('Pane',.161,f.L-.099,26.67,29.41,.061,GLASS)
        f.pane('Royal',0.,f.L,30.823,49.143,0,WALL)
        for z in [30.638,41.441,48.621]:ledge(f,z,'Sill',.237,.264)
        cornice(f,48.863,.426,.426,'Band',False)
    f=fs[5];plaque(f,f.L*.5,30.061,'BANK STREET',1.33,.243)
def blue_box():
    group(H+'/09  Lawnmarket kiosks')
    x,y=-142.226,-144.648
    z=zside(x,y)
    a=.029;w=2.11;m='Cobalt'
    box('Band',x,y,z+.047,w+.267,1.43,.191,a,TRIM)
    for k in range(4):
        length=w if k%2==0 else 1.26
        t=a+k*pi/2.;r=.637 if k%2==0 else .5*w
        f=frame_at(x+r*sin(t),y-r*cos(t),t,length)
        n=2 if k%2==0 else 1
        f.b(m,length*.5,-.041,z+1.239,length,.091,2.417,SHOP)
        for i in range(n):
            u=(i+.5)*length/n
            f.ring('New blue',u,z+.891,.041,.943,1.393,.07,.085,TRIM)
            f.ring('Blue enamel',u,z+.891,.071,.861,1.317,.039,.077,TRIM)
            f.b('Pane pale',u,.058,z+1.904,.517,.063,.518,GLASS)
            f.ring('Sign blue',u,z+1.904,.083,.591,.596,.061,.057,TRIM)
            for j in (-1.,1.):f.line(m,u+j*.253,z+1.674,u-j*.253,z+2.139,.106,.046,.047,TRIM)
            f.b('Zinc',u+.251,.082,z+1.38,.172,.063,.139,TRIM)
        f.b('Sign blue',length*.5,.043,z+2.388,length+.187,.223,.217,TRIM)
        f.txt('POLICE  INFORMATION  BOX',length*.5,z+2.394,.164,.114,'White','Roman',length-.02,.004)
        if n==1:pediment(f,length*.5,z+2.492,length+.196,.219,m,.193)
    pitch(frame_at(x+sin(a)*.741,y-cos(a)*.741,a,2.351),z+2.466,1.482,.267,m,m)
    for x1 in [-145.77,-147.02]:
        copygroup(LIB+'K6 • 1935',(x1,-144.438,zside(x1,-144.438)-.021),pi+.024)
def inner():
    rng.seed(1660)
    steps();long_row();gladstone()
    lady();brodies_land()
    brodie();bank_street();blue_box()

def southbase(x):
    return zhigh(x)+sample([(-208.,.115),(-199.,.132),(-186.,.156),(-177.,.169),(-169.,.235),
            (-163.,.307),(-158.,.301),(-155.,.256),(-150.,.171),(-148.,.063)],x)
def southwalk(x,y):return southbase(x)-.006*(y+148.936)
def foot_s(x):return yhigh(x)-apron_s(x)
def south_steps():
    group(H+'/10  South steps and gutter')
    # At Fisher’s Close four granite steps separate the carriageway from the old shops.
    xs=list(np.linspace(-208.016,-149.003,99))
    def edge(x):return foot_s(x)
    def stepz(x):return zside(x,edge(x))
    def top(x,j):
        return lerp(stepz(x),southwalk(x,edge(x)-1.427),(j+1)*.25)
    for i,(a,b) in enumerate(pairs(xs)):
        for j in range(4):
            def r(x):
                y=edge(x)-j*.358;z=top(x,j)
                return [(x,y+.012,z-.321),(x,y+.012,z-.027),(x,y-.008,z),(x,y-.361,z),(x,y-.361,z-.316)]
            p=r(b-.0013);q=r(a+.0013)
            m=rng.choices(['Granite','Coping','Kerb B','Kerb C'],[6,2,1,1])[0]
            ribbon(m,p,q,True,key='Step blocks')
            face(m,p[::-1],key='Step blocks');face(m,q,key='Step blocks')
            beam('Kerb',p[2],q[2],.026,.015,TRIM)
        # Inscribed lines and grey flagstones, each individually bounded against the step.
        for j in range(9):
            def point(x,j):
                y=foot_s(x)-1.428-.659*j
                return (x,y,southwalk(x,y))
            t=[point(x,k)for x,k in [(a,j),(a,j+1),(b,j+1),(b,j)]]
            m=rng.choices(['Flag','Flag B','Flag D','Granite','Paving repair'],[6,2,2,2,1])[0]
            face(m,t,key='Shop walk')
            ribbon(m,[add(v,(0,0,-.441))for v in t],t,True,key='Shop walk')
            if i%2 or j%2:
                beam('Grout',t[0],t[3],.007,.003,TRIM)
    # Short turn, first three stones return down toward the street at the bank end.
    f=Frame((-146.912,-144.79),(-149.006,-144.785))
    for j in range(5):
        u=1.72*(j+.5)/5.+.378
        f.b('Flag D',u,-1.635,30.672+j*.069,.357,4.146,.218,TRIM)
    for j in (1,-1):
        for i in range(42):
            a=-231.+1.935*i;b=a+1.956
            for v in [3.863,4.007]:
                q=[]
                for x,d in [(a,v),(b,v),(b,v+.07),(a,v+.07)]:
                    y=yhigh(x)+j*d
                    q.append((x,y,zroad(x,y)+.016))
                face('Old lines',q if j==1 else q[::-1],key='Yellow lines')

def crosspend(f,x0,x1,end,zfun,height,name,beamwork=False,shape=0):
    """A lit pend with a fitted ramp, return arch, and its back court in a separate section."""
    a=f.p(.5*(x0+x1),.083);axis=Frame(a,end)
    w=x1-x0
    z=zfun(*a)
    pend(axis,w,z,height,'','Ashlar' if beamwork else 'Close',3,beamwork)
    head=height-.476
    t=height+.714
    if shape:
        g=f.offset(x0-.176,x1+.176)
        cutround(g,g.L*.5,w*.49,z-1.001,head,t,'Ashlar',-.601,.503)
        arch(g,g.L*.5,head,w*.49,.164,.141,'Band',.503/(w*.49),11,False,-.199)
    else:
        for j,u in enumerate([x0,x1]):
            f.b('Band',u-.085 if j==0 else u+.085,-.049,(z+height)*.5-.31,.212,.267,height-z+.68,TRIM)
    f.b('Ashlar',(x0+x1)*.5,-.051,height+.337,w+.16,.561,.728,TRIM)
    if name:
        plaque(f,.5*(x0+x1),height+.244,name,min(w+.31,1.781),.248)
    def floor(i,x):
        q=axis.p(i,x)
        return xyz(q,zfun(*q))
    for j in range(21):
        u=axis.L*j/21;v=axis.L*(j+1)/21
        for k in [-1,1]:
            pts=[floor(s,d) for s,d in [(u,k*w*.541),(v,k*w*.541),(v,0),(u,0)]]
            if k<0:pts.reverse()
            face(rng.choice(['Flag','Kerb','Flag D','Flag B']),pts,key='Slabs')
            ribbon('Grout',[add(p,(0,0,-.284))for p in pts],pts,True,key='Slabs')
            if j%2==0:beam('Grout',pts[0],pts[-1],.011,.006,TRIM)
    return axis
def base_r(x,y):
    return lerp(southwalk(x,-148.54),32.121,smoothstep((-148.69-y)/9.8))
def stewart_row():
    group(H+'/11  The south ranges/01  Johnston’s Close to Riddell’s')
    from westbow import split_gable
    # The three high, curving gables are separate caps above four storeys of flush-set sashes.
    for l,(i,k,n,h,e,t,w) in enumerate([(286632967,1,4,36.591,49.384,54.163,1.107),
                                         (286632984,3,8,36.079,49.377,54.035,1.114)]):
        fs=backing(i,[k] if not l else [1,2,k],30.911,e,t,'Whinstone' if l else 'Stuart',True,[0,2,3,12]if not l else [0])
        f=fs[k];L=f.L
        cells=[]
        for a in range(4):
            for b in range(n):
                u=(b+.5)*L/n
                width=w
                if b==0 and l:
                    u+=.02;width=.634
                cells.append((u,h+.51+a*3.358,width,2.281 if a<3 else 2.046))
        pierce(f,cells,h,e,'Whinstone',2,'Sash','Band',3,0,.17)
        # Radial lintel stones set flush in the wall, pale where they have been renewed.
        for u,b,w0,h0 in cells:
            z=b+h0+.169
            for a in range(-3,4):
                v=u+a*(w0+.194)/7
                f.panel(rng.choice(['Stuart','Whinstone','Band','Weather']),
                    [(v-.081,z-.04),(v+.082,z-.04),(v+.09+a*.034,z+.193),(v-.091+a*.034,z+.193)],
                    -.021,.035,TRIM)
        ledge(f,h-.021,'Band',.212,.183)
        ledge(f,e-.111,'Coping',.298,.216)
        gutter(f,e+.056)
        for u in [.112 if not l else L*.397,L-.169]:
            branch(f,u,southwalk(*f.p(u)),e+.052,False,True,'Pipe')
        for b in range(2 if not l else 3):
            # Narrower gables at the neighbouring lot. Raised, scrolled shoulders.
            x=(b+.5)*L/(2 if not l else 3)
            ww=3.832 if not l else 4.634
            rise=3.161 if not l else 3.493
            scrollgable(f,x,e-.102,ww,rise,'Stuart' if l else 'Whinstone')
            for side in (-1.,1.):
                window(f.offset(0,L,.135),x+side*.636,e+.117,.939,1.729,'Sash','Band',3,0,2,False)
            if b!=1 or not l:scallop(f,x,e+2.592,.192,.139,5,'Sill')
            for j in [0,1]:
                g=f.offset(x+(j-.5)*1.211-1.,x+(j-.5)*1.211+1.)
                g.b('Whinstone',1.,-.336,e+.943,1.241,.491,2.307,TRIM)
        for u in [L-.174,.166]if l else [L-.192]:
            g=Frame(f.p(u),f.p(u,-10.391))
            gable(g,g.L*.5,e-.212,10.481,6.681,'Whinstone',.692,'peak',.196,'Sill')
            chimney(*f.p(u,-4.352),55.271,f.a+pi*.5,3.111,.884,4.956,7,'Smoke')
        if not l:
            traders(f,[('K I L T A N E','Charcoal','cloth'),('CASHMERE','Sash black','cloth')],h,southwalk)
        else:
            z=southwalk(*f.p(.784))
            a=crosspend(f,.035,1.568,(-183.789,-159.13),base_r,35.127,'RIDDELL’S  CLOSE',True,0)
            f.b('Band',.832,-.051,35.921,1.649,.413,.468,TRIM)
            g=f.offset(1.697,L)
            traders(g,[('THE WHISKY TRAIL','Wood','bar'),('HOUSE OF CASHMERE','Sash black','cloth'),
                       ('EDINBURGH  CASHMERE','Cobalt','cloth')],h,southwalk)
            f.b('Sill',1.649,.107,34.104,.16,.281,3.898,TRIM)
            board(f,5.92,35.421,'WHISKY','Oxblood','Gilt',.961,.801)
            q=fs[1]
            facade(q,35.22,e,'Stuart',[(36.101+3.41*b,1.13,1.953)for b in range(4)],5,1,'Sash B','Band',2,3)
            q.pane('Ashlar',0,q.L-1.544,29.168,35.24,0,WALL)
            pipework(q,q.L-1.62,31.829,49.37)
            door(q,q.L-3.013,32.127,1.426,2.466,'Wood','Sill')
            q=fs[2]
            q.pane('Whinstone',0.,q.L,35.,49.376,0.,WALL)
            for u in [4.436,8.851,13.961]:
                flag(f,u,.672,35.153,2.194,.764)
                beam('Iron',f.p(u,.712,35.46),f.p(u,.003,35.05),.058,.064,IRON)
            for u in [3.024,8.401,13.334]:spot(f,u,35.952)


def fit_strip(f,p,q,h,n=1):
    a,b=f.p(.0),f.p(f.L)
    for j in range(n):
        t,u=j/n,(j+1)/n
        pts=[(lerp(x[0],y[0],l),lerp(x[1],y[1],l))for x,y,l in [(a,p,t),(a,p,u),(b,q,u),(b,q,t)]]
        face('Flag B',[xyz(v,h(*v))for v in pts],key='Flagstones')
def johnston():
    f=measured(42967878)[11];L=1.881
    fn=lambda x,y:lerp(zhigh(x)+.095,32.806,smoothstep((-y-148.46)/8.4))
    a=crosspend(f,.087,1.595,(-207.396,-157.134),fn,35.636,'JOHNSTON’S  CLOSE',True)
    f.b('Whinstone',.892,-.119,36.699,L+.06,.489,1.036,TRIM)
    f.b('Coping',1.734,.032,34.46,.312,.391,5.067,TRIM)
    f.b('Band',.049,.075,34.463,.172,.276,4.012,TRIM)
    r=Frame(a.p(a.L,-.777),a.p(a.L,.777))
    r.b('Shadows',r.L*.5,-.083,34.1,r.L,.168,4.261,INT)
    door(r,r.L*.5,32.819,.927,2.128,'Forest','Band')
def riddle_yard():
    group(H+'/11  The south ranges/02  Riddell’s Close')
    f=Frame((-183.963,-159.008),(-183.911,-164.044))
    q=Polygon([(-199.92,-159.0),(-182.847,-158.59),(-177.033,-158.76),(-176.987,-168.133),
               (-193.127,-168.031),(-198.057,-165.912)])
    def grade(x,y):return 32.144+.046*(y+159.)+.024*(-x-183.)
    paving(q,'Setts',grade,.311,k='Inner court',side=True)
    fit_strip(Frame((-184.611,-159.116),(-182.946,-159.085)),(-184.663,-163.874),(-183.012,-163.957),grade,7)
    f0=Frame((-182.77,-159.036),(-183.01,-164.27))
    for i,g in enumerate(measured(286632970)):
        g.pane('Stuart',0,g.L,28.171,48.044,0.,WALL)
        if i in [7,9,10]:
            for j in range(4):
                window(g,g.L*.5,33.857+3.93*j,.778,1.529,'Sash','Sill',2,0,1,False)
            if i==9:wall_lamp(g,g.L*.5,34.752)
    triangulated('Roof',plot(286632970),48.091,key=ROOF)
    cone(-186.596,-160.983,48.063,2.167,4.896,'Blue slate',14)
    g=Frame((-191.78,-167.572),(-184.836,-167.691))
    # Faces onto the court, looking north. Plain plaster returns onto the archive range.
    q=Frame(g.p(g.L,.0),g.p(.0))
    end=Frame((-177.096,-166.56),(-183.394,-166.404))
    for i,t in enumerate([q,end]):
        t=t.offset(0,t.L,.193)
        t.b('Ashlar',t.L*.5,-.091,33.726,t.L,.328,6.168,WALL)
        if i:door(t,4.682,grade(*t.p(4.682)),1.219,2.941,'Wood B','Band')
        else:
            ironlight(t,4.28,33.78,31.734,1.041,'Iron','Sill','Shadows',True)
            for j in range(9):t.b('Iron',4.282+(j-4)*.221,.156,32.774,.039,.033,2.089,IRON)
            basket(t,2.422,34.769,1,.623)
        for x in [1.481,3.582,5.418]:
            window(t.offset(0,t.L,.107),x,36.813,1.018,2.043,'Sash','Band',3,0,1,False)
        pipework(t,.252,31.549,44.41,.131,.058,'Pipe')
    g=Frame((-182.954,-159.014),(-177.166,-159.118))
    archfill(g,2.024,34.078,.661,.128,'Door',1.086,k=SHOP)
    door(g,2.021,32.233,1.293,1.86,'Door','Sill')
    arch(g,2.024,34.11,.677,.178,.249,'Band',1.02)
    f=Frame((-191.88,-160.13),(-191.859,-167.804))
    f.pane('Stuart',0,f.L,28.681,44.17,0,WALL)
    door(f,3.462,32.69,1.177,2.573,'Forest','Coping')
    steps_to(f,3.462,32.69,1.78,.802,5)
    railing(f.offset(1.613,5.625),32.763,.854,1.766,'Iron',.179)
    for j in range(3):
        for u in [1.617,4.317,6.533]:window(f,u,34.739+j*3.191,1.136,1.741,'Sash B','Band',3,0,1,False)
    # A plain gate in the service range closes off the change of level behind the turret.
    g=Frame((-191.877,-159.022),(-188.2,-159.061))
    g.b('Wood',1.764,-1.553,33.774,3.957,.424,3.614,SHOP)
    wall_lamp(g,2.5,34.63,.632,.534)

def fisher_z(x,y):
    road=southwalk(x,y)
    z=sample([(-195.119,27.719),(-193.,27.917),(-189.,28.455),(-184.,29.262),(-181.,29.562),(-178.,29.925),
              (-175.,30.329),(-172.,30.677),(-169.,31.125),(-165.,31.391),(-161.,31.539),(-157.,31.674),(-149.44,31.923)],y)
    return lerp(z,road,smoothstep((y+150.761)/1.982))
def archive_front():
    group(H+'/12  The library offices/01  The double entrance and ashlar range')
    fs=backing(42967870,[0,2,3,4],31.142,49.697,54.497,'Stuart',True,[1,5])
    f=fs[2];L=f.L
    h=35.944;e=49.711
    # Four groups of sash windows grouped either side of the old doorways.
    cuts=[]
    for j in range(4):
        for u in [.942,2.895,5.024,6.63,9.28,11.214,12.733,14.931]:
            height=2.199 if j<3 else 1.944
            w=.672 if u<1.121 else 1.092
            if u==.942 and j==0:height=1.951
            cuts.append((u,36.431+3.4*j,w,height))
    pierce(f,cuts,h,e,'Ashlar',2,'Sash B','Band',3,-1,.129)
    for u in [1.601,9.077,15.623]:branch(f,u,35.761,e+.064,False,True)
    cornice(f,e-.049,.399,.336,'Band',False)
    for i,(x,w) in enumerate([(2.47,4.21),(7.53,4.824),(13.09,4.517)]):
        scrollgable(f,x,e-.169,w,3.639,'Stuart')
        for a in [-1,1]:
            window(f.offset(0,L,.151),x+a*.749,e+.014,1.016,1.844,'Sash B','Band',3,0,1,False)
    for x in [.366,L-.282]:
        chimney(*f.p(x,-4.177),55.912,f.a+pi*.5,2.941,.883,6.014,6,'Whinstone')
    base=southbase(-174)
    # Portals cut right through the front wall. The right-hand door is a narrower service entrance.
    for lo,hi,ops in [(1.692,7.344,[3.125,5.276,6.723]),(9.34,13.752,[10.592,12.417])]:
        g=f.offset(lo,hi)
        pierce(g,[(x-lo,southbase(f.p(x)[0])+.596,.917,1.847)for x in ops],30.236,h,
               'Royal',2,'Sash B','Band',3,0,.032)
        ledge(g,35.814,'Sill',.167,.23)
        ledge(g,33.0,'Base',.069,.099)
        for x in ops:
            for j in range(5):g.b('Iron',x-lo-.384+j*.192,.044,33.676,.021,.027,1.786,IRON)
    for j,(lo,hi,z) in enumerate([(7.341,9.349,32.122),(13.749,L,32.301)]):
        q=f.offset(lo,hi)
        q.b('Whinstone',q.L*.5,-.497,z+1.472,q.L,.347,5.411,WALL)
        door(q.offset(0,q.L,-.279),q.L*.5,z,1.423,2.792,'Sash black','Dressed',True,'')
        q.b('Band',q.L*.5,-.106,35.558,q.L,.348,.801,TRIM)
        for a in [0,q.L]:pilaster(q,a,z-.073,35.169,.317,.19,'Coping')
        q.b('Granite',q.L*.5,.0,z-.07,q.L,1.07,.191,TRIM)
        q.txt('NATIONAL  LIBRARY',q.L*.5,35.549,.104,.119,'Gilt','Roman',1.749,.004)
        if j:wall_lamp(q,.241,35.042)
    flag(f,9.641,.947,35.796,2.711,.947)
    f.b('Cast',9.641,.483,35.819,.082,1.18,.098,IRON)
    for u in [-.33,.332]:
        f.b('Cast',9.641+u,.183,35.826,.074,.436,.083,IRON)
    g=fs[3]
    g.b('Ashlar',g.L*.5,-.066,(49.814+35.623)*.5,g.L,.149,49.814-35.623,WALL)
    # The side wall of this court is also the east wall of the pend.
    g=fs[4]
    rowlights(g,35.956,49.699,2,4,'Stuart',1,2,1.169,'Sash B','Band')
    g.pane('Royal',0,g.L,28.121,35.981,0,WALL)
    group(H+'/12  The library offices/02  Fisher’s pend')
    a=crosspend(f,.143,1.511,(-167.963,-161.713),fisher_z,34.726,'',False)
    f.b('Royal',.834,-.057,35.544,1.769,.186,.878,TRIM)
    f.b('Coping',.815,.106,34.967,1.71,.197,.433,TRIM)
    f.txt('FISHER’S  CLOSE',.815,34.995,.211,.173,'Sill','Roman',1.537,.009)
    g=fs[0]
    facade(g,34.771,49.717,'Royal',[(35.356+3.549*i,1.061,2.068)for i in range(4)],4,2,'White','Dressed',0,2)
    g.pane('Royal',0,g.L-1.528,28.163,34.778,.0,WALL)
    # The late render and limewash stop short of the damp courses.
    for s in [-1.,1.]:
        h=a.offset(.19,a.L-.12,.651*s)
        if s==1:h=Frame(h.p(h.L),h.p(0))
        h.b('Lime harl',h.L*.5,-.014,33.311,h.L,.073,2.816,WALL)
        h.b('Pumice',h.L*.5,.014,32.012,h.L,.031,.33,TRIM)
        for j in range(47):
            u=rng.uniform(.173,h.L-.247)
            z=rng.uniform(31.988,33.756)
            w=rng.uniform(.034,.214);height=rng.uniform(.06,.313)
            pts=[(u+w*x*(1+.25*rng.uniform(-1,1)),z+height*y*(1+.293*rng.uniform(-1,1)))for x,y in circle(11)]
            h.panel(rng.choice(['Faded stucco','Pumice','Render']),pts,.021,.023+rng.random()*.003,TRIM)
    h=Frame(a.p(.127,-.623),a.p(a.L-.039,-.623))
    for u,v in [(0.,34.402),(.012,34.428)]:
        pipe('Iron dark',[h.p(t,u,v-.034*sin(t*2.64))for t in np.arange(0,h.L,.231)],.013,5,IRON)
    for j in range(4):
        u=(j+.5)*a.L/4.;t=34.089-.071*j
        h.b('Nickel',u,.041,t,.614,.052,.112,IRON)
        h.b('Mantle light',u,.08,t,.471,.049,.069,IRON)
    wall_lamp(g,g.L-2.143,34.647,.427,.483)


def brodie_z(x,y):return lerp(southwalk(x,y),30.879,smoothstep((-y-149.383)/10.377))
def cafe_close():
    group(H+'/13  Brodie’s Close/01  Courtyard and shop')
    fs=backing(286632972,[4,7],30.966,46.483,50.068,'Stuart',False,[3,5,6],[8,9])
    f=fs[4];L=f.L;e=46.303;h=35.055;m='Stuart'
    pitch(f,e,9.417,3.849,'Blue slate',m)
    cuts=[]
    for j in range(3):
        for x in [1.014,2.516,7.388,8.878]:
            cuts.append((x,35.599+3.586*j,1.112,2.219))
        cuts.append((10.61,35.882+3.586*j,.504,1.106))
    pierce(f,cuts,h,e,'Stuart',2,'Sash','Band',3,0,.139)
    # The staircase rises half a level behind a tall, narrow central crowstep.
    f.b('Whinstone',4.967,.082,40.493,2.582,.297,11.924,WALL)
    worn_stones(f.offset(3.482,6.415,.235),35.141,e,.359,1,'Ashlar')
    for j in range(4):
        window(f.offset(0,L,.239),4.98,34.321+j*3.093,.756,1.163 if j<3 else 1.398,
               'Sash B','Band',2,0,1,False)
    gable(f,4.942,46.054,2.748,4.112,'Whinstone',.728,'step',.21,'Coping',False,True)
    for u in [46.311,48.017]:
        window(f.offset(0,L,.252),4.98,u,.542,.839,'Sash B','Band',2,0,1,False)
    for u in [1.779,8.203]:
        gable(f,u,46.031,3.647,3.815,'Stuart',.768,'step',.167,'Coping',False,True)
        for s in [-1,1]:window(f.offset(0,L,.197),u+s*.671,46.246,.932,1.537,'Sash B','Band',3,0,2,False)
        g=f.offset(u-1.923,u+1.917)
        ledge(g,46.056,'Coping',.279,.213)
        for s in (-1.,1.):dormer(f,u+s*.831,46.411,1.343,1.834,-1.438,'Band','peak','White',1)
    for x in [.158,L-.204]:
        pipework(f,x,30.832,46.238,.136,.057,'Pipe',.224)
        chimney(*f.p(x,-2.821),51.307,f.a+pi*.5,2.167,.928,5.221,5,'Smoke')
    # Wider than the other passages. The sign and lamps hang on a dressed round arch.
    z=brodie_z(*f.p(1.334))
    a=crosspend(f,.062,2.617,(-157.217,-158.923),brodie_z,34.192,'',True)
    g=f.offset(-.02,2.841)
    cutround(g,1.377,1.193,29.714,33.193,35.093,'Stuart',-.567,1.049)
    arch(g,1.377,33.192,1.199,.174,.223,'Ashlar',.902,17,True,-.043)
    g.b('Gilt',1.408,.218,34.853,2.898,.211,.433,TRIM)
    g.b('Highland',1.408,.335,34.854,2.876,.092,.377,TRIM)
    g.txt('Deacon’s  House  Café',1.408,34.86,.389,.262,'Gilt','Italic',2.664,.004)
    g.b('Highland',1.408,.243,34.576,.813,.166,.196,TRIM)
    g.txt('B R O D I E ’ S',1.408,34.565,.339,.093,'Gilt','Roman',.718,.003)
    for u in [.109,2.695]:
        basket(f,u,34.064,2,.639)
    f.b('Whinstone',4.436,.0,32.616,3.336,.292,5.13,WALL)
    f.b('Indigo',3.424,.184,32.941,1.053,.139,1.618,IRON)
    for j,txt in enumerate(['Deacon’s House','Café','H O M E M A D E','SOUP      •      SCONE','BREAKFAST','TEA   &   COFFEE']):
        f.txt(txt,3.424,33.581-.207*j,.26,.122 if j<2 else .073,'Cream','Italic'if j<2 else 'Roman',.981)
    door(f,5.109,31.686,1.324,2.406,'Wood','Band',False)
    steps_to(f,5.109,31.688,1.891,.138,1)
    g=f.offset(6.183,L)
    traders(g,[('ROYAL  MILE  FACTORY  OUTLET','Wood','cloth')],35.086,southwalk)
    for j in range(4):spot(g,.532+j*1.31,35.047)
    q=Frame(a.p(a.L,-1.264),a.p(a.L,1.264))
    shopfront(q,30.946,34.267,'DEACON’S HOUSE','Oxide green','Gilt','cafe',0,True,False,False,2)
    wall_lamp(q,.13,33.378)
    for j in range(3):
        u=2.73*j+1.323
        spindle('Brass',*a.p(u),[(33.803,.061),(34.11,.022)],8,key=IRON)
        for k in range(5):
            dx,dy=list(circle(5))[k]
            p=a.p(u+.23*dx,.23*dy)
            tube('Gilt',a.p(u,0,33.824),xyz(p,33.814),.013,6,key=IRON)
            ball('Mantle light',xyz(p,33.939),(.036,.036,.092),7,IRON)
        light('Chandelier',a.p(u,0.,33.704),(1.,.662,.291),26.,.219)
    g=fs[7]
    g.pane('Rubble',0,g.L,24.331,41.769,0.,WALL)
    for j in range(3):
        window(g,7.402,33.363+j*2.638,1.014,1.704,'Sash B','Band',2,0,1,False)
    for x in [1.303,g.L-.207]:pipework(g,x,30.743,41.72)
    door(g,9.221,30.917,1.144,2.184,'Wood','Band',False)
    # Half-round stair hangs above the close on three supporting rings.
    x,y=g.p(6.401,-.448)
    spindle('Whinstone',x,y,[(34.60,.253),(34.86,.941),(35.116,.937),(35.201,1.103),
                             (35.407,1.141),(35.583,1.197),(42.018,1.257)],16,key=WALL)
    for z in [35.32,35.574,41.757]:spindle('Band',x,y,[(z-.094,1.223),(z+.035,1.256)],16,key=TRIM)
    for z in (36.243,39.465):window(g.offset(0,g.L,.782),6.419,z,.458,.712,'Sash B','Sill',2,0,1,False)
    cone(x,y,41.967,1.301,2.349,'Blue slate',16)
    group(H+'/13  Brodie’s Close/02  Harled end')
    g=backing(288781235,[3],30.667,46.392,50.1,'Lime harl',False,[2,4,5,6,8],[1])[3]
    t=34.821;u=g.L*.5
    pierce(g,[(x,t+.722+3.67*j,1.026,2.212 if j<2 else 1.884)
           for j in range(3) for x in [1.09,2.694,4.278]],t,46.013,'Lime harl',2,'Sash','Slate paint',3,0)
    gable(g,u,45.981,g.L+.07,4.774,'Lime harl',.612,'peak',.079,'Slate paint')
    pitch(g,46.004,8.338,4.031,'Roof','Lime harl')
    for x in [1.721,3.713]:window(g.offset(0,g.L,.127),x,46.312,1.017,1.781,'Sash B','Slate paint',3,0,1,False)
    g.b('Slate paint',u,.301,48.48,2.286,.639,.226,TRIM)
    traders(g,[('R O Y A L    M I L E    C A S H M E R E','Charcoal','cloth')],34.883,southwalk)
    g=backing(288781240,[1],30.942,48.368,52.407,'Door stone',True,[0,2,3])[1]
    facade(g,33.691,48.387,'Stuart',[(34.78+3.326*j,.701,1.46)for j in range(4)],1,1,'Sash B','Band',1,2)
    g.pane('Base',0,g.L,28.92,33.832,0,WALL)
    door(g,.718,31.101,.946,2.335,'Door','Sill',False)

def south():
    south_steps()
    group(H+'/11  The south ranges/00  Johnston’s Close')
    johnston()
    stewart_row()
    riddle_yard()
    archive_front()
    cafe_close()
def build():
    inner();south();fishers()
    world.status()


def fishers():
    group(H+'/14  Fisher’s Close/01  Tall slips of sky')
    # A compressed stair tower projects from the six-storey tenement at the top of the yard.
    fs=backing(288781237,[3,4,5,6,7,8,9],30.581,51.594,54.319,'Stuart',False,[0,1],[2])
    g=fs[3]
    facade(g,27.343,51.598,'Ashlar',[(32.768+3.431*k,1.118,1.897) for k in range(5)],3,2,'Sash','Dressed',1,2)
    pipework(g,.172,30.497,51.618,.14,.062)
    for j in range(3):
        x=(j+.5)*g.L/3.
        for k in range(4):
            g.b('Iron',x-.373+k*.252,.053,33.662,.033,.056,1.903,IRON)
        for h in [33.573,34.171]:g.b('Iron',x,.067,h,1.124,.041,.039,IRON)
    for j in (4,5,6,7,8,9):
        q=fs[j]
        if j in [5,6,9]:
            n=5
            cuts=[(q.L*.5,33.631+3.467*k+(1.37 if j==5 else 0.),.722 if j!=6 else .862,1.329) for k in range(n)]
            pierce(q,cuts,28.774,51.611,'Royal',2,'Sash','Dressed',2,0,.067)
            ledge(q,51.453,'Sill',.193,.258)
        else:q.pane('Stuart',0,q.L,28.623,51.622,0,WALL)
    x,y=-169.613,-164.713
    cone(x,y,51.568,1.998,3.721,'Blue slate',10)
    for a,b in [((-168.727,-173.697),(-169.125,-173.727)),
                ((-166.808,-174.184),(-165.762,-174.423))]:
        r=Frame(a,b)
        r.pane('Rubble',0,r.L,25.664,41.816,.0,WALL)
    # One boundary is a ruined return, capped in regular grey schist and repaired in red brick.
    g=Frame((-165.183,-184.457),(-165.838,-174.369))
    g=Frame(g.p(g.L),g.p(0))
    g.pane('Rubble',0,g.L,23.432,34.602,0.,WALL)
    g.b('Close',g.L*.5,-.316,33.742,g.L,.624,1.813,WALL)
    ledge(g,34.722,'Coping',.197,.291)
    for j in range(7):
        a=2.693+.649*j
        for i in range(5):
            g.b('Brick' if rng.random()<.62 else 'Base',a+.14*(i%2),.018,31.218+i*.134,.618,.176,.124,TRIM)
    door(g,g.L-1.366,29.578,1.262,2.236,'Sash black','Sill',False)
    pipework(g,g.L-2.519,29.094,34.74,.083,.06,'Pipe')
    # Scattered weeds clinging to the coping.
    for k in range(11):
        x=.37+(k+.31)*(g.L-.82)/11.
        size=rng.uniform(.27,.59)
        copygroup(LIB+'Trailing ivy',g.p(x,.093,34.827),g.a,(size,size,size))
    wall_lamp(g,.481,33.193,.52,.581)
    wall_lamp(g,g.L-1.423,32.301,.492,.438)
    light('Lantern at the repaired wall',g.p(1.016,.768,32.728),(1.,.681,.387),88.,.341)
    light('Light on the step',g.p(g.L-1.63,.647,31.923),(1.,.703,.43),44.,.247)
    q=measured(286632968)[4]
    for j in range(4):
        u=(j+.5)*q.L/4
        for v in (-.432,-.142,.142,.432):
            q.b('Iron',u+v,.074,33.204,.034,.037,2.052,IRON)
        for h in [32.671,33.761]:q.b('Iron',u,.087,h,1.113,.043,.041,IRON)
    # The stone passage under the library hall is wide enough for a cart.
    group(H+'/14  Fisher’s Close/02  Under Victoria Hall')
    from terrace import edge
    front=edge(16,18)
    start=(-166.781,-184.369)
    end=front.p(front.L-1.656,-.172)
    axis=Frame(start,end)
    width=2.303
    for a in [-1.,1.]:
        u=axis.offset(0,axis.L,a*width*.5)
        if a>0:u=Frame(u.p(u.L),u.p(0))
        u.b('Smoke' if a<0 else 'Stuart',u.L*.5,-.182,29.481,u.L,.383,5.787,WALL)
        u.b('Damp',u.L*.5,-.044,27.947,u.L,.166,1.471,TRIM)
        # The bottom course follows the paving. Rings of cable bundle sag between the clamps.
        beam('Band',u.p(.0,.033,fisher_z(*u.p(.0))+.236),u.p(u.L,.033,fisher_z(*u.p(u.L))+.236),.09,.153,TRIM)
        if a==1:
            for d in [0.,.039,.082]:
                pipe('Iron dark',[u.p(t,.066+d,31.457-.112*abs(sin(t*1.614)))for t in np.arange(0,u.L,.162)],.013,6,IRON)
            for v in [2.126,5.633,8.974]:
                q=fisher_z(*u.p(v)) +2.472
                u.b('Iron',v,.028,q,.749,.109,.12,IRON)
                u.b('Mantle light',v,.092,q,.626,.121,.078,IRON)
                light('Bulkhead',u.p(v,.235,q-.074),(.892,.908,1.),38.,.214)
        else:
            for x in [3.036,6.82]:
                u.b('Soot',x,.015,30.761,.651,.174,1.221,TRIM)
                u.ring('Coping',x,30.761,.111,.741,1.337,.129,.173,TRIM)
                for k in range(3):u.b('Iron',x-.164+.164*k,.133,30.778,.028,.03,.997,IRON)
            pipe('Pipe',[u.p(1.622,.059,32.022),u.p(1.653,.078,30.712),
                         u.p(2.119,.074,30.051),u.p(2.121,.061,28.772)],.071,9,PIPE)
            for k in range(5):
                tube('Gunmetal',u.p(4.261+k*1.218,-.068,30.736),u.p(4.261+k*1.218,.133,30.736),.091,12,key=IRON)
    t=31.947
    axis.b('Soffit',axis.L*.5,0.,t+.176,axis.L+.113,width+.28,.363,WALL)
    for j in range(6):
        axis.b('Iron',.187+j*2.034,0.,t-.079,.193,width+.133,.193,IRON)
    # A defined paving course does not rely on the ground model under the chapel.
    group(H+'/14  Fisher’s Close/03  Water table')
    f=Polygon([(-169.997,-160.904),(-166.281,-161.338),(-165.612,-174.115),(-164.716,-184.417),
               (-164.9,-195.743),(-167.769,-195.592),(-168.983,-184.563),(-169.672,-173.611)])
    paving(f,'Flag B',fisher_z,.331,k='Base flags',side=True)
    def centre(y):
        return sample([(-196.,-166.35),(-184.458,-166.78),(-176.,-167.3),(-169.,-167.768),(-166.5,-167.62),
                       (-165.184,-167.239),(-163.894,-167.377),(-162.68,-167.611),(-161.743,-167.879)],y)
    for j in range(53):
        y0=-161.69-j*.636
        def p(y,s):
            a=centre(y)+s*.654
            return a,y,fisher_z(a,y)+.018
        for k in (-1,1):
            pts=[p(y,s)for y,s in [(y0-.003,k),(y0-.633,k),(y0-.633,0),(y0-.003,0)]]
            if k>0:pts.reverse()
            m=rng.choice(['Flag B','Flag','Flag C','Granite'])
            face(m,pts,key='York slabs')
            ribbon(m,[add(p,(0,0,-.033))for p in pts],pts,True,key='York slabs')
    for y in [-167.241,-177.127,-186.596]:
        a=centre(y)-.298
        box('Iron',a,y,fisher_z(a,y)+.013,.298,.398,.034,.072,IRON)
        for i in range(7):box('Cast',a,y-.181+i*.051,fisher_z(a,y)+.044,.244,.023,.021,.072,IRON)

