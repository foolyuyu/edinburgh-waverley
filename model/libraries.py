"""George IV Bridge. Offices, the hotel, and two very different public libraries.

Georgian ashlar at the north end gives way to the thin stone veil of the hotel
and the deep carving of the Victorian and twentieth-century libraries.
"""
from bowmasonry import *
from market import screen
from square import column
from council import parapet
from terrace import terrace_table
from westbow import compressed_arc,floret
from crossing import dome
G='23  George IV Bridge'
sites={42967867,42121790,42121791,642262949,242905257,286118212}
def pavement(x,y):return gz(x,y)+.145

def glazed(f,b,e,count,lit=False,flutes=0,metal='Gunmetal',depth=-.217,frame=True):
    L=f.L
    if frame:
        p=[f.p(u,0,z)for u,z in [(0,b),(L,b),(L,e),(0,e)]]
        q=[f.p(u,depth-.035,z)for u,z in [(0,b),(L,b),(L,e),(0,e)]]
        ribbon('Coping',p,q,True,key=TRIM)
    if lit:
        g=f.offset(0,L,depth-.026)
        shop_room(g,.052,L-.052,b,e,'cafe',True,2.088,1,'')
        typ='Shop glass'
    else:typ=['Pane pale','Pane grey','Pane pale','Pane grey','Pane blue','Mirror','Honey' if rng.random()<.063 else 'Pane']
    screen(f,b,e-b,count,1,metal,typ,depth)
    if flutes:
        u=L/count
        for j in range(count):
            if flutes==1 and j%2==0:continue
            x=u*(j+.5)
            f.b('Bronze',x,depth+.101,(b+e)*.5,u-.091,.044,e-b,IRON)
            for k in range(7):
                f.b('Brick' if (k+2*j)%4 else 'Pot',x,depth+.141,lerp(b,e,(k+.5)/7),u-.119,.033,(e-b)/7-.013,TRIM)
def stonepanel(f,u,v,b,t,m='Pumice',d=0):
    if u+.004>=v or b+.004>=t:return
    f.b(m,(u+v)*.5,d-.15,(b+t)*.5,v-u,.297,t-b,WALL)
    # Saw-cut joints in thin cladding.
    k=max(1,round((t-b)/.762))
    for j in range(1,k):f.b('Sill',(u+v)*.5,d,(t-b)*j/k+b,v-u,.007,.013,TRIM)
    for j in np.arange(u+2.39,v-.112,2.4):f.b('Sill',j,d,(b+t)*.5,.017,.008,t-b,TRIM)
def parapet_cap(f,z):
    f.b('Zinc',f.L*.5,-.189,z,.035+f.L,.488,.105,ROOF)
def hotel():
    group(G+'/01  Over the arcade/01  The hotel on George IV Bridge')
    i=42967867
    fs=measured(i);L=fs[11].L
    m='Pumice'
    # The Royal Mile banking hall is cut away at the corner. Plate glass sits two metres behind the piers.
    f=fs[11]
    def pier(f,a,b,base,top):
        stonepanel(f,a,b,base,top,m)
        f.b(m,(a+b)*.5,-.553,(base+top)*.5,b-a-.015,.654,top-base,WALL)
        f.b('Band',(a+b)*.5,-.334,base+.528,b-a+.024,.786,1.139,TRIM)
    levels=[34.014,37.71,40.828,43.986,47.313,50.517]
    for part,(a,b,n) in enumerate([(0,4.291,0),(4.291,15.551,4),(15.551,20.12,0),(20.12,32.59,7),
                                 (32.59,37.552,0),(37.552,48.422,5),(48.422,L,0)]):
        g=f.offset(a,b);w=g.L;z=pavement(*g.p(w*.5))
        h=34.014 if part>=2 else 31.618
        if n:
            for j in range(3):
                u=j*w/3;v=(j+1)*w/3
                inset=-1.821 if part==3 else -.316
                pier(g,u,u+.519,z-1.283,h)
                glazed(g.offset(u+.519,v),z-.317,h,2,part==1,0,depth=inset)
                g.b('Brass',.5*(u+v)+.22,inset+.068,z+.742,v-u-.616,.036,.058,IRON)
            b0=31.618 if part==1 else levels[0]
            seq=[31.618,34.86,38.092,41.363,44.64,47.92] if part==1 else levels
            for j,(lo,hi) in enumerate(pairs(seq)):
                stonepanel(g,0,w,lo,lo+.419)
                if j==4 and part!=1:
                    glazed(g,lo+.419,hi,n*2,False,0,'Steel',-.671)
                    continue
                for k in range(n):
                    u=k*w/n;v=(k+1)*w/n
                    stonepanel(g,u,u+.277,lo+.416,hi)
                    glazed(g.offset(u+.277,v-.008),lo+.415,hi,1,False,2 if k%2 else 0)
                if n%2==0:stonepanel(g,w-.299,w,lo+.417,hi)
            top=50.552 if part!=1 else 47.92
            if part==1:
                glazed(g,top,50.532,8,False,0,'Nickel',-.94)
            parapet_cap(g,50.581)
        else:
            high=52.023 if part!=0 else 50.438
            if part==6:
                for u in (0.,w-.957):pier(g,u,u+.913,z-1.47,h)
                glazed(g.offset(.913,w-.956),z-.23,h,4,False,0,depth=-2.758)
                g.b('Zinc',w*.5,-1.,h,w,2.311,.224,TRIM)
                g.txt('BANK OF SCOTLAND',w*.52,h+.589,.033,.512,'Ink blue','Sans',w-.616,.022)
            else:
                stonepanel(g,0,w,z-2.001,h)
                if part==2:
                    screen(g.offset(.81,w-.747),z,3.09,2,2,'Gunmetal','Pane blue',.054)
                elif part==4:
                    g.b('Charcoal',w*.5,-.044,z+2.622,2.76,.317,4.705,TRIM)
                    g.txt('R A D I S S O N',w*.5,z+2.674,.126,.158,'White','Sans',2.184,.012)
                    g.txt('C O L L E C T I O N',w*.5,z+2.347,.126,.115,'White','Sans',2.171,.01)
            for j,(lo,hi) in enumerate(pairs([h,37.15,40.866,44.936,48.46,high])):
                if part==6 and j==0:stonepanel(g,0,w,lo,hi);continue
                u=w*(.35 if part!=6 else .724);ap=min(1.492,w*.268)if j%3==0 else .76 if j%2 else .329
                stonepanel(g,0,u-ap*.5,lo,hi)
                stonepanel(g,u+ap*.5,w,lo,hi)
                stonepanel(g,u-ap*.5,u+ap*.5,lo,lo+.649)
                stonepanel(g,u-ap*.5,u+ap*.5,hi-.917,hi)
                glazed(g.offset(u-ap*.5,u+ap*.5),lo+.641,hi-.905,1,metal='Bronze')
            parapet_cap(g,high)
    for u in [21.073,24.511,27.91,31.371]:
        f.b('Bronze',u,1.065,33.327,.306,2.967,.311,IRON)
        f.b('White light',u,1.318,33.161,.113,2.23,.045,IRON)
    f.b('Skylight',26.18,1.126,33.216,10.49,2.817,.107,GLASS)
    group(G+'/01  Over the arcade/02  Bank and recessed corner')
    for j in [12,13,14,15,16,0]:
        q=fs[j];w=q.L
        if j!=0:
            pier(q,0,w,28.56,52.007)
            if j==12:plaque(q,w-.872,33.167,'GEORGE IV BRIDGE',1.71,.181)
            continue
        pier(q,0,.865,28.53,51.444);pier(q,w-.877,w,28.381,51.583)
        glazed(q.offset(.87,w-.866),29.884,34.01,5,False,depth=-2.369)
        q.b('Pumice',w*.5,-1.207,34.414,w,2.551,.878,WALL)
        q.txt('BANK OF SCOTLAND',w*.447,34.449,.112,.439,'Ink blue','Sans',6.875,.015)
        for level,(lo,hi) in enumerate(pairs([34.809,37.993,41.191,48.544,51.432])):
            if level==0:
                glazed(q.offset(.865,w-.88),lo,hi,8,False,0,'Bronze',.03)
                for k in range(4):
                    x=1.81+k*1.886
                    q.b('Wood B',x,.188,lo+.536,1.825,.102,1.067,TRIM)
                    q.b('Brass',x-.909,.244,(lo+hi)*.5,.091,.438,hi-lo,IRON)
                continue
            if level==3:
                glazed(q.offset(.865,w-.88),lo,hi,7,False,0,'Gunmetal',-1.303)
                q.b('Tin',w*.5,-1.311,hi,w-.694,2.944,.216,ROOF)
                continue
            stonepanel(q,.853,w-.864,lo,lo+.458)
            for k in range(4):
                x=.861+k*1.921
                stonepanel(q,x,x+.593,lo+.454,hi)
                glazed(q.offset(x+.593,x+1.889),lo+.454,hi,1)
        parapet_cap(q,51.591)
    group(G+'/01  Over the arcade/03  Return on Victoria Terrace')
    for j in [4,5,6,7,8,9,10]:
        q=fs[j];w=q.L
        h=48.688 if j in (4,5,10) else 51.1
        if j in (7,8,9):
            stonepanel(q,0,w,24.98,h)
            parapet_cap(q,h)
            continue
        n={4:2,5:4,6:5,10:4}[j]
        z=terracez(*q.p(w*.5))
        q.b('Basalt',w*.5,-.087,z-.936,w,.442,1.931,TRIM)
        t=31.531
        for k in range(n):
            x=k*w/n;y=(k+1)*w/n
            stonepanel(q,x,x+.47,z-.684,t)
            glazed(q.offset(x+.47,y),z-.197,t,2,True,0,'Charcoal')
        if j in (6,10):
            q.b('Sash black',w*.5,.068,t-.367,w,.214,.827,TRIM)
            q.txt('P I Z Z A E X P R E S S',w*.5,t-.421,.192,.32,'Cream','Sans',w-.66,.013)
        for k in range(n):
            a=k*w/n;b=(k+1)*w/n
            if k==0 and j!=10:
                stonepanel(q,a,b,t,h)
                glazed(q.offset(.713,1.917),h-6.955,h-1.007,1,False,2,'Gunmetal',.069)
                continue
            level=[31.531,34.627,37.991,41.177,44.423,47.376,h]
            for p,(u,v) in enumerate(pairs(level)):
                if (p==0 and j==6) or p==5:
                    glazed(q.offset(a,b),u,v,2,False,(1 if j==6 and p==0 else 0),'Zinc',-.281)
                    continue
                stonepanel(q,a,b,u,u+1.008)
                gap=.715
                for x,y in [(a,a+gap),(b-gap,b)]:stonepanel(q,x,y,u+1.008,v)
                glazed(q.offset(a+gap,b-gap),u+1.006,v,1,False)
        parapet_cap(q,h)
        if j in (5,6):
            for k in (0,1):
                terrace_table(q,k*3.741+1.489,1.136,terracez,2)
    for j in [1,2,3]:
        q=fs[j]
        facade(q,23.711,48.793,'Station',[(z,1.499,1.956) for z in (28.04,31.921,35.217,38.503,41.813,45.241)],
               round(q.L/3.571),0,'Sash dark','Band',-1,1)
    triangulated('Leaded',plot(i),48.552,key=ROOF)
    for x,y,w,d,t in [(-140.815,-180.891,14.912,49.613,50.78),(-156.038,-185.385,13.541,10.884,49.881)]:
        box('Zinc',x,y,(48.25+t)*.5,w,d,t-48.25,.058,ROOF)
    for j in range(9):
        f.b('Gunmetal',7.187+j*4.663,-7.567,51.424,2.679,2.821,1.737,ROOF)
        for k in range(4):f.b('Steel',7.167+j*4.663,-6.128,51.639+k*.108,2.731,.065,.029,ROOF)

def relief(f,x,z,j):
    """A varying relief silhouette in each of the seven tall recesses."""
    q=f.offset(x-.711,x+.711,.067);u=.711
    q.b('Base',u,.03,z+3.885,1.429,.231,7.753,WALL)
    q.b('Royal',u,.116,z+3.787,1.198,.097,7.574,WALL)
    q.ring('Sill',u,z+3.908,.196,1.452,7.81,.139,.179,TRIM)
    h=z+3.22+sin(j)*.108;a=(-1)**j
    # Corbel, robe and its flutes
    q.panel('Band',[(u-.326,h),(u-.153,h-.462),(u+.193,h-.492),(u+.344,h)],.121,.491,ORN)
    q.panel('Pallor',[(u-.354,h-.018),(u+.326,h),(u+.271,h+1.439),(u+.396,h+2.418),
            (u+.18,h+2.622),(u-.15,h+2.585),(u-.456,h+2.349),(u-.183,h+1.126)],.118,.402,ORN)
    for k in range(6):
        offset=(k-2.5)*.096
        q.line('Royal' if k%2 else 'Band',u+offset,h+.094,u+offset*.64+a*.081,h+1.596,.391,.075,.044,ORN)
    ball('Pallor',q.p(u+.044*a,.327,h+2.863),(.239,.228,.348),10,ORN)
    ball('Band',q.p(u+.049*a,.308,h+3.07),(.268,.202,.163),8,ORN)
    ball('Royal',q.p(u+.064*a,.562,h+2.817),(.068,.076,.079),6,ORN)
    for s in (-1,1):
        hand=h+1.526+(j+2*s)%3*.356
        pipe('Pallor',[q.p(u+s*.269,.301,h+2.441),q.p(u+s*.362,.429,h+1.685),q.p(u+s*.169,.644,hand)],.114,7,ORN)
        ball('Royal',q.p(u+s*.154,.645,hand),.117,7,ORN)
    if j%2==0:
        q.b('Band',u,.683,h+1.884,.401,.168,.545,ORN)
        q.ring('Sill',u,h+1.875,.775,.351,.51,.041,.059,ORN)
    else:
        q.line('Band',u-.29,h+1.122,u+.24,h+2.701,.746,.084,.093,ORN)
    scallop(f,x,z+8.572,.492,.196,5+j%3,'Coping')
def standards(f,x,b,h,j):
    # Text and both faces of the cloth turn through 90 degrees at the building line.
    q=Frame(f.p(x,.266),f.p(x,1.439));w=q.L
    for v in [b-.193,b+h+.141]:
        q.b('Steel',.582,0.,v,1.36,.058,.063,IRON)
        for u in [.109,.545,1.009]:q.b('Steel',u,0,v+.032,.028,.036,.41,IRON)
    for p in [q,Frame(q.p(w),q.p(0))]:
        col=['French blue','Bow red','Bow blue','Amber','French blue','Blue enamel'][j]
        p.b(col,w*.5,.023,b+h*.5,w,.028,h,SHOP)
        p.ring('White',w*.5,b+h*.5,.042,w-.098,h-.211,.018,.009,SHOP)
        p.txt(['National Library of Scotland','Exhibitions','Reading Rooms','A nation in print',
                'Collections','National Library of Scotland'][j],w*.5,b+h*.5,.051,.36,'Cream','Roman',h-.603,.001,'Vertical')
def nls():
    group(G+'/02  National Library/01  Stone halls')
    fs=measured(42121791);f=fs[11];w=f.L
    # Front of library, between the two lower side pavilions.
    a=10.785;b=w-10.578
    for q in [f.offset(0,a),f.offset(b,w),fs[10],fs[0].offset(0,15.1)]:
        c=q.L;z=26.635 if q.p(0)[1]>-258. else 25.514
        n=round(c/3.956);base=z+1.414
        facade(q,5.913,38.694,'Royal',[(base,1.711,4.125)],n,2,'Sash B','Sill',0,3,.086)
        for j in range(n+1):pilaster(q,c*j/n,z+.046,37.988,.382,.191,'Royal')
        for j in range(n):
            x=c*(j+.5)/n
            for t in range(1,6):
                q.b('Sash B',x,.017,base+.692*t,1.723,.062,.042,TIMBER)
            q.ring('Coping',x,36.542,.051,2.237,1.228,.111,.112,TRIM)
            for u in [-1.,0.,1.]:
                scallop(q,x+u*.572,36.542,.251,.106,4,'Coping',True)
        ledge(q,z+.56,'Band',.271,.244)
        cornice(q,37.993,.429,.287,'Sill',False)
        parapet_cap(q,38.684)
    for i in [2,3,4,5,6,7,8,9]:
        q=fs[i]
        e=21.526 if i in [2,3]else 37.432 if i<=7 else 41.83
        n=max(1,round(q.L/3.846))
        if q.L<2:q.pane('Royal',0,q.L,5.811,e,0.,WALL)
        else:facade(q,5.9,e,'Stuart',[(11.42+3.121*k,1.421,1.917)for k in range(int((e-10.1)/3.121))],n,0)
    fs[1].pane('Stuart',0,fs[1].L,5.62,20.701,0.,WALL)
    fs[0].pane('Stuart',15.076,fs[0].L,5.608,21.076,0.,WALL)
    triangulated('Zinc',plot(42121791),20.848,key=ROOF)
    f.b('Leaded',w*.5,-7.803,38.447,w-.118,15.505,.329,ROOF)
    f.b('Royal',w*.5,-12.811,30.807,b-a-.187,24.363,27.743,WALL)
    f.b('Sill',w*.5,-12.891,44.89,b-a-.176,25.558,.377,ROOF)
    f.b('Zinc',w*.5,-13.659,45.799,29.373,11.46,1.95,ROOF)
    for u in np.arange(a+3.871,b-3.67,5.832):
        f.b('Skylight',u,-18.566,46.741,3.335,1.966,.623,ROOF)
    group(G+'/02  National Library/02  The seven figures')
    q=f.offset(a,b);L=q.L;x=L*.5
    z=33.163
    q.pane('Royal',0,L,z-.097,44.924,0,WALL)
    for h,m,k,d in [(33.308,'Band',.361,.324),(33.619,'Royal',.238,.393),
                    (43.379,'Sill',.338,.363),(43.869,'Band',.209,.417),(44.973,'Sill',.145,.252)]:
        ledge(q,h,m,d,k)
    n=7;pitch0=4.51
    for j in range(n):
        u=x+(j-3)*pitch0
        relief(q,u,33.506,j)
        if j<6:standards(q,u+pitch0*.5,35.333,7.44,j)
    for j in range(n+1):
        u=x+(j-3.5)*pitch0
        pilaster(q,u,33.628,43.387,.913,.221,'Royal')
    for u in [.112,L-.116]:pilaster(q,u,z-.539,44.793,.563,.21,'Royal')
    group(G+'/02  National Library/03  Threshold')
    low=29.247
    openings=[(x+v,low+.132,1.672,2.522) for v in [-18.855,-11.357,-7.582,-3.859,3.859,7.582,11.357,18.855]]
    # Backing at the door is several metres inside the reveal.
    for lo,hi in [(0,x-1.16),(x+1.16,L)]:
        side=q.offset(lo,hi)
        side.pane('Royal',0,hi-lo,5.461,low,0,WALL)
        banded(side,25.18,low,'Royal',.443,1.274,.076)
        ledge(side,low-.043,'Band',.289,.172)
        ledge(side,26.21,'Coping',.191,.126)
    pierce(q,openings,low,33.204,'Royal',2,'Sash','Royal',3,0,.081)
    for u in [x-9.443,x-5.718,x+5.718,x+9.443]:
        for r in [0.,.149]:
            q.ring('Sill',u,30.721,.064+r*.25,1.368+r*2,1.818+r*2,.083,.171,TRIM)
    b0=pavement(*q.p(x))+.032
    for v in [-1.,1.]:
        q.b('Dressed',x+v*1.433,.106,b0+2.914,.489,.508,5.886,TRIM)
        q.b('Band',x+v*1.268,.351,b0+2.945,.104,.126,5.923,TRIM)
        q.b('Stuart',x+v*1.177,-1.09,b0+1.659,.133,2.347,3.426,WALL)
        q.b('Brass',x+v*1.512,.423,b0+1.511,.239,.056,.481,IRON)
    q.b('Sill',x,-.974,b0+3.292,2.48,2.783,.224,TRIM)
    q.b('Royal',x,.179,b0+4.59,2.406,.548,2.391,TRIM)
    q.ring('Band',x,b0+4.581,.48,1.663,1.773,.097,.123,TRIM)
    scallop(q,x,b0+4.657,.566,.514,7,'Sill')
    q.b('Cavity',x,-2.225,b0+1.686,2.522,.156,3.816,INT)
    q.b('Granite',x,-.913,b0-.192,2.249,2.769,.381,TRIM)
    q.b('Stuart',x,.267,b0+5.819,3.582,.378,.344,TRIM)
    q.txt('NATIONAL  LIBRARY  OF  SCOTLAND',x,32.611,.14,.588,'Bronze','Sans',13.566,.054)
    for sign in [-1.,1.]:
        a=x+sign*3.727
        q.b('Gunmetal',a,.117,b0+1.593,2.272,.264,1.315,SHOP)
        q.txt('NATIONAL  LIBRARY  OF  SCOTLAND',a,b0+2.104,.262,.089,'Cream','Sans',2.151,.003)
        for j in range(3):
            u=a+(j-1)*.697
            q.b(('Ink blue','Petrol','Carmine')[j],u,.246,b0+1.462,.651,.088,.943,SHOP)
            q.txt(['IMPRINT','THE  MAP ROOM','WORD'][j],u,b0+1.647,.301,.078,'Cream','Sans',.572,.002)
            for k in range(6):
                q.b('Paper',u,.297,b0+1.198+k*.042,.417 if k%3==0 else .509,.008,.009,SHOP)
    for j in range(2):
        a,b=f.p(19.39+1.146*j,2.536)
        copygroup(LIB+'K6 • 1935',(a,b,pavement(a,b)-.02),f.a+.053*j)
    for u in (25.339,26.761,38.563,39.983):
        a,b=f.p(u,1.384)
        p=pavement(a,b)
        spindle('Pumice',a,b,[(p-.231,.202),(p+.217,.14),(p+.329,.094),(p+.363,.076)],8,key=TRIM)
    from gateway import flag
    flag(f,w*.5,-1.971,44.937,5.719,.819)

def cupola():
    x=-144.712;y=-265.66;a=.066
    def boxring(z,w,h,m='Band'):
        box(m,x,y,z,w,w,h,a,ROOF)
    boxring(44.034,10.643,4.573,'Ashlar')
    boxring(46.456,11.325,.463,'Band')
    boxring(46.844,11.798,.415,'Sill')
    for j in range(4):
        u=a+pi*.5*j
        f=frame_at(x+sin(u)*5.387,y-cos(u)*5.387,u,10.83)
        for t in (.836,9.997):
            pilaster(f,t,42.531,46.373,.736,.576,'Pale')
            finial(f.p(t,.481,46.763),1.193,'Sill')
        q=f.offset(1.891,8.965,.071)
        pediment(f,5.332,46.889,9.348,3.179,'Pallor',.577)
        archfill(f,5.332,46.976,1.236,.624,'Pane grey')
        arch(f,5.332,46.976,1.247,.262,.751,'Sill')
        for k in range(3):ironlight(q,q.L*(k+.5)/3,45.196,42.649,.849,'Sash B','Dressed','Pane chapel')
    # Hipped spire over the reading room. The top of this roof is well above street eaves.
    for k in range(24):
        t=k/24.;r=8.181-5.364*t
        spindle('Blue slate',x,y,[(46.82+t*6.37,r+.052),(46.821+(k+1)*6.37/24,r-.228)],4,key=ROOF,offset=a+pi/4)
    for u,v in circle(4,a+pi/4):
        beam('Leaded',(x+8.218*u,y+8.218*v,46.838),(x+2.8*u,y+2.8*v,53.214),.117,.166,ROOF)
    boxring(53.219,4.48,.366)
    for j in range(4):
        h=a+pi*.5*j
        f=frame_at(x+sin(h)*2.027,y-cos(h)*2.027,h,4.11)
        parapet(f,.056,4.048,53.419)
        f.b('Band',.094,.17,54.022,.289,.487,1.366,TRIM)
        finial(f.p(.092,.133,54.616),.712,'Sill')
    for r,z,h in [(1.591,54.038,2.825),(1.072,57.084,1.914)]:
        spindle('Sill',x,y,[(z-.821,r),(z-.136,r*1.117),(z,r*1.144)],8,key=ORN,offset=a+pi/8)
        pts=regular(x,y,r,8,a+pi/8)
        for j,(p,w) in enumerate(cycle(pts)):
            f=Frame(p,w);c=f.L*.5
            column(f,0,.008,z,h-.413,.113)
            arch(f,c,z+h-.687,c-.126,.161,.111,'Pale',1.,9,True,-.19,False)
            if r<1.26:f.pane('Pane',0,f.L,z,z+h,-.089,GLASS)
        spindle('Pallor',x,y,[(z+h-.203,r*1.071),(z+h-.126,r*1.147),(z+h+.081,r*1.173)],8,key=ORN,offset=a+pi/8)
    dome((x,y),59.17,1.111,1.169,'Zinc',12,.737)
    tube('Cast',(x,y,59.282),(x,y,61.737),.031,7,key=IRON)
    ball('Brass',(x,y,61.33),.151,8,IRON)
def patterned(f,w,b,h,div=3):
    # Deeply set, mullioned transom lights.
    x=f.L*.5
    f.b('Band',x,.011,b+h*.5,w+.499,.283,h+.386,TRIM)
    for i in range(div):
        s=w/div
        c=x-w*.5+(i+.5)*s
        f.pane('Pane grey' if i%2 else 'Pane chapel',c-s*.5,c+s*.5,b,b+h,.155,GLASS)
        for q in [-1,0,1]:
            f.b('Sash B',c+q*s*.456,.169,b+h*.5,.024,.042,h,TIMBER)
        for z in np.arange(b+.691,b+h,.718):f.b('Sash dark',c,.187,z,s,.049,.024,TIMBER)
        if i:f.b('Sill',c-s*.5,.196,b+h*.5,.18,.287,h+.141,TRIM)
    for q in [-1,1]:
        f.b('Royal',x+q*(w*.5+.081),.208,b+h*.5,.173,.191,h+.079,TRIM)
        f.b('Dressed',x+q*(w*.5+.197),.112,b+h*.5,.083,.398,h+.162,TRIM)
    ledge(f,b-.096,'Coping',.326,.221,x-w*.5-.278,x+w*.5+.27)
    ledge(f,b+h+.11,'Band',.361,.273,x-w*.5-.244,x+w*.5+.244)
    if h>2.39:
        f.b('Sill',x,.229,b+h*.66,w+.194,.289,.167,TRIM)
        ledge(f,b+h*.66+.081,'Pallor',.369,.087,x-w*.5-.1,x+w*.5+.081,0)
def libraryface(f,n,front=False,west=False):
    L=f.L;w=L/n;z=25.437;m='Station'
    f.pane(m,0,L,6.983,41.196,0,WALL)
    ledge(f,z+.487,'Band',.271,.282)
    ledge(f,z+1.,'Sill',.278,.12)
    for h,wid,dep in [(32.781,.394,.438),(34.474,.244,.227),(39.917,.289,.384),(41.135,.484,.466)]:
        cornice(f,h,wid,dep,'Sill',h in (32.781,41.135))
    for j in range(n):
        q=f.offset(j*w,w*(j+1));x=w*.5;r=min(1.791,.34*w)
        if front:
            # The central door bears the carved inscription.
            head=30.456
            lightfan(q,x,head,r,.169,'Oxide green','Pane chapel',r*.942,7)
            arch(q,x,head,r,.192,.319,'Pallor',.944,17,True,-.061)
            arch(q,x,head,r+.196,.087,.371,'Band',.944,19,False,.057,False)
            ledge(q,head-.066,'Coping',.357,.159,x-r-.113,x+r+.113)
            if j==1 or n==1:
                door(q,x,z-.066,2.135,3.774,'Wood B','Sill',True,'',.179)
                for c in (-1,1):
                    q.b('Glass',x+.418*c,.313,z+1.818,.682,.046,2.742,GLASS)
                    q.b('Brass',x+.205*c,.361,z+1.524,.027,.059,1.081,IRON)
                q.b('Sill',x,.168,29.917,2*r,.301,.747,TRIM)
                for no,text in enumerate(['LET','THERE','BE','LIGHT']):
                    l=x+(no-1.5)*.642
                    q.b('Pallor',l,.359,29.932,.653,.114,.354,ORN)
                    q.txt(text,l,29.936,.429,.143,'Coping','Roman',.621,.009)
                    q.b('Band',l,.429,29.762,.607,.059,.037,ORN)
                q.b('Brass',x,.363,28.252,2.119,.085,.376,SHOP)
                q.txt('CENTRAL     LIBRARY' if n>1 else 'CHILDREN’S  LIBRARY',x,28.247,.425,.171,'Sash black','Sans',1.81,.006)
                for s in [-1.,1.]:
                    wall_lamp(q,x+s*1.554,z+2.78,.664,.775,True)
            else:
                patterned(q,2*r-.431,26.467,2.612,3)
                for s in [-1.,0.,1.]:scallop(q,x+s*r*.663,29.858,.251,.241,5,'Band')
            for side in (-1.,1.):
                c=x+side*(r+.247)
                pilaster(q,c,25.512,32.254,.411,.356,'Pallor')
                scallop(q,x+side*r,31.991,.16,.299,6,'Coping',True)
        else:
            patterned(q,min(w*.61,2.896),26.836,4.543,2)
            for k in range(3):
                h=12.69+4.094*k
                window(q,x,h,w*.551,2.651,'Sash B','Coping',3,0,1,False)
        # Alternating figures supporting the roundels.
        q.ring('Band',x,33.644,.137,3.371,1.287,.114,.227,ORN)
        scallop(q,x,33.645,.558,.259,7,'Coping')
        for si in [-1,1]:
            ball('Sill',q.p(x+si*1.018,.294,33.901),(.165,.136,.166),8,ORN)
            q.line('Sill',x+si*1.29,33.101,x+si*.817,33.822,.262,.201,.246,ORN)
            q.line('Sill',x+si*1.216,33.613,x+si*.513,34.03,.281,.157,.16,ORN)
        patterned(q,min(w*.652,3.094),34.837,4.213,2)
    for j in range(n+1):
        u=j*w
        pilaster(f,u,32.84,40.703,.424,.397,'Dressed',True)
        ledge(f,39.856,'Band',.405,.238,u-.374,u+.374,2)
        if j in (0,n):
            pilaster(f,u,25.471,32.36,.719,.397,'Sill')
            f.b('Sill',u,.113,41.793,.67,.862,1.493,TRIM)
    if front or west:
        parapet(f,.267,f.L-.262,41.202)
    else:ledge(f,41.634,'Sill',.214,.737)
def central():
    group(G+'/03  Central Library/01  Carnegie library')
    fs=measured(42121790)
    f=fs[10];libraryface(f.offset(3.868,f.L),3,True)
    q=f.offset(0,3.868)
    libraryface(q,1)
    gable(q,1.93,39.62,4.636,5.107,'Royal',.533,'peak',.264,'Sill',False,True)
    patterned(q.offset(0,q.L,.285),1.681,40.112,2.333,2)
    for i in [11,12,13,9]:
        q=fs[i];libraryface(q,1 if i==12 else round(q.L/4.931),i==12,i==9)
    for i in range(9):
        q=fs[i]
        if q.L<2.691:q.pane('Ashlar',0,q.L,5.481,41.664,0.,WALL)
        else:
            facade(q,6.003,41.256,'Stuart',[(14.08+4.2*j,1.231,2.768)for j in range(6)],round(q.L/3.466),0,'Sash dark')
            cornice(q,41.124,.362,.552,'Band',False)
    triangulated('Leaded',plot(42121790),41.087,key=ROOF)
    # Junction of the two libraries. The cylindrical oriel sits within the inner corner.
    x,y=fs[11].p(1.423,.132);z=33.129
    roundtower(x,y,z,41.493,1.529,'Station','Band',0,20,True)
    for j in range(5):
        a=-.978+.579*j
        p=frame_at(x+cos(a)*1.543,y+sin(a)*1.543,a+pi*.5,1.1)
        window(p,.55,34.507,.638,3.277,'Oxide green','Band',2,1,1,False)
        scallop(p,.55,40.419,.364,.133,6,'Coping',True)
    for h in (34.441,37.889,39.738,41.368):
        spindle('Sill',x,y,[(h-.133,1.512),(h+.016,1.673),(h+.126,1.671)],20,key=TRIM)
    dome((x,y),41.557,1.702,1.463,'Band',20)
    q=fs[12];u=q.L*.53
    pitch(q,41.217,12.047,5.28,'Blue slate','Ashlar',False)
    gable(q,u,41.084,q.L*.91,6.152,'Station',.619,'peak',.117,'Sill',False,True)
    pilaster(q,u,40.068,47.581,2.17,.563,'Royal')
    for side in (-1,1):
        column(q,u+side*.94,.554,40.57,6.203,.189)
    ironlight(q.offset(0,q.L,.534),u,44.08,40.53,.613,'Sash B','Pallor')
    pediment(q.offset(0,q.L,.577),u,46.214,3.069,1.541,'Sill')
    for p in [0.,q.L]:
        chimney(*q.p(p,-1.611),43.606,q.a,1.926,.899,3.894,4,'Royal')
    group(G+'/03  Central Library/02  Library lantern')
    cupola()
    group(G+'/03  Central Library/03  Stairs and balustrade')
    for a,b in [(0,8.982),(13.398,18.325)]:
        q=f.offset(a,b,2.661)
        q.b('Station',q.L*.5,-.158,25.338,q.L,.641,1.122,WALL)
        ledge(q,25.713,'Band',.273,.135)
        parapet(q,.101,q.L-.115,25.752)
        for x in [0.,q.L]:
            pilaster(q,x,25.189,26.637,.537,.403,'Sill')
    steps_to(f,11.138,25.486,4.323,.36,2,.486)
    paving(Polygon([f.p(0,0),f.p(18.242,0),f.p(18.242,3.237),f.p(0,3.237)]),'Walk',
           lambda x,y:max(pavement(x,y),25.249),.668,k='Library steps',side=True)
    group(G+'/03  Central Library/04  The northern annexe')
    fs=backing(642262949,[0,1,2,3,4,5,6,9],25.458,41.288,44.369,'Stuart',True,[8],[7])
    q=Frame(fs[9].p(0),fs[6].p(0))
    for f,n in [(q,4),(fs[6],5)]:
        z=25.947
        f.pane('Ashlar',0,f.L,z-4.,41.562,0,WALL)
        for j in range(n):
            g=f.offset(j*f.L/n,(j+1)*f.L/n)
            if j==1 and f==q:door(g,g.L*.5,z,1.976,3.34,'Door','Sill',True)
            else:ironlight(g,g.L*.5,z+3.02,z+.747,1.09,'Sash dark','Sill','Pane grey')
            patterned(g,2.273,31.413,3.943,2)
            patterned(g,2.04,36.864,2.967,2)
            for k in [-.37,.37]:
                t=g.L*(.5+k)
                g.b('Band',t,.092,35.641,.226,.356,10.932,TRIM)
        for t in (30.991,36.116,41.461):cornice(f,t,.352,.372,'Band',True)
        parapet(f,.163,f.L-.17,41.611)
        gable(f,f.L*.5,41.577,3.114,2.721,'Royal',.247,'peak',.244,'Sill',False,True)
        scallop(f,f.L*.5,42.417,.581,.331,4,'Coping')
    plaque(q,q.L-1.431,30.348,'GEORGE IV BRIDGE',2.13,.294)
def court_end():
    group(G+'/04  Recess by the National Library')
    i=242905257
    fs=backing(i,[0,1,6,7,8,9],25.944,40.942,43.322,'Station',True,[3,5],[2])
    f=Frame(fs[6].p(0),fs[1].p(0))
    for q,n,z in [(f,3,27.128),(fs[1],5,22.617)]:
        w=q.L/n
        facade(q,13.972,40.751,'Station',[(29.148,1.512,2.019),(33.411,1.706,2.709),(37.84,1.613,2.117)],
               n,2,'Sash B','Royal',3,3,.078)
        for j in range(n):
            x=(j+.5)*w
            if n==5:window(q,x,z+1.678,1.527,2.027,'Sash B','Sill',3,0,1,False)
            if n==3 and j==1:
                door(q,x,z+.583,1.838,3.621,'Sash black','Royal',True,'',.299)
                pediment(q,x,z+4.504,2.61,.846,'Pallor',.552)
                steps_to(q,x,z+.583,2.265,.561,3,.281)
        ledge(q,31.925,'Band',.327,.42)
        ledge(q,36.884,'Sill',.244,.243)
        cornice(q,40.772,.451,.55,'Sill')
        parapet(q,.205,q.L-.174,40.979)
        pipework(q,.221,24.8,40.048,.268,.071,'Pipe',.236)
    # Sunken passage between the office return and the library. Handrails flank the change of level.
    f=Frame((-107.246,-194.257),(-106.671,-209.149));L=f.L
    w0=22.628
    p=Polygon([f.p(0),f.p(L),f.p(L,-21.934),f.p(.0,-21.934)])
    paving(p,'Flag B',lambda x,y:w0-.024*(x+106.),.892,k='Service court',side=True)
    p=Polygon([f.p(1.,-6.),f.p(L-2.,-6.),f.p(L-2.,-16.),f.p(1.,-16.)])
    paving(p,'Grass',lambda x,y:w0+.062-.024*(x+106.),.891,k='Library lawn',side=True)
    for j in range(14):
        u=L*j/14;v=L*(j+1)/14;z0=pavement(*f.p(u));z1=pavement(*f.p(v))
        f.b('Stuart',(u+v)*.5,.008,(z0+21.372)*.5,v-u+.023,.42,z0-21.372,WALL)
        f.b('Coping',(u+v)*.5,.0,z0+.137,v-u+.015,.504,.374,TRIM)
        if j!=13:
            railing(f.offset(u,v),(z0+.28,z1+.28),1.041,0,'Iron',.156,0)
    path=Frame((-105.537,-208.56),(-105.944,-200.744))
    n=23;top=pavement(*path.p(0))
    for i in range(n):
        z=lerp(top,w0,i/n)
        path.b('Granite',path.L*(i+.5)/n,0.,(z+21.663)*.5,path.L/n+.011,1.878,z-21.663,TRIM)
    railing(path,(top,w0),1.043,.934,'Iron',.185)
    f.b('Walk',L-.621,.033,top-.156,1.094,2.342,.278,TRIM)
def cowgate():
    group(G+'/05  The Cowgate arch')
    # Arch barrel seen at the foot of the libraries, with a deep stone string on either face.
    y=-281.506
    x=g4x(y);angle=.0638
    def point(u,v,h):
        return(x+u*cos(angle)-v*sin(angle),y+u*sin(angle)+v*cos(angle),h)
    n=27;r=5.742;b=15.026
    for side in [-1,1]:
        a=angle+.5*pi*side
        t=frame_at(*point(side*11.481,0.,0)[:2],a,16.772);u=t.L*.5
        cutround(t,u,r,7.127,b,24.691,'Stuart',-.691,r)
        arch(t,u,b,r,.684,.262,'Sill',1.,n,True,-.13)
        arch(t,u,b,r+.679,.179,.351,'Band',1.,n,False,-.126,False)
        f=t.offset(0,t.L,.09)
        for k in range(12):
            x0=(k+.5)*f.L/12
            f.b('Royal',x0,.081,22.889,1.331,.307,.69,TRIM)
            f.b('Band',x0,.252,22.956,1.407,.253,.382,TRIM)
        for h,z0 in [(21.841,.332),(23.443,.484),(24.692,.419)]:
            ledge(t,h,'Band',z0,.297)
        parapet(t,.031,t.L-.149,24.863)
        for q in [0,t.L]:
            pilaster(t,q,9.782,25.573,.871,.541,'Sill')
    for sign in [-1,1]:
        box('Royal',*point(.0,sign*(r+.783),12.201),22.647,1.584,6.357,angle,WALL)
    for i in range(n):
        def p(k,s):
            a=pi*k/n
            return point(s*11.289,cos(a)*r,b+r*sin(a))
        face('Close',[p(i,-1),p(i,1),p(i+1,1),p(i+1,-1)],key='Soffit')
def build():
    rng.seed(1833)
    hotel()
    nls()
    central()
    court_end()
    cowgate()
    world.status()
