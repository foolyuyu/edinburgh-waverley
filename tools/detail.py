"""Render angular detail tiles for a street atlas. A second pinhole lens at the same optical centre
yields more samples on the yaw and pitch of interest. Alignment is defined by the rays in world space.
"""
import os,bpy,json,math,time,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'model'))
from render_setup import enable_gpu
from optics import STOPS
folder=Path(os.environ['WV_PANO'])
catalog=json.loads((root/'atlas/stations.json').read_text())
survey=json.loads((folder/'survey.json').read_text())
assert len(catalog)==len(survey)==len(STOPS)
assert [x[0] for x in STOPS]==[x["frame"] for x in survey]
s=bpy.context.scene
s.timeline_markers.clear()
data=bpy.data.cameras.new('Optical centre')
data.clip_start=.05;data.clip_end=1400.
data.sensor_width=36.;data.sensor_fit='HORIZONTAL'
cam=bpy.data.objects.new('Optical centre',data);s.collection.objects.link(cam);s.camera=cam
quality=int(os.environ.get('WV_SPP','24'))
s.render.use_persistent_data=True
s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2
s.cycles.adaptive_min_samples=7;s.cycles.adaptive_threshold=.022
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=97
s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='8'
enable_gpu(s)
ev=s.view_settings.exposure
selected=os.getenv('WV_SELECT','') or ','.join(str(i)for i in range(1,len(catalog)+1))
for t in selected.split(','):
    i=int(t)
    path=folder/('centre-%02d.jpg'%i)
    info=folder/('centre-%02d.json'%i)
    if path.exists() and info.exists() and not os.getenv('WV_FORCE'):continue
    if (folder/'STOP').exists():break
    st=time.time()
    params=survey[i-1]
    fov=catalog[i-1][3]
    lens=18./(math.tan(math.radians(fov*.5))*1.51)
    cam.location=params['position']
    cam.rotation_euler=(math.radians(90.+params['pitch']),0.,-math.radians(params['yaw']))
    data.lens=lens
    s.render.resolution_x=3840 if i==1 else int(os.environ.get('WV_WIDTH','3024'))
    s.render.resolution_y=round(s.render.resolution_x*11/16)
    s.cycles.samples=52 if i==1 else quality
    s.view_settings.exposure=ev+STOPS[i-1][1]
    s.render.filepath=str(folder/'recording.jpg')
    bpy.context.view_layer.update()
    print('STATION',i,lens,params['frame'],flush=True)
    bpy.ops.render.render(write_still=True)
    (folder/'recording.jpg').replace(path)
    info.write_text(json.dumps(dict(lens=lens,shift=0,h=s.render.resolution_y/s.render.resolution_x)))
    with (folder/'optics.tsv').open('a')as f:f.write('%d\t%d\t%d\t%.1f\n'%(i,s.render.resolution_x,s.cycles.samples,time.time()-st))
