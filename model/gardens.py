"""East Princes Street Gardens. Individual branch systems, physically modelled leaf clusters and mapped trees."""
from siteplan import *
import land
from scipy.ndimage import maximum_filter,gaussian_filter
from collections import Counter
D='14  East Princes Street Gardens'
LIB='Library/Arboretum/'
bark='Bark'
twig='Branch'
def offset(p,r,a,z):return p[0]+cos(a)*r,p[1]+sin(a)*r,p[2]+z
def axis_leaf(m,p,a,l,w,slope=.0,twist=.1,k='Leaves',crease=False):
    # Mid-rib is inclined. Side angles are independent of the parent shoot.
    c,s=cos(a),sin(a)
    dx,dy,dz=c*l*cos(slope),s*l*cos(slope),l*sin(slope)
    u,v=-s*w*.5,c*w*.5
    h=w*.5*twist
    x,y,z=p
    a0=(x+dx*.47+u,y+dy*.47+v,z+dz*.47+h)
    b0=(x+dx*.508-u,y+dy*.508-v,z+dz*.508-h)
    tip=(x+dx,y+dy,z+dz-.12*w)
    if crease:
        q=(x+dx*.523,y+dy*.523,z+dz*.523+.133*w)
        face(m,[p,b0,tip,q],key=k);face(m,[p,q,tip,a0],key=k)
    else:
        face(m,[p,b0,tip,a0],key=k)
def crooked(p,q,jitter,n):
    a=rng.uniform(0,tau);h=rng.uniform(.311,.993)*jitter
    return [p]+[offset(along(p,q,i/n),rng.uniform(.71,1.14)*sin(pi*i/n)*jitter,a+sin(i*1.783)*.63,sin(tau*i/n)*h*.59) for i in range(1,n)]+[q]
def bough(ps,r0,r1,mat='Branch',sides=6,k='Windbreak',uneven=.0):
    # Continuous tapered branch with a soft flare at the junction.
    n=len(ps)-1;prev=None
    rag=[1+rng.uniform(-uneven,uneven)for i in range(sides)] if uneven else [1.]*sides
    for j,p in enumerate(ps):
        t=unit(sub(ps[min(j+1,n)],ps[max(j-1,0)]))
        if not j:u=unit(cross((.778,.143,-.326),t))
        v=unit(cross(t,u))
        u=cross(v,t)
        r=lerp(r0,r1,j/n)*(1.16 if j==0 and r0>.063 else 1.)
        ring=[]
        for a,(x,y) in enumerate(circle(sides)):
            w=r*rag[a]
            ring.append((p[0]+(x*u[0]+y*v[0])*w,p[1]+(x*u[1]+y*v[1])*w,p[2]+(x*u[2]+y*v[2])*w))
        if prev:ribbon(mat,prev,ring,True,True,k)
        if j==n:face(mat,ring,key=k)
        prev=ring
def branch_leaf(p,direction,l,tones,size,dense,crinkle=False,k='Leaf blades'):
    # Paired leaves branch out from the tip of a year-old shoot.
    n=round(rng.uniform(.72,1.28)*dense)
    a=direction+rng.uniform(-.966,.966)
    lift=l*rng.uniform(-.43,.95)
    q=offset(p,l,a,lift)
    if n>=10:
        tube(twig,p,q,.0084 if l<.63 else .011,3,.0028,cap=False,key='Fine twigs')
    else:
        q=offset(p,l*.741,a,lift*.79)
        tube(twig,p,q,.008,3,.002,cap=False,key='Fine twigs')
    base=rng.choice(tones)
    for i in range(n):
        u=(i+.381)/n
        loc=along(p,q,u)
        theta=a+(-1 if i%2==0 else 1)*rng.uniform(.59,2.05)+sin(i*2.474)*.246
        length=rng.uniform(.598,1.191)*size*(1.24-u*.311)
        ang=rng.uniform(-.89,.65)+.338*lift
        m=base if rng.random()<.66 else rng.choice(tones)
        axis_leaf(m,loc,theta,length,length*rng.uniform(.46,.927),ang,rng.uniform(-.91,.944),k,crinkle and i%3==1)
def tree(name,seed,spec='lime',close=True):
    rng.seed(seed);group(LIB+name)
    spire=spec=='poplar'
    birch=spec=='birch'
    copper=spec=='copper'
    if birch:tones=['Leaves B','Leaves C','Lime','Sycamore','Leaves A','Leaves B','Leaves E']
    elif copper:tones=['Copperleaf','Russet leaf','Leaves C','Leaves C','Lime','Senescent','Leaves B','Leaves E']
    elif spire:tones=['Foliage','Leaves B','Leaves','Sycamore','Leaves D','Leaves B']
    else:tones=['Foliage','Leaves','Holly','Leaves B','Leaves A','Leaves B','Leaves C','Sycamore']
    # Crown proportions are defined relative to a twelve metre standard. Scale is set at planting.
    flex=rng.uniform(-.74,.74);lean=rng.uniform(-1.79,1.79)
    def centre(z):
        t=max(0.,z/12.)
        return (lean*t**1.93+.149*sin(z*1.164)*t,flex*t**1.461+.273*sin(z*1.51)*t,z)
    r0=.181 if birch else .289 if not spire else .232
    bark='Bark light' if birch else rng.choice(['Trunk','Bark'])
    trunk=[centre(z)for z in [-.919,.114,.335,.78,1.422,2.097,2.874,3.411,4.121,5.066,6.113,7.177,8.031,8.63,9.372,10.158,10.659]]
    bough(trunk,r0,.026,bark,12,'Bole and roots',.187)
    for j in range(8):
        a=j*tau/8+rng.uniform(-.317,.317);b=rng.uniform(.417,1.409)
        p=[offset((0,0,0),r0*.31,a,b),offset((0,0,0),r0*.77,a,.246),offset((0,0,0),r0*2.48,a+rng.uniform(-.241,.165),-.033),offset((0,0,0),r0*4.48,a,-.439)]
        bough(p,r0*.58,r0*.205,bark,6,'Bole and roots')
    # A few snapped branches below the crown.
    for j in range(rng.randint(3,7)):
        a=rng.uniform(0,tau);h=rng.uniform(1.75,5.782)
        p=centre(h);q=offset(p,rng.uniform(.232,.474),a,.511)
        bough([p,q],.109,.047,bark,7)
    n=(18 if not spire else 20) if close else 15
    for j in range(n):
        u=(j+rng.random()*.633)/n
        z=lerp(3.174,10.152,u) if not spire else lerp(1.653,10.784,u)
        a=j*2.39996+rng.uniform(-.38,.38)
        r=(1.431 if spire else 3.424 if birch else 3.882)*sqrt(max(.024,1.03-((u-.205)*1.173)**2))
        if birch:r*=.863
        length=r*rng.uniform(.662,1.137)
        rise=lerp(1.866 if not spire else 2.361,.929,u)*rng.uniform(.438,1.425)
        root=centre(z)
        base=offset(root,.443*length,a+rng.uniform(-.15,.151),.491*rise)
        end=offset(base,.323*length,a+rng.uniform(-.419,.419),.416*rise)
        stem=crooked(root,base,.187,3)[:-1]+crooked(base,end,.231,4)
        thick=(.119 if not birch else .078)*(1.114-u*.698)
        bough(stem,thick,.023,bark,7 if close else 5,'Primary branches',.112)
        # Scaffold branches subdivide; less ordered sprays on the exposed southern edge.
        for k in range(6 if close else 5):
            loc=stem[2+k];o=k/5.
            v=a+(-1 if k%2 else 1)*rng.uniform(.473,1.784)*(1-o*.517)
            l=rng.uniform(.739,1.559)*(.539 if spire else .88 if birch else 1.)
            tip=offset(loc,l,v,rng.uniform(.23,1.85)*(.921+u*.09))
            arm=crooked(loc,tip,.144,3)
            bough(arm,thick*.291,.012,twig,5 if close else 4,'Secondary branches')
            if rng.random()<.044:continue
            tones2=list(tones)
            if rng.random()<.34:tones2+=([rng.choice(tones)]*4)
            if j>n*.732:tones2+=['Leaves B','Lime']
            if j<n*.18:tones2+=['Leaves D','Holly']
            for m in range(4 if close else 3):
                t=arm[[1,2,2,3][m] if close else m+1]
                a0=v+(1 if m%2 else -1)*rng.uniform(.164,2.091)
                d=rng.uniform(.378,.914)*(.799 if spire else 1.)
                tq=offset(t,d,a0,rng.uniform(-.58 if birch else -.323,.911))
                if close:bough(crooked(t,tq,.121,2),.018,.007,twig,3,'Fine twigs')
                else:tube(twig,t,tq,.014,3,.006,False,'Fine twigs')
                if rng.random()<.036:continue
                count=(6 if birch else 7) if close else 4
                for q in range(count):
                    p=along(t,tq,(q+.918)/count)
                    angle=a0+q*2.41+rng.uniform(-.367,.367)
                    size=(.169 if birch else .203) if close else .328
                    branch_leaf(p,angle,rng.uniform(.299,.774) if close else rng.uniform(.48,.829),tones2,size,(12 if birch else 14) if close else 9,False)
    # split leaders and a sparse fringe of visible twig ends
    for j in range(9):
        p=centre(rng.uniform(8.8,10.184))
        a=j*2.398
        q=offset(p,rng.uniform(.744,1.394),a,12.063-p[2]+rng.uniform(-.653,.417))
        stem=crooked(p,q,.169,4)
        bough(stem,.047,.008,twig,4,'Fine twigs')
        for k in range(4):
            t=stem[1+k];v=a+k*2.399
            end=offset(t,rng.uniform(.317,.747),v,rng.uniform(-.361,.342))
            tube(twig,t,end,.011,3,.004,False,'Fine twigs')
            for q in range(5 if close else 3):branch_leaf(along(t,end,(q+1)/(5 if close else 3)),v+2.392*q,.48,tones,.171 if close else .316,11 if close else 8)
def shrub(name,seed,form='wild'):
    group(LIB+name);rng.seed(seed)
    m=['Leaves','Leaves D','Holly','Spruce','Foliage','Leaves B','Ivy']
    if form=='gold':m=['Sycamore','Oat','Senescent','Leaves B','Leaves C','Leaves E']
    if form=='heather':m=['Foliage','Heather','Holly','Flower','Heather','Leaves']
    z0=.211 if form=='heather' else .313
    for j in range(25):
        a=j*2.399+rng.uniform(-.38,.29)
        r=rng.uniform(.189,.771)
        root=offset((0,0,0),r*.554,a,-.114)
        tip=offset((0,0,0),r,a,(1.27-.69*r)*rng.uniform(.622,1.04))
        stem=crooked(root,tip,.129,3)
        bough(stem,.023,.007,'Branch',4,'Bare stems')
        for k in range(7):
            p=along(root,tip,(k+2)/9)
            branch_leaf(p,a+k*2.398,z0*rng.uniform(.517,.991),m,.159 if form!='heather' else .148,9,True)
def species():
    for name,seed,kind in [('Lime',17826,'lime'),('Plane',88217,'plane'),('Silver birch',8452,'birch'),('Beech',18961,'copper')]:
        tree(name,seed,kind)
    for name,seed,kind in [('Park elm',9468,'lime'),('Distant lime',9946,'lime'),('Poplar',19121,'poplar'),('Autumn',31918,'copper')]:
        tree(name,seed,kind,False)
    shrub('Holly',2667);shrub('Privet',2581);shrub('Gold',57753,'gold');shrub('Heather',3365,'heather')
    world.status()
def planted():
    # OSM tree centres and local canopy heights from the surface model. Buildings, rails and station roofs are masked out.
    rng.seed(18254)
    import town
    f=gaussian_filter(np.nan_to_num(dsm,nan=-13.),2.2)
    stands=[];counter=Counter()
    tree_footprints=unary_union([g for i,(g,*_)in town.parcels().items() if i not in [39044819] and g.bounds[0]<24.])
    sh.prepare(tree_footprints)
    def add_tree(x,y,h=None,kind=None,z=None,fine=None,override=False):
        if not override and tree_footprints.distance(Point(x,y))<.557:return
        if z is None:z=land.elevation(x,y)-.119
        if h is None:
            i=round((270+y)*2.);j=round((270+x)*2.)
            crown=f[max(i-5,0):i+6,max(j-5,0):j+6]
            h=np.nanpercentile(crown,84)-z if crown.size else 0
            if h<3.:h=rng.uniform(5.06,8.559)
            h=clamp(float(h),4.576,21.092)
        if fine==None:fine=(x>-68 and y<34) or x>-29
        if kind is None:
            kind=rng.choices(['Lime','Plane','Silver birch','Beech'],[5,4,4,1])[0] if fine else rng.choices(['Park elm','Distant lime','Poplar','Autumn'],[5,5,1,.883])[0]
        size=h/12.14;u=size*rng.uniform(.782,1.167)
        copygroup(LIB+kind,(x,y,z),rng.uniform(0,tau),(u,u*rng.uniform(.817,1.142),size),kind+' · %03d'%(len(stands)+1))
        stands.append((x,y,h));counter[kind]+=1
    group(D+'/01  Mapped specimens')
    for (x,y),t in points:
        if t.get('natural')!='tree' or x>1 or y< -79:continue
        if y>15 and -13.4<x and y<118:x=-13.37
        if -12.<x<1 and y>118:x=-12.48
        if x< -72 and y< -19.:continue
        if y>198 or (abs(x+72.7)<11 and abs(y-187.57)<12):continue
        if -12.<x<1. and y<=15:x=-13.86
        if -18.<x and 6.<y<29.:
            add_tree(x,y,9.72 if y>17. else 7.846,'Plane' if y>17 else 'Silver birch');continue
        if -53.<x<-20 and y<9. and y>-11.:
            add_tree(x,y,clamp((abs(x)-21)*.532+6.536,5.,17.241),'Lime' if x< -32 else 'Silver birch');continue
        if y>107 and x>-46:
            add_tree(x,y,rng.uniform(10.612,16.443),'Silver birch' if x>-20 else 'Plane');continue
        add_tree(x,y)
    group(D+'/02  Southern bank')
    # Fill interstitial crowns and small volunteer trees on the retaining bank.
    for x,y,r in [(-14.6,17.,6.74),(-19.019,11.6,9.286),(-21.36,18.724,8.179),(-27.2,12.482,10.472),(-26.7,21.,11.855),(-35.,12.,15.461),(-47.56,6.106,18.58),(-59.8,3.,17.127),(-69.653,10.,15.211),(-42.15,19.812,10.43),(-32.947,24.414,7.719),(-51.,22.,7.274)]:
        add_tree(x,y,r,fine=x>-44.)
    for x in np.arange(-213.,-56.,8.11):
        for y in (sample(land.rail_s,x)-3.627,sample(land.park_edge,x)+4.831):
            if any(dist((x,y),a)<6.9 for a in stands):continue
            add_tree(x+rng.uniform(-2.1,2.1),y,clamp(level(x,y,False)-land.elevation(x,y),6.118,18.711),fine=False)
    group(D+'/03  North slope')
    for x in np.arange(-213.,-28.,8.511):
        y=sample(land.rail_n,x)+4.478
        if any(dist((x,y),a)<6.88 for a in stands):continue
        add_tree(x,y,rng.uniform(8.66,15.36),fine=False)
    for x,y,h in [(-16.,146.042,12.7),(-24.526,159.55,14.541),(-35.19,166.704,18.434),(-13.3,125.32,14.201),(-17.785,127.,11.033),(-49.66,163.45,13.288)]:
        add_tree(x,y,h,'Silver birch' if x>-24 else 'Plane')
    group(D+'/04  Advocates gardens and the streets')
    for x,y,h in [(-58.572,-27.516,11.057),(-59.263,-33.821,14.278),(-63.204,-21.784,12.217),(-74.09,-24.3,14.49),(-80.81,-42.43,15.82),(-81.007,-31.683,16.763),(-70.32,-51.062,10.521),(-86.9,-47.805,9.688),(-28.213,-47.03,6.59),(-81.016,-53.3,13.239),(-55.627,-47.624,8.713)]:
        add_tree(x,y,h)
    for x,y,h,z in [(19.788,-142.832,7.226,zhigh(19.788)+.131),(174.946,-176.483,7.412,18.59),(174.26,-155.613,8.731,19.042),(-6.321,-99.99,7.349,22.7),(119.927,-109.021,9.113,19.328),(116.063,-99.487,8.414,17.036),(117.034,-93.46,6.972,15.588),(-175.892,-69.041,12.544,19.603),(-190.629,-102.96,8.71,30.847)]:
        add_tree(x,y,h,'Silver birch' if x>0 else 'Lime',z=z,override=True)
    group(D+'/05  Woodland understorey')
    for x0,x1,count in [(-91.,-14.43,105),(-206.,-91.,72)]:
        for _ in range(count):
            x=rng.uniform(x0,x1);r=rng.random()
            a,b=sample(land.park_edge,x),sample(land.rail_s,x)
            y=lerp(a+.927,min(a+5.621,b-1.139),r) if rng.random()<.48 else lerp(b-5.576,b-1.088,r)
            if not land.garden(x,y):continue
            s=rng.uniform(1.047,3.609)
            copygroup(LIB+rng.choice(['Holly','Privet','Privet','Holly','Gold']),(x,y,land.elevation(x,y)-.123),rng.uniform(0,tau),(s,s*.938,s*rng.uniform(.722,1.383)))
    for x in np.arange(-53.41,-86.,-.89):
        y=-20.+rng.uniform(.875,3.469)-.108*(-53-x)
        z=land.elevation(x,y)
        s=rng.uniform(1.21,2.826)
        copygroup(LIB+rng.choice(['Holly','Privet','Gold']),(x,y,z-.3),rng.uniform(0,tau),(s,s*.781,s*1.339))
    world.prop['Trees']=len(stands)
    print('Trees planted',counter,flush=True)
    world.status()
def build():
    species();planted()
