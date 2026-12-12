"""St Giles' open crown, the Old Town ridge and urban finials."""
from ridge import *
def pinnacle(x,y,z,h=4.,r=.418,m='Band',rich=True):
    prof=[(-.19,1.2),(.05,1.11),(.061,.95),(.293,.94),(.311,1.21),(.35,1.),(.416,.93),(.91,.137),(1.,.02)]
    spindle(m,x,y,[(z+a*h,b*r) for a,b in prof],8,key=ORN,offset=pi/8)
    if rich:
        for q in range(4):
            v=q*pi/2
            for j in range(5):
                u=.407+j*.114
                d=r*(1.143-u)*1.2
                dx=cos(v)*d;dy=sin(v)*d
                beam(m,(x+dx*.65,y+dy*.65,z+h*(u-.031)),(x+dx*1.22,y+dy*1.22,z+h*(u+.061)),r*.223,r*.221,ORN)
        ball(m,(x,y,z+.937*h),r*.184,7,ORN)
def lancet(f,x,z,w,h,d=.056,trim='Band',glass='Pane blue',gothic=True):
    r=w/2;s=z+h-r*1.57
    f.pane(glass,x-r,x+r,z,s,d,GLASS)
    for q in [-1,1]:
        p=[(x+q*r*(1-t**1.81),s+r*1.57*t)for t in np.linspace(0.,1.,9)]
        face(glass,[f.p(x,d,s)]+[f.p(a,d,b) for a,b in p],key=GLASS)
        f.b(trim,x+q*(r+.056),d+.052,(z+s)/2,.19,.226,s-z,TRIM)
        for (a,b),(u,v)in pairs(p):
            f.line(trim,a,b,u,v,d+.038,.24,.162,TRIM)
    ledge(f,z,trim,.27,.181,x-r-.143,x+r+.143)
    if gothic:
        for q in [-1,0,1]:
            f.b('Sill',x+q*r*.49,d+.057,z+(s-z)*.5+.23,.05,.125,s-z+.46,TRIM)
        for zz in np.arange(z+.84,s,.81):f.b('Iron',x,d+.016,zz,w,.086,.055,IRON)
        for j in [-1,1]:
            for q in [-1,1]:
                f.line('Sill',x+(q+j)*r*.482,s,x+j*r*.486,s+r*.706,d+.048,.138,.074,TRIM)
        arch(f,x,s+r*.787,r*.286,.092,d+.16,'Sill',1.,10,False,d)
def stgiles():
    group('04  The Royal Mile/01  St Giles · open crown')
    X,Y=-11.862,-156.614
    a=-.097
    def xy(x,y):return X+x*cos(a)-y*sin(a),Y+x*sin(a)+y*cos(a)
    def p(x,y,z):return (*xy(x,y),z)
    def b(m,x,y,z,w,d,h,k=WALL):box(m,*xy(x,y),z,w,d,h,a,k)
    b('Whinstone',0,0,46.129,11.394,11.393,26.258)
    ps=[xy(-5.74,-5.74),xy(5.74,-5.74),xy(5.74,5.74),xy(-5.74,5.74)]
    for p0,q0 in cycle(ps):
        f=Frame(p0,q0);f.pane('Whinstone',0,f.L,38.,59.916,0,WALL)
        for zz in [45.453,52.27,58.801,59.425]:ledge(f,zz,'Band',.349,.375,-.176,f.L+.176)
        for j in range(3):
            x=f.L*(j+.5)/3
            lancet(f,x,53.425,1.52,4.708,.065,'Sill','Coal',False)
            for u in np.arange(53.496,56.937,.263):f.b('Shadows',x,.172,u,1.37,.204,.146,TRIM)
        for j in range(8):f.b('Band',(j+.5)*f.L/8,.065,60.107,.747,.693,.791,WALL)
    # Eight sprung stone ribs, each with mouldings, crockets and a piercing of sky between.
    for j in range(8):
        angle=j*pi/4
        u=cos(angle);v=sin(angle);r=5.247/max(abs(u),abs(v))
        x,y=xy(r*u,r*v)
        if j%2==1:
            b('Band',r*u,r*v,50.167,1.692,1.694,21.396,TRIM)
            for zz in [51.48,55.916,59.762]:b('Sill',r*u,r*v,zz,1.99,1.99,.336,TRIM)
            pinnacle(x,y,59.478,7.471,.795,'Whinstone')
        else:pinnacle(x,y,59.666,4.632,.572,'Band')
        def rib(t,dr=0,side=0):
            rad=r*(1.0-.924*t**1.72)+dr
            return p(u*rad-side*v,v*rad+side*u,59.932+9.168*(1-(1-t)**1.276))
        for l,r0 in pairs(np.linspace(0.,1.,19)):
            beam('Whinstone',rib(l),rib(r0),.674,.662,ROOF)
            for q in [-1,1]:tube('Band',rib(l,-.164,q*.31),rib(r0,-.164,q*.31),.085,6,key=ROOF)
        for t in np.linspace(.215,.929,11):
            beam('Sill',rib(t,.17),add(rib(t,.497),(0.,0.,.392)),.161,.137,ORN)
        if j%2:pinnacle(*xy(.663*u,.663*v),68.375,3.136,.237,'Band',False)
    spindle('Smoke',X,Y,[(67.471,.593),(68.734,1.023),(69.003,1.24),(69.517,1.172),(69.62,1.53),(69.917,.96),(70.788,.83),(71.689,.358),(72.5,.111)],10,key=ROOF)
    pinnacle(X,Y,70.326,3.897,.429,'Band')
    tube('Gilt',p(0,0,73.6),p(0,0,75.643),.07,8,key=ORN)
    ball('Gilt',p(0,0,74.745),.224,9,ORN)
    beam('Gilt',p(-.815,0,74.225),p(.818,0,74.225),.132,.127,ORN)
    group('04  The Royal Mile/02  St Giles · nave and transepts')
    a1=footprint(42407060,.388)
    for q,t in cycle(polyps(a1)):
        g=Frame(q,t)
        g.pane('Whinstone',0,g.L,18.432,37.724,0,WALL)
    triangulated('Roof',a1,37.872,key=ROOF)
    for x0,x1,y0,y1,h in [(-30.,-6.,-10.5,10.94,42.369),(5.,30.68,-11.44,11.431,42.693),(-6.,6.,-20.731,15.44,43.74)]:
        b('Stuart',(x0+x1)/2,(y0+y1)/2,(h+20)*.5,x1-x0,y1-y0,h-20)
        if x1-x0>y1-y0:front=Frame(xy(x1,y1),xy(x0,y1));depth=y1-y0
        else:front=Frame(xy(x1,y0),xy(x1,y1));depth=x1-x0
        pitch(front,h,depth,5.681,'Blue slate','Royal')
        ps=[xy(x0,y0),xy(x1,y0),xy(x1,y1),xy(x0,y1)]
        for q,t in cycle(ps):
            f=Frame(q,t);L=f.L
            for j in range(round(L/4.45)):
                x=(j+.5)*L/round(L/4.45)
                lancet(f,x,h-9.342,2.457,8.212,.116,'Sill','Pane blue')
            cornice(f,h-.335,.66,.56,'Sill')
    # Street-side chapels and buttresses
    for x0,x1,y in [(-30,4,16.371),(4,13,15.1),(13,30.414,12.296)]:
        f=Frame(xy(x1,y),xy(x0,y))
        n=round(f.L/5.076);w=f.L/n
        f.b('Whinstone',f.L*.5,-1.75,30.519,f.L,3.501,17.966,WALL)
        for j in range(n+1):
            xx=j*w
            f.b('Royal',xx,.301,31.678,.872,1.379,14.915,TRIM)
            for z in [28.748,33.617,36.806,38.786]:f.b('Sill',xx,.367,z,1.12,1.636,.265,TRIM)
            pinnacle(*f.p(xx,.352),38.733,4.47,.452,'Stuart',False)
            if j<n:
                lancet(f,xx+w/2,30.353,w*.627,8.19,.105,'Sill','Pane grey')
                gable(f,xx+w/2,39.445,w,2.841,'Stuart',.494,'peak',spike=True)
        ledge(f,39.32,'Sill',.311,.41)
        ledge(f,29.546,'Sill',.231,.259)
        pitch(f,39.524,6.17,2.8,'Blue slate','Stuart')
    f=Frame(xy(7.514,17.92),xy(-3.742,17.92))
    f.b('Stuart',f.L/2,-2.196,32.376,f.L,4.392,16.366,WALL)
    gable(f,f.L/2,40.443,f.L,6.144,'Stuart',.694,'peak',spike=True)
    for i in [0,1]:lancet(f,4.014+3.268*i,33.298,2.665,7.48,.067,'Sill')
    door(f,5.591,27.399,3.458,4.067,'Wood','Royal',False)
    arch(f,5.591,31.383,1.821,.55,.43,'Sill',.926,21)
    for x in [.56,f.L-.56]:pilaster(f,x,27.161,40.468,.985,.958,'Royal')
    world.status()
