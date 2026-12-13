"""Shared details for the western extension. Plot perimeters and eaves are local."""
from bowshops import *
from crown import pinnacle,lancet
from town import roofs
from math import atan
from kirk import gothic
from ground import paving

def backing(i,front,foot,eave,peak,m,pitch_roof=True,blind=(),secondary=(),style=0):
    """Party walls and the backs of lots, with a roof fitted to the surveyed footprint."""
    frames=measured(i)
    for j,f in enumerate(frames):
        if j in front:continue
        b=foot(*f.p(f.L*.5)) if callable(foot) else foot
        d=1 if j in secondary else 0
        if j in blind or f.L<2.281:
            f.pane(m,0,f.L,b-7.258,eave,0.,WALL)
        else:
            n=max(1,round(f.L/3.051))
            w=min(f.L*.455/n,1.178)
            nr=max(1,round((eave-b)/3.57))
            sp=(eave-b)/nr
            row=[(eave-(k+.774)*sp,w,min(sp*.516,1.996))for k in range(nr)]
            facade(f,b-6.274,eave,m,row,n,d,'Sash B','Band',style,2,.077)
            if d:
                pipework(f,.183,b-.375,eave-.056)
                ledge(f,eave-.214,'Coping',.121,.243)
    if pitch_roof:
        edge=max([frames[k]for k in front] if front else frames,key=lambda g:g.L)
        roofs(i,plot(i),edge,eave,peak,m,1)
    else:triangulated('Blue slate',plot(i),eave-.073,key=ROOF)
    return frames

def scallop(f,x,z,r,d=.157,petals=6,mat='Sill',hollow=False):
    # Oculi on the gable steps. Separate rim, rebate, lead cames and quatrefoil centre.
    def ring(u,h,R,offs,w,m,filled=False,n=14):
        ps=[f.p(u+a*R,d+offs,h+b*R)for a,b in circle(n)]
        if filled:face('Pane chapel',ps,key=GLASS)
        for p,q in cycle(ps):beam(m,p,q,w,w,ORN)
    ring(x,z,r,.0,r*.193,mat,True,24)
    ring(x,z,r*.872,.061,r*.104,'Band',False,24)
    if hollow:return
    ring(x,z,r*.173,.104,r*.057,mat,False,10)
    for a,b in circle(petals):
        ring(x+a*r*.505,z+b*r*.505,r*.293,.104,r*.057,mat,False,10)
        f.line('Iron',x,z,x+a*r*.836,z+b*r*.836,d+.045,.028,.021,IRON)
def dripline(f,z,s,segs,mat='Band'):
    ps=[f.p(x,.183,z) for x in np.linspace(.06,f.L-.06,segs+1)]
    pipe(mat,ps,s,8,PIPE)
    for x in np.linspace(.16,f.L-.16,segs+1):
        f.b('Cast',x,.102,z,.047,.217,s*2.831,PIPE)
def branch(f,x,b,t,left=True,right=True,m='Pipe',r=.048):
    # Waste branches join a main stack at a slight fall.
    pipework(f,x,b,t,.153,r,m,.217)
    for h in np.arange(b+.353,t-.712,3.391):
        for side in (-1.,1.):
            if side==-1. and not left or side>0. and not right:continue
            l=min(1.793,x-.129 if side<0 else f.L-x-.129)
            if l<.426:continue
            y=h+(.038 if side<0 else .267)
            pipe(m,[f.p(x,.146,y),f.p(x+side*.091,.147,y+.169),
                    f.p(x+side*l,.152,y+.452),f.p(x+side*l,.016,y+.519)],r*.629,7,PIPE)
            f.b(m,x+side*l*.85,.103,y+.41,.067,.127,.092,PIPE)
def worn_stones(f,b,t,w=.581,side=1,stone='Sill',ht=.382):
    n=max(2,round((t-b)/ht))
    for j in range(n):
        width=w*(1. if (j+side)%2==1 else .63)
        x=width*.5 if side==-1 else f.L-width*.5
        d=rng.uniform(.061,.093)
        m='Band' if j%11==9 else 'Repair' if j%13==11 else stone
        f.b(m,x,.016,lerp(b,t,(j+.5)/n),width,d,(t-b)/n-.012,TRIM)
def steps_to(f,x,z,w,rise,n,depth=.326,stone='Granite'):
    for j in range(n):
        q=(n-j-.5)*depth
        b=z-rise*(n-j-1)/n
        f.b(stone,x,q,b-.338,w,depth+.016,.68,TRIM)
        f.b('Sill',x,q+depth*.5,b-.033,w+.021,.052,.069,TRIM)
def ironlight(f,x,h,z,r=.73,frame='Sash',stone='Sill',m='Pane pale',double=False):
    """Glazing on the flat of a blind wall, with a round or divided head."""
    f.pane(m,x-r,x+r,z,h,.027,GLASS)
    archfill(f,x,h,r,.027,m)
    for q in [-1.,1.]:
        f.b(stone,x+q*(r+.055),.084,(z+h)*.5,.166,.174,h-z,TRIM)
    if double:
        for a in (-.5,.5):
            arch(f,x+a*r,h,r*.44,.091,.164,stone,1.,11,False,.051,False)
        f.b('Band',x,.132,(z+h)*.5,.129,.159,h-z,TRIM)
        scallop(f,x,h+r*.574,r*.263,.155,4,stone,True)
    else:lightfan(f,x,h,r,.052,frame,m)
    arch(f,x,h,r,.183,.186,stone,1.,15,False,-.027,False)
    arch(f,x,h,r+.192,.067,.237,'Band',1.,15,False,.034,False)
    sashes(f,x,z,r*2,h-z,.051,frame,2 if double else 3,m,1)
    ledge(f,z-.072,stone,.169,.152,x-r-.217,x+r+.217)
def tracery(f,x,b,w,h,m='Band',color='Pane chapel',bars=3,d=.09,panel=False):
    """Two-centre pointed arch. Each reveal returns a little light on its left and right."""
    r=.5*w
    s=b+h-1.538*r
    def side(R,u):
        # Crown continues through the keystone on both sides.
        return [(x+u*R*(1-t**1.857),s+R*t*1.538) for t in np.linspace(0,1,10)]
    left,right=side(r,-1.),side(r,1.)
    p=[(x-r,b)]+left+right[-2::-1]+[(x+r,b)]
    face(color,[f.p(u,d,v)for u,v in p[::-1]],key=GLASS if not panel else SHOP)
    for a in (-1.,1.):
        for y,t,depth in [(r,.129,.199),(r+.119,.089,.246),(r+.192,.064,.187)]:
            f.b(m,x+a*y,d+.065,(b+s)*.5,t,depth,s-b+.052,TRIM)
            ps=side(y,a)
            for (u,q),(v,l) in pairs(ps):
                f.line(m,u,q,v,l,d+.097,depth,t,TRIM)
        f.b('Sill',x+(r+.104)*a,d+.078,s,.346,.329,.123,TRIM)
    if panel:
        for j in range(1,16):
            tx=(j-8)*r/8
            t=s+r*1.538*max(0,1-abs(tx/r))**.539
            f.b(color,x+tx,d+.009,(b+t)*.5,r/8-.008,.032,t-b,SHOP)
        f.b('Iron dark',x,d+.046,(s+b)*.5,.029,.022,s-b,SHOP)
        for a in (-1,1):
            f.b('Brass',x+a*.089,d+.062,b+1.124,.064,.04,.216,IRON)
            ball('Black',f.p(x+a*.089,d+.095,b+1.127),.049,7,IRON)
            for hh in [.561,2.178]:
                q=x+a*r*.86
                f.b('Cast',q,d+.074,b+hh,.087,.06,.178,IRON)
                f.b('Cast',q-a*.211,d+.071,b+hh,.498,.044,.056,IRON)
                ball('Iron',f.p(q-a*.426,d+.097,b+hh),.041,6,IRON)
    elif bars:
        for j in range(1,bars):
            tx=r*(-1.+2*j/bars)
            t=s+r*1.526*max(0,1-abs(tx/r))**.539
            f.b('Iron',x+tx,d+.041,(b+t)*.5,.039,.035,t-b,TRIM)
        for t in np.arange(b+.419,s+r*1.452,.472):
            w0=w*(1-max(0,(t-s)/(1.538*r))**1.857)
            f.b('Iron dark',x,d+.037,t,w0,.039,.026,IRON)
    ledge(f,b-.073,m,.247,.167,x-r-.197,x+r+.197)
def slate_ends(f,z,depth,rise,m='Stuart'):
    pitch(f,z,depth,rise,'Blue slate',m,False,eave=.147)
    for g in [f.offset(0,f.L),Frame(f.p(f.L,-depth),f.p(0,-depth))]:
        gable(g,g.L*.5,z,g.L,rise+.18,m,.497,'peak',.162,'Band',False,True)
def spot(f,x,z,d=.475):
    f.b('Cast',x,.061,z+.047,.074,.131,.186,IRON)
    beam('Cast',f.p(x,.131,z+.088),f.p(x,d,z+.053),.021,.027,IRON)
    beam('Brass',f.p(x,d-.025,z+.031),f.p(x,d+.064,z-.024),.106,.112,IRON)
    beam('Mantle light',f.p(x,d-.053,z-.029),f.p(x,d+.021,z-.072),.076,.042,IRON)
