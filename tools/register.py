"""Make a small, attributed and author-free plan and a height field in one local frame.
    python tools/register.py raw
Uses Scottish Government Phase 5 and OpenStreetMap data. See docs/sources.md.
"""
from pathlib import Path
import numpy as np, pyproj, laspy, json,sys
from scipy.spatial import cKDTree
from scipy.ndimage import median_filter
folder=Path(sys.argv[1] if len(sys.argv)>1 else 'raw')
dest=Path(__file__).resolve().parents[1]/'survey'
dest.mkdir(exist_ok=True)
pyproj.datadir.append_data_dir(folder.absolute())
proj=pyproj.Transformer.from_crs(4326,27700,always_xy=True)
c,s=np.cos(np.radians(14)),np.sin(np.radians(14))
def local(x,y):
    return np.stack([np.asarray(x)-325702,np.asarray(y)-673738],axis=-1)@np.array([[c,-s],[s,c]])
osm=json.load((folder/'centre.json').open())
nodes={o['id']:o for o in osm['elements'] if o['type']=='node'}
coords=dict(zip(nodes,local(*proj.transform(*zip(*[(v['lon'],v['lat']) for v in nodes.values()])))))
plan=dict(origin=[325702,673738,60],rotation=14,attribution='© OpenStreetMap contributors, ODbL 1.0 https://www.openstreetmap.org/copyright',ways={},points={})
allowed='name ref addr:street addr:housenumber building building:part building:levels building:material height roof:shape roof:levels roof:material man_made historic barrier type amenity highway railway junction layer footway surface bridge tunnel natural tourism shop place width crossing bollard landuse waterway steps step_count entrance leisure public_transport'.split()
for o in osm['elements']:
    t=o.get('tags',{})
    if o['id']==26564164:t=dict(t,building='public',name='Edinburgh City Chambers')
    tags={k:t[k] for k in allowed if k in t}
    if o['type']=='way' and any(k in tags for k in 'building building:part highway barrier railway natural man_made landuse leisure'.split()):
        p=np.array([coords[k] for k in o['nodes'] if k in coords])
        if len(p)<2 or not ((abs(p[:,0]-8)<267)&(abs(p[:,1]+6)<229)).any(): continue
        plan['ways'][o['id']]=[p.round(3).tolist(),tags]
    elif o['type']=='node' and any(k in tags for k in 'highway shop amenity tourism natural barrier entrance'.split()):
        xy=coords[o['id']]
        if max(abs(xy))<215:plan['points'][o['id']]=[xy.round(3).tolist(),tags]
(dest/'plan.json').write_text(json.dumps(plan,ensure_ascii=False,separators=(',',':')))
a=laspy.read(folder/'edin.laz')
xyz=np.column_stack([local(a.x,a.y),np.array(a.z)-60])
good=(abs(xyz[:,0])<327)&(np.abs(xyz[:,1])<302)
xx,yy,zz=xyz[good].T; classes=np.array(a.classification)[good]
print('Registered',len(xx),'returns,',len(plan['ways']),'ways,',len(plan['points']),'point features.')
def field(mask,lim,spacing,nn,fill):
    x,y=np.mgrid[-lim:lim+spacing/2:spacing,-lim:lim+spacing/2:spacing]
    q=np.column_stack((x.ravel(),y.ravel()))
    k=cKDTree(np.column_stack((xx[mask],yy[mask])))
    d,i=k.query(q,k=nn,workers=4)
    z=np.median(zz[mask][i],axis=1)
    z[d[:,0]>fill]=np.nan
    return z.reshape(x.shape).T.astype('float32')
np.savez_compressed(dest/'height.npz',ground=field(classes==2,270,1.,5,55),surface=field(classes>0,270,.5,3,2.5))
