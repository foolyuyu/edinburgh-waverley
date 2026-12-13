"""Retain only plan geometry and measured street and roof levels around the Cowgate."""
from pathlib import Path
from shapely.geometry import Polygon,LineString,box
from shapely.ops import polygonize
from shapely import contains_xy
from scipy.spatial import cKDTree
import laspy,pyproj,numpy as np,json,sys
def register(folder):
    target=Path(__file__).resolve().parents[1]/'survey'
    pyproj.datadir.append_data_dir(folder.absolute())
    proj=pyproj.Transformer.from_crs(4326,27700,always_xy=True)
    c,s=np.cos(np.radians(14)),np.sin(np.radians(14))
    def local(x,y):
        return np.stack([np.asarray(x)-325702,np.asarray(y)-673738],axis=-1)@np.array([[c,-s],[s,c]])
    win=box(-449,-537,20,-218)
    base=json.loads((target/'plan.json').read_text())
    el=json.loads((folder/'south.json').read_text())['elements']
    nodes={o['id']:o for o in el if o['type']=='node'}
    xy=dict(zip(nodes,local(*proj.transform(*zip(*[(v['lon'],v['lat'])for v in nodes.values()])))))
    lines={o['id']:LineString([xy[n] for n in o['nodes']])for o in el if o['type']=='way' and len(o['nodes'])>1}
    tags='name building addr:housenumber addr:street building:levels highway layer barrier tunnel surface bridge step_count'.split()
    a=laspy.read(folder/'edin.laz')
    x,y=local(a.x,a.y).T
    ok=(x>=-487)&(x<82)&(y>=-572)&(y<=-186)
    xx=x[ok];yy=y[ok];h=np.asarray(a.z)[ok]-60.
    ground=np.asarray(a.classification)[ok]==2
    tree=cKDTree(np.stack([xx[ground],yy[ground]],axis=-1))
    hg=h[ground]
    allpts=cKDTree(np.stack([xx,yy],axis=-1))
    ways={}
    for o in el:
        i=o['id'];t=o.get('tags',{})
        if 'building' not in t and t.get('highway') not in ('tertiary','secondary','residential','unclassified','pedestrian','steps','living_street'):continue
        q={k:t[k] for k in tags if k in t}
        if o['type']=='relation':
            if 'building' not in t:continue
            parts=list(polygonize([lines[m['ref']]for m in o['members'] if m['role']=='outer' and m['ref'] in lines]))
            if not parts:continue
            shape=max(parts,key=lambda a:a.area).exterior;i=-i
        elif o['type']=='way' and i in lines:shape=lines[i]
        else:continue
        if not win.intersects(shape):continue
        z=hg[tree.query(shape.coords,k=7)[1]]
        z=np.median(z,axis=1)
        if 'building' in q:
            poly=Polygon(shape.coords).buffer(0)
            if poly.is_empty or not 17.<poly.area<15900:continue
            u,v,w,k=poly.bounds
            ix=np.array(allpts.query_ball_point([(u+w)*.5,(v+k)*.5],np.hypot(w-u,k-v)*.5),int)
            ix=ix[contains_xy(poly,xx[ix],yy[ix])]
            if len(ix)<8:continue
            z=[np.percentile(z,23),*np.percentile(h[ix],[42,83,97,99.91])]
        ways[i]=[np.asarray(shape.coords).round(3).tolist(),q,np.round(z,2).tolist()]
    (target/'gate.json').write_text(json.dumps(dict(origin=base['origin'],rotation=14,attribution=base['attribution'],ways=ways),
                                            ensure_ascii=False,separators=(',',':')))
    print('Cowgate and approaches,',len(ways),'ways,',len(xx),'ranging samples')
if __name__=='__main__':register(Path(sys.argv[1] if len(sys.argv)>1 else 'raw'))
