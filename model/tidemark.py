"""Wear and debris at walking scale. The curb, not the camera, anchors every detail."""
from ground import *
D=M+'/09  After the storm'
def ztile(x,y):
    if -128<y<-11.4:return zroad(x,y)+.024
    return zroad(x,y)+.004
def dry_leaf(f,x,u,h,length,m,key):
    a,b=f.p(x,u)
    f=frame_at(a,b,rng.uniform(-pi,pi),length)
    X,Y=cos(f.a),sin(f.a)
    curl=rng.uniform(.07,.25)
    width=rng.uniform(.206,.42)
    def p(t,s,r):
        return f.p(length*t,length*s,h+length*(r+.037*sin(t*6.)+curl*(t-.34)**2))
    q=None
    for t,w in [(-.02,.0),(.29,.929),(.414,.718),(.682,1.04),(.838,.53),(1.,0.)]:
        ps=(p(t,-w*width,.129*w),p(t,0.,0.),p(t,w*width,.07*w))
        if q:ribbon(m,q,ps,key=key)
        q=ps
    if length>.105:beam('Bark light',p(-.24,0,0),p(.52,0,.023),.0023,.0017,key)
def leaf_litter():
    group(D+'/01  Sycamore and copper beech')
    palette=['Fallen','Fallen B','Fallen C','Foliage','Senescent','Ivy','Dun leaf','Soaked leaf','Mud','Dead oak']
    ring=LineString(lanes.exterior)
    p=0.
    count=0
    for j,ring in enumerate([LineString(s) for s in [lanes.exterior]+list(lanes.interiors)]):
        p=0.
        while p<ring.length-1.:
            p+=rng.uniform(.82,4.417)
            a=ring.interpolate(p-.766).coords[0];b=ring.interpolate(p+.079).coords[0]
            if dist(a,b)<.455:continue
            x,y=a
            if y>191 or abs(x)>211:continue
            f=Frame(a,b)
            side=1 if lanes.contains(Point(f.p(.395,.078))) else -1
            n=rng.randint(1,4)
            if x<-.4 and y>-10:n+=rng.randint(1,7)
            if rng.random()<.096:n+=rng.randint(4,10)
            for _ in range(n):
                u=rng.uniform(.084,.723)
                k=rng.random()
                d=side*(rng.uniform(.046,.312) if k<.63 else rng.uniform(.3,1.54) if k<.777 else -rng.uniform(.345,1.88))
                a,b=f.p(u,d)
                if d*side<0 and (not sidewalks.contains(Point(a,b)) or lanes.contains(Point(a,b))):continue
                if d*side>0 and not lanes.contains(Point(a,b)):continue
                h=zside(a,b)+.0125 if d*side<0 else ztile(a,b)+.002
                dry_leaf(f,u,d,h,rng.uniform(.036,.142),rng.choice(palette),'Wet leaves')
                count+=1
            # Dark crumbs of loose stone, mortar and grit in the channel below the kerb.
            if x>-113. and y<176:
                for _ in range(rng.randint(2,6)):
                    t=rng.uniform(.027,f.L-.014)
                    u=side*rng.uniform(.019,.169)
                    a,b=f.p(t,u)
                    h=ztile(a,b)+.002
                    radius=rng.uniform(.004,.029)
                    ball(rng.choice(['Grout','Bark','Pumice','Joint','Mud']), (a,b,h),(radius,.824*radius,.51*radius),4,'Gutter grit')
            if rng.random()<.29:
                for _ in range(rng.randint(3,8)):
                    root=f.p(rng.uniform(.241,.414),-side*.286)
                    if not sidewalks.contains(Point(root)):continue
                    h=zside(*root)+.007
                    w=rng.uniform(.004,.013)
                    tip=add(root,(rng.uniform(-.081,.081),rng.uniform(-.052,.052)))
                    face(rng.choice(['Foliage','Fallen B','Senescent','Lime']),[xyz(root,h),xyz(add(root,(w,w*.69)),h),xyz(tip,h+rng.uniform(.022,.103))],key='Grass at the joints')
    world.prop['Fallen leaves']=count
def tarstrip(ps,w,m,key='Bitumen and seams',z=.006):
    prev=None
    for j,p in enumerate(ps):
        t=turn(ps[max(0,j-1)],ps[min(j+1,len(ps)-1)])
        q=(w*.5*sin(t),-w*.5*cos(t))
        row=[]
        for d in [-1,1]:
            a,b=p[0]+q[0]*d,p[1]+q[1]*d
            row.append((a,b,zroad(a,b)+z))
        if prev:face(m,[prev[0],prev[1],row[1],row[0]],key=key)
        prev=row
def mend(x,y,length,width,angle,coat='Surface repair',joint=True):
    p=frame_at(x,y,angle,length)
    def pts(t,sign):
        return p.p(t,sign*width*.5+rng.uniform(-.027,.027))
    front=[];back=[]
    for v in np.linspace(0.,length,2+round(length/.309)):
        front.append(pts(v,-1.))
        back.append(pts(v,1.))
    for i in range(len(front)-1):
        def v(p):return xyz(p,zroad(*p)+.005)
        face(coat,[v(front[i]),v(back[i]),v(back[i+1]),v(front[i+1])],key='Resurfacing')
    if joint:
        for seq in [front,back,[front[0],back[0]],[front[-1],back[-1]]]:
            tarstrip(seq,rng.uniform(.026,.069),'Road joint',z=.0065)
def patching():
    group(D+'/02  Service trenches and patched asphalt')
    for x,y,l,w,a in [(2.19,154.61,5.672,.871,-1.551),(.365,141.49,7.103,.348,.007),(-2.17,132.63,6.221,1.321,-1.578),(-2.87,129.02,1.533,1.657,-1.56),(3.273,122.77,1.821,.72,.006),(-1.8,116.757,5.833,.43,1.572),(2.43,52.134,8.64,.996,-1.619),(-2.48,36.55,1.334,.617,-.013),(.02,7.631,7.41,.813,0.),(-2.32,-.88,1.483,1.35,-.18)]:
        mend(x,y,l,w,a)
    for s in [-1,1]:
        for y0,y1 in [(14.,66.),(111.,179.)]:
            for d in (3.741,1.236):
                k=rng.uniform(-.176,.167)
                seq=[]
                for y in np.arange(y0,y1,.555):
                    k=.51*k+rng.uniform(-.043,.043)
                    seq.append((s*d+k,y))
                if d>3.:tarstrip(seq,.048,'Blackened gutter',z=.003)
            for j in range(8):
                a=rng.uniform(y0,y1-2)
                x=rng.uniform(.317,4.311)*s;y=a
                seq=[(x,y)];theta=rng.uniform(-1.613,1.613)
                for u in range(rng.randint(8,28)):
                    theta+=rng.uniform(-.48,.48)
                    x+=rng.uniform(.023,.184)*cos(theta)
                    y+=rng.uniform(.053,.15)*sin(theta)
                    if abs(x)>4.782:break
                    seq.append((x,y))
                if len(seq)>2:tarstrip(seq,rng.uniform(.007,.021),'Tar',z=.0071)
    for x in [-95.,-64.,-44.,-24.,19.,37.,48.,74.,87.,105.,121.,143.]:
        mend(x,ymarket(x)+rng.choice([-1.,1.])*rng.uniform(.85,2.81),rng.uniform(1.882,7.67),rng.uniform(.51,1.664),.041,'Patch')
    # Tread marks from utility vans near the taxi stance.
    for x,y0,y1 in [(4.681,44.73,58.19),(-4.319,61.74,71.43),(-3.971,126.329,142.991),(3.864,121.77,143.261)]:
        for d in (-.63,.63):
            seq=[(x+d+.027*sin(y*.39),y)for y in np.arange(y0,y1,.18)]
            tarstrip(seq,.127,'Tyres on tar',z=.003)
def build():
    rng.seed(31761)
    leaf_litter();patching();world.status()
