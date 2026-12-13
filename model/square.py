"""The return at West Parliament Square and the receding end of Market Street."""
from shop import *
from council import parapet
from princes import dial
from market import screen
import land
T='04  The Royal Mile'
def column(f,x,d,z,h,r,m='Dressed'):
    spindle(m,*f.p(x,d),[(z+h*t,r*w)for t,w in [(0,1.347),(.029,1.347),(.043,1.088),(.057,1.146),(.077,1.),(.864,.852),(.881,.957),(.912,.924),(.96,1.214),(.982,1.317),(1.,1.326)]],14,key=ORN)
    for u in [-1,1]:
        ball('Band',f.p(x+u*r*1.051,d+.234,z+h*.965),(.113,.133,.141),8,ORN)
def court_windows(f,z,e,n,feature):
    k=f.L/n
    cs=z+4.97
    # Drafted masonry courses continue around the set-back and across the returns.
    f.pane('Pale',0,f.L,z-6.,e,0,WALL)
    for j in range(11):
        f.b('Pallor' if j%6 else 'Sill',f.L*.5,.058,z+.219+j*.442,f.L,.124,.426,TRIM)
    ledge(f,z+.044,'Band',.307,.391)
    ledge(f,cs-.189,'Band',.26,.291)
    cornice(f,e-.26,.583,.596,'Sill',True)
    parapet(f,.087,f.L-.098,e-.017)
    for x in [.121,f.L-.12]:
        f.b('Pallor',x,.017,e+.371,.636,.457,1.351,TRIM)
        f.b('Sill',x,.003,e+1.019,.774,.572,.118,TRIM)
    for j in range(n):
        x=(j+.5)*k
        if feature and j==n//2:
            door(f,x,z,2.016,3.071,'Sash black','Pallor',False,'',.217)
            archfill(f,x,z+3.193,1.274,.283,'Band',.871)
            arch(f,x,z+3.183,1.314,.229,.316,'Dressed',.884,17)
            dial(f,x,z+3.686,.454,.118)
            for s in [-1,1]:
                u=x+s*1.764
                f.b('Brass',u,.146,z+3.347,.494,.11,.622,TRIM)
                for i,m in enumerate(['Sign blue','Milk','Red']):f.b(m,u+(i-1)*.142,.214,z+3.353,.139,.041,.477,TRIM)
        else:
            g=f.offset(x-1.074,x+1.074,.151)
            window(g,1.074,z+1.615,1.633,2.386,'Milk','Pallor',3,0,1,False)
            for p in range(1,6):
                g.b('Milk',1.074,.073,z+1.615+p*.392,1.631,.032,.034,TIMBER)
        if feature:
            window(f,x,cs+.948,1.938,4.422,'Milk','Sill',3,3,1,False)
            archfill(f,x,cs+5.179,1.081,.153,'Pane grey',1.106,17)
            arch(f,x,cs+5.168,1.076,.33,.211,'Pallor',1.123,17)
            for u in range(1,8):
                a=u*pi/8
                f.line('Milk',x,cs+5.18,x+cos(a),cs+5.18+sin(a)*1.102,.181,.031,.033,TIMBER)
            for s in [-1,1]:
                column(f,x+s*1.332,.362,cs+.562,5.576,.147)
            f.ring('Band',x,cs+7.228,.092,2.563,1.436,.083,.178,TRIM)
            # A shallow relief plaque above each of the three tall arched lights.
            for q in range(4):
                f.b('Sill',x+.531*(q-1.5),.135,cs+7.229,.147,.158,.645-(q%3)*.114,ORN)
            parapet(f,x-1.113,x+1.118,cs+.022)
        else:
            window(f,x,cs+.811,1.618,2.697,'Milk','Sill',3,3,1,False)
            pediment(f,x,cs+3.832,2.261,.68,'Pallor',.44,j%2==1)
            window(f,x,cs+5.54,1.562,1.973,'Milk','Pallor',3,1,1,False)
    for j in range(n+1):
        x=j*k
        if feature:column(f,x,.273,cs+.371,e-cs-.918,.337,'Pallor')
        else:pilaster(f,x,cs+.238,e-.587,.541,.299,'Pallor')
    ledge(f,cs+.109,'Sill',.534,.389)
    ledge(f,e-.839,'Pallor',.291,.298)
def chambers():
    group(T+'/09  Lothian Chambers · West Parliament Square')
    p=footprint(42407061,.768);points=polyps(p)
    for a,b in cycle(points):
        f=Frame(a,b);x,y=f.p(f.L*.5)
        if f.L<2.:f.pane('Pale',0,f.L,17.,42.688,0,WALL);continue
        if x>-90.4 or y>-150.7 or x<-105.67:
            z=28.713
            feature=x>-85. or x<-107.39
            n=3 if feature else max(1,round(f.L/4.693))
            court_windows(f,z,42.688,n,feature)
        else:
            facade(f,17.,42.69,'Royal',[(29.92,1.503,2.319),(34.326,1.517,2.62),(39.427,1.51,1.966)],max(1,round(f.L/3.943)),1,panes=3)
            cornice(f,42.383)
    triangulated('Leaded',p,42.627,ROOF)
    for x,y in [(-86.941,-158.715),(-84.542,-168.963)]:
        spindle('Zinc',x,y,[(42.539,.052),(49.367,.033)],9,key=IRON)
    # A horizontal volute and a small glazed lantern sit behind the parapet.
    box('Zinc',-98.17,-161.993,43.15,11.189,22.145,.948,-.055,ROOF)
    pitch(Frame((-102.314,-152.318),(-103.278,-171.921)),43.411,8.012,2.835,'Skylight','Leaded',True)
def gallery():
    group(T+'/10  Parliament House · north colonnade')
    z=27.7;top=42.618
    f=Frame((-26.292,-182.634),(-88.121,-179.169))
    n=17;w=f.L/n
    # Set back from the street edge are the actual openings of the colonnade.
    f=f.offset(0,f.L,3.143)
    f.b('Pale',f.L*.5,-1.553,top-4.807,f.L,3.268,9.826,WALL)
    f.b('Royal',f.L*.5,-2.995,z+2.435,f.L,.362,5.238,WALL)
    f.b('Coping',f.L*.5,-1.658,z+4.74,f.L,3.208,.275,WALL)
    for j in range(n):
        t=f.offset(w*j,w*(j+1),.273 if j in range(5,12) else .0)
        x=w*.5;v=z+3.185
        t.b('Royal',x,.018,(z+top+4.53)*.5,w+.015,.229,top-z-4.531,WALL)
        t.b('Sill',x,-.097,z+4.929,w,.854,.639,WALL)
        # voussoirs, rusticated piers and an unobstructed gallery under the portico
        arch(t,x,v,w*.5-.355,.401,.421,'Pallor',.969,17,True,-.456)
        for k in range(17):
            a=pi*k/17;b=pi*(k+1)/17
            lo=x*cos(b);hi=x*cos(a)
            t.panel('Dressed',[(x+lo,v+(x-.277)*sin(b)*.969),(x+hi,v+(x-.277)*sin(a)*.969),(x+hi,v+1.778),(x+lo,v+1.778)],-.362,.016,WALL)
        t.b('Band',.009,-.011,z+1.594,.635,.74,3.228,TRIM)
        for u in range(7):t.b('Sill',0,.047,z+.225+u*.446,.746,.883,.415,TRIM)
        t.b('Dressed',0,.063,z+3.163,.879,.983,.215,TRIM)
        t.b('Whinstone',0,.06,z+.363,.923,1.008,.399,TRIM)
        for h,ht in [(6.117,2.819),(10.834,2.199)]:
            window(t.offset(0,w,.152),x,z+h,1.476,ht,'Milk','Pallor',3,1,1,False)
            if h<10:ledge(t,z+h+ht+.25,'Pallor',.536,.229,x-1.135,x+1.135)
        ledge(t,z+5.053,'Pallor',.673,.324,-.014,w+.014)
        back=f.offset(j*w,(j+1)*w,-2.802)
        if j%4==0:
            door(back,x,z+.222,1.806,3.373,'Dark leather','Sill',False,'',.128)
        else:
            window(back,x,z+1.033,1.398,2.284,'Milk','Sill',3,1,1,False)
        if j%2==0:
            back.cyl('Cast',x,1.243,z+4.421,z+4.651,.184,11,IRON)
            ball('Gas',back.p(x,1.243,z+4.403),(.142,.142,.073),9,IRON)
            light('Court lantern',back.p(x,1.243,z+4.231),(1.,.741,.491),49.,.149)
    f.b('Pallor',f.L,0.,z+1.666,.729,.738,3.409,TRIM)
    g=f.offset(5.1*w,11.9*w,.819)
    for x in np.linspace(.776,g.L-.776,6):column(g,x,.391,z+5.244,8.987,.466,'Pallor')
    ledge(g,z+5.071,'Dressed',.938,.66)
    g.b('Royal',g.L*.5,-.281,top-.567,g.L,2.214,1.34,WALL)
    cornice(g,top-.653,.77,1.261,'Pallor')
    pediment(g,g.L*.5,top-.224,g.L*.961,3.933,'Pale',1.131)
    cornice(f,top-.28,.841,1.178,'Sill')
    for a,b in [(.081,4.864*w),(11.982*w,f.L-.123)]:parapet(f.offset(a,b,.819),0,b-a,top)
    # The DTM contains the pavement behind the building at the bottom of the flight.
    # Anchor the full landing to the subgrade and overlap the risers down to the court.
    f.b('Whinstone',f.L*.5,-1.793,z-2.236,f.L+.36,5.432,4.76,WALL)
    for j in range(9):
        d=1.174+j*.369;h=z+.218-j*.151
        f.b('Granite',f.L*.5,d-.536,h-.613,f.L+.353,1.114,1.198,WALL)
        for i in range(32):
            t=f.L/32
            f.b(['Kerb B','Kerb','Kerb C','Kerb'][((7+i)*(j+9))%4],t*(i+.5),d-.183,h-.056,t-.007,.441,.114,TRIM)
    f.b('Walk',f.L*.5,-1.309,z+.122,f.L,4.354,.186,TRIM)
    for u in range(1,17,3):
        a=f.p(u*w,1.246,z+.183);b=f.p(u*w,3.426,z-.713)
        for p in (a,b):
            tube('Iron',add(p,(0,0,-.17)),add(p,(0,0,.929)),.04,9,key=IRON)
            ball('Cast',add(p,(0,0,.94)),.075,8,IRON)
        for h in (.461,.925):tube('Iron',add(a,(0,0,h)),add(b,(0,0,h)),.029,8,key=IRON)
    g=Frame((-83.661,-171.616),(-82.873,-155.948))
    g.b('Whinstone',g.L*.5,1.093,27.065,g.L+.116,2.357,3.173,WALL)
    g.b('Walk',g.L*.5,.963,28.647,g.L+.084,2.512,.143,TRIM)
    for a,b in [(0.,6.327),(9.344,g.L)]:
        parapet(g.offset(a,b,2.171),0.,b-a,28.718)
        g.b('Pallor',(a+b)*.5,2.162,28.562,b-a,.53,.321,TRIM)
        copygroup('Library/Street fittings/Garden bench',g.p((a+b)*.5,2.897,land.elevation(*g.p((a+b)*.5,2.897))-.021),g.a)
    for j in range(10):
        g.b('Kerb B',g.L*.5,2.222+j*.319,28.617-j*.148,3.071,.397,.181,TRIM)
        g.b('Whinstone',g.L*.5,2.222+j*.319,27.754-j*.148,2.989,.321,1.663,WALL)
    g.b('Sign blue',1.754,.13,30.559,2.083,.095,.354,TRIM)
    g.txt('PARLIAMENT SQUARE',1.754,30.553,.184,.151,'Milk','Sans',1.881)
    for x in [-78.14,-53.182]:
        y=-171.875
        spindle('Iron',x,y,[(26.273,.314),(28.011,.284),(28.658,.218),(28.741,.108),(32.14,.056),(32.217,.199),(32.319,.157)],10,key=IRON)
        ball('Gas',(x,y,32.531),.224,9,IRON)
    for u in range(6):
        x=-81.931+u*5.234;y=-149.741-.13*u
        z0=zhigh(x)+.138
        spindle('Iron',x,y,[(z0-.38,.16),(z0+.19,.14),(z0+.676,.063),(z0+.76,.118),(z0+.811,.095)],9,key=IRON)
        ball('Cast',(x,y,z0+.826),.113,9,IRON)
    # Granite plinth and bronze civic sculpture set well back from the West Door.
    for u in range(4):
        box('Granite',-64.307,-164.296,27.438+u*.144,3.993-u*.235,2.836-.24*u,.174,-.036,TRIM)
    box('Whinstone',-64.307,-164.296,26.331,3.884,2.727,2.141,-.036,WALL)
    box('Whinstone',-64.307,-164.296,29.024,2.741,1.891,2.273,-.036,TRIM)
    box('Sill',-64.307,-164.296,30.168,3.017,2.176,.284,-.036,TRIM)
    m='Patinated bronze'
    box(m,-64.28,-164.296,30.398,2.803,1.623,.18,-.036,ORN)
    q=frame_at(-64.286,-163.352,-3.178,2.723)
    q.b('Pallor',q.L*.5,0,29.047,2.271,.096,1.427,TRIM)
    q.ring('Band',q.L*.5,29.043,.085,2.35,1.51,.087,.116,TRIM)
    for i,t in enumerate(['CAROLO   II','SCOTIÆ   REGI','ANNO   MDCLXXXV']):
        q.txt(t,q.L*.5,29.416-.322*i,.049,.173 if not i else .129,'Bronze','Roman',2.013)
    # Bronze equestrian group. Lifted foreleg, weighted off hind leg, reins, mane and drapery.
    def pt(x,y,z):return -64.281+x,-164.312+y,30.481+z
    def cast(points):
        for (x,y,z,r),(a,b,c,d) in pairs(points):
            tube(m,pt(x,y,z),pt(a,b,c),r,13,d,key=ORN,smooth=True)
            ball(m,pt(a,b,c),d,12,ORN)
    ball(m,pt(-.018,0,1.298),(1.028,.398,.462),18,ORN)
    ball(m,pt(-.663,0,1.405),(.42,.411,.508),16,ORN)
    for s in [-1.,1.]:
        ball(m,pt(.671,.166*s,1.347),(.468,.269,.557),14,ORN)
        cast([(.663,.208*s,1.369,.245),(.512,.239*s,1.046,.162),(.911-.136*s,.248*s,.61,.079),(.782-.205*s,.242*s,.156,.059),(.823-.19*s,.232*s,.072,.091)])
        ball(m,pt(-.634,.213*s,1.285),(.28,.228,.45),14,ORN)
    cast([(-.623,.235,1.311,.163),(-.483,.269,.682,.081),(-.736,.291,.159,.051),(-.683,.296,.07,.093)])
    cast([(-.642,-.27,1.293,.16),(-.284,-.248,.849,.086),(-.641,-.241,.537,.064),(-.635,-.248,.437,.095)])
    cast([(.55,0,1.634,.347),(.837,0,2.098,.244),(1.014,0,2.213,.176),(1.163,.018,2.157,.186),(1.323,.046,1.839,.116)])
    for s in [-1.,1.]:
        tube(m,pt(1.,.07*s,2.242),pt(1.125,.099*s,2.506),.08,9,.009,key=ORN)
        pipe(m,[pt(1.368,.127*s,1.883),pt(1.061,.214*s,2.312),pt(.744,.255*s,2.013),pt(.462,.138*s,2.138)],.023,7,ORN)
        pipe(m,[pt(.438,.119*s,2.119),pt(.98,.275*s,1.722),pt(1.326,.126*s,1.858)],.026,6,ORN)
    for i in range(9):
        v=i/9.;cast([(.373+.544*v,0,1.868+.518*v,.093),(.168+.582*v,.072,1.717+.387*v,.058)])
    cast([(-.971,0,1.559,.131),(-1.214,.015,1.316,.112),(-1.188,.06,.777,.131),(-1.353,.107,.203,.13),(-1.276,.176,.043,.074)])
    # Short mantle, tunic and sandals
    cast([(-.081,0,1.762,.221),(-.137,0,2.091,.173),(-.119,0,2.327,.216),(-.121,0,2.587,.087)])
    for s in [-1.,1.]:
        cast([(-.073,.163*s,1.761,.149),(.192,.426*s,1.474,.109),(.084,.474*s,1.043,.071),(.269,.496*s,.998,.068)])
        cast([(-.127,.211*s,2.361,.124),(.001,.284*s,2.135,.089),(.362,.137*s,2.169,.059),(.432,.122*s,2.124,.07)])
        for i in range(4):
            cast([(-.201,.126*s,2.403,.073),(-.336,.21*s,1.925,.083),(-.452-i*.061,(.35-i*.017)*s,1.688-i*.066,.068)])
    from travellers import head_v,head_f
    arr=[pt(x*1.33-.128,y*1.33,z*1.33+2.666)for x,y,z in head_v]
    for ids in head_f:face(m,[arr[i]for i in ids],smooth=True,key=ORN)
    ball(m,pt(-.155,0,2.719),(.161,.144,.144),14,ORN)
    for i in range(17):
        a=i*.264+1.141
        cast([(-.151+cos(a)*.127,sin(a)*.119,2.737,.039),(-.181+cos(a)*.139,sin(a)*.126,2.555+.046*sin(i*2.719),.052)])
def east():
    group('07  Market Street/11  Eastern retaining wall and the fall towards New Street')
    # East Market Street turns south over the arches. Separate parapets contain the rail trench.
    plan=[(223.1,-2.298,-.948),(239.021,-4.931,-.706),(261.12,-9.487,-1.026),(288.4,-15.844,-1.441),(312.434,-21.632,-2.006),(356.472,-32.816,-4.683),(397.,-43.681,-6.746)]
    for a,b in pairs(plan):
        f=Frame(a,b);m=round(f.L/3.11)
        for k in range(m):
            l=f.L*k/m;r=f.L*(k+1)/m;w=r-l
            h=lerp(a[2],b[2],(k+.5)/m)
            f.b('Asphalt',(r+l)*.5,0,h-.16,w+.036,8.116,.321,WALL)
            for side in [-1,1]:
                f.b('Walk',(l+r)*.5,side*5.573,h-.137,w+.049,3.151,.545,TRIM)
                f.b('Kerb B',(l+r)*.5,side*4.054,h+.014,w+.067,.241,.227,TRIM)
            f.b('Whinstone',(l+r)*.5,-6.573,h-5.085,w+.049,1.213,12.386,WALL)
            f.b('Coping',(l+r)*.5,-6.589,h+1.192,w+.049,1.358,.231,TRIM)
            if k%5==0:f.b('Sill',l,-6.552,h+.471,.711,1.413,1.914,TRIM)
        for u in np.arange(2.6,f.L,9.366):
            h=lerp(a[2],b[2],u/f.L)
            f.cyl('Iron',u,-5.541,h,h+5.873,.071,9,IRON)
            f.b('Iron',u,-5.222,h+5.79,.087,1.113,.081,IRON)
            ball('Porcelain globe',f.p(u,-4.747,h+5.641),(.217,.228,.147),8,IRON)
    for i,(a,b,e,mat) in enumerate([((254.742,-38.62),(253.706,-25.281),19.06,'Pale'),((286.41,-35.887),(254.742,-38.62),20.11,'Silver'),((301.734,-41.299),(286.41,-35.887),19.968,'Dressed'),((330.499,-50.63),(301.734,-41.299),18.347,'Silver'),((368.581,-60.227),(330.499,-50.63),18.246,'Pale')]):
        f=Frame(a,b);w=f.L
        facade(f,-7.737,e,mat,[(e-3.389*j,1.435,1.937)for j in range(1,6)],max(2,round(w/3.277)),1,trim='Slate paint',stone='Band',style=0,panes=1)
        ledge(f,e-.217,'Sill',.398,.369)
        f.b('Zinc',w*.5,-6.493,e-.103,w,13.157,.242,ROOF)
        for u in [0,w]:
            g=Frame(f.p(u,-14.691),f.p(u))
            facade(g,-6.795,e,mat,[(e-3.41*j,1.177,2.069)for j in range(1,6)],4,0,trim='Iron',panes=1)
    # The eastern sky is broken by the mixed canopy on the approach to the tunnel.
    for j in range(45):
        x=rng.uniform(370,465);y=rng.uniform(16.,125.)
        if (y>48 or x>433):
            v=rng.uniform(.793,1.386)
            copygroup('Library/Arboretum/'+rng.choice(['Lime','Plane','Silver birch']),(x,y,-7.681),rng.random()*tau,(v,)*3)
    f=Frame((404.83,127.231),(431.43,-15.381))
    f.b('Whinstone',f.L*.5,-1.622,-6.842,f.L,3.511,11.374,WALL)
    for u in np.arange(3.714,f.L,9.663):f.b('Band',u,.027,-4.281,.617,.611,8.139,TRIM)
    # Smaller, lower service buildings along the rail alignment.
    for j in range(3):
        x=298+j*26.;e=6.674-1.31*j
        g=Frame((x+25.,-12.-j*6.42),(x-1.,-6.-j*6.42))
        facade(g,-10.991,e,'Smoke',[(e-3.821,1.61,2.622),(e-8.04,1.367,2.176)],7,0)
        t=Frame(g.p(g.L),g.p(g.L,16.));facade(t,-11.117,e,'Stuart',[(e-3.7,1.27,2.318)],5,1)
        g.b('Leaded',g.L*.5,8.,e,g.L,16.281,.413,ROOF)
def build():
    state=rng.getstate();rng.seed(1844)
    chambers();gallery();east()
    rng.setstate(state)
