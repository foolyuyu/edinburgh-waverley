"""The original OSM map plus a narrow northern extension to get the Princes Street facade line.
Curate closed and multipolygon buildings absent from plan.json. Keep only derived footprint data.
"""
import numpy as np, pyproj, json, sys
from shapely.geometry import LineString,Polygon
from shapely.ops import polygonize,unary_union
from pathlib import Path
folder=Path(sys.argv[1] if len(sys.argv)>1 else 'raw')
dest=Path(__file__).resolve().parents[1]/'survey'
base=json.loads((dest/'plan.json').read_text())
pyproj.datadir.append_data_dir(folder.absolute())
proj=pyproj.Transformer.from_crs(4326,27700,always_xy=True)
c,s=np.cos(np.radians(14)),np.sin(np.radians(14))
def local(x,y):
    return np.stack([np.asarray(x)-325702,np.asarray(y)-673738],axis=-1)@np.array([[c,-s],[s,c]])
elements={(o['type'],o['id']):o for name in ('north','centre') for o in json.load((folder/(name+'.json')).open())['elements']}
nodes={i:o for (kind,i),o in elements.items() if kind=='node'}
pos=dict(zip(nodes,local(*proj.transform(*zip(*[(v['lon'],v['lat'])for v in nodes.values()])))))
lines={i:LineString([pos[k]for k in o['nodes']]) for (kind,i),o in elements.items() if kind=='way' and len(o['nodes'])>1}
d={}
fields='name building height building:levels roof:shape addr:housenumber addr:street'.split()
for (kind,i),o in elements.items():
    t=o.get('tags',{})
    if not t.get('building') or t.get('building') in ['no','roof']:continue
    if kind=='relation':
        ws=[lines[m['ref']] for m in o['members'] if m['role']=='outer' and m['ref'] in lines]
        poly=list(polygonize(ws))
        if not poly:continue
        p=max(poly,key=lambda z:z.area)
        if any(str(m['ref']) in base['ways'] and 'building' in base['ways'][str(m['ref'])][1]for m in o['members']if m['role']=='outer'):continue
        i=-i
    elif kind=='way':
        if str(i) in base['ways'] or i not in lines or not lines[i].is_ring:continue
        p=Polygon(lines[i])
    else: continue
    x,y=p.centroid.coords[0]
    if abs(x)>330 or y>337 or y< -305 or p.area<17:continue
    d[i]=[np.array(p.exterior.coords).round(3).tolist(),{k:t[k] for k in fields if k in t}]
(dest/'context.json').write_text(json.dumps({'attribution':base['attribution'],'ways':d},ensure_ascii=False,separators=(',',':')))
print('Context lots:',len(d))
