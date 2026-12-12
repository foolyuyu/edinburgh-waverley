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
    import kirk
    kirk.build(xy)
