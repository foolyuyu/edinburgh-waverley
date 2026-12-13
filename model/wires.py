"""A pair of contact wires, stop furniture and an articulated low-floor Edinburgh tram."""
from shop import *
import land
from land import zp,yp
import crossing
L='Library/Transport/'
S='11  Princes Street'
A='01  Steel shell'
W='02  Glazing'
M='03  Livery'
def body(lend,front):
    length=lend
    for s in (-1,1):
        y=1.295*s
        k=length*.5
        t=Frame((k,y),(-k,y)) if s>0 else Frame((-k,y),(k,y))
        t.b('Slate silver',k,-.031,.733,length,.187,.932,A)
        t.b('Maroon',k,.058,.899,length,.046,.249,M)
        t.b('Bus slate',k,-.019,1.862,length,.208,1.682,W)
        t.b('Livery cream',k,-.067,2.866,length,.174,.341,M)
        t.b('Maroon',k,-.163,3.129,length,.427,.411,M)
        t.b('Cab trim',k,-.027,.296,length,.214,.159,M)
        bays=[(0,.71),(.71,2.116),(2.116,3.491),(3.491,length)] if length>4 else [(0,length*.5),(length*.5,length)]
        for i,(a,b) in enumerate(bays):
            mid=(a+b)*.5
            door=i in [1,2] and length>4.
            lo=.332 if door else 1.154
            if door:
                t.b('Cab trim',mid,.088,1.541,b-a,.072,2.462,W)
                t.b('Prism',mid,.123,.664,b-a-.072,.032,.584,W)
            t.b('Bus glass',mid,.098,1.893,b-a-.098,.079,1.366,W)
            t.ring('Black rubber',mid,1.893,.139,b-a-.092,1.366,.038,.026,W)
            t.b('Nickel',mid,.149,2.281,b-a-.137,.026,.033,W)
            if door:
                t.b('Indicator',mid,.155,1.181,.071,.033,.132,M)
                t.b('Black',a,.148,1.51,.047,.046,2.33,M)
            elif i==0:
                t.b('Black',mid,.149,2.416,b-a-.148,.027,.228,M)
                t.txt('Newhaven',mid,2.416,.166,.136,'Bus display','Condensed',b-a-.176,.002,M)
        for u in np.arange(.336,length-.233,.793):
            t.b('Upholstery',u,-.473,.882,.473,.476,.413,'Seats')
            t.b('Blue fabric',u-.177,-.477,1.286,.167,.481,.741,'Seats')
            t.cyl('Gilt',u,-.83,.434,2.641,.021,6,'Seats')
        if front:
            t.txt('EDINBURGH   TRAMS',length*.802,.687,.112,.158,'Maroon','Sans',1.423,.003,M)
    box('Bus slate',0,0,2.84,length,2.49,.435,0,A)
    box('Cab trim',0,0,3.171,length,2.092,.437,0,A)
    box('Slate silver',0,0,3.421,length-.308,1.746,.19,0,A)
    box('Slate silver',0,0,.486,length,2.56,.384,0,A)
    for x in [-1.351,1.351]:
        for s in [-1,1]:
            y=.722*s
            tube('Tyre',(x,y-.089,.31),(x,y+.089,.31),.281,12,key='Wheels')
    for y in [-.6,0,.6]:
        box('Cab trim',.14,y,3.525,length*.671,.348,.036,0,A)
def nose():
    # Curved, narrow-ended running cab with a tall sloping windscreen.
    cap=[(-1.363,-1.28),(-.219,-1.261),(.44,-1.169),(1.012,-.964),(1.306,-.688),(1.381,-.288),(1.381,.288),(1.306,.688),(1.012,.964),(.44,1.169),(-.219,1.261),(-1.363,1.28)]
    slabs=[(.171,-.107,.963,'Cab trim'),(.302,.014,.986,'Cab trim'),(.434,.053,1.,'Slate silver'),(.917,.091,1.016,'Maroon'),(1.096,.092,1.016,'Livery cream'),(1.252,.086,1.011,'Cab trim'),(2.676,-.316,1.,'Mirror glass'),(2.912,-.408,.998,'Cab trim'),(3.079,-.586,.991,'Livery cream'),(3.311,-.637,.968,'Maroon')]
    old=[]
    for z,t,w,m in slabs:
        pts=[(x+t*(x+1.363)/2.744,y*w,z)for x,y in cap]
        if old:ribbon(m,old,pts,True,True,W if z in [2.676,2.912] else A)
        old=pts
    face('Maroon',old,key=A)
    f=Frame((0,0),(0,1))
    f.b('Black',0,1.089,2.586,1.326,.091,.316,M)
    f.txt('Newhaven',0,2.598,1.142,.24,'Bus display','Condensed',1.19,.004,M)
    f.b('Cab trim',0,1.474,.748,.641,.031,.294,A)
    f.txt('261',0,1.02,1.496,.117,'Black','Sans',.26,.003,M)
    for s in [-1,1]:
        point=(1.224,.83*s,.703)
        tube('Cab trim',point,add(point,(.087,.032*s,.0)),.148,10,key=M)
        tube('Front running',add(point,(.088,.03*s,.0)),add(point,(.114,.054*s,.0)),.106,9,key=M)
        t=Frame((.36,-1.285*s),(-1.359,-1.285*s))
        t.b('Cab trim',.317,.034*s,1.954,.052,.067,1.616,W)
        beam('Cab trim',(1.099,.799*s,1.126),(.833,.784*s,2.797),.062,.062,W)
        pipe('Black',[(1.5,.389*s,1.214),(1.482,.261*s,1.332),(1.193,.45*s,2.292)],.016,5,M)
        beam('Piano',(.323,1.274*s,2.451),(.021,1.441*s,2.357),.067,.047,M)
        ball('Piano',(.062,1.443*s,2.279),(.101,.054,.187),8,M)
def stock():
    group(L+'Tram • body');body(5.178,True)
    group(L+'Tram • cab');nose()
    group(L+'Tram • bellows')
    for i in range(8):
        box('Charcoal' if i%2 else 'Cab trim',(-.338+.097*i),0,1.777,.101,2.381+.094*(i%2),2.916,0,A)
    group(L+'Tram • pantograph')
    for s in [-1,1]:
        y=s*.396
        tube('Steel',(-.762,y,.014),(1.296,y,1.013),.058,6,key=IRON)
        tube('Steel',(1.296,y,1.013),(-.323,y,2.344),.037,6,key=IRON)
        tube('Gunmetal',(-.738,y,.166),(1.249,y,1.124),.027,6,key=IRON)
        box('Black',-.313,0,2.391,.322,1.165,.082,0,IRON)
        pipe('Gunmetal',[(-.271,0,2.453),(-.271,s*.683,2.453),(-.253,s*.868,2.266)],.035,7,IRON)
def place(x=58.4,side=-1):
    group(S+'/09  Eastbound and westbound tracks')
    head=0.03418+(pi if side<0 else 0.)
    def setpart(name,t,turn=0.,dz=.0):
        a=x+side*t*cos(.03418)
        b=yp(a)+side*1.727
        z=zp(a)+.029
        slope=atan2(zp(a+.5)-zp(a-.5),1.)
        copygroup(L+'Tram • '+name,(a,b,z+dz),(0.,-side*slope*cos(turn),head+turn))
    for j in range(7):
        t=(j-3)*5.923
        setpart('body',t)
        if j<6:setpart('bellows',t+2.962)
    for s in [-1,1]:setpart('cab',s*21.716,pi if s<0 else 0.)
    setpart('pantograph',0.,0.,3.571)
def furniture(x,sign,index):
    z=zp(x)+.138
    f=frame_at(x,yp(x)+sign*9.941,.03418+(pi if sign==-1 else 0.),5.629)
    # Cantilevered glass shelters with paired uprights and a lit side map.
    for xx in (.03,f.L-.03):
        g=Frame(f.p(xx,-.787),f.p(xx,.799))
        for q in (0.,1.56):
            g.b('Gunmetal',q,-.001,z+1.198,.094,.123,2.453,IRON)
            g.b('Silver',q,-.01,z+.106,.133,.167,.217,IRON)
        g.pane('Rail glass',0,1.536,z+.231,z+2.331,.015,GLASS)
        if xx>.1:
            for j in (-1,1):
                t=g if j>0 else Frame(g.p(g.L),g.p(0))
                t.b('Charcoal',.796,.018,z+1.287,1.322,.098,1.974,SHOP)
                t.pane(['Petrol','Worn red','Blue','Forest'][index%4],.204,1.374,z+.387,z+2.177,.084,SHOP)
                for k in range(8):
                    h=(k%5)*.084+.16;u=.22+k*.139
                    t.b('Parchment',u,.086,z+.433+h*.5,.139,.006,h,SHOP)
                    t.panel('Parchment',[(u-.069,z+.433+h),(u,z+.573+h),(u+.069,z+.433+h)],.087,.09,SHOP)
                for k,name in enumerate(['EDINBURGH','FESTIVAL','AUGUST']):
                    t.txt(name,.791,z+1.916-.243*k,.099,.191,'Milk','Condensed',.973,.002)
    for u in np.linspace(0.,f.L,5):
        f.b('Gunmetal',u,-.751,z+1.238,.076,.092,2.515,IRON)
        f.b('Steel',u,0,z+2.448,.065,1.788,.127,IRON)
    for d in [-.847,.837]:
        f.b('Iron',f.L*.5,d,z+2.48,f.L+.276,.13,.169,IRON)
    f.b('Rail glass',f.L*.5,-.777,z+1.231,f.L,.004,2.268,GLASS)
    f.b('Rail glass',f.L*.5,-.074,z+2.491,f.L+.026,1.679,.018,GLASS)
    for zz in [.819,1.743]:f.b('Salt white',f.L*.5,-.77,z+zz,f.L,.019,.017,IRON)
    f.b('White light',f.L*.5,-.557,z+2.401,f.L,.056,.019,IRON)
    f.b('Amber',f.L*.5,-.419,z+.582,f.L-.714,.334,.06,TIMBER)
    for u in [.435,f.L-.431]:f.b('Cast',u,-.419,z+.292,.064,.156,.58,IRON)
    t=Frame(f.p(-1.611,-.802),f.p(-1.611,.838))
    t.cyl('Iron',.66,.071,z-.064,z+3.377,.051,8,IRON)
    for g in [t,Frame(t.p(t.L),t.p(0))]:
        u=.811
        g.b('White',u,.08,z+2.611,.918,.106,1.004,SHOP)
        g.b('Maroon',u,.146,z+2.911,.916,.033,.403,SHOP)
        g.b('Ochre',u,.143,z+2.204,.917,.021,.193,SHOP)
        g.txt('Lothian',u,z+2.91,.166,.224,'Milk','Sans',.771)
        g.txt('Princes Street',u,z+2.57,.156,.126,'Black','Sans',.843)
        g.txt('3   4   12   26   44',u,z+2.387,.158,.116,'Black','Sans',.739)
        g.txt('STOP    '+str(index+1),u,z+2.202,.161,.104,'Black','Sans',.743)
def signals(x,y,z,a):
    f=frame_at(x,y,a,2.)
    f.cyl('Charcoal',1,0,z-.271,z+4.076,.077,9,IRON)
    f.b('Black',1,.089,z+3.283,.493,.284,1.242,IRON)
    f.ring('White',1,z+3.277,.179,.586,1.327,.046,.041,IRON)
    for j,m in enumerate(['Lamp red','Cab trim','Cab trim']):
        h=z+3.629-j*.347
        tube('Black',f.p(1,.113,h),f.p(1,.274,h),.141,11,key=IRON)
        tube(m,f.p(1,.271,h),f.p(1,.283,h),.113,11,key=IRON)
        f.b('Black',1,.343,h+.126,.271,.166,.034,IRON)
    f.b('Black',.843,.101,z+1.116,.206,.227,.37,IRON)
    f.b('Ochre',.843,.229,z+1.116,.19,.067,.337,IRON)
def build():
    stock();place(73.2)
    group(S+'/10  Bus shelters and tram power')
    for k,(x,t) in enumerate([(-96.11,-1),(-37.268,1),(-17.461,-1),(24.607,1),(34.123,-1),(54.017,1),(77.411,-1),(114.358,1),(160.853,-1)]):
        furniture(x,t,k)
    x0=-245.
    for sign in [-1,1]:
        for a in np.arange(-245.,163.,2.):
            b=a+2.
            def contact(x):
                return x,yp(x)+sign*1.727,zp(x)+6.053-.082*sin((x-1)*pi/27)**2
            tube('Iron',contact(a),contact(b),.017,5,key=IRON)
        for x in range(-242,164,27):
            p=(x,yp(x)+sign*1.727,zp(x)+6.053)
            for s in [-1,1]:
                tube('Steel',p,(x,yp(x)+sign*1.727+s*.696,zp(x)+6.462),.019,5,key=IRON)
    for x in range(-242,240,27):
        f=Frame((x,yp(x)),(x+1.,yp(x+1.)))
        z=zp(x)
        for s in [-1,1]:
            u=8.732*s
            v=u-s*2.946
            f.cyl('Charcoal',0,u,z-.14,z+1.196,.159,10,IRON)
            f.cyl('Zinc',0,u,z+6.217,z+8.04,.101,8,IRON)
            tube('Gunmetal',f.p(0,u,z+7.693),f.p(0,v,z+8.069),.049,6,key=IRON)
            tube('Steel',f.p(0,u,z+7.286),f.p(0,lerp(u,v,.53),z+7.926),.032,6,key=IRON)
            for d in [2.81,3.67]:
                p=f.p(0,u-s*d,z+8.022)
                ball('Gunmetal',p,(.114,.579,.081),8,IRON)
                ball('Porcelain globe',add(p,(0,0,-.053)),(.104,.49,.055),8,IRON)
            # Cream kerb lines separate the bus lanes and the cast tram road.
            for d in (7.578,7.781):
                beam('Ochre paint',f.p(0,s*d,z+.028),f.p(26.963,s*d,zp(x+27)+.028),.073,.019,TRIM)
    for x in [-76.571,-66.58,-6.711,6.937,49.64,61.531,128.91,135.394,185.91,221.81]:
        for side in [-1.,1.]:
            signals(x,yp(x)+side*8.647,zp(x)+.151,pi/2 if side>0 else -pi/2)
    for x in [-71.61,.711,55.548,132.311,200.472]:
        g=Frame((x,yp(x)),(x+1.,yp(x+1.)))
        z=zp(x)
        for s in [-1.,1.]:
            for i in range(17):g.b('White paint',2.211*s,i*.909-7.239,z+.043,.142,.154,.009,TRIM)
    group('10  North Bridge/08  Northern crossing')
    for y in (168.,204.):
        for s in (-1,1):signals(crossing.axis(y)+s*8.041,y,crossing.upper(y)+.166,pi if s<0 else 0.)
    # Continue the carriageway to the signal line and lay a continuous northern pavement.
    for x in range(-128,173,3):
        t=Frame((x,yp(x)),(x+3.,yp(x+3.)))
        t.b('Walk',t.L*.5,-17.786,zp(x)-.122,t.L+.04,2.247,.482,WALL)
    for y in range(216,235,2):
        z=crossing.upper(y)
        box('Asphalt',crossing.axis(y),y+.946,z-.191,15.171,2.029,.4,.006,WALL)
