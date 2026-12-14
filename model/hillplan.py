"""Control for the north and south forks of the Lawnmarket.

Ground and upper returns are separate. At the castle entrance the public
LiDAR has ground returns on the bottom of the ditch and on the deck of
the bridge. Only the selected deck samples inform the pedestrian surface.
"""
from siteplan import *
from bowplan import quick,upper,uz
hs=json.loads((ROOT/'survey/hill.json').read_text())
hw={int(k):v for k,v in hs['ways'].items()}
cloud=np.load(ROOT/'survey/hill.npz')
lo,hi=cloud['low'],cloud['top']
def survey_z(x,y,top=False):
    scale=4 if top else 2
    return float(map_coordinates(hi if top else lo,[[(y+235)*scale],[(x+750)*scale]],order=1,mode='nearest')[0])
def outline(i):
    return [tuple(p)for p in hw[abs(i)][0]][::1 if i>0 else -1]
def parcel(i,tol=.14):
    return orient(Polygon(outline(i)).buffer(0).simplify(tol))
def edges(i,tol=.14):
    return [Frame(a,b)for a,b in cycle(polyps(parcel(i,tol))) if dist(a,b)>.002]
def line(ids,drop=None):
    ps=[]
    for i in ids:
        raw=outline(i)
        if ps:assert dist(ps[-1],raw[0])<.01
        ps.extend(raw[1:]if ps else raw)
    if drop:ps=ps[:drop]
    a=Alignment(section(ps,.296))
    z=[(a.line.project(Point(p)),survey_z(*p))for p in ps]
    assert all(np.isfinite(v)for s,v in z)
    a.profile=smooth(z,.135)
    return a
hill=line([4000970])
john=line([23046488,1445819969,463491072],44)
ramsay=line([-1451393084,-4326606])
hp=quick(hill,(-386,-182,-224,-118))
jp=quick(john,(-710,-239,-224,-125))
rp=quick(ramsay,(-356,-161,-296,-61))
# Surface controls at the broad parade and the crown of the road.
espl=parcel(4301286,.088)
centre=Frame((-366.82,-140.95),(-489.53,-135.32))
plate=smooth([(-526.,53.18),(-518.,52.341),(-513.,51.989),(-506.,51.321),(-501.,50.848),(-493.,50.03),
              (-490.,49.756),(-480.,48.927),(-470.,48.261),(-460.,47.705),(-450.,47.135),(-440.,46.617),
              (-430.,46.034),(-420.,45.503),(-410.,44.951),(-400.,44.413),(-390.,43.883),(-380.,43.264),
              (-370.,42.435),(-366.8,42.12),(-361.,41.663)],.257)
def parade(x,y):
    d=y+138.42+.032*(x+413.)
    return sample(plate,x)-.000513*min(33.,abs(d))**2
def castlehill(x,y):
    s,d=hp(x,y)
    z=hill.elevation(s)-.011*min(abs(d),3.911)
    z=lerp(z,parade(x,y),smoothstep((-x-360.54)/7.02))
    return lerp(zroad(x,y),z,smoothstep((-x-240.132)/6.927))
def johnston(x,y):
    s,d=jp(x,y)
    z=john.elevation(s)-.013*min(abs(d),4.218)
    return lerp(33.574,z,smoothstep((s-1.1)/3.98))
def lanez(x,y):
    s,d=rp(x,y)
    return lerp(castlehill(x,y),ramsay.elevation(s)-.013*min(3.1,abs(d)),smoothstep((s-3.457)/6.898))
def fork(x,y):
    if -336.48<x< -309.93 and y>-144.7:return lanez(x,y)
    if x< -364.4 and y> -169.4:return parade(x,y)
    if x>=-241.93 and y< -150 and x> -237.26:
        d=smoothstep((-x-233.971)/3.191)
        return lerp(uz(x,y),johnston(x,y),d)
    if y< -174.49:return johnston(x,y)
    if x< -264 and y< -149.1:
        return lerp(castlehill(x,y),johnston(x,y),smoothstep((-hp(x,y)[1]-8.82)/12.23))
    if y> -149.15:return castlehill(x,y)
    q=lerp(castlehill(x,y),johnston(x,y),smoothstep((-y-149.286)/4.614))
    # Walk beside the churchyard. The gap in the east rail sits above the road.
    r=smoothstep((-x-244.781)/7.281)*smoothstep((x+263.352)/9.294)
    h=smoothstep((y+171.411)/8.722)*smoothstep((-y-151.028)/6.22)
    return lerp(q,33.683,r*h)
# The three strips converge at exactly the existing road and Upper Bow cut.
west_cut=extent(-390.,-166.,-233.74,-106.)
west_foot=unary_union([hill.line.buffer(12.92),john.line.buffer(10.938),
                        ramsay.line.buffer(6.337),extent(-271.,-174.,-233.74,-135.63),
                        extent(-254.717,-151.551,-233.74,-130.462)])
west_foot=west_foot.difference(extent(-234.,-180.,-223.,-156.9))
west_foot=west_foot.difference(extent(-233.74,-186.,0.,2.))
west_foot=west_foot.difference(extent(-491.,-170.,-364.831,-96.))
highway=hill.line.buffer(3.319,quad_segs=10)
slow=john.line.buffer(4.112,quad_segs=8)
side_street=ramsay.line.buffer(2.357,quad_segs=6)
crossings=unary_union([highway,slow,side_street,upper.line.buffer(2.331,quad_segs=4),
               high.line.buffer(4.25)]).buffer(1.516,quad_segs=10).buffer(-1.516,quad_segs=10).simplify(.023)
carriage=crossings.intersection(extent(-694.,-250.,-233.74,0.)).difference(extent(-452.,-169.,-364.84,-120.))
west_foot=west_foot.union(extent(-252.,-161.8,-233.74,-136.4))
winter=west_foot.union(carriage)
# For the broad southern arc the carriage and footway are separated by a
# retaining wall. Market stalls and the gallery underneath remain on their
# own grade in bowplan.
perimeter=winter.buffer(2.629)
sh.prepare(perimeter)
def lower(x,y,z):
    if -367.8>x>-493.28 and -171.21<y< -105.721:
        z=min(z,parade(x,y)-.599)
    if -513.3<x< -491.116 and -159.<y< -118.:
        z=min(z,43.421+.058*(y+134.))
    if -518.26<x< -512. and -138.6<y< -129.8:z=min(z,parade(x,y)-.383)
    if sh.contains_xy(perimeter,x,y):
        z=min(z,fork(x,y)-.542)
    if -269.917<x<-249.36 and -172.<y<-151.1:
        z=min(z,33.284)
    return z
def earthworks(xx,yy,z):
    m=(xx< -231.11)&(yy>-233.)&(yy<-61.)
    m &= sh.contains_xy(perimeter,xx,yy) | ((xx< -364.) & (yy< -109.) & (yy> -173.))
    z[m]=np.asarray([lower(float(x),float(y),float(h))for x,y,h in zip(xx[m],yy[m],z[m])])
if __name__=='__main__':
    for a in (hill,john,ramsay):
        print('length',round(a.L,2),a.ps[0],a.ps[-1],a.profile[0],a.profile[-1])
