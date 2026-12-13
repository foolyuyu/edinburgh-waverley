"""Two quite different 19th-century corners at the mouth of Cockburn Street."""
from shop import *
G='02  The gateway'
def infill(ps,z0,z1,m='Ashlar',back=None):
    p=orient(Polygon(ps).buffer(0));pts=polyps(p)
    for a,b in cycle(pts):Frame(a,b).pane(m,0,dist(a,b),z0,z1,0,WALL)
    triangulated(back or 'Leaded',p,z1,key=ROOF)
def flag(f,x,d,z,h=3.,scale=.86):
    f.cyl('White',x,d,z,z+h,.034,9,IRON)
    ball('Brass',f.p(x,d,z+h),.079,7,IRON)
    # Both diagonals are actual white insets on the folded saltire.
    def q(a,b,dr=0):
        return f.p(x+scale*a*1.7,d+sin(a*7.3+b*.7)*.187*a+dr,z+h-.09-scale*b-a**2*.31+.104*sin(a*6))
    for i in range(19):
        a=i/19;b=(i+1)/19
        face('Saltire',[q(a,0),q(b,0),q(b,1),q(a,1)],key=IRON)
        for k in (-1,1):
            for t in [a,1-a]:
                u=t+(b-a)*(1 if t==a else -1)
                face('White',[q(a,clamp(t-.078),k*.005),q(b,clamp(u-.078),k*.005),q(b,clamp(u+.078),k*.005),q(a,clamp(t+.078),k*.005)],key=IRON)
def granite_entry(f,x,z,width):
    # Set the risers using the actual pavement at the lower nosing. A continuous plinth seals the returns.
    pavement=min(zside(*f.p(x+s*width*.46,.91)) for s in [-1,1])
    delta=z+.024-pavement
    count=max(1,min(9,ceil(delta/.164)))
    for j in range(count):
        top=z+.014-j*max(.096,delta/count)
        w=width+.19+.037*j
        depth=.329+j*.304
        f.b('Weather',x,depth*.5-.063,top-(top-pavement+.241)*.5,w,depth+.145,top-pavement+.242,TRIM)
        f.b('Kerb B',x,depth-.132,top-.026,w+.047,.359,.061,TRIM)
    if count>3:
        for d in [-1.,1.]:
            u=x+d*(width*.5+.061)
            for a,h in [(.13,z+.963),(.28+(count-1)*.305,pavement+1.029)]:
                f.cyl('Cast',u,a,h-1.129,h,.027,9,IRON)
                ball('Cast',f.p(u,a,h),.05,7,IRON)
            tube('Iron',f.p(u,.13,z+.963),f.p(u,.28+(count-1)*.305,pavement+1.029),.034,9,key=IRON)
def north_turret():
    group(G+'/01  Former Cockburn Hotel · round stair')
    x,y=12.96,-15.77;r=3.275;z0=.062;z1=12.68
    def pt(deg,rad=r):return(x+cos(radians(deg))*rad,y+sin(radians(deg))*rad)
    # Recesses follow tangent facets instead of sitting on top of a complete cylinder.
    ang=[35,51,73,88,105,124,157,178,203,222,238,290,330,395]
    for i,(a,b) in enumerate(pairs(ang)):
        f=Frame(pt(a),pt(b));w=f.L*.5
        op=[]
        if i in (2,4,6,8):op+=[(w,10.34,.84,1.753)]
        if i in (3,5,7):
            if i!=5:op.append((w,2.71,.907,2.27))
            if i==5:
                op.extend([(w-.457,6.42,.787,2.219),(w+.457,6.42,.787,2.219)])
            else:op.append((w,6.42,.825,2.219))
        if i not in (9,10,11,12):
            pierce(f,op,z0,z1,'Silver',3,'Sash','Pallor',1,0)
            for zz in [5.73,9.43]:ledge(f,zz,'Band',.048,.065)
        else:f.pane('Silver',0,f.L,4.54,z1,0,WALL)
        if i==5:
            door(f,w,1.387,1.536,3.491,'Blue','Band',True,'1')
            granite_entry(f,w,1.387,1.697)
            f.ring('Band',w,5.575,.071,.817,.796,.099,.123,ORN)
            f.b('Granite',w,.121,5.562,.552,.157,.55,ORN)
            ball('Pallor',f.p(w,.182,5.579),(.131,.162,.219),9,ORN)
            ball('Band',f.p(w,.216,5.417),(.186,.121,.083),8,ORN)
            f.txt('THE  ROYAL  EDINBURGH',w,5.014,.221,.098,'Coal','Roman',1.48)
            plaque(f,w,5.998,'COCKBURN STREET',1.788,.073)
            f.b('Brass',w-.976,.092,3.25,.23,.088,.298,ORN)
            f.b('Brass',w+.949,.056,3.41,.318,.065,.481,ORN)
            f.txt('1',w+.949,3.4,.093,.177,'Coal','Roman')
        if i==6:wall_lamp(f,.71,9.45,.708,.49,False)
    # Corbelled conversion from drum to square upper stage.
def hotel_east():
    north_turret()
    x,y=12.96,-15.77;r=3.275
    phi=radians(230.5)
    a=frame_at(x+r*.882*sin(phi),y-r*.882*cos(phi),phi,5.71)
    for i in range(7):
        t=i/6
        a.b('Band' if i%2==0 else 'Silver',a.L/2,-2.128-1.06*(1-t),11.43+.22*i,3.08+t*2.79,4.96,.228,TRIM)
    # Main eyes, crowsteps, finial and flag staff on the diagonal face.
    pierce(a,[(2.86,12.81,1.024,1.986,{'style':4}),(2.86,17.57,.898,1.761)],12.62,19.46,'Silver',3,'Sash','Sill',1,0)
    for t in [0,a.L]:a.b('Silver',t,-2.423,16.02,.174,4.86,6.872,WALL)
    a.b('Silver',a.L*.5,-4.751,16.02,a.L,.155,6.86,WALL)
    gable(a,a.L*.5,19.29,a.L+.14,4.04,'Silver',.366,'peak',.113,'Band')
    for t in (-1,1):
        for j in range(12):
            a.b('Cap',a.L*.5+t*(a.L*.5+.075)*j/12,-.087,23.258-4.04*j/12,.184,.478,.311,ROOF)
    for p in (-.04,5.75):slate_panel(a.p(a.L/2,0,23.22),a.p(a.L/2,-5.22,23.22),a.p(p,-5.22,19.371),a.p(p,.052,19.371))
    # Back gable closes the roof when seen from the Council's stair hall.
    a.panel('Silver',[(-.05,19.277),(5.76,19.277),(2.86,23.242)],-5.235,-4.607,ROOF)
    a.b('Silver',a.L*.5,-4.937,16.118,a.L,.618,6.632,WALL)
    flag(a,2.944,.38,15.357,10.25,.87)
    for h in [15.622,18.272,20.271]:a.b('White',2.944,.192,h,.144,.42,.113,IRON)
    # Watch turret on the Market Street shoulder
    roundtower(16.25,-13.785,10.912,19.357,1.121,'Silver','Band',0,18,True)
    spindle('Roof',16.25,-13.785,[(19.33,1.288),(19.764,1.151),(20.158,.8),(20.571,.05)],18,key=ROOF)
    finial((16.25,-13.785,20.538),.54,'Iron')
    for zz in (11.287,14.178,17.383):
        w=frame_at(16.25,-12.678,pi,1.648)
        window(w,.824,zz,.528,1.086,panes=1,cut=False,detail=1)
    group(G+'/02  Market Street · Cockburn elevation')
    f=Frame((29.706,-12.84),(15.562,-14.012))
    rows=[]
    for x in [2.32,7.97,12.038]:
        for q in (-1.,1.):
            rows.extend([(x+q*.554,2.341,.896,2.267),(x+q*.554,6.42,.93,2.248),(x+q*.554,10.43,.904,2.061)])
    pierce(f,rows,-2.,14.45,'Silver',2,'Sash','Pallor',1,0)
    ledge(f,1.34,'Band',.135,.24)
    ledge(f,5.79,'Band',.188,.176)
    ledge(f,13.57,'Sill',.144,.162)
    ledge(f,14.38,'Band',.242,.192)
    f.txt('C O C K B U R N    H O T E L',7.481,13.015,.024,.351,'Band','Roman',11.54)
    oriel(f,5.1,5.995,9.03,2.876,.779,'Pallor','Sash B',1,True,2)
    f.b('Sill',7.125,.446,5.789,13.46,.967,.269,TRIM)
    railing(f.offset(.46,13.965),5.92,.787,.864,'Iron',.152,1)
    for i in np.arange(.75,14.02,.94):
        f.b('Band',i,.297,5.508,.199,.72,.33,TRIM)
        beam('Sill',f.p(i,0,5.087),f.p(i,.605,5.703),.154,.151,TRIM)
    railing(f.offset(.2,13.97),[zside(*f.p(.2,1.2)),1.59],.933,1.3,'Iron',.123,2)
    pitch(f,14.56,8.62,4.208,'Blue slate','Silver')
    for j in [2.305,6.57,10.428]:
        dormer(f,j,14.06,1.653,1.44,.018,'Silver','spire')
    for j in [4.45,8.586,13.149]:chimney(*f.p(j,-2.84),19.897,f.a,1.657,.836,4.24,4,'Silver')
    pipework(f,.27,.04,14.35)
    group(G+'/03  Market Street · oriel')
    f=Frame((35.68,-10.861),(29.705,-11.411))
    facade(f,-2.5,14.458,'Pallor',[(1.742,1.,2.04),(5.63,.955,2.1),(9.881,.976,1.914)],2,2,panes=1)
    oriel(f,2.87,2.017,11.846,2.573,.79,'Sash','White',3,False,3)
    gable(f,2.83,14.451,5.833,4.444,'Silver',.37,'step',win=True,spike=True)
    pediment(f,2.873,11.969,2.742,1.913,'Sash',.92)
    pitch(f,14.47,9.875,3.81,'Roof','Silver')
    for t in [0,f.L]:
        q=Frame(f.p(t,-1.58),f.p(t)) if t else Frame(f.p(t),f.p(t,-1.58))
        q.pane('Silver',0,q.L,-2.5,14.45,0,WALL)
    ledge(f,14.317);pipework(f,.312,-1.34,14.349)
    chimney(32.21,-16.25,19.754,.102,1.995,.95,3.411,5,'Silver')
    group(G+'/04  Cockburn Street · west elevation and coffee window')
    A,B,C,D,E=(10.851,-17.98),(13.8,-23.9),(17.7,-29.),(21.8,-33.246),(27.36,-37.425)
    f=Frame(A,B)
    # Three-storey bay window and the old hotel entrance set into the rise
    pierce(f,[(3.4,10.717,1.084,2.194)],.482,14.715,'Silver',3,panes=1)
    door(f,3.42,2.484,1.698,3.05,'Prussian','Sill',True,'')
    granite_entry(f,3.42,2.484,1.788)
    oriel(f,3.44,5.984,9.223,4.127,.852,'Sill','Sash B',1,True,5)
    gable(f,3.42,14.532,6.253,4.72,'Silver',.41,'step',win=True)
    arch(f,3.4,12.911,.64,.166,.133,'Pallor',.75,13)
    pipework(f,6.287,2.29,14.704)
    ledge(f,9.648,'Band',.126,.171)
    for j,(p,q,name,m,kind,sign)in enumerate([(B,C,'P E R R E','Cream','books',''),(C,D,'The Milkman','Wood B','cafe','COFFEE'),(D,E,'UNDERGROUND SOLU’SHN','Black','books','RECORDS')]):
        t=Frame(p,q);ground=zside(*t.p(t.L/2));top=6.259+j*.698;roof=14.71+j*.884
        shopfront(t,ground,top,name,m,'Charcoal' if j==0 else 'Cream',kind,(-1,1,-1)[j],True,False,sign,2,'Italic' if j==1 else 'Roman')
        facade(t,top,roof,'Silver',[(top+.887,1.171,2.195),(top+4.478,1.125,2.103)],2,2,'Sash','Band',0,1)
        ledge(t,roof-.098,'Band',.144,.17)
        if j==1:
            a_board(t,t.L-1.02,zside(*t.p(t.L-1.02,1.318)),1.318,'MILK','ESPRESSO')
            wall_lamp(t,.438,top+.41,.634,.51)
        for x0 in (.226,.731):dormer(t,t.L*x0,roof-.548,1.58,1.727,.076,'Stuart','spire')
        pitch(t,roof,9.76,3.8,'Roof','Stuart')
        chimney(*t.p(.367,-3.844),roof+5.072,t.a+pi/2,1.684,.773,4.38,4,'Whinstone')
        pipework(t,.145,ground-.36,roof)
    # Resolve the polygonal lot with shared planes under the roof ridges.
    triangulated('Roof',footprint(288924186).difference(Point(12.96,-15.77).buffer(4.88)),14.232,key=ROOF)
    back=[E,(33.3,-27.9),(30.34,-26.42),(30.12,-21.7),(35.49,-21.28),(35.68,-10.861)]
    for p,q in pairs(back):
        u=Frame(p,q);facade(u,-2.17,14.45,'Smoke',[(6.54,.876,1.82),(10.237,.891,1.823)],max(1,round(u.L/3.86)),0)
    roundtower(23.148,-23.786,15.125,18.92,2.013,'Silver','Band',5.18,22)
    world.status()
def lobby(f,z,top,entry=False):
    w=f.L;x=w*.5
    f.b('Render',x,-.06,z-.692,w,.396,1.81,SHOP)
    f.b('Charcoal',x,-2.57,(top+z)*.5,w,.091,top-z,INT)
    f.b('Floor',x,-1.26,z+.08,w,2.77,.178,INT)
    f.b('Soffit',x,-1.23,top-.49,w,2.71,.23,INT)
    for a in [.146,w-.146]:
        f.b('Pumice',a,.042,(top+z)*.5,.32,.449,top-z+.07,SHOP)
        f.b('Pale',a,.042,z+.383,.377,.544,.679,SHOP)
    f.b('Pumice',x,.037,top-.368,w+.08,.389,.733,SHOP)
    ledge(f,top,'Pumice',.33,.233,-.052,w+.052,2)
    f.ring('Charcoal',x,(z+top-.579)*.5,-.084,w-.451,top-z-.816,.098,.156,SHOP)
    if entry:
        f.ring('Iron',x,(top+z-.489)*.5,-.225,w-.615,top-z-.997,.117,.117,SHOP)
        f.b('Charcoal',x,-.184,(top+z-.504)*.5,.076,.083,top-z-.874,SHOP)
        for a in (-1,1):f.b('Nickel',x+a*.123,-.061,z+1.21,.034,.044,1.058,SHOP)
        f.txt('M O T E L   O N E',x,top-.411,.272,.257,'White light','Sans',w-.325,.013)
        f.b('Turquoise',x,.246,top-.196,.231,.045,.062,SHOP)
    else:
        f.b('Leather',x,-1.14,z+.368,w*.76,.677,.594,INT)
        for a in [-1,1]:f.b('Leather',x+a*w*.358,-1.15,z+.771,.129,.671,.39,INT)
        f.b('Velvet',x,-1.4,z+.847,w*.747,.19,.502,INT)
        f.b('Wood B',x,-.61,z+.557,.78,.457,.057,INT)
        f.cyl('Steel',x,-.61,z+.125,z+.55,.061,8,INT)
    f.pane('Shop glass',.231,w-.231,z+.128,top-.671,-.136 if entry else -.032,GLASS)
    lamps(f,x,top-.518,-1.086,.812)
    light('Motel One • pendant',f.p(x,-1.23,top-1.49),(1,.543,.253),56,.38)
def hotel_west():
    group(G+'/05  The Royal · spire and arcaded entrance')
    # Three exposed facets turn from the ascending street to the bridge.
    ps=[(-6.416,-17.687),(-6.86,-15.093),(-9.284,-13.676),(-12.13,-14.098)]
    center=(-10.183,-17.744);z0=2.112
    for j,(a,b) in enumerate(pairs(ps)):
        f=Frame(a,b);w=f.L;x=w/2
        lobby(f,z0,6.46,entry=j==1)
        pierce(f,[(x,7.09,1.23,2.293),(x,10.865,1.227,2.11),(x,14.613,1.092,1.914,{'style':5})],6.454,17.127,'Stuart',3,'Sash','Sill',1,1)
        ledge(f,6.906,'Sill',.127,.2)
        ledge(f,10.729,'Band',.125,.254)
        ledge(f,13.847,'Sill',.242,.343,-.061,w+.061,2)
        ledge(f,14.091,'Band',.234,.085,-.05,w+.05,0)
        for c in (.238,w-.238):
            f.b('Band',c,.055,15.794,.215,.238,3.275,TRIM)
            f.b('Sill',c,.117,16.936,.298,.315,.239,TRIM)
        gable(f,x,16.954,w+.036,2.912,'Ashlar',.47,'peak',.176,'Sill',spike=True)
        pediment(f,x,16.722,1.449,.628,'Sill',.23,True)
        finial(f.p(x,.091,19.828),.755,'Band')
        # Little lead dormers with glazed triangular hoods inset into the spire.
        apex=xyz(center,26.177);l=f.p(-.016,-.246,16.91);r=f.p(w+.016,-.246,16.91)
        v=along(l,apex,.53);u=along(r,apex,.53)
        face('Blue slate',[l,r,apex],[(0,0),(w,0),(w*.52,10.35)],key=ROOF)
        beam('Zinc',l,apex,.096,.104,ROOF)
        beam('Zinc',r,apex,.096,.104,ROOF)
        if j in [1,2]:
            d=f.offset(.438,w-.438,-1.235)
            if d.L>.66:
                dormer(d,d.L*.5,19.42,1.12,1.14,.01,'Sash B','peak','Sash',1,1.09)
    ring=[ps[3],(-14.11,-16.78),(-13.48,-19.491),(-11.82,-21.185),(-8.64,-21.269),(-6.406,-19.646),ps[0]]
    for a,b in pairs(ring):
        f=Frame(a,b);f.pane('Ashlar',0,f.L,5.487,16.98,0,WALL)
        face('Blue slate',[xyz(a,16.925),xyz(b,16.925),xyz(center,26.177)],[(0,0),(f.L,0),(f.L*.5,10.)],key=ROOF)
        beam('Leaded',xyz(a,16.925),xyz(center,26.177),.091,.098,ROOF)
    finial((*center,26.107),1.219,'Brass')
    for x,y,r in [(-12.571,-14.461,1.074),(-6.47,-18.22,.812)]:
        roundtower(x,y,11.59,17.064,r,'Stuart','Sill',4.447,20,True)
        for a in [.227,1.72,2.8]:
            q=frame_at(x+r*sin(a),y-r*cos(a),a,.76)
            window(q,.38,14.927,.368,1.29,'Sash','Band',1,0,1,False)
    group(G+'/06  The Royal · Market Street')
    f=Frame(ps[-1],(-20.656,-14.452))
    for i in range(3):
        g=f.offset(i*f.L/3,(i+1)*f.L/3)
        lobby(g,2.215+i*.15,6.459)
    facade(f,6.46,14.672,'Stuart',[(7.216,1.149,2.17),(10.957,1.067,1.985)],3,2,panes=1)
    ledge(f,6.44,'Sill',.237,.218)
    ledge(f,10.561,'Sill',.199,.246)
    oriel(f,4.897,6.735,10.141,4.424,.56,'Silver','Sash',1,True,4)
    gable(f,4.921,14.596,6.77,4.913,'Stuart',.417,'step',win=False)
    window(f.offset(0,f.L,.091),4.911,14.652,1.088,1.801,panes=1,style=1,cut=False,detail=1)
    railing(f.offset(.726,f.L-.161),6.619,.725,.581,'Iron',.179,1)
    pitch(f,14.659,9.212,3.61,'Roof','Stuart')
    pipework(f,7.811,2.34,14.71)
    v=Frame((-20.656,-14.452),(-49.91,-16.81))
    # Pale later infill steps up into Market Street. The western bays project slightly.
    for j,(l,r,n) in enumerate([(0,10.013,3),(10.013,16.392,2),(16.392,v.L,4)]):
        t=v.offset(l,r,.215 if j!=1 else -.083)
        foot=2.831+j*.671
        op=[]
        for i in range(n):
            a=t.L*(i+.5)/n
            for z,w,h in [(7.281,1.38,2.37),(11.267,1.347,2.385),(15.164,1.298,2.015)]:
                if j==2 and i<2:
                    for u in [-1,1]:op.append((a+.645*u,z,.991,h))
                else:op.append((a,z,w,h))
        pierce(t,op,6.64,19.119,'Silver' if j<2 else 'Pale',2,'Sash','Pallor',2,0)
        for i in range(n):
            a=t.offset(i*t.L/n,(i+1)*t.L/n);lobby(a,foot+i*.156,6.637,entry=False)
        ledge(t,10.796,'Sill',.101,.118)
        cornice(t,18.839,.574,.413,'Pallor',False)
        # Slated mansard with flat dormers
        slate_panel(t.p(0.,-1.353,22.038),t.p(t.L,-1.353,22.038),t.p(t.L,.075,19.139),t.p(0,.075,19.139),'Roof')
        t.b('Zinc',t.L/2,-1.328,22.065,t.L,.248,.169,ROOF)
        for i in range(n):dormer(t,t.L*(i+.5)/n,19.287,1.756,1.689,-.183,'Zinc','flat','Sash',1,1.64)
        pipework(t,.18,foot-.13,18.69)
        for x in [0,t.L]:pilaster(t,x,6.747,18.72,.372,.153,'Sill')
    infill([(-20.65,-15.924),(-49.812,-18.165),(-46.699,-42.671),(-30.376,-43.713),(-30.119,-30.217),(-20.173,-30.18)],5.,22.047,'Pale','Leaded')
    for i in range(8):
        x=-rng.uniform(24.,46.);y=-rng.uniform(18.77,29.1)
        box('Zinc',x,y,22.49,1.561,1.407,.857,0,ROOF)
        box('Silver',x,y,22.949,1.67,1.515,.136,0,ROOF)
    group(G+'/07  The Royal · Cockburn Street')
    edges=[(-1.127,-29.788),(-3.47,-25.816),(-5.522,-21.111),ps[0]]
    for i,(a,b)in enumerate(pairs(edges)):
        f=Frame(a,b)
        facade(f,6.428,19.082,'Stuart',[(7.398,1.139,2.215),(11.076,1.164,2.194),(14.817,1.184,2.006),(17.825,1.076,1.677,{'style':5})],2 if i<2 else 1,2,'Sash','Sill',1,1)
        for z in [10.606,14.217,17.271]:ledge(f,z,'Band',.137,.166)
        for j in range(2 if i<2 else 1):
            g=f.offset(j*f.L/2,(j+1)*f.L/2) if i<2 else f
            lobby(g,zside(*g.p(g.L*.5)),6.43)
        for x in [f.L*.25,f.L*.75] if i<2 else [f.L*.5]:
            f.b('Stuart',x,-.4,19.624,1.561,.881,1.311,ROOF)
            pediment(f,x,19.775,1.592,.68,'Band',.175,True)
        ledge(f,17.654,'Sill',.161,.155)
        pipework(f,.114,2.68,18.68)
        # The narrow back wynd clips this plan. Each slate face shares one ridge instead
        # of extending a complete pitched block normal to the crooked street.
        crest=[(-7.276,-25.801,22.956),(-7.148,-24.996,22.931),(-8.718,-21.138,22.604),(-9.723,-19.961,22.309)]
        slate_panel(crest[i],crest[i+1],f.p(f.L,.086,19.051),f.p(0,.086,19.051),'Blue slate')
        beam('Flashing',crest[i],crest[i+1],.163,.178,ROOF)
        beam('Leaded',f.p(.0,.072,19.096),crest[i],.108,.104,ROOF)
    for facet in [
            [(-20.317,-30.331,18.939),(-1.127,-29.877,18.939),crest[0],(-18.817,-25.248,22.605)],
            [crest[0],crest[1],crest[2],crest[3],(-19.427,-18.156,21.644),(-18.817,-25.248,22.605)],
            [crest[3],(-6.41,-17.651,19.064),(-19.427,-18.156,21.644)]]:
        face('Roof',facet,key=ROOF)
    beam('Leaded',crest[0],(-18.817,-25.248,22.605),.222,.191,ROOF)
    f=Frame((-20.284,-30.223),edges[0])
    facade(f,-.6,18.912,'Smoke',[(4.31,.997,1.479),(7.398,1.09,2.215),(11.076,1.09,2.194),(14.817,1.09,2.006)],6,1,panes=1)
    for z in [7.1,10.6,14.22,18.73]:ledge(f,z,'Band')
    for x in [1.549,9.318,17.345]:pipework(f,x,3.592,18.771)
    triangulated('Leaded',footprint(69907225,.183),14.389,key=ROOF)
    infill([(-20.98,-18.1),(-10.47,-20.28),(-6.776,-21.852),(-1.825,-29.634),(-20.836,-29.954)],12.767,19.09,'Smoke')
    for x,y in [(-5.772,-28.318),(-12.105,-24.606),(-14.56,-20.962)]:chimney(x,y,23.069,.16,1.94,.723,4.638,5,'Smoke')
    world.status()
