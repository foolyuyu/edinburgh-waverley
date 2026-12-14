"""Use the scene's own local XY system, folded road centre lines and measured plot edges."""
from pathlib import Path
import os,sys,json,zipfile,math
from shapely.geometry import LineString,Polygon,box
from shapely import make_valid
ROOT=Path(__file__).resolve().parents[1]
BUILD=Path(os.environ.get('WV_BUILD',ROOT/'build'))
MODEL=ROOT/'model'
sys.path.insert(0,str(MODEL))
def from_model():
    with zipfile.ZipFile(BUILD/'city.wv') as z:
        return json.loads(z.read('index.json'))
def terrain():
    # The broad 4 m terrain grid keeps bridges and upper walks separate from the valley floor.
    # Smooth before contouring: these are context lines, not observations of individual steps.
    import numpy as np
    import contourpy
    from scipy.ndimage import gaussian_filter
    with np.load(ROOT/'survey/horizon.npz') as file:
        z=gaussian_filter(file['terrain'],1.60)
        (x,y),step=file['origin'],float(file['step'])
    g=contourpy.contour_generator(x=x+np.arange(z.shape[1])*step,
           y=y+np.arange(z.shape[0])*step,z=z)
    for level in range(-15,81,5):
        for pts in g.lines(level):
            if len(pts)>6:yield LineString(pts)

def read_data():
    from siteplan import ways,high,cock,market,bridge
    from bowplan import sw,bow,g4,bankway,upper
    from hillplan import hw,hill,john,ramsay,espl
    from land import yp,rail_n,rail_s,park_edge
    script=from_model()
    clip=box(-695.,-470.,346.,319.)
    shapes={key:[] for key in ('blocks','steps','tracks','paths','roads','station','park','trees','main','other','terrain')}
    def add(key,geo,tol=.235):
        if not geo.is_valid:geo=make_valid(geo)
        if not geo.intersects(clip):return
        geo=(geo if clip.covers(geo) else geo.intersection(clip)).simplify(tol)
        def take(geom):
            if geom.is_empty:return
            if hasattr(geom,'geoms'):
                for piece in geom.geoms:take(piece)
            else:
                pp=list(geom.exterior.coords)if geom.geom_type=='Polygon' else list(geom.coords)
                if len(pp)>=2:shapes[key].append([[round(p[0],2),round(p[1],2)]for p in pp])
        take(geo)
    gate=json.loads((ROOT/'survey/gate.json').read_text())['ways']
    wings=json.loads((ROOT/'survey/wings.json').read_text())['ways']
    plots={**{int(k):v for k,v in wings.items()},**ways,**sw,**hw,**{int(k):v[:2] for k,v in gate.items()}}
    for pts,t in plots.values():
        if len(pts)<2:continue
        b=t.get('building')
        if (b or t.get('building:part')) and len(pts)>2:
            p=Polygon(pts).buffer(0).simplify(.36)
            if p.area>13:add('station' if b=='train_station' or (p.area>3000 and p.centroid.x>0 and p.centroid.y>31 and p.centroid.y<154) else 'blocks',p)
        elif t.get('railway')=='rail':
            add('tracks',LineString(pts),.41)
        elif r:=t.get('highway'):
            add('steps' if r=='steps' else 'paths' if r in ('path','footway','corridor','cycleway') else 'other',LineString(pts),.48)
    for contour in terrain():add('terrain',contour,.42)
    add('park',Polygon(park_edge+[(-9.72,30.)]+list(reversed(rail_s[:-6]))+[(-212.,16.)]))
    add('park',Polygon([(-219.,88.),(-218.,197.),(-12.8,204.),(-10.,126.895)]+list(reversed(rail_n[1:10]))))
    for line in (high.line,cock.line,market.line,bridge.line,LineString([(-280,yp(-280)),(273,yp(273))]),LineString([(205.,-155.),(205.,222.)])):add('roads',line,.18)
    for a in (bow,g4,bankway,upper,hill,john,ramsay):add('roads',a.line,.19)
    add('station',espl)
    for path,src,loc,rot,scale,tag in script['dupes']:
        if path.startswith(('14  East','26  Castle Rock/07')) and src.startswith('Library/Arboretum/') and src.split('/')[-1] not in ('Holly','Privet','Heather','Gold'):
            shapes['trees'].append([round(loc[0],1),round(loc[1],1),round(scale[0]*3.18,1)])
    walks=json.loads((BUILD/'walks.json').read_text())
    for walk in walks:add('main',LineString([q[1:3] for q in walk['keys']]),.092)
    assert len(walks)==len(shapes['main'])==8
    return shapes,script,walks
if __name__=='__main__':
    tags,_,_=read_data()
    print({k:len(q) for k,q in tags.items()})
