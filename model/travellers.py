"""Dressed adult residents. Articulated walking poses with cut panels, pockets, knitwear and rain gear.
Local X is forward. Every silhouette is independent of the camera and can be reused around the district.
"""
from promenade import *
from math import acos,atan
D='18  After the rain'
LIB='Library/Travellers/'
F='01  Face and hands';H='02  Hair and hats';C='03  Outerwear';LEG='04  Trousers';SH='05  Boots';ACC='06  Leather goods';UMB='07  Canopy';ST='08  Pocket seams'
parts=np.load(ROOT/'assets/people/hm08-details.npz')
head_v=parts['head_v'].astype(float);head_f=parts['head_f'].tolist()
hand_v=parts['hand_v'].astype(float);hand_f=parts['hand_f'].tolist()
def vec(a,v):return tuple(t*v for t in a)
def mean(p):return tuple(sum(q)/len(q)for q in zip(*p))
def finger(pos,arm,side,skin):
    # Radial edge points forward. Keep the palm turned to the body.
    v=unit(sub(pos,arm));forward=unit(cross(v,(0,1,0)))
    across=cross(forward,v)
    def transform(x,y,z):
        return add(pos,add(vec(forward,(x+.008)*.851),add(vec(across,y*side*.831-side*.018*clamp(-z/.151)**2),vec(v,-z*.876))))
    arr=[transform(*p)for p in hand_v.tolist()]
    emit=world.get(F).face
    for ids in hand_f:emit(skin,[arr[i] for i in (ids if side>0 else ids[::-1])],smooth=True)
def head(centre,a,tilt,skin,hair,haircut,hat,slim,beard=False,eyeglasses=False):
    ca,sa=cos(a),sin(a);ct,st=cos(tilt),sin(tilt)
    # Small changes in facial proportions, gaze and chin independently of stature.
    breadth=rng.uniform(.941,1.0) if slim else rng.uniform(1.,1.081)
    depth=rng.uniform(.976,1.065)
    def p(x,y,z):
        x*=depth;y*=breadth
        xx=ct*x+st*z
        return centre[0]+ca*xx-sa*y,centre[1]+sa*xx+ca*y,centre[2]-st*x+ct*z
    v=head_v.tolist()
    arr=[p(*q)for q in v]
    emit=world.get(F).face;hairemit=world.get(H).face
    lip='Lip B' if skin in ('Skin E','Skin J','Skin I') else 'Lip'
    scalp=[];hairmask=[]
    for j,(x,y,z) in enumerate(v):
        t=clamp((x+.024)/.096)
        line=-.038+.083*t+.015*sin(45*y)*t+.007*cos(67*x)
        hairmask.append(z-line+.011*sin(157*x+48*y)+.003*sin(186*y))
        q=(1.061*x-.003+.0021*sin(z*206+y*115),y*1.099,z*1.087+.003+sin(y*121+x*133)*.003)
        if haircut==1 and x<.026:q=(q[0]-.013,q[1]*1.091,q[2])
        scalp.append(p(*q))
    for ids in head_f:
        ii=ids[0];x,y,z=v[ii];mat=skin
        if -.082<z<-.054 and x>.099 and abs(y)<.025 and ((y/.026)**2+((z+.069)/.009)**2)<1.:mat=lip
        if beard and z<-.047 and x>.029 and z<-.076+.043*clamp(abs(y)/.067)**2:mat='Walnut' if hair!='Black hair' else 'Dark hair'
        emit(mat,[arr[j]for j in ids],smooth=True)
        if min(hairmask[j]for j in ids)>-.002:
            hairemit(hair,[scalp[j] for j in ids],smooth=True)
    for q in [-1,1]:
        # Anatomy around the eye is part of the source head. No emissive eye materials.
        ball('White eye',p(.0804,.031*q,-.001),(.0117,.0127,.0124),10,F)
        ball('Iris',p(.0905,.031*q,-.0025),(.0031,.00488,.0048),9,F)
        ball('Pupil',p(.0928,.031*q,-.0022),.00266,7,F)
        pipe('Brow',[p(.1002-.011*u,.016*q+.032*q*u,.011+.004*sin(u*pi))for u in np.linspace(0,1,5)],.00214,5,F)
        if eyeglasses:
            path=[p(.105-.008*u*.47,.033*q+.025*u,.0+.0164*v)for u,v in circle(15)]
            pipe('Prescription',path+[path[0]],.00183,5,ACC)
            pipe('Prescription',[p(.103,.055*q,.004),p(.059,.071*q,.009),p(-.012,.072*q,.003)],.002,5,ACC)
        # Short, irregular fringe beside the temple.
        for j in range(4):
            xx=.015+.005*j
            pipe(hair,[p(xx+.012,.069*q,.042),p(xx,.073*q,.02),p(xx-.008,.068*q,-.012-rng.random()*.011)],.0041,5,H)
    if eyeglasses:pipe('Prescription',[p(.104,-.011,0),p(.11,0,.006),p(.104,.011,0)],.0022,5,ACC)
    # Swept side parts. A compact knot or a layered fall hangs below the crown.
    if haircut==1:
        for j in range(20):
            s=-1 if j%2 else 1
            ang=j*1.19997;dx=rng.uniform(.019,.091)
            length=rng.uniform(.147,.251)
            q=[p(-.032+.037*cos(ang),.049*s,.044),p(-dx,.059*s+.015*sin(ang),-.012),p(-.087+.043*cos(ang),s*(.055+.019*sin(ang)),-.091),p(-.087+.053*cos(ang),s*.073,-length*.757),p(-.064+.069*cos(ang),s*(.075+.021*sin(ang)),-length)]
            for i,(u,v0) in enumerate(pairs(q)):
                tube(hair,u,v0,.0268-i*.0038,7,.0234-i*.0043,key=H,smooth=True)
    elif haircut==2:
        ball(hair,p(-.076,.006,.066),(.061,.055,.054),11,H)
        for j in range(9):
            t=j*.698
            ball(hair,p(-.087,cos(t)*.037,.063+sin(t)*.031),(.037,.033,.036),8,H)
    elif haircut==3:
        for j in range(33):
            t=j*2.39996;d=rng.uniform(.024,.073)
            ball(hair,p(.003+1.12*d*cos(t),d*sin(t),.113-d*.513),rng.uniform(.025,.041),7,H)
    elif not hat:
        for j in range(13):
            u=-.045+j*.0074
            q=[p(.072,-.026+.336*u,.066),p(.048,u,.105-abs(u)*.14),p(-.011,u-.004,.111-abs(u)*.17),p(-.061,u-.003,.072-abs(u)*.24)]
            for j1,(t,b) in enumerate(pairs(q)):
                tube(hair,t,b,.007+.002*sin(j*2.),6,.007+.001*cos(j*3.),key=H,smooth=True)
    if hat:
        prev=None
        for zz,rx,ry in [(.033,.108,.09),(.046,.116,.097),(.079,.111,.092),(.084,.103,.089),(.111,.09,.078),(.134,.066,.052),(.14,.024,.017),(.15,.003,.002)]:
            ring=[p(.001+rx*u,ry*v,zz-.011*u)for u,v in circle(20)]
            if prev:ribbon(hat,prev,ring,True,True,H)
            prev=ring
        for u,v in circle(36):tube(hat,p(.114*u,.095*v,.044-.011*u),p(.111*u,.092*v,.078-.011*u),.0018,4,key=H)
def cloth_tube(m,profile,n,k,crease=.025,seed=0,axis=None):
    prev=None
    centre=[q[0]for q in profile]
    for j,(pos,r,s) in enumerate(profile):
        v0=unit(sub(centre[min(j+1,len(centre)-1)],centre[max(j-1,0)]))
        if axis:
            f=(1.,0.,0.);g=(0.,1.,0.)
        else:
            f=unit(cross(v0,(0.,1.,0.)));g=cross(v0,f)
        ring=[]
        for i,(dx,dy) in enumerate(circle(n)):
            a=tau*i/n
            t=crease*(.516*sin(a*4+seed+.431*j)+.698*sin(a*7-.414*j+seed)+.71*cos(a*3+j*.739))
            v=add(vec(f,r*dx*(1.+t)),vec(g,s*dy*(1.-t*.773)))
            p=add(pos,v)
            p=add(p,vec(v0,crease*.11*sin(5*a+.441*j+seed)))
            ring.append(p)
        if prev:ribbon(m,prev,ring,True,True,k)
        else:face(m,ring[::-1],key=k)
        prev=ring
    face(m,prev,key=k)
def leg(A,B,s,pants,boot,slim,loose=.98):
    # Analytic two-bone knee. The trailing heel turns up about the toe.
    u,v=(B[0]-A[0]),(A[2]-B[2]);L=hypot(u,v)
    t=sqrt(max(.00041,.427**2-(L*.5)**2))
    knee=add(along(A,B,.51),(t*v/L,-.012*s,t*u/L))
    w=(.904 if slim else .992)*loose
    profile=[]
    for a,r in [(-.09,.081),(.0,.102),(.23,.108),(.46,.098),(.65,.089),(.71,.091),(.804,.078),(.87,.084),(.92,.078),(1.,.079)]:
        p=along(A,knee,a)
        profile.append((p,r*w,r*w*.884))
    for a,r in [(.073,.073),(.136,.079),(.239,.066),(.391,.082),(.523,.075),(.699,.061),(.78,.063),(.852,.057),(.868,.062),(.923,.061),(.942,.065),(1.027,.064),(1.063,.061)]:
        profile.append((along(knee,B,a),r*w,r*w*.903))
    cloth_tube(pants,profile,12,LEG,.047,s*1.13)
    seam=[add(p,(0,s*r*.893,0))for p,r,d in profile[2:]]
    pipe(pants,seam,.0029,4,LEG)
    slope=clamp(atan((B[2]-.091)/.175),0.,.671)
    ca,sa=cos(slope),sin(slope)
    def f(x,y,z):return add(B,(x*ca+z*sa,y+s*x*.081,z*ca-x*sa))
    old=None
    for h,w,front,back,m in [(-.091,.054,.186,-.071,'Boot sole'),(-.078,.057,.197,-.079,'Boot sole'),(-.067,.054,.191,-.075,boot),(-.037,.056,.19,-.073,boot),(-.023,.054,.163,-.071,boot),(.003,.051,.095,-.069,boot),(.037,.049,.062,-.056,boot),(.078,.047,.052,-.05,boot)]:
        q=[f(.5*(front+back)+.5*(front-back)*u,w*v,h+(.012 if u>.844 else 0))for u,v in circle(15)]
        if old:ribbon(m,old,q,True,True,SH)
        else:face('Boot sole',q[::-1],key=SH)
        old=q
    for j in range(3):
        x=.073+.016*j
        tube('Laces' if slim else 'Dark leather',f(x,-.036,.018-j*.009),f(x+.017,.031,.012-j*.008),.0027,4,key=SH)
def arm(a,b,c,m,side,puffer,glove,skin):
    R=.074 if puffer else .067
    profile=[]
    for t,w in [(-.113,.53),(-.062,.79),(.029,1.04),(.18,1.118),(.39,1.01),(.47,.96),(.548,1.02),(.687,.966),(.75,.937),(.807,1.06),(.885,.937),(.942,.96),(1.,.98)]:
        profile.append((along(a,b,t),R*w,R*w*.936))
    for t,w in [(.078,.891),(.128,.96),(.22,1.),(.325,.87),(.362,.948),(.46,.938),(.673,.829),(.713,.899),(.854,.787),(.891,.841),(.957,.792),(.994,.764),(1.014,.699)]:
        profile.append((along(b,c,t),R*w,R*w*.932))
    cloth_tube(m,profile,11,C,.043,side*.86)
    tube(m,along(b,c,.925),along(b,c,1.041),R*.799,12,R*.73,key=ST,smooth=True)
    if glove:
        ball(glove,c,(.048,.044,.058),10,F)
        ball(glove,add(c,(.023,-side*.024,.018)),(.033,.024,.045),8,F)
    else:finger(c,b,side,skin)
def coat(m,w,lo,hi,puffer,slim,a,wax):
    # The hem hangs over the hips. Half-width varies independently of the fore-aft thickness.
    s=.879 if slim else .969
    def centre(t):
        return lerp(-.014,.048,t)+.009*sin(5*t),.011*sin(pi*t+a),lerp(lo,hi,t)
    if puffer:
        seq=[]
        for t in range(7):
            rad=.157+.012*sin(t*.794+.279)
            for v,f in [(.0,.989),(.22,1.009),(.51,1.037),(.799,1.014)]:seq.append(((t+v)*.1239,rad*f,.217*w*f))
    else:
        seq=[(.0,.173,.236*w),(.026,.174,.24*w),(.091,.169,.232*w),(.167,.171,.227*w),(.281,.166,.218*w),(.374,.155,.21*w),(.444,.153,.207*w),(.483,.149,.203*w),(.51,.143,.194*w),(.543,.146,.192*w),(.571,.143,.193*w),(.628,.139,.189*w),(.701,.156,.196*w),(.779,.163,.208*w),(.831,.16,.216*w)]
    seq+= [(.86,.159,.222*w),(.903,.149,.229*w),(.927,.126,.231*w),(.943,.121,.22*w),(.97,.108,.173*w),(.984,.098,.136*w),(1.,.086,.103*w)]
    profile=[(centre(t),r*s,sy)for t,r,sy in seq]
    cloth_tube(m,profile,24,C,.026 if puffer else .038,a,True)
    # Zipped fronts, taped hems, and slanted pockets.
    for side in [-1.,1.]:
        seam=[add(p,(r+.002,.013*side,.002))for p,r,d in profile[1:-2]]
        pipe('Fastener' if side==1 else m,seam,.004 if puffer else .006,4,ST)
        if puffer:
            for j in (4,8,12,16,20,24):
                p,r,d=profile[j]
                pts=[(p[0]+r*dx,p[1]+d*dy,p[2]+.007*dy)for dx,dy in circle(18)]
                pipe(m,pts+[pts[0]],.0024,4,ST)
        elif not wax:
            p=(.107,.163*w*side,lo+.398*(hi-lo))
            q=add(p,(-.037,side*.021,-.132))
            beam(m,p,q,.026,.019,ST);tube('Fastener',p,q,.004,4,key=ST)
            for j in (.47,.593,.733,.871):
                t,p1,_=min(profile,key=lambda c:abs(c[0][2]-lerp(lo,hi,j)))
                ball('Dark leather',add(t,(p1*.94,.061*side,0)),.0112,6,ST)
    if not puffer:
        for v in (-1,1):
            a0=add(centre(.712),(.139,.011*v,0));b0=add(centre(.92),(.103,.126*v,.003));c0=add(centre(.942),(.104,.078*v,.018));d0=add(centre(.963),(.088,.102*v,.022))
            face(m,[a0,b0,c0,d0],key=C)
            pipe(m,[a0,b0,c0,d0],.007,6,ST)
def neckwear(m,pos,hood):
    if hood:
        ball(hood,add(pos,(-.129,0,-.079)),(.108,.178,.114),12,C)
        path=[add(pos,(-.119+.074*cos(a),.171*sin(a),-.056+.019*sin(2*a)))for a in np.linspace(-1.58,1.58,13)]
        pipe(hood,path,.034,7,C)
    if not m:return
    for j in (0,1):
        rings=[]
        for i,(u,v) in enumerate(circle(28)):
            cy=.013*sin(v*4.)-.009*u
            c=add(pos,(.101*u,.105*v,cy-.041*j+.007))
            r=.0327+.004*sin(5*u+j)
            rings.append([add(c,(r*u*x,r*v*x,r*y))for x,y in circle(10)])
        for q,n in cycle(rings):ribbon(m,q,n,True,True,ACC)
    for i in (0,1):
        ps=None
        for j,t in enumerate(np.linspace(0.,1.,11)):
            z=-t*(.28 if not i else .195)
            x=.128+.037*sin(t*1.734)+.012*i
            y=.027+.035*sin(t*2.337)-.066*i
            qs=[add(pos,(x+.006*sin(a*8+t*6),y+a*.079,z-.016))for a in np.linspace(-.46,.46,6)]
            if ps:ribbon(m,ps,qs,False,True,ACC)
            ps=qs
        for p in ps:tube(m,p,add(p,(-.005,0,-.023)),.0028,4,key=ACC)
def hooded_bag(color,off=0):
    center=(-.161,0,1.218+off)
    seq=[]
    for z,x,y in [(-.219,.046,.084),(-.199,.082,.136),(-.073,.099,.168),(.046,.103,.164),(.138,.09,.148),(.197,.06,.123),(.214,.026,.07)]:
        seq.append((add(center,(0,0,z)),x,y))
    cloth_tube(color,seq,16,ACC,.016,.49,True)
    ball(color,add(center,(-.093,0,-.086)),(.057,.139,.104),10,ACC)
    for s in (-1,1):
        path=[(-.143,.091*s,1.38),(.017,.132*s,1.476),(.14,.138*s,1.381),(.151,.157*s,1.257),(.019,.189*s,1.096),(-.138,.13*s,1.057)]
        pipe(color,[add(p,(0,0,off))for p in path],.024,7,ACC)
        box('Gunmetal',.144,s*.157,1.248+off,.023,.043,.057,0,ACC)
    box('Leather',-.299,0,1.144+off,.015,.067,.054,0,ACC)
    for x in [-.027,.031]:box('Nickel',-.31,x,1.154+off,.009,.003,.021,0,ACC)
def canopy(c,side,col,alt=None):
    # Independent gores stretch between real ribs. Ferrule, runner, crook, and spokes are visible from below.
    shaft=unit((-.169,-.184*side,1.))
    t=unit(cross((0,1,0),shaft));u=cross(shaft,t)
    def p(a,r,z):return add(c,add(vec(shaft,z),add(vec(t,r*cos(a)),vec(u,r*sin(a)))))
    tube('Nickel',p(0,0,-.075),p(0,0,.961),.006,7,key=UMB)
    pipe('Vintage leather',[p(pi,.058-.058*cos(a),-.076-.058*sin(a))for a in np.linspace(0.,pi,12)],.012,6,UMB)
    tube('Hinges',p(0,0,.835),p(0,0,.963),.014,8,key=UMB)
    tube('Hinges',p(0,0,.56),p(0,0,.607),.019,7,key=UMB)
    count=10
    for i in range(count):
        a=i*tau/count
        def q(t,v):
            cr=sin(pi*v);r=.634*t*(1.-.048*cr)
            return p(a+tau*v/count,r,.892-.231*t**1.783-.014*cr*t)
        ps=None
        for j in range(7):
            t0=j/6
            qs=[q(t0,k/4.)for k in range(5)]
            if ps:ribbon(alt if alt and i%2 else col,qs,ps,False,True,UMB)
            ps=qs
        pipe('Hinges',[q(j/6.,0)for j in range(7)],.0035,4,UMB)
        beam('Chain',p(0,0,.567),q(.511,0),.008,.006,UMB)
        ball('Hinges',q(1,0),.0087,6,UMB)
def case(pos):
    # Hard-shell wheelie-case, twin telescopic handle and leather loops.
    x,y,z=pos;x-=.443
    m='Claret'
    def q(a,b,h):return x+a+h*.405,y+b,.058+h
    for s in [-1.,1.]:
        p=q(-.089,.144*s,.006)
        beam('Bakelite',p,q(-.041,.138*s,.147),.044,.051,ACC)
        tube('Rubber',add(p,(0,-.029,0)),add(p,(0,.029,0)),.069,8,key=ACC)
        p=q(.087,.131*s,.298);r=(pos[0],pos[1]+.131*s,pos[2])
        tube('Steel',p,r,.011,6,key=ACC)
    tube('Bakelite',add(pos,(0,-.14,0)),add(pos,(0,.14,0)),.017,7,key=ACC)
    beam(m,q(0,0,.032),q(0,0,.648),.367,.264,ACC)
    for v in np.linspace(-.148,.146,6):
        beam(m,q(-.131,v,.089),q(-.131,v,.635),.028,.028,ACC)
    for s in [-1.,1.]:beam('Black',q(0,.183*s,.073),q(0,.183*s,.643),.018,.016,ACC)
def resident(i,style,outer,pants,hair,skin,headwear,scarf,action,step,angle,gender=0):
    rng.seed(i*3889+9)
    name='Walker %02d'%i
    group(LIB+name)
    female=bool(gender);puffer=style=='quilt';slim=female or style=='pea'
    back=action=='ruck';rain=action.startswith('umbrella')
    w=rng.uniform(.912,1.009) if slim else rng.uniform(.968,1.085)
    S=1 if step>=0 else -1;dz=-.033*abs(step)
    neck=1.459+dz
    boot=rng.choice(['Oiled boot','Laced boot','Dark leather','Trainers'])
    for s in [-1,1]:
        lead=S*s
        x=step*s*(.296 if lead>0 else .281)+.012
        A=(.0,.089*s,.915+dz)
        B=(x,(.082+rng.uniform(-.028,.029))*s,.092+(abs(step)*.093 if lead<0 else .0))
        leg(A,B,s,pants,boot,slim,.956 if slim else 1.04)
    lo={'mac':.653,'quilt':.834,'pea':.799,'parka':.744,'long':.574,'shell':.848}[style]+dz
    coat(outer,w,lo,neck,puffer,slim,i*.537,style=='shell')
    nose=.051 if not back else .07
    pos=(nose,.0,1.602+dz)
    haircut=(1 if female and i%3 else 2 if female else 3 if i%4==1 else 0) if not headwear else 0
    head(pos,angle,.106 if not action=='read' else .491,skin,hair,haircut,headwear,slim,not female and i%4==3,i in (6,11,14,19))
    tube(skin,(.04,0,neck-.063),add(pos,(-.009,0,-.047)),.058,13,key=F,smooth=True)
    neckwear(scarf,(.045,0,neck+.007),outer if style in ('parka','shell','quilt') else None)
    for side in (-1,1):
        k=side*.199*w
        a=(.036-.034*step*side,k,1.374+dz)
        elbow=(-.048-side*step*.119,k*1.231,1.085+dz)
        end=(.069-.199*step*side,k*1.113,.883+dz+.051*abs(step))
        glove=None
        if rain and side==1:
            elbow=(.031,k*1.29,1.102+dz)
            end=(.237,.189,1.207+dz)
            glove='Dark leather'
            canopy(end,side,action.split(':')[1],None)
        elif action=='case' and side<0:
            elbow=(-.077,-.253,1.087+dz)
            end=(-.213,-.35,.866+dz)
            glove='Brown bag';case(end)
        elif action=='read' and side==-1:
            elbow=(.082,-.245,1.134+dz)
            end=(.294,-.113,1.263+dz)
            glove=skin
            beam('Black',end,add(end,(.03,0,.131)),.071,.012,ACC)
            beam('Cool screen',add(end,(-.009,0,.012)),add(end,(.021,0,.125)),.06,.012,ACC)
        elif action=='bag' and side==-1:
            end=(.074,-.302,.861+dz);glove='Dark leather'
            for v in (-.085,.085):tube('Parchment',end,add(end,(v,0,-.171)),.007,5,key=ACC)
            box('Pulp',end[0],end[1],end[2]-.331,.31,.128,.361,0,ACC)
            box('Cushion',end[0],end[1]-.067,end[2]-.291,.139,.008,.074,0,ACC)
        elif action in ('pockets','read') or (rain and side==-1) or (action=='case' and side>0):
            elbow=(-.062,k*1.25,1.116+dz);end=(.077,k*.75,1.011+dz);glove=outer
        arm(a,elbow,end,outer,side,puffer,glove,skin)
    if back:hooded_bag(['Backpack','Brown bag','Dark leather','Forest tartan'][i%4],dz)
    if action=='satchel':
        pipe('Brown bag',[(-.126,.159,.868),(-.172,.055,1.301),(-.013,-.126,1.452),(.104,-.139,1.414),(.178,.076,1.149),(.083,.204,.937)],.017,7,ACC)
        box('Satchel',-.02,.238,.891,.277,.101,.241,.018,ACC)
        box('Vintage leather',-.02,.29,.94,.273,.023,.112,.018,ACC)
        box('Brass',-.02,.305,.901,.039,.009,.029,0,ACC)
    # Curve the upper back and let the shoulder line rise on the loaded side.
    for key,obj in world.active.items():
        if key in (LEG,SH) or (key==ACC and action=='case'):continue
        v=np.frombuffer(obj.verts,dtype=np.float32).reshape(-1,3)
        above=np.clip((v[:,2]-.826)/.78,0,1)
        lean=.078 if action=='read' else .049 if action in ('case','ruck') else .017+.027*abs(step)
        v[:,0]+=lean*above**1.43
        v[:,1]+=.019*step*above
        v[:,2]+=(.057*v[:,1]*step)*above
    return name
wardrobe=[
 ('quilt','Rubberised navy','Indigo denim','Dark hair','Skin G',None,'Blue wool','ruck',.911,-.12,0),
 ('long','Charcoal wool','Black wool','Copper hair','Skin H',None,'Forest tartan','satchel',-.763,.089,1),
 ('parka','Waxed cotton','Blue jeans','Chestnut hair','Skin D','Black wool','Stone grey','pockets',.578,-.292,0),
 ('quilt','Windshell','Cargo','Black hair','Skin J','Grey cotton',None,'case',-.734,.261,0),
 ('mac','Red mac','Indigo denim','Fair hair','Skin G',None,'Blue wool','umbrella:Umbrella navy',.834,.136,1),
 ('pea','Blue wool','Slate wool','Chestnut hair','Skin F',None,'Oxblood wool','read',.121,-.166,0),
 ('mac','Dijon','Indigo denim','Chestnut hair','Skin D',None,'Black wool','ruck',-.926,-.15,1),
 ('parka','Sea wool','Khaki twill','Silver hair','Skin H',None,'Charcoal wool','umbrella:Black silk',-.338,.182,0),
 ('shell','Marine','Blue jeans','Dark hair','Skin E',None,None,'ruck',.859,.337,0),
 ('long','Khaki twill','Charcoal wool','Black hair','Skin I','Dove','Terra','pockets',.542,-.29,1),
 ('pea','Oxblood wool','Indigo denim','Fair hair','Skin H',None,'Oat cashmere','bag',.672,.181,1),
 ('quilt','Black wool','Black wool','Dark hair','Skin D','Dijon',None,'ruck',-.852,.086,0),
 ('parka','Scarlet','Slate wool','Dark hair','Skin E',None,'Marine','walk',-.945,.05,0),
 ('mac','Dove','Black wool','Silver hair','Skin H',None,'Berry','umbrella:Umbrella red',.419,-.261,1),
 ('long','Black wool','Indigo denim','Black hair','Skin G','Stone knit','Green tartan','umbrella:Bottle silk',-.917,.087,1),
 ('pea','Peacoat','Cargo','Dark hair','Skin D',None,'Stone knit','pockets',.162,.337,0),
 ('quilt','Leaf coat','Grey cotton','Chestnut hair','Skin F',None,'Dove','bag',-.393,-.197,1),
 ('shell','Stone grey','Blue jeans','Silver hair','Skin H',None,None,'case',.791,-.083,0),
 ('mac','Plum','Black wool','Black hair','Skin I',None,'Silk scarf','umbrella:Umbrella moss',-.797,.164,1),
 ('parka','Mid grey','Indigo denim','Blond hair','Skin G','Blue wool','Rubberised navy','walk',.941,-.12,0),
 ('pea','Forest tartan','Cargo','Chestnut hair','Skin D','Charcoal wool',None,'satchel',.691,.185,0),
 ('mac','Duffel','Slate wool','Dark hair','Skin F',None,'Oxblood wool','pockets',-.882,-.34,0),
 ('shell','Sea wool','Blue jeans','Dark hair','Skin J',None,None,'read',.181,.18,0),
 ('long','Stone grey','Black wool','Copper hair','Skin H','Berry','Oat cashmere','walk',-.841,.256,1)]
def cast():
    for i,person in enumerate(wardrobe,1):resident(i,*person)
    world.status()
def place(i,x,y,a,h=1.,z=None):
    if z==None:z=pavement(x,y)
    copygroup(LIB+'Walker %02d'%i,(x,y,z-.008),a,(h,h,h),'Passer-by %02d'%i)
def lineup():
    cast()
    group(D+'/Contact sheet')
    for j in range(4):
        for u in range(6):
            i=j*6+u+1
            place(i,(u-2.5)*1.621,-j*12,(-pi*.481 if u%3==1 else -pi*.664 if u%3==0 else -.327),1.,0.)
        box('Flag',0,-j*12-2.,-.108,36.,11.99,.213)
        for k in range(2):
            fr=1+2*j+k
            pos=(1.66,-j*12-9.157,1.492) if k==0 else (-2.6,-j*12+7.269,1.557)
            world.cams.append(['Test '+str(fr),fr,pos,(0,-j*12,1.061),31 if k==0 else 25,0])
    world.cams.append(['Test 9',9,(-.898,-2.426,1.617),(-.827,0,1.297),51,0])
    world.cams.append(['Test 10',10,(-3.31,-2.785,1.338),(-3.948,0,1.199),47,0])
    world.cams.append(['Test 11',11,(3.059,-1.867,1.527),(2.461,0,1.422),45,0])
if __name__=='__main__':
    world.start();lineup();world.done()
def build():
    cast()
    points=[];rng.seed(5418)
    def put(i,x,y,a,h=None,z=None):
        if not h:h=rng.uniform(.932,1.029) if wardrobe[i-1][-1] else rng.uniform(.962,1.087)
        if z==None:z=pavement(x,y)
        place(i,x,y,a,h,z)
        points.append((i,x,y,z,a,h,world.section))
    group(D+'/01  Descending from Princes Street')
    # Main sightline at x=3.31. Allow unimpeded passage through the planters on the carriageway.
    for item in [
      (1,8.58,143.97,-1.616,1.023),(2,9.567,144.53,-1.445,.966),(20,10.788,139.31,-1.793,1.072),
      (13,6.94,124.21,1.438,1.011),(3,8.115,122.809,1.779,.996),(6,9.771,128.39,.869,.971),
      (8,-6.643,125.791,-1.573,1.024),(24,-7.792,126.059,-1.514,.926),
      (16,-6.168,116.4,1.583,.978),(11,-7.643,111.936,1.717,.96),(9,-6.763,111.312,1.649,1.049),
      (7,4.729,112.53,1.421,.975),(16,5.417,111.862,1.636,1.05),(12,7.991,109.73,-1.387,1.044),
      (4,6.812,108.24,-1.447,.987),(17,6.712,103.931,-.816,.979),(15,9.368,102.734,-1.856,.945),
      (23,11.143,116.471,2.621),(18,6.613,157.51,-1.421),(6,-7.082,162.371,-.166),
      (21,-7.939,169.293,1.253),(5,-6.537,169.661,1.318),(12,9.53,175.198,-1.692),(4,7.834,176.844,-1.687),
      (10,9.419,189.732,-2.215),(11,-6.716,181.132,1.637),(1,-7.702,180.184,1.569)]:
        put(*item)
    group(D+'/02  Coffee and train arrivals')
    for item in [(5,5.396,99.24,1.849),(2,6.654,98.119,1.401),(10,10.82,94.773,1.424),(16,11.045,93.454,.621),
      (18,8.441,89.286,-1.524),(23,5.35,85.133,-.34),(9,2.394,87.705,-1.771),(4,4.511,80.26,-1.109),
      (20,-2.276,84.334,-1.365),(21,-3.32,81.392,-1.385),(8,-6.447,87.38,-1.629),(14,-5.436,77.841,1.309),
      (22,-7.16,95.017,3.021),(15,-7.714,104.643,2.784),(6,-7.586,103.81,2.643),
      (1,9.142,71.521,-.368),(3,8.554,70.957,-.149),(17,6.78,72.045,1.689),(12,8.717,74.021,1.904),
      (8,6.337,68.248,1.957),(11,6.969,65.789,1.671),(13,11.121,69.484,2.453),
      (5,10.174,67.453,2.756),(16,7.741,62.23,1.294),(7,6.593,60.116,1.411),
      (15,-7.075,67.224,.034),(23,-6.06,64.44,-.145),(14,-7.465,56.279,-1.699),(6,-6.263,42.27,-2.799),
      (21,-7.672,36.213,1.496),(17,-6.654,36.031,1.664),(5,9.407,53.473,-1.432),(20,6.62,44.091,-1.672),
      (10,7.364,36.511,1.415),(6,10.576,30.255,-2.164),(16,7.153,22.274,-1.486),(4,6.708,24.933,-1.523),
      (24,-7.794,26.266,1.671),(1,-7.024,25.693,1.637),(10,-8.081,16.834,2.43),(8,4.761,11.605,-.018),
      (11,3.929,11.388,-.124),(2,-5.054,12.282,3.218),(19,-7.16,9.921,-2.717),(17,10.082,11.331,.562)]:
        put(*item)
    group(D+'/03  The junction')
    for item in [(12,9.852,-9.354,3.057),(20,11.22,-9.696,3.218),(15,7.844,-14.823,-1.488),
        (3,-5.475,-15.237,-1.65),(24,-4.623,-16.245,-1.569),(6,-9.817,-11.643,-2.882),
        (8,-15.074,-10.337,-2.777),(17,-17.121,-.229,-2.63),(19,-29.376,-3.347,-2.986),
        (3,-31.38,-3.091,-2.864),(1,-41.733,-14.461,.483),(23,-54.412,-7.338,-.43),
        (14,-65.67,-8.141,-2.925),(9,-82.157,-8.94,.127),(4,17.812,1.683,.305),
        (22,19.143,-9.993,-.092),(21,20.233,-10.078,-.141),(15,28.978,-10.105,3.162),
        (1,32.441,2.851,-.198),(14,46.755,2.234,.193),(7,48.917,2.492,.18),
        (16,54.491,-8.104,-.113),(5,69.82,1.456,-.073),(9,74.046,-8.741,2.99),
        (23,83.911,2.25,-1.683),(17,94.441,1.474,3.018),(18,102.901,1.094,3.161),
        (14,111.427,-8.44,.129),(10,120.782,2.227,.076),(2,137.523,2.28,2.821),
        (12,143.969,2.619,2.857),(8,157.294,2.476,2.843),(16,166.19,-9.034,.081)]:
        put(*item)
    group(D+'/04  Cockburn Street')
    # Distances are along the curve. Signed offsets are measured to the right walking uphill.
    for i,s,d,direction in [
          (2,30.934,-4.44,1),(1,31.329,-5.529,1),(16,36.631,4.352,-1),(3,42.894,-4.411,1),
          (5,48.672,4.511,1),(10,49.26,5.687,1),(7,55.712,-4.354,-1),(12,56.293,-5.317,-1),
          (20,63.335,4.679,1),(14,68.424,-4.842,-1),(21,72.719,-4.227,1),
          (17,80.419,-4.752,1),(8,84.808,4.154,-1),(22,85.634,5.145,-1),(23,93.611,-4.336,-1),
          (10,97.36,4.304,-1),(24,108.784,-4.617,1),(13,109.184,-5.348,1),(11,113.743,4.667,1),
          (20,116.884,-4.085,-1),(2,123.226,-4.337,-1),(16,128.549,5.374,-1),
          (14,141.518,4.67,1),(19,146.213,-4.936,-1),(11,152.174,4.49,-1),
          (1,157.652,4.787,1),(2,158.426,5.68,1),(6,164.681,-4.565,1),
          (12,173.161,-4.534,-1),(17,182.246,4.733,1),(15,191.431,-4.661,1),(22,191.911,4.848,1),
          (20,197.62,-4.78,-1),(7,202.378,-4.235,1),(10,207.58,-4.611,-1),(14,214.791,-4.59,1),
          (21,221.256,4.028,1),(9,222.175,5.116,1),(6,225.337,-4.567,-1),(3,231.43,4.187,1),
          (5,236.517,-4.944,1),(18,240.334,4.229,-1)]:
        a=cock.angles[cock.seg(s)]+(0 if direction==1 else pi)+rng.uniform(-.127,.127)
        put(i,*cock.pos(s,d),a)
    group(D+'/05  The slope and closes')
    for i,j,d in [(2,27,.979),(1,29,1.801),(24,79,.979)]:
        t=Frame((10.993,-45.73),(9.973,-81.839))
        x=(j+.693)*(t.L-4*.57)/98+(j//24)*.57
        put(i,*t.p(x,d),t.a,.986,4.606+(j+1)*14.78/98)
    group(D+'/06  High Street')
    for i,x,d,sgn in [
        (19,178.7,5.29,1),(10,172.771,-5.544,1),(23,155.114,5.374,-1),(12,150.69,5.48,-1),
        (11,151.579,4.635,-1),(5,142.242,-4.879,-1),(17,133.731,4.861,1),(18,135.537,5.347,1),
        (2,128.664,-4.797,-1),(1,127.972,-5.692,-1),(20,120.154,4.916,-1),(23,117.712,-5.775,-1),
        (15,109.781,5.415,1),(22,105.487,-5.168,-1),(19,98.971,5.147,1),(10,97.935,4.444,1),
        (17,90.414,-5.296,1),(16,81.66,-4.827,-1),(9,80.313,-5.522,-1),(8,76.09,5.017,1),
        (11,63.743,4.981,-1),(14,57.636,-5.083,1),(1,50.276,-4.648,1),(12,46.63,4.882,1),
        (20,40.185,-5.813,-1),(5,30.019,-4.734,-1),(2,28.512,-5.454,-1),(16,22.13,4.811,1),
        (17,14.491,-3.871,-1),(10,8.671,4.817,1),(6,1.344,-5.447,1),(19,-7.34,-4.956,-1),
        (11,-13.941,-5.259,-1),(1,-22.342,4.724,1),(9,-30.442,4.675,-1),(5,-45.93,-5.141,1),
        (21,-51.33,-5.188,1),(7,-72.441,4.732,-1),(22,-80.21,-4.854,1),(23,-111.143,-5.42,-1)]:
        put(i,x,yhigh(x)+d,(pi if sgn<0 else 0)+rng.uniform(-.159,.16))
    group(D+'/07  Princes Street')
    from land import yp,zp
    for j in range(29):
        x=-110.65+9.65*j;y=yp(x)+rng.choice([-1,1])*rng.uniform(9.817,11.88)
        if abs(x)<8.176:continue
        if j==20:y+=1.016
        put(rng.randrange(1,24),x,y,pi*(j%2)+.074,z=zp(x)+.117)
    # Static street groups in the western extension. Each record stores the
    # wardrobe, surveyed XY, heading, uniform scale and contact height.
    for name,rows in json.loads((ROOT/'model/westcast.json').read_text()).items():
        group(D+'/'+name)
        for row in rows:put(*row)
    # Per-person site schedule for clearance tests; the scene does not need this file to open.
    (BUILD/'cast.json').write_text(json.dumps(points))
    world.prop['Travellers']=len(points)
    print('Passers-by',len(points),flush=True);world.status()
