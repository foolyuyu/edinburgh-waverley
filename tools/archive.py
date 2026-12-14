"""Check file portability, camera handoff and the edit after reopening a packed blend."""
import bpy, json, os, math
from pathlib import Path
from mathutils import Vector
s=bpy.context.scene
def a(path):
    return str(Path(bpy.path.abspath(path)).resolve())
def test_assets():
    names={}
    for obj in list(bpy.data.images)+list(bpy.data.fonts):
        if not obj.filepath or obj.filepath=='<builtin>':continue
        assert obj.packed_file and obj.packed_file.size>1024,(obj.name,obj.filepath)
        assert obj.filepath.startswith('//'),obj.filepath
        if isinstance(obj,bpy.types.Image):
            assert min(obj.size)>1,obj.name
        names[obj.name]=[obj.filepath,obj.packed_file.size]
    assert len(names)>30
    assert not bpy.data.libraries
    assert len(bpy.data.texts)>=6
    assert not [t for t in bpy.data.texts if t.use_module]
    paths=sorted(set(bpy.utils.blend_paths(absolute=False,packed=True)))
    for p in paths:
        assert p.startswith('//') or p=='<builtin>' or not p,p
    print('Image and font resources',len(names),'bytes',sum(n[1] for n in names.values()),flush=True)
    return names
def check():
    stats=dict(resources=test_assets())
    stats['meshes']=len(bpy.data.meshes)
    stats['polygons']=sum(len(m.polygons)for m in bpy.data.meshes)
    stats['objects']=len(bpy.data.objects)
    stats['cameras']=len(bpy.data.cameras)
    stats['images']=len([m for m in bpy.data.images if m.packed_file])
    stats['fonts']=len([m for m in bpy.data.fonts if m.packed_file])
    stats['materials']=len(bpy.data.materials)
    stats['texts']=len(bpy.data.texts)
    stats['collections']=len(bpy.data.collections)
    stats['patinated']=sum(bool(m.uv_layers.get('Patina')) for m in bpy.data.meshes)
    stats['instances']=sum(o.instance_type=='COLLECTION' for o in s.objects)
    print({k:v for k,v in stats.items()if k!='resources'},flush=True)
    assert all(o.instance_collection for o in s.objects if o.instance_type=='COLLECTION')
    f=18001
    deps=bpy.context.evaluated_depsgraph_get()
    for o in sorted([o for o in s.objects if 'Cut in' in o],key=lambda q:q['Cut in']):
        assert f==o['Cut in']
        for t in (f,(f+o['Cut out'])//2,o['Cut out']):
            s.frame_set(t)
            assert s.camera==o,o.name
            assert 15<o.data.lens<65,(t,o.data.lens)
            assert math.isfinite(o.matrix_world.determinant())
            q=o.matrix_world.to_quaternion()
            assert (q@Vector((0.,1.,0.))).z>.76,(t,q)
            p=o.matrix_world.translation
            hit,pt,no,idx,ob,mtx=s.ray_cast(deps,p,q@Vector((0.,0.,-1.)),distance=1.1)
            assert not hit,(o.name,t,ob.name)
        f=o['Cut out']+1
    assert f-1==20580
    assert s.frame_end==max(o['Final frame']for o in s.objects if 'Final frame' in o)
    assert s.frame_end==48117
    print('Film cameras and cuts OK',flush=True)
    if os.getenv('WV_AUDIT'):Path(os.environ['WV_AUDIT']).write_text(json.dumps(stats,indent=2,ensure_ascii=False))
check()
