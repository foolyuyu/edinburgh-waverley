"""Second lines of tenements, New Town, back courts and gables on the measured perimeters."""
from crown import *
import land,rows,mile,warnings
from shapely.strtree import STRtree
from shapely.ops import nearest_points
T='09  The surrounding city'
# First-line architecture has bespoke builders. Suppress OSM building parts and roof overlaps.
first={69907225,288924186,288813516,69907228,70870588,26564164,42407060,42400728,
    5208866,377738789,70826503,70826505,70826506,70826507,225997712,70084894,70084903,
    -1113940,-14213049,313744197,39044819,26564169,616305960,70836441,164545444,42997989,
    288924177,322203138,226874677,289421059,289524987,1251687149}
first.update(p[0] for p in rows.north+rows.south+rows.pubs)
# reliable eaves and ridge sections measured independently of the local median, with material overrides
section_heights={
 288813522:(41.351,45.774,'Smoke'),288813521:(42.692,46.51,'Silver'),
 288813520:(21.568,25.214,'Whinstone'),289421057:(21.24,23.779,'Dressed'),
 288813519:(42.449,46.961,'Whinstone'),288813518:(45.44,49.184,'Royal'),
 69907224:(47.837,51.41,'Stuart'),69907227:(42.26,46.3,'Royal'),
 288813524:(45.794,49.96,'Silver'),290007462:(39.86,42.364,'Stuart'),
 69907223:(43.691,47.039,'Smoke'),70870585:(44.743,48.255,'Ashlar'),
 70870587:(25.819,29.839,'Silver'),288924184:(39.774,42.449,'Stuart'),
 70870593:(39.039,43.09,'Royal'),288924185:(38.603,42.154,'Stuart'),
 70870586:(39.708,43.401,'Silver'),70870592:(39.282,42.718,'Ashlar'),
 42402002:(36.257,40.362,'Silver'),291358175:(33.275,37.336,'Stuart'),
 291358177:(37.375,41.102,'Whinstone'),290684078:(40.366,44.961,'Royal'),
 42438191:(39.627,43.021,'Smoke'),42438192:(38.767,42.4,'Stuart'),
 42438193:(38.548,43.101,'Whinstone'),290709849:(38.716,42.545,'Dressed'),
 290709847:(38.227,41.808,'Stuart'),289728725:(30.451,34.866,'Smoke'),
 70881220:(36.94,41.71,'Royal'),294344731:(37.674,42.814,'North'),
 289766259:(39.718,43.569,'Ashlar'),-306239:(37.512,42.783,'Whinstone'),
 42407061:(42.684,46.42,'Ashlar'),5182746:(14.391,18.683,'Royal'),
 5182745:(14.226,17.138,'Royal'),62065007:(26.811,31.997,'Silver')}
@lru_cache(None)
def parcels():
    lots={}
    for i,(p,t) in ways.items():
        if t.get('building') in (None,'no','roof','kiosk','construction','carport','hut') or len(p)<4:continue
        if max(abs(p[0][0]),abs(p[0][1]))>401:continue
        try:g=footprint(i,.28 if i in mile.trades or i in section_heights else .61)
        except (ValueError,AttributeError):continue
        if g.geom_type!='Polygon' or g.is_empty or g.area<13:continue
        if max(map(abs,g.bounds))>415 and i not in first:continue
        if i in first:lots[i]=(g,0.,0.,0.,'');continue
        x,y=g.centroid.coords[0]
        if y>132 and abs(x+72)<15:continue
        if g.area>7500 or not g.is_valid:continue
        with warnings.catch_warnings():
            warnings.simplefilter('ignore',RuntimeWarning)
            low,base,med,pk=bounds(i)
        r=random.Random(i)
        if i in section_heights:e,roof,mat=section_heights[i]
        elif y>=208:
            base=land.zp(x);low=base-.71
            floors=t.get('building:levels','')
            h=int(floors) if floors.isdigit() else r.choice([4,5,5,6])
            if y<267 and 4<med-base<42:e=med-1.44
            else:e=base+h*r.uniform(3.21,3.91)
            e=clamp(e,base+9.67,base+28.23)
            roof=e+r.choice([.24,1.61,2.81,3.21,4.38])
            mat=r.choice(['NewTown','Silver','North','Pale','Royal'])
        else:
            if not np.isfinite(low) or abs(x)>270 or abs(y)>270:low=base=land.elevation(x,y)
            if med-base<3.35 or med-base>48 or not np.isfinite(med) or (y<-239. and med==0):
                med=base+r.uniform(12.6,21.331);pk=med+1.77
            e=max(base+3.08,med-r.uniform(1.039,2.529))
            roof=clamp(pk-.31,e+1.258,e+5.131)
            mat=r.choice(['Whinstone','Silver','Smoke','Ashlar','Stuart','Royal','Stuart','Whinstone','Sand'])
        if i in mile.trades:low=min(low,zhigh(x)-1.7)
        lots[i]=(g,low,e,roof,mat)
    return lots
def roofs(i,g,edge,e,pk,mat,near):
    # Fit a ridge inside the building rather than extending a box across a neighbouring close.
    w=edge.L; depth=g.area/w
    rectangle=g.minimum_rotated_rectangle
    boxy=g.area/rectangle.area
    r=pk-e
    sl=rng.choice(['Roof','Blue slate','Roof','Roof'])
    if r<=1.1:sl='Zinc'
    triangulated(sl,g,e-.016,ROOF)
    mid=g.representative_point().coords[0]
    if boxy>.90 and depth<32. and abs(g.area-depth*w)<1 and w*depth>.864*rectangle.area and g.buffer(1.65).contains(Point(edge.p(w*.5,-depth*.91))):
        pitch(edge,e,depth,r,sl,mat,i%3!=0 or depth>16.,eave=.135)
    elif r>1.11:
        z=0
        # Hip plates meet along a clipped inward offset of the surveyed roof edge.
        inset=clamp(min(depth,w)*.31,1.841,4.554)
        q=0;ridge=Polygon()
        for _ in range(6):
            ridge=g.buffer(-inset,join_style='mitre',mitre_limit=1.75)
            if not ridge.is_empty and ridge.area>.028*g.area:break
            inset*=.696
        if not ridge.is_empty:
            for p in segments(ridge):
                triangulated(sl,p,pk,key=ROOF)
                for a,b in cycle(polyps(p)):
                    if dist(a,b)>.59:beam('Leaded',xyz(a,pk),xyz(b,pk),.145,.124,ROOF)
            surface=g.difference(ridge)
            def crown(x,y):
                return e if g.exterior.distance(Point(x,y))<.156 else pk
            triangulated(sl,surface,crown,key=ROOF)
        else:triangulated('Leaded',g,e+.021,key=ROOF)
    elif r>.05:
        for t in segments(g.buffer(-.72,join_style='mitre')):
            slab('Leaded',polyps(t),e-.13,pk,ROOF)
    if g.area<35:return
    if r<=1.11:
        box('Zinc',*mid,pk+.442,2.366,2.323,.892,edge.a,ROOF);return
    # Wall flues, typically gable-to-gable. Rich pot profiles on skyline lots.
    n=max(1,min(8,1+round(w/10.8)))
    inside=g.buffer(-.493,join_style='mitre')
    for j in range(n):
        u=lerp(.706,w-.782,j/(n-1)) if n>1 else w*.5
        a,b=edge.p(u,-min(7.2,depth*rng.uniform(.398,.572)))
        if not g.contains(Point(a,b)):
            if inside.is_empty:continue
            a,b=nearest_points(inside,Point(a,b))[0].coords[0]
        width=rng.uniform(1.542,2.901)
        top=pk+rng.uniform(.072,1.842)
        if near or g.area>280.:chimney(a,b,top,edge.a+pi*.5,width,.816,top-e+.29,rng.choice([3,4,5,6]),mat,1 if near==2 else 0)
        else:
            box(mat,a,b,(e+top)*.5,width,.718,top-e,edge.a+pi*.5,CHIM)
            box('Band',a,b,top-.153,width+.205,.891,.266,edge.a+pi*.5,CHIM)
            for k in range(4):
                p=along((a+edge.v*width*.37,b-edge.u*width*.37),(a-edge.v*width*.37,b+edge.u*width*.37),k/3.)
                box('Pot',*p,top+.206,.233,.238,.545,edge.a,CHIM)
def plain(t,e,bottom,foot,mat,i,near,hidden,front=False):
    # A wall that coincides with a party wall remains closed below the neighbour's roof.
    n=max(1,round(t.L/rng.uniform(2.781,3.616)))
    x,y=t.p(t.L*.5)
    e0=bottom
    if i in mile.pend:e0=30.923
    if t.L<1.94 or e-max(foot,hidden)<2.62:
        t.pane(mat,0,t.L,e0,e,.0,WALL)
        return
    if (abs(x)<80 and -114<y<-53 and near) and i in (288813520,288813519,289421057):foot=max(foot,10.)
    alt=rng.choice(['Sill','Band','Sill','Pallor'])
    trim=rng.choice(['Sash B','Sash','Sash','Sash B','Sash dark'])
    if i in (288813522,69907224,288813518):trim='Sash'
    stores=max(1,min(10,round((e-foot)/3.529)))
    step=clamp((e-foot-.011)/stores,2.83,4.22)
    width=min(t.L/n*.563,rng.uniform(.958,1.274))
    row=[(e-(j+.811)*step,width,min(2.234,step*.54)*(.904 if j==0 else 1.)) for j in range(stores) if e-step*(j+.865)>max(e0,foot-.154,hidden-.455)]
    detail=1 if (near==2 and (front or i in (288813522,288813520,288813519,288813518,69907224,289421057))) else 0
    pair=near and n>3 and t.L/n>=3.314 and i%4==1
    panes=2 if i%4==0 or near==2 else 1
    facade(t,e0,e,mat,row,n,detail,trim,alt,1 if i%3==0 else 0,panes,.08,pair)
    ledge(t,e-.165,alt,.172,.259,style=1 if near else 0)
    if front and near:
        for j in range(2,len(row),2):
            ledge(t,row[j][0]-.222,alt,.125,.137)
        if near==2:pipework(t,.174,max(e0,foot),e-.166)
        if i in (288813522,288813518,69907224,69907227):
            for j in range(n):
                u=(j+.5)*t.L/n
                if i==288813522 and j in [0,n-1]:
                    gable(t,u,e-.161,t.L/n*1.024,3.718,mat,.342,'peak',.208,alt,True,True)
                else:dormer(t,u,e-.174,1.434,1.452,-.621,'Zinc','flat','Sash')
            if i==288813522:
                for h in range(1,min(4,len(row))):ledge(t,row[h][0]-.241,'Band',.123,.17)
                for u in [.363,t.L-.357]:
                    chimney(*t.p(u,-1.317),e+5.381,t.a+pi*.5,2.211,.87,6.139,5,'Stuart')
        elif t.L>4.1 and i%11==3 and t.L<22:
            gable(t,t.L*.5,e-.12,min(t.L*.946,6.93),4.221,mat,.363,'step',.148,alt,True,True)
        elif n>2:
            for j in range(i%3,n,2):
                dormer(t,(j+.5)*t.L/n,e-.022,1.47,1.24,-1.149,'Zinc','flat','Sash B',0)
        if i in (69907224,288813518) and t.L>9.47:
            for q in (1,3):
                oriel(t,t.L*q/4.,32.23,e-2.49,2.312,.811,'Band','Iron',3,False,2)
    elif t.L>5.11 and front and i%2==0:
        for u in np.arange(1.7,t.L-.55,5.415):
            t.b('Leaded',u,-1.62,e+.571,1.53,2.411,1.738,ROOF)
            window(t.offset(0,t.L,-.402),u,e+.094,1.,1.176,'Sash',alt,1,0,0,False)
def make(rebuilt=()):
    import newtown
    rng.seed(1794)
    graph=parcels();ids=list(graph)
    tree=STRtree([graph[k][0] for k in ids])
    for j,i in enumerate(ids):
        if i in first or i in [62065007,-963741,42407061]:continue
        g,low,e,pk,mat=graph[i]
        x,y=g.centroid.coords[0];tag=ways[i][1]
        if y>210:zone=T+'/04  Princes Street'
        elif i in mile.trades:zone=mile.H+'/04  Tenements'
        elif x<-85:zone=T+'/01  The Mound and Lawnmarket'
        elif y<-145:zone=T+'/02  Parliament Square'
        elif x>154:zone=T+'/05  North Bridge'
        elif x<-27:zone=T+'/03  Old Fishmarket Close and the ridge'
        else:zone=T+'/06  Courts and backlands'
        if i in mile.pend:mile.undercroft(i,g)
        name=tag.get('name','') or tag.get('addr:housenumber','')+' '+tag.get('addr:street','')
        if i in mile.trades:name=' '.join(mile.trades[i][0][0].split())
        ntext,nlight,ninstance=len(world.text),len(world.lights),len(world.dupes)
        group(zone+'/'+str(i)+'  '+(name.strip() or 'Plot').replace('/',' · '))
        near=2 if (i in mile.trades or -82<x<34 and -142<y<-20 or 72<x<158 and -111<y< -20) else 1 if (-155<x<206 and -171<y<-6 or y>180 and y<253 and abs(x)<165) else 0
        start=min(low,land.elevation(x,y),e-3.)
        if y>198:start=min(land.zp(x),e-6.03)
        ps=polyps(g)
        ranked=[]
        for a,b in cycle(ps):
            if dist(a,b)<.021:continue
            t=Frame(a,b);c,d=t.p(t.L*.5)
            foot=land.elevation(c,d)+.15
            if y>204:foot=land.zp(x)+.119
            if abs(y-land.yp(x))<45:foot=land.zp(x)+.133
            if abs(yhigh(c)-d)<17.369:foot=zhigh(c)+.079
            if abs(ymarket(c)-d)<14.216:foot=zmarket(c)+.09
            foot=clamp(foot,start-3.,e-1.91)
            high=mile.highface(i,t)
            front=(y<0 and t.u<-.641) or (y>154 and t.u>.641)
            hidden=-15.
            probe=Point(t.p(t.L*.5,.514))
            for ix in tree.query(probe,predicate='within'):
                k=ids[ix]
                if k==i:continue
                height=graph[k][2]
                if k in first:height=17.3 if y>-69 else 31.
                hidden=max(hidden,height)
            # Site-specific range over Cook's Close is higher on the Mile than it is on the north slope.
            ranked.append(((2.7 if high else 1.12 if front else 1.)*t.L,t))
            if newtown.streetfront(i,t,e,mat):continue
            if high:
                mile.ridge_face(i,t,e,mat,y>-143)
            else:
                bottom=min(start-6.331,foot-5.715,7.91 if y<195 else 1.79)
                plain(t,e,bottom,foot,mat,i,near,hidden,front)
        if not ranked:continue
        f=max(ranked,key=lambda a:a[0])[1]
        roofs(i,g,f,e,pk,mat,near)
        if i in rebuilt:
            # Preserve the random choices of the previously fitted streets while
            # replacing this packet with a surveyed, through-cut street front.
            world.active.clear()
            del world.text[ntext:]
            del world.lights[nlight:]
            del world.dupes[ninstance:]
    world.prop['Registered sites']=len(graph)
    world.status()
if __name__=='__main__':
    world.start();land.field();make();mile.mile_details();world.done()
