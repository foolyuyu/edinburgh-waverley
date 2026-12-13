"""Tie the fitted road levels and stepped passages into the public sector terrain model.
Distances in metres. The rail fan is graded separately, beneath the two bridge decks.
"""
from ridge import *
from ground import sidewalks,lanes,paving
from scipy.spatial import Delaunay
from scipy.ndimage import gaussian_filter,distance_transform_edt,minimum_filter
T='08  Nor Loch valley'
# positions of retaining walls, reading from west to east
rail_s=[(-248,61.),(-209.,52.5),(-175.,49.5),(-150.,47.),(-122.,43.7),(-79.,36.8),(-45.,30.7),(-23.,28.9),(-9.,26.9),(12.,24.),(59.,20.8),(114.,19.3),(165.,11.9),(202.,10.),(242.,8.2),(315.,7.9)]
rail_n=[(-245,81.5),(-204.,86.2),(-174.,90.2),(-148.,96.),(-124.,103.2),(-98.,109.),(-62.,116.3),(-42.,121.9),(-18.,125.7),(-10.,127.),(10.,143.),(34.,150.),(142.,151.),(220.,142.),(270.,145.),(315.,140.)]
park_edge=[(-225.8,-18.86),(-144.,-11.435),(-68.,-4.418),(-30.,-1.727),(-21.,-.775),(-17.,1.051),(-13.,4.044),(-10.,9.029),(-9.5,15.055),(-9.5,27.004)]
def zp(x):return sample([(-360,4.26),(-169,4.47),(-71,5.614),(0.,5.972),(95.,6.453),(206.,6.837),(320.,9.76)],x)
def yp(x):return 215.29+.0342*x
def garden(x,y):
    return -232.<x<-9.63 and y<-0.001+205+.032*x and (y>sample(rail_n,x)+.37 or (y<sample(rail_s,x)-.12 and y>sample(park_edge,x)+.3))
def train(x,y):
    return -243.<x<312 and sample(rail_s,x)<y<sample(rail_n,x)
LIMIT=368
def field():
    global Z
    idx=np.arange(-LIMIT,LIMIT+1)
    xx,yy=np.meshgrid(idx,idx)
    ix=np.clip(idx+270,0,540)
    arr=dem.copy()
    mask=~np.isfinite(arr);arr[mask]=arr[tuple(distance_transform_edt(mask,return_distances=False,return_indices=True)[:,mask])]
    base=gaussian_filter(arr,1.67,mode='nearest')
    z=base[np.ix_(ix,ix)].astype(float)
    # Fill areas outside the useful flight swath with the local urban trend.
    def fade(d):return np.clip(d,0,1)**2*(3-2*np.clip(d,0,1))
    def replace(target,t):
        a=fade(t);z[:]=target*a+z*(1.-a)
    replace(7.+.004*xx+np.sin(xx*.041)*.32,(yy-234.)/49.)
    replace(20.8-xx*.04+np.sin(xx*.012)*2.3,(-yy-218.)/82.)
    replace(6.5+.026*(xx-249.),(xx-233.)/52.*(yy>-120))
    from horizon import floors,ix as originX,iy as originY
    sampled=map_coordinates(floors,((yy-originY)/4.,(xx-originX)/4.),order=1,mode='nearest')
    replace(sampled,(np.maximum(abs(xx),abs(yy))-237.)/42.)
    # Remove false ground classifications along the upper North Bridge and above the rails.
    replace(1.28+.015*(xx-155.),(1.-abs(xx-211.)/34.)*2.7*(yy>-10)*(yy<172))
    # Princes Street platform
    prince=np.interp(xx,[-355,-169,-71,0,95,206,320],[4.26,4.47,5.614,5.972,6.453,6.837,9.76])
    replace(prince-.144,(28.-abs(yy-215.29-.0342*xx))/12.)
    replace(5.201,(xx-9.)/9.*(xx<135)*(yy>148)*(yy<203))
    # Cut the banks by up to eleven metres. Keep the surveyed slope above the wall heads.
    rs=np.interp(xx,*zip(*rail_s));rn=np.interp(xx,*zip(*rail_n))
    margin=np.maximum(rs-yy,yy-rn)
    replace(-10.854,(2.4-margin)/2.56)
    z[(xx<-234)&(xx>-286)&(yy>2)&(yy<193)]=5.583
    z[(xx>17)&(xx<173)&(yy>4.1)&(yy<rs+1.)]=-10.84
    # Subgrade of the road and pavement. General ground stays below the paving at all junctions.
    core=sidewalks.buffer(.85,quad_segs=3)
    sh.prepare(core)
    under=sh.contains_xy(core,xx,yy)
    mask=under & ~((xx>=-10.)&(xx<=13.)&(yy>=23.)&(yy<=149.))
    vals=np.fromiter((zroad(float(x),float(y)) for x,y in zip(xx[mask],yy[mask])),float)
    z[mask]=vals-.137
    mask2=under & ((xx>=-10.)&(xx<=13.)&(yy>=23.)&(yy<=149.))
    z[mask2]=np.minimum(z[mask2],np.interp(yy[mask2],*zip(*bz))-.48)
    skirt=sh.contains_xy(lanes.buffer(1.81),xx,yy)
    guard=minimum_filter(np.where(under,z,100.),size=3)
    z[skirt]=np.minimum(z[skirt],guard[skirt]+.038)
    # Grade the narrow closes independently of the adjacent tenements and roads.
    for a,b,z0,z1,w in steps:
        if min(a[1],b[1])>20:continue
        x0,y0=np.floor(np.minimum(a,b)-w/2-2.4).astype(int)+LIMIT
        x1,y1=np.ceil(np.maximum(a,b)+w/2+2.4).astype(int)+LIMIT
        sl=np.s_[y0:y1,x0:x1];x=xx[sl];y=yy[sl]
        d=dist(a,b);u,v=unit(sub(b,a))
        t=((x-a[0])*u+(y-a[1])*v)/d
        h=abs((x-a[0])*v-(y-a[1])*u)
        effect=(h<w*.5+1.334)&(t> -1.8/d)&(t<1.+1.8/d)
        deck=lerp(z0,z1,np.clip(t,-.08,1.))-.608
        z[sl][effect]=np.minimum(z[sl],deck)[effect] if z0<0 else np.where(under[sl] | (z[sl]>deck),np.minimum(z[sl],deck),deck)[effect]
    # Streets under the upper foot of the closes, continuation of Bank Street, Parliament Square.
    for x in range(15,70):
        z[LIMIT-155:LIMIT-143,LIMIT+x]=zhigh(x)-.031
    # Interpolate the small court down from the return at the High Street to the portico.
    square=(xx>=-91)&(xx<=-31)&(yy<-147)&(yy>=-184)
    court=27.365+.034*(yy+164.)-.0021*(xx+63.)
    z[square]=np.maximum(z[square],court[square])
    from bowplan import subgrade
    Z=subgrade(xx,yy,z)
def elevation(x,y):
    i=clamp(x+LIMIT,.0,2*LIMIT-.001);j=clamp(y+LIMIT,.0,2*LIMIT-.001)
    a,b=int(i),int(j);l,h=Z[b],Z[b+1]
    return float(lerp(lerp(l[a],l[a+1],i-a),lerp(h[a],h[a+1],i-a),j-b))
def landscape():
    field()
    group(T+'/01  Surveyed landform')
    ix=np.arange(-LIMIT,LIMIT+1);xx,yy=np.meshgrid(ix,ix)
    full=((np.abs(xx-56)<132)&(yy>=-146)&(yy<16)) | ((xx>-75)&(xx<10)&(yy>=16)&(yy<43))
    rail=(abs(yy-np.interp(xx,*zip(*rail_s)))<4)|(abs(yy-np.interp(xx,*zip(*rail_n)))<4)
    foot=sh.contains_xy(sidewalks.boundary.buffer(2.),xx,yy)
    mid=((abs(xx)<252)&(abs(yy+8)<239))
    use=(((xx%4)==0)&((yy%4)==0))|(mid&((xx%2)==0)&((yy%2)==0))|foot|full|rail
    pts=list(zip(xx[use].tolist(),yy[use].tolist(),Z[use].tolist()))
    arr=np.column_stack([xx[use],yy[use]])
    # Adjacent triangles share real vertices and therefore normals and texture coordinates.
    tri=Delaunay(arr).simplices
    cent=arr[tri].mean(axis=1);u,v=cent.T
    south=np.interp(u,*zip(*rail_s));north=np.interp(u,*zip(*rail_n))
    beds=(u>-238)&(v>south)&(v<north)
    gardens=(u< -9.49)&(u> -233.)&(v<204.+u*.036)&(v>np.interp(u,*zip(*park_edge)))&(~beds)
    for j,(a,b,c) in enumerate(tri.tolist()):
        if beds[j]:m='Trackbed'
        elif gardens[j]:m='Grass'
        else:m='Walk' if v[j]<-125. or v[j]>181. else 'Weather'
        face(m,[pts[a],pts[b],pts[c]],smooth=True,key={'Grass':'The gardens','Trackbed':'Valley floor','Walk':'Ridge and northern slopes','Weather':'The Old Town'}[m])
    # Make a closed base around the extent of the study.
    for a,b in cycle([(-LIMIT,-LIMIT),(LIMIT,-LIMIT),(LIMIT,LIMIT),(-LIMIT,LIMIT)]):
        f=Frame(a,b)
        for j in range(0,2*LIMIT,4):
            p,q=f.p(j),f.p(j+4)
            face('Earth',[xyz(p,-14.),xyz(q,-14.),xyz(q,elevation(*q)),xyz(p,elevation(*p))],key='Cut edge')
    slab('Earth',[(-LIMIT,-LIMIT),(LIMIT,-LIMIT),(LIMIT,LIMIT),(-LIMIT,LIMIT)],-15.,-14.,key='Cut edge')
    world.status()
def boundaries():
    group(T+'/02  Railway abutments')
    for seq,k in [(rail_n,1),(rail_s,-1)]:
        for a,b in pairs(seq):
            if a[0]>11 and k<0:continue
            f=Frame(a,b)
            for j in range(ceil(f.L/6)):
                g=f.offset(f.L*j/ceil(f.L/6),f.L*(j+1)/ceil(f.L/6))
                x,y=g.p(g.L*.5)
                if -13<x<14:continue
                z=max(-6.49,elevation(x,y+k*3.18)+.114)
                if x>13 and k>0:z=5.414
                g.b('Damp',g.L*.5,0,(z-11.)*.5,g.L+.173,1.02,z+11.,WALL)
                g.b('Coping',g.L*.5,.0,z,g.L+.291,1.268,.284,TRIM)
                g.b('Base',.214,.0,(z-10.943)*.5,.877,1.63,z+10.968,WALL)
                if x<0:
                    g.b('Iron green',g.L*.5,.0,z+.937,g.L+.163,.052,.069,IRON)
                    for h in np.arange(.133,g.L,1.578):g.cyl('Iron',h,.0,z,z+.965,.031,6,IRON)
    # A continuous stone wall carries the houses and pavement above the railway station.
    for a,b in [((10.754,20.86),(16.646,20.86)),((14.616,18.59),(79.993,18.101)),((79.993,18.101),(136.821,16.073)),((136.821,16.073),(148.024,6.799)),((148.024,6.799),(245.012,4.94))]:
        f=Frame(a,b);n=ceil(f.L/5.)
        for j in range(n):
            t=f.offset(f.L*j/n,f.L*(j+1)/n)
            x=t.p(t.L*.5)[0]
            z=zmarket(x)+.07
            t.b('Rubble',t.L*.5,0,(z-11.)*.5,t.L+.041,1.671,z+11.,WALL)
            t.b('Coping',t.L*.5,0,z,t.L+.054,1.893,.421,TRIM)
            if x>139.:
                t.b('Base',t.L*.5,-1.967,z-1.08,t.L+.083,6.143,1.62,WALL)
    group(T+'/03  Market Street · railings above the garden')
    for a,b in pairs(park_edge):
        f=Frame(a,b);n=ceil(f.L/5.234)
        for j in range(n):
            t=f.offset(f.L*j/n,f.L*(j+1)/n)
            z0,z1=[zside(*t.p(v)) for v in (0,t.L)]
            p=t.p(0,0,z0);q=t.p(t.L,0,z1)
            # Bank sits behind the plinth, graded at the same fall as the street above it.
            for d in [-.215,.215]:
                face('Damp',[t.p(0,d,-9.319),t.p(t.L,d,-9.319),t.p(t.L,d,z1+.262),t.p(0,d,z0+.262)],key=WALL)
            beam('Coping',add(p,(0,0,.228)),add(q,(0,0,.228)),.586,.174,TRIM)
            railing(t,[z0+.264,z1+.264],1.184,.022,'Iron',.148,0,1.713)
            t.b('Base',0,0,z0+.608,.412,.484,1.583,TRIM)
            t.b('Sill',0,0,z0+1.451,.539,.566,.164,TRIM)
    group(T+'/04  East Princes Street Gardens · paths')
    for i in [5584992,5584996,5584998,5584994,5584993,5584990,5584985,23970955,705493998,705493999,705494000,822900539,631039498]:
        line=section(row(i),1.92)
        w=1.3 if i not in [5584985,5584996] else 1.81
        for p,q in pairs(line):
            f=Frame(p,q)
            a=xyz(p,elevation(*p)-.061);b=xyz(q,elevation(*q)-.061)
            beam('Patch' if i!=5584985 else 'Walk',a,b,w*2,.192,WALL)
            for d in [-w,w]:
                beam('Coping',f.p(-.021,d,a[2]+.097),f.p(f.L+.021,d,b[2]+.097),.093,.093,TRIM)
    group(T+'/05  Princes Street and the Mound')
    for x in range(-338,331,3):
        z=zp(x);g=Frame((x,yp(x)),(x+3,yp(x+3)))
        for d in [-1.,1.]:
            g.b('Asphalt',g.L*.5,d*4.023,z-.27,g.L+.016,8.091,.531,WALL)
            if d<0 or abs(x+1.5)>5.6:g.b('Walk',g.L*.5,d*12.496,z-.162,g.L+.023,8.964,.611,WALL)
            if d<0 or abs(x+1.5)>8.9:g.b('Kerb',g.L*.5,d*8.061,z+.037,g.L+.021,.252,.228,TRIM)
            g.b('White paint',g.L*.5,d*4.273,z+.014,1.846,.106,.016,TRIM)
            if x<0 or x<176:
                for h in [1.009,2.441]:
                    g.b('Rail',g.L*.5,d*h,z+.013,g.L+.034,.081,.029,IRON)
        if x%27==1:
            for d in [-1,1]:
                g.cyl('Iron',0,d*8.732,z,z+7.794,.083,9,IRON)
            beam('Iron',g.p(0,-8.732,z+6.463),g.p(0,8.732,z+6.463),.021,.023,IRON)
    for source in [3908324,2956317,4326607,4827443,231671129]:
        pts=section(row(source),1.878)
        for a,b in pairs(pts):
            z0=elevation(*a);z1=elevation(*b)
            if source==3908324:
                z0=lerp(zhigh(a[0]),24.34,smoothstep((a[1]+137.)/68.))
                z1=lerp(zhigh(b[0]),24.34,smoothstep((b[1]+137.)/68.))
            if source==4827443:
                z0=zhigh(a[0])-.165-max(0,-146.-a[1])*.053
                z1=zhigh(b[0])-.165-max(0,-146.-b[1])*.053
            beam('Asphalt' if source not in [4827443,231671129] else 'Setts',xyz(a,z0-.172),xyz(b,z1-.172),7.61,.392,WALL)
    world.status()
def build():
    landscape();boundaries()
