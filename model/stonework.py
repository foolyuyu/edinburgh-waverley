"""A small kit of arch, sash, stone, iron and slate details for the Old Town."""
from siteplan import *
import accretion
WALL='01 • Stonework';TRIM='02 • String courses';GLASS='03 • Glass';TIMBER='04 • Sashes';INT='05 • Rooms';ROOF='06 • Roof';CHIM='07 • Chimneys';IRON='08 • Cast iron';ORN='09 • Carvings';PIPE='10 • Drainage';SHOP='11 • Shopfronts'
def ledge(f,z,m='Sill',depth=.21,h=.25,lo=0,hi=None,style=1,key=TRIM):
    if hi is None:hi=f.L
    if style==0:f.b(m,(lo+hi)/2,depth*.5-.03,z,hi-lo,depth+.06,h,key);return
    a=[(-.076,-.5),(.27,-.5),(.3,-.27),(.58,-.13),(.9,-.09),(1,.03),(1,.37),(.92,.44),(-.076,.5)]
    if style==2:a=[(-.08,-.5),(.22,-.5),(.22,-.36),(.43,-.34),(.47,-.27),(.47,-.03),(.59,.03),(.89,.09),(.9,.155),(.8,.18),(.89,.27),(1.,.31),(1.,.46),(-.08,.5)]
    f.mould(m,lo,hi,z,[(d*depth if d>0 else d,y*h)for d,y in a],key)
def pilaster(f,x,z0,z1,w=.53,d=.27,m='Dressed',fancy=False):
    f.b(m,x,.5*d-.01,(z0+z1)/2,w,d+.04,z1-z0,TRIM)
    for z,h,d1,w1 in [(z0+.12,.24,1.57,1.43),(z0+.4,.32,1.23,1.2),(z0+.61,.11,1.32,1.3),(z1-.42,.095,1.23,1.06),(z1-.21,.2,1.5,1.26),(z1,.234,1.72,1.43)]:
        f.b(m,x,d1*d*.5-.02,z,w1*w,d1*d+.065,h,TRIM)
    if fancy:
        for a in (-.35,-.175,0,.175,.35):f.cyl('Band',x+w*a,d,z0+.67,z1-.52,.042*w,7,ORN)
        for sign in [-1,1]:ball(m,f.p(x+sign*w*.49,d*1.4,z1-.23),w*.155,8,ORN)
def pipework(f,x,z0,z1,d=.108,r=.069,m='Pipe',top=.31):
    if z1-z0<.75:return
    accretion.signal(*f.p(x,d),z0,z1)
    p=f.p(x,d);spindle(m,*p,[(z0+.18,r),(z1-.48,r)],10,key=PIPE,smooth=True)
    pipe(m,[f.p(x,d,z1-.48),f.p(x,top,z1-.22),f.p(x,top,z1)],r,9,PIPE)
    tube(m,f.p(x,d,z0+.18),f.p(x,d+.14,z0+.08),r,9,r*1.19,key=PIPE)
    for z in np.arange(z0+.32,z1-.45,2.39):
        spindle(m,*p,[(z-.075,r*1.1),(z-.05,r*1.26),(z+.035,r*1.26),(z+.083,r)],10,key=PIPE)
        f.b('Iron',x,d*.39,z,.21,d,.076,PIPE)
def gutter(f,z,d=.22):
    tube('Leaded',f.p(0,d,z),f.p(f.L,d,z),.087,9,key=PIPE)
    for x in np.arange(.33,f.L,.96):f.b('Pipe',x,d*.55,z-.072,.036,d+.095,.04,PIPE)
def cornice(f,z,h=.5,d=.36,mat='Sill',dentil=True):
    ledge(f,z,mat,d,h,-d*.65,f.L+d*.65,2)
    if dentil:
        n=max(1,round(f.L/.46))
        for j in range(n):
            f.b(mat,(j+.5)*f.L/n,d*.46,z-h*.35,.17,d*.99,h*.47,TRIM)
def banded(f,z0,z1,m='Royal',a=.41,w=1.4,d=.06):
    n=round((z1-z0)/a)
    for i in range(n):
        base=lerp(z0,z1,i/n);t=(z1-z0)/n
        for x in np.arange(-w*.5*(i%2),f.L,w):
            l,r=max(0,x),min(f.L,x+w)
            f.b(m,(r+l)*.5,d*.5,base+t*.5,r-l-.017,d+rng.uniform(.001,.015),t-.018,TRIM)
def arch(f,x,z,r,w,d,m='Dressed',ratio=1,n=15,keystone=True,base=-.05,blocks=True,k=TRIM):
    # z denotes springing. Outer and inner radii describe individual voussoirs.
    for i in range(n):
        gap=(.01 if blocks else 0)
        a=pi*(i+gap)/n;b=pi*(i+1-gap)/n
        q=keystone and i==n//2
        R=r+w*(1.38 if q else 1.);r0=r-(.06 if q else 0.)
        ps=[(x+cos(v)*u,z+sin(v)*u*ratio) for u,v in [(r0,a),(R,a),(R,b),(r0,b)]]
        f.panel(m,ps,base,d+(.069 if q else 0)+(.006*(i%3) if blocks else 0),k)
def archfill(f,x,z,r,d,m,ratio=1,n=18,k=GLASS):
    ps=[f.p(x+r*cos(j*pi/n),d,z+r*ratio*sin(j*pi/n))for j in range(n+1)]
    face(m,ps,key=k)
def pediment(f,x,z,w,h,m='Sill',d=.18,roundtop=False,fill=True):
    if roundtop:
        if fill:archfill(f,x,z,w*.5,d*.48,m,h/(w*.5),k=TRIM)
        arch(f,x,z,w*.5,.093,d,m,ratio=h/(w*.5),keystone=False,blocks=False,n=10)
    else:
        if fill:f.panel(m,[(x-.5*w,z),(x+.5*w,z),(x,z+h)],-.042,d*.52,TRIM)
        for q in [-1,1]:
            f.line(m,x,z+h+.07,x+q*.56*w,z+.01,d*.64,d*1.4,.15,TRIM)
            f.line('Band',x,z+h-.04,x+q*.52*w,z-.04,d*.56,d*1.17,.058,TRIM)
    ledge(f,z,m,d*1.34,.16,x-.56*w,x+.56*w,1)
def wglass(lit=.13):
    if rng.random()<lit:return rng.choices(['Soft','Curtain glow','Office','Honey','Lit'],[2,4,1,3,1])[0]
    return rng.choices(['Pane','Pane pale','Pane blue','Pane grey','Pane warm','Shut'],[5,1,3,4,2,1])[0]
def sashes(f,x,z,w,h,d=-.164,trim='Sash',panes=2,gl=None,detail=2,lit=.12):
    g=gl or wglass(lit)
    l=x-w/2;r=x+w/2;t=z+h
    if detail<1:
        f.pane(g,l,r,z,t,d,GLASS)
        f.pane(trim,l,r,z+h*.515-.028,z+h*.515+.028,d+.011,TIMBER)
        if panes>1:f.pane(trim,x-.019,x+.019,z,t,d+.013,TIMBER)
        return
    if detail>=2:
        # Glazing, darkness in the hollow reveal, and irregularly drawn curtains are separate layers.
        f.pane(g,l-.009,r+.009,z-.002,t+.009,d-.115,INT)
        curtain=rng.random()
        if curtain<.27:
            a=z+h*rng.uniform(.08,.88)
            fabric=rng.choice(['Curtain','Linen','Blind','Umber','Curtain blue']) if g.startswith('Pane') else g
            f.pane(fabric,l+.02,r-.02,a,t,d-.051,INT)
            f.b('Wood',x,d-.043,a,w-.04,.028,.025,INT)
            if detail==3 and rng.random()<.52:
                for q in np.arange(a+.05,t,.068):f.pane('Sash B',l,r,q,q+.009,d-.04,INT)
        elif curtain<.77:
            fabric=rng.choice(['Linen','Curtain','Blind','Curtain dark','Curtain blue','Umber'])
            if g in ('Curtain glow','Honey','Lit','Office','Soft'):fabric=rng.choice(['Soft','Honey','Curtain glow','Linen'])
            wd=rng.uniform(.078,.43)
            for j in [-1,1]:
                length=wd*w*rng.uniform(.86,1.07)
                x0=x+j*(w*.5-.024)
                n=5 if detail==3 else 2
                for i in range(n):
                    x1=x0-i*j*length/n;x2=x0-(i+1)*j*length/n
                    q=d-.052+(i%2)*.024;o=d-.052+((i+1)%2)*.024
                    ps=[f.p(x1,q,z),f.p(x2,o,z+.01),f.p(x2,o,t),f.p(x1,q,t)]
                    face(fabric,ps if j<0 else ps[::-1],key=INT)
        f.pane('Glass',l,r,z,t,d,GLASS)
    else:f.pane(g,l,r,z,t,d,GLASS)
    b=min(.068,w*.09)
    if detail>=2:f.ring(trim,x,z+h*.5,d+.023,w,h,b,.074,TIMBER)
    else:
        f.pane(trim,l,l+b,z,t,d+.03,TIMBER);f.pane(trim,r-b,r,z,t,d+.03,TIMBER)
        f.pane(trim,l,r,z,z+b,d+.025,TIMBER);f.pane(trim,l,r,t-b,t,d+.025,TIMBER)
    if detail>=2:f.b(trim,x,d+.058,z+h*.512,w-.03,.055,.075,TIMBER)
    else:f.pane(trim,l,r,z+h*.51-.03,z+h*.51+.03,d+.048,TIMBER)
    for j in range(1,panes):
        a=l+j*w/panes
        if detail==3:f.b(trim,a,d+.026,z+h*.5,.033,.039,h-.04,TIMBER)
        else:f.pane(trim,a-.0165,a+.0165,z,t,d+.026,TIMBER)
    if panes>=3:
        for ff in [.258,.751]:f.pane(trim,l,r,z+h*ff-.014,z+h*ff+.014,d+.027,TIMBER)
def window(f,x,z,w,h,trim='Sash',stone='Sill',panes=2,style=1,detail=2,cut=True,g=None,lit=.12):
    """Openings in hero walls have jamb returns, a sloped sill and a glazing plane behind the face."""
    recess=-.177 if cut else .026
    if detail==0:
        f.pane('Joint',x-w*.5-.063,x+w*.5+.063,z-.07,z+h+.03,.018,TRIM)
        sashes(f,x,z,w,h,.036,trim,panes,g,0,lit)
        f.pane(stone,x-w*.5-.114,x+w*.5+.114,z-.124,z+.015,.068,TRIM)
        return
    if cut:
        p=[f.p(a,0,b) for a,b in [(x-w/2,z),(x+w/2,z),(x+w/2,z+h),(x-w/2,z+h)]]
        q=[f.p(a,recess-.14,b)for a,b in [(x-w/2,z),(x+w/2,z),(x+w/2,z+h),(x-w/2,z+h)]]
        ribbon('Band',p,q,True,key=TRIM)
    sashes(f,x,z,w,h,recess,trim,panes,g,detail if cut else 1,lit)
    d=.072 if cut else .139
    w0=.136 if style>=1 else .081
    if style<0:w0=.015
    if style>=0:
        for j in (-1,1):
            f.b(stone,x+(w+w0)*j*.5,d*.5-.022,z+h*.5,w0,d+.042,h+.02,TRIM)
        f.b(stone,x,d*.48-.025,z+h+.086,w+2*w0,d+.064,.172,TRIM)
    if style==3:
        f.b('Band',x,.084,z+h+.16,.194,.215,.336,ORN)
        ledge(f,z+h+.27,stone,.215,.144,x-w/2-.226,x+w/2+.226)
    elif style in [4,5]:
        pediment(f,x,z+h+.19,w+.28,min(.64,w*.45),stone,.19,style==5)
    if detail>=2:
        ledge(f,z-.065,stone,.173,.142,x-w*.5-w0-.037,x+w*.5+w0+.037)
        if style>=2:
            for q in (-1,1):
                f.b(stone,x+(w*.5+.055)*q,.083,z+h*.5,.046,.06,h+.116,TRIM)
                f.b('Band',x+q*w*.4,.062,z-.208,.124,.168,.149,ORN)
    else:f.b(stone,x,.075,z-.067,w+.276,.226,.137,TRIM)
def pierce(f,openings,z0,z1,m,detail=2,trim='Sash',stone='Sill',panes=2,style=1,lit=.12):
    project=accretion.attach(f,z0,z1,openings,detail)
    # Slice at window heads and sills so the stone never crosses a reveal.
    if detail<1:
        f.pane(m,0,f.L,z0,z1,0,WALL)
    else:
        levels=sorted(set([z0,z1]+[v for x,z,w,h,*_ in openings for v in [max(z0,min(z,z1)),max(z0,min(z+h,z1))]]))
        for a,b in pairs(levels):
            if b-a<.0001:continue
            left=0
            for x,z,w,h,*_ in sorted(openings,key=lambda v:v[0]):
                if not z<(a+b)/2<z+h:continue
                accretion.add_plane(f,m,left,max(0,x-w*.5),a,b,WALL,project)
                left=max(left,min(f.L,x+w*.5))
            accretion.add_plane(f,m,left,f.L,a,b,WALL,project)
    for x,z,w,h,*o in openings:
        params=dict(trim=trim,stone=stone,panes=panes,style=style,detail=detail,lit=lit,cut=detail>0)
        if o:params.update(o[0])
        window(f,x,z,w,h,**params)
def facade(f,z0,z1,m,rows,n,detail=1,trim='Sash',stone='Sill',style=1,panes=2,lit=.12,pair=False,span=1.):
    opens=[];step=f.L*span/n
    for rr in rows:
        z,w,h,*options=rr
        for j in range(n):
            x=f.L/2+step*(j-(n-1)*.5)
            if pair:
                ww=min(w*.85,step*.38)
                for q in (-1,1):opens.append((x+q*(ww+.206)*.5,z,ww,h,*options))
            else:opens.append((x,z,min(w,step*.764),h,*options))
    pierce(f,opens,z0,z1,m,detail,trim,stone,panes,style,lit)
def railing(f,z,h=1.,d=0,m='Iron dark',spacing=.14,ornate=0,step=1.68):
    if callable(z):z0,z1=z(0),z(f.L)
    elif isinstance(z,(list,tuple)):z0,z1=z
    else:z0=z1=z
    def gz(x):return lerp(z0,z1,x/f.L)
    for a in (.105,h-.085,h):
        beam(m,f.p(0,d,z0+a),f.p(f.L,d,z1+a),.051,.046,IRON)
    n=max(1,round(f.L/spacing));k=max(1,round(f.L/step))
    for i in range(n+1):
        x=f.L*i/n;g=gz(x)
        f.b(m,x,d,g+h*.5,.025,.026,h-.028,IRON)
        if ornate==1 and i<n:
            w=f.L/n
            for sign in (-1,1):
                beam(m,f.p(x,d,g+h*.5+sign*.25),f.p(x+w,d,g+h*.5-sign*.25),.017,.019,IRON)
        elif ornate==2:
            f.cyl(m,x,d,g+h*.994,g+h+.094,.019,5,IRON)
            spindle(m,*f.p(x,d),[(g+h+.04,.018),(g+h+.068,.041),(g+h+.15,.003)],5,key=IRON)
    for j in range(k+1):
        x=f.L*j/k;g=gz(x)
        f.b(m,x,d,g+h/2,.063,.064,h+.06,IRON)
        ball(m,f.p(x,d,g+h+.063),.057,6,IRON)
def chimney(x,y,z,a=0,w=1.53,d=.68,h=2.48,n=4,mat='Whinstone',detail=1):
    # z is measured at the chimney top. Deep shafts meet sloping roofs.
    box(mat,x,y,z-h*.5,w,d,h,a,CHIM)
    box('Band',x,y,z-.35,w+.099,d+.1,.1,a,CHIM)
    box('Sill',x,y,z-.09,w+.23,d+.22,.16,a,CHIM)
    box('Soot',x,y,z+.022,w+.084,d+.09,.06,a,CHIM)
    for i in range(n):
        tx=x+cos(a)*(i-(n-1)/2)*w/n;ty=y+sin(a)*(i-(n-1)/2)*w/n
        h=rng.uniform(.37,.71)
        m=rng.choice(['Pot','Redpot','Pot','Soot','Pallor'])
        r=min(.14,w/n*.38)
        if detail==0:spindle(m,tx,ty,[(z+.02,r),(z+h,r*.84)],7,key=CHIM);continue
        spindle(m,tx,ty,[(z+.01,r*1.04),(z+.17,r),(z+h-.09,r*.79),(z+h-.075,r),(z+h,r),(z+h,r*.73),(z+h-.14,r*.69)],9,key=CHIM)
        face('Cavity',[(x,y,z+h-.12)for x,y in regular(tx,ty,r*.72,9)],key=CHIM)
def slate_panel(p1,p2,p3,p4,m='Roof',k=ROOF):
    # Ordered TL, TR, BR, BL in the plane of the pitch.
    l=dist(p1,p2);h=hypot(*sub(p1,p4));u=unit(sub(p2,p1))
    def proj(p):return sum(a*b for a,b in zip(u,sub(p,p1)))
    uv=[(0,h),(l,h),(proj(p3),0),(proj(p4),0)]
    q=[p1,p2,p3,p4]
    if cross(sub(p2,p1),sub(p4,p1))[2]<0:q.reverse();uv.reverse()
    face(m,q,uv,key=k)
def pitch(f,z,depth=9,rise=3.24,m='Roof',end='Whinstone',hip=False,k=ROOF,eave=.2):
    r=min(f.L*.34,rise*.91)if hip else 0
    p=f.p(r,-depth*.5,z+rise);q=f.p(f.L-r,-depth*.5,z+rise)
    a=f.p(-.07,eave,z);b=f.p(f.L+.07,eave,z)
    c=f.p(f.L+.07,-depth-eave,z);d=f.p(-.07,-depth-eave,z)
    slate_panel(p,q,b,a,m,k);slate_panel(q,p,d,c,m,k)
    face(m if hip else end,[a,d,p],key=k);face(m if hip else end,[b,q,c],key=k)
    beam('Leaded',p,q,.19,.17,k)
    for a,b in [(p,a),(p,d),(q,b),(q,c)]:beam('Leaded',a,b,.095,.106,k)
def finial(p,h=.89,m='Sill',k=ORN):
    x,y,z=p
    spindle(m,x,y,[(z+h*t,h*r)for t,r in [(-.1,.088),(.1,.088),(.12,.123),(.18,.097),(.31,.046),(.47,.098),(.61,.056),(.72,.073),(1,.004)]],9,key=k)
def gable(f,x,z,width,rise,m='Ashlar',depth=.44,style='step',d=.068,cap='Sill',win=False,spike=False):
    w=width*.5
    if style=='step':
        n=max(4,round(w/.366));dw=w/n;dh=rise/n
        pts=[(x-w,z-.22),(x+w,z-.22)]
        for i in range(n):
            a=x+w-dw*i;b=a-dw;v=z+dh*(i+1)
            pts.extend([(a,v),(b,v)])
            for sign in [-1,1]:
                f.b(cap,x+sign*(a-x-dw*.5),d-depth*.42,v+.047,dw+.079,depth+.178,.117,ROOF)
        pts+= [(2*x-u,v) for u,v in pts[:1:-1][1:]]
        f.panel(m,pts,d-depth,d,ROOF)
    else:
        f.panel(m,[(x-w,z-.22),(x+w,z-.22),(x+w,z),(x,z+rise),(x-w,z)],d-depth,d,ROOF)
        if style!='bare':
            for q in (-1,1):
                f.line(cap,x+q*(w+.082),z,x,z+rise+.04,d-depth*.39,depth+.14,.175,ROOF)
                f.b(cap,x+q*w,d-depth*.36,z+.08,.23,depth+.25,.26,ROOF)
    if spike:finial(f.p(x,d-.05,z+rise+.03),min(.92,width*.32),cap)
    if win:
        g=f.offset(x-w,x+w,d)
        window(g,w,z+.08,min(1.05,width*.26),rise*.401,panes=1,cut=False,style=0,detail=1)
def dormer(f,x,z,w=1.59,h=1.76,d=-.22,m='Ashlar',style='peak',trim='Sash',detail=1,depth=2.85):
    g=f.offset(x-w/2,x+w/2,d)
    g.b(m,w/2,-depth*.5,z+h*.5-.052,w,depth,h+.16,ROOF)
    window(g,w*.5,z+.11,w*.66,h-.213,trim,stone='Band',style=0,panes=1,detail=detail,cut=False,lit=.13)
    if style=='round':
        pediment(g,w*.5,z+h,w,.31,m,.12,True)
        g.b('Leaded',w*.5,-depth*.5,z+h+.034,w+.151,depth,.114,ROOF)
    elif style=='flat':
        g.b('Leaded',w*.5,-depth*.5,z+h+.067,w+.182,depth+.207,.149,ROOF)
    else:
        gable(g,w*.5,z+h,w+.07,w*.53,m,.245,'peak',cap=m,spike=style=='spire')
        a=g.p(w*.5,.013,z+h+w*.53);b=g.p(w*.5,-depth,z+h+w*.53)
        for i in [-.04,w+.04]:slate_panel(a,b,g.p(i,-depth,z+h),g.p(i,.013,z+h),'Roof')
def cone(x,y,z,r,h,m='Roof',n=24,metal=True):
    prof=[(z-.14,r*1.01),(z+.03,r*1.03),(z+h*.105,r*.83),(z+h*.92,r*.09),(z+h,.048)]
    for j in range(n):
        a,b=tau*j/n,tau*(j+1)/n
        for (zz,rr),(tt,ss)in pairs(prof):
            face(m,[(x+rad*cos(ang),y+rad*sin(ang),el) for rad,ang,el in [(rr,a,zz),(rr,b,zz),(ss,b,tt),(ss,a,tt)]],[(a*r,zz),(b*r,zz),(b*r,tt),(a*r,tt)],key=ROOF)
        if metal and j%3==0:
            pipe('Leaded',[(x+rr*cos(a),y+rr*sin(a),zz) for zz,rr in prof],.027,5,ROOF)
    spindle('Leaded',x,y,[(z-.195,r*.97),(z-.128,r*1.047),(z-.05,r*1.04)],n,key=ROOF)
    finial((x,y,z+h),min(1.2,h*.242),'Brass')
def roundtower(x,y,z0,z1,r,m='Ashlar',cap='Sill',roof=0,n=20,corbel=False):
    if corbel:
        prof=[(z0-1.88*r,.06),(z0-1.52*r,.31),(z0-1.5*r,.45),(z0-1.28*r,.47),(z0-1.26*r,.57),(z0-1.04*r,.58),(z0-1.02*r,.69),(z0-.79*r,.71),(z0-.75*r,.82),(z0-.53*r,.82),(z0-.5*r,.91),(z0-.23*r,.91),(z0-.2*r,1.),(z0,1.)]
        spindle(cap,x,y,[(a,b*r) for a,b in prof],n,key=ORN)
    spindle(m,x,y,[(z0,r),(z1,r)],n,key=WALL)
    spindle(cap,x,y,[(z1-.24,r*1.01),(z1-.195,r*1.08),(z1-.07,r*1.09),(z1,r*1.14)],n,key=TRIM)
    if roof:cone(x,y,z1,r*1.19,roof,n=n)
def oriel(f,x,z0,z1,w,d=.73,m='Ashlar',trim='Sash',levels=1,iron=True,panes=3):
    for i in range(5):
        sf=.48+i*.115
        f.b('Band',x,d*.5*sf,z0-.514+i*.107,w*sf,d*sf+.1,.115,TRIM)
    f.b(m,x,d*.5,z0+.01,w+.09,d+.023,.227,TRIM)
    ff=f.offset(x-w*.5,x+w*.5,d)
    for i in range(levels):
        a,b=lerp(z0,z1,i/levels),lerp(z0,z1,(i+1)/levels)
        ww=(w-.34)/panes
        pierce(ff,[(.17+ww*(j+.5),a+.26,ww-.12,b-a-.55) for j in range(panes)],a,b,m,2,trim,m,1,0)
        ledge(ff,a+.02,m,.148,.178)
        for q in [-1,1]:f.b(m,x+w*.5*q,d*.43,(a+b)*.5,.162,d*1.14,b-a,TRIM)
    f.b('Sill',x,d*.5,z1+.062,w+.315,d+.241,.186,TRIM)
    if iron:railing(ff,z1+.157,.67,0,'Iron',.163,1)
