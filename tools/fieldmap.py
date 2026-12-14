"""Register real camera centres and sampled walk curves on an Earth map.

Builds a local reference table and 2D GeoJSON from the survey. With --archive,
write a KMZ containing icons and lens crops, with no external image dependency.
"""
import argparse
from html import escape
from io import BytesIO
import json
from math import cos, sin, radians, hypot, tan
from pathlib import Path
from urllib.parse import urlencode
import xml.etree.ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED
import pyproj
from PIL import Image, ImageDraw, ImageFont
from shapely.geometry import LineString

ROOT=Path(__file__).resolve().parents[1]
NS='http://www.opengis.net/kml/2.2'
ATTR=('Map data © OpenStreetMap contributors · ODbL 1.0. Scottish Government LiDAR Phase 5. '
      'Contains public sector information licensed under the Open Government Licence v3.0. '
      'Contains OS data © Crown copyright and database right 2016.')
GRID='uk_os_OSTN15_NTv2_OSGBtoETRS.tif'
COLORS=['43C7BE','FCAC7A','CEE399','E59774','FFD66A','B2B1EF','86C6F4','FCA5BB']


def read(file):return json.loads(file.read_text(encoding='utf8'))


class Register:
    def __init__(self,folder):
        if not (folder/GRID).is_file():raise FileNotFoundError(folder/GRID)
        plan=read(ROOT/'survey/plan.json')
        self.e,self.n,self.z=plan['origin']
        angle=radians(plan['rotation'])
        self.c,self.s=cos(angle),sin(angle)
        pyproj.datadir.append_data_dir(folder.resolve())
        self.tf=pyproj.Transformer.from_crs(27700,4326,always_xy=True,allow_ballpark=False)
        self.geod=pyproj.Geod(ellps='WGS84')
        self.error=0.
        self.point(0.,0.)
        assert GRID in self.tf.get_last_used_operation().definition, 'Missing OSTN15 grid operation'

    def point(self,x,y):
        e=self.e+self.c*x-self.s*y
        n=self.n+self.s*x+self.c*y
        p=self.tf.transform(e,n,errcheck=True)
        assert -3.21<p[0]<-3.18 and 55.94<p[1]<55.96,p
        u,v=self.tf.transform(*p,direction='INVERSE',errcheck=True)
        self.error=max(self.error,hypot(e-u,n-v))
        return [round(q,8) for q in p]

    def station(self,i,pose,entry):
        en,cn,description,fov,_,kind=entry
        x,y,z=pose['position'];bearing=radians(pose['yaw'])
        p=self.point(x,y)
        target=self.point(x+sin(bearing)*20.,y+cos(bearing)*20.)
        az,_,length=self.geod.inv(*p,*target)
        assert abs(length-20)<.02
        heading=round(az%360.,1)%360.
        pitch=round(pose['pitch'],1)
        assert -90.<=pitch<=90. and 10<=fov<=100
        query=f'{p[1]:.7f},{p[0]:.7f}'
        location='https://www.google.com/maps/search/?'+urlencode(dict(api=1,query=query))
        pano='' if kind=='high' else 'https://www.google.com/maps/@?'+urlencode(dict(
            api=1,map_action='pano',viewpoint=query,heading=heading,pitch=pitch,fov=fov))
        props=dict(name=f'{i:02}  {en}',name_zh=cn,station=i,frame=pose['frame'],
                   heading_true=heading,pitch=pitch,horizontal_fov=fov,
                   x_m=x,y_m=y,z_m=z,eye_odn_m=round(z+self.z,2),
                   observation=description,map=location,nearby_panorama=pano)
        return dict(type='Feature',geometry=dict(type='Point',coordinates=p),properties=props)

    def line(self,walk):
        path=LineString([row[1:3] for row in walk['keys']])
        # These are plan traces only. Keep sub-metre bends but do not draw every sampled knot.
        sample=path.simplify(.06,preserve_topology=False)
        assert path.hausdorff_distance(sample)<.061
        coords=[self.point(x,y)for x,y in sample.coords]
        props=dict(name=walk['name'],first_frame=walk['start'],last_frame=walk['end'],
                   route=walk['name'][0],length_m=walk['metres'])
        return dict(type='Feature',geometry=dict(type='LineString',coordinates=coords),properties=props)


def reference(points,lines,folder):
    feature_set=dict(type='FeatureCollection',name='Edinburgh after rain',credit=ATTR,features=points+lines)
    (folder/'walks.geojson').write_text(json.dumps(feature_set,ensure_ascii=False,indent=1)+'\n')
    header='''# 把机位放回真实地图

在 [私有下载页](https://github.com/foolyuyu/edinburgh-waverley/releases/tag/v1.0.0) 保存 `Edinburgh.kmz`，在 Google Earth 中打开。选择路线或编号，查看取景、帧号及观察方向。也可以在 GIS 软件中加载 [二维 GeoJSON](walks.geojson)。本页的编号与离线全景导览一致，点经纬度查看 Google Maps，点“附近街景”尝试从相近方向查看实地。

**建议先看 01、05、12、29、30、31、46。** 第 05 站左侧的街道绕坡，直行的小巷则穿越街坊上高街。第 29 站回看弯道，第 30 和 31 站进入商铺上方的步行层。第 46 站在门楼下向东回望。

本表从 Blender 中的相机光心反算，使用工程原点、14° 局部旋转与 OSTN15 格网。通过相隔 20 米的地理坐标计算真北方位，0° 为北、90° 为东。俯仰角包括建筑摄影移轴导致的画心偏移，正值为仰视。高程是工程内的眼位加 60 米，已包含站立眼高。

地图库层按地面显示平面投影。桥面、铁路、露台和门洞在平面上可能重叠，真实高差请在模型中观察。街景按可用全景就近匹配，可能转到另一层或邻街，也可能没有影像。两处空中视角只提供地图。坐标小数位用于重算和移交，不能据此推断测绘精度。图层不能用作步行导航。

| 站号 | 取景 | 帧 | 纬度、经度 | 真北方位 | 俯仰 | 镜头高程 | 实地对照 |
| ---: | --- | ---: | --- | ---: | ---: | ---: | --- |
'''
    rows=[]
    for feature in points:
        p=feature['properties'];lon,lat=feature['geometry']['coordinates']
        near=f"[附近街景]({p['nearby_panorama']})" if p['nearby_panorama'] else '空中'
        rows.append(f"| {p['station']:02} | {p['name_zh']} · {p['name'][4:]} | {p['frame']} | "
                    f"[{lat:.6f}, {lon:.6f}]({p['map']}) | {p['heading_true']:.1f}° | "
                    f"{p['pitch']:+.1f}° | {p['eye_odn_m']:.1f} m | {near} |")
    (folder/'viewpoints.md').write_text(header+'\n'.join(rows)+'\n\n'+ATTR+
        '  [配准、许可和摄影资料](../docs/sources.md)\n')


def add(parent,kind,text=None,**attrs):
    node=ET.SubElement(parent,kind,attrs)
    if text is not None:node.text=str(text)
    return node


def look_at(node,lon,lat,heading,tilt,distance):
    view=add(node,'LookAt')
    for name,val in [('longitude',lon),('latitude',lat),('altitude',0),('heading',heading),
                     ('tilt',tilt),('range',distance),('altitudeMode','clampToGround')]:add(view,name,val)


def icon(i):
    size=256
    image=Image.new('RGBA',(size,size))
    pen=ImageDraw.Draw(image)
    pen.ellipse((10,10,245,245),'#102D36',outline='#FFE3AE',width=11)
    font=ImageFont.truetype(str(ROOT/'assets/fonts/Sans.ttf'),111)
    pen.text((128,121),f'{i:02}',font=font,anchor='mm',fill='#FFF9E8')
    data=BytesIO();image.resize((64,64),Image.Resampling.LANCZOS).save(data,format='PNG')
    return data.getvalue()


def crop(folder,i,fov):
    src=folder/f'centre-{i:02}'
    info=read(src.with_suffix('.json'))
    with Image.open(src.with_suffix('.jpg'))as im:
        # Match the actual angle used for the Street View request. Both projections are rectilinear.
        w,h=im.size
        width=w*info['lens']/18*tan(radians(fov/2))
        height=width*11/18
        assert 720<width<=w and 440<height<=h and info['shift']==0
        area=((w-width)/2,(h-height)/2,(w+width)/2,(h+height)/2)
        pic=im.resize((720,440),Image.Resampling.LANCZOS,box=area)
        data=BytesIO();pic.save(data,format='JPEG',quality=90,optimize=True)
        return data.getvalue()


def make_map(points,lines,photos,out):
    kml=ET.Element('kml',xmlns=NS)
    doc=add(kml,'Document');add(doc,'name','爱丁堡，雨后  /  Edinburgh after rain');add(doc,'open',1)
    add(doc,'description','<p>47 个模型站位与八条路线的地面投影。选择编号查看 Cycles 画面。'
        '街景可能位于邻街或另一层。不能用于现实导航。</p><p>All photographs are renders. '
        'The route lines show plan position only. See the model for changes in level.</p><p>'+ATTR+'</p>')
    look_at(doc,-3.19318,55.94994,0,12,1200)
    assets={}
    for i in range(1,48):
        style=add(doc,'Style',id=f'pin{i}')
        ic=add(style,'IconStyle');add(ic,'scale',.8)
        name=f'icons/{i:02}.png';assets[name]=icon(i)
        add(add(ic,'Icon'),'href',name)
        add(ic,'hotSpot',x='0.5',y='0.5',xunits='fraction',yunits='fraction')
        add(add(style,'LabelStyle'),'scale',0)
        balloon=add(style,'BalloonStyle');add(balloon,'bgColor','fff0f6fb');add(balloon,'textColor','ff382d12')
        add(balloon,'text','<h3>$[name]</h3>$[description]')
    for color,f in zip(COLORS,lines):
        style=add(doc,'Style',id='run'+f['properties']['route'])
        line=add(style,'LineStyle');add(line,'color','f5'+color[4:]+color[2:4]+color[:2]);add(line,'width',4)
    group=add(doc,'Folder');add(group,'name','路线  /  Eight walks')
    for f in lines:
        props=f['properties'];pm=add(group,'Placemark')
        add(pm,'name',props['name']);add(pm,'description',f"{props['length_m']:.1f} m · Blender {props['first_frame']}–{props['last_frame']}")
        add(pm,'styleUrl','#run'+props['route'])
        line=add(pm,'LineString');add(line,'tessellate',1);add(line,'altitudeMode','clampToGround')
        add(line,'coordinates',' '.join(f'{lon:.8f},{lat:.8f}'for lon,lat in f['geometry']['coordinates']))
    for f in points:
        p=f['properties'];lon,lat=f['geometry']['coordinates'];i=p['station']
        if i in (1,24,40):
            group=add(doc,'Folder');add(group,'name',{1:'01–23   桥与内城',24:'24–39   双层街道',40:'40–47   城堡山'}[i])
        pm=add(group,'Placemark');add(pm,'name',p['name']+'  ·  '+p['name_zh'])
        add(pm,'Snippet',f"Blender  {p['frame']}",maxLines='1')
        img=f'views/{i:02}.jpg';assets[img]=crop(photos,i,p['horizontal_fov'])
        links=f'<a href="{escape(p["map"])}">Google Maps</a>'
        if p['nearby_panorama']:links+=f'　<a href="{escape(p["nearby_panorama"])}">附近街景</a>'
        text=(f'<img width="360" height="220" src="{img}" alt="Cycles"/><br/>'
              f'<b>BLENDER　{p["frame"]}</b>　·　{p["heading_true"]:.1f}°　·　{p["eye_odn_m"]:.1f} m'
              f'<p>{escape(p["observation"])}</p><p>{links}</p>'
              '<small>模型渲染　/　Cycles render<br/>© OpenStreetMap contributors · Scottish Government LiDAR</small>')
        add(pm,'description',text);look_at(pm,lon,lat,p['heading_true'],28,215 if i in (22,47)else 135)
        add(pm,'styleUrl',f'#pin{i}')
        ext=add(pm,'ExtendedData')
        for key in ('frame','station','heading_true','pitch','horizontal_fov','x_m','y_m','z_m','eye_odn_m'):
            add(add(ext,'Data',name=key),'value',p[key])
        add(add(pm,'Point'),'coordinates',f'{lon:.8f},{lat:.8f}')
    ET.indent(kml)
    out.parent.mkdir(parents=True,exist_ok=True)
    tmp=out.with_suffix('.part')
    with ZipFile(tmp,'w',compression=ZIP_DEFLATED)as z:
        z.writestr('doc.kml',ET.tostring(kml,encoding='utf-8',xml_declaration=True))
        for path,data in assets.items():z.writestr(path,data)
    with ZipFile(tmp)as z:
        assert z.testzip() is None and len(z.namelist())==95
        tree=ET.fromstring(z.read('doc.kml'))
        assert len(tree.findall(f'.//{{{NS}}}Point'))==47 and len(tree.findall(f'.//{{{NS}}}LineString'))==8
        for path in assets:
            with Image.open(BytesIO(z.read(path)))as img:img.verify()
    tmp.replace(out)
    print(out,out.stat().st_size)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('panorama',type=Path);parser.add_argument('grid',type=Path)
    parser.add_argument('--walks',type=Path,default=ROOT/'build/walks.json')
    parser.add_argument('--survey',type=Path,default=ROOT/'survey')
    parser.add_argument('--archive',type=Path)
    args=parser.parse_args()
    reg=Register(args.grid)
    poses=read(args.panorama/'survey.json');stations=read(ROOT/'atlas/stations.json')
    assert len(poses)==len(stations)==47
    points=[reg.station(i,p,entry) for i,(p,entry) in enumerate(zip(poses,stations),1)]
    lines=[reg.line(row)for row in read(args.walks)]
    assert [l['properties']['route']for l in lines]==list('ABCEFGHI')
    assert sum(bool(f['properties']['nearby_panorama']) for f in points)==45
    assert reg.error<.001
    print('OSTN15 round trip maximum in metres',reg.error,'| 47 points, 8 lines')
    args.survey.mkdir(exist_ok=True,parents=True)
    reference(points,lines,args.survey)
    if args.archive:make_map(points,lines,args.panorama,args.archive)


if __name__=='__main__':main()
