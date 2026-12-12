"""Render settings, camera cuts and post processing in Blender 4.5 LTS."""
import bpy,math,os
from math import pi
from mathutils import Vector,Euler
from pathlib import Path
from shaders import image,Graph
def config(scene):
    s=scene
    s.render.engine='CYCLES'
    s.render.resolution_percentage=100
    s.render.resolution_x=2100;s.render.resolution_y=1250
    s.render.image_settings.file_format='PNG'
    s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='16'
    s.render.image_settings.compression=45
    s.render.fps=24
    s.render.film_transparent=False
    s.render.use_file_extension=True
    s.render.use_persistent_data=False
    s.render.filepath='//renders/Waverley_'
    s.cycles.samples=72;s.cycles.use_denoising=True;s.cycles.use_adaptive_sampling=True
    s.cycles.adaptive_threshold=.017;s.cycles.adaptive_min_samples=12
    s.cycles.max_bounces=6;s.cycles.diffuse_bounces=3;s.cycles.glossy_bounces=3
    s.cycles.transmission_bounces=3;s.cycles.transparent_max_bounces=8
    s.cycles.caustics_reflective=False;s.cycles.caustics_refractive=False
    s.cycles.sample_clamp_indirect=6.;s.cycles.blur_glossy=.68
    s.cycles.preview_samples=24;s.cycles.use_preview_denoising=True
    s.view_settings.view_transform='AgX'
    s.view_settings.look='AgX - Medium High Contrast'
    s.view_settings.exposure=.19
    s.view_settings.gamma=1.
    s.unit_settings.system='METRIC'
    s.unit_settings.scale_length=1.
    s.unit_settings.length_unit='METERS'
    s.world=bpy.data.worlds.new('Firth of Forth · low cloud')
    s.world.use_nodes=True
    t=s.world.node_tree;g=Graph(t);t.nodes.clear()
    out=g.n('OutputWorld')
    vec=g.n('TexCoord').outputs['Generated']
    m=g.n('Mapping',{'Vector':vec,'Rotation':(0,0,1.3)})
    e=g.n('TexEnvironment',{'Vector':m.outputs[0]},image=image('kloofendal_overcast_puresky.hdr'))
    bg=g.n('Background',{'Color':e.outputs[0],'Strength':.89})
    g.put(out,0,bg.outputs[0])
    g.tidy(out)
    s.world.mist_settings.start=10.
    s.world.mist_settings.depth=530.
    s.world.mist_settings.falloff='LINEAR'
    bpy.context.view_layer.use_pass_mist=False
    bpy.context.view_layer.use_pass_z=True
    s.use_nodes=True
    nt=s.node_tree;nt.nodes.clear();nodes=nt.nodes
    def cn(t,x,y,name):
        a=nodes.new('CompositorNode'+t);a.location=x,y;a.label=name;a.name=name
        return a
    def wire(a,i,b,j):nt.links.new(a.outputs[i],b.inputs[j])
    rl=cn('RLayers',-760,240,'Cycles · street')
    mist=cn('Math',-480,-90,'Distance haze')
    mist.operation='MULTIPLY';mist.inputs[1].default_value=.00104
    wire(rl,'Depth',mist,0)
    limit=cn('Math',-288,-136,'Maximum veil')
    limit.operation='MINIMUM';limit.inputs[1].default_value=.41
    wire(mist,0,limit,0)
    mix=cn('MixRGB',-250,220,'Cold haar')
    mix.blend_type='MIX';mix.inputs[2].default_value=(.431,.563,.712,1.)
    wire(limit,0,mix,0);wire(rl,'Image',mix,1)
    glow=cn('Glare',40,220,'Damp air')
    glow.glare_type='FOG_GLOW';glow.quality='HIGH'
    if 'Threshold' in glow.inputs:
        glow.inputs['Threshold'].default_value=1.35
        glow.inputs['Strength'].default_value=.13
        glow.inputs['Size'].default_value=.44
    else:
        glow.threshold=1.35;glow.mix=-.87;glow.size=7
    wire(mix,0,glow,0)
    final=cn('Composite',320,220,'AgX')
    wire(glow,0,final,0)
def enable_gpu(scene):
    p=bpy.context.preferences.addons['cycles'].preferences
    for name in ['METAL','OPTIX','HIP','CUDA','ONEAPI']:
        try:
            p.compute_device_type=name;p.refresh_devices()
            if any(dev.type==name for dev in p.devices):
                for dev in p.devices:dev.use=(dev.type==name)
                scene.cycles.device='GPU'
                print('Device',name,flush=True)
                return
        except Exception:continue
    scene.cycles.device='CPU'
def aim(pos,target):
    return (Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
def create_camera(name,position,target,lens,shift,col):
    data=bpy.data.cameras.new(name);data.lens=lens;data.sensor_width=36.;data.clip_start=.05;data.clip_end=1400.
    data.shift_y=shift;data.passepartout_alpha=1.
    obj=bpy.data.objects.new(name,data);col.objects.link(obj)
    obj.location=position;obj.rotation_euler=aim(position,target)
    return obj
def make_light(col,name,p,color,energy,radius=.1,kind='POINT',target=None,dim2=None):
    d=bpy.data.lights.new(name,kind);d.color=color;d.energy=energy;obj=bpy.data.objects.new(name,d)
    col.objects.link(obj);obj.location=p
    if kind=='AREA':
        d.shape='RECTANGLE';d.size=radius;d.size_y=dim2 or radius
    elif kind=='SUN':d.angle=radius
    else:d.shadow_soft_size=radius
    if target is not None:obj.rotation_euler=aim(p,target)
    return obj
def render(scene):
    output=os.getenv('WV_IMAGE','')
    if not output:return
    enable_gpu(scene)
    scene.cycles.samples=int(os.getenv('WV_SPP','5'))
    scene.cycles.adaptive_min_samples=min(8,scene.cycles.samples)
    scene.cycles.adaptive_threshold=float(os.getenv('WV_THR','.014'))
    scene.cycles.use_denoising=True
    scene.render.resolution_x=int(os.getenv('WV_WIDTH','960'))
    scene.render.resolution_y=int(os.getenv('WV_HEIGHT','570'))
    scene.render.image_settings.color_depth=os.getenv('WV_BITS','8')
    scene.render.use_persistent_data=True
    if os.getenv('WV_LOW'):
        scene.cycles.diffuse_bounces=1;scene.cycles.glossy_bounces=1;scene.cycles.max_bounces=3
    for shot in os.getenv('WV_SHOT','1').split(','):
        if shot.isnumeric():
            scene.frame_set(int(shot))
        else:
            scene.camera=bpy.data.objects[shot]
        scene.render.filepath=output.replace('%',shot)
        print('Image',scene.render.filepath,'lens',scene.camera.data.lens,flush=True)
        bpy.ops.render.render(write_still=True)
