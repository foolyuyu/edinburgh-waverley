"""The section west of Parliament Square. Keep separate levels at the vaulted terraces.

The local survey is in the coordinate system of siteplan. A point directly above the
same X/Y can be a shop threshold, a stair, or the walking surface of the upper terrace.
"""
from siteplan import *
from shapely.ops import nearest_points
from shapely.geometry import MultiPolygon
survey=json.loads((ROOT/'survey/bow.json').read_text())
sw={int(k):v for k,v in survey['ways'].items()}
cloud=np.load(ROOT/'survey/bow.npz')
bottom=cloud['low'];surface=cloud['top']
def laser(x,y,top=False):
    return float(map_coordinates(surface if top else bottom,
        [[(y+329)*(4 if top else 2)],[(x+371)*(4 if top else 2)]],order=1,mode='nearest')[0])
def locrow(k):return [tuple(v)for v in sw[abs(k)][0]][::1 if k>0 else -1]
def connected(ids):
    result=[]
    for k in ids:
        q=locrow(k)
        if result:assert dist(result[-1],q[0])<.065,(k,result[-1],q[0])
        result.extend(q[1:] if result else q)
    return result
# Keep each front independent of the triangulation of the main site.
def plot(i,tol=.11):
    g=Polygon(sw[i][0]).buffer(0).simplify(tol)
    return orient(g,sign=1.)
def measured(i):
    coords=polyps(plot(i))
    return [Frame(a,b)for a,b in cycle(coords)]
def alignment(ids,step=.33,endpoints=None):
    pts=connected(ids)
    a=Alignment(section(pts,step))
    z=[]
    for j,p in enumerate(pts):
        zz=laser(*p)
        if endpoints and j in endpoints:zz=endpoints[j]
        assert np.isfinite(zz)
        z.append((a.line.project(Point(p)),zz))
    a.profile=smooth(z,.18)
    return a
# Victoria Street, then the West Bow, from the east towards the Grassmarket.
bow=alignment([-231668414,-416314343,-3987824,-886166923],.261)
upper=alignment([4000969],.245)
# Bank Street is continued across the ridge into George IV Bridge.
g4=alignment([-3908324,-3908327,-783303694],.334)
def g4x(y):return sample([(v,u)for u,v in g4.ps[::-1]],y)
def gz(x,y):
    z=sample([(-353.,24.481),(-316.,24.669),(-288.,24.907),(-275.,25.091),(-263.,25.227),(-242.,25.578),(-225.4,25.965),
              (-212.3,26.431),(-209.1,26.522),(-181.,27.733),(-150.6,29.196),(-137.1,29.915),(-120.8,29.324),
              (-92.,27.293),(-78.,26.321),(-71.6,25.917),(-55.,25.481)],y)
    z-=.009*min(6.814,abs(x-g4x(y)))
    return lerp(southz(x,y),z,smoothstep((abs(y-yhigh(x))-6.2)/13.88))
# A dense inverse coordinate table avoids a spatial index query for every corner of a sett.
def quick(a,bb):
    x0,y0,x1,y1=bb
    gy,gx=np.mgrid[y0:y1+1,x0:x1+1]
    ids=a.tree.query(np.stack([gx,gy],axis=-1))[1].tolist()
    proj=[(cos(h),sin(h))for h in a.angles]+[(cos(a.angles[-1]),sin(a.angles[-1]))]
    def lookup(x,y):
        i=ids[min(y1-y0,max(0,round(y)-y0))][min(x1-x0,max(0,round(x)-x0))]
        px,py=a.ps[i];u,v=proj[i]
        return a.lengths[i]+(x-px)*u+(y-py)*v,(x-px)*v-(y-py)*u
    return lookup
vp=quick(bow,(-313,-311,-85,-165))
up=quick(upper,(-281,-216,-190,-121))
def vz(x,y):
    l,d=vp(x,y)
    z=bow.elevation(l)-.0126*min(abs(d),4.42)
    h=smoothstep((x+137.5)/12.5)
    if h>0:z=lerp(z,gz(x,y),h)
    return z
def uz(x,y):
    l,d=up(x,y)
    z=upper.elevation(l)-.012*min(abs(d),3.04)
    z=lerp(southz(x,y),z,smoothstep((l-2.8)/12.2))
    return lerp(z,27.958,smoothstep((l-40.43)/6.1))
def courtz(x,y):
    rise=zhigh(x)+.079
    z=sample([(-128.,31.75),(-124.,31.966),(-115.,30.901),(-109.9,30.822),(-105.,30.156),
              (-99.,29.172),(-94.,28.792),(-84.,27.749),(-80.,26.791)],y)
    e=smoothstep((x+172.)/20.)
    other=sample([(-126,30.852),(-123.2,30.903),(-111.,29.986),(-101.,29.19),(-84.,27.956)],y)
    return lerp(rise,lerp(z,other,e),smoothstep((y+129.94)/6.4))
def terracez(x,y=0.):
    # Three large phases of the retaining wall. The road has almost ten metres of fall beneath it.
    return sample([(-318,25.36),(-307.,25.641),(-293.,26.49),(-275.,27.516),(-269.8,27.727),
                   (-247.,27.695),(-226.,27.467),(-212.,27.354),(-204.,27.469),(-187.,27.801),
                   (-175.,27.792),(-163.,27.708),(-151.,27.147),(-140.,26.691),(-127.,26.548),(-116.,26.532)],x)
def bfoot(x,y):
    return vz(x,y)+.148
# Field survey of the two edges of the walk on the shop roofs. Both run west to east.
fa=[(-304.8,-218.91),(-284.72,-217.918),(-273.139,-215.704),(-269.61,-217.201),
    (-267.52,-213.218),(-266.06,-211.27),(-264.36,-209.836),(-262.506,-208.843),
    (-258.6,-207.42),(-248.228,-204.559),(-238.132,-201.817),(-222.894,-198.176),
    (-211.452,-195.754),(-205.922,-195.237),(-203.734,-195.026),(-191.201,-194.418),
    (-184.826,-194.673),(-179.189,-195.511),(-171.991,-197.157),(-165.408,-199.337),
    (-155.744,-203.611),(-151.274,-206.638),(-140.468,-214.55),(-139.16,-215.18),
    (-137.73,-215.4),(-127.169,-214.828)]
rear=[(-305.80,-214.46),(-285.39,-213.25),(-272.02,-212.46),(-270.61,-211.90),(-267.53,-207.81),
      (-266.25,-206.82),(-262.2,-204.99),(-248.29,-200.94),(-238.89,-198.38),(-214.79,-192.56),
      (-212.97,-190.31),(-206.23,-189.67),(-205.76,-191.718),(-204.14,-191.71),
      (-191.34,-190.92),(-179.52,-191.78),(-175.85,-192.43),(-171.15,-193.51),(-164.8,-195.50),
      (-158.89,-197.96),(-149.09,-203.43),(-138.52,-211.08),(-137.65,-211.41),(-135.66,-211.44),(-127.36,-210.66)]
deck=Polygon(fa+rear[::-1]).buffer(0)
# The lower stair passes under the pavement, turns west, and then back north.
turns=[
    ((-204.78,-195.088),(-205.302,-189.763),21.236,24.852,20),
    ((-206.331,-188.659),(-210.516,-189.071),24.852,27.221,12),
    ((-210.78,-187.788),(-210.968,-186.383),27.221,27.958,4)]
pendwalk=LineString([(-204.45,-198.38),(-204.78,-195.088),(-205.424,-188.56),(-210.77,-189.1)]).buffer(1.13)
# The eastern end of the Mound has a much tighter radius at Bank Street than on the long descent.
bankcorners=row(3908329)
bankway=Alignment(section(bankcorners,.411))
northdata=[(p[0],level(*p))for p in bankcorners[::-1]]
def bankz(x,y):
    return sample(northdata,x)-.021
def bstreet(x,y):
    if y<-79.119:return gz(x,y)
    return lerp(gz(x,y),bankz(x,y),smoothstep(max((-x-120.883)/9.966,(y+71.718)/9.198)))
def path_geom():
    strip=LineString([(-112.,-320.)]+g4.ps[::-1])
    york=strip.buffer(6.084,quad_segs=8).union(bankway.line.buffer(4.869,quad_segs=9))
    victoria=bow.line.buffer(3.74,quad_segs=6)
    wynd=upper.line.buffer(2.331,quad_segs=4)
    plaza=Polygon([(-263.84,-240.9),(-276.,-241.),(-279.61,-258.38),(-295.,-265.7),(-313.4,-274.72),
                   (-305.,-294.8),(-236.67,-286.58),(-254.3,-265.71)])
    mall=york.union(victoria).union(plaza).buffer(2.58,quad_segs=6).buffer(-2.58,quad_segs=6)
    road=mall.union(wynd).simplify(.021)
    foot=unary_union([strip.buffer(12.384),bankway.line.buffer(10.311),bow.line.buffer(11.9),plaza.buffer(8.),upper.line.buffer(7.045),extent(-219.,-193.,-202.,-180.)])
    return road,foot,york,plaza
road,foot,york,plaza=path_geom()
def depth(x,y):
    if y>-81.:return bstreet(x,y)
    if y>-169.71 and x>-162:return gz(x,y)
    if y>-194.5 and x<-190.2 and abs(up(x,y)[1])<10.2 and up(x,y)[0]<51.08:return uz(x,y)
    if x>-129.81 and (y<-239.7 or y> -212.18 or x>-124.7):return gz(x,y)
    return vz(x,y)
def subgrade(xx,yy,z):
    # Interpolate under the outer retaining walls without letting the landscape poke through the new road.
    strip=foot.buffer(1.2)
    sh.prepare(strip)
    k=sh.contains_xy(strip,xx,yy)
    target=np.asarray([depth(float(x),float(y))-.432 for x,y in zip(xx[k],yy[k])])
    z[k]=np.minimum(z[k],target)
    k=(xx>=-216.)&(xx<=-202.)&(yy>=-201.)&(yy<=-184.)
    z[k]=np.minimum(z[k],20.187)
    k=(xx>=-292.)&(xx<=-136.)&(yy< -192.)&(yy>=-222.)&sh.contains_xy(deck.buffer(2.),xx,yy)
    z[k]=np.minimum(z[k],np.asarray([vz(float(x),float(y))-1.1 for x,y in zip(xx[k],yy[k])]))
    k=(xx>=-191.)&(xx<=-139.)&(yy>=-129.)&(yy<=-81.)
    z[k]=np.minimum(z[k],np.asarray([courtz(float(x),float(y))-.35 for x,y in zip(xx[k],yy[k])]))
    k=(xx>=-261.)&(xx<=-109.)&(yy>=-151.)&(yy<=-117.)
    z[k]=np.minimum(z[k],np.interp(xx[k],*zip(*hz))-.371)
    k=(xx<-110)&(xx>-260)&(yy<-111)&(yy>-165)
    limit=np.asarray([southz(x,y)-.291 for x,y in zip(xx[k],yy[k])])
    z[k]=np.minimum(z[k],limit)
    # Sunken courts between the two streets. Preserve clearance beneath both ends of Fisher's Close.
    k=(xx>-171.61)&(xx<-163.25)&(yy< -150.1)&(yy>-196.22)
    z[k]=np.minimum(z[k],np.interp(yy[k],[-196.,-190.,-184.,-178.,-171.,-161.,-150.1],
          [26.914,27.697,28.482,29.221,30.053,30.924,31.39]))
    for xmin,xmax,ymin,ymax,h in [(-157.9,-155.2,-159.8,-150.,30.319),(-192.5,-181.96,-168.9,-149.9,31.155),
                                  (-209.8,-205.9,-158.,-149.,32.318)]:
        k=(xx>xmin)&(xx<xmax)&(yy>ymin)&(yy<ymax)
        z[k]=np.minimum(z[k],h)
    k=(xx<=-144.7)&(xx>=-172.88)&(yy> -85.1)&(yy<-77.3)
    z[k]=np.minimum(z[k],26.986)
    k=(xx<=-172.9)&(xx>=-184.9)&(yy> -84.6)&(yy< -63.7)
    z[k]=np.minimum(z[k],21.831)
    from gate import paving_limits
    paving_limits(xx,yy,z)
    from hillplan import earthworks
    earthworks(xx,yy,z)
    return z
if __name__=='__main__':
    for line in (bow,upper,g4):
        print(round(line.L,2),line.ps[0],line.ps[-1],line.elevation(0),line.elevation(line.L))
    print('Terrace',deck.area,deck.is_valid)
