"""North of the closes. The warehouse gallery, Market Street Hotel and Waverley's lower entrance."""
from crown import *
from bridge import rail_sign
K='07  Market Street'
def screen(f,z,h,count,vertical=1,frame='Gunmetal',mat='Pane blue',d=0.):
    w=f.L/count;k=h/vertical
    for j in range(count):
        for q in range(vertical):
            m=mat if not isinstance(mat,(tuple,list)) else rng.choice(mat)
            f.pane(m,j*w,(j+1)*w,z+q*k,z+(q+1)*k,d,GLASS)
    for j in range(count+1):f.b(frame,j*w,d+.041,z+h*.5,.072,.128,h+.113,IRON)
    for j in range(vertical+1):f.b(frame,.5*f.L,d+.038,z+j*k,f.L+.042,.125,.093,IRON)
def street_hotel():
    group(K+'/06  Market Street Hotel')
    # The eastern corner is set back from the line of the paper warehouse.
    f=Frame((105.83,-13.21),(80.98,-13.39))
    h=20.425;z=-2.957
    for j,(a,b,ev,bays) in enumerate([(0.,11.874,h,3),(11.874,14.335,17.24,1),(14.335,21.922,18.91,2),(21.922,f.L,14.77,1)]):
        t=f.offset(a,b,-.418 if j==1 else .031);L=t.L
        if j==1:
            screen(t,z,ev-z,3,7,mat=['Pane blue','Pane pale','Pane'])
            t.b('Pumice',L*.5,.173,7.11,L,.399,.638,TRIM)
            t.b('Leaded',L*.5,-2.43,ev+.07,L+.1,5.01,.257,ROOF)
            for u in (0,L):t.b('Pumice',u,.151,(ev+z)*.5,.324,.695,ev-z,TRIM)
            continue
        levels=6 if j==0 else 5 if j==2 else 4
        base=1.1 if j==0 else .796
        ww=L/bays;rise=(ev-base)/levels
        openings=[]
        for i in range(bays):
            for q in range(levels):
                width=1.24 if j==2 else .946
                openings.append((ww*(i+.432),base+.503+q*rise,width,2.031 if q==0 else 2.427,dict(g='Pane blue' if q%3 else 'Pane pale')))
        pierce(t,openings,base,ev,'Pumice',1,'Iron','White rail',1,-1)
        for i in range(bays):
            x=ww*(i+.919)
            for d in [0.,.128,.256]:
                t.b('Pallor',x+d,.054,(base+ev)*.5,.051,.098,ev-base-.83,TRIM)
            for q in range(levels):
                if q>0 and q%2==i%2:
                    t.b('Pallor',ww*(i+.5),.053,base+q*rise+.11,ww-.563,.089,.083,TRIM)
            wall_lamp(t,i*ww+.56,2.474,.31,.296,False)
        ledge(t,ev-.035,'Pallor',.089,.143,style=0)
        ledge(t,base,'Zinc',.359,.123,style=0)
        if not j:
            screen(t.offset(.06,2.919,-1.678),z,4.039,2,1)
            t.b('Charcoal',1.423,-.861,1.157,3.117,2.09,.288,TRIM)
        g=t.offset(3.001 if not j else 0,L)
        g.pane('Pumice',0,g.L,z-2.,base,0,WALL)
        m=max(1,round(g.L/2.61))
        for ii in range(m):
            x=g.L*(ii+.5)/m;w=g.L/m
            g.b('Pallor',x,.028,-.962,w-.222,.19,3.748,TRIM)
            g.b('Gunmetal',x,.122,-.942,w-.406,.142,3.219,TRIM)
            g.pane('Bottle green' if ii%3 else 'Slate paint',x-.365*w,x+.365*w,-2.376,.485,.206,SHOP)
            for k,nm in enumerate(['M A R K E T','S T R E E T','HOTEL']):g.txt(nm,x,-.721-k*.304,.217,.221,'Gilt','Sans',w*.61)
            g.b('Pallor',x,.158,-2.633,w-.319,.207,.452,TRIM)
        t.b('Leaded',L*.5,-5.,ev+.01,L,10.,.195,ROOF)
        if not j:
            screen(t.offset(.17,L-.17,-.14),ev+.11,.955,8,1,'Steel','Glass')
            for u in [2.572,7.961]:
                v=t.offset(u-1.267,u+1.267,-.674)
                v.b('Zinc',1.267,-4.681,ev+1.359,2.612,9.361,2.729,ROOF)
                gable(v,1.267,ev+2.699,2.599,1.271,'Zinc',.243,'peak',cap='Tin')
                screen(v.offset(.113,2.421),ev+.462,2.199,2,1,mat='Pane blue',d=.058)
                pitch(v,ev+2.712,9.337,1.263,'Zinc','Leaded')
        elif j==2:
            t.b('Leaded',L*.5,-3.181,ev+1.651,L,6.38,3.744,ROOF)
            screen(t,ev+.038,3.363,7,1,d=.122)
    f=Frame((105.775,-20.53),(105.83,-13.21))
    f.pane('Pale',0,f.L,z-1.834,h,0,WALL)
    f.b('Leaded',2.19,-.186,17.523,4.634,.627,11.112,TRIM)
    for i in range(4):window(f,1.415,1.449+3.23*i,.79,2.512,'Iron','Pallor',1,-1,1,False)
    for j,s in enumerate('MARKET STREET'):
        if s!=' ':f.txt(s,5.903,17.232-j*1.195,.196,.894,'Black','Sans',.849,.071)
    f.txt('hotel',5.74,1.976,.208,.736,'Black','Roman',2.282,.06)
    f.b('Iron',5.862,.084,1.181,2.965,.632,.345,TRIM)
    screen(f.offset(4.322,6.936),z,3.991,2,1,d=.027)
    screen(f.offset(.831,3.15),z,4.016,2,1,d=.038)
    f=Frame((115.54,-20.658),(105.77,-20.54))
    screen(f,z,25.41,9,8,mat=('Pane','Pane pale','Pane blue','Pane grey'))
    for u in (1.453,5.168,9.29):pilaster(f,u,z-.23,22.58,.875,.622,'Silver')
    for a,b in pairs([(80.98,-13.39),(80.02,-31.21),(93.67,-34.35),(94.54,-29.13),(114.37,-33.14),(115.54,-20.66)]):
        g=Frame(a,b)
        facade(g,-5.92,21.964,'Pale',[(2.116+3.285*j,1.121,2.038)for j in range(6)],max(2,round(g.L/3.44)),0,'Iron','Pale',panes=1)
        ledge(g,21.928,'Leaded')
    pill=[(81.113,-22.917),(86.07,-21.817),(107.124,-21.672),(115.54,-20.66),(114.37,-33.14),(94.54,-29.13),(93.67,-34.35),(80.02,-31.21)]
    slab('Leaded',pill,21.624,21.93,ROOF)
    g=Frame((106.75,-21.56),(86.41,-21.71))
    screen(g,15.731,6.68,14,2,mat='Skylight')
    for j in range(6):box('Zinc',88.25+j*3.59,-26.74,22.445,2.942,3.251,1.23,0,ROOF)
def banner(f,x,z,w,h,cool=True):
    # Original type and abstract landscape for the gallery's temporary exhibition.
    m='Indigo' if cool else 'Oxblood'
    f.b(m,x,.267,z+h*.5,w,.085,h,SHOP)
    for dz,j in [(0.,0),(h,1)]:
        f.b('Iron',x,.248,z+dz,w+.22,.124,.081,IRON)
        for u in (-1.,1.):f.b('Steel',x+u*w*.347,.126,z+dz,.058,.391,.093,IRON)
    for j,col in enumerate(['Peacock','Petrol','Blue','Slate paint'] if cool else ['Claret','Copper paint','Carmine','Highland']):
        ps=[(x-w*.494,z+.353*h),(x+w*.494,z+.353*h)]
        for k in range(12):
            u=.493-k*.0895
            q=z+h*(.798-.116*j+.053*cos(k*.77+j*2.28)+.047*sin(k*1.83-2*j))
            ps.append((x+w*u,q))
        face(col,[f.p(a,.314+.001*j,b) for a,b in ps],key=SHOP)
    for j,txt in enumerate(['AFTER','THE RAIN','SCOTTISH LANDSCAPES','CITY   ART   CENTRE']):
        f.txt(txt,x,z+h*[.299,.221,.132,.071][j],.336,[.643,.645,.228,.178][j],'Ivory','Roman',w*.863)
def gallery():
    group(K+'/07  City Art Centre')
    a,b=(140.38,-11.707),(115.382,-12.401)
    f=Frame(a,b);w=f.L
    f.pane('North',0,w,-5.24,23.183,0,WALL)
    for z,d,h in [(2.014,.534,.48),(5.88,.464,.254),(18.936,.389,.152),(22.843,.778,.623)]:ledge(f,z,'Band',d,h,style=2)
    cornice(f,22.43,.51,.46,'Sill',True)
    f.b('Smoke',w*.5,-.481,23.69,w,1.16,1.04,TRIM)
    for j in range(5):
        x=w*(j+.5)/5.
        for k in [-1.,0,1.]:window(f,x+k*1.186,19.307,.967,2.532,'Sash black','Band',2,0,1,False)
        if j in [0,4]:
            banner(f,x,6.93,3.669,11.697,j==4)
        else:
            for iz in range(3):
                z=6.756+iz*4.145
                for k in range(3):
                    u=x+(k-1)*1.074
                    f.b('Coal',u,.054,z+1.21,1.066,.119,2.57,TRIM)
                    screen(f.offset(u-.454,u+.454),z,2.425,3,5,'Sash black',('Pane grey','Pane blue','Pane pale'),.127)
                for u in [-1,1]:f.b('Band',x+u*1.815,.127,z+1.581,.353,.334,4.214,TRIM)
                ledge(f,z-.132,'Band',.32,.221,x-1.75,x+1.75)
            f.txt(['CITY','ART','CENTRE'][j-1],x,14.483,.14,.691,'Gilt','Roman',3.552,.019)
            arch(f,x,17.56,1.573,.346,.323,'Band',.503,15)
            archfill(f,x,17.529,1.551,.137,'Pane',.454,15)
            for k in (-1,1):f.b('Band',x+k*.533,.144,17.922,.161,.16,.759,TRIM)
        # Five hooded dormers on the deep slate pitch
        t=f.offset(x-1.387,x+1.387,-.622)
        t.b('Whinstone',1.387,-3.166,24.902,2.768,6.344,3.732,ROOF)
        window(t,1.387,23.653,1.753,2.462,'Sash dark','Band',3,1,1,False)
        pediment(t,1.387,26.82,2.853,1.258,'Band',.328,j%2==1)
        for u in [.35,4.749]:
            if w*j/5+u<w:pilaster(f,w*j/5+u,-3.614,6.054,.439,.381,'Stuart')
        if j==2:
            shopfront(f.offset(x-2.071,x+2.071,.171),-2.433,1.914,'C I T Y   A R T   C E N T R E','Sash dark','White','gallery',0,True,False,None,1,'Sans')
        else:
            screen(f.offset(x-1.912,x+1.912),-1.859,3.467,4,2,d=.088)
        window(f,x,2.693,3.46,2.68,'Sash dark','Stuart',3,0,1,False)
    f.b('Coal',w*.5,.461,24.686,11.582,.153,1.329,SHOP)
    f.txt('C I T Y   A R T   C E N T R E',w*.5,24.683,.606,.961,'White','Sans',11.147,.051)
    pitch(f,23.39,19.74,6.432,'Blue slate','Smoke')
    for dx in [.584,w-.561]:
        chimney(*f.p(dx,-6.111),30.329,f.a+pi*.5,2.771,.853,8.037,4,'Stuart')
        pipework(f,dx,-2.141,22.983,.14,.073)
    body=[b,(114.37,-33.14),(140.05,-33.85),a]
    for p,q in pairs(body):
        t=Frame(p,q)
        facade(t,-5.619,23.37,'Smoke',[(2.66+4.12*j,1.556,2.47)for j in range(5)],round(t.L/3.4),0,'Sash dark','Sill',0,2)
        ledge(t,23.247,'Band',.368,.203)
    triangulated('Leaded',Polygon(body),23.393,key=ROOF)
    t=Frame((153.717,-11.396),a)
    facade(t,-5.578,8.112,'Whinstone',[(2.968,1.256,2.94)],5,1,'Sash dark','Sill',1,3)
    for j in range(4):
        x=(j+.5)*t.L/4
        screen(t.offset(x-1.211,x+1.211),-1.83,3.414,3,2,d=.18)
    t.txt('GALLERY    CAFÉ',t.L*.5,6.917,.188,.521,'White','Sans')
    for g in [t,Frame((154,-27.1),(153.717,-11.396)),Frame((140.05,-27.1),(154,-27.1))]:
        if g!=t:g.pane('Stuart',0,g.L,-6.411,8.156,0,WALL)
        ledge(g,8.042,'Sill',.321,.317)
    pitch(t,8.125,15.331,2.973,'Copper','Smoke',True)
def lower_door():
    group(K+'/08  Market Street · station gate')
    f=Frame((149.427,4.413),(156.988,4.642));L=f.L;z=zmarket(153.)+.196
    for p in (1.205,L-1.205):
        for j in range(10):
            f.b('Royal' if j%3 else 'Dressed',p,-.357,z+.194+j*.419,.774,.994,.407,WALL)
        for ht,w,d,b,m in [(3.849,.909,1.264,.138,'Band'),(4.207,.965,1.156,.639,'Royal'),(4.656,1.262,1.468,.168,'Sill'),(4.799,1.399,1.537,.132,'Band'),(5.006,.769,.731,.299,'Stuart'),(5.184,.612,.638,.14,'Band')]:
            f.b(m,p,-.357,z+ht,w,d,b,TRIM)
        ball('Weather',f.p(p,-.357,z+5.556),.355,14,ORN)
        s=1 if p<L/2 else -1
        for j in [-1,1]:
            u=p-j*s*.547
            f.b('Stuart',u,-.312,z+3.111,.376,.687,.719,ORN)
            for d,r in [(.084,.41),(.106,.343),(.155,.293),(.193,.168),(.214,.069)]:
                tube('Band' if d in (.106,.193) else 'Royal',f.p(u,-.126,z+3.018),f.p(u,d,z+3.018),r,16,key=ORN)
    f.b('Royal',L*.5,-.446,z+4.028,L-2.607,.918,1.25,TRIM)
    ledge(f,z+3.528,'Band',.24,.194,1.55,L-1.55)
    ledge(f,z+4.182,'Sill',.173,.114,1.413,L-1.415)
    ledge(f,z+4.684,'Band',.32,.224,1.525,L-1.525,2)
    f.txt('Edinburgh Waverley',L*.5,z+3.875,.212,.382,'Gunmetal','Sans',3.731,.039)
    rail_sign(f,.481,z+3.489)
    for u in [2.,L-2.]:
        spindle('Steel',*f.p(u,.857),[(z-.42,.158),(z+1.074,.158),(z+1.117,.138)],13,key=IRON)
        f.cyl('Black',u,.857,z+.854,z+1.02,.163,14,IRON)
    for a,b in [((140.314,4.056),f.p(1.052)),(f.p(L-1.052),(187.839,4.716))]:
        g=Frame(a,b)
        g.b('Weather',g.L*.5,-.112,z-4.265,g.L,.634,10.759,WALL)
        ledge(g,z+1.094,'Coping',.403,.165)
        railing(g,z+1.121,1.487,-.1,'Iron',.124,2)
    # Glazed stair enclosure, with a curved zinc roof and a clear descent to station level
    for t in (Frame((144.7,7.397),(162.387,7.397)),Frame((144.7,28.2),(144.7,7.397)),Frame((162.387,7.397),(162.387,28.2))):
        screen(t,z-.241,4.113,round(t.L/1.3),3,'Steel','Glass')
    for j in range(26):
        a=143.832+j*.75;b=a+.75
        def p(x,y):return (x,y,z+3.79+exp(-((x-151.74)/2.761)**2))
        slate_panel(p(a,6.94),p(a,28.78),p(b,28.78),p(b,6.94),'Skylight' if 148<a<155 else 'Zinc')
        beam('Tin',p(a,6.94),p(a,28.78),.052,.061,IRON)
        for v in [6.95,14.61,19.413,28.776]:beam('Steel',p(a,v),p(b,v),.17,.193,IRON)
    for x in (144.818,149.216,156.131,162.299):
        for y in [7.48,14.776,21.652,28.423]:box('Steel',x,y,-4.57,.173,.161,12.556,0.,IRON)
    box('Walk',153.33,12.092,z-.138,19.148,14.727,.268,0.,WALL)
    stair('Gate',(155.082,34.497),(155.082,17.737),-9.318,z,42,5.38,'Granite',True,True,17)
    for u in (-1.,1.):
        t=Frame((158.17,11.136+u*.24),(151.36,11.136+u*.24))
        t.b('Sign blue',t.L*.5,0,z+3.,5.458,.261,.582,SHOP)
        t.txt('↓    All platforms      •      Trains',t.L*.5,z+3.,.157,.289,'White','Sans')
    # The long stone east-west partition wall beneath the shed
    g=Frame((14.352,35.61),(167.244,32.772))
    g.b('Station',g.L*.5,-.27,-5.239,g.L,.56,10.825,WALL)
    for x in np.arange(2.85,g.L-2.,5.818):
        arch(g,x,-3.364,2.49,.382,.218,'Band',.963,11,False)
    cornice(g,-.114,.37,.49,'Sill',False)
    world.status()
def build():
    rng.seed(1907)
    street_hotel();gallery();lower_door()
