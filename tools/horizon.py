"""Build the lightweight long-distance terrain and secondary roof line.
Run after register.py and context.py; original LAS tiles, OSM extracts and OSTN15 are not required to open or regenerate Blender geometry.
"""
import json,sys,laspy,pyproj
from pathlib import Path
import numpy as np
from scipy.ndimage import distance_transform_edt,percentile_filter,median_filter
from shapely.geometry import Polygon,LineString
from shapely.ops import polygonize
folder=Path(sys.argv[1] if len(sys.argv)>1 else 'raw')
dest=Path(__file__).resolve().parents[1]/'survey'
s0=json.loads((dest/'plan.json').read_text());s1=json.loads((dest/'context.json').read_text())
marked=set(int(i) for i,(_,t) in (s0['ways']|s1['ways']).items() if t.get('building'))
pyproj.datadir.append_data_dir(folder.absolute())
proj=pyproj.Transformer.from_crs(4326,27700,always_xy=True)
c,s=np.cos(np.radians(14)),np.sin(np.radians(14))
def local(x,y):
    return np.stack([np.asarray(x)-325702,np.asarray(y)-673738],axis=-1)@np.array([[c,-s],[s,c]])
# Two metre high returns, complemented with four metre class 2 means.
lo=np.array([-712.,-580.]);hi=np.array([1096.,832.])
shape=(np.rint((hi-lo)/2.).astype(int)+1)[::-1]
floor=np.zeros(shape);count=np.zeros(shape,np.int32)
roof=np.full(shape,-99.,np.float32)
for name in ['edin','NT2574','NT2673','NT2674']:
    print(name,flush=True)
    with laspy.open(folder/(name+'.laz')) as src:
        for cloud in src.chunk_iterator(280000):
            x,y=np.rint((local(cloud.x,cloud.y)-lo)/2.).astype('int32').T
            mask=(x>=0)&(y>=0)&(x<shape[1])&(y<shape[0])
            z=np.asanyarray(cloud.z)[mask]-60.
            x=x[mask];y=y[mask]
            classes=np.asanyarray(cloud.classification)[mask]
            bare=(classes==2)
            np.maximum.at(roof,(y,x),z)
            np.add.at(floor,(y[bare],x[bare]),z[bare])
            np.add.at(count,(y[bare],x[bare]),1)
def nearest(field,mask):
    d,ix=distance_transform_edt(mask,return_indices=True)
    field[mask]=field[tuple(ix[:,mask])]
    return d
floor=floor/np.maximum(count,1)
df=nearest(floor,count==0)
dr=nearest(roof,roof<-90)
# A single high return is not evidence of a roof.
roof=median_filter(roof,3)
floor=median_filter(floor,3)
roof[dr>4.]=floor[dr>4.]
print('Roof and ground',floor.min(),floor.max(),roof.max(),flush=True)
np.savez_compressed(dest/'horizon.npz',origin=lo,step=4.,terrain=floor[::2,::2].astype('float32'),canopy=roof[::2,::2].astype('float32'))
features={}
for source in ['east','west']:
    elements=json.load((folder/(source+'.json')).open())['elements']
    nodes={o['id']:o for o in elements if o['type']=='node'}
    pos=dict(zip(nodes,local(*proj.transform(*zip(*[(v['lon'],v['lat'])for v in nodes.values()])))))
    lines={o['id']:LineString([pos[k] for k in o['nodes']])for o in elements if o['type']=='way' and len(o['nodes'])>1}
    for o in elements:
        kind=o['type'];i=o['id'];t=o.get('tags',{})
        if t.get('building','') in ['','no','roof','construction','shed']:continue
        if kind=='relation':
            if any(m['ref'] in marked for m in o['members'] if m['role']=='outer'):continue
            joined=list(polygonize([lines[m['ref']]for m in o['members'] if m['role']=='outer' and m['ref'] in lines]))
            if not joined:continue
            p=max(joined,key=lambda q:q.area);i=-i
        elif kind=='way' and i in lines and lines[i].is_ring:p=Polygon(lines[i])
        else:continue
        if i in marked or i in features or not p.is_valid or p.area<39:continue
        x,y=p.centroid.coords[0]
        if -182<x<196 or x<-636 or x>615 or y>384 or y<-295 or p.area>9600:continue
        if x<0 and y>205 and x>-276:continue
        q=p.simplify(.53)
        if q.geom_type!='Polygon':continue
        features[i]=[np.array(q.exterior.coords).round(3).tolist(),{k:t[k] for k in ('building','name','height') if k in t}]
print('Additional footprints',len(features))
(dest/'wings.json').write_text(json.dumps(dict(attribution=s0['attribution'],ways=features),separators=(',',':'),ensure_ascii=False))
