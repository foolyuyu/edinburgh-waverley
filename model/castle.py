"""Upper end of the west walk. The bridge, gate vault, eastern curtain
and Crown Square skyline all share the survey frame with the lower city.
Behind the public threshold the court is built for exterior sight lines.
"""
from castlefront import *
from hillplan import line as alignment
T='26  Castle Rock'
M='Castle stone';R='Castle rubble';D='Castle dressing';H='Gatehouse red'
# Normal points down the crossing. Station 0 on the bridge is the eastern abutment.
crossing=Frame(*outline(4301293));U=crossing.L
portal=frame_at(*crossing.p(U),crossing.a-pi*.5,30.)
sites={41294347,41299975,41299983,41299984,41299985,41299987,41299992,41303926,53532866,53532873,
    53532876,290611982,305011963,305011965,446654897,467503844,467503845,467503846,511343921}

def soldier(f,x,b,d=.48,S=1.,cloak=False):
    """A patinated civic figure on a stone plinth, hands folded across robes."""
    shade='Patinated bronze';dark='Bronze';verd='Oxidised green'
    def pt(u,v,z):return f.p(x+S*u,d+S*v,b+S*z)
    def form(m,u,v,z,r,n=11):
        ball(m,pt(u,v,z),tuple(q*S for q in r),n,ORN)
    def rod(m,p,q,r,r1=None):tube(m,pt(*p),pt(*q),r*S,10,(r1 if r1 else r)*S,key=ORN,smooth=True)
    for s in (-1,1):
        a=.129*s
        form(dark,a,.071,.058,(.087,.177,.072));rod(shade,(a,0,.068),(a*1.116,.03,.572),.056,.092)
        rod(dark,(a*1.116,.03,.565),(a,.0,.923),.089,.128)
        form(shade,a,.062,.526,(.091,.066,.122))
    body=[]
    for z,w,r,v in [(.578,.312,.209,.003),(.599,.318,.208,.003),(.864,.253,.179,0),(.999,.226,.139,0),
                    (1.042,.204,.16,0),(1.296,.264,.171,.011),(1.429,.288,.143,.0),(1.504,.221,.131,0),(1.54,.138,.112,0)]:
        q=[pt(w*a*(1+.046*sin(i*2.6)),v+r*c*(1+.072*sin(i*2.6)),z+.018*cos(5*i))for i,(a,c)in enumerate(circle(28))]
        if body:ribbon(shade,body,q,True,True,ORN)
        body=q
    form(dark,.0,.0,.976,(.261,.179,.039))
    f.b('Bronze',x,d+.184*S,b+.989*S,.136*S,.035*S,.091*S,ORN)
    for side in (-1,1):
        u=.271*side
        form(shade,u,-.027,1.39,(.109,.168,.104))
        rod(shade,(u,.0,1.398),(u*1.173,.055,1.068),.084,.065)
        form(dark,u*1.163,.055,1.068,(.076,.069,.08))
        rod(shade,(u*1.158,.067,1.078),(.066*side,.193,1.137+.056*side),.071,.044)
        form(shade,.046*side,.192,1.136+.064*side,(.071,.049,.052))
        for j in range(4):rod(dark,(.092*side,.222,1.092+.017*j+.066*side),(.023*side,.224,1.101+.017*j+.066*side),.009)
    rod(dark,(0.,.0,1.485),(0.,.014,1.624),.104,.092)
    form(shade,.0,.025,1.665,(.117,.137,.154),16)
    form(dark,-.002,.012,1.739,(.129,.145,.119))
    form(shade,0.,.138,1.658,(.023,.041,.036))
    form(dark,0.,.112,1.591,(.064,.041,.062))
    for sign in (-1,1):
        rod(dark,(.003*sign,.143,1.696),(.083*sign,.125,1.707),.014,.01)
        form(dark,.05*sign,.139,1.681,(.021,.009,.009))
        for j in range(5):rod(shade,(.114*sign,.085-j*.043,1.731),(.139*sign,.079-j*.046,1.527),.031,.009)
    for j in range(13):
        a=j*pi/12
        rod(dark,(.249*cos(a),-.039-.098*sin(a),1.421),(.374*cos(a),-.024-.247*sin(a),.164+.231*int(cloak)+.037*sin(a*8)),.036,.058)
    for j in range(9):rod(shade,(.182*cos(pi*j/8),.134*sin(pi*j/8),.931),(.299*cos(pi*j/8),.193*sin(pi*j/8),.593),.011,.018)

def escutcheon(f,x,z,d):
    # Carved jambs with recessed side lights and a crowned lion shield above the arch.
    f.b('Belfry stone',x,d+.034,z,3.016,.166,2.136,ORN)
    for u in (-1.102,1.102):
        f.ring(D,x+u,z,d+.147,.598,1.817,.107,.187,ORN)
        f.b('Cavity',x+u,d+.144,z,.387,.068,1.377,ORN)
        arch(f,x+u,z+.498,.188,.105,d+.265,D,1.,11,False,d+.102)
    for k in range(3):
        f.ring(H if k==0 else D,x,z,d+.093+k*.077,3.834-.314*k,2.868-.283*k,.158,.281,ORN)
    for u in [-1.94,-.713,.713,1.94]:pilaster(f.offset(0.,f.L,d+.188),x+u,z-1.312,z+1.416,.137,.191,D)
    sm=[(-.571,.337),(.571,.337),(.528,-.317),(.413,-.554),(.237,-.709),(0.,-.796),(-.237,-.709),(-.413,-.554),(-.528,-.317)]
    for i,(a,m)in enumerate([(1.,'Gilt'),(.932,'Carmine'),(.86,'Gilt'),(.782,'Red'),(.721,'Gold')]):
        f.panel(m,[(x+u*a,z+v*a)for u,v in sm],d+.197+i*.021,d+.234+i*.021,ORN)
    def relief(points,r,m='Carmine'):
        pipe(m,[f.p(x+u,d+.335,z+v)for u,v in points],r,7,ORN)
    relief([(.121,-.31),(.022,-.252),(-.101,-.012),(-.043,.061)],.096)
    for u,v in [(-.063,.124),(-.156,.119),(-.103,.168)]:ball('Carmine',f.p(x+u,d+.348,z+v),.062,8,ORN)
    for curve in [[(-.081,.021),(-.201,-.02),(-.341,.136)],[(-.064,-.069),(-.283,-.196),(-.351,-.083)],
                  [(.079,-.233),(-.151,-.314),(-.201,-.486),(-.291,-.432)],[(.113,-.268),(.206,-.402),(.078,-.516)],
                  [(.159,-.251),(.332,-.116),(.209,.092),(.281,.219),(.376,.141)]]:relief(curve,.036)
    for j in [-2,-1,0,1,2]:
        a=j*.133
        relief([(a,.477),(a*1.281,.663+.053*(j%2)),(.0,.879)],.043,'Gilt')
        ball('Gilt',f.p(x+a*1.34,d+.352,z+.704+.048*(j%2)),.063,8,ORN)
    f.b('Gold',x,d+.343,z+.454,.726,.117,.086,ORN)
    finial(f.p(x,d+.336,z+.831),.313,'Gilt')
    f.b('Saltire',x,d+.364,z-1.456,3.092,.114,.297,ORN)
    f.txt('NEMO ME IMPUNE LACESSIT',x,z-1.452,d+.426,.169,'Gilt','Roman',2.931,.009)

def niche(f,x,b,left):
    f.b('Belfry stone',x,.024,b+1.586,1.439,.16,3.528,TRIM)
    for s in (-1.,1.):
        f.b('Band',x+s*.736,.119,b+1.717,.206,.35,3.537,TRIM)
        for v in [-.043,.04]:f.cyl(D,x+s*.716+v,.266,b+.196,b+3.281,.054,7,ORN)
    for t,w,k in [(-.081,1.26,.279),(.071,1.491,.126),(.178,1.239,.103)]:f.b('Bronze',x,.254,b+t,w,.737,k,ORN)
    soldier(f,x,b+.234,.391,1.431,left)
    h=b+3.261
    f.panel('Bronze',[(x-.786,h-.286),(x+.786,h-.286),(x+.771,h+.228),(x,h+.709),(x-.771,h+.228)],.062,.661,ORN)
    for s in (-1,1):
        f.line('Iron',x,h+.791,x+s*.826,h+.22,.354,.823,.088,ORN)
        for j in range(4):
            a=x+s*(.11+.199*j)
            finial(f.p(a,.681,h-.172),.314+.062*(j%2),'Patinated bronze')
            ball('Patinated bronze',f.p(a,.653,h+.044),.117,9,ORN)
    for i in range(3):
        for j in (-1.,1.):
            a=x+.266*(i-1)
            f.line('Bronze',a,h-.132,a+j*.141,h-.479,.613,.142,.091,ORN)
    f.txt('ROBERT BRUCE' if left else 'WILLIAM WALLACE',x,b-.022,.643,.094,'Gold','Roman',1.127)

def gate():
    group(T+'/02  Gatehouse · vaulted entrance')
    f=portal;x=15.;b=51.134;spring=54.426;r=2.354
    cutround(f,x,r,39.817,spring,60.967,M,-10.137,n=32)
    # Build up the profile over the lower wings and close the returns.
    for q in (-1,1):
        w=7.816 if q<0 else 7.021
        u=x+q*w
        g=f.offset(min(x,u),max(x,u))
        g.pane(D,0.,w,60.965,63.537,0.,WALL)
        for z,hh,d in [(60.926,.236,.211),(61.123,.148,.282),(63.124,.279,.255),(63.461,.207,.369)]:ledge(g,z,D,d,hh)
        for v in np.arange(.67,w-.46,1.477):
            g.b('Gatehouse red',v,.212,61.812,.266,.458,1.208,TRIM)
            g.b(D,v,.293,61.425,.274,.529,.193,TRIM)
        # Lower wings meet the curtain walls at differing heights.
        h=f.offset(0.,x-w) if q<0 else f.offset(x+w,f.L)
        h.b(M,h.L*.5,-5.041,51.272,h.L,10.108,19.267,WALL)
        pitch(h,60.805,10.431,2.841,'Blue slate',M,True)
        ledge(h,60.763,H,.252,.334)
        for v in [h.L*.328,h.L*.671]:
            h.b('Shadow',v,.082,55.011,.234,.147,1.594,GLASS)
            h.ring(D,v,55.011,.154,.545,1.983,.163,.136,TRIM)
        g.b(M,w*.5,-5.052,62.147,w,10.121,2.789,WALL)
        g.b('Roof',w*.5,-5.067,63.548,w+.133,10.439,.226,ROOF)
        roundtower(*f.p(u,-.392),61.603,63.678,1.088,H,D,0,22,True)
        g1=frame_at(*f.p(u,.697),f.a,1.402)
        g1.b('Cavity',.694,.021,62.677,.192,.058,.716,ORN)
        flag(f,u,-.547,63.684,5.161,1.147)
        niche(f,x+q*4.279,51.512,q<0)
        for z,d in ((52.43,.364),(53.78,.23)):
            f.b(D,x+q*2.853,.093,z,.967,d,1.553,TRIM)
    gable(f,x,63.462,6.716,3.111,M,.656,'step',.243,D)
    pitch(f.offset(x-3.289,x+3.297,-.42),63.559,9.211,2.221,'Blue slate',M,True)
    for u in [4.318,25.761]:chimney(*f.p(u,-5.22),62.814,f.a,1.203,1.161,2.246,2,M)
    f.cyl('Salt white',x,.322,63.591,70.311,.056,9,IRON)
    finial(f.p(x,.317,70.311),.331,'Gilt')
    for a,c in [(0.,x-2.291),(x+2.291,f.L)]:
        ledge(f,58.126,D,.216,.168,a,c,2)
        for u in np.arange(a+.371,c,.796):
            f.b(D,u,.133,57.864,.398,.412,.41,TRIM)
            f.b(H,u,.125,57.648,.221,.278,.141,TRIM)
    for u in np.arange(6.311,22.411,1.526):
        if abs(u-x)<2:continue
        f.b('Castle rubble',u,.278,61.529,.224,.728,.322,ORN)
        f.b('Shadow',u,.647,61.594,.094,.046,.107,ORN)
    for rad,w,d,m in [(r,.123,.273,D),(r+.128,.228,.411,'Band'),(r+.361,.199,.223,M),(r+.561,.089,.202,D),
                       (r+.657,.173,.321,D),(r+.831,.054,.386,'Pale ashlar')]:
        arch(f,x,spring,rad,w,d,m,1.,31,False,-.136,True)
        for side in (-1,1):
            for t in np.linspace(b-.184,spring,8,endpoint=False):
                ht=(spring-b+.184)/8.
                f.b(m,x+side*(rad+w*.5),d*.5-.031,t+ht*.5,w,d+.084,ht-.012,TRIM)
    escutcheon(f,x,59.599,.151)
    for t in (1.184,4.441,7.942,9.976):
        g=f.offset(0,f.L,-t)
        arch(g,x,spring,r-.17,.229,.214,'Castle dressing',1.,22,False,-.192,True)
        for q in (-1.,1.):
            g.b(D,x+q*(r-.028),.0,52.704,.283,.458,3.713,TRIM)
            g.b('Pale ashlar',x+q*(r-.085),.0,spring,.33,.717,.267,TRIM)
        light('Door vault',g.p(x,.0,56.278),(1.,.613,.307),42,.417)
    for q in (-1,1):
        for i in range(15):
            t=1.542+i*.173
            f.b('Wood' if i%4 else 'Wood B',x+q*2.214,-t,53.524,.152,.163,4.218,SHOP)
        for z in (52.119,53.179,55.029):
            f.b('Iron dark',x+q*2.126,-2.742,z,.094,2.69,.162,IRON)
            for t in np.arange(1.687,4.096,.309):ball('Bronze',f.p(x+q*2.073,-t,z),.047,7,IRON)
    wall_lamp(f,8.254,54.321,.644,.632);wall_lamp(f,21.729,54.321,.644,.632)

def deck():
    group(T+'/03  Dry ditch and the arched bridge')
    g=crossing
    def v(u,a,h=.0):
        p=g.p(u,a)
        return xyz(p,parade(*p)+h)
    # Taper into the paving on the east, emerging onto rough setts at the west.
    for a,b,mat in [(-2.194,-1.018,'Walk'),(-1.018,-.886,'Band'),(-.886,.886,'Setts'),(.886,1.018,'Band'),(1.018,2.194,'Walk')]:
        for u,t in pairs(list(np.linspace(-2.371,25.671,109))):
            face(mat,[v(u,b,.018),v(t,b,.018),v(t,a,.018),v(u,a,.018)],key='Deck')
    for s in [-1.,1.]:
        a,b=[g.p(u,2.321*s)for u in ((0,U+.2) if s==1 else (U+.2,0))]
        f=Frame(a,b);w=f.L/3
        for i in range(3):
            q=f.offset(i*w,(i+1)*w)
            z=parade(*q.p(w*.5))-1.488
            cutround(q,w*.5,w*.379,39.83,z-1.715,z+.394,M,-2.331,1.736)
            arch(q,w*.5,z-1.715,w*.379,.277,.12,D,1.,19,False)
        for u,t in pairs(list(np.linspace(-.422,U+.179,17))):
            beam(R,v(u,2.253*s,-.972),v(t,2.253*s,-.972),.412,2.229,TRIM)
            beam(M,v(u,2.253*s,.442),v(t,2.253*s,.442),.455,.893,WALL)
            beam('Band',v(u+.006,2.253*s,.947),v(t-.006,2.253*s,.947),.553,.167,TRIM)
        for u,t in pairs(list(np.linspace(-.49,U+.133,29))):
            beam('Iron',v(u,2.34*s,.903),v(t,2.34*s,.903),.094,.036,IRON)
        for u in (12.193,12.397,12.66):
            box('Iron',*v(u,1.953*s,.674),.106,.113,1.326,g.a,IRON)
        beam('Iron',v(11.836,1.954*s,1.294),v(14.396,1.954*s,1.294),.077,.086,IRON)
    f=portal
    for q in (-1.,1.):
        for i in range(11):
            u=15.+q*(2.511+i*.957);z=50.775
            f.b(M,u,-2.142,46.018,.981,4.429,9.587,WALL)
    paving(Polygon([(-514.1,-149.21),(-525.197,-148.787),(-525.802,-133.715),(-539.637,-116.467),(-532.337,-110.884),(-520.432,-114.914),(-512.961,-121.286),(-513.838,-129.311)]),
           'Setts',lambda x,y:parade(x,y)+max(0.,y+133.)*.094-.031,1.113,k='Outer landing',side=True)

def crest(f,top,material=R,batten=False):
    # Individual copings, corbels and alternate stretches of open parapet.
    f.pane(material,0,f.L,30.218,top,0.,WALL)
    f.b(material,f.L*.5,-.582,top-4.762,f.L+.489,1.251,9.426,WALL)
    if batten:
        capwall(f,top-.127,.689,2.532,material,'Weather')
    ledge(f,top,'Weather',.249,.198,-.144,f.L+.144,1)
    if f.L>2.513:
        for t in np.arange(.748,f.L-.31,1.81):
            f.b('Castle stone',t,.096,top-.424,.296,.413,.571,TRIM)
            f.b('Weather',t,.109,top-.754,.236,.28,.146,TRIM)

def curtain():
    group(T+'/04  Eastern curtain and half-moon parapet')
    arc=[tuple(hs['points'][str(k)][0])for k in range(12571369820,12571369836)]
    ps=[(-551.112,-165.015)]+arc[::-1]+[(-568.516,-89.258),(-578.09,-82.834),(-603.116,-79.109),(-623.199,-91.768),(-631.646,-148.546),(-618.414,-175.921),(-576.072,-186.239),(-551.872,-181.132)]
    ps=polyps(orient(Polygon(ps).buffer(0)))
    triangulated(R,Polygon(ps),71.251,WALL)
    for a,b in cycle(ps):
        f=Frame(a,b);L=f.L
        if L<.048:continue
        if max(a[0],b[0])> -562 and max(a[1],b[1])>-167:
            n=max(1,round(L/1.968));top=74.461 if a[1]>-128 else 75.316
            for k in range(n):
                g=f.offset(k*L/n,(k+1)*L/n)
                g.b(M,g.L*.5,-.849,(top+34.545)*.5,g.L+.443,1.736,top-34.545,WALL)
                for h,d,s in [(top,.208,.221),(top-.246,.118,.226),(69.22,.114,.226),(64.677,.151,.237),(59.932,.113,.219)]:
                    g.b('Weather',g.L*.5,.039,h,g.L+.145,d,s,TRIM)
            if L>3:
                f.b('Belfry stone',L*.5,.069,top-.697,1.091,.124,1.087,TRIM)
                f.b('Cavity',L*.5,.138,top-.609,.661,.051,.831,TRIM)
                f.b(D,L*.5,.146,top-1.287,1.16,.362,.187,TRIM)
        else:
            # Keep the palace windows clear where the south facade forms the scarp.
            if max(a[1],b[1])< -164 and min(a[0],b[0])> -581:continue
            crest(f,72.285,M,True)
    for k in (3,8):
        x,y=arc[k]
        roundtower(x,y,73.152,76.119,.954,R,'Weather',1.276,16,True)
    for pairs0,t in [([(-557.21,-190.21),(-546.171,-179.138),(-537.31,-166.116),(-517.711,-166.965),(-505.233,-161.993),(-504.977,-148.619)],54.869),
        ([(-504.184,-124.497),(-503.947,-114.069),(-520.324,-104.961),(-543.336,-93.197),(-562.021,-74.22)],57.321),
        ([(-562.732,-76.114),(-579.411,-53.378),(-601.333,-45.515),(-621.04,-28.427),(-658.781,-44.884),(-688.441,-64.893),(-700.742,-97.023)],54.291),
        ([(-694.327,-106.582),(-664.413,-162.288),(-643.737,-174.492),(-612.07,-182.441)],58.381),
        ([(-525.167,-151.831),(-525.724,-130.031),(-537.226,-113.455),(-563.482,-90.421)],61.36)]:
        for a,b in pairs(pairs0):
            f=Frame(a,b);crest(f,t,M,t>60.)
            if t>60.:
                for u in np.arange(2.,f.L,5.2):
                    f.b('Shadow',u,.124,t-2.377,.371,.177,1.834,GLASS)
                    f.ring('Castle dressing',u,t-2.377,.18,.597,2.093,.134,.177,TRIM)
    # Low return facing the ditch. The warm wash only enters the court.
    for a,b in [((-507.331,-151.367),(-495.172,-166.213)),((-495.172,-166.213),(-481.945,-162.034)),((-504.11,-122.18),(-482.011,-114.873))]:
        f=Frame(a,b);crest(f,53.991,M)
    for p in [(-518.686,-138.138),(-520.891,-123.282),(-514.801,-118.917)]:
        from makars import post
        post(*p,parade(*p)+max(0.,p[1]+133.)*.094-.027,4.917)
    f=Frame((-525.733,-139.067),(-525.98,-129.978))
    cutround(f,f.L*.54,1.861,50.232,56.821,61.348,R,-2.09)
    arch(f,f.L*.54,56.821,1.861,.383,.218,D)
    f.b('Wood',f.L*.54,-.061,55.016,3.692,.182,5.621,SHOP)
    f.b('Belfry stone',f.L*.54,-.407,57.052,3.713,.147,3.415,SHOP)
    for u in (2.413,7.479):wall_lamp(f,u,56.216)

def keep(i,b,e,t,mat=M,style=0,capped=False):
    ps=parcel(i,.32);fs=edges(i,.32)
    triangulated('Roof',ps,e-.014,ROOF)
    for f in fs:
        if f.L<=2.57:
            f.pane(mat,0,f.L,b,e,0.,WALL)
            continue
        n=max(1,round(f.L/3.242))
        rows=[(z,.963,1.863)for z in np.arange(e-3.03,max(e-18.2,b+1.34),-4.161)]
        facade(f,b,e,mat,rows,n,2,'Sash B','Castle dressing',1,3,.049)
        ledge(f,e-.168,'Band',.213,.294)
        if capped:capwall(f,e,.693,2.681,mat,'Weather')
        if f.L>6.529:
            for u in [.43,f.L-.43]:pipework(f,u,max(e-14.44,b+1.46),e,.131,.068,'Pipe')
    f=max(fs,key=lambda g:g.L)
    if t>e and i not in (290611982,511343921,41294347):
        pitch(f,e-.058,min(16.141,ps.area/f.L),t-e,'Blue slate',mat,i not in (467503846,41299987))
        for x in np.arange(1.317,f.L,9.419):
            chimney(*f.p(x,-min(6.717,ps.area/f.L*.53)),t-2.412,f.a,.872,.887,2.676,2,mat,0)

def keepers():
    group(T+'/05  Crown Square · palace and memorial')
    for i,b,e,t,mat,capped in [(290611982,35.,82.816,85.317,M,1),(511343921,69.662,83.411,90.132,R,1),
        (467503846,37.,79.524,84.372,M,0),(467503845,37.,77.866,82.823,R,0),(41299985,71.017,78.216,81.171,D,0),
        (41299987,51.111,73.392,78.981,M,1),(53532876,36.,59.528,62.671,R,0),
        (41303926,42.091,56.246,57.219,M,0),(305011963,40.041,53.184,53.719,D,0),
        (41294347,28.31,77.847,81.732,R,1),(41299983,49.312,69.43,73.287,M,0),
        (41299975,45.246,57.41,61.275,D,0),(41299984,32.232,57.268,62.138,M,0),
        (446654897,51.272,70.192,74.195,M,0),(53532866,63.911,74.23,75.958,M,0),
        (53532873,62.221,75.341,77.049,M,0),(467503844,51.93,73.63,76.163,R,0)]:
        keep(i,b,e,t,mat,0,capped)
    for f,w,b,t in [(Frame((-561.818,-146.376),(-597.383,-141.623)),14.129,83.206,6.831),
            (Frame((-548.912,-153.866),(-553.491,-186.021)),14.04,82.691,1.839),
            (Frame((-648.611,-147.193),(-674.116,-91.823)),18.566,77.73,2.773)]:
        if f.a<0:f=Frame(f.p(f.L),f.p(0))
        if b>83:f=Frame(f.p(f.L),f.p(0))
        pitch(f,b,w,t,'Blue slate',R,True)
        for j in range(6):
            p=f.p((j+.5)*f.L/6,-w*.5)
            chimney(*p,b+t-.951,f.a,.97,1.061,2.817,2,R,0)
    for y,z in [(-173.423,82.211),(-154.231,83.178)]:
        roundtower(-550.06,y,77.598,z,1.223,M,'Weather',2.212,14,True)
    f=edges(290611982)[13]
    flag(f,5.14,-3.573,82.991,9.377,1.791)
    x,y=-566.736,-163.542
    roundtower(x,y,69.471,92.144,2.663,R,'Weather',0,8)
    for z in [78.183,82.511,86.833,91.037]:
        spindle('Weather',x,y,[(z-.07,2.691),(z+.114,2.81),(z+.244,2.795)],8,key=TRIM)
    for a in np.arange(0,tau,pi/4):
        q=frame_at(x+2.534*sin(a),y-2.534*cos(a),a-pi/8,2.075)
        q.b(R,1.037,-.216,92.513,1.136,.744,.871,TRIM)
    for a in [.387,1.966,3.528,5.112]:
        q=frame_at(x+2.489*sin(a),y-2.489*cos(a),a,2.148)
        tube('Charcoal',q.p(1.074,-.044,85.117),q.p(1.074,.117,85.117),.934,24,key=ORN)
        for u,v in circle(12):
            q.line('Gilt',1.074+.71*u,85.117+.71*v,1.074+.844*u,85.117+.844*v,.164,.042,.043,ORN)
        q.line('Gilt',1.074,85.117,.833,85.679,.189,.046,.076,ORN)
        q.line('Gilt',1.074,85.117,1.398,85.419,.174,.054,.077,ORN)
    flag(frame_at(x,y,1.354,1.),.5,0.,92.089,5.129,1.237)

def parapets():
    group(T+'/06  Esplanade · walls and memorials')
    from makars import post
    # Surveyed indentations in the edges accommodate individual monuments.
    border=outline(4301286)
    def column(m,a,b,h,w,depth):
        beam(m,xyz(a,parade(*a)+h),xyz(b,parade(*b)+h),w,depth,TRIM)
    for i,(a,b)in enumerate(pairs(border)):
        f=Frame(a,b);L=f.L
        x,y=f.p(L*.5)
        if x> -378 or x< -487.727 and -140.103<y<-131.26:continue
        n=max(1,round(L/1.211))
        for j in range(n):
            p,q=[f.p(u*L/n)for u in (j,j+1)]
            column(R,p,q,-3.214,.767,8.232)
            column(M,p,q,.728,.764,.363)
            column('Weather',f.p((j+.007)*L/n),f.p((j+.993)*L/n),.984,.894,.169)
    for a,b in [((-488.328,-131.474),(-489.037,-134.19)),((-490.987,-139.238),(-492.173,-147.81))]:
        column(R,a,b,-3.127,.927,8.079);column('Weather',a,b,.987,1.037,.239)
    for x,y in [(-481.573,-129.21),(-482.013,-144.27),(-455.089,-112.541),(-409.344,-117.391),(-403.613,-166.412),(-447.952,-164.988),(-382.837,-164.316)]:
        post(x,y,parade(x,y)-.073,5.411)
    for suffix,w,h,kind,m in [(687,1.934,3.379,1,D),(688,1.741,2.772,0,M),(693,2.411,4.942,1,H),(694,1.537,.969,0,M),
            (695,2.771,4.974,2,H),(696,2.462,4.574,1,D),(697,1.871,3.04,2,R),(698,2.428,4.723,1,H)]:
        pt,meta=hs['points'][str(5337269000+suffix)];x,y=pt;z=parade(x,y)
        a=pi-.039 if y<-140 else -.143
        g=frame_at(x,y,a,4.163)
        c=g.L*.5
        def block(u,v,s,r=1.,mat=m):g.b(mat,c,0.,z+(u+v)*.5,w*s,w*s*r,v-u,TRIM)
        for b,t,s in [(-.556,.166,1.549),(.166,.336,1.399),(.336,.527,1.283),(.527,.718,1.12),(.718,.819,1.19)]:block(b,t,s)
        block(.79,h,1.);block(h-.173,h+.122,1.117);block(h+.122,h+.279,1.213)
        if h>1.5:
            g.b('Patinated bronze',c,w*.511,z+h*.512+.27,w*.722,.086,h*.434,ORN)
            g.ring('Bronze',c,z+h*.512+.27,w*.529,w*.76,h*.46,.048,.121,ORN)
            title=meta['name'].split(' - ')[0].split(' Memorial')[0]
            g.txt(title.upper(),c,z+h*.558+.374,w*.55,.104,'Gilt','Roman',w*.668,.002)
            for t in range(7):g.b('Bronze',c,w*.54,z+h*.561+.21-.062*t,w*rng.uniform(.284,.589),.042,.014,ORN)
        if kind==2:soldier(g,c,z+h+.25,.023,1.618,True)
        if kind==1:
            spindle(m,x,y,[(z+h+.246,w*.617),(z+h+.544,w*.523),(z+h+3.433,w*.279),(z+h+3.961,.024)],4,key=ORN,offset=a+pi*.25)
            for u in (-1,1):finial(g.p(c+w*.534*u,w*.539,z+h+.267),.671,'Weather')
        if suffix in (693,696,698):
            for side in (1.,-1.):pilaster(g.offset(0,g.L,w*.46),c+side*w*.434,z+.761,z+h-.171,.222,.197,'Band')
    # Furniture beside the shallow abutment. Keep the route open to the portal.
    for i in (-1.,1.):
        for j in range(7):
            p=crossing.p(-.481-j*1.399,2.627*i)
            spindle('Cast',*p,[(parade(*p)+z,r) for z,r in [(-.14,.079),(.0,.172),(.113,.137),(.203,.066),(.851,.058),(.913,.081),(.987,.088)]],10,key=IRON)
            ball('Iron',xyz(p,parade(*p)+1.02),.091,9,IRON)
            if j:
                q=crossing.p(-.481-(j-1)*1.399,2.627*i)
                pipe('Iron',[xyz(along(p,q,t),parade(*along(p,q,t))+.856-.181*sin(t*pi))for t in np.arange(0.,1.01,.125)],.019,5,IRON)

def build():
    rng.seed(1889)
    gate();deck();curtain();keepers();parapets();cragside();world.status()

def cragside():
    from gardens import LIB
    import horizon
    group(T+'/07  Trees and gorse below the rock')
    local=random.Random(1542)
    # Sparse on bare rock, denser by the bottom of the valley and the railway.
    pts=[]
    for cx,cy,sx,sy,count in [(-431,-69,38,17,45),(-501,-49,48,16,54),(-571,-12,41,11,39),
              (-670,34,54,19,68),(-618,-204,29,9,35),(-490,-183,33,5.2,29),(-425,-177,22,3,22)]:
        for j in range(count):
            x=local.gauss(cx,sx);y=local.gauss(cy,sy)
            if x> -374 or x< -700 or -171<y<-102 or y<-229 or y>85:continue
            if y<-171 and (x>-489 and y<-183 or y<-209 and x> -570):continue
            if y<-171 and x< -513 and y>-181:continue
            if y> -101 and x< -540 and y< 5+(x+635)*(-.37):continue
            if y> -101 and x> -405 and y< -84:continue
            z=survey_z(x,y) if y<7 else horizon.height_at(x,y)
            if not np.isfinite(z) or z>37.6:continue
            if any(hypot(x-a,y-b)<4.056 for a,b in pts):continue
            h=local.uniform(5.1,13.527) if z<21.2 else local.uniform(3.86,7.28)
            sp=local.choices(['Park elm','Distant lime','Poplar','Autumn'],[6,5,1,1])[0]
            u=h/12.14
            copygroup(LIB+sp,(x,y,z-.692),local.uniform(0,tau),(u,u*.96,u*1.04),sp+' · crag')
            pts.append((x,y))
    world.prop['West gardens and scarp trees']=len(pts)
    for j in range(95):
        x=local.uniform(-638,-387);y=local.choice([local.uniform(-95,-39),local.uniform(-203,-175)])
        if y< -155 and x>-502 and y< -184:continue
        if y< -155 and x<-519 and y> -187:continue
        if x< -541 and y>-104 and y< -55:continue
        z=survey_z(x,y)
        if not np.isfinite(z) or z>41.6:continue
        for k in range(local.randint(2,5)):
            a,b=x+local.uniform(-2.8,2.8),y+local.uniform(-2.1,2.1)
            h=survey_z(a,b)
            if not np.isfinite(h) or abs(z-h)>1.535:continue
            u=local.uniform(.711,2.229)
            copygroup(LIB+local.choice(['Holly','Privet','Heather']),(a,b,h-.273),local.uniform(0,tau),(u*1.624,u*1.416,u),'Understorey')
