"""The former Highland Tolbooth St John's, now the Hub.

The tower faces the approach from the Lawnmarket. Castlehill climbs past
the north aisle, while Johnston Terrace drops round the much lower side.
"""
from bowmasonry import *
from math import asin
import accretion

A='25  Castlehill/01  The Hub'
X,Y=-265.582,-161.286
AZ=.0916
S=4.665
Z=33.816
def towerface(j=1):
    a=AZ+pi*j*.5
    return frame_at(X+S*sin(a),Y-S*cos(a),a,2*S)
def inked(f,a,b,ops,m='Smoked ashlar'):
    project=accretion.attach(f,a,b,ops,2)
    accretion.add_plane(f,m,0,f.L,a,b,WALL,project)
def flutes(f,u,a,b,d,w,m='Belfry stone'):
    for dx,r in [(-.5,.042),(-.29,.075),(0,.068),(.29,.075),(.5,.042)]:
        f.cyl(m,u+dx*w,d,a,b,r,7,ORN)
    for z,h,q in [(a+.12,.161,.19),(b-.099,.148,.211),(b-.234,.085,.174)]:
        f.b('Soot',u,d,z,w+.162,q,h,ORN)
def hood(f,x,b,s,r,d,width=.119,m='Belfry stone',h=1.56):
    for sign in (-1.,1.):
        v=x+sign*r
        if s>b:f.b(m,v,d,(b+s)*.5,width,width*1.61,s-b+width*.13,TRIM)
        pts=[f.p(x+sign*r*(1-t**1.831),d,s+t*r*h)for t in np.linspace(0.,1.,15)]
        for a,q in pairs(pts):beam(m,a,q,width*1.34,width,TRIM)
def peak(f,x,z,r,h,d,rosette=True):
    p=[(x-r,z),(x,z+h),(x+r,z)]
    f.panel('Smoked ashlar',p,d-.289,d,TRIM)
    for j in [-1,1]:
        u=x+j*r
        for y,l,m in [(.0,.127,'Belfry stone'),(.131,.055,'Band'),(.186,.074,'Soot')]:
            f.line(m,u,z+y,x,z+h+y,d+.016,.229,l,TRIM)
        n=round(h/.436)
        for i in range(n):
            a=(i+.25)/n
            t=f.p(u-j*r*a,d+.064,z+h*a+.163)
            ball('Soot',add(t,(0.,0.,.096)),.091,5,ORN)
    if rosette:scallop(f,x,z+h*.381,r*.34,d+.083,4,'Belfry stone')
    finial(f.p(x,d,z+h+.071),.726,'Belfry stone')
def hinges(f,u,z,d,sign):
    q=f.offset(0.,f.L,d)
    q.b('Brass',u+.421*sign,0,z,1.016,.047,.049,IRON)
    q.b('Gold',u,.028,z,.078,.038,.132,IRON)
    for k,r in enumerate([.187,.171,.123]):
        offset=.13+k*.278
        for up in [-1.,1.]:
            x=u+sign*offset
            pts=[]
            for t in np.linspace(.0,pi*2.42,26):
                a=r*(1-t/(pi*2.619))**.86
                pts.append(q.p(x+sign*a*sin(t),.011,z+up*(r-a*cos(t))))
            pipe('Brass',pts,.017,5,IRON)
            ball('Gilt',pts[-1],.026,7,ORN)
    for up in [-1.,1.]:
        q.line('Brass',u+.898*sign,z,u+1.048*sign,z+up*.107,.011,.036,.03,IRON)
        ball('Gilt',q.p(u+sign*1.089,.014,z+up*.111),.041,6,ORN)
def portal(f):
    group(A+'/02  Receding archivolts')
    x=f.L*.5
    # A deep red double leaf with independent bent and branched gilded fittings.
    for j in (-1,1):
        u=x+j*.637
        f.b('Vermilion',u,.136,Z+2.136,1.258,.154,4.271,SHOP)
        for k in range(9):
            f.b('Hub red' if k in (0,8) else 'Vermilion',u+(k-4)*.139,.198,Z+2.093,.135,.053,4.146,SHOP)
        for z in [Z+.697,Z+3.619]:
            hinges(f,x+j*1.177,z,.237,-j)
        for z in [Z+1.253,Z+3.019]:
            ball('Brass',f.p(x+j*.108,.248,z),.048,8,IRON)
        f.b('Soot',x+1.338*j,.239,Z+2.106,.153,.411,4.271,TRIM)
        f.b('Belfry stone',x+2.443*j,.594,Z+2.122,.49,1.563,4.299,TRIM)
    s=Z+4.281
    f.b('Band',x,.19,s,2.716,.502,.209,TRIM)
    # Blind tracery in the tympanum. The triangular gable projects over the window.
    f.panel('Belfry stone',[(x-1.447,s),(x,s+2.312),(x+1.447,s)],.06,.237,ORN)
    for u,z,r in [(x,s+.681,.456),(x-.621,s+.341,.251),(x+.621,s+.341,.251),
                  (x,s+1.353,.218)]:
        scallop(f,u,z,r,.283,6,'Soot')
    for i in range(7):
        d=.309+i*.173
        r=1.336+i*.164
        m=['Belfry stone','Band','Soot','Belfry stone','Basalt','Soot','Smoked ashlar'][i]
        hood(f,x,Z,s,r,d,.18,m,1.406)
        hood(f,x,Z+.116,s,r+.092,d+.074,.062,'Soot',1.409)
        for j in [-1,1]:
            f.b('Belfry stone',x+j*r,d,s-.119,.191,.293,.116,ORN)
            f.b('Soot',x+j*r,d,Z+.242,.202,.248,.484,ORN)
    # Spandrels terminate in a central quatrefoil against the long glazing.
    for sign in [-1,1]:
        def p(t):return x+sign*2.524*(1.-t**1.831),s+3.579*t
        for i in range(16):
            u,h=p(i/16);v,k=p((i+1)/16)
            a=f.p(u,1.36,h);b=f.p(v,1.36,k)
            c=f.p(v,1.36,s+5.588*(1.-abs(v-x)/2.746))
            e=f.p(u,1.36,s+5.588*(1.-abs(u-x)/2.746))
            face('Belfry stone',[a,b,c,e],key=TRIM)
        for z,w in [(0.,.241),(.236,.119),(.328,.094)]:
            f.line('Soot',x+sign*2.821,s-.059+z,x,s+5.581+z,1.329,.306,w,TRIM)
        for i in range(12):
            t=(i+.5)/12.
            u=x+sign*2.82*(1.-t)
            z=s+5.581*t+.43
            f.line('Soot',u,z-.19,u+sign*.136,z+.108,1.331,.139,.13,ORN)
            ball('Soot',f.p(u+sign*.093,1.325,z+.147),.138,6,ORN)
    scallop(f,x,s+4.236,.647,1.433,4,'Band')
    finial(f.p(x,1.22,s+5.688),1.381,'Belfry stone')
    for u in [x-2.324,x+2.324]:
        light('Warm step light',f.p(u,1.767,Z+.078),(1.,.59,.228),22.,.113)
        f.b('Warm',u,1.797,Z+.024,.112,.15,.041,IRON)
    tube('Ink blue',f.p(x-2.911,1.071,Z+1.919),f.p(x-2.911,1.707,Z+1.919),.184,24,key=ORN)
    f.txt('THE HUB',x-2.911,Z+1.919,1.712,.058,'Parchment','Sans',.293)
    group(A+'/03  The black and gold clock')
    z=55.188
    for d,r,m in [(.158,1.874,'Belfry stone'),(.248,1.747,'Band'),(.308,1.682,'Gilt'),(.35,1.61,'Sash black')]:
        tube(m,f.p(x,-.012,z),f.p(x,d,z),r,48,key=ORN)
    for j in range(60):
        a=j*pi/30.
        q=1.439 if j%5==0 else 1.492
        f.line('Gilt',x+q*sin(a),z+q*cos(a),x+1.568*sin(a),z+1.568*cos(a),.374,.027,.022,ORN)
    numbers=['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']
    for j,n in enumerate(numbers):
        a=pi*j/6;u=x+1.237*sin(a);v=z+1.237*cos(a)
        f.txt(n,u,v,.383,.403,'Gilt','Roman',.559)
    for a,l in [(4.188*pi/6.,.846),(11*pi/30.,1.274)]:
        f.line('Gilt',x-.273*sin(a),z-.273*cos(a),x+l*sin(a),z+l*cos(a),.442,.083,.093,ORN)
        ball('Gilt',f.p(x+.767*l*sin(a),.453,z+.767*l*cos(a)),.093,8,ORN)
    tube('Brass',f.p(x,.39,z),f.p(x,.57,z),.177,14,key=ORN)
    peak(f,x,z+1.614,2.62,2.326,.42)
    hood(f,x,53.337,z+.146,1.94,.504,.138,'Belfry stone',1.294)
    for side in [-1.,1.]:
        u=x+side*2.58
        tracery(f,u,53.494,1.,3.81,'Belfry stone','Soot',2,.117)
        pinnacle(*f.p(u,.288),57.441,1.83,.239,'Belfry stone',False)
def belfry(f,j):
    x=f.L*.5
    for z,h in [(59.518,4.418),(64.463,7.619)]:
        if j!=3:
            for sign in [-1,1]:
                u=x+sign*.517
                t=z+h-.721
                f.pane('Vent red' if j==1 else 'Vent gold',u-.484,u+.484,z,t,.123,ORN)
                for q in np.arange(z+.074,t,.203):
                    f.mould('Soot',u-.476,u+.476,q,[(.119,.063),(.246,.001),(.248,-.095),(.123,-.063)],IRON)
                hood(f,u,z,t,.489,.334,.097,'Belfry stone')
        hood(f,x,z,z+h-1.26,1.224,.426,.169,'Soot',1.414)
        f.b('Band',x,.188,z,2.661,.46,.119,TRIM)
        if z<61:
            for side in [-1.,1.]:
                tracery(f,x+side*2.171,z-.281,1.011,4.519,'Belfry stone','Smoked ashlar',2,.129)
    peak(f,x,70.736,1.713,2.916,.637)
    for side in [-1.,1.]:
        u=x+side*1.613
        flutes(f,u,58.419,70.729,.397,.331)
        pinnacle(*f.p(u,.282),70.701,3.4,.334,'Soot',False)
def ribs(f,u,foot,top,width,depth,spire=True):
    a,b=foot,top
    for j,(low,high,m,d) in enumerate([(a-2.79,a+4.387,'Smoked ashlar',1.),
        (a+4.387,lerp(a,b,.634),'Smoked ashlar',.879),(lerp(a,b,.634),b,'Smoked ashlar',.694)]):
        w=width*(1.-j*.088);dd=depth*d
        f.b(m,u,dd/2-.242,(low+high)/2,w,dd+.584,high-low+.029,TRIM)
        f.mould('Belfry stone',u-w*.58,u+w*.58,high,[(-.24,-.227),(dd+.103,-.227),(dd+.151,-.106),
              (dd+.173,-.009),(dd+.061,.085),(dd-.23,.588),(-.24,.588)],TRIM)
        f.b('Soot',u,dd-.026,high+.042,w+.186,.311,.166,TRIM)
        if j==2:flutes(f,u,low+.369,high-.041,dd+.098,w*.747)
        for s in [-1.,1.]:
            f.b('Belfry stone',u+s*.392*w,dd+.062,(low+high)*.5,.104,.097,high-low-.043,TRIM)
        for s in np.arange(low+.472,high-.306,.429):
            if s<foot or rng.random()>.343:continue
            m=rng.choice(['Weather','Belfry stone','Soot','Base','Plinth'])
            f.b(m,u+.097*w,.066+dd,s,w*.772,.042,.413,TRIM)
    if spire:
        pinnacle(*f.p(u,.22),b+.06,6.244,width*.363,'Soot')
def tower():
    group(A+'/01  The east tower')
    a=AZ
    box('Belfry stone',X,Y,50.562,S*2-.04,S*2-.04,35.719,a,WALL)
    for j in range(4):
        f=towerface(j);x=f.L*.5
        inked(f,31.36,68.644,[(x,39.23,4.546,13.61),(x,58.176,2.25,7.973)])
        for z,w in [(53.083,.567),(58.873,.494),(64.067,.241),(68.579,.569)]:
            ledge(f,z,'Belfry stone',w,.287)
        for u in (.586,f.L-.586):
            ribs(f,u,Z,65.43,1.625,1.534)
            tracery(f,u,54.511,.636,10.771,'Soot','Belfry stone',1,1.176)
            peak(f,u,65.228,.845,2.061,1.127,False)
        if j==1:
            gothic(f,x,39.382,4.583,12.716,.059,6)
            hood(f,x,39.227,48.594,2.751,.38,.13,'Belfry stone',1.556)
            hood(f,x,39.227,48.594,2.872,.329,.087,'Soot',1.552)
        elif j!=3:
            gothic(f,x,39.374,3.557,12.763,.036,4)
            tracery(f,x,54.4,2.67,4.225,'Soot','Belfry stone',3,.061)
        belfry(f,j)
        # The four corners have long vertical colonnettes and a clustered peak.
        u=f.p(.172,-.177)
        spindle('Smoked ashlar',*u,[(31.,1.01),(50.,1.035),(51.,.895),(67.,.848),(68.,.783)],8,key=TRIM,offset=a+pi/8)
        pinnacle(*u,67.32,10.498,1.048,'Belfry stone')
        for dx,dy in circle(4,AZ):pinnacle(u[0]+dx*.758,u[1]+dy*.758,66.381,5.286,.294,'Belfry stone',False)
    spindle('Smoked ashlar',X,Y,[(67.231,5.382),(68.713,5.061),(71.438,4.461),(100.713,.493),(103.081,.124)],8,key=ROOF,offset=AZ+pi/8)
    for dx,dy in circle(8,AZ+pi/8):
        beam('Soot',(X+4.836*dx,Y+4.836*dy,69.26),(X+.078*dx,Y+.078*dy,103.16),.143,.136,ORN)
    spindle('Gunmetal',X,Y,[(102.711,.114),(103.517,.176),(103.938,.18),(104.019,.057),(105.217,.043)],9,key=ORN)
    beam('Brass',(X-1.248,Y,104.637),(X+1.528,Y,104.637),.049,.07,ORN)
    finial((X,Y,104.961),.578,'Brass')
    portal(towerface())

def aisle(f,first,last,north):
    group(A+('/04  Castlehill elevation' if north else '/05  Johnston Terrace elevation'))
    w=f.L/5
    z=49.93
    openings=[((k+.5)*w,37.614,3.293,10.711)for k in range(5)]
    inked(f,30.22,z,openings)
    for h,t,d in [(35.436,.533,.276),(36.21,.22,.31),(49.03,.412,.344),(49.417,.142,.521),(50.207,.308,.511)]:
        ledge(f,h,'Soot',d,t,-.212,f.L+.21,1)
    for i in range(6):
        u=w*i
        ribs(f,u,33.62,49.73,1.504,1.103,False)
        if i in (0,5):
            a,b=f.p(u,.39)
            spindle('Smoked ashlar',a,b,[(33.1,1.272),(36.31,1.291),(37.041,1.39),(38.14,1.17),
                (44.286,1.19),(44.474,1.317),(45.121,1.161),(52.183,1.156),
                (52.498,1.019),(53.228,1.019),(53.762,.989)],8,key=TRIM,offset=pi/8+AZ)
            for z0 in (44.394,50.335,53.253):
                spindle('Soot',a,b,[(z0-.27,1.187),(z0-.11,1.324),(z0+.056,1.306),(z0+.212,1.092)],8,key=TRIM,offset=pi/8+AZ)
            for j in range(5):
                ang=j*pi/4+f.a-.5*pi
                t=frame_at(a+sin(ang)*1.079,b-cos(ang)*1.079,ang,.871)
                lancet(t,.435,45.171,.518,4.22,.038,'Belfry stone','Soot',False)
            pinnacle(a,b,52.756,8.016,.949,'Soot')
        else:
            pinnacle(*f.p(u,.427),49.872,5.486,.47,'Soot')
        if i==5:break
        center=u+w*.5
        gothic(f,center,37.164,3.461,11.06,.013,4,False,True)
        hood(f,center,36.936,45.527,2.16,.31,.131,'Belfry stone',1.475)
        for j in range(7):
            x=u+w*(j+.5)/7.
            f.pane('Belfry stone',x-.323,x+.323,49.534,50.092,.061,ORN)
            for y in [-1,1]:
                f.line('Soot',x+y*.313,49.673,x,50.091,.144,.182,.117,TRIM)
        for j in [-1,1]:
            f.mould('Damp',center+j*1.663-.481,center+j*1.663+.421,37.294,[
                (-.14,-.26),(.48,-.26),(.483,-.161),(.166,.441),(-.14,.497)],TRIM)
    for i in [1,4]:
        pipework(f,w*i+.831,34.72,49.301,.183,.078,'Pipe')
    railing(f.offset(.8,f.L-.8,1.517),[35.755,37.928] if north else [33.427,33.653],1.145,.0,'Iron dark',.138,2)

def nave():
    a,b=(-268.739,-152.517),(-301.499,-155.514)
    f=Frame(a,b)
    width=19.173
    south=Frame(f.p(f.L,-width),f.p(0,-width))
    aisle(f,True,False,True)
    aisle(south,False,True,False)
    # The cross gable rises over the six lancets of the east wall.
    group(A+'/06  Roof and transept')
    t=Frame(f.p(.0,-width),f.p(0.))
    t.pane('Smoked ashlar',0.,t.L,28.812,50.172,.0,WALL)
    for x in [1.594,3.728,t.L-3.82,t.L-1.591]:
        tracery(t,x,37.32,1.197,10.321,'Belfry stone','Pane chapel',2)
    for z in [35.729,36.78,48.71,49.915]:
        ledge(t,z,'Soot',.397,.34)
    pitch(f,50.138,width,7.676,'Blue slate','Smoked ashlar',False,eave=.193)
    for u in np.arange(.153,f.L-.1,.903):
        p0,p1,p2=f.p(u,.0,50.184),f.p(u,-width*.5,57.857),f.p(u,-width,50.184)
        for a,b in ((p0,p1),(p1,p2)):beam('Leaded',a,b,.071,.088,ROOF)
    # Shorter return and the differently sized service bays towards the rear of the site.
    end=f.offset(f.L-.17,f.L+9.672)
    end.b('Smoked ashlar',end.L*.5,-9.41,40.118,end.L,18.842,18.533,WALL)
    pitch(end,49.293,18.812,5.936,'Blue slate','Smoked ashlar',True)
    for i in range(2):tracery(end,2.7+4.522*i,39.03,2.427,8.943,'Belfry stone','Pane chapel',4)
    ledge(end,49.326,'Soot',.512,.527)
    tracery(end,4.77,37.746,2.507,4.047,'Soot','Hub red',2,.07,True)
    group(A+'/07  Johnston Terrace return')
    g=Frame((-310.166,-181.464),(-296.022,-180.176))
    g.b('Smoked ashlar',g.L*.5,-4.677,40.918,g.L,9.451,20.141,WALL)
    pitch(g,50.931,9.382,4.518,'Roof','Smoked ashlar',True)
    for q in [g,Frame(g.p(g.L),g.p(g.L,-8.819)),Frame(g.p(.0,-9.341),g.p(.0))]:
        for k in range(3):
            a=q.L*(k+.5)/3
            for b in [33.336,38.571,44.114]:
                tracery(q,a,b,1.473,3.71,'Soot','Pane chapel',2,.039)
        for z in [35.908,42.746,49.018,50.97]:ledge(q,z,'Soot',.267,.311)
    for x in (1.,g.L-1.02):
        ribs(g,x,31.566,50.63,1.448,1.211)
    # Springing stone court in the fork of the two streets, contained by spearhead railings.
    group(A+'/08  Festival café and forecourt')
    f=towerface()
    x=f.L*.5
    poly=[(-268.656,-151.132),(-261.445,-150.598),(-257.062,-151.067),(-254.481,-153.104),
          (-252.818,-156.133),(-252.241,-159.647),(-252.448,-162.319),(-252.931,-164.712),
          (-254.094,-167.367),(-256.492,-169.196),(-264.502,-171.696),(-267.993,-174.519),
          (-285.991,-176.913),(-296.974,-178.061),(-298.181,-161.281)]
    paving(Polygon(poly),'Flagstone',lambda a,b:Z,.613,k='Forecourt',side=True)
    for i,(a,b)in enumerate(pairs(poly)):
        g=Frame(a,b)
        g.b('Weather',g.L*.5,-.033,32.275,g.L+.058,.313,3.013,WALL)
        if i!=5:
            ledge(g,Z+.087,'Smoked ashlar',.238,.269)
            railing(g,Z+.183,1.111,.023,'Iron dark',.137,2)
    for u in [x-2.659,x+2.663]:
        a,b=f.p(u,6.307)
        spindle('Stainless',a,b,[(Z,.111),(Z+.26,.121),(Z+.266,.071),(Z+6.5,.063)],9,key=IRON)
        tube('Cast',f.p(u,5.868,Z+6.464),f.p(u,6.669,Z+6.464),.084,7,key=IRON)
        f.b('Mantle light',u,6.574,Z+6.344,.379,.614,.133,IRON)
        light('Exterior',f.p(u,6.414,Z+6.113),(1.,.636,.31),58.,.231)
        f.b('Ochre',u+(.372 if u>x else -.372),6.313,Z+3.823,.662,.046,2.791,SHOP)
        f.txt('THE HUB',u+(.372 if u>x else -.372),Z+3.82,6.351,.472,'Black','Condensed',2.33,k='Vertical')
    for d in (3.47,5.669):
        for side in [-1,1]:
            x0=x+side*3.648
            for name,dx,rot in [('Bistro',0,0),('Terrace chair',.731,pi/2),('Bistro chair',-.721,-pi/2)]:
                copygroup(LIB+name,f.p(x0+dx,d,Z),rot+f.a, (.958,.958,.96))
    a_board(f,x-1.797,Z,6.724,'THE HUB','CAFE','Charcoal')
    # A pair of spear-headed standards each side of the front gate.
    for j in [5,6]:
        a,b=poly[j]
        for r,h,t in [(.096,.0,1.64),(.157,.094,.18),(.146,1.273,1.389),(.158,1.521,1.674)]:
            spindle('Iron dark',a,b,[(Z+h,r),(Z+t,r)],11,key=IRON)
        ball('Iron dark',(a,b,Z+1.76),.128,10,IRON)
        finial((a,b,Z+1.843),.249,'Iron dark')
    # Each leaf has a second, upright branch at the bottom.
    for i in [-1,1]:
        q=x+i*.262
        f.b('Brass',q,.24,Z+1.151,.033,.029,.844,IRON)
        for t in [1.014,1.266,1.433]:
            for side in [-1.,1.]:
                f.line('Brass',q,Z+t,q+side*.127,Z+t+.122,.238,.029,.022,IRON)
                ball('Gilt',f.p(q+side*.127,.248,Z+t+.122),.028,6,ORN)
        ball('Brass',f.p(q,.264,Z+1.619),.047,7,ORN)
    # Small recessed lamps graze the four soot-blackened pillars.
    for u in [x-3.111,x-1.81,x+1.81,x+3.111]:
        light('Forecourt wash',f.p(u,2.921,Z+.123),(1.,.628,.382),29.,.243)
def build():
    rng.seed(1845)
    tower()
    nave()
    world.status()
