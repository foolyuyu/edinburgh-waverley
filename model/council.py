"""High-level details visible across the railway and from the stair.

The three round openings in the west pavilion are glazed oculi framed by
stone swags. Stacks on the eastern range are linked by a thin iron roof walk.
"""
from gateway import *

def garland(f,x,z,r):
    for s in (-1,1):
        # Laurel spray following a tapering S-curve outside the circular reveal.
        seed=(x+s*1.176,z+1.273)
        def stem(t):
            return (x+s*(.183+1.016*sin(t*2.1)+.073*sin(6.9*t)),z-1.054+t*2.267)
        pts=[f.p(u,.232,v)for u,v in (stem(i/21) for i in range(22))]
        pipe('Band',pts,.072,6,ORN)
        for j in range(15):
            t=j/15+.022
            a,b=stem(t);u,v=stem(t+.059)
            for sign in (-1,1):
                f.panel('Sill' if (j+sign)%5!=0 else 'Band',
                    [(a,b),(a+sign*.088,b+.041),(u+sign*.155,v+.153),(a+sign*.048,b+.138)],.233,.328+.029*sin(j*2.11),ORN)
            if j%2==0:ball('Royal',f.p(a,.302,b),.079,6,ORN)
        ball('Dressed',f.p(*[seed[0],.289,seed[1]]),(.124,.12,.166),8,ORN)
    # Narrow frame and painted cross bars laid into the circular glazing.
    for m,rad,b,d in [('Band',r+.186,.08,.19),('Sill',r+.093,.146,.221),('Coal',r,.218,.231),('Sash',r-.067,.227,.252),('Pane blue',r-.119,.241,.259)]:
        tube(m,f.p(x,b,z),f.p(x,d,z),rad,32,key=ORN)
    f.b('Milk',x,.279,z,(r-.101)*2,.041,.067,TIMBER)
    for u in (-.232,.232):
        f.b('Milk',x+u,.277,z,.052,.044,2*sqrt((r-.1)**2-u*u),TIMBER)
    for ang in (pi/2,pi*1.5):
        x1=x+(r+.103)*cos(ang);z1=z+(r+.103)*sin(ang)
        f.b('Dressed',x1,.237,z1,.367,.318,.261,ORN)
        f.b('Band',x1,.353,z1,.263,.185,.158,ORN)

def urn(f,x,z,h):
    spindle('Pallor',*f.p(x,.263),[(z+u*h,r*h)for u,r in [(0,.247),(.121,.262),(.143,.171),(.312,.096),(.356,.166),(.412,.179),(.438,.238),(.641,.252),(.776,.181),(.812,.138),(.876,.187),(.926,.177),(.973,.069)]],12,key=ORN)
    ball('Band',f.p(x,.263,z+h),(.077*h,.077*h,.099*h),8,ORN)
def parapet(f,a,b,z):
    n=round((b-a)/.378)
    for x in np.linspace(a+.079,b-.079,n):
        spindle('Sill',*f.p(x,.121),[(z+t,r) for t,r in [(0,.14),(.128,.136),(.167,.085),(.284,.121),(.387,.108),(.605,.058),(.641,.077),(.747,.121),(.838,.121)]],8,key=ORN)
    f.b('Sill',(a+b)*.5,.108,z+.871,b-a+.336,.396,.166,ORN)
def statuary(f):
    # Paired stone sentinels at the ends. These are silhouette studies, not scans of the carvings.
    def animal(x,z,s):
        def node(u,v,size,m='Band',d=.22):
            ball(m,f.p(x+s*u,d,z+v),size,9,ORN)
        def link(u,v,a,b,r,t=None,d=.229):
            tube('Band',f.p(x+u*s,d,z+v),f.p(x+a*s,d,z+b),r,8,t,key=ORN,smooth=True)
        f.b('Royal',x,.194,z-.266,1.339,.934,.532,ORN)
        f.b('Band',x,.223,z-.01,1.484,1.077,.132,ORN)
        node(-.132,.46,(.407,.324,.418),'Royal')
        link(-.26,.416,.143,.767,.246,.326)
        node(.224,.838,(.327,.312,.343))
        node(.302,1.214,(.226,.244,.258),'Dressed')
        node(.47,1.196,(.231,.21,.151),'Royal')
        for d in [.074,.409]:
            node(-.24,.179,(.249,.132,.141),'Band',d)
            link(.253,.81,.398,.193,.133,.105,d)
            node(.469,.143,(.172,.129,.11),'Band',d)
            link(.254,1.341,.188,1.59,.081,.024,d)
        for j in range(6):
            a=pi*.45+j*.415
            node(.268+.259*cos(a),1.124+sin(a)*.259,(.108,.262,.153),'Sill')
        pipe('Band',[f.p(x+i*s,.29,z+j)for i,j in [(-.371,.196),(-.568,.351),(-.644,.713),(-.55,.941),(-.417,.812)]],.053,6,ORN)
    for s in [-1,1]:animal(f.L if s<0 else 0,42.449,s)
    for u in [0,1]:parapet(f,.363+u*(f.L-3.084),2.731+u*(f.L-3.084),41.294)
    # Central sculpted shield and flanking scrolls visible above the triangular pediment.
    x=f.L*.5
    f.panel('Band',[(x-.52,44.289),(x-.469,43.711),(x,43.387),(x+.46,43.712),(x+.498,44.289)],-.032,.566,ORN)
    f.b('Dressed',x,.589,43.986,.178,.087,.524,ORN)
    f.b('Dressed',x,.592,44.093,.715,.083,.113,ORN)
    for i in [-1,1]:
        for j in range(5):
            ball('Band',f.p(x+i*(.441+j*.105),.312,43.884-j*.164),(.149,.211,.199),8,ORN)
        urn(f,x+i*1.931,42.853,.696)
    finial(f.p(x,.277,44.204),.582,'Sill')
    # Dentil and rosette courses and corbel springs.
    for z,w,d,n in [(32.154,.13,.416,48),(35.009,.094,.269,58),(40.583,.169,.741,38)]:
        for j in range(n):
            f.b('Sill',(j+.5)*f.L/n,d,z,w,.174,.141,ORN)
    for i in range(3):
        x=f.L*(i+.5)/3
        for s in [-1,1]:
            for j in range(5):
                z=35.92+j*.697
                f.b('Sill',x+s*.952,.12,z,.293,.312,.339,TRIM)
        if i!=1:f.ring('Pallor',x,39.876,.154,1.883,.527,.079,.152,ORN)
        for v in [21.784,25.704,29.228]:
            for j in range(3):
                f.b('Pallor',x+(j-1)*.266,.096,v+2.392,.235,.216,.218 if j!=1 else .323,ORN)
    # Gutter stops and lead collars at the parapet.
    for x in (.772,f.L-.772):
        pipework(f,x,17.647,32.1,.112,.063)
def roofs():
    state=rng.getstate();rng.seed(1846)
    group('03  City Chambers and the closes/09  Roof walk and chimney heads')
    # Transverse stone flues mark the steps in the ridge line.
    for j,x in enumerate([32.024,41.722,49.679,58.34,65.741]):
        y=[-74.057,-74.674,-75.396,-75.216,-73.059][j]
        z=[51.722,51.156,50.723,50.961,50.378][j]
        chimney(x,y,z,pi*.5-.064,4.345,.879,5.739,8 if j<4 else 6,'Stuart')
        for offset in (-.33,.33):
            beam('Flashing',(x+offset,y+4.79,46.681),(x+offset,y+.124,49.671),.295,.146,CHIM)
        for a in (-1,1):
            box('Band',x+.192*a,y+2.133*a,z-1.288,1.036,.331,2.575,-.064,CHIM)
    for a,b in [((31.723,-74.478),(41.681,-75.351)),((41.631,-75.37),(58.395,-76.213)),((58.322,-76.164),(65.854,-74.788))]:
        t=Frame(a,b);t.b('Leaded',t.L*.5,.16,49.176,t.L,1.223,.181,ROOF)
        railing(t,49.25,.918,.526,'Iron dark',.252,0,1.31)
        railing(t,49.25,.919,-.368,'Iron',.327,0,1.78)
    # Additional masts located on the rear range, with short halyards and aerials.
    for x,y,h in [(55.885,-74.336,56.06),(34.755,-74.814,53.436),(61.408,-74.341,53.291),(25.966,-78.149,47.73),(14.362,-73.263,47.13)]:
        b=48.676 if x>30 else 42.113
        spindle('Zinc',x,y,[(b,.082),(b+.614,.069),(h,.045)],8,key=IRON)
        spindle('Brass',x,y,[(h-.096,.073),(h+.038,.073)],7,key=IRON)
        for a in [-1,1]:
            tube('Steel',(x-a*.607,y,b-.14),(x,y,h-.757),.009,4,key=IRON)
    for x,y,z in [(59.109,-74.717,51.55),(28.539,-72.468,44.931),(15.241,-60.332,44.433),(41.031,-76.67,50.426)]:
        spindle('Zinc',x,y,[(z-2.07,.046),(z+2.694,.033)],7,key=IRON)
        for i in range(3):tube('Zinc',(x-.503,y-.174,z+1.658+.227*i),(x+.625,y+.156,z+1.658+.227*i),.027,5,key=IRON)
    for x,y in [(16.694,-61.737),(23.764,-62.52)]:
        chimney(x,y,45.613,pi/2-.069,2.866,1.376,4.46,6,'Stuart')
    for x,y in [(42.712,-78.614),(46.762,-78.97)]:
        f=Frame((x,y),(x+2.219,y-.159))
        slate_panel(f.p(0,0,47.239),f.p(2.138,0,47.239),f.p(2.138,.956,48.365),f.p(0,.956,48.365),'Skylight')
    # Side-on chimney heads, iron pot guards and patchwork roof lights visible from the bridge.
    for j,(x,y,z) in enumerate([(37.242,-76.084,50.087),(45.665,-76.527,50.903),(53.762,-76.12,50.695),(61.408,-74.614,50.481)]):
        chimney(x,y,z,-.047,2.483,.685,3.839,6,'Silver')
        for k in (0,4):
            px=x-1.01+.41*k
            spindle('Soot',px,y,[(z+.112,.154),(z+.554,.143),(z+.598,.169),(z+.624,.17)],8,key=CHIM)
        for s in [-1,1]:
            # Low cast guards set just above the lead flashing.
            beam('Iron',(x-1.393,y+s*.463,z-.542),(x+1.39,y+s*.463,z-.542),.053,.057,CHIM)
    for x,y in [(34.091,-68.829),(38.844,-69.105),(43.553,-69.457),(48.459,-69.732),(53.006,-70.014),(57.479,-70.381),(61.085,-67.813),(63.716,-68.128)]:
        def q(u,t):return (x+u*.793-t*.081,y-1.849-t*1.231-.068*u,47.044+t*.778-.021*u)
        slate_panel(q(0,0),q(1,0),q(1,1),q(0,1),'Skylight')
        for u in (0,.5,1):beam('Flashing',q(u,0),q(u,1),.068,.061,ROOF)
        for v in (0,1):beam('Flashing',q(0,v),q(1,v),.094,.091,ROOF)
    rng.setstate(state)

def roxburgh():
    # Refurbished glazed and copper panels behind the small gabled house on the right of the close.
    f=Frame((-1.245,-62.511),(-13.59,-62.57))
    f.b('Zinc',f.L*.5,.581,30.819,f.L+.006,.089,8.235,WALL)
    for z in [27.131,30.143,33.208]:
        for a,b in [(.121,3.415),(3.778,7.757),(8.136,12.231)]:
            m='Pane pale' if a<4 else 'Pane grey'
            f.b('Black',.5*(a+b),.813,z,b-a+.079,.176,1.962,TRIM)
            f.pane(m,a,b,z-.861,z+.866,.915,GLASS)
            for t in [.333,.666]:f.b('Slate paint',lerp(a,b,t),.948,z,.054,.076,1.789,TIMBER)
            for d in [-1,1]:f.b('Steel',(a+b)*.5,.936,z+.874*d,b-a,.146,.063,TRIM)
    for x in [0,3.608,7.967,f.L]:
        f.b('Slate paint',x,.886,30.899,.216,.297,8.08,WALL)
    ledge(f,34.998,'Zinc',.984,.167)
    t=Frame((7.983,-62.501),(-1.245,-62.511))
    t.panel('Repair',[(0,34.775),(t.L,34.775),(t.L*.5,38.477)],.347,.523,WALL)
    for x in [0,t.L]:t.b('Pallor',x,.106,30.702,.284,.218,8.349,TRIM)
    for j in range(3):
        for z in [26.029,29.091,31.888]:
            x=(j+.5)*t.L/3
            t.b('White',x,-.123,z+.936,.046,.05,1.766,TIMBER)
            t.b('Milk',x,-.102,z+.914,1.254,.058,.063,TIMBER)
