"""Take true equirectangular photographs of the packed scene. +Y faces the image centre."""
import bpy,os,math,sys,time,json
from pathlib import Path
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'model'))
from render_setup import enable_gpu
out=Path(os.environ['WV_PANO']).resolve();out.mkdir(exist_ok=True,parents=True)
s=bpy.context.scene
# list of frame numbers in the order in which they appear on the walking map
STATIONS=[1,2,3,6,7,8,4370,73,5910,44,25,37,98,57,59,60,12,18,16564,55,97,10,95]
all_views=[]
for src in STATIONS:
    s.frame_set(src);o=s.camera;cam=o.matrix_world
    # Reconstruct the centre ray, including vertical perspective control on the architectural lenses.
    v=cam.to_quaternion()@Vector((0.,o.data.shift_y*36./o.data.lens,-1.)).normalized()
    all_views.append(dict(frame=src,position=[round(x,4)for x in cam.translation],
                     pitch=round(math.degrees(math.asin(v.z)),3),yaw=round(math.degrees(math.atan2(v.x,v.y)),3)))
(out/'survey.json').write_text(json.dumps(all_views,indent=2,ensure_ascii=False))
s.timeline_markers.clear()
c=bpy.data.cameras.new('360')
c.type='PANO';c.panorama_type='EQUIRECTANGULAR'
c.clip_start=.05;c.clip_end=1400
a=bpy.data.objects.new('360',c);s.collection.objects.link(a)
a.rotation_euler=(math.pi/2,0.,0.)
s.camera=a
s.render.use_persistent_data=True
s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='8'
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=97
s.cycles.use_denoising=True;s.cycles.adaptive_threshold=.019
s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2
s.cycles.adaptive_min_samples=7
enable_gpu(s)
start=s.view_settings.exposure
for i in os.environ.get('WV_SELECT',','.join(str(i)for i in range(1,len(all_views)+1))).split(','):
    i=int(i);dest=out/('%02d.jpg'%i)
    if dest.exists() and dest.stat().st_size>1024 and not os.getenv('WV_FORCE'):continue
    if (out/'STOP').exists():break
    begin=time.time()
    cam=all_views[i-1];a.location=cam['position']
    fw=int(os.environ.get('WV_WIDTH','5120'))
    s.render.resolution_x=fw;s.render.resolution_y=fw//2
    s.cycles.samples=int(os.environ.get('WV_SPP','24'))
    s.view_settings.exposure=start+{4:.18,5:.23,6:.26,7:.28,8:.26,9:.16,13:.39,14:.52,15:.43,16:.34,19:.49,23:.21}.get(i,.068)
    s.render.filepath=str(out/'panorama.jpg')
    bpy.context.view_layer.update()
    print('STATION',i,cam,flush=True)
    bpy.ops.render.render(write_still=True)
    (out/'panorama.jpg').replace(dest)
    with (out/'progress.tsv').open('a') as f:f.write('%d\t%d\t%d\t%.1f\n'%(i,fw,s.cycles.samples,time.time()-begin))
