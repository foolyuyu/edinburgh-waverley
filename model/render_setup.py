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
    m=g.n('Mapping',{'Vector':vec,'Rotation':(0,0,1.386),'Scale':(1.,1.,1.48)})
    e=g.n('TexEnvironment',{'Vector':m.outputs[0]},image=image('kloppenheim_07_puresky_4k.hdr'))
    bg=g.n('Background',{'Color':e.outputs[0],'Strength':3.498})
    # Keep the cool directional light. Replace the thin part of the pre-dawn dome with dense daytime cloud.
    m2=g.n('Mapping',{'Vector':vec,'Rotation':(0,0,1.28),'Scale':(1.,1.,1.726)})
    clouds=g.n('TexEnvironment',{'Vector':m2.outputs[0]},image=image('overcast_soil_puresky.hdr'))
    day=g.n('Background',{'Color':g.mult(clouds.outputs[0],(.798,.902,1.035,1.)),'Strength':1.535})
    rays=g.n('LightPath')
    is_sky=g.math('MAXIMUM',rays.outputs['Is Camera Ray'],rays.outputs['Is Glossy Ray'])
    g.put(out,0,g.n('MixShader',{0:is_sky,1:bg.outputs[0],2:day.outputs[0]}).outputs[0])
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
    rl=cn('RLayers',-1540,240,'Cycles · street')
    def calc(name,x,y,op,value,src):
        m=cn('Math',x,y,name);m.operation=op;m.inputs[1].default_value=value
        wire(src,0 if src!=rl else 'Depth',m,0)
        return m
    # Thin rain over the bridge, a thicker sea haar beyond the ridge. The sky remains ungraded.
    mist=calc('Start over the rail cut',-1270,-293,'MULTIPLY',.001398,rl)
    curve=calc('Valley falloff',-1060,-293,'POWER',2.49,mist)
    limit=calc('Density limit',-860,-293,'MINIMUM',.617,curve)
    horizon=calc('Geometry only',-861,-489,'LESS_THAN',1390.,rl)
    mask=calc('Sky exclusion',-632,-273,'MULTIPLY',1.,limit)
    wire(horizon,0,mask,1)
    mix=cn('MixRGB',-315,220,'Sea mist')
    mix.blend_type='MIX';mix.inputs[2].default_value=(.368,.467,.562,1.)
    wire(mask,0,mix,0);wire(rl,'Image',mix,1)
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
