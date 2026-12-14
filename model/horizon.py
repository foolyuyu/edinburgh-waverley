"""Long-distance context from the three adjoining laser survey tiles.
Only roof and tree masses are inferred outside the walkable district.
"""
from crown import *
import land
from scipy.ndimage import gaussian_filter
from crossing import dome
far=np.load(ROOT/'survey/horizon.npz')
floors=gaussian_filter(far['terrain'],.64)
canopy=far['canopy']
ix,iy=map(float,far['origin'])
def height_at(x,y,top=False):
    field=canopy if top else floors
    return float(field[max(0,min(field.shape[0]-1,round((y-iy)/4.))),max(0,min(field.shape[1]-1,round((x-ix)/4.)))])
T='13  Beyond the valley'
def apron():
    from gate import cap
    group(T+'/01  Slopes of Calton Hill and Castle Rock')
    n=land.LIMIT
    def v(x,y):
        step=max(abs(x),abs(y))-n
        if step<=0:return x,y,land.elevation(x,y)
        h=height_at(x,y)
        if -11<y<124 and 348<x<525 and (y<82 or x<416):h=min(-8.342,h)
        return x,y,cap(x,y,h)
    for y in range(-568,792,8):
        for x in range(-704,1000,8):
            if -n<=x<n and -n<=y<n:continue
            if -704<=x<-368 and -232<=y<8:continue
            p=[v(x+u,y+w)for u,w in ((0,0),(8,0),(8,8),(0,8))]
            m='Woodland' if (x>478 and y>0 and y<357) or (x<-364 and y>-82 and y<184) else 'Weather'
            if x<-446 and -201<y<-40:m='Basalt'
            face(m,p,smooth=True,key='Lower slopes')
    # Pale blue atmospheric fall-off beyond the model is supplied by the environment, not a panorama.
    for a,b,c,d in [((-704,-568), (1000,-568), (2030,-1541),(-1864,-1541)),((1000,-568),(1000,792),(2030,1561),(2030,-1541)),((1000,792),(-704,792),(-1864,1561),(2030,1561)),((-704,792),(-704,-568),(-1864,-1541),(-1864,1561))]:
        q=[(v(*along(a,b,k/64)),xyz(along(d,c,k/64),-5.22+12.4*sin(.12*k)))for k in range(65)]
        for (u,w),(p,t) in pairs(q):
            face('Woodland',[u,w,t,p],smooth=True,key='Horizon')
def lots():
    group(T+'/02  Continuation of the Royal Mile')
    plots=json.loads((ROOT/'survey/wings.json').read_text())['ways']
    w=0
    for k,(ps,tags) in plots.items():
        i=int(k);p=Polygon(ps)
        if i in {279451603,43013024,279449796,303970698,42997995,42997996,42997997}:continue
        if not p.is_valid:continue
        g=orient(p.simplify(1.01))
        x,y=g.centroid.coords[0]
        if 185<x<448 and 0<y<145:continue
        if t:=tags.get('building'):
            if t in ['train_station','garage','garages','service']:continue
        low=height_at(x,y)
        pts=polyps(g)
        if len(pts)<3: continue
        samples=[height_at(*along(a,(x,y),.281),True)for a in pts]+[height_at(x,y,True)]*2
        top=float(np.percentile(samples,67))
        if top<low+6.8 or top>low+49:top=low+rng.uniform(13.182,24.6)
        e=top-rng.uniform(1.372,3.413)
        m=rng.choice(['North','Stuart','Whinstone','Royal','Smoke','Pale','Silver','Ashlar'])
        if w%24==0:layer('Distant tenements %02d'%(w//24+1))
        l=world.default
        for a,b in cycle(pts):
            if dist(a,b)<.11:continue
            f=Frame(a,b);L=f.L
            f.pane(m,0,L,min(low-11.,height_at(*a)-4.,height_at(*b)-4.),e,0,l)
            q=f.p(L*.5,8.)
            if L<3.01 or hypot(*q)>hypot(*f.p(L*.5)):continue
            f.b('Band',L*.5,.047,e-.215,L,.31,.274,l)
            count=max(1,min(16,round(L/rng.uniform(3.021,4.054))))
            trim=rng.choice(['Sash B','Sill','Royal'])
            for j in range(count):
                u=L*(j+.5)/count
                for z in np.arange(e-2.737,low,-3.574):
                    f.pane(trim,u-.764,u+.764,z-.134,z+1.927,.031,l)
                    f.pane(wglass(.05),u-.647,u+.647,z,z+1.817,.094,l)
                    if abs(x)<354:f.pane(trim,u-.649,u+.649,z+.871,z+.973,.141,l)
        triangulated('Roof',g,e+.01,l)
        a,b=max(cycle(pts),key=lambda ab:dist(*ab))
        f=Frame(a,b)
        if g.area>68:
            dep=min(16.5,g.area/f.L)
            pitch(f,e,dep,top-e+.879,'Roof',m,i%3==0,k=l)
            for u in np.arange(.611,f.L,8.751):
                a,b=f.p(u,-dep*.532)
                box('Smoke',a,b,top,1.675,.753,5.37,f.a+pi*.5,l)
                box('Band',a,b,top+2.64,1.814,1.052,.28,f.a+pi*.5,l)
        w+=1
    world.prop['Outer roof studies']=w
    # Distant backlands from sampled roof medians in areas outside the OSM cut; no identical horizon strip.
    group(T+'/03  Distant roof masses')
    for y in range(-456,681,18):
        for x in range(-600,954,18):
            if -472<x<456 and -273<y<318:continue
            if -419<x<-28 and -518<y<-272:continue
            if y<256 and x<-391 and y>-225:continue
            if 360<x<818 and 74<y<368:continue
            if -27<y<142 and x>230:continue
            h=height_at(x,y,True);z=height_at(x,y)
            if h-z<9 or rng.random()<.18:continue
            span=rng.uniform(13.721,29.23);a=rng.uniform(-.259,.281)
            box(rng.choice(['Smoke','Stuart','North','Royal','Silver']),x,y,(z+h)*.5-2.5,span,14.337,h-z+3.071,a,WALL)
            t=frame_at(x+6.976*sin(a),y-6.976*cos(a),a,span)
            peak=rng.uniform(1.428,3.183)
            pitch(t,h-.987,14.079,peak,'Roof','Silver',True)
            # Distant lights break up the valley wall in the high-angle shots. Only
            # the inward-facing side of each block receives the extra detail.
            if hypot(x,y)>657:continue
            for v in [frame_at(x+side*7.181*sin(a),y-side*7.181*cos(a),a+(0 if side==1 else pi),span) for side in (1,-1)]+[
                    frame_at(x+.501*span*side*cos(a),y+.501*span*side*sin(a),a+side*pi*.5,14.333)for side in (1,-1)]:
                if hypot(*v.p(v.L*.5,9.))>hypot(*v.p(v.L*.5)):continue
                v.pane('Band',0,v.L,h-1.494,h-.947,.026,TRIM)
                count=round(v.L/3.286)
                for j in range(count):
                    u=(j+.5)*v.L/count
                    for k,base in enumerate(np.arange(h-3.72,max(z,h-24),-3.76)):
                        v.pane(['Pane grey','Pane grey','Coal','Pane grey','Smoke'][(j*3+x+y+k)%5],u-.737,u+.737,base,base+1.984,.042,GLASS)
            for u in (.216,.787):
                px,py=t.p(u*span,-6.713)
                box('Whinstone',px,py,h+peak-.169,1.476,.998,3.36,a,CHIM)
                box('Sill',px,py,h+peak+1.406,1.592,1.074,.313,a,CHIM)
def backdrop():
    group(T+'/04  Calton Hill')
    x,y=628.31,232.48
    spindle('Whinstone',x,y,[(40.3,6.237),(49.334,6.672),(50.013,6.399),(51.698,4.912),(52.29,4.739),(69.42,3.746),(70.554,4.814),(71.822,4.883),(72.614,3.631),(76.983,3.527),(77.573,3.821)],16,key=WALL)
    for j in range(14):
        a=j*tau/14.
        f=frame_at(x+4.157*sin(a),y-4.157*cos(a),a,2.1)
        for h in (53.263,58.311,63.36,68.082):
            f.pane('Cavity',.694,1.411,h,h+1.033,.377,GLASS)
        f.b('Band',1.01,-.295,77.928,.873,.911,1.013,TRIM)
    tube('White rail',(x,y,77.188),(x,y,81.341),.181,8,key=ORN)
    ball('White rail',(x,y,79.635),.593,10,ORN)
    # National Monument, open colonnade
    t=Frame((677.,278.013),(686.53,243.21))
    t.b('Royal',t.L*.5,-4.624,45.832,t.L+2.618,10.416,2.927,WALL)
    for k in range(10):
        u=t.L*k/9.
        for d in ([0.,-4.43,-8.849]if k in [0,9]else [0.]):
            spindle('Royal',*t.p(u,d),[(47.156,1.31),(47.524,1.218),(56.33,.908),(56.66,1.293)],10,key=WALL)
            t.b('Dressed',u,d,56.779,2.723,2.721,.417,TRIM)
    t.b('Royal',t.L*.5,0.,57.968,t.L+2.793,2.914,2.151,TRIM)
    for x,y,z,r in [(547.,294.,49.23,5.762),(593.,317.,51.414,5.354),(609.,281.,48.217,4.229)]:
        spindle('Pallor',x,y,[(z-13.,r),(z,r)],14,key=WALL)
        dome((x,y),z,r*1.12,r*.843,'Copper')
    group(T+'/05  Castle Rock')
    for j,(x,y,w,d,e,h,a) in enumerate([(-577.,-128.,26.53,54.94,83.14,7.,.17),(-599.,-166.,38.,17.97,76.,8.13,-.046),(-555.,-170.,22.421,42.066,80.716,6.6,.288),(-609.,-92.83,48.746,15.5,72.6,6.45,.461),(-672.4,-115.3,32.421,63.441,75.63,7.21,-.51),(-522.,-125.,24.189,14.286,63.148,4.642,.04)]):
        box('Stuart',x,y,(e+32.)*.5,w,d,e-32.,a,WALL)
        for q in (-1,1):
            t=frame_at(x+q*w*.5*cos(a),y+q*w*.5*sin(a),a+q*pi*.5,d)
            for u in np.arange(1.648,d-1.33,3.594):
                for z in np.arange(e-3.4,e-17.,-3.687):
                    t.pane('Coal',u-.536,u+.532,z,z+1.682,.015,GLASS)
            if q==1:pitch(t,e,w,h,'Roof','Whinstone',False)
        for u in np.arange(2.4,d,11.246):
            box('Smoke',*t.p(u,-w*.5),e+h,1.815,1.121,4.854,a,CHIM)
    p=[(-512.,-153.),(-548.,-113.),(-560.,-82.),(-595.,-76.),(-636.,-65.),(-681.,-81.),(-705.,-136.),(-666.,-185.)]
    for a,b in pairs(p):
        f=Frame(a,b);L=f.L;top=min(71.701,height_at(*f.p(L*.5,-9.),True)+3.629)
        f.b('Whinstone',L*.5,-1.375,(top+13.)*.5,L+.75,3.916,top-13.,WALL)
        for u in np.arange(.027,L,2.39):f.b('Smoke',u,.11,top+.362,1.31,1.471,.966,WALL)
    world.status()
def build():
    rng.seed(1772);apron();lots();backdrop()
