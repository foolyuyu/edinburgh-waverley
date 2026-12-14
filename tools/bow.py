"""Measure the street and upper terrace independently at the head of the West Bow.
Use the same NT2573 cloud, OSTN15 grid and metre coordinates as register.py.
"""
from pathlib import Path
import json,sys
import numpy as np
import laspy,pyproj
from scipy.spatial import cKDTree
from shapely.geometry import LineString,box
from shapely.ops import polygonize
def register(folder,profile='bow'):
    if profile=='bow':x0,y0,x1,y1=-371,-329,-47,-69
    elif profile=='hill':x0,y0,x1,y1=-750,-235,-215,9
    else:raise ValueError(profile)
    target=Path(__file__).resolve().parents[1]/'survey'
    pyproj.datadir.append_data_dir(folder.absolute())
    proj=pyproj.Transformer.from_crs(4326,27700,always_xy=True)
    c,s=np.cos(np.radians(14)),np.sin(np.radians(14))
    def local(x,y):
        return np.stack([np.asarray(x)-325702,np.asarray(y)-673738],axis=-1)@np.array([[c,-s],[s,c]])
    base=json.loads((target/'plan.json').read_text())
    win=box(x0,y0,x1,y1)
    el=json.loads((folder/(profile+'.json')).read_text())['elements']
    nodes={o['id']:o for o in el if o['type']=='node'}
    xy=dict(zip(nodes,local(*proj.transform(*zip(*[(v['lon'],v['lat'])for v in nodes.values()])))))
    lines={o['id']:LineString([xy[n] for n in o['nodes']])for o in el if o['type']=='way' and len(o['nodes'])>1}
    tags='name building building:part addr:housenumber addr:street building:levels building:material height roof:shape highway layer barrier man_made tunnel arch historic surface step_count tourism entrance amenity bridge shop'.split()
    ways={};points={}
    for o in el:
        i=o['id'];t=o.get('tags',{})
        if not any(k in t for k in ('building','building:part','highway','barrier','man_made','tourism','amenity','shop','entrance','historic')):continue
        q={k:t[k] for k in tags if k in t}
        if o['type']=='relation':
            if 'building' not in t:continue
            polys=list(polygonize([lines[m['ref']]for m in o['members'] if m['role']=='outer' and m['ref'] in lines]))
            if not polys:continue
            shape=max(polys,key=lambda a:a.area).exterior
            i=-i
        elif o['type']=='way':
            if i not in lines:continue
            shape=lines[i]
        else:
            x,y=xy[i]
            if x0-2<x<x1 and y0<y<y1:points[i]=[[round(float(x),3),round(float(y),3)],q]
            continue
        if win.intersects(shape):
            ways[i]=[np.asarray(shape.coords).round(3).tolist(),q]
    dest=dict(origin=base['origin'],rotation=14,attribution=base['attribution'],ways=ways,points=points)
    (target/(profile+'.json')).write_text(json.dumps(dest,ensure_ascii=False,separators=(',',':')))
    print('Ways',len(ways),'points',len(points),flush=True)
    a=laspy.read(folder/'edin.laz')
    x,y=local(a.x,a.y).T
    mask=(x>=x0-20)&(x<x1+23)&(y>=y0-23)&(y<y1+24)
    p=np.column_stack([x[mask],y[mask]])
    z=np.asarray(a.z)[mask]-60.
    codes=np.asarray(a.classification)[mask]
    def field(use,spacing,k,tol):
        y,x=np.mgrid[y0:y1+spacing/2:spacing,x0:x1+spacing/2:spacing]
        d,i=cKDTree(p[use]).query(np.column_stack((x.ravel(),y.ravel())),k=k,workers=2)
        out=np.median(z[use][i],axis=1)
        out[d[:,0]>tol]=np.nan
        return out.reshape(x.shape).astype('float32')
    np.savez_compressed(target/(profile+'.npz'),origin=[x0,y0],
        low=field(codes==2,.5,5,58.),top=field(codes>0,.25,3,2.4))
    print('Registered laser points',len(p))
if __name__=='__main__':register(Path(sys.argv[1] if len(sys.argv)>1 else 'raw'),*(sys.argv[2:]))
