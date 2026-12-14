"""The south side of Castlehill, including the two distinctly different
faces of the former school. Coordinates are tied to the surveyed plots.
"""
from castlefront import *

def signet(f,x):
    # Deep wrought bracket. Separate gilding, cartouches and cast finials.
    b,t=41.072,43.979
    for z in (b+.083,t-.098):
        f.b('Iron dark',x,.119,z,.149,.294,.322,IRON)
        f.b('Iron dark',x,.826,z,.079,1.618,.086,IRON)
        for s in [-1,1]:
            beam('Cast',f.p(x,.051,z+.488*s),f.p(x,1.383,z),.043,.038,IRON)
    for v in (.369,1.498):
        f.cyl('Iron dark',x,v,b-.133,t+.072,.054,9,IRON)
        finial(f.p(x,v,t+.048),.427,'Gilt')
        for z in np.arange(b,t,.112):
            tube('Gilt',f.p(x-.026,v-.046,z),f.p(x-.043,v+.055,z+.084),.014,5,key=ORN)
            tube('Gilt',f.p(x+.041,v-.046,z),f.p(x+.034,v+.061,z+.084),.014,5,key=ORN)
    f.b('Charcoal',x,.935,(b+t)*.5,.103,1.102,t-b,SHOP)
    for sign in (-1,1):
        p,q=[f.p(x+.058*sign,.935-a*.55*sign)for a in (-1,1)]
        g=Frame(p,q)
        g.ring('Gold',.55,42.568,.021,1.091,2.815,.026,.039,ORN)
        pediment(g,.55,t,.938,.538,'Iron',.061)
        finial(g.p(.55,0,t+.562),.353,'Gilt')
        for z in (41.641,42.443,43.616,43.982):g.b('Gilt',.55,.033,z,1.075,.047,.024,ORN)
        for z,r in [(42.038,.364),(43.014,.459)]:
            pts=[g.p(.55+r*a,.043,z+r*c)for a,c in circle(24)]
            pipe('Brass',pts+pts[:1],.022,6,ORN)
            for a,c in circle(10):ball('Gilt',g.p(.55+.846*r*a,.061,z+.846*r*c),.023,6,ORN)
        # A stag, branching antlers, two heraldic circlets and a coronet.
        g.panel('Clove brown',[(.444,43.107),(.654,43.107),(.577,42.759),(.512,42.759)],.056,.094,ORN)
        for s in (-1,1):
            for a,c,u,v in [(0.,-.122,.105,.009),(.105,.009,.201,.179),(.201,.179,.167,.289),(.12,.037,.098,.227),(.201,.155,.29,.206)]:
                g.line('Gilt',.55+s*a,43.074+c,.55+s*u,43.074+v,.099,.024,.024,ORN)
            g.line('Gilt',.55,43.789,.55+s*.091,43.614,.051,.044,.033,ORN)
        for i in range(5):
            u=.391+i*.079
            g.line('Gilt',u,42.046,u+.017*(i-2),42.163+.061*(i%2),.083,.043,.036,ORN)
            ball('Gold',g.p(u+.017*(i-2),.08,42.176+.061*(i%2)),.027,7,ORN)
        g.b('Gold',.55,.073,42.026,.377,.033,.046,ORN)
        g.txt('THE',.55,41.486,.071,.116,'Gilt','Roman',.56)
        g.txt('WITCHERY',.55,41.288,.071,.174,'Gilt','Roman',.941)
        g.txt('W',.55,43.777,.073,.236,'Gilt','Roman',.211)

def witchery():
    group(C+'/07  Boswell’s Court')
    fs=plainback(42997991,[7,6],34.11,51.937,'Lothian stone',[0,1,4])
    f=fs[7];L=f.L
    xs=[1.14,3.168,5.213,7.233,9.346,11.366,13.077]
    ops=[(x,z,.965,h)for x in xs for z,h in [(41.311,1.965),(44.86,1.935),(48.57,1.867)]]
    pierce(f,ops,40.826,51.936,'Pale ashlar',2,'Charcoal','Door stone',2,1,.056)
    for z in (40.838,44.436,48.134,51.701):ledge(f,z,'Door stone',.238,.236)
    for u in [0.,L-.31]:
        for i in range(27):
            w=.316+.287*(i%2)
            x=.5*w if not u else L-.5*w
            f.b('Pink sandstone',x,.013,41.09+i*.399,w,.113,.378,TRIM)
    ops=[(x,38.213+.046*x,1.149,1.507-.046*x)for x in (4.359,8.174,11.634)]
    pierce(f.offset(2.188,L),[(x-2.188,z,w,h)for x,z,w,h in ops],34.281,40.841,'Door stone',2,'Charcoal','Band',3,0,.11)
    for z in np.arange(38.117,40.83,.422):
        for a,b0 in [(0.,3.712),(5.012,7.52),(8.83,10.981),(12.289,L)]if z<39.81 else [(0.,L)]:
            f.b('Weather',(a+b0)*.5,.004,z,b0-a,.021,.015,TRIM)
    for x in (2.991,6.273,9.937,13.263):
        z=39.823
        g=f.offset(x-.428,x+.428,.174)
        g.b('Wood',.428,-.06,z,.818,.221,1.102,SHOP)
        g.ring('Brass',.428,z,.054,.765,1.081,.034,.043,ORN)
        pediment(g,.428,z+.548,.811,.447,'Wood',.085)
        g.txt('THE  WITCHERY',.428,z+.285,.082,.092,'Gilt','Roman',.666)
        for j in range(7):
            g.b('Brass',.428,.068,z+.147-j*.082,rng.uniform(.193,.553),.01,.011,ORN)
        for u in (.026,.832):finial(g.p(u,.066,z+.536),.32,'Brass')
    # A shadowed pend instead of a solid black door. Stone barrel vault returns
    # along the alley and the sign projects over the narrow pavement.
    g=f.offset(.129,2.244,.106)
    cutround(g,1.057,.837,37.781,40.137,41.21,'Door stone',-4.527,rise=.666)
    arch(g,1.057,40.137,.837,.184,.171,'Band',.797,13)
    for x in (.135,1.988):pilaster(g,x,38.171,40.145,.215,.174,'Band')
    g.txt('BOSWELL’S  COURT',1.057,41.076,.227,.144,'Gold','Roman',1.734)
    door(g.offset(0,g.L,-4.441),1.057,38.331,1.428,2.164,'Clove brown','Belfry stone')
    g.b('Walk',1.057,-2.194,38.161,1.734,4.69,.367,TRIM)
    light('Pend · warm entrance',g.p(1.,-2.58,40.241),(1.,.457,.173),74,.29)
    f.pane('Door stone',0.,.159,34.281,41.031,0.,WALL)
    signet(f,2.417)
    light('Gilded coronet',f.p(1.844,1.462,43.041),(1.,.712,.491),8.6,.332)
    wall_lamp(f,.192,40.754,.496,.47)
    for x in [1.992,4.243,6.211,8.398,10.43,12.344]:
        f.b('Black',x,.232,40.982,.222,.191,.139,IRON)
        f.b('Lamp red',x,.232,41.065,.158,.128,.034,IRON)
        light('Red uplight',f.p(x,.379,41.441),(1.,.046,.012),12.,.199)
    for x in [2.081,12.272]:pipework(f,x,41.133,51.813,.237)
    gutter(f,51.924)
    pitch(f,51.884,12.393,4.749,'Blue slate','Castle stone')
    for x in xs[1:-1]:dormer(f,x,51.834,1.446,1.501,-.308,'Pale ashlar','peak','Charcoal')
    for x in [.226,7.708,L-.214]:chimney(*f.p(x,-6.1),55.635,f.a+pi*.5,2.776,.789,2.241,5,'Castle rubble')
    g=fs[6]
    facade(g,32.917,51.937,'Lothian stone',[(v,1.027,1.673)for v in [39.161,42.451,45.845,49.242]],3,2,'Charcoal','Door stone',1,2,.129)
    plaque(g,g.L-1.286,40.321,'ROYAL MILE',1.694)
    fs=plainback(279449795,[],35.416,45.571,'Lothian stone')
    for g in fs[2:7]:
        g.b('Coping',g.L*.5,.044,45.623,g.L+.177,.386,.194,TRIM)
        if g.L>.654:
            window(g,g.L*.5,41.601,.441,2.892,'Charcoal','Band',1,0,1,False,'Pane pale')
            g.b('Iron',g.L*.5,.22,40.302,g.L+.027,.033,1.064,SHOP)
            for i in range(7):g.b('Gilt',g.L*.5,.243,40.012+i*.086,.61,.028,.009,SHOP)

def school():
    group(C+'/08  Former Castle Hill School')
    fs=plainback(303970698,[52,20,10,30,3,37,53],27.64,51.959,'Lothian stone',[54,51,0,1,2,38,50])
    f=fs[52];L=f.L;x0=L*.5
    # Six windows with pediments in the lower storey, six tripartite
    # fanlights, a short gallery, the stepped gable and a portrait roundel.
    xs=[x0+a for a in (-5.881,-3.713,-1.554,1.554,3.713,5.881)]
    ops=[(x,z,1.311,h)for x in xs for z,h in [(41.093,2.927),(46.393,3.81)]]
    pierce(f,ops,33.211,51.972,'Lothian stone',2,'Salt white','Pink sandstone',3,2,.163)
    for x in xs:
        for z,h in ((41.093,2.927),(46.393,3.81)):
            for k in (-1.,1.):
                u=x+k*.843
                for j in range(9):
                    f.b('Gatehouse red',u,.066,z+(j+.5)*h/9,.298,.205,h/9-.012,TRIM)
            f.b('Salt white',x,-.063,z+h-.752,1.315,.136,.126,TIMBER)
            ledge(f,z+h+.114,'Red stone',.247,.243,x-.943,x+.943,2)
        pediment(f,x,44.302,1.965,.587,'Gatehouse red',.323)
        f.panel('Dumfries',[(x-.766,44.388),(x+.766,44.388),(x,44.826)],.177,.211,ORN)
        trough(f,x,41.052,1.421,1)
        for k in range(5):
            u=x+(k-2)*.234
            z=41.398
            f.cyl(rng.choice(('Honey whisky','Bottle brown','Bitter')),u,-.097,z,z+rng.uniform(.189,.34),.066,9,SHOP)
        light('Whisky · display',f.p(x,.023,41.773),(1.,.397,.103),8.9,.227)
    for z,d,h in [(40.647,.28,.216),(45.954,.249,.228),(50.983,.39,.436),(51.482,.641,.314)]:
        ledge(f,z,'Red stone',d,h,-.041,L+.051,2)
    for u in np.arange(.346,L,.437):
        f.b('Gatehouse red',u,.297,51.162,.169,.549,.431,ORN)
        f.b('Pink sandstone',u,.482,51.308,.211,.266,.136,ORN)
    for x in (.166,L-.166,x0):
        pilaster(f,x,39.423,45.674,.427,.223,'Gatehouse red',True)
        f.b('Gatehouse red',x,.054,48.577,.394,.178,4.992,TRIM)
    for u in (.341,L-.341):pipework(f,u,ground_at(f,u),51.481,.351,.067,'Cast',.496)
    for j in (-1,1):
        x=x0+3.957*j
        f.txt('THE SCOTCH WHISKY' if j<0 else 'EXPERIENCE',x,45.473,.159,.447,'Bone white','Roman',6.066,.038)
        g=f.offset(x-3.294,x+3.294)
        ledge(g,52.633,'Red stone',.343,.203)
        for u in np.linspace(.127,g.L-.127,23):
            spindle('Gatehouse red',*g.p(u,.072),[(51.783,.106),(51.864,.129),(52.03,.061),(52.233,.107),(52.31,.111),(52.405,.056),(52.558,.103)],8,key=ORN)
    gable(f,x0,51.657,7.62,5.856,'Lothian stone',.796,'step',.24,'Red stone')
    for j in (-1,1):
        window(f.offset(0,L,.218),x0+j*1.153,52.607,1.247,1.434,'Salt white','Red stone',3,1,2,False)
    def relief(x,z,r):
        for radius,m,d in [(1.07,'Red stone',.338),(.957,'Pink sandstone',.406),(.86,'Smoked ashlar',.429),(.716,'Patinated bronze',.469)]:
            tube(m,f.p(x,.16,z),f.p(x,d,z),radius*r,28,key=ORN)
        for s in [-1.,1.]:
            ball('Bronze',f.p(x+.179*s*r,.538,z-.15*r),(.21*r,.067,.34*r),10,ORN)
            ball('Bronze',f.p(x+.22*s*r,.538,z+.215*r),.156*r,10,ORN)
    relief(x0,55.273,.94);relief(x0,45.377,.382)
    chimney(*f.p(x0,-.37),57.439,f.a,1.146,.716,1.411,3,'Castle stone')
    for z,w,d in [(40.15,4.274,1.67),(40.008,4.787,1.989),(39.852,5.123,2.211)]:
        f.b('Granite',x0,-.01+d*.5,z-.354,w,d,.701,TRIM)
    pitch(f,51.876,10.892,5.113,'Blue slate','Red stone')
    for j in [3,37,53]:
        g=fs[j];facade(g,26.049,51.967,'Lothian stone',[(z,1.155,2.512)for z in (32.211,36.931,41.122,46.86)],3,1,'Salt white','Red stone',2,3)
        ledge(g,51.568,'Gatehouse red',.338,.514)
    for j in [10,20,30]:
        g=fs[j];c=g.L*.5
        facade(g,26.679,51.978,'Lothian stone',[(z,1.057,2.516)for z in (32.106,36.682,41.473,46.523)],3 if j==20 else 2,2,'Salt white','Door stone',2,3,.068)
        for z in (35.582,40.477,45.391,50.773):ledge(g,z,'Castle dressing',.286,.28)
        gable(g,c,51.731,g.L+1.614,5.811 if j==20 else 3.116,'Lothian stone',.621,'step',.061,'Castle dressing')
        window(g,c,52.018,1.011,1.733,'Sash','Sill',3,4,2,False)
        if j==20:
            for u in (-.637,g.L+.684):roundtower(*g.p(u,.447),48.312,53.118,.901,'Castle dressing','Band',2.691,18,True)
            g.txt('CASTLE   HILL   SCHOOL',c,45.882,.146,.286,'Band','Roman',g.L-.439)
            pitch(g,51.961,19.125,5.347,'Blue slate','Castle stone')
    for x in (.45,L-.446):chimney(*f.p(x,-5.362),55.122,f.a+pi/2,3.215,.716,2.799,6,'Lothian stone')
    g=fs[53]
    door(g,2.221,40.427,1.722,3.023,'Iron dark','Gatehouse red')
    wall_lamp(g,3.381,43.126)
    board(g,1.23,43.477,'WHISKY','Iron','Gilt',1.171,.867)

def cannonball():
    group(C+'/09  Cannonball House and the Castle Wynd backs')
    fs=plainback(279449796,[4,5,6],33.721,50.197,'Castle rubble',[0,2,7,9])
    f=fs[5];L=f.L
    xs=[1.712,3.893,5.268,8.091,9.487,12.519,14.116]
    ops=[(x,z,.947,h)for x in xs for z,h in [(44.479,1.997),(47.775,1.863)]]
    ops.extend((x,41.972,.932,1.517)for x in xs if x>5.5)
    pierce(f,ops,34.017,50.203,'Castle rubble',2,'Bone white','Band',3,0,.069)
    for k,x in enumerate(xs):
        for z in (44.357,47.653):
            if (z>47 and k%3!=1)or(z<46 and k>0):trough(f,x,z,1.032,k)
    for j,x in enumerate([.332,6.724,11.201,L-.153]):pipework(f,x,ground_at(f,x),50.308,.167,.063,'Pipe')
    gutter(f,50.184)
    door(f,3.11,40.893,1.666,2.731,'Iron dark','Sill')
    for u in (1.895,4.315):wall_lamp(f,u,43.101,.533,.453)
    f.b('Charcoal',3.11,.194,43.923,2.216,.271,.424,SHOP)
    f.txt('CANNONBALL',3.11,43.911,.346,.218,'Gold','Roman',1.971,.015)
    f.b('Wood',1.008,.136,42.17,.862,.158,1.121,SHOP)
    f.b('Milk',1.008,.222,42.17,.764,.026,1.017,SHOP)
    for i in range(9):f.b('Iron',1.008,.243,42.436-i*.076,rng.uniform(.233,.603),.013,.013,SHOP)
    plaque(f,L-.954,43.039,'CASTLEHILL',1.568,.211)
    for x in [2.711,8.726,13.768]:dormer(f,x,50.151,1.763,1.385,-.513,'Castle rubble','peak','Salt white')
    pitch(f.offset(.027,L-1.079),50.089,10.514,4.157,'Blue slate','Castle rubble')
    pitch(fs[6].offset(.028,9.183,-.061),50.103,6.966,4.409,'Blue slate','Castle rubble')
    for x in [.153,6.886,L-.612]:chimney(*f.p(x,-5.763),53.881,f.a+pi/2,2.366,1.026,1.822,4,'Castle stone')
    for j in (4,6):
        g=fs[j];L=g.L;c=L*.5
        if j==6:
            ops=[(u,z,w,h) for u,w in [(1.633,.956),(4.433,1.21),(7.215,.866),(11.218,.974)]for z,h in [(39.868,1.629),(43.52,1.653),(46.936,1.799)] if u>2. or z>40.]
        else:ops=[(c,44.273,1.657,2.32),(c,47.587,1.498,1.914)]
        pierce(g,ops,33.771,50.209,'Castle rubble',2,'Bone white','Sill',3,1,.06)
        if j==6:
            gable(g,4.599,49.982,9.157,4.521,'Castle rubble',.451,'bare',.124,'Band')
            window(g,4.12,50.081,.783,.931,'Bone white','Band',2,1,2,False)
            for s in (-1,1):g.line('Weather',4.599,54.537,4.599+s*4.586,50.062,.133,.407,.196,ROOF)
            plaque(g,1.285,43.098,'CASTLE WYND N.',2.123)
            pipework(g,9.253,39.342,50.223)
        else:
            for u in (1.449,3.816):pilaster(g,u,44.081,46.711,.217,.233,'Pale ashlar',True)
            pediment(g,c,46.871,2.056,.483,'Dressed',.219)
            trough(g,c,44.118,1.982)
            door(g,c,40.789,1.638,2.846,'Black','Band')
    for i,j,l,b,t,d,h in [(42997995,3,2,26.741,49.126,12.824,6.063),(42997996,1,2,27.19,39.964,6.31,3.129),
                            (42997997,2,0,33.997,41.328,4.372,.168),(279449793,10,7,28.16,37.101,7.139,1.147),
                            (288701490,0,9,34.311,39.045,2.815,.391),(303970704,3,5,31.836,36.98,4.224,.781)]:
        frames=plainback(i,[],b,t,'Castle stone',[k for k in range(15)if k!=l or i!=42997995])
        if i==42997995:
            g=frames[2]
            for z in (34.6,38.31,42.041,45.467):
                if z>40:window(g,4.072,z,1.107,1.712,'Sash','Band',2,1,1,False)
                for x in (13.31,18.913):window(g,x,z,.864,1.428,'Sash','Band',2,1,1,False)
        f=frames[j];pitch(f,t-.086,d,h,'Blue slate','Castle rubble',h<3.5)
        if h>3.1:
            for x in (.43,f.L-.461):chimney(*f.p(x,-d*.52),t+h-.672,f.a+pi*.5,2.877,.87,1.932,5,'Castle stone')

def ramsay():
    group(C+'/10  Ramsay Garden')
    fs=edges(43013024);stone='Lime harl';rim='Red stone'
    for j,f in enumerate(fs):
        L=f.L
        if j in [6,7,8,9,14,15,16,17,18,19,20,21] or L<1.327:
            f.pane(stone,0,L,33.718,57.589,0,WALL)
        else:
            n=max(1,round(L/2.719));step=L/n
            ops=[((k+.5)*step,z,min(w,step*.594),h) for z,w,h in [(42.953,.941,1.533),(46.143,1.018,1.799),(49.723,1.221,1.898),(53.67,1.187,1.882)] for k in range(n)]
            pierce(f,ops,32.064,57.463,stone,2,'Bone white',rim,3,1,.092)
            if L>3.94:
                pipework(f,L-.148,41.138,57.11,.149,.056,'Clove brown')
                ledge(f,56.894,'Red stone',.367,.264)
            if j in (5,10,22,23,11):
                gable(f,L*.5,56.263,min(L,7.381),4.284,stone,.534,'peak',.169,rim)
                window(f.offset(0,L,.148),L*.5,57.202,1.364,1.387,'Salt white',rim,3,2,2,False)
                if j in (5,11,23):
                    oriel(f,L*.46,48.781,56.461,min(L*.68,3.516),.971,'Bone white','Bone white',2,False,4)
            if j in (0,2,3,11,23):
                g=f.offset(.043,L-.046,1.087)
                f.b('Weather',L*.5,.471,52.999,L,1.252,.221,TRIM)
                railing(g,53.112,.856,.036,'Iron dark',.128,1)
                for a in (.126,L-.126):
                    k=Frame(f.p(a,.001),f.p(a,1.138))
                    railing(k,53.077,.874,.0,'Iron dark',.146)
                    for z in range(4):f.b(rim,a,.461-.119*z,52.812-z*.124,.203,1.165-.182*z,.139,ORN)
        f.b('Red stone',L*.5,.021,57.388,L+.119,.44,.248,TRIM)
    triangulated('Blue slate',parcel(43013024),57.449,ROOF)
    # A hipped slate field follows the polygon, including the setback of the
    # corner turret. Distance ridges stay within the parapet at every return.
    from scipy.spatial import Delaunay
    hull=parcel(43013024)
    outline=hull.exterior
    pts=[outline.interpolate(q).coords[0] for q in np.arange(0,outline.length,.592)]
    pts+=list(polyps(hull))
    pts.extend((x,y)for x in np.arange(-382.,-362.,.535)for y in np.arange(-126.6,-103.,.535)if hull.contains(Point(x,y)))
    def roof(p):return xyz(p,57.38+min(4.342,outline.distance(Point(p))*.941))
    for a,b,c in Delaunay(np.array(pts)).simplices:
        p,q,r=pts[a],pts[b],pts[c]
        if hull.covers(Point(along(along(p,q,.5),r,1./3))):face('Blue slate',[roof(k)for k in (p,q,r)],key=ROOF)
    for n in (11,22,23):
        f=fs[n]
        for u in (1.728,f.L-1.791):dormer(f,u,57.333,1.624,1.36,-.223,rim,'peak','Bone white')
    for u,v,r,h in [(-373.862,-120.192,1.61,58.934),(-367.717,-124.735,1.613,59.133),(-367.031,-106.674,2.817,58.182)]:
        roundtower(u,v,44.916,h,r,stone,rim,3.544,24,True)
        for a in np.arange(0,tau,pi/3):
            g=frame_at(u+sin(a)*r,v-cos(a)*r,a,1.461)
            for z in (46.216,49.737,53.716,56.577):window(g,.731,z,.729,1.423,'Bone white',rim,2,1,1,False)
    for x,y in [(-378.17,-112.313),(-368.311,-114.875),(-368.136,-121.586)]:
        chimney(x,y,59.471,.18,3.411,1.041,3.311,6,stone)
    for x,y,r in [(-368.,-127.69,.814),(-375.427,-122.309,.962)]:
        copygroup(LIB+'Hanging heather',(x,y,parade(x,y)+.102),x,(2.5,2.6,2.1))
def build():
    rng.seed(1888)
    witchery(); school(); cannonball(); ramsay()
    world.status()
