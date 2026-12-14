"""Run in a separate background Blender process on the packed model. Never save."""
import bpy,sys,os,json,math
from pathlib import Path
from mathutils import Vector
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here),str(here.parent/'model')]
from optics import STOPS
import Waverley as nav


def check():
    s=bpy.context.scene
    space=next(a.spaces.active for screen in bpy.data.screens for a in screen.areas if a.type=='VIEW_3D')
    view=space.region_3d
    assert nav.on_site(s) and s.frame_current==48201
    markers=[(m.name,m.frame,m.camera) for m in s.timeline_markers]
    end=s.frame_end
    total=len(bpy.data.cameras)
    nav.register();nav.register()
    assert hasattr(bpy.types.WindowManager,'waverley_lens')
    assert len([c for c in nav.classes if getattr(bpy.types,c.__name__,None)])==len(nav.classes)
    catalog=nav.catalogue(s)
    assert len(set(a for a,_,_ in catalog))==len(catalog)
    assert len(catalog)==len(markers)+47
    official=json.loads((here.parent/'atlas/stations.json').read_text())
    assert list(nav.STOPS)==[(a[0],b[1],b[0]) for a,b in zip(STOPS,official)]
    assert all(any(cam and name.startswith(code+'    ')and 'First frame'in cam for name,_,cam in markers)for code in nav.CODES)
    source=Path(os.environ.get('WV_PANO',here.parent/'build/panorama'))/'survey.json'
    points={p['frame']:p for p in json.loads(source.read_text())}if source.exists() else {}
    refs={fr for _,fr,_ in markers}|{fr for fr,*_ in nav.STOPS}|{fr for fr,_ in nav.LANDINGS}
    low=1.;worst=0.;angle=0.
    for frame in sorted(refs):
        s.frame_set(frame);camera=s.camera
        assert nav.at(s,frame)==camera,(frame,camera,nav.at(s,frame))
        nav.goto(s,space,frame)
        assert space.camera==s.camera==camera and view.view_perspective=='CAMERA'
        mat=camera.matrix_world.copy();data=camera.data
        fwd=Vector((0.,data.shift_y*data.sensor_width/data.lens,-1.)).normalized()
        ref=mat.to_quaternion()@fwd
        nav.detach(space,camera)
        assert view.view_perspective=='PERSP' and not space.lock_camera
        p,q=nav.eye_from_view(view)
        worst=max(worst,(p-mat.translation).length)
        angle=max(angle,(ref-q@Vector((0.,0.,-1.))).length)
        assert camera.matrix_world==mat
        if frame in points:
            record=points[frame];assert (p-Vector(record['position'])).length<.00025
            a,b=map(math.radians,(record['yaw'],record['pitch']))
            axis=Vector((math.sin(a)*math.cos(b),math.cos(a)*math.cos(b),math.sin(b)))
            assert (axis-ref).length<.00004,(frame,axis,ref)
    assert worst<.0002 and angle<.00001,(worst,angle)
    print('Detached and returned',len(refs),'views, max position delta',worst,'max ray delta',angle,flush=True)
    for index,frame in enumerate((48201,30079,20684)):
        nav.goto(s,space,frame);original=s.camera;before=original.matrix_world.copy()
        nav.detach(space,original);view.view_location+=Vector((.32,-.235,.05))
        pos,rot=nav.eye_from_view(view)
        cam=nav.expose(s,space,31.5)
        bpy.context.view_layer.update()
        assert (cam.matrix_world.translation-pos).length<.0001
        assert not cam.animation_data and not cam.data.animation_data and cam.data.lens==31.5
        assert cam!=original
        assert any(item is cam or item==cam for _,_,item in nav.catalogue(s))
        assert cam['waverley_frame']==76001+index==s.frame_current
        assert cam['waverley_anchor']==frame
        assert len(nav.catalogue(s))==len(catalog)+index+1
        assert nav.at(s,s.frame_current)==cam and s.camera==space.camera==cam
        nav.goto(s,space,cam['waverley_anchor']);assert s.camera==original and original.matrix_world==before
        nav.goto(s,space,cam['waverley_frame']);assert s.camera==cam
    assert s.frame_end==end and len(s.timeline_markers)==len(markers)+3
    assert markers==[(m.name,m.frame,m.camera) for m in s.timeline_markers if m.frame<=end]
    assert len(bpy.data.cameras)==total+3
    nav.unregister()
    assert not hasattr(bpy.types.WindowManager,'waverley_lens')
    print('Search',len(catalog),'choices, three independent photographs, original markers and playback range unchanged')

check()
