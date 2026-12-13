"""The raised walk, St Columba's, Upper Bow and the two levels of the Quaker arcade."""
from bowmasonry import *
from bowground import fence
from furnishings import basket
from promenade import incline
T='20  Above Victoria Terrace'
sites={285089628,42969076,285089632,42969075,42969074,232922753,-3802227,286632968,42967877,42967878,
       42969078,288781228,42967876,288781238}
def edge(i,j=None):return Frame(rear[i],rear[i+1 if j is None else j])
def smallterrace():
    # Last tall tenements, irregular fenestration and conspicuous branching drain stacks.
    group(T+'/01  Terrace tenements')
    for i,j,front,z,t,pk,bays,levels,m in [
       (285089628,0,[3],25.264,45.989,46.418,7,5,'Whinstone'),
       (42969076,1,[1,2,3,4,5,6],27.265,49.062,49.623,5,6,'Stuart')]:
        group(T+'/01  Terrace tenements/'+str(i)+'  The high backlands')
        frames=backing(i,front,25.981,t,pk,m,True,[0],[2,7])
        if j:f0=[edge(1),edge(2,3),edge(3),edge(4,5)]
        else:f0=[edge(0)]
        for k,f in enumerate(f0):
            n=bays if k==0 else max(1,round(f.L/2.427))
            holes=[]
            b=terracez(*f.p(f.L*.5))
            for l in range(levels):
                z0=t-.812-(levels-l)*3.359+1.028
                for q in range(n):
                    x=(q+.5)*f.L/n
                    if l==0 and z0<b+.57:continue
                    w=min(1.106,f.L*.529/n)
                    if k==0 and q in (1,3) and l==2:w*=.637
                    holes.append((x,z0,w,1.534 if l==levels-1 else 2.022))
            pierce(f,holes,b-8.51,t,m,2,'Sash B','Band',2,0,.13)
            if k==0:
                for x in [.184,f.L*.455,f.L-.203]:branch(f,x,b,t,m='Iron dark')
            ledge(f,b+.596,'Base',.142,.143)
            cornice(f,t-.121,.271,.181,'Coping',False)
        for e in frames:
            if e.L>8.1:
                chimney(*e.p(e.L*.258,-.521),pk+1.21,e.a,2.306,.783,2.467,5,m)
    group(T+'/01  Terrace tenements/285089632  The Castle Arms and Maxies')
    backing(285089632,[2,3,4],27.679,44.324,45.707,'Stuart',True,[1,5],[0])
    f=edge(5,6)
    pierce(f,[(1.679,v,1.078,1.96)for v in (32.414,35.819,39.224,42.187)],
           31.248,44.355,'Whinstone',2,'Sash','Band',2,1,.235)
    shopfront(f,27.703,31.38,'THE CASTLE ARMS','Charcoal','Gilt','bar',0)
    pipework(f,.186,27.487,44.356)
    board(f,2.849,30.342,'CASTLE|ARMS','Forest','Gilt',1.194,.871)
    f=edge(6,7);L=f.L
    holes=[]
    for i,z in enumerate([32.394,35.729,39.108,42.467]):
        for j in range(5):
            x=[1.082,4.191,7.7,10.574,13.193][j]
            holes.append((x,z,1.176 if j!=1 or i!=1 else .746,1.266 if i==3 else 1.987))
    pierce(f,holes,30.79,44.338,'Stuart',2,'Sash B','Band',2,0,.087)
    for i in [0,1]:
        g=f.offset(i*L*.5,(i+1)*L*.5)
        shopfront(g,27.694,31.134,'M A X I E S' if not i else 'D A I K A   K A N A M',
                  'Bow ink' if not i else 'Charcoal','Gilt','cafe',1 if not i else -1,True,False,False)
    for t in [27.72,31.174,38.442,44.248]:
        ledge(f,t,'Band',.109,.127)
    for x in [.175,5.946,8.932,14.038]:branch(f,x,27.633,44.331)
    for a,b in [(4.937,30.974),(11.516,31.024)]:
        for v in (-1.5,0,1.5):spot(f,a+v,b+.283)
    group(T+'/01  Terrace tenements/42969075  The gable over Oink')
    backing(42969075,[0],27.717,43.798,46.299,'Whinstone',False,[1,3],[2])
    f=edge(7,8);L=f.L
    z=27.651
    for g,txt in [(f.offset(0,4.137),'Victoria Regalia'),(f.offset(4.137,L),'THE LITTLE INN')]:
        shopfront(g,z,30.918,txt,'Charcoal','Gilt','gallery' if txt[0]=='V' else 'bar',0,True,False,False,1)
    holes=[(x,y,1.176,2.019)for x in [1.518,4.698,8.147]for y in [31.951,35.522,39.001]]
    pierce(f,holes,30.808,43.477,'Sand',2,'Sash B','Sill',2,0,.159)
    for y in [31.138,34.882,38.387]:
        g=f.offset(.176,L-.189)
        g.b('Rosy',g.L*.5,.018,y,g.L,.064,.521,WALL)
        g.txt('V I C T O R I A     R E G A L I A',g.L*.5,y,.061,.331,'Repair','Roman',g.L-.616,.001)
    slate_ends(f,43.281,13.168,3.22,'Stuart')
    for x in [2.631,4.792,6.964]:
        g=f.offset(0,L,.189)
        window(g,x,42.675,.826,1.379,'Sash B','Sill',1,0,1,False)
    branch(f,.164,z,43.434,False)
    branch(f,L-.129,z,43.517,True,False)

def columba_pier(f,x,b,e,pin=False,wide=1.):
    for l,r,w,d,m in [(b-.381,b+1.612,1.18,.761,'Whinstone'),(b+1.64,b+6.52,.903,.581,'Stuart'),
                      (b+6.502,e,.721,.482,'Royal')]:
        f.b(m,x,.5*d-.046,.5*(l+r),wide*w,d+.16,r-l+.074,TRIM)
        for sign in [-1,1]:
            f.b('Band',x+sign*(w*wide*.5-.036),d-.016,.5*(l+r),.078,.135,r-l+.072,TRIM)
        f.b('Band',x,.5*d-.016,r-.058,w*wide+.127,d+.134,.139,TRIM)
        f.b('Sill',x,.5*d-.016,r+.034,w*wide+.097,d+.109,.072,TRIM)
        beam('Coping',f.p(x,d+.047,r+.094),f.p(x,d-.278,r+.39),wide*w+.087,.132,TRIM)
    gable(f,x,e+.038,.93*wide,.692,'Band',.89,'peak',.614,'Coping',False,False)
    if pin:
        x1,y1=f.p(x,.103)
        pinnacle(x1,y1,e+.116,3.837,.381,'Whinstone',True)

def columba():
    group(T+'/02  St Columba’s Free Church/01  Victoria Terrace elevation')
    frames=backing(42969074,[0,1,3,6,12],27.582,41.68,48.969,'Stuart',False,[2,4,5,7,8,9,10,11])
    # Three bays in the nave and a slightly lower return at each end.
    f=edge(8);L=f.L;z=27.58
    wall=f.offset(.0,L,-.146)
    pierce(wall,[],24.521,41.781,'Royal',2)
    for t,m,d,b in [(z+.638,'Whinstone',.426,1.927),(34.375,'Band',.241,.181),(41.519,'Coping',.251,.337)]:
        ledge(f,t,m,d,b,0,L,0 if b>1 else 2)
    for h,d,w in [(27.701,.491,.372),(28.994,.474,.154),(29.156,.431,.107)]:
        ledge(f,h,'Coping',d,w,0.,L,1)
    for x in [0.218,4.632,9.711,14.821,19.931,L-.288]:
        columba_pier(f,x,z,41.783,x in (4.632,19.931),.93)
    for j,c in enumerate([7.181,12.26,17.375]):
        # Twin pedimented sashes and a circular traceried light sit below each lancet.
        for h in [-.672,.672]:
            x=c+h
            g=f.offset(x-.654,x+.654,.052)
            window(g,.654,29.352,.924,2.481,'Sash dark','Band',2,2,1,False,'Pane chapel')
            pediment(g,.654,31.959,1.236,1.039,'Sill',.204)
            scallop(g,.654,32.311,.181,.197,4,'Band',True)
        for a in [-1.,1.]:f.line('Coping',c+a*1.989,34.349,c,36.813,.154,.277,.181,TRIM)
        for a in [-1.,1.]:f.line('Band',c+a*1.94,34.194,c,36.561,.11,.231,.111,TRIM)
        finial(f.p(c,.187,36.651),.674,'Band')
        scallop(f,c,34.424,.674,.161,5,'Sill')
        tracery(f,c,37.328,1.629,3.647,'Band','Pane chapel',4,.037)
    for u in [.084,21.009]:
        pipework(f,u,27.391,41.738,d=.188,r=.055)
    for d in [0,1]:
        x=2.466 if d==0 else 22.336
        if d==0:
            for a in (-.632,.632):
                tracery(f,x+a,37.328,.854,2.543,'Band','Pane chapel',2)
            ironlight(f,x,34.437,32.704,1.064,'Sash B','Band','Pane chapel',True)
            window(f,x,29.276,1.842,2.252,'Sash B','Band',3,1,1,False)
        else:
            tracery(f,x,36.333,1.078,3.014,'Band','Pane chapel',2)
            tracery(f,x,32.968,1.073,2.436,'Band','Pane chapel',2)
            tracery(f,x,27.414,1.896,4.294,'Band','Church door',0,.086,True)
            pediment(f,x,30.553,2.879,2.346,'Coping',.277,False,False)
            steps_to(f,x,27.584,2.296,.215,1)
    gutter(f,41.794,.169)
    # The principal pitch runs parallel to the ridge, above the three flying gables.
    pitch(f,41.727,17.168,7.298,'Blue slate','Stuart',False,eave=.081)
    for k in [-1,1]:
        beam('Leaded',f.p(.0,-8.584+k*4.513,45.319),f.p(L,-8.584+k*4.513,45.319),.126,.107,ROOF)
    group(T+'/02  St Columba’s Free Church/02  Upper Bow')
    # Transverse windows are graduated, with the central lancet rising into the gable.
    a=frames[1];x=a.L*.51
    pierce(a,[],24.118,41.836,'Sand',2)
    gable(a,x,41.618,a.L+.034,7.806,'Stuart',.584,'peak',.406,'Coping',False,True)
    for c in (.364,a.L-.289):
        columba_pier(a,c,27.498,41.644,True,.969)
    for u in [x-4.11,x+4.052]:columba_pier(a,u,27.414,40.647,False,.811)
    ledge(a,34.577,'Band',.189,.371)
    ledge(a,29.154,'Sill',.236,.213)
    for j in [-1,0,1]:
        c=x+j*2.541
        tracery(a,c,35.893,1.699,9.333 if not j else 7.526,'Coping','Pane chapel',4,.488)
        if j:
            tracery(a,c,30.28,1.633,3.219,'Band','Pane smoked',3,.084)
        else:scallop(a,c,31.823,.856,.11,7,'Band')
    scallop(a,x,46.994,.678,.523,6,'Band')
    tracery(a,1.873,27.504,1.612,3.836,'Coping','Church door',0,.113,True)
    for c in [1.795,a.L-2.161]:
        tracery(a,c,36.752,1.472,3.871,'Band','Pane chapel',3)
    for i in [6,12]:
        g=frames[i]
        pierce(g,[],25.477,41.875,'Stuart',1)
        if i==12:gable(g,g.L*.5,41.7,g.L,7.518,'Stuart',.466,'peak',.119,'Band')
        for k in range(3):
            tracery(g,(k+.5)*g.L/3,35.917,1.682,4.472,'Band','Pane chapel',3)
            tracery(g,(k+.5)*g.L/3,31.298,1.642,2.881,'Coping','Pane chapel',2)
        gutter(g,41.717)
    # Projecting north-east entrance with a red double leaf and a small notice case.
    f=frames[3];c=f.L*.537
    pierce(f,[],26.336,39.099,'Stuart',2)
    gable(f,c,38.487,6.707,3.481,'Stuart',.517,'peak',.137,'Coping',False,True)
    for a in [-1.,1.]:
        tracery(f,c+a*.792,35.432,1.12,3.283,'Band','Pane chapel',2,.154)
        columba_pier(f,c+a*2.836,29.317,38.907,False,.823)
    z=uz(*f.p(c,.482))+.141
    tracery(f,c,z,2.398,4.23,'Band','Church door',0,.173,True)
    steps_to(f,c,z+.014,2.968,.342,2)
    f.b('Iron dark',c+1.98,.155,z+1.697,1.153,.199,1.661,SHOP)
    f.pane('Printed',c+1.507,c+2.454,z+.979,z+2.198,.261,SHOP)
    for k,line in enumerate(['ST COLUMBA’S','FREE CHURCH','SUNDAY','11 AM   ·   5.30 PM']):
        f.txt(line,c+1.98,z+2.007-.222*k,.27,.121,'Sash black','Roman',.872)
    # Return path linking the church and the terrace, beside the roadside kerb.
    outline=Polygon([(-227.31,-173.464),(-222.961,-166.18),(-213.336,-179.591),(-209.768,-184.626),
                     (-213.031,-191.972),(-219.703,-193.912),(-227.121,-182.55)])
    paving(outline.difference(road.buffer(.133)).difference(deck).difference(foot).buffer(.01),
           'Walk',lambda x,y:uz(x,y)+.136,.512,k='Church lane',side=True)

def arch_screen(f,i,n,entablature,ground,side=False):
    # Cast capitals, depth of intrados and projecting spring course are deliberately separate.
    g=f.offset(f.L*i/n,f.L*(i+1)/n)
    u=g.L*.5
    radius=u-.311
    spring=entablature-.877-radius
    cutround(g,u,radius,ground-.534,spring,entablature,'Sand',-.826)
    arch(g,u,spring,radius,.241,.132,'Band',1.,17,False,-.131)
    arch(g,u,spring,radius+.215,.088,.181,'Coping',1.,17,False,-.061,False)
    arch(g,u,spring,radius-.049,.087,.071,'Dressed',1.,16,False,-.384,False)
    for a in [-1.,1.]:
        x=u+a*(radius+.122)
        g.b('Ashlar',x,-.372,(ground+spring)*.5-.112,.319,.869,spring-ground+.344,TRIM)
        for y,height,dep,width,mat in [(ground+.111,.34,1.09,.443,'Coping'),
                (ground+.328,.081,1.041,.379,'Band'),(spring-.263,.115,.968,.377,'Band'),
                (spring-.119,.174,1.024,.417,'Dressed'),(spring+.009,.095,1.208,.493,'Coping')]:
            g.b(mat,x,-.369,y,width,dep,height,TRIM)
    if not side:
        q=g.offset(u-radius,u+radius,-.063)
        railing(q,ground+.033,.914,0.,'Iron',.138,0)
        q.b('Band',radius,.014,ground+.089,2*radius,.574,.201,TRIM)
    if i in (0,n-1):
        g.b('Ashlar',0 if i==0 else g.L,-.422,ground+1.758,.282,.923,3.966,TRIM)

def quaker_lights(f,n,entablature,eave,front=True):
    z=entablature
    f.pane('Sand',0,f.L,entablature-.048,eave,0.,WALL)
    for a in [z+.022,z+3.062,z+4.786,eave-.487]:ledge(f,a,'Band',.176,.156)
    for j in range(n):
        x=(j+.5)*f.L/n
        ironlight(f,x,z+3.112,z+.759,min(.707,f.L/n*.241),'Sash','Band',wglass(.178),True)
    n2=n+1 if front else n
    for k in range(n2):
        x=(k+.5)*f.L/n2
        ironlight(f,x,eave-.483,z+5.207,min(.813,f.L/n2*.295),'Sash B','Coping',wglass(.127),True)
    # Short gables flank a larger central front gable.
    if front:
        xs=[(.113,.219,2.171),(.507,.594,3.914),(.896,.217,2.171)]
    else:xs=[(.47,.957,3.452)]
    for c,l,h in xs:
        x=f.L*c;w=l*f.L
        gable(f,x,eave-.042,w,h,'Stuart',.536,'peak',.023,'Coping',False,True)
        if h>3.:scallop(f,x,eave+1.321,.699,.202,5,'Band')
        for k in [-1.,1.]:
            for v in np.linspace(.096,.871,6 if h>3. else 3):
                tiny=f.p(x+k*w*.5*v,-.178,eave+h*(1-v)+.138)
                spindle('Dressed',*tiny[:2],[(tiny[2]-.137,.083),(tiny[2]+.084,.098),
                                      (tiny[2]+.133,.149),(tiny[2]+.231,.031)],6,key=ORN)
    ledge(f,z-.127,'Coping',.408,.367,0,f.L,2)

def meetinghouse():
    group(T+'/03  Friends’ Meeting House/01  Four arches')
    f=edge(13);L=f.L;z=27.634;t=33.348;e=42.539
    frames=backing(232922753,[0,1,6,7],27.981,36.858,37.055,'Whinstone',False,[2,3,4],[5])
    for j in range(4):arch_screen(f,j,4,t,terracez(*f.p(L*(j+.5)/4)))
    quaker_lights(f,4,t,e,True)
    g=frames[7]
    w=3.397
    quaker_lights(g,2,t,e,False)
    arch_screen(g.offset(g.L-w),0,1,t,z,True)
    g.pane('Stuart',0,g.L-w,24.76,t,0,WALL)
    g.b('Band',g.L-w-.06,.023,z+2.54,.341,.323,5.37,TRIM)
    pipework(g,.321,27.831,e-.747)
    plaque(g,g.L-1.729,32.869,'VICTORIA TERRACE',2.269,.318)
    f.b('Soffit',L*.5,-1.771,33.045,L,3.586,.328,WALL)
    f.b('Whinstone',L*.5,-1.909,26.399,L,3.82,2.041,WALL)
    for i in range(12):
        g=f.offset(i*L/12,(i+1)*L/12)
        zz=terracez(*g.p(.5*g.L))
        g.b('Flag' if i%2 else 'Flagstone',g.L*.5,-1.76,zz-.157,g.L-.004,3.54,.361,'Under the arches')
        g.b('Wood',g.L*.5,-1.822,32.792,.167,3.219,.191,TIMBER)
    g=f.offset(.036,L-.034,-3.407)
    pierce(g,[(x,28.454,1.182,2.832)for x in [1.912,4.078,9.082,11.247]],26.383,33.18,'Close',2,
           'Sash B','Sill',3,1,.211)
    door(g,6.437,z,1.718,3.468,'Church door','Band',True,7)
    plaque(g,6.437,31.764,'QUAKER MEETING HOUSE',2.543,.163)
    for u in [2.993,9.971]:
        wall_lamp(g,u,30.374,.416,.67)
    g.b('Coping',6.438,.019,z+.047,3.077,.676,.263,TRIM)
    # Side entrance is recessed behind a building-length arcade.
    a=frames[1]
    pierce(a,[],24.419,e,'Sand')
    g=frames[6]
    facade(g,26.399,e,'Stuart',[(34.119,1.197,2.169),(38.034,1.197,2.719)],3,1,'Sash B')
    tri=Polygon([f.p(0),f.p(L),a.p(a.L),g.p(g.L)])
    triangulated('Leaded',tri,e-.081,ROOF)
    pitch(f,e-.132,6.876,3.479,'Blue slate','Whinstone',False,eave=.061)
    for x in [.69,L-.743]:
        chimney(*f.p(x,-3.494),45.774,f.a+pi*.5,1.56,.689,4.399,3,'Whinstone')
    group(T+'/03  Friends’ Meeting House/02  Air shaft and threshold')
    # The cut from the arcade to the base of Upper Bow runs alongside the open stair.
    g=frames[7]
    a,b=g.p(g.L-w,.17),g.p(g.L-.26,.113)
    q=Polygon([a,b,(-204.183,-191.44),(-204.296,-189.111),(-204.627,-187.22),(-204.73,-185.416),
               (-204.907,-184.541),(-203.728,-184.874)]).buffer(0)
    paving(q.difference(deck),'Flag B',lambda x,y:lerp(terracez(x,y),27.969,smoothstep((y+191.43)/4.114)),
           .498,k='Meeting house corner',side=True)

def riddle():
    group(T+'/04  Riddle’s Court and Scott’s Kitchen')
    frames=backing(-3802227,[4,5],27.81,44.283,47.196,'Stuart',False,[0,3],[2,6])
    f=edge(14,16)
    L=f.L;t=32.736
    for j in range(7):
        g=f.offset(L*j/7,L*(j+1)/7)
        z=terracez(*g.p(g.L*.5));u=g.L*.5;r=u-.223
        h=t-r-.353
        cutround(g,u,r,z-2.032,h,t,'Ashlar',-.289)
        arch(g,u,h,r,.134,.141,'Band',1.,15,True)
        for a in [-1.,1.]:
            g.b('Sill',u+a*(r+.063),-.016,(z+h)*.5-.488,.164,.291,h-z+.979,TRIM)
            g.b('Band',u+a*(r+.04),.042,h,.226,.282,.163,TRIM)
        lightfan(g,u,h,r,-.144,'Sash','Pane pale',bars=6)
        if j in [1,3,5]:
            m='Bow ink' if j!=3 else 'Bow blue'
            g.b(m,u,-.239,(z+h)*.5,r*2,.133,h-z+.12,SHOP)
            for a in (-1.,1.):
                x=u+a*.47*r
                for b,t0 in ((z+.191,z+.911),(z+1.077,h-.203)):
                    g.ring(m,x,(b+t0)/2,-.153,.824*r,t0-b,.054,.068,SHOP)
                    if j!=3 and b>z+.2:g.pane('Pane warm',x-.349*r,x+.349*r,b+.045,t0-.055,-.132,GLASS)
            ball('Brass',g.p(u+.13,-.066,z+1.11),.061,9,IRON)
            g.txt(str(13+j),u,h-.297,-.061,.209,'Gilt','Roman',.482)
        else:
            g.pane('Whinstone',u-r,u+r,z-.36,z+.739,.016,WALL)
            sashes(g,u,z+.708,r*2,h-z-.708,-.167,'Sash',4,detail=3,lit=.356)
            ledge(g,z+.644,'Coping',.171,.136)
        g.b('Base',u,-.092,z-.478,2*r,.318,1.07,TRIM)
    cuts=[]
    for j in range(6):
        x=(j+.5)*L/6
        for k in range(3):
            cuts.append((x,33.681+k*3.485,1.189,2.127 if k<2 else 1.841))
        if j%2:dormer(f,x,44.111,1.624,1.724,-.402,'Zinc','flat','Sash',1,3.037)
    pierce(f,cuts,t,44.312,'Sand',2,'Sash B','Sill',3,0,.178)
    for v in [t+.09,t+3.512,44.194]:ledge(f,v,'Coping',.281,.297)
    g=plot(-3802227)
    roofs(-3802227,g,f,44.283,47.196,'Stuart',1)
    for a in [.157,6.421,L-.114]:pipework(f,a,27.755,44.267)
    for a in [2.455,11.091]:wall_lamp(f,a,30.822,.62,.624)
    for u in [3.317,8.241,10.539]:basket(f,u,30.259,1,.564)
    board(f,4.748,30.196,'SCOTT’S|KITCHEN','Bow ink','Cream',.988,.644)
    plaque(f,L-1.953,32.164,'VICTORIA TERRACE',2.139,.253)
    gutter(f,44.306)
    # Angular return of the actual survey line at the east end.
    for p,q in [(f.p(0),rear[15]),(rear[15],f.p(f.L))]:
        u=Frame(p,q)
        u.b('Sill',u.L*.5,.067,27.698,u.L,.296,.181,TRIM)
    group(T+'/05  Victoria Hall')
    frames=backing(286632968,[0,1,3],27.561,42.738,45.326,'Whinstone',True,[2,6],[4])
    # Rear arch of Fisher's Close. A vault runs beneath the eastern chapel aisle.
    port=frames[3]
    port.pane('Stuart',0.,port.L,32.025,42.753,.0,WALL)
    port.pane('Ashlar',0.,.217,26.016,32.072,.0,WALL)
    port.pane('Ashlar',port.L-.334,port.L,26.016,32.072,.0,WALL)
    for z in [33.114,36.219,39.76]:
        window(port,port.L*.51,z,1.29,1.914,'Sash B','Band',2,0,1,False)
    ledge(port,32.221,'Band',.168,.253)
    g=edge(16,18);u=.5*g.L
    pierce(g,[],32.427,42.921,'Sand',2)
    slot=g.L-3.172
    g.pane('Sand',0.,slot+.01,23.486,32.464,0.,WALL)
    r=g.offset(slot)
    cutround(r,1.517,1.173,25.012,30.514,32.483,'Ashlar',-.413,.572)
    arch(r,1.517,30.514,1.171,.157,.126,'Sill',.488,16,False,-.096)
    for side in [-1.,1.]:
        a=1.517+side*.287
        r.b('Iron',a,-.363,30.929,.019,.019,.214,IRON)
        r.b('Band',1.517+side*1.244,.054,29.161,.14,.13,2.794,TRIM)
    r.b('Brass',1.517,-.363,30.726,.797,.061,.199,TRIM)
    r.b('Sash black',1.517,-.325,30.726,.739,.032,.147,TRIM)
    r.txt('FISHER’S  CLOSE',1.517,30.732,-.304,.093,'Gilt','Roman',.696,.002)
    wall_lamp(g,slot-.153,31.344,.886,.707)
    for a in [0.,g.L]:
        columba_pier(g,a+.217 if not a else a-.217,27.709,42.467,True,.666)
    gable(g,u,42.696,g.L-.438,4.599,'Stuart',.557,'peak',.136,'Band',False,True)
    for j in range(3):
        x=u+3.019*(j-1)
        tracery(g,x,33.737,1.741,9.787 if j==1 else 8.546,'Band','Pane chapel',4,.178)
        if j==2:
            lancet(g,7.923,28.159,.981,3.051,.066,'Coping','Pane chapel',False)
            continue
        if j!=1:
            archfill(g,x,30.192,.971,.073,'Pane chapel')
            arch(g,x,30.192,.971,.276,.214,'Band',1.06)
            g.pane('Pane chapel',x-.971,x+.971,27.686,30.192,.071,GLASS)
            for off in [-1.068,1.068]:pilaster(g,x+off,27.599,30.177,.216,.17,'Band')
        else:
            tracery(g,x,27.69,2.272,4.096,'Coping','Door',0,.15,True)
            pediment(g,x,30.392,3.351,2.274,'Band',.536,False,False)
            for off in [-1.554,1.554]:pilaster(g,x+off,27.612,30.344,.317,.446,'Stuart',True)
    wall_lamp(g,1.033,31.684)
    scallop(g,u,44.809,.658,.226,7,'Coping')
    ledge(g,32.782,'Band',.228,.27)
def upperbow():
    group(T+'/06  Upper Bow/01  The south return')
    frames=backing(42967877,[5,6,7,8],28.122,43.854,46.848,'Ashlar',True,(),[0,4])
    for i in [5,6,7,8]:
        f=frames[i];n=[1,1,4,2][i-5]
        z=uz(*f.p(f.L*.5))+.151
        cuts=[]
        for k in range(3):
            for j in range(n):
                x=f.L*(j+.5)/n
                cuts.append((x,33.381+3.523*k,1.273 if n>1 else .899,2.213 if k<2 else 1.968))
        pierce(f,cuts,32.375,43.854,'Sand',2,'Sash B','Dressed',2,1,.126)
        if i==7:
            for g,word,m in [(f.offset(0,6.286),'HIDEOUT CAFÉ','Bow ink'),(f.offset(6.286),'C A S H M E R E','Parma')]:
                z=uz(*g.p(g.L*.5))+.233
                threshold(g,z,uz)
                shopfront(g,z,32.424,word,m,'Bone white','cafe' if word[0]=='H' else 'books',0,True,False,False,2)
            branch(f,6.334,28.976,43.79)
            plaque(f,f.L-1.414,32.369,'UPPER BOW',1.657,.393)
            for a in [3.125,8.943]:
                gable(f,a,43.522,5.675,3.677,'Stuart',.528,'step',.126,'Coping',True,True)
        elif i==8:
            g=f.offset(0.,f.L)
            banded(g,27.579,32.418,'Dressed',.397,1.137,.087)
            for j in [.245,.674]:door(g,g.L*j,28.11,1.313,2.912,'Blue','Band',True)
            oriel(g,g.L*.456,33.227,39.564,2.643,.882,'Sand','Sash B',2,False,2)
            gable(g,g.L*.5,43.66,g.L,3.849,'Ashlar',.722,'peak',.167,'Band',True,True)
        else:
            banded(f,27.433,32.423,'Royal',.363,1.014,.089)
            window(f.offset(0,f.L,.093),f.L*.5,z+.496,1.106,1.836,'Sash B','Band',2,1,1,False)
        for a in [32.589,36.039,43.671]:ledge(f,a,'Band',.221,.286)
        gutter(f,43.904)
    group(T+'/06  Upper Bow/02  The tenement on the Lawnmarket')
    frames=backing(42967878,[11,12,13,14,15],31.784,48.901,52.071,'Stuart',True,[0,1,2,3,7,8,9,10],[4,5])
    for i in [11,12,13,14,15]:
        f=frames[i]
        fn=(lambda x,y:zhigh(x)+.112)if i in [11,12,13] else (lambda x,y:uz(x,y)+.141)
        z=fn(*f.p(f.L*.5))
        t=37.12 if i<14 else 34.408
        n=[4,1,2,6,2][i-11]
        a=48.901 if i<14 else 47.836
        count=4 if i>=14 else 3
        y=(a-t)/count
        row=[(t+y*(k+.178),min(f.L/n*.496,1.224),min(2.135,.573*y),{'style':3 if k==0 else 0})for k in range(count)]
        facade(f,t,a,'Stuart',row,n,2,'Sash B','Sill',1,2,.192)
        if i<14:
            threshold(f.offset(1.827) if i==11 else f,z+.074,fn)
            if i==11:
                for g,name in [(f.offset(1.841,6.013),'K I L T A N E'),(f.offset(6.013),'C A S H M E R E')]:
                    shopfront(g,fn(*g.p(g.L*.5))+.069,t+.025,name,'Charcoal','Gilt','cloth',1)
                plaque(f,f.L-1.298,t+.407,'LAWNMARKET',1.686,.264)
            else:
                shopfront(f,z+.027,t+.033,'N E S S','Bow grey','Cream','books',-1)
        elif i==14:
            # Sloping long façade. Tall ground-floor openings are stepped down the hill.
            for k in range(3):
                g=f.offset(f.L*k/3,f.L*(k+1)/3)
                zz=fn(*g.p(g.L*.5))+.095
                top=zz+3.811
                if top>t:g.b('Stuart',g.L*.5,-.033,(t+top)*.5,g.L,.168,top-t,TRIM)
                if k==0:
                    pierce(g,[(1.082,zz+.15,1.234,1.983),(3.822,zz+.14,1.257,1.861)],
                           zz-2.11,max(t,top), 'Stuart',1,'Iron','Band',2,0)
                else:
                    threshold(g,zz,fn)
                    shopfront(g,zz,t+.021,'CASHMERE HOUSE' if k==1 else 'K I L T A N E',
                              'Charcoal'if k==1 else 'Parma','Cream','cloth',1 if k==1 else -1)
                ledge(g,max(top,t),'Band',.151,.232)
            for x in [3.757,12.092]:
                gable(f,x,a-.332,6.367,3.884,'Stuart',.557,'step',.063,'Band',True,True)
            oriel(f,13.071,t+.539,t+7.011,2.532,.547,'Ashlar','Sash',2,False,2)
        else:
            pierce(f,[(1.041,30.732,1.268,2.234),(5.651,30.604,1.217,2.124)],26.11,t,'Ashlar',2)
            door(f,f.L/2,z,1.877,3.221,'Charcoal','Band',True)
            gable(f,f.L/2,a-.133,f.L,4.852,'Stuart',.427,'step',.168,'Band',True)
        for h in [t+.131,t+y+.078,a-.173]:ledge(f,h,'Coping',.312,.302)
        if i!=12:branch(f,.184,z,a-.13,False,True,'Pipe',.056)
        gutter(f,a+.013)
        if i<14:
            for j in range(n):
                if i==12:continue
                dormer(f,f.L*(j+.5)/n,a-.153,1.612,1.853,-.337,'Stuart','peak','Sash B',1,2.702)
    chimney(*frames[15].p(1.11,-.181),52.568,frames[15].a,1.983,.832,6.427,5,'Stuart')
    # Main ashlar block at the turn, and the railings above the stair well.
    f=frames[14]
    chimney(*f.p(4.073,-.377),53.448,f.a,2.446,.864,6.36,6,'Stuart')
    for x in [5.731,15.604]:
        spot(f,x,34.546,.468)
    for n in range(2):
        for d in [-1.,1.]:
            for i in range(41):
                s=7.202+i*.839
                a,b=[upper.pos(t,d*(1.984+n*.114))for t in (s,s+.842)]
                q=[(x,y,uz(x,y)+.011)for x,y in [a,b,upper.pos(s+.847,d*(2.044+n*.114)),upper.pos(s,d*(2.044+n*.114))]]
                face('Old lines',q,key='Upper Bow markings')
    # Return of the upper street beyond the Quaker wall.
    for u,v in [((-205.79,-184.33),(-206.331,-185.747)),((-206.34,-185.77),(-209.863,-186.026))]:
        f=Frame(u,v)
        f.b('Whinstone',f.L*.5,0,27.783,f.L,.256,.397,TRIM)
    group(T+'/06  Upper Bow/03  High steps')
    z=lambda x,y:uz(x,y)+.132
    f=Frame((-220.132,-157.239),(-213.596,-169.734))
    for i in range(4):
        u=f.L*(i+.5)/4.
        x,y=f.p(u,.267)
        if road.contains(Point(x,y)):continue
        spindle('Iron',x,y,[(z(x,y)-.243,.081),(z(x,y)+.514,.061),(z(x,y)+.706,.092),
                            (z(x,y)+.771,.083),(z(x,y)+.793,.046)],9,key=IRON)

def cafe_canopy(f,x,d,z,colour,w=1.2):
    a,b=f.p(x,d)
    spindle('Wood B',a,b,[(z-.056,.037),(z+2.834,.033)],9,key=SHOP)
    spindle('Brass',a,b,[(z+2.43,.063),(z+2.856,.05),(z+2.904,.01)],9,key=SHOP)
    spindle('Cast',a,b,[(z-.044,.271),(z+.096,.26),(z+.217,.061)],12,key=SHOP)
    # Eight slightly slack canvas panels, stitching, spindles and scalloped valance.
    for i in range(8):
        def p(u,t,skirt=.0):
            a1=(i+u)*pi*.25
            r=t*w*(1.-.061*sin(u*pi))
            zz=z+2.806-.543*t-.095*sin(u*pi)*t-.053*sin(t*pi)
            return f.p(x+r*cos(a1),d+r*sin(a1),zz-skirt)
        for j in range(4):
            u=j*.25;v=u+.25
            for k in range(3):
                t=k/3
                face(colour,[p(u,t),p(u,t+1/3),p(v,t+1/3),p(v,t)],key=SHOP)
            face(colour,[p(u,1.),p(u,1.,.091),p(v,1.,.091),p(v,1.)],key=SHOP)
        beam('Wood B',p(0,0,.044),p(0,1.,.061),.024,.025,SHOP)
        beam('Wood B',p(0,.03,.544),p(0,.521,.059),.021,.019,SHOP)
        beam('Cotton',p(0,0),p(0,1.),.012,.017,SHOP)
def terrace_table(f,u,d,fn=terracez,n=2,canopy=False):
    x,y=f.p(u,d);z=fn(x,y)
    copygroup(LIB+'Bistro',(x,y,z-.008),incline(x,y,f.a,.31,.26,fn))
    for k in range(n):
        # Orient the backs away from the table. Each chair follows the local camber.
        a=(k-.5)*pi+rng.uniform(-.231,.262) if k<2 else .022
        p=f.p(u+sin(a)*.691,d+cos(a)*.691)
        ang=f.a-a+pi+rng.uniform(-.196,.198)
        copygroup(LIB+rng.choice(['Bistro chair','Terrace chair']),xyz(p,fn(*p)-.009),incline(*p,ang,.211,.211,fn))
    if canopy:cafe_canopy(f,u-.112,d+.119,z,'Canvas' if canopy==1 else 'Bow ink',1.19)

def outside():
    group(T+'/07  Coffee above the street')
    f=edge(6)
    for j,u in enumerate([1.575,4.466,7.427,10.005,12.761]):
        terrace_table(f,u,1.023,n=2,canopy=1 if j in (0,2)else False)
    g=edge(7)
    for u in [1.717,4.463]:terrace_table(g,u,1.179,n=2,canopy=u>2.)
    g=edge(14,16)
    for u in [1.524,4.135,9.221,12.871]:
        terrace_table(g,u,.827,n=2,canopy=(2 if u==9.221 else False))
    a_board(g,6.53,terracez(*g.p(6.53,1.195)),1.195,'KITCHEN','COFFEE','Indigo')
    f=edge(8)
    for x in [1.676,12.268,17.628]:basket(f,x,29.571,1,.737)
    f=edge(6)
    a_board(f,f.L-.536,27.693,1.181,'MAXIES','BISTRO','Bow ink')
    # Fittings on the inner face of the ironwork. Ground locations stay accessible with collisions.
    for j in (7,8,11,15,18):
        f=Frame(fa[j],fa[j+1])
        for x in np.arange(.587,f.L,.632):
            p=f.p(x,-.381)
            z=terracez(*p)
            f.b('Granite',x,-.356,z-.022,.611,.267,.076,TRIM)
    for k in [5,8,14,17]:
        f=edge(k)
        for u in (.425,f.L-.47):
            a,b=f.p(u,.021);z=terracez(a,b)
            f.b('Cast',u,.161,z+.851,.112,.152,.817,IRON)
            f.b('Iron',u,.161,z+1.327,.143,.196,.145,IRON)
    # Conduits crossing the damp stone below eaves.
    for k in [1,6,7]:
        f=edge(k)
        dripline(f,32.045,.027,6,'Cast')
        dripline(f,31.957,.021,7,'Black')
def build():
    rng.seed(1872)
    smallterrace()
    columba()
    meetinghouse()
    riddle()
    upperbow()
    outside()
    world.status()
