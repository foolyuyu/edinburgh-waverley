"""Import named mesh packets into Blender without dependencies other than Blender itself."""
import bpy,os,sys,math,time,json,zipfile
from pathlib import Path
import numpy as np
from mathutils import Vector,Euler
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from shaders import material
from render_setup import *
ROOT=Path(__file__).resolve().parents[1]
BUILD=Path(os.environ.get('WV_BUILD',ROOT/'build')).resolve()
t=time.time()
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.name='Edinburgh • After Rain'
config(s)
@lru_cache(None)
def collection(path):
    if not path:return s.collection
    parent,_,n=path.rpartition('/')
    par=collection(parent)
    c=bpy.data.collections.new(n)
    c.color_tag='COLOR_0'+str(1+sum(map(ord,path.split('/')[0]))%8)
    par.children.link(c)
    return c
def loadmesh(z,id,entry):
    def arr(k,tp):return np.frombuffer(z.read(str(id)+'/'+k),dtype=tp)
    path,_,n=entry['name'].rpartition('/')
    verts=arr('verts',np.float32).reshape(-1,3)
    indices=arr('tri',np.int32)
    starts=arr('sides',np.int32)
    loc=((verts.max(axis=0)+verts.min(axis=0))*.5).round(2)
    me=bpy.data.meshes.new(n)
    me.vertices.add(len(verts));me.vertices.foreach_set('co',(verts-loc).flatten())
    me.loops.add(len(indices));me.loops.foreach_set('vertex_index',indices)
    me.polygons.add(len(starts));me.polygons.foreach_set('loop_start',starts)
    for k in entry['mats']:me.materials.append(material(k))
    me.polygons.foreach_set('material_index',arr('mat',np.uint16).astype(np.int32))
    me.polygons.foreach_set('use_smooth',arr('smooth',np.bool_))
    uv=me.uv_layers.new(name='Metres',do_init=False);uv.data.foreach_set('uv',arr('uv',np.float32))
    if entry.get('runoff'):
        dirt=me.uv_layers.new(name='Patina',do_init=False)
        dirt.data.foreach_set('uv',arr('runoff',np.float32))
        me.uv_layers.active_index=0
        me.uv_layers[0].active_render=True
    me.update(calc_edges=True)
    ob=bpy.data.objects.new(n,me);ob.location=loc
    ob['district_path']=path;ob['part']=n
    collection(path).objects.link(ob)
    return ob
@lru_cache(None)
def font(f):return bpy.data.fonts.load(str(ROOT/'assets/fonts'/(f+'.ttf')),check_existing=True)
@lru_cache(None)
def lettering(body,h,mat,ft,e,align):
    c=bpy.data.curves.new(body,'FONT');c.font=font(ft)
    c.body=body;c.align_x=align;c.align_y='CENTER'
    c.size=h;c.extrude=e;c.resolution_u=2 if h<.06 else 3 if h<.15 else 4;c.fill_mode='BOTH'
    c.materials.append(material(mat))
    return c
def textob(desc):
    path,body,loc,a,h,mat,ft,ll,e,align=desc
    c=lettering(body,h,mat,ft,e,align)
    obj=bpy.data.objects.new(body,c)
    collection(path).objects.link(obj);obj.location=loc;obj.rotation_euler=(math.pi*.5,0,a if not isinstance(a,list) else 0.)
    if path.endswith('/Inscriptions'):
        obj.rotation_euler=tuple(a)
    if path.endswith('/Vertical'):
        obj.rotation_mode='QUATERNION'
        obj.rotation_quaternion=Euler((math.pi*.5,0,a)).to_quaternion() @ Euler((0,0,math.pi*.5)).to_quaternion()
    return obj,ll
def newcopy(desc):
    path,source,loc,ang,scale,name=desc
    o=bpy.data.objects.new(name,None)
    o.instance_type='COLLECTION';o.instance_collection=collection(source)
    o.empty_display_size=.12;o.location=loc;o.rotation_euler=ang if isinstance(ang,list) else (0,0,ang)
    o.scale=scale;collection(path).objects.link(o)
def build():
    with zipfile.ZipFile(BUILD/'city.wv') as z:
        data=json.loads(z.read('index.json'))
        for i,en in enumerate(data['mesh']):loadmesh(z,i,en)
    print('Mesh read',time.time()-t,len(data['mesh']),sum(x['faces'] for x in data['mesh']),flush=True)
    txt=[textob(x) for x in data['text']]
    bpy.context.view_layer.update()
    widths=[(max(q[0] for q in o.bound_box)-min(q[0] for q in o.bound_box)) for o,ll in txt]
    for (o,ll),a in zip(txt,widths):
        if ll and a>ll:o.scale.x=ll/a
    for d in data['dupes']:newcopy(d)
    if data['dupes'] and bpy.data.collections.get('Library'):
        c=collection('Library');s.collection.children.unlink(c);c.use_fake_user=True
    for path,*d in data['lights']:make_light(collection(path+'/Light'),*d)
    sky=collection('00  Photography/Available light')
    make_light(sky,'Break in cloud',(60,90,110),(1.,.83,.66),.56,.68,'SUN',(0,0,0))
    cams=collection('00  Photography/Vantage points')
    for name,fr,p,target,lens,shift in data['cams'] or [['01  Bridge',1,[6.7,83.,1.68],[4.,0.,6.],42,0]]:
        c=create_camera(name,p,target,lens,shift,cams)
        if fr:
            s.timeline_markers.new(name,frame=fr).camera=c
        if not s.camera:s.camera=c
    s.frame_end=max(1,*[m.frame for m in s.timeline_markers])
    launch=1
    if 'Walks' in data['properties']:
        from follow import bind,continuous
        s.frame_end=max(s.frame_end,bind(s,BUILD,collection('00  Photography/Walking routes')))
        s.sync_mode='FRAME_DROP'
        import edit, handoff
        editlist=edit.assemble(s,collection('00  Photography/Film • After Rain'))
        s.frame_end=max(s.frame_end,editlist[-1]['end'])
        (BUILD/'edit.json').write_text(json.dumps(editlist,ensure_ascii=False,indent=2))
        launch=continuous(s,collection('00  Photography/Through walk • press Space'))
        handoff.guide(s,editlist)
    s.frame_set(launch)
    for name,val in data['properties'].items():s[name]=val
    for screen in bpy.data.screens:
        for a in screen.areas:
            if a.type=='VIEW_3D':
                sp=a.spaces.active;sp.clip_start=.045;sp.clip_end=1400;sp.lens=32
                sp.shading.type='SOLID';sp.shading.color_type='MATERIAL';sp.shading.light='STUDIO'
                sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD'
                sp.shading.studiolight_rotate_z=1.07
                sp.overlay.show_overlays=False
                # Retain an eye-level free view on leaving the camera with Numpad 0.
                r=sp.region_3d
                q=s.camera.matrix_world.to_quaternion()
                r.view_rotation=q;r.view_distance=4.5
                r.view_location=s.camera.matrix_world.translation+q@Vector((0.,0.,-4.5))
                sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=13
            if a.type=='OUTLINER':
                a.spaces.active.show_restrict_column_viewport=True
    print('Complete',len(bpy.data.objects),'objects',len(bpy.data.materials),'materials',time.time()-t,flush=True)
build()
if os.getenv('WV_FILE'):
    bpy.context.preferences.filepaths.save_version=0
    if os.getenv('WV_PACK'):
        import handoff
        handoff.pack()
    bpy.ops.wm.save_as_mainfile(filepath=os.environ['WV_FILE'],compress=bool(os.getenv('WV_PACK')),relative_remap=False)
render(s)
