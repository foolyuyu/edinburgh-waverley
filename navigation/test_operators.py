"""Reproduce camera-marker behaviour with the actual walk and an isolated render target.

Run only in a fresh background Blender process after `python model/district.py`.
The temporary file contains the rig and a single emissive card, no street geometry.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import bpy, json, sys, zipfile
from mathutils import Vector

here=Path(__file__).resolve().parent
build=here.parent/'build'
sys.path[:0]=[str(here),str(here.parent/'model')]
import Waverley as nav
from render_setup import create_camera
from follow import bind,continuous
import edit


def rig():
    assert bpy.app.background and not bpy.data.filepath, 'Use -b --factory-startup'
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    scene.render.fps=24
    with zipfile.ZipFile(build/'city.wv') as z:
        shots=json.loads(z.read('index.json'))['cams']
    for name,frame,pos,target,lens,shift in shots:
        c=create_camera(name,pos,target,lens,shift,scene.collection)
        scene.timeline_markers.new(name,frame=frame).camera=c
    bpy.context.view_layer.update()
    bind(scene,build,scene.collection)
    edit.assemble(scene,scene.collection)
    scene.frame_set(continuous(scene,scene.collection))
    return scene


def exercise(scene):
    nav.register();nav.register()
    window=bpy.context.window
    area=next(a for a in window.screen.areas if a.type=='VIEW_3D')
    region=next(r for r in area.regions if r.type=='UI')
    space=area.spaces.active
    ops=bpy.ops.waverley
    with bpy.context.temp_override(window=window,screen=window.screen,area=area,region=region):
        assert ops.land(frame=20684)=={'FINISHED'}
        assert ops.detach()=={'FINISHED'}
        # A two metre sidestep makes the tiny test card invisible to the original camera.
        view=space.region_3d
        view.view_location+=view.view_rotation@Vector((2.,0.,0.))
        assert ops.save_angle()=={'FINISHED'}
        cam=scene.camera
        nav._search[:]=[(key,title,'')for key,title,_ in nav.catalogue(scene)]
        assert ops.find(choice='S12')=={'FINISHED'} and scene.frame_current==37
        assert ops.find(choice='P'+str(cam.as_pointer()))=={'FINISHED'}
        assert scene.camera==cam and scene.frame_current==76001
        assert cam['waverley_anchor']==20684 and scene.frame_end==75585
        with bpy.context.temp_override(area=area,region=next(r for r in area.regions if r.type=='WINDOW')):
            assert bpy.ops.view3d.walk.poll()
        assert ops.detach()=={'FINISHED'} and ops.save_angle()=={'FINISHED'}
        assert scene.frame_current==76002 and scene.camera['waverley_anchor']==20684
        assert len(nav.catalogue(scene))==343
        nav.goto(scene,space,76001)
    return cam


def card(scene,cam):
    mesh=bpy.data.meshes.new('Reference target')
    mesh.from_pydata([(x*.28,y*.28,-1.)for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]],[],[(0,1,2,3)])
    obj=bpy.data.objects.new('Reference target',mesh)
    scene.collection.objects.link(obj)
    obj.matrix_world=cam.matrix_world.copy()
    material=bpy.data.materials.new('Red')
    material.use_nodes=True
    tree=material.node_tree
    emission=tree.nodes.new('ShaderNodeEmission')
    emission.inputs[0].default_value=(1.,0.,0.,1.)
    tree.links.new(emission.outputs[0],tree.nodes.get('Material Output').inputs[0])
    mesh.materials.append(material)
    scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=1
    scene.cycles.use_denoising=False
    scene.render.resolution_x=32;scene.render.resolution_y=20;scene.render.resolution_percentage=100
    scene.render.film_transparent=True
    scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGBA'
    scene.view_settings.view_transform='Standard'


def photograph(scene,path,expected):
    camera=scene.camera
    scene.render.filepath=str(path)
    bpy.ops.render.render(write_still=True)
    assert scene.camera==camera
    image=bpy.data.images.load(str(path),check_existing=False)
    center=4*(32*10+16)
    rgba=tuple(image.pixels[center:center+4])
    bpy.data.images.remove(image)
    print('Test exposure',scene.frame_current,scene.camera.name,rgba,flush=True)
    if expected:assert min(rgba[0],rgba[3])>.95 and max(rgba[1:3])<.02
    else:assert rgba[3]==0.


def main():
    scene=rig();cam=exercise(scene);card(scene,cam)
    with TemporaryDirectory() as tmp:
        folder=Path(tmp)
        photograph(scene,folder/'own.png',True)
        scene.frame_set(cam['waverley_anchor'])
        assert scene.camera.name.startswith('20684 ')
        photograph(scene,folder/'route.png',False)
        scene.frame_set(76001)
        nav.unregister()
        bpy.ops.wm.save_as_mainfile(filepath=str(folder/'fixture.blend'))
        bpy.ops.wm.open_mainfile(filepath=str(folder/'fixture.blend'),load_ui=False,use_scripts=False)
        restored=bpy.context.scene
        assert restored.frame_current==76001 and restored.camera['waverley_anchor']==20684
        assert restored.frame_end==75585 and len(restored.timeline_markers)==296
        photograph(restored,folder/'reopened.png',True)
    print('Independent photographs survive F12 and reopening without the panel.')


main()
