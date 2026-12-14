"""Lady Stair's House and the uneven ground between two pends.

The early lintel, writer at the desk and the stones set into the court are
three-dimensional motifs. They read from both galleries of the square.
"""
from lawnmarket import *
import math
from math import cos,sin,pi,tau,tan,acos
import gardens
M=H+'/15  Makars’ Court'
A=H+'/16  Lady Stair’s House'
sites={288512435,288352162,288352163,304084598,288512452,288512439}
def lattice(f,x,z,w,h):
    n=max(3,round(w/.185))
    for j in range(n):
        a=x+w*((j+.5)/n-.5)
        f.b('Cast',a,.029,z+h*.5,.024,.021,h+.078,IRON)
    for a in (.141,.56,.91):
        f.b('Cast',x,.034,z+h*a,w+.063,.024,.021,IRON)
def scrollwork(f,u,z,r,d=.05,flip=1.,th=.017):
    def trace(t):
        size=lerp(.083,1.,t**1.31)
        return f.p(u+flip*r*size*sin(t*3.25*pi),d,z+r*size*cos(t*3.25*pi))
    pts=[trace(t)for t in np.linspace(.0,1.,31)]
    pipe('Iron dark',pts,th,5,IRON)
    ball('Cast',pts[0],th*1.47,6,IRON)
def desk(f,x,z):
    """A small gilded sheet-metal sign. One silhouette, lettered both sides."""
    group(A+'/05  The gilt writer')
    t=z+.961
    for h in [t,t+.732]:
        f.b('Iron',x,.037,h,.087,.091,.266,IRON)
        for k in [-1.,1.]:ball('Iron',f.p(x,.08,h+.081*k),.021,7,IRON)
    s=Frame(f.p(x,1.492),f.p(x,.069))
    s.b('Iron',.772,.0,t,1.447,.072,.042,IRON)
    s.line('Iron',.366,t,1.43,t+.749,.0,.033,.039,IRON)
    s.line('Iron',.759,t,1.43,t+.361,.01,.023,.026,IRON)
    for j,(u,v,r) in enumerate([(.066,.041,.137),(.327,.071,.113),(.574,.08,.104),
                                 (1.01,.081,.122),(1.291,.075,.104),(1.31,.197,.084),
                                 (1.343,.54,.098),(.818,.355,.078)]):
        scrollwork(s,u,t+v,r,.0,1 if j%2 else -1,.0085)
    for u in [.414,1.129]:
        s.b('Iron',u,.01,t-.356,.018,.014,.733,IRON)
        tube('Iron',s.p(u-.043,.0,t-.035),s.p(u+.043,.0,t-.035),.017,6,key=IRON)
    def p(a,h):return s.p(.244+a,.0,z+h)
    for a in [.241,.641]:
        s.panel('Gold',[(.244+a-.061,z+.038),(.244+a+.036,z+.024),(.244+a+.041,z+.211),
                (.244+a-.031,z+.32),(.244+a+.044,z+.454),(.244+a-.052,z+.486),
                (.244+a-.092,z+.312),(.244+a-.048,z+.156)],-.041,.042,ORN)
    s.b('Gold',.66,.0,z+.502,.587,.127,.156,ORN)
    s.b('Gilt',.671,.0,z+.581,.638,.134,.035,ORN)
    s.b('Gilt',.524,.0,z+.643,.267,.091,.117,ORN)
    s.b('Gold',.523,.0,z+.718,.269,.098,.033,ORN)
    s.b('Gold',1.079,0.,z+.248,.325,.066,.066,ORN)
    s.line('Gold',1.195,z+.05,1.248,z+.671,.0,.057,.056,ORN)
    s.line('Gold',1.11,z+.048,1.016,z+.277,.0,.048,.056,ORN)
    # The quill is framed against the space between the gentleman and the writing slope.
    for i,sg in enumerate([-1.,1.]):
        leg=[p(.774,.343),p(.494 if i==0 else .652,.283),p(.358 if i==0 else .807,.075)]
        pipe('Gold',leg,.064,7,ORN)
        s.b('Gold',.547 if not i else 1.002,0,z+.067,.171,.092,.074,ORN)
    s.panel('Gold',[(.911,z+.222),(1.129,z+.283),(1.073,z+.636),(.951,z+.74),(.855,z+.681),(.931,z+.468)],-.057,.061,ORN)
    pipe('Gold',[p(.731,.649),p(.654,.564),p(.493,.587)],.042,8,ORN)
    pipe('Gold',[p(.708,.685),p(.686,.743),p(.626,.761)],.069,8,ORN)
    ball('Gilt',p(.622,.755),(.095,.088,.102),12,ORN)
    ball('Gold',p(.548,.759),(.031,.029,.036),8,ORN)
    s.line('Gold',.729,z+.551,.779,z+.696,.024,.012,.008,ORN)
    s.panel('Gilt',[(.742,z+.618),(.773,z+.706),(.826,z+.741),(.813,z+.685)],-.012,.012,ORN)
    s.b('Sash black',.766,0.,z-.046,1.191,.143,.252,SHOP)
    for h in [z-.186,z+.078]:s.b('Charcoal',.766,.0,h,1.236,.182,.037,TRIM)
    for g,u in [(s,.766),(Frame(s.p(s.L),s.p(.0)),s.L-.766)]:
        g.txt('THE',u,z+.012,.082,.069,'Gilt','Roman',.414,.004)
        g.txt('WRITERS’ MUSEUM',u,z-.078,.082,.091,'Gilt','Roman',1.132,.005)
def arms(f,u,h):
    for m,d,w,b in [('Door stone',.037,2.214,2.452),('Band',.11,1.987,2.179),('Sill',.176,1.891,2.112)]:
        f.b(m,u,d,h,w,.121,b,ORN)
    for a in [-1.,1.]:
        f.b('Dressed',u+a*.965,.202,h,.127,.191,2.272,ORN)
        f.b('Pallor',u+a*.984,.217,h+1.053,.167,.224,.083,ORN)
    for t in (1.133,.646,-.598,-1.121):ledge(f,h+t,'Dressed',.379,.129,u-1.119,u+1.119)
    f.b('Dressed',u,.242,h,.107,.138,2.183,ORN)
    for j,s in enumerate([-1,1]):
        x=u+s*.479
        f.txt('16 S 22' if j==0 else '18 R 97',x,h+.89,.247,.198,'Pallor','Roman',.779,.011)
        for r,d,m in [(.398,.257,'Band'),(.356,.266,'Pallor'),(.314,.282,'Sill')]:
            tube(m,f.p(x,.226,h+.012),f.p(x,d,h+.012),r,26,key=ORN)
        for a,b in circle(22):
            ball('Dressed',f.p(x+.367*a,.268,h+.371*b),.021,6,ORN)
        for n in range(5):
            f.b('Pallor',x+(n-2)*.092,.281,h+.446,.069,.081,.073+(.052 if n==2 else 0.),ORN)
        f.panel('Dressed',[(x-.181,h+.159),(x-.134,h-.141),(x,h-.212),(x+.131,h-.141),(x+.188,h+.159)],.277,.301,ORN)
        if j:
            for sl in [-1.,1.]:f.line('Band',x-.124,h+sl*.123,x+.124,h-sl*.123,.31,.024,.024,ORN)
        else:
            f.b('Band',x,.308,h,.029,.019,.327,ORN)
            for a in [-1.,1.]:
                scallop(f,x+a*.084,h-.007,.076,.314,4,'Coping')
        for a in range(3):
            f.b('Band',x,.256,h-.747-.087*a,.697 if a<2 else .392,.024,.015,ORN)
    pediment(f,u,h+1.193,2.188,.393,'Sill',.358,True)
    f.b('Band',u,.169,h-1.264,2.323,.596,.122,ORN)
    ledge(f,h-1.336,'Sill',.49,.109,u-1.152,u+1.152)
def turret():
    group(A+'/01  The stair turret')
    x,y=-176.678,-97.307;ang=.026
    r=1.947
    corners=[(x+r*a,y+r*b) for a,b in circle(8,-5*pi/8+ang)]
    # The octagon opens towards the southeast. A room for the lowest turn of the stair sits behind the lintel.
    z=courtz(*along(corners[1],corners[2],.5))+.018
    fs=[Frame(p,q)for p,q in cycle(corners)]
    for j,g in enumerate(fs):
        u=g.L*.5
        m='Whinstone' if j in (0,2) else 'Stuart'
        if j==1:
            pierce(g,[(u,32.981,.774,1.309)],z+2.881,38.037,'Ashlar',3,'Sash B','Dressed',3,0)
            lattice(g,u,32.981,.772,1.309)
            for a in [-1,1]:
                g.b('Dressed',u+a*.616,-.087,z+1.09,.323,.289,2.332,TRIM)
                for d in [.032,.068,.104]:
                    g.b('Sill',u+a*(.446+d),d,z+1.109,.046,.063,2.262,TRIM)
                g.b('Wood',u+a*.483,-.246,z+1.056,.051,.093,2.173,SHOP)
            g.b('Dressed',u,-.061,z+2.601,g.L,.349,.771,TRIM)
            g.b('Band',u,.112,z+2.454,1.439,.087,.379,TRIM)
            for d in [.033,.093,.128]:
                g.b('Coping',u,d,z+2.194+d,1.152,.072,.049,TRIM)
            for d in [2.25,2.71,2.783,2.844]:ledge(g,z+d,'Sill',.136+.02*(d>2.731),.052)
            for s in [-1.,1.]:
                g.txt('W S' if s<0 else '1 6 2 2',u+s*.381,z+2.451,.163,.104,'Sill','Roman',.417,.007)
            scallop(g,u,z+2.486,.132,.166,5,'Dressed')
            g.txt('FEARE THE LORD  &  DEPART FROM EVILL',u,z+2.617,.16,.055,'Dressed','Roman',1.277,.003)
            g.b('Flag',u,-.632,z-.051,1.501,1.807,.182,TRIM)
            g.b('Whinstone',u,-2.017,z+1.577,2.847,.164,3.743,WALL)
            g.b('Claret',u+.34,-1.912,z+.627,.647,.109,1.351,SHOP)
            g.b('Whitewash',u+.359,-1.285,z+2.186,.627,1.676,1.743,SHOP)
            g.b('Wood',u+.531,-.781,z+1.064,.081,1.043,2.103,SHOP)
            for j0 in range(7):
                g.b('Band',u-.421,-.595-j0*.19,z+.034+j0*.185,.711,.215,.241,TRIM)
                g.b('Coping',u-.428,-.495-j0*.19,z+.139+j0*.185,.663,.043,.037,TRIM)
            g.b('Wood B',u+.079,-1.009,z+.887,.071,1.611,1.881,SHOP)
            g.b('Iron',u,-.271,z+.045,.783,.532,.025,SHOP)
            for a in range(12):g.b('Gold',u+(a-5.5)*.051,-.263,z+.06,.007,.428,.006,ORN)
            light('Stair light',g.p(u,-1.099,z+1.817),(1.,.601,.309),19.4,.164)
        elif j in (0,2,3):
            windows=[(u,z+3.39 if j==0 else z+2.18,.763,1.239)]
            if j==2:
                windows.append((u,z+6.517,.619,.918))
                g.b('Brass',u,.026,z+1.516,.492,.082,.586,SHOP)
                g.txt('THE WRITERS’',u,z+1.562,.074,.051,'Charcoal','Roman',.413,.003)
                g.txt('MUSEUM',u,z+1.479,.074,.063,'Charcoal','Roman',.408,.003)
            if j==3:windows.append((u,z+5.041,.872,1.662))
            pierce(g,windows,24.188,38.016,m,2,'Sash B','Dressed',3,-1,.098)
            if j!=3:lattice(g,u,windows[0][1],windows[0][2],windows[0][3])
        else:
            # The structural masonry continues through the roof of the adjoining range.
            g.pane('Whinstone',.0,g.L,24.566,38.013,0,WALL)
        if j in (0,2,3):worn_stones(g,z-.041,37.916,.238,1,'Ashlar',.373)
        if j==1:
            g.pane('Cavity',.0,g.L,37.786,40.528,0.,WALL)
            g.b('Wood',u,.021,39.509,1.028,.092,2.086,SHOP)
            for a in [-1,1]:
                g.b('Sill',u+a*.58,.076,39.243,.173,.244,2.329,TRIM)
            g.b('Band',u,.067,40.382,1.336,.184,.368,TRIM)
            g.b('Dressed',u,.039,41.146,g.L,.147,1.173,WALL)
            g.txt('1 6   2 2',u,40.399,.176,.139,'Sill','Roman',.837,.008)
            # Half-round balustrade and its moulded stone underside.
            cx,cy=g.p(u,.083)
            for b,w in [(37.176,.58),(37.38,.636),(37.428,.7),(37.572,.731),(37.658,.797),(37.773,.892)]:
                spindle('Band' if w<.73 else 'Sill',cx,cy,[(b-.018,w-.079),(b+.062,w)],20,key=TRIM)
            g.b('Stuart',u,.164,37.316,1.022,.561,1.275,TRIM)
            for i in range(9):
                p=pi*(i+.016)/8.041
                xx,yy=g.p(u+.794*cos(p),.069+.794*sin(p))
                spindle('Dressed',xx,yy,[(37.816,.091),(37.892,.086),(37.941,.058),(38.054,.042),
                      (38.182,.074),(38.208,.091),(38.257,.088)],9,key=ORN)
            spindle('Sill',cx,cy,[(38.241,.862),(38.286,.921),(38.38,.921),(38.425,.89)],28,key=TRIM)
            for j0 in range(7):
                g.b('Ashlar' if j0%2 else 'Dressed',u,.029,35.629+j0*.176,.189+j0*.14,.122+j0*.111,.223,TRIM)
            for a in [-1.,1.]:
                g.line('Band',u+a*.74,36.973,u+a*.513,35.856,.118,.146,.128,ORN)
        else:
            pierce(g,[(u,39.17,.616,.682)]if j in [0,2,3]else [],37.913,41.712,'Ashlar',2,
                   'Sash','Dressed',3,0,.074)
        for h in (37.866,40.827,41.677):ledge(g,h,'Sill',.144,.151)
        for a in (.207,.753,1.224):
            g.b('Band',a,.19,41.651,.091,.457,.169,TRIM)
    spindle('Zinc',x,y,[(41.699,1.963),(41.796,2.128),(41.86,2.145),(41.945,2.083)],40,key=ROOF)
    # Narrow overlapping courses at the lead-capped junction to the shaft.
    for i in range(14):
        def point(j):
            a=(j/14)*1.471+.086
            return 41.884+1.776*sin(a),2.082*cos(a)
        a,ra=point(i);b,rb=point(i+1)
        spindle('Blue slate' if i%4 else 'Roof',x,y,[(a-.071,ra+.037),(a+.029,ra+.026),(b+.031,rb)],44,key=ROOF)
    spindle('Leaded',x,y,[(43.628,.366),(43.773,.186),(44.339,.073),(44.401,.116),(44.517,.073),(44.816,.045)],16,key=ROOF)
    ball('Zinc',(x,y,44.815),.146,12,ORN)
    desk(fs[2],.884,32.811)


def gallery():
    group(A+'/02  The Makar elevation')
    fs=measured(288512435);f=fs[10];L=f.L
    # Two stacks, their flues splayed into the rubble wall between long superposed windows.
    ops=[]
    for u in [.998,2.389,4.126,5.371,7.957,10.58,11.642]:
        z=courtz(*f.p(u))+.296
        w=.938 if u<3. else .742
        ops.append((u,z,w,1.296))
        lattice(f,u,z,w,1.296)
    for u in [1.647,6.803]:
        ops.extend([(u,31.582,1.312,1.651),(u,33.374,1.306,1.367),(u,34.871,1.299,1.492)])
    ops.extend([(11.061,35.803,.715,1.216),(9.72,33.714,.646,.681)])
    pierce(f,ops,24.619,37.248,'Whinstone',3,'Sash','Dressed',3,-1,.055)
    for u in [1.649,6.807]:
        for a in [31.481,33.293,34.781,36.432]:
            f.b('Dressed',u,.032,a,1.724,.227,.129,TRIM)
        gable(f,u,36.47,2.537,1.903,'Whinstone',.71,'peak',.117,'Band',False)
        for s in [-1.,1.]:f.b('Dressed',u+s*.731,.023,33.968,.149,.172,4.926,TRIM)
    for j,u in enumerate([4.206,9.036]):
        a=2.948 if not j else 2.019
        f.panel('Whinstone',[(u-.5*a,36.527),(u+.5*a,36.527),(u+.56,39.233),
                (u+.56,41.983),(u-.56,41.983),(u-.56,39.233)],-.546,.192,WALL)
        f.b('Whinstone',u,-.627,38.858,a*.358,1.429,5.611,CHIM)
        f.b('Sill',u,.119,36.641,a+.129,.436,.146,TRIM)
        for h in [41.997,42.16]:f.b('Band',u,-.303,h,1.39,1.409,.214,CHIM)
        for x in [-.38,0,.38]:
            spindle('Pot',*f.p(u+x,-.367),[(42.218,.113),(42.316,.136),(42.819,.129),(42.851,.159),(42.944,.156)],12,key=CHIM)
            spindle('Coal',*f.p(u+x,-.367),[(42.939,.107),(42.954,.116)],10,key=CHIM)
    arms(f,4.24,34.254)
    gable(f,11.182,37.137,2.201,2.316,'Stuart',.446,'peak',.097,'Band',False,False)
    for u in [2.79,8.209,12.276]:
        pipework(f,u,courtz(*f.p(u)),37.067,.124,.054,'Sash B' if u<4 else 'Cast')
    f.b('Pumice',2.792,.14,36.361,.326,.311,.356,TRIM)
    f.txt('S  R',2.792,36.377,.302,.114,'Cast','Roman',.251)
    gutter(f,37.171)
    pitch(f,37.139,6.534,3.592,'Blue slate','Whinstone',False,eave=.142)
    for u,w in [(1.852,1.53),(5.812,1.412),(7.422,1.412),(11.661,1.518)]:
        dormer(f,u,37.122,w,1.491,-.896,'Zinc','flat','Sash B',2,2.814)
    for u in [5.803,9.18]:
        g=f.p(u,-1.788,39.23)
        ball('Leaded',g,(.135,.196,.17),7,ROOF)
    # Masonry return below the clerestory.
    q=fs[11]
    q.pane('Whinstone',0,q.L,22.73,37.208,.0,WALL)
    gable(q,q.L*.46,37.119,q.L+.14,3.602,'Whinstone',.536,'peak',.132,'Band',False,False)
    door(q,3.696,26.517,1.137,2.247,'Wood B','Band')
    for x in [1.144,2.754]:
        for z in [29.871,33.679]:
            window(q,x,z,1.137,1.881,'Sash B','Sill',3,0,2,False)
    for k in [0,1,2,3,12]:
        q=fs[k]
        if k==1:
            facade(q,25.897,40.662,'Stuart',[(30.391+j*3.129,1.059,1.944)for j in range(3)],3,1)
            pipework(q,.174,30.218,40.696)
        else:q.pane('Stuart',0,q.L,23.109,40.717,0.,WALL)
    triangulated('Blue slate',plot(288512435),37.118,key=ROOF)
    for k in [0,1,2,3,12]:
        g=fs[k]
        a=Frame(g.p(.0),g.p(g.L))
        a.b('Coping',g.L*.5,-.033,40.634,g.L,.217,.106,ROOF)
    # Smaller roof tucked in to the west of the main ridge.
    q=fs[1].offset(0,fs[1].L,.059)
    pitch(q,40.641,2.75,.238,'Blue slate','Band')
    chimney(*q.p(8.182,-.534),44.023,q.a,1.992,.819,4.282,2,'Stuart')
def south_face():
    group(A+'/03  The balcony')
    f=measured(288512435)[4]
    L=f.L
    b=29.4
    pts=[(x,h,w,t)for x in [1.977,3.452]for h,w,t in [(28.53,.853,1.091),(30.708,.791,1.627),(33.869,.826,1.942)]]
    pts.extend([(.53,33.807,.611,1.952),(.556,37.175,.649,1.629)])
    pierce(f,pts,26.316,39.317,'Stuart',3,'Sash B','Dressed',2,-1,.102)
    for u in [1.977,3.452]:
        lattice(f,u,30.71,.784,1.636)
        lattice(f,u,28.797,.79,.817)
    for x in [1.131,4.148]:
        f.b('Dressed',x,.016,34.196,.38,.128,4.762,TRIM)
        worn_stones(f.offset(x-.131,x+.221),29.753,34.432,.268,1,'Door stone')
    pipework(f,3.993,29.349,39.363,.182,.04,'Sash B',.476)
    pitch(f,39.076,4.173,1.852,'Blue slate','Band',eave=.409)
    for x in np.arange(.141,L-.023,.347):
        f.b('Band',x,.163,38.962,.065,.564,.138,TRIM)
    # Shallow oriel with paired round pediments at the left edge of the house.
    q=f.offset(-.049,1.262,.413)
    q.b('Ashlar',.657,-.306,35.546,1.28,.621,7.818,WALL)
    q.b('Band',.657,-.283,32.004,1.422,.782,.524,TRIM)
    for t,h,d in [(31.73,.092,.194),(31.816,.118,.217),(32.233,.113,.194),
                  (32.38,.129,.186),(36.361,.073,.129),(39.172,.117,.192)]:
        ledge(q,t,'Sill',d,h,0.,q.L)
    for t in (33.047,37.037):
        window(q.offset(0,q.L,.033),.644,t,.607,1.824 if t<35 else 1.495,'Sash B','Dressed',2,-1,2,False)
    for u,z,r in [(.651,39.532,.466),(.284,39.211,.387),(1.012,39.211,.387)]:
        archfill(q,u,z,r,.144,'Ashlar',1.,16,ORN)
        arch(q,u,z,r,.059,.196,'Sill',1.,17,False,.016,False,ORN)
        scallop(q,u,z+.195,.139,.201,5,'Pallor')
    finial(q.p(.651,.057,39.985),.725,'Band')
    for s in [-.23,.23]:scallop(q,.671+s,32.048,.117,.164,5,'Pallor')
    # The projecting iron balcony bends round a small oval shield.
    g=f.offset(1.116,4.593)
    g.b('Coping',g.L*.5,.407,36.644,g.L+.162,1.126,.188,TRIM)
    g.b('Zinc',g.L*.5,.416,36.754,g.L+.216,1.145,.066,TRIM)
    door(g,g.L*.5,36.789,.911,1.986,'Sash black','Sill',True)
    for s in [.18,g.L-.162]:
        for j in range(6):
            g.b('Sill',s,.132+.064*j,35.941+j*.13,.131,.247+.124*j,.157,TRIM)
    def dp(u):return .917+.171*math.exp(-((u-.5*g.L)/.364)**2)
    for j in range(17):
        x=g.L*j/16.
        g.b('Iron',x,dp(x),37.264,.029,.032,1.016,IRON)
    for z in (36.847,37.641,37.787):
        p=[g.p(x,dp(x),z)for x in np.linspace(0,g.L,18)]
        pipe('Iron dark',p,.022,5,IRON)
    for s in [0,g.L]:
        a=Frame(g.p(s,.104),g.p(s,dp(s)))
        railing(a,36.799,1.001,0.,'Iron',.177)
        for j in range(2):
            x=.213 if s==0 else g.L-.203
            scrollwork(g,x,37.06+.338*j,.174,.927,1-2*j,.014)
        finial(g.p(s,dp(s),37.761),.356,'Iron',IRON)
    tube('Iron',g.p(g.L*.5,.933,37.296),g.p(g.L*.5,1.146,37.296),.212,22,key=ORN)
    ball('Cast',g.p(g.L*.5,1.142,37.296),(.184,.095,.188),11,ORN)
    f.b('Stuart',-.811,-.213,36.113,1.568,3.713,13.396,WALL)
    returnwall=Frame(f.p(-1.591,1.667),f.p(-.026,1.667))
    for z in [30.273,33.629,36.917,39.917]:
        window(returnwall,.713,z,.653,1.436,'Sash B','Door stone',2,-1,2,False)
        ledge(returnwall,z-.089,'Sill',.137,.147,.171,1.319)
    pipework(returnwall,1.313,29.984,42.704,.151,.063,'Pipe')
    ledge(returnwall,42.799,'Coping',.284,.243)
    group(A+'/04  A board on the threshold')
    a_board(f,3.051,courtz(*f.p(3.051,1.025)),1.025,'MUSEUM','OPEN','Bone white')
def museum():
    gallery()
    south_face()
    turret()


def post(x,y,z,h=4.504,surround=False):
    if surround:
        for i in range(26):
            p=[(x+r*cos(t*tau/26.),y+r*sin(t*tau/26.))
               for t,r in [(i,.189),(i+.003,.922),(i+.976,.922),(i+.992,.181)]]
            slab(rng.choice(['Granite','Kerb B','Kerb','Flag D']),p,z-.218,z+.148,TRIM)
        z+=.15
    # Cast foot, fluted drum, tapered shaft and swan-neck cap on the square lantern.
    k=h/4.5
    def s(m,shape,n=14,offset=.0):
        spindle(m,x,y,[(z+t*k,r*k)for t,r in shape],n,key=IRON,offset=offset)
    s('Cast',[(0.,.247),(.073,.249),(.085,.209),(.123,.219),(.167,.171),(.316,.139),
          (.911,.107),(.945,.143),(.991,.126),(1.042,.191),(1.105,.163),(1.184,.097),
          (1.241,.116),(1.29,.08),(2.965,.061),(3.014,.099),(3.091,.083),(3.137,.107),
          (3.185,.076),(3.301,.072),(3.367,.191),(3.398,.208)])
    for u,v in circle(12):
        tube('Iron', (x+.163*k*u,y+.163*k*v,z+.211*k),(x+.133*k*u,y+.133*k*v,z+.963*k),.014*k,6,key=IRON)
    a=.383
    s('Iron',[(3.327,.216),(3.427,.273),(3.466,.238)],4,a)
    s('Gas',[(3.461,.215),(4.019,.348)],4,a)
    for u,v in circle(4,a):
        tube('Cast',(x+.214*k*u,y+.214*k*v,z+3.441*k),(x+.364*k*u,y+.364*k*v,z+4.083*k),.021*k,6,key=IRON)
        ball('Iron',(x+.357*k*u,y+.357*k*v,z+4.151*k),.037*k,6,IRON)
    s('Lantern',[(4.006,.343),(4.037,.389),(4.159,.433),(4.211,.411),(4.367,.132),(4.394,.128)],4,a)
    s('Iron',[(4.393,.126),(4.479,.073),(4.534,.034)],8)
    ball('Cast',(x,y,z+4.555*k),.054*k,8,ORN)
    light('Court lantern',(x,y,z+3.33*k),(1.,.64,.33),115*k,.276)
    light('Lamp spill',(x+.261,y,z+3.819*k),(1.,.658,.394),36*k,.219)
def inscription(x,y,w,h,lines,rotation=.0,stone='Paving repair'):
    ca,sa=cos(rotation),sin(rotation)
    u=(-w*.5,-h*.5)
    def p(a,b,r=0):
        q,l=x+ca*a-sa*b,y+sa*a+ca*b
        return q,l,courtz(q,l)+.038+r
    q=[p(a,b)for a,b in [u,(w*.5,-h*.5),(w*.5,h*.5),(-w*.5,h*.5)]]
    face(stone,q,key='Inscribed stones')
    ribbon('Coping',[add(pt,(0,0,-.074))for pt in q],q,True,key='Inscribed stones')
    left,pitch0=zip(*[(p(a,.0),p(0.,a))for a in [-.25,.25]])
    t=-atan(2*(left[1][2]-left[0][2]));g=atan(2*(pitch0[1][2]-pitch0[0][2]))
    for text,height,shift in lines:
        label(text,p(.0,shift,.0024),[g,t,rotation],height,'Grout','Roman',w-.095,.0015,key='Inscriptions')
def steps(p,q,z0,z1,n,width,m='Granite',iron=True):
    f=Frame(p,q)
    for j in range(n):
        u=f.L*(j+.5)/n
        z=lerp(z0,z1,(j+1 if z1>z0 else j)/n)
        h=z-min(z0,z1)+.681
        f.b(m if j%5!=3 else 'Flag C',u,.0,z-.5*h,f.L/n+.006,width,h,TRIM)
        f.b('Kerb',u-f.L*(1 if z1>z0 else -1)/n*.5,0.,z-.026,.047,width+.016,.052,TRIM)
    if iron:
        for s in (-.433,.433):iron_grip(p,q,z0,z1,s*width)
def court_flags():
    group(M+'/01  Paving and poetry')
    # Individual flags across the centre. An abrupt change of direction marks the entrance to the two slits.
    court=Polygon(sw[43367252][0]).buffer(0)
    for j in range(37):
        y=-108.18+.682*j
        for i in range(33):
            x=-180.813+1.117*(i+(j%2)*.5)
            a=extent(x+.003,y+.003,x+1.114,y+.679)
            if not court.intersects(a):continue
            for g in segments(a.intersection(court)):
                if g.area<.006:continue
                p=polyps(orient(g))
                pts=[xyz(v,courtz(*v)+.027)for v in p]
                m=rng.choices(['Flag','Flag B','Flag C','Flag D','Paving repair'],[5,2,2,3,1])[0]
                face(m,pts,key='Grey flags')
                ribbon(m,[add(p,(0,0,-.042))for p in pts],pts,True,key='Grey flags')
    inscription(-165.647,-92.917,1.53,.902,[('This is my own, my native land!',.082,.147),
          ('Sir Walter Scott   1771 – 1832',.07,-.143)],-.025,'Flag C')
    inscription(-172.677,-97.619,1.023,1.164,[('Fredome',.14,.323),('is a noble thing',.107,.123),
          ('John Barbour',.096,-.207),('c.1320 – 1395',.072,-.345)],-.04,'Paving repair')
    inscription(-157.297,-99.448,1.82,.788,[('Though tyrants threat, though Lyons rage and rore,',.064,.176),
          ('Defy them all, and feare not to win out.',.061,.052),('Elizabeth Melville',.081,-.123),
          ('Lady Culross, c.1578 – c.1640',.056,-.231)],.034,'Flag C')
    group(M+'/02  The cast-iron lamps')
    for x,y,height in [(-164.075,-92.554,4.5),(-151.036,-101.472,4.5)]:
        post(x,y,courtz(x,y)+.013,height,True)
    group(M+'/03  The eastern garden')
    # The yew-coloured tree stands in front of the old brick-red render.
    x,y=-150.124,-94.919;z=courtz(x,y)
    for j in range(28):
        ps=[(x+r*cos(k*tau/28),y+r*sin(k*tau/28))
            for k,r in [(j+.018,.772),(j+.024,.927),(j+.988,.928),(j+.981,.772)]]
        slab('Coping',ps,z-.147,z+.144,TRIM)
    spindle('Mulch',x,y,[(z,.805),(z+.083,.796)],18,key=TRIM)
    copygroup(gardens.LIB+'Lime',(x,y,z-.164),.476,(.584,.57,.696))
    for i in range(276):
        v=rng.uniform(0,tau);u=min(4.4,.373+abs(rng.gauss(0,1.802)))
        a,b=x+u*cos(v),y+u*sin(v);t=max(courtz(a,b)+.04,z+.158 if u<.933 else .0)
        ell=.13*rng.uniform(.411,1.157);w=ell*.346;d=rng.uniform(0.,tau)
        f=frame_at(a,b,d,ell)
        face(rng.choice(['Fallen','Fallen B','Fallen C','Fallen C','Fallen']),[
            f.p(.0,0,t),f.p(.48*ell,w,t+.008),f.p(ell,0,t),f.p(.55*ell,-w,t-.006)],key='Leaf fall')
    # Rectangular light well below the rear of the southern tenements.
    p=[(-165.31,-106.798),(-160.016,-106.841),(-159.954,-103.819),(-165.337,-103.746)]
    slab('Stone moss',p,28.926,30.523,TRIM)
    for a,b in cycle(p):
        g=Frame(a,b)
        g.b('Stuart',g.L*.5,-.049,29.381,g.L,.374,2.323,WALL)
        ledge(g,30.579,'Coping',.313,.145)
        railing(g,30.668,.915,.123,'Iron dark',.152)
    for x,y,a in [(-153.496,-87.128,-.116),(-158.737,-86.516,-.104),(-168.08,-106.98,pi-.051)]:
        copygroup(LIB+'Garden bench',(x,y,courtz(x,y)+.018),(0.,0.,a))
    group(M+'/04  The garden behind Gladstone’s Land')
    p=[(-189.412,-108.081),(-175.712,-108.573),(-175.467,-105.557),(-177.292,-103.973),
       (-180.648,-102.741),(-181.742,-99.027),(-189.54,-98.783)]
    slab('Moss',p,27.461,30.711,TRIM)
    for a,b in cycle(p):
        g=Frame(a,b)
        g.b('Stuart',g.L*.5,-.085,29.622,g.L+.033,.322,2.427,WALL)
        ledge(g,30.806,'Coping',.222,.158)
        railing(g,30.899,1.143,.087,'Iron dark',.173)
    for x,y in [(-179.836,-104.628),(-183.133,-102.47),(-181.03,-103.908),(-184.778,-101.917)]:
        copygroup(gardens.LIB+'Holly',(x,y,30.54),rng.random()*3,(1.483,1.217,.911))
    post(-176.783,-103.579,courtz(-176.783,-103.579),3.363)


def rooms():
    group(M+'/05  Rear tenements')
    # The court looking south. Recessed and projecting stair bays make the narrow opening on the right.
    for u,v in [((-159.972,-107.112),(-165.474,-106.925)),((-154.47,-108.072),(-159.309,-107.78))]:
        g=Frame(u,v)
        m='Lime harl'
        g.b(m,g.L*.5,.183,38.88,g.L,.39,19.117,WALL)
        a=g.offset(.0,g.L,.406)
        e=48.783;t=32.224
        for j in range(5):
            for s in [.239,.751]:
                x=s*g.L
                window(a,x,t+j*3.233,.988,1.851,'Sash B','Coping',2,0,1,False)
        for i in range(2):
            x=.197 if i==0 else g.L-.168
            pipework(a,x,30.33,48.681,.13,.052,'Sash B' if i==1 else 'Cast',.242)
        ledge(a,31.872,'Door stone',.187,.226)
        gable(a,g.L*.5,48.649,g.L,3.351,m,.717,'step',.055,'Coping',False,True)
        window(a.offset(0,a.L,.113),g.L*.5,48.963,.847,1.374,'Sash','Coping',3,1,1,False)
        door(a,a.L*.44,courtz(*a.p(.351))+.09,1.077,2.019,'Wood B','Band',False)
        cornice(a,48.629,.16,.189,'Sill',False)
    # Embedded stair drum, with tall narrow windows rather than a second pasted-on façade.
    x,y=-169.779,-113.195
    r=1.691
    spindle('Lime harl',x,y,[(29.376,r),(46.792,r)],26,key=WALL)
    spindle('Coping',x,y,[(46.663,r+.046),(46.832,r+.185),(46.934,r+.174)],26,key=TRIM)
    cone(x,y,46.871,r+.191,1.797,'Blue slate',26)
    for i in range(5):
        g=frame_at(x-.81,y+1.48,pi+.547,1.598)
        window(g,g.L*.5,32.005+i*3.076,.738,1.567,'Sash B','Band',2,0,1,False)
    f=frame_at(x-.316,y+1.647,pi+.242,1.893)
    door(f,.916,30.822,1.011,2.425,'Wood B','Sill',False)
    f=measured(43367248)[20]
    wall_lamp(f,1.174,34.093,.653,.671)
    f=measured(43367248)[4]
    for i in [3.809,5.116]:
        lattice(f,i,30.786,.986,1.594)
        window(f,i,30.786,.924,1.62,'Sash B','Band',3,-1,1,False)
    door(f,4.274,30.016,1.32,2.701,'Wood','Coping')
    # Orange at the base of the eastern tenement. The upper wall mostly blind.
    f=measured(288512455)[0]
    f=f.offset(.0,f.L,.275)
    f.b('Pink sandstone',f.L*.5,-.018,30.274,f.L,.48,5.551,WALL)
    f.b('Whinstone',f.L*.5,.0,40.614,f.L,.539,15.501,WALL)
    f.b('Weather',f.L*.5,.019,33.511,f.L,.543,.734,TRIM)
    g=f.offset(.0,f.L,.292)
    for j in range(4):
        for dx in (-.621,.621):
            window(g,5.347+dx,34.133+3.571*j,1.046,1.937,'Sash','Band',3,-1,2,False)
    door(g,2.753,28.983,1.428,2.633,'Wood','Pumice')
    for x in [5.916,8.578]:
        window(g,x,29.738,1.839,1.716,'Door','Dressed',3,0,2,False,lit=.657)
        g.b('Wood',x,.377,31.786,2.361,.731,.208,TRIM)
    wall_lamp(g,3.706,31.263)
    group(M+'/06  Garden wall and north corner')
    f=backing(304084598,[5,6],23.874,50.754,54.341,'Stuart',False,(),[3,7])
    for j,n in [(5,2),(6,8)]:
        g=f[j]
        h=29.071 if j==5 else 26.639
        g.pane('Stuart',0,g.L,16.629,h,0.,WALL)
        rowlights(g,h,50.728,n,7,'Whinstone',0,3,1.138,'Sash B','Coping')
        for x in (.211,g.L*.673):
            branch(g,x,26.781,50.779,True,False,'Pipe')
            chimney(*g.p(x,-3.177),54.861,g.a+pi*.5,2.278,.821,5.484,5,'Whinstone')
        if j==6:
            pitch(g,50.721,6.761,3.563,'Blue slate','Royal')
            door(g,17.721,24.392,1.344,2.495,'Oxblood','Band')
            wall_lamp(g,16.568,26.671)
    fs=backing(288512452,[4],30.762,48.141,51.296,'Lime harl',True,[1],[0,3,5])
    g=fs[4]
    facade(g,27.586,48.199,'Lime harl',[(32.372+3.34*k,1.186,1.808)for k in range(5)],1,2,'Sash','Coping')
    door(g,1.019,30.874,1.177,2.246,'Door','Sill')
    # A closed cast-iron gate to James’ Court, beyond the museum entrance.
    g=Frame((-184.664,-97.518),(-182.77,-97.366))
    railing(g,29.798,2.361,.011,'Iron dark',.154)
    for u in [0.,g.L]:
        g.b('Stuart',u,.0,30.373,.423,.516,4.081,TRIM)
        g.b('Coping',u,.01,32.437,.549,.651,.156,TRIM)
    g=Frame((-183.642,-99.173),(-180.902,-99.022))
    g.b('Stuart',g.L*.5,-.772,35.222,g.L,1.637,15.415,WALL)
    g.b('Lime harl',1.217,-.602,42.082,1.862,1.668,5.46,WALL)
    for z in [33.892,37.087,40.713]:
        window(g.offset(.0,g.L,.269),1.416,z,.784,1.677,'Sash B','Band',2,1,1,False)
    pitch(g,44.813,1.968,.853,'Roof','Band')
    door(g,1.34,30.664,1.285,2.384,'Wood','Coping')
    for j in range(6):
        g.b('Granite',1.366,.224+j*.331,30.48-.171*j,2.246,.381,.411,TRIM)
    f=Frame((-183.839,-99.148),(-189.331,-98.886))
    f.b('Stuart',f.L*.5,.0,29.894,f.L,.348,3.119,WALL)
    railing(f,31.47,1.14,.103,'Iron',.184)
def northbank():
    group(M+'/07  The north houses')
    for i,k,e,peak,m in [(288352162,2,41.914,45.446,'Ashlar'),(288352163,1,47.736,51.847,'Whinstone')]:
        edges=backing(i,[0,k] if k==2 else [k,6],23.482,e,peak,m,True,[],[1,3] if k==2 else [0,2])
        f=edges[k];L=f.L
        if i==288352162:
            h=40.251
            g=f.offset(0.,5.66,.287)
            rowlights(g,28.136,h,2,3,'Stuart',0,2,1.221,'Sash B','Sill')
            g.pane('Stuart',0.,g.L,24.,28.169,.017,WALL)
            worn_stones(g,27.394,h,.417,-1,'Sill')
            gable(g,2.819,40.133,5.493,3.873,'Ashlar',.597,'peak',.074,'Coping',False,True)
            for x in [1.178,4.553]:
                window(g.offset(0.,g.L,.173),x,40.423,1.179,1.864,'Sash B','Band',2,1,1,False)
            for x in [1.173,4.591]:
                chimney(*g.p(x,.041),43.592,g.a,1.573,.621,3.311,3,'Whinstone')
            f.pane('Rubble',.0,5.783,22.369,e,0,WALL)
            q=f.offset(5.637,L)
            h=40.146
            rowlights(q,28.292,h,2,3,'Stuart',-1,2,1.262,'Sash','Dressed',False)
            q.pane('Stuart',0.,q.L,22.,28.341,0.,WALL)
            gable(q,3.637,h-.09,3.796,3.723,'Ashlar',.568,'peak',.097,'Coping')
            for x in [1.275,3.481,4.815,6.622]:
                window(q,x,28.327,.797,1.486,'Sash B','Dressed',3,0,2,False)
                lattice(q,x,28.327,.768,1.486)
            door(q.offset(0.,q.L,.241),1.731,27.789,1.186,2.21,'Wood','Band')
            wall_lamp(q,2.777,30.317)
            for x in [1.191,5.493]:dormer(q,x,40.116,1.516,1.716,-.455,'Sill','peak','Sash B',2)
            pipework(f,5.581,27.789,41.851,.417,.078,'Cast')
            pitch(f,40.252,7.533,3.372,'Roof','Stuart',False)
            f.pane('Ashlar',0,f.L,40.103,41.856,.0,WALL)
        else:
            h=31.113
            f.pane('Stuart',0,L,21.323,h,0,WALL)
            rowlights(f,h,e,6,5,m,1,3,1.026,'Sash','Band')
            for x in [1.029,5.081,7.291,8.816,12.259,14.63]:
                window(f,x,28.643,1.026,1.739,'Sash','Band',2,0,1,False)
            door(f,9.794,28.415,1.063,2.429,'Wood','Band')
            steps_to(f,9.81,28.422,2.118,.456,3)
            for a in [0.,5.992,10.854,15.954]:
                branch(f,a,27.667,e)
            gable(f,7.826,e-.277,4.083,4.327,'Stuart',.757,'step',.058,'Band')
            for x in [2.512,7.89,12.817]:
                dormer(f,x,e-.185,1.641,1.618,-.546,'Band','peak','Sash B',1)
            smoke(f,e,27.627)
            g=Frame((-158.144,-83.838),(-158.178,-80.916))
            g.b('Whinstone',g.L*.5,.0,28.293,g.L,.253,1.543,TRIM)
            railing(g,29.033,1.103,.087,'Iron',.164)
            g=Frame((-160.464,-84.041),(-158.144,-83.838))
            railing(g,27.829,1.879,.02,'Iron dark',.143)
            q=Polygon([(-161.,-84.381),(-158.,-85.149),(-145.031,-86.412),(-143.891,-81.744),(-160.51,-80.071)])
            paving(q,'Flag D',lambda x,y:courtz(x,min(y,-84.))+.027,.374,k='Door steps',side=True)
        q=edges[0 if k==2 else 6];L=q.L
        a=29.355 if i==288352162 else 29.614
        rowlights(q,a,e,5,4 if i==288352162 else 5,'Stuart',1,3,1.199,'Sash B','Sill')
        tenants=[('WHISKI ROOMS','Charcoal','bar'),('THE MAKAR’S REST','Oxide green','bar')] if i==288352162 else [('BEST IN SCOTLAND','Indigo','cloth'),('WHISKI SHOP','Carmine','bar')]
        fn=lambda x,y:bankz(x,y)+.171
        traders(q,tenants,a,fn,1)
        smoke(q,e,fn(*q.p(.4)))
        for x in [.381*L,.72*L]:wall_lamp(q,x,a-.851,.912,.676)
    group(M+'/08  The descent to the Mound')
    # The registered footway doubles back down 22 nosings by the museum and four more to North Bank Street.
    def flat(x0,y0,x1,y1,h):
        box('Flag B',(x0+x1)*.5,(y0+y1)*.5,h-.338,x1-x0,y1-y0,.676,.0,TRIM)
    def run(p,q,s,t,n,w):
        steps(p,q,s,t,n,w,'Granite')
        for a in [-.506,.506]:
            r=Frame(p,q).offset(0.,None,w*a)
            beam('Sill',r.p(0,0,s+.031),r.p(r.L,0,t+.028),.141,.319,TRIM)
    run((-174.759,-83.656),(-174.759,-82.853),27.659,27.121,3,1.844)
    flat(-175.643,-82.858,-173.468,-81.042,27.121)
    run((-175.644,-81.935),(-177.478,-81.935),27.121,25.869,7,1.857)
    flat(-179.161,-82.879,-177.471,-81.046,25.869)
    run((-178.285,-81.047),(-178.285,-77.623),25.869,23.914,12,1.727)
    flat(-183.862,-81.069,-179.134,-76.702,23.893)
    flat(-179.167,-77.623,-173.232,-74.337,23.899)
    flat(-177.512,-81.038,-173.353,-77.594,23.879)
    flat(-183.861,-76.708,-179.168,-74.268,23.888)
    flat(-183.994,-74.353,-173.231,-71.082,23.794)
    run((-178.59,-71.087),(-178.59,-69.649),23.794,23.028,4,3.177)
    f=Frame((-178.594,-69.656),(-178.727,-65.413))
    fit_strip(Frame(f.p(.0,-1.551),f.p(.0,1.551)),f.p(f.L,-1.604),f.p(f.L,1.607),
              lambda x,y:lerp(23.025,bankz(x,y)+.143,smoothstep((y+69.639)/4.1)),9)
    for u,v,h in [((-183.976,-82.959),(-179.184,-82.978),26.936),
            ((-173.474,-81.006),(-177.493,-81.027),26.544),((-177.479,-81.013),(-177.479,-77.521),25.473),
            ((-183.983,-71.105),(-180.137,-71.071),23.762),((-177.034,-71.001),(-173.287,-71.002),23.757)]:
        g=Frame(u,v)
        g.b('Stuart',g.L*.5,-.134,h-1.795,g.L,.291,3.581,WALL)
        ledge(g,h,'Coping',.213,.129)
        railing(g,h+.049,.909,.046,'Iron',.166)
    for x,y in [(-175.481,-73.013),(-181.941,-78.472)]:
        copygroup('Library/Arboretum/Privet',(x,y,23.693),1.475,(1.063,1.013,1.394))
    post(-182.171,-76.855,23.881,3.5)
def build():
    rng.seed(1622)
    museum();court_flags();rooms();northbank()
    world.status()
