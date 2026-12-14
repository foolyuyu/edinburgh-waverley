"""Make three off-axis photographs in a temporary copy of the full, packed district.

Run in a separate background Blender on the unedited release. The original file
is never overwritten. An existing output directory is never reused.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from math import radians
import os
import sys

import bpy
from mathutils import Quaternion, Vector

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here), str(here.parent / 'model')]
import Waverley as nav
from render_setup import enable_gpu

# Anchor, rightward displacement in metres, counterclockwise turn from above,
# pitch change in degrees, and focal length in mm. Displacements are in plan.
PHOTOS = [
    (51237, -.62, -24., 4., 29.),
    (62596, -.75, -156., -2., 30.5),
    (73965, 1.65, -176., -2., 46.),
]


def take_angles(scene):
    window = bpy.context.window
    area = next(a for a in window.screen.areas if a.type == 'VIEW_3D')
    region = next(r for r in area.regions if r.type == 'UI')
    view = area.spaces.active.region_3d
    ops = bpy.ops.waverley
    poses = []
    with bpy.context.temp_override(window=window, screen=window.screen, area=area, region=region):
        for i, (anchor, step, turn, rise, lens) in enumerate(PHOTOS):
            assert ops.land(frame=anchor) == {'FINISHED'}
            original = scene.camera
            assert original.name.startswith('J    ')
            before = original.matrix_world.copy()
            assert ops.detach() == {'FINISHED'}
            eye, q = nav.eye_from_view(view)
            right = q @ Vector((1., 0., 0.))
            right.z = 0.
            eye += right.normalized() * step
            aim = Quaternion((0., 0., 1.), radians(turn)) @ q @ Quaternion((1., 0., 0.), radians(rise))
            view.view_rotation = aim
            view.view_location = eye + aim @ Vector((0., 0., -view.view_distance))
            bpy.context.window_manager.waverley_lens = lens
            assert ops.save_angle() == {'FINISHED'}
            bpy.context.view_layer.update()
            camera = scene.camera
            assert camera != original
            assert camera['waverley_anchor'] == anchor and scene.frame_current == 76001 + i
            assert (camera.matrix_world.translation - eye).length < .0001
            poses.append((anchor, scene.frame_current, tuple(eye), tuple(aim), lens))
            # J is animated. Check it at its original time, not at the new marker.
            scene.frame_set(anchor)
            assert scene.camera == original and original.matrix_world == before
            scene.frame_set(76001 + i)
            assert scene.camera == camera
    return poses


def render_reopened(scene, poses, folder):
    assert not hasattr(bpy.types.WindowManager, 'waverley_lens')
    assert scene.frame_end == 75585 and len(scene.timeline_markers) == 297
    assert len([m for m in bpy.data.images if m.packed_file]) == 39
    enable_gpu(scene)
    scene.render.resolution_x = 1500
    scene.render.resolution_y = 914
    scene.render.resolution_percentage = 100
    scene.render.use_persistent_data = True
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_depth = '8'
    scene.cycles.samples = 48
    scene.cycles.use_denoising = True
    for anchor, frame, xyz, rotation, lens in poses:
        scene.frame_set(anchor)
        assert scene.camera.name.startswith('J    ')
        scene.frame_set(frame)
        camera = scene.camera
        assert camera['waverley_anchor'] == anchor and camera['waverley_frame'] == frame
        assert not camera.animation_data and not camera.data.animation_data
        assert abs(camera.data.lens - lens) < .0001
        assert (camera.matrix_world.translation - Vector(xyz)).length < .0001
        assert abs(camera.matrix_world.to_quaternion().dot(Quaternion(rotation))) > .999999
        deps = bpy.context.evaluated_depsgraph_get()
        eye = camera.matrix_world.translation
        down = scene.ray_cast(deps, eye, Vector((0., 0., -1.)), distance=3.)
        axis = Quaternion(rotation) @ Vector((0., 0., -1.))
        assert down[0] and 1.25 < eye.z - down[1].z < 2.1, (anchor, down[:2])
        assert not scene.ray_cast(deps, eye, axis, distance=1.1)[0]
        output = folder / f'from-{anchor}.png'
        scene.render.filepath = str(output)
        bpy.ops.render.render(write_still=True)
        assert scene.camera == camera and output.stat().st_size > 10000
        print('Photographed', frame, 'from', anchor, 'eye height', eye.z - down[1].z, flush=True)


def main():
    scene = bpy.context.scene
    assert bpy.app.background and bpy.data.filepath and nav.on_site(scene)
    assert scene.frame_current == 48201 and len(scene.timeline_markers) == 294
    folder = Path(os.environ.get('WV_PHOTOS', here.parent / 'build/sidewalk')).resolve()
    folder.mkdir(parents=True, exist_ok=False)
    with TemporaryDirectory(prefix='Waverley-') as tmp:
        path = str(Path(tmp) / 'photographs.blend')
        nav.register()
        try:
            poses = take_angles(scene)
        finally:
            nav.unregister()
        assert bpy.ops.wm.save_as_mainfile(filepath=path, copy=True, compress=True) == {'FINISHED'}
        assert bpy.ops.wm.open_mainfile(filepath=path, load_ui=False, use_scripts=False) == {'FINISHED'}
        render_reopened(bpy.context.scene, poses, folder)
    print('Three independent viewpoints preserved in a temporary copy of the district.', flush=True)


if __name__ == '__main__':
    main()
