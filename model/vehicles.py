"""Traffic at Waverley. Vehicle-local +X is forwards, +Y is port. Dimensions in metres."""
from promenade import *
T='17  The taxi rank and buses'
LIB='Library/Transport/'
BODY='01  Coachwork'
BRIGHT='02  Polished metal'
SHADES='03  Safety glass'
WHEEL='04  Wheels'
LAMP='05  Lighting'
SEAT='06  Interior fittings'
MARK='07  Paint and lettering'
def bez(x):return x*x*(3-2*x)
def dial(m,x,y,z,rx,rz,depth,k=LAMP,n=14):
    # oval in the YZ plane
    a=[(x-depth*.5,y+u*rx,z+v*rz)for u,v in circle(n)]
    b=[(x+depth*.5,y+u*rx,z+v*rz)for u,v in circle(n)]
    ribbon(m,a,b,True,True,k);face(m,b,key=k);face(m,a[::-1],key=k)
def rim(m,x,z,r,profile,n=32):
    p=None
    for y,d in profile:
        q=[(x+(r+d)*v,y,z+(r+d)*u)for u,v in circle(n)]
        if p is not None:ribbon(m,p,q,True,True,WHEEL)
        p=q
def wheel(x,y,r,kind='cab'):
    s=1 if y>0 else -1
    z=r-.003
    def axle(m,a,b,rr,n=20):
        tube(m,(x,y+s*a,z),(x,y+s*b,z),rr,n,key=WHEEL,smooth=True)
    # Shoulder, two tread grooves, bead, recessed disc, tyre sidewall and hubcap.
    lat=[(-.093,-.145),(-.111,-.08),(-.111,-.065),(-.105,-.032),(-.086,-.011),(-.069,-.002),(-.035,0),(-.032,-.008),(-.026,-.008),(-.021,0),(.034,0),(.037,-.008),(.043,-.008),(.047,0),(.071,-.003),(.096,-.017),(.109,-.054),(.109,-.08),(.099,-.12),(.099,-.143)]
    rim('Tyre',x,z,r,[(y+s*u,d)for u,d in (lat if s>0 else lat[::-1])])
    rim('Sidewall',x,z,r,[(y+s*.11,d)for d in (-.064,-.089)])
    axle('Wheel arch',-.1,.079,r-.108)
    axle('Brake disk',.08,.086,r-.133)
    rim('Hub',x,z,r,[(y+s*t,d)for t,d in [(.079,-.143),(.097,-.128),(.106,-.114),(.105,-.105),(.093,-.103)]])
    if kind=='cab':
        axle('Steel',.08,.101,r-.124)
        for j in range(10):
            a=j*tau/10
            u=x+(r-.158)*cos(a);v=z+(r-.158)*sin(a)
            tube('Black',(u,y+s*.10,v),(u,y+s*.104,v),.014,7,key=WHEEL)
        rim('Stainless',x,z,r,[(y+s*d,t)for d,t in [(.103,-.184),(.11,-.196),(.12,-.198),(.127,-.231),(.138,-.251),(.14,-r+.014)]])
        axle('Cab trim',.13,.146,.028,11)
    elif kind in ('bus','van'):
        axle('Steel',.085,.101,r-.131,22)
        axle('Wheel liner',.097,.111,.122,18)
        axle('Gunmetal',.11,.136,.094,16)
        for j in range(8):
            a=j*pi/4.;u=x+(r-.169)*cos(a);v=z+(r-.169)*sin(a)
            tube('Wheel arch',(u,y+s*.09,v),(u,y+s*.103,v),.019,7,key=WHEEL)
    else:
        for j in range(10):
            a=j*pi/5+.079
            beam('Hub',(x+.059*cos(a),y+s*.096,z+.059*sin(a)),(x+(r-.12)*cos(a+.166),y+s*.099,z+(r-.12)*sin(a+.166)),.03 if j%2 else .046,.032,WHEEL)
        axle('Steel',.073,.113,.071,14)
        axle('Cab trim',.112,.119,.041,12)
    for j in range(5):
        a=j*tau/5
        tube('Nickel',(x+.058*cos(a),y+s*.109,z+.058*sin(a)),(x+.058*cos(a),y+s*.126,z+.058*sin(a)),.009,6,key=WHEEL)
def corners(x0,x1,w,r,ny=6,z=0):
    rings=[]
    for i,(u,v) in enumerate([(x1-r,w-r),(x0+r,w-r),(x0+r,-w+r),(x1-r,-w+r)]):
        for j in range(ny+1):
            a=pi*.5*(i+j/ny)
            rings.append((u+r*cos(a),v+r*sin(a),z))
    return rings
def loftp(m,profile,k=BODY,n=6,smooth=True):
    old=None
    for i,(z,x0,x1,w,r) in enumerate(profile):
        p=corners(x0,x1,w,r,n,z)
        mat=m if isinstance(m,str) else m[max(0,i-1)]
        if old:ribbon(mat,old,p,True,smooth,k)
        else:face(mat,p[::-1],key=k)
        old=p
    face(mat,old,key=k)
def plate(x,z,rear,txt,w=.512,depth=.12):
    f=post_at(x,0,-pi/2 if rear else pi/2)
    f.b('Black',0,.011,z,w,.041,depth,BRIGHT)
    f.b('Ochre' if rear else 'Opal',0,.034,z,w-.014,.009,depth-.013,BRIGHT)
    f.b('Sign blue',-.5*w+.031,.042,z,.046,.008,depth-.018,BRIGHT)
    f.txt(txt,.018,z,.044,.095,'Black','Condensed',w-.103,.003,MARK)
    f.txt('UK',-.5*w+.031,z-.014,.048,.043,'White','Sans',.034,.002,MARK)
def benchseat(x,y,z,w=.444,c='Headrest'):
    box(c,x,y,z+.123,.45,w,.236,0,SEAT)
    beam(c,(x-.179,y,z+.222),(x-.239,y,z+.696),w,.128,SEAT)
    ball(c,(x-.263,y,z+.812),(.079,.152,.109),8,SEAT)
def mirrors(x,w,h,m):
    for s in (-1,1):
        beam('Cab trim',(x+.033,w*s,h-.037),(x,(w+.146)*s,h+.037),.044,.039,BRIGHT)
        ball(m,(x-.017,(w+.183)*s,h+.088),(.088,.132,.087),10,BRIGHT)
        dial('Mirror glass',x-.068,(w+.182)*s,h+.091,.108,.069,.013,SHADES,13)
        dial('Indicator',x+.044,(w+.184)*s,h+.082,.095,.016,.013,LAMP,8)
def motorcar(name,m,kind,registration,lights=True,for_hire=True):
    group(LIB+name)
    mark0=len(world.text)
    cab=kind=='cab';van=kind=='van';estate=kind=='estate';city=kind=='city'
    L,w,r,front,rear,z0,belt,roof={
           'cab':(2.307,.909,.333,1.457,-1.453,.202,1.061,1.834),
           'city':(1.974,.858,.312,1.274,-1.226,.177,.976,1.501),
           'estate':(2.365,.918,.339,1.484,-1.34,.172,1.048,1.542),
           'van':(2.508,1.009,.355,1.567,-1.55,.268,1.098,2.046)}[kind]
    tyre_y=w-.107
    box('Wheel arch',0,0,z0+.097,L*1.837,w*1.334,.187,0,WHEEL)
    # Continuous side skin with open semicircular wheel wells and lipped arches.
    for s in (-1,1):
        path=[(-L+.093,z0+.156),(-L+.238,z0+.112)]
        for x in [rear,front]:
            R=r+.062
            x0=x-R
            path.append((x0-.057,z0+.019))
            arc=[(x+R*cos(a),r+.019+R*sin(a)) for a in np.linspace(pi,0,17)]
            path.extend(arc);path.append((x+R+.035,z0+.012))
            for k,dr,dy in [(m,.016,.011),('Cab trim',0,.0)]:
                pp=[(u,s*(w+dy),v)for u,v in arc]
                pipe(k,pp,.021 if k==m else .012,6,WHEEL)
            q=[(u,s*(w+.006),z)for u,z in arc]
            p=[(u,s*(w-.239),z)for u,z in arc]
            ribbon('Wheel arch',q,p,False,True,WHEEL)
            face('Wheel arch',p,key=WHEEL)
            wheel(x,tyre_y*s,r,kind)
        path.extend([(L-.228,z0+.097),(L-.136,z0+.103)])
        def width(x):return w-.039*(abs(x)/L)**9-.024*(abs(x)/L)**36
        def paneledge(x,h,t):return (x,s*(width(x)+t),h)
        rows=[
            [paneledge(x,h,-.009) for x,h in path],
            [paneledge(x,lerp(h,belt,.289),.007)for x,h in path],
            [paneledge(x,lerp(h,belt,.827),.008)for x,h in path],
            [paneledge(x,belt-.041,-.004) for x,h in path],
            [paneledge(x,belt,-.025) for x,h in path]]
        for p,q in pairs(rows):
            if s>0:p=p[::-1];q=q[::-1]
            ribbon(m,p,q,False,True,BODY)
        # Sills, doors and side trim.
        for v,zz,t in [('Cab trim',z0+.014,.069),('Nickel' if cab else 'Cab trim',z0+.106,.021),(m,z0+.166,.036)]:
            box(v,(front+rear)*.5,s*(w-.018),zz,front-rear-2*r-.195,.067,t,0,BODY)
        if cab:
            box('Cab trim',-.032,s*(w+.036),.215,1.839,.138,.077,0,BODY)
            box('Steel',-.032,s*(w+.113),.231,1.831,.019,.021,0,BRIGHT)
        if van:
            box('Cab trim',-.178,s*(w+.009),.533,front-rear-2*r-.164,.026,.129,0,BODY)
        for x1,x2 in [(rear+.034,front-.233)]:
            beam('Steel' if cab else 'Cab trim',(x1,s*(w+.014),belt-.082),(x2,s*(w+.014),belt-.081),.009,.013,BRIGHT)
    # Where the fenders turn around the ends, use an ellipsoid quarter in plan.
    for s in (-1,1):
        capx=L if s>0 else L-.012
        d0=.136 if s>0 else .081
        for n in (-1,1):
            def profile(h,offset,z):
                return [(s*(capx-d0+d0*cos(a)+offset),n*(w-.268+(.255-.039)*sin(a)+offset),z) for a in np.linspace(0,pi*.5,9)]
            p0=profile(0,-.029,z0+.128);p1=profile(0,0,belt-.063);p2=profile(0,-.012,belt+.004)
            ribbon(m,p0,p1,smooth=True,key=BODY);ribbon(m,p1,p2,smooth=True,key=BODY)
        box(m,s*(L-.139),0,.5*(belt+z0+.113),.269,1.35*(w+.037),belt-z0-.082,0,BODY)
    # Bumpers curve back around both corners.
    for s in (-1,1):
        xx=L+.075 if s>0 else L+.061
        ps=[]
        for z,t in [(z0+.023,-.107),(z0+.068,-.042),(z0+.143,0),(z0+.208,-.013),(z0+.283,-.075)]:
            l0,l1=((L-.453,xx+t) if s==1 else (-xx-t,-L+.419))
            ps.append((z,l0,l1,w-.017+t*.44,.123))
        loftp(['Wheel liner','Cab trim' if cab or van else m,'Cab trim' if cab else m,m],ps,BRIGHT,6)
        if cab:box('Nickel',s*(xx-.006),0,z0+.172,.021,1.407,.026,0,BRIGHT)
        if s>0:
            box('Cab trim',xx,0,z0+.093,.018,1.095,.072,0,BRIGHT)
            for y in (-.716,.716):dial('Headlight',xx-.023,y,z0+.126,.052,.052,.021)
    # Cabin support posts, painted roof and waist.
    baseX,tailX,topX,topTail={
        'cab':(1.083,-1.923,.608,-1.762),'city':(1.157,-1.736,.411,-1.378),
        'estate':(1.18,-2.099,.43,-1.716),'van':(1.824,-2.386,1.219,-2.353)}[kind]
    w1=w-.049;w2=w-.189 if not van else w-.13
    gb=belt+.034;gt=roof-(.108 if cab else .124)
    loftp(m,[(belt-.101,-L+.115,L-.136,w-.037,.172),(belt-.023,-L+.088,L-.147,w-.009,.19),(belt+.013,-L+.132,L-.216,w-.061,.237),(gb,tailX,baseX,w1,.192)],BODY,5)
    loftp(m,[(gt-.032,topTail,topX,w2+.019,.086),(gt+.017,topTail-.034,topX+.017,w2+.013,.121),(gt+.069,topTail+.011,topX-.074,w2-.051,.166),(roof-.008,topTail+.103,topX-.167,w2-.157,.217),(roof,topTail+.231,topX-.26,w2-.241,.286)],BODY,5)
    # Slightly bowed front and rear windscreens. Seals at both edges; black pillars between door lights.
    for s in (1,-1):
        ax=baseX if s==1 else tailX
        tx=topX if s==1 else topTail
        glaze='Windshield' if s==1 else ('Rear glass' if not van else m)
        bottom=[];top=[]
        for i in range(13):
            u=i/6.-1.;q=u*u
            bottom.append((ax+s*(.038-.128*q),u*(w1-.062),gb+.024*q))
            top.append((tx+s*(.006-.107*q),u*(w2-.023),gt-.027*q))
        ribbon(glaze,bottom,top,False,True,SHADES)
        pipe('Rubber',top,.023,7,SHADES);pipe('Rubber',bottom,.024,7,SHADES)
        for j in (0,-1):
            tube(m,bottom[j],top[j],.067 if cab else .062,9,key=BODY,smooth=True)
        if s==1:
            for j in (2,7):
                ps=[bottom[j],along(bottom[j+2],top[j+2],.123),along(bottom[j+3],top[j+3],.171)]
                pipe('Black',ps,.011,6,BRIGHT)
                tube('Rubber',along(bottom[j+1],top[j+1],.12),along(bottom[j+4],top[j+4],.221),.019,6,key=BRIGHT)
        if van and s<0:
            box('Cab trim',tailX-.089,0,1.087,.069,.032,1.511,0,BRIGHT)
            for v in [-.426,.426]:
                box('Van glass',tailX-.059,v,1.59,.088,.752,.559,0,SHADES)
    for s in [-1,1]:
        stops=[(tailX+.102,topTail+.115),(-1.348,-1.243),(-.267,-.253),(.656,.621),(baseX-.094,topX-.071)] if cab else [(tailX+.096,topTail+.122),(-1.251,-1.166),(-.317,-.441),(baseX-.11,topX-.081)]
        if cab:stops[-2]=(.606,.283)
        if van:stops=[(tailX+.07,topTail+.065),(-1.083,-1.1),(.246,.178),(baseX-.086,topX-.089)]
        for j,((x0,tx0),(x1,tx1)) in enumerate(pairs(stops)):
            color=m if van and j<2 else 'Cab glass' if cab else 'Van glass' if van else 'Rear glass' if j<2 else 'Windshield'
            ps=[(x0,s*w1,gb),(x1,s*w1,gb),(tx1,s*w2,gt),(tx0,s*w2,gt)]
            face(color,ps if s<0 else ps[::-1],key=SHADES)
            for k in range(4):
                width=.044 if k==1 and j<2 else .014
                if (k==3 and not j)or(k==1 and j==len(stops)-2):width=.061
                beam(m if (k==3 and not j) or van else 'Cab trim',ps[k],ps[(k+1)%4],width,.011+width,BRIGHT)
            if not (van and j<2):
                beam('Nickel' if cab or estate else 'Rubber',(x0,s*(w1+.013),gb+.009),(x1,s*(w1+.013),gb+.009),.022,.019,BRIGHT)
            if j and not(cab and j==3):
                xh=x0+.131;d=w+.023
                box('Cab trim',xh,s*d,belt-.116,.204,.02,.057,0,BRIGHT)
                box('Nickel' if cab or estate else m,xh,s*(d+.016),belt-.11,.174,.035,.027,0,BRIGHT)
            if j:
                bottom=max(z0+.051,r*2+.108 if x0<rear+.463 else .271)
                pipe('Wheel arch',[(x0,s*(w-.004),gb),(x0-.031,s*(w+.012),belt-.17),(x0-.041,s*(w+.011),bottom)],.007,5,BRIGHT)
        if van:
            g=post_at(-.919,s*(w+.016),0 if s<0 else pi)
            g.b('Van white',0,0,1.45,2.794,.051,.874,BODY)
            g.txt('W A V E R L E Y',0,1.524,.037,.317,'Enamel green','Roman',2.178,.004,MARK)
            g.txt('•   B A K E H O U S E   •',0,1.28,.037,.143,'Cushion','Sans',1.665,.004,MARK)
            g.b('Cushion',0,.03,1.086,2.681,.031,.043,BRIGHT)
        if estate:
            beam('Steel',(topTail+.237,s*(w2-.163),roof+.03),(topX-.217,s*(w2-.163),roof+.021),.052,.043,BRIGHT)
    mirrors(baseX-.202,w-.033,gb,m)
    if not van:
        for x in (topX-.513,topTail+.473):
            for y in (-.424,.424):benchseat(x,y,.358)
    else:
        for y in (-.49,.49):benchseat(.701,y,.529,.565)
    # Dashboard and steering wheel on the UK driver's side.
    box('Cab trim',baseX-.212,0,gb-.038,.376,w*1.664,.18,0,SEAT)
    p=[(baseX-.397+.081*v,-.427+u*.174,belt+.021+.156*v)for u,v in circle(15)]
    pipe('Bakelite',p+[p[0]],.019,6,SEAT)
    # Head and tail lamp clusters, slim front blades and an actual slatted grille.
    if cab:
        loftp(m,[(belt-.13,.98,L-.065,.701,.232),(belt+.011,1.052,L-.136,.507,.152),(belt+.059,1.067,L-.194,.414,.163)],BODY,6)
        for side in [-1.,1.]:
            pipe('Nickel',[(L+.013,side*.366,.514),(L+.041,side*.371,.907),(L+.024,side*.323,.982),(L+.012,0,.993)],.019,6,BRIGHT)
            y=side*.616
            dial('Cab trim',L-.006,y,.768,.144,.176,.073,n=18)
            dial('Hub',L+.026,y,.806,.116,.123,.039,n=20)
            dial('Front running' if lights else 'Headlight',L+.055,y,.808,.099,.102,.023,n=24)
            dial('Steel',L+.038,y,.631,.106,.049,.027)
            dial('Indicator',L+.059,y,.634,.094,.038,.021)
            dial('Nickel',L+.071,y,.637,.064,.012,.009)
            for t in (-1.,1.):
                dial('Gunmetal',L+.074,y+t*.089,.637,.008,.008,.006)
            tube('Nickel',(1.21,side*.553,belt+.011),(2.149,side*.611,belt-.006),.011,6,key=BRIGHT)
            # Curve the wing over the front of the arch and into the side of the bonnet.
            out=[(1.055,side*.715,belt+.011),(1.423,side*.686,belt+.031),(1.808,side*.686,belt+.022),(2.064,side*.636,belt-.013),(2.225,side*.652,.952),(2.292,side*.66,.797)]
            pipe(m,out,.057,8,BODY)
        box('Wheel arch',L+.017,0,.726,.092,.723,.434,0,BRIGHT)
        for v in np.arange(-.324,.331,.041):
            beam('Nickel',(L+.073,v,.531),(L+.075,v,.916),.008,.017,BRIGHT)
        for zz in (.529,.949):box('Hub',L+.089,0,zz,.019,.744,.024,0,BRIGHT)
        dial('Steel',L+.091,0,.944,.06,.04,.013,BRIGHT)
        plate(L+.059,.402,False,registration)
    else:
        for s in [-1,1]:
            y=s*(w-.309);h=belt-.261 if not van else .744
            dial('Cab trim',L-.013,y,h,.259,.113,.082,n=12)
            dial('Headlight',L+.038,y,h,.216,.088,.038,n=14)
            dial('Front running' if lights else 'Mirror glass',L+.066,y+s*.028,h,.106,.061,.023,n=10)
            dial('Indicator',L+.037,y+s*.168,h+.019,.033,.047,.079)
            pipe('Front running' if lights else 'Nickel',[(L+.059,y-s*.164,h-.059),(L+.046,y+s*.128,h-.02),(L-.029,y+s*.23,h+.067)],.012,5,LAMP)
        box('Cab trim',L+.014,0,.628,.066,.842,.313,0,BRIGHT)
        for v in np.linspace(.531,.761,6):box('Gunmetal',L+.059,0,v,.026,.819,.014,0,BRIGHT)
        dial('Nickel',L+.073,0,.747,.075,.05,.036,BRIGHT)
        plate(L+.066,.475,False,registration)
    for s in (-1,1):
        y=(w-.226)*s
        for v,zz,r0 in [('Marker glass',.826,.198),('Running red' if lights else 'Reflector',.889,.106),('Indicator',.762,.029),('Headlight',.701,.029)]:
            dial(v,-L+(.01 if v=='Marker glass' else -.021),y,zz,.079 if van else .108,r0,.083 if v=='Marker glass' else .046)
            if v in ('Indicator','Headlight'):
                dial('Stainless',-L-.044,y,zz-.026,.084,.005,.006)
            if v=='Marker glass':
                for z1 in (.716,.893,.984):
                    dial('Cab trim',-L-.068,y,z1,.088,.006,.007)
        box('Reflector',-L-.039,y,.346,.037,.187,.039,0,LAMP)
    box('Cab trim',-L-.01,0,.855,.047,.389,.038,0,BRIGHT)
    dial('Hub',-L-.037,0,.94,.06,.033,.037,BRIGHT)
    plate(-L-.041,.681,True,registration)
    if cab:
        box('Black',.294,0,roof+.057,.245,.564,.123,0,LAMP)
        loftp('Cab trim',[(roof,.13,.489,.331,.067),(roof+.126,.167,.443,.277,.047),(roof+.162,.205,.39,.234,.077)],LAMP)
        g=post_at(.439,0,pi/2)
        g.b('Cab for hire' if for_hire else 'Amber',0,.014,roof+.087,.495,.026,.138,LAMP)
        g.txt('T A X I',0,roof+.085,.033,.149,'Black','Condensed',.404,.003,MARK)
        for s in (-1,1):
            g=post_at(.16,w*s,0 if s<0 else pi)
            disk(g,0,.024,.661,.12,'Blue enamel',.02,16,MARK)
            disk(g,0,.031,.661,.107,'Ivory',.011,16,MARK)
            g.txt('TAXI',0,.681,.038,.072,'Cab trim','Condensed',.182,.002,MARK)
            g.txt(registration[-2:],0,.613,.038,.053,'Black','Sans',.119,.002,MARK)
    if not van:tube('Iron',(-1.112,0,roof-.038),(-1.33,0,roof+.237),.012,6,.004,key=BRIGHT)
    def blend_body(x,y,z):
        # Die-pressed fenders soften the corners. Taper the boot around the glass and roll the hood down.
        edge=smoothstep((abs(y)/w-.354)/.623)
        end=smoothstep((abs(x)-L+.593)/.594)
        front=smoothstep((x-.782)/(L-.703))
        back=smoothstep((-x-.861)/(L-.842))
        belt0=smoothstep((z-.548)/.434)
        cabin=smoothstep((z-belt+.039)/(roof-belt-.128))
        nose=front*(.121 if cab else .213 if not van else .087)
        dz=-nose*belt0*(1.-cabin)-.070*edge*end*belt0-(.086 if cab else .065)*cabin*abs(y)**2
        dx=((.211 if cab else .174)*edge*end+.125*back*cabin)*(-1 if x>0 else 1)
        dy=y*(-.043*end-.082*back*cabin-.036*cabin**2)
        return x+dx,y+dy,z+dz
    for key,obj in world.active.items():
        if key==WHEEL:continue
        a=np.frombuffer(obj.verts,dtype=np.float32).reshape(-1,3)
        for j,(x,y,z) in enumerate(a.tolist()):a[j,:]=blend_body(x,y,z)
    for e in world.text[mark0:]:e[2]=blend_body(*e[2])
def vehicles():
    for args in [('Black hackney','Cab black','cab','SK16 EWR',True,True),('Turquoise cab','Cab petrol','cab','SF15 WFL',False,False),('Estate','Estate slate','estate','SJ20 CLO',True),('Van','Van white','van','SP19 OAT',False),('Hatchback','Hatch blue','city','SE22 LCH',False),('Maroon hatch','Hatch red','city','SL18 RIG',False)]:
        motorcar(*args)
    world.status()
def park(name,x,y,a,z0=0,scale=1.,surface=zroad):
    z=surface(x,y)+z0
    copygroup(LIB+name,(x,y,z),incline(x,y,a,1.415,.799,surface),(scale,)*3)
def place():
    group(T+'/01  Waverley · taxi stance')
    park('Black hackney',-3.966,65.97,pi*.5-.113)
    park('Turquoise cab',-4.047,59.813,pi*.5+.026)
    park('Estate',-4.092,54.011,pi*.5+.016)
    group(T+'/02  Market Street')
    park('Black hackney',-3.936,-5.417,-.155)
    for x,y,a in [(-3.936,-5.417,-.155),(-3.966,65.97,pi*.5-.113)]:
        f=post_at(x,y,a)
        for q in (-.594,.594):
            p=f.p(2.437,q)
            light('Dipped beam',xyz(p,zroad(*p)+.652),(1.,.79,.522),22,.199,'AREA',f.p(5.7,q,zroad(*p)-.131),.113)
            p=f.p(-2.421,q)
            light('Tail lamp',xyz(p,zroad(*p)+.829),(1.,.074,.027),4.,.135)
    for name,x,d in [('Maroon hatch',-38.237,2.863),('Estate',-46.72,2.932),('Van',-69.4,-2.841),('Hatchback',-78.591,-2.766),('Black hackney',-99.368,1.48),('Van',34.121,2.735),('Estate',64.163,2.834),('Hatchback',69.768,2.813),('Maroon hatch',96.727,2.706),('Black hackney',119.81,-2.748),('Turquoise cab',126.263,-2.88),('Black hackney',132.336,-2.868),('Estate',139.849,-2.81),('Van',177.383,-2.769)]:
        y=ymarket(x)+d
        a=turn((x-1.,ymarket(x-1.)),(x+1.,ymarket(x+1.)))+(pi if d<0 else 0)
        park(name,x,y,a)
    group(T+'/03  Delivery stops')
    for name,s,d in [('Hatchback',102.471,2.244),('Van',160.332,-2.225),('Maroon hatch',205.649,2.193)]:
        t=cock.frame(s,3.897,d)
        park(name,*t.p(t.L*.5),t.a+(pi if d>0 else 0),.016)
    group(T+'/04  Princes Street')
    from land import yp,zp
    for name,x,d in [('Black hackney',-13.52,-4.945),('Hatchback',-21.354,-4.957),('Estate',54.74,5.619),('Black hackney',93.044,-5.513),('Van',-85.83,5.637),('Turquoise cab',172.06,5.604),('Maroon hatch',196.17,5.414)]:
        park(name,x,yp(x)+d,.034 if d>0 else pi+.034,surface=lambda x,y:zp(x))
    world.status()
def build():
    vehicles();place();transport()
def double_decker():
    group(LIB+'Lothian double decker')
    # A contemporary long-wheelbase city bus. Two decks of seats behind continuous ribbon glazing.
    loftp(['Cab trim','Maroon','Maroon','Livery cream','Maroon','Livery cream','Livery cream','Maroon','Livery cream','Maroon'],[(.271,-5.531,5.533,1.192,.287),(.452,-5.65,5.682,1.24,.299),(.933,-5.651,5.678,1.24,.299),(1.172,-5.651,5.676,1.24,.299),(1.247,-5.64,5.653,1.238,.308),(1.338,-5.626,5.61,1.235,.306),(2.125,-5.603,5.528,1.223,.267),(2.792,-5.6,5.481,1.223,.272),(2.851,-5.588,5.468,1.223,.271),(4.146,-5.523,5.306,1.191,.314),(4.191,-5.46,5.17,1.139,.291)],BODY)
    # Shadow behind the full-height glazed doors; emergency windows, ventilation hoppers.
    for sign in (-1,1):
        f=post_at(0,sign*1.228,0 if sign==-1 else pi)
        for h,hh in [(1.291,.863),(2.891,1.141)]:
            f.b('Bus slate',0,.01,h+hh*.5,10.591,.024,hh+.06,BODY)
            for j in range(8):
                x=-4.62+j*1.326
                f.b('Bus glass',x,.031,h+hh*.5,1.254,.032,hh,SHADES)
                if j%3:
                    f.b('Gunmetal',x,.067,h+hh*.716,1.259,.027,.031,BRIGHT)
                    f.b('Gunmetal',x+.164,.07,h+hh*.864,.026,.027,hh*.278,BRIGHT)
                f.b('Bus slate',x+.621,.065,h+hh*.5,.044,.033,hh,BRIGHT)
                if j in (1,6):f.b('White rail',x-.488,.049,h+.184,.077,.027,.115,BRIGHT)
        f.b('Maroon',0,.027,2.518,10.495,.043,.586,BODY)
        f.txt('L O T H I A N',0,2.523,.059,.513,'Milk','Roman',5.18,.011,MARK)
        for a in [-4.11,4.019]:
            for u in (-.31,-.104,.104,.31):
                f.b('Milk',a+u,.056,2.527,.104,.023,.15+.681*abs(u),MARK)
        for t in np.arange(-4.784,5.082,1.587):
            f.b('Side amber',t,.061,.563,.114,.026,.05,LAMP)
        for x in (-3.062,2.863):
            disk(post_at(x,1.233*sign,0 if sign<0 else pi),0,.027,.492,.554,'Wheel arch',.037,24,WHEEL)
            wheel(x,1.172*sign,.484,'bus')
        if sign>0:
            for j in (-1.,1.):
                x=-4.364+j*.336
                f.b('Cab trim',x,.047,1.268,.658,.067,1.944,BODY)
                f.b('Bus glass',x,.093,1.306,.57,.038,1.742,SHADES)
                f.b('Ochre',x+j*.231,.126,1.381,.029,.028,1.251,BRIGHT)
        else:
            for j in range(7):f.b('Cab trim',-4.671,.071,.655+j*.059,1.15,.043,.031,BRIGHT)
    g=post_at(5.617,0,pi/2)
    for z,h,xb,xt in [(.962,1.281,5.757,5.591),(2.883,1.144,5.529,5.385)]:
        for j in (-1.,1.):
            p=[(xb,0,z),(xb-.105,1.065*j,z),(xt-.123,1.054*j,z+h),(xt,0,z+h)]
            face('Bus glass',p,key=SHADES)
            pipe('Rubber',p+[p[0]],.038,7,BRIGHT)
            tube('Gunmetal',p[1],p[2],.076,7,key=BRIGHT)
    g.b('Black',0,-.031,2.545,2.134,.174,.541,BRIGHT)
    g.txt('Princes Street',-.194,2.537,.068,.293,'Bus display','Condensed',1.319,.011,MARK)
    g.txt(' 22',.706,2.529,.068,.433,'Bus display','Condensed',.481,.011,MARK)
    g.txt('LOTHIAN',0,.714,.083,.168,'Milk','Roman',.893,.006,MARK)
    for d in (-.916,.916):
        dial('Cab trim',5.651,d,.67,.19,.129,.132)
        dial('Front running',5.728,d,.68,.152,.072,.034)
        dial('Running red',-5.691,d,.741,.074,.253,.074)
    plate(5.68,.439,False,'SJ19 NBR')
    plate(-5.707,.721,True,'SJ19 NBR')
    box('Bus glass',-5.601,0,3.539,.125,2.017,.942,0,SHADES)
    for j in range(8):box('Cab trim',-5.671,0,1.044+j*.082,.042,1.678,.046,0,BRIGHT)
    for a in [-3.767,1.92]:box('Grey',a,0,4.237,1.01,.948,.091,0,BODY)
def rail_van(cab=False):
    group(LIB+('Motor coach' if cab else 'Trailer'))
    # Blue and white commuter consist terminating beside the gardens.
    loftp(['Gunmetal','Blue enamel','Blue enamel','Cab trim','Blue enamel','White rail','Grey'],[(.715,-9.493,9.364,1.167,.224),(.934,-9.581,9.524,1.373,.17),(1.285,-9.599,9.552,1.409,.159),(1.736,-9.599,9.55,1.418,.159),(2.688,-9.599,9.512,1.418,.156),(3.42,-9.599,9.504,1.375,.166),(3.631,-9.568,9.273,1.169,.154),(3.812,-9.524,9.223,.722,.153)],BODY,4)
    for sign in (-1,1):
        f=post_at(0,sign*1.413,0 if sign<0 else pi)
        for x in (-8.112,-6.404,-3.047,-1.52,0.,1.52,3.047,6.404,8.112):
            f.b('Train glass',x,.034,2.21,1.362,.046,.873,SHADES)
        for x in (-4.781,4.781):
            f.b('Grey',x,0,1.989,1.57,.136,2.044,BODY)
            for d in (-1.,1.):
                f.b('New blue',x+d*.364,.068,1.973,.692,.064,1.888,BODY)
                f.b('Cab glass',x+d*.364,.109,2.241,.545,.047,.889,SHADES)
        for x in (-7.146,7.146):
            f.b('Wheel arch',x,-.211,.586,2.746,.237,.814,WHEEL)
            for a in (-.901,.901):
                disk(f,x+a,-.303,.46,.46,'Wheel liner',.186,12,WHEEL)
        f.txt('ScotRail',0,1.44,.037,.358,'White','Sans',2.117,.008,MARK)
        f.b('White',0,.015,3.079,19.063,.042,.131,BRIGHT)
        f.b('Amber',0,.003,3.249,19.062,.041,.052,BRIGHT)
    for x in [-6.431,-2.317,1.873,5.612]:
        box('Gunmetal',x,0,3.832,3.016,1.494,.158,0,BRIGHT)
        for y in [-.369,.369]:
            spindle('Charcoal',x,y,[(3.893,.31),(3.956,.33)],9,key=BRIGHT)
    box('Rubber',-9.691,0,2.229,.284,1.66,2.427,0,BODY)
    if cab:
        box('Ochre',9.51,0,1.912,.324,2.47,2.294,0,BODY)
        for s in (-1.,1.):
            dial('Front running',9.682,.89*s,1.23,.132,.117,.097)
            box('Cab glass',9.68,.646*s,2.591,.064,1.069,.796,0,SHADES)
            box('Charcoal',9.33,s*1.394,2.401,1.12,.113,1.096,0,SHADES)
def transport():
    from land import yp,zp
    import crossing
    double_decker();rail_van(True);rail_van(False)
    group(T+'/05  On North Bridge and Princes Street')
    for y,x,n in [(44.,5.154,'Lothian double decker'),(122.914,-5.216,'Lothian double decker'),(-72.273,-4.553,'Estate'),(27.297,-5.212,'Van'),(-42.67,1.936,'Black hackney'),(82.55,-1.924,'Turquoise cab')]:
        park(n,crossing.axis(y)+x,y,-pi*.5-.006 if x>0 else pi*.5+.006,surface=lambda x,y:crossing.upper(y))
    for x,d in [(-55.61,-5.342),(34.551,5.283),(124.778,-5.283)]:
        park('Lothian double decker',x,yp(x)+d,.034 if d>0 else pi+.034,surface=lambda x,y:zp(x))
    group(T+'/06  Edinburgh Waverley · commuter service')
    for i,a,n in [(135177406,143.55,4),(38873127,4.17,4),(1092296340,53.05,4)]:
        p=Alignment(row(i))
        a=min(a,p.L-n*19.593-.107)
        for j in range(n):
            loc=a+9.757+j*19.592
            g=p.frame(loc,16.051)
            copygroup(LIB+('Motor coach' if j in (0,n-1) else 'Trailer'),xyz(g.p(g.L*.5),-10.214),g.a+(pi if j==0 else 0))
    world.status()
