"""The 1890s North Bridge and Scotsman offices. A second level over Market Street."""
from crown import *
import market
N='10  North Bridge'
def axis(y):
    return 208.61-.0064*(y+19.918)
def upper(y):
    return sample([(-145,17.774),(-126.559,17.258),(-82.,15.948),(-19.918,13.967),(20.,12.353),(97.,9.317),(149.85,7.572),(207.487,6.848),(222.,6.956)],y)
def pier(y,z,width=6.811):
    x=axis(y)
    box('Whinstone',x,y,(z-10.81)*.5,23.476,width,z+11.0,0,WALL)
    for d in [-11.34,11.34]:
        spindle('Whinstone',x+d,y,[(-11.73,3.127),(z-4.582,2.939),(z-4.301,2.973),(z-4.121,2.701),(z-1.729,2.658),(z-1.21,2.778),(z-.97,3.02)],12,key=WALL)
        for h,r in [(-3.46,2.887),(-1.006,3.148)]:
            spindle('Band',x+d,y,[(z+h-.14,r),(z+h+.077,r*1.057)],12,key=TRIM)
    for h in np.arange(-9.416,z-4.5,.771):box('Band',x,y,h,23.54,width+.05,.059,0,TRIM)
    box('Dressed',x,y,z-.743,24.912,width+.719,.873,0,TRIM)
def deck():
    group(N+'/01  Stone abutments and upper street')
    # Clear the original lower Market Street before fitting the road above.
    for y0,y1 in [(-140.36,-19.98),(-19.98,149.85),(149.85,215.74)]:
        steps=ceil((y1-y0)/2.998)
        for j in range(steps):
            a=lerp(y0,y1,j/steps);b=lerp(y0,y1,(j+1)/steps)
            z0=upper(a);z1=upper(b)
            def span(d,h,w,t,m,k):
                beam(m,(axis(a)+d,a,z0+h),(axis(b)+d,b,z1+h),w,t,k)
            span(0,-.355,23.764,.719,'Asphalt',WALL)
            for s in [-1,1]:
                span(9.667*s,-.029,4.402,.349,'Walk',WALL)
                span(7.43*s,.058,.207,.214,'Kerb B',TRIM)
                if j%3==0:span(s*3.72,.009,.122,.018,'White paint',TRIM)
                span(s*6.978,.011,.098,.022,'Ochre paint',TRIM)
                if y0<0 and a>=-19.99:
                    for h,w,m in [(-.711,.364,'Blue'),(-.536,.082,'White rail'),(-.249,.32,'Claret'),(.108,.292,'White rail')]:
                        span(11.894*s,h,.478,w,m,TRIM)
                    span(11.778*s,.811,.321,1.29,'Pumice',TRIM)
                    span(11.81*s,1.482,.404,.149,'Claret',TRIM)
                    span(11.811*s,1.597,.424,.09,'White rail',TRIM)
                    mid=(a+b)/2
                    for c in (a,mid):
                        x=axis(c)+11.963*s;z=upper(c)
                        box('Blue',x,c,z+.853,.624,.251,1.47,0.,TRIM)
                        box('Gilt',x,c,z+1.542,.665,.311,.057,0.,TRIM)
                    box('Peacock',axis(mid)+11.955*s,mid,z0-.626,.203,b-a,.618,0,TRIM)
                    if j%8==1:
                        x=axis(mid)+s*10.972;z=upper(mid)
                        spindle('Cast',x,mid,[(z,.201),(z+1.47,.168),(z+1.639,.14),(z+6.492,.089),(z+6.689,.138),(z+7.263,.121)],10,key=IRON)
                        spindle('Gilt',x,mid,[(z+6.789,.135),(z+6.848,.123)],12,key=IRON)
                        tube('Iron',(x,mid,z+6.923),(x-s*1.571,mid,z+6.938),.056,7,key=IRON)
                        ball('Gas',(x-s*1.484,mid,z+6.592),(.33,.33,.368),11,IRON)
            if b<=-19.901 or a>=149.841:
                z=(z0+z1)*.5
                box('Base',axis(a),(a+b)*.5,(z-6.9)*.5,23.419,b-a+.027,z+6.3,0,WALL)
    group(N+'/02  Three iron arches')
    marks=[-19.59,36.74,93.996,149.853]
    for d,y in enumerate(marks):pier(y,upper(y),7.847 if d in (0,3) else 5.684)
    for a,b in pairs(marks):
        origin=a+2.737;span=b-a-5.579
        for off in [-11.76,-7.7,-3.81,.0,3.81,7.7,11.76]:
            def h(u):
                y=origin+u*span
                return upper(y)-2.827-8.821*((u-.5)*2)**2
            def knot(u,d=0.,dz=0.):
                y=origin+u*span
                return (axis(y)+off+(1 if off>0 else -1)*d,y,h(u)+dz)
            outer=abs(off)>11.
            n=36 if outer else 24
            for j in range(n):
                u=j/n;v=(j+1)/n
                beam('Iron green',knot(u),knot(v),.611,1.412,WALL)
                if outer:
                    for m,d,dz,r in [('White rail',.334,.503,.267),('White rail',.334,-.316,.573),('Claret',.34,-.734,.228),('Gilt',.349,.707,.052)]:
                        beam(m,knot(u,d,dz),knot(v,d,dz),.132,r,TRIM)
                    if j%2==0:beam('Iron',knot(u,-23.521,-.405),knot(u,0,-.405),.165,.25,IRON)
            for j in range(17):
                u=j/16
                x,y,z=knot(u,0,.57);top=upper(y)-.794
                box('Iron green',x,y,(z+top)/2,.511,.556,top-z+.059,0,IRON)
                if outer:
                    box('White rail',x+(1 if off>0 else -1)*.288,y,(z+top)/2,.097,.146,top-z+.079,0,IRON)
                    if j<16:
                        cy=y+span/32
                        t=frame_at(axis(cy)+off,cy,pi*.5 if off>0 else -pi*.5,span/16)
                        arch(t,t.L/2,upper(cy)-2.132,t.L*.44,.215,.281,'Blue',.793,10,False,-.163)
                        arch(t,t.L/2,upper(cy)-2.132,t.L*.392,.104,.307,'White rail',.846,10,False,.159)
            if outer:
                for u in [.042,.958]:
                    x,y,z=knot(u,.414,1.514)
                    t=frame_at(x,y,pi*.5 if off>0 else -pi*.5,2.)
                    for r,m,d in [(1.476,'Blue',.021),(1.292,'White rail',.093),(1.181,'Claret',.132),(.865,'Brass',.201)]:
                        tube(m,t.p(1.,-.33,z+2.315),t.p(1.,d,z+2.315),r,16,key=ORN)
                    finial((x,y,upper(y)+1.453),1.12,'Gilt')
    world.status()
def dome(p,z,r,h,m='Smoke',n=20,finial_scale=.911):
    x,y=p
    spindle(m,x,y,[(z+t*h,q*r)for t,q in [(-.07,.916),(.0,1.),(.067,1.031),(.122,.958),(.356,.91),(.539,.764),(.81,.492),(.901,.277),(.947,.174),(1.,.086)]],n,key=ROOF)
    for dx,dy in circle(8):
        pipe('Leaded',[(x+dx*q*r,y+dy*q*r,z+t*h)for t,q in [(.09,1.006),(.354,.918),(.558,.786),(.814,.519),(.925,.21)]],.051,5,ROOF)
    finial((x,y,z+h-.111),r*finial_scale,'Band',ORN)
def office():
    group(N+'/03  The Scotsman · curved parapets and newspaper office')
    a=(197.01,-22.461);b=(181.81,-22.613)
    f=Frame(a,b)
    facade(f,12.211,37.594,'Royal',[(14.764,1.581,2.794),(21.666,1.697,2.667),(27.115,1.788,3.481),(32.61,1.733,3.209)],3,2,'Sash','Dressed',3,1)
    for z in [17.685,21.292,25.294,25.662,36.598]:ledge(f,z,'Sill',.51,.427,style=2)
    for j in range(3):
        x=(j+.5)*f.L/3.
        arch(f,x,17.409,.825,.354,.272,'Sill',.861,13)
        archfill(f,x,17.409,.802,.126,'Pane blue',.819,13)
        pediment(f,x,30.992,2.196,.85,'Dressed',.345)
    for j in range(4):
        x=lerp(1.274,f.L-1.274,j/3)
        spindle('Dressed',*f.p(x,.527),[(25.612,.667),(25.988,.608),(26.337,.528),(26.401,.439),(35.652,.357),(35.746,.437),(35.854,.457),(36.147,.532),(36.478,.657)],14,key=ORN)
        for v0 in (26.331,35.952):f.b('Pallor',x,.482,v0,1.158,1.227,.176,ORN)
    cornice(f,37.058,.862,.883,'Royal',True)
    f.b('Band',f.L/2,.239,19.563,12.428,.631,2.972,ORN)
    title='THE  SCOTSMAN'
    for j,a0 in enumerate(title):
        if a0==' ':continue
        u=(j+.5)/len(title)
        f.txt(a0,lerp(2.417,f.L-2.417,u),19.127+1.916*(u-.5)**2,.747,1.012,'Gilt','Roman',.794,.054)
    for u in [2.23,f.L-2.23]:
        for j in range(8):
            radius=.214+.047*j
            a=j*pi*.471
            ball('Dressed',f.p(u+radius*cos(a),.569,19.623+radius*sin(a)),(.173,.204,.27),7,ORN)
    f.b('Royal',f.L*.5,-1.775,38.754,f.L,3.651,4.02,WALL)
    for x in [3.772,7.653,11.441]:window(f,x,37.945,1.482,2.347,'Sash','Sill',1,3,1,False)
    gable(f,.5*f.L,40.666,13.452,6.796,'Royal',.667,'peak',.17,'Dressed',True,True)
    pitch(f.offset(0,f.L,-.085),37.214,19.279,6.529,'Roof','Stuart')
    for x in [0.,f.L]:
        a0,b0=f.p(x,-.994)
        roundtower(a0,b0,20.621,37.253,1.931,'Royal','Band',0,8,True)
        roundtower(a0,b0,37.227,41.615,1.816,'Royal','Sill',0,8,False)
        dome((a0,b0),41.622,1.941,2.384,'Stuart',16)
        for dx,dy in circle(8,pi/8):
            g=frame_at(a0+dx*1.804,b0+dy*1.804,atan2(dx,-dy),1.414)
            for z in (22.34,27.705,32.891,38.344):
                window(g,.707,z,.744,1.965,'Sash','Pallor',1,0,0,False)
            if dx>.4 or dy>.4:pilaster(g,.046,37.398,41.326,.23,.169,'Band')
    # East frontage is at bridge level, the flank behind drops into the close below.
    f=Frame((197.291,-43.88),(197.007,-22.461))
    facade(f,13.023,37.465,'Stuart',[(14.337,2.32,3.327),(21.353,1.438,2.633),(26.584,1.454,3.299),(32.289,1.55,3.329)],6,1,'Sash','Royal',1,1)
    for j in range(6):
        x=f.L*(j+.5)/6
        arch(f,x,17.574,1.419,.341,.398,'Dressed',1.,15)
        archfill(f,x,17.574,1.38,.123,'Coal',.974)
        dormer(f,x,37.362,2.357,2.883,-.279,'Stuart','round','Sash')
        pilaster(f,x-1.756,14.136,17.651,.537,.345,'Band')
    for z in [17.459,19.841,20.611,25.228,31.342]:ledge(f,z,'Sill',.371,.437)
    cornice(f,37.097,.834,.797,'Dressed',True)
    for x in (2.271,11.841,19.34):chimney(*f.p(x,-8.469),45.148,f.a+pi*.5,2.617,.971,7.932,5,'Stuart')
    # Covered Scotsman Steps below the corner
    group(N+'/04  Scotsman Steps')
    p=footprint(288924177,.25);slab('North',polyps(p),-6.381,14.591,WALL)
    for a,b in cycle(polyps(p)):
        f=Frame(a,b)
        if f.L>2.:
            for z in [2.744,10.771,14.316]:ledge(f,z,'Sill',.317,.319)
            for j in range(round(f.L/2.789)):
                x=(j+.5)*f.L/round(f.L/2.789)
                for z in (3.604,7.211,11.579):
                    window(f,x,z,.937,1.793,'Sash dark','Band',2,1,1,False)
            if a[1]>-16 and b[1]>-16:door(f,f.L/2,-1.427,1.837,3.451,'Indigo','Royal',False)
    cx,cy=179.52,-16.466
    roundtower(cx,cy,-2.873,14.761,2.153,'Royal','Sill',0.,10,False)
    for j in range(5):
        a=pi*.2*j
        g=frame_at(cx+2.056*cos(a),cy+2.056*sin(a),a+pi*.5,1.311)
        for z in [2.013,6.586,11.138]:window(g,.657,z,.781,1.899,'Sash dark','Band',1,0,1,False)
    # Small octagonal drum behind the antechamber and the pyramidal roof above.
    t=Frame((173.196,-11.125),(157.036,-11.332))
    for x in [.601,15.639]:
        roundtower(*t.p(x,-2.391),22.745,35.584,1.485,'North','Band',6.401,10)
    t.b('Smoke',t.L*.5,-10.469,32.51,15.931,11.33,2.322,WALL)
    pitch(t.offset(.119,t.L-.117,-4.865),33.568,16.09,6.998,'Blue slate','North',True)
    for j in [2.,7.,13.76]:
        chimney(*t.p(j,-11.921),41.071,t.a,2.947,.997,7.608,6,'Smoke')
    world.status()
def build():
    rng.seed(1897);deck();office()
