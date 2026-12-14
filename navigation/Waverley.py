"""Optional, session-local companion to the Waverley street model.

Open the blend first. Pass --python Waverley.py to Blender or run this file once
in the Text Editor. Open the 3D View sidebar (N) and choose Waverley. No handlers,
network, persistent preferences, automatic playback or changes on registration.
"""
import bpy
from bpy.props import IntProperty, EnumProperty, FloatProperty
from mathutils import Quaternion, Vector
from math import atan


CODES='ABCEFGHI'
ROUTES=('威弗利桥','两条石巷','肉市巷','下行到井边','折梯与露台','作家庭院','北岸街','城堡山')
LANDINGS=((48201,'桥上'),(58281,'教堂'),(64785,'老井'),(69969,'尖塔'),(75585,'城门'))
STOPS=(
    (1, '威弗利桥', 'Waverley Bridge'),
    (2, '车站南口', 'The station approach'),
    (3, '市场街环岛', 'Market Street'),
    (6, '科伯恩街下段', 'Lower Cockburn Street'),
    (7, '沃里斯顿巷口', 'Warriston’s Close'),
    (8, '第一道弯', 'The first bend'),
    (4370, '长坡中段', 'The long ascent'),
    (73, '肉市巷上口', 'Fleshmarket corner'),
    (5910, '科伯恩街上段', 'Upper Cockburn Street'),
    (44, '高街的红电话亭', 'High Street'),
    (25, '圣吉尔斯东窗', 'St Giles’ Kirk'),
    (37, '西议会广场', 'West Parliament Square'),
    (98, '沃里斯顿巷石阶', 'Above the stair'),
    (57, '拱道', 'The pend'),
    (59, '律师巷', 'Advocate’s Close'),
    (60, '小巷折角', 'The dogleg'),
    (12, '旧果市与画廊', 'Fruitmarket'),
    (18, '北桥下', 'North Bridge'),
    (16564, '肉市巷石阶', 'Fleshmarket Close'),
    (55, '王子街', 'Princes Street'),
    (97, '铁路切口', 'Across the tracks'),
    (10, '屋顶上方', 'Above the Old Town'),
    (95, '市政厅内院', 'The Royal Exchange'),
    (20602, '乔治四世桥', 'George IV Bridge'),
    (20607, '维多利亚街上口', 'Victoria Street'),
    (20610, '第二道弯', 'The second curve'),
    (20615, '彩色拱廊', 'The coloured arches'),
    (20611, '西弯街', 'The West Bow'),
    (20612, '西弯街老井', 'The Bow Well'),
    (20618, '折梯中段', 'Inside the stair'),
    (20621, '维多利亚露台', 'Victoria Terrace'),
    (20620, '上弯街', 'Upper Bow'),
    (20627, '草布市场街', 'The Lawnmarket'),
    (20631, '斯泰尔夫人巷', 'Lady Stair’s Close'),
    (20635, '作家博物馆', 'The Writers’ Museum'),
    (20639, '蓝龙门廊', 'Wardrop’s Court'),
    (20646, '费舍尔巷', 'Fisher’s Close'),
    (20655, '北岸街', 'North Bank Street'),
    (20691, '苏格兰银行', 'Bank of Scotland'),
    (20664, '尖塔下的岔路', 'The Hub'),
    (20667, '城堡山街', 'Castlehill'),
    (20671, '炮弹屋外', 'Cannonball House'),
    (20673, '城堡广场东端', 'The Esplanade'),
    (20687, '北缘的纪念碑', 'The memorials'),
    (20681, '爱丁堡城堡门楼', 'The Gatehouse'),
    (20684, '门洞里回望老城', 'Within the gateway'),
    (20690, '从城堡俯瞰老城', 'Above Castlehill'),
)


def on_site(scene):
    return scene is not None and 'Continuous walk' in scene


def at(scene,frame):
    """Last bound marker at or before a frame, ignoring the photographic notes."""
    m=max((m for m in scene.timeline_markers if m.camera and m.frame<=frame),
          key=lambda m:m.frame,default=None)
    return m.camera if m else None


def enter_camera(scene,space,camera):
    if space.lock_camera:
        # In this view, walking must never animate or drag the original camera.
        space.lock_camera=False
    scene.camera=camera
    space.camera=camera
    view=space.region_3d
    view.view_perspective='CAMERA'
    view.view_camera_offset=(0.,0.)
    view.view_camera_zoom=13.


def goto(scene,space,frame):
    camera=at(scene,frame)
    if camera is None:raise ValueError('该帧前没有相机标记')
    scene.frame_set(frame)
    enter_camera(scene,space,camera)


def centre(camera):
    data=camera.data
    # Architectural rise on the 36 mm gate shifts the sight line above the optical axis.
    pitch=atan(data.shift_y*data.sensor_width/data.lens)
    q=camera.matrix_world.to_quaternion() @ Quaternion((1.,0.,0.),pitch)
    return camera.matrix_world.translation.copy(),q.normalized()


def detach(space,camera):
    eye,q=centre(camera)
    view=space.region_3d
    space.lock_camera=False
    view.view_perspective='PERSP'
    view.view_rotation=q
    view.view_distance=3.25
    view.view_location=eye+q @ Vector((0.,0.,-view.view_distance))
    space.clip_start=.045
    space.clip_end=1400.
    space.lens=44.


def eye_from_view(view):
    q=view.view_rotation.copy()
    eye=view.view_location + q @ Vector((0.,0.,view.view_distance))
    return eye,q


def expose(scene,space,lens):
    """Pin a new unkeyed still beyond the playback range so F12 cannot revert it."""
    view=space.region_3d
    if view.view_perspective!='PERSP':raise ValueError('请先离开相机，找到自己的视角')
    eye,q=eye_from_view(view)
    current=scene.camera
    anchor=current.get('waverley_anchor',scene.frame_current) if current else scene.frame_current
    fr=max(76001,scene.frame_end+1,max((m.frame for m in scene.timeline_markers),default=0)+1)
    if fr>1048574:raise ValueError('时间轴已到末尾，请先留出一个空帧')
    group=next((c for c in scene.collection.children if c.get('waverley_photographs')),None)
    if group is None:
        group=bpy.data.collections.new('My photographs  •  自选机位')
        scene.collection.children.link(group);group['waverley_photographs']=True
    name=f'P{fr-76000:03}  •  {fr}    /    from {anchor}'
    data=bpy.data.cameras.new(name)
    data.lens=lens;data.sensor_width=36.;data.display_size=.43
    data.clip_start=.05;data.clip_end=1400.
    camera=bpy.data.objects.new(name,data)
    group.objects.link(camera)
    camera.location=eye;camera.rotation_mode='QUATERNION';camera.rotation_quaternion=q
    camera['waverley_anchor']=anchor
    camera['waverley_frame']=fr
    scene.timeline_markers.new(name,frame=fr).camera=camera
    goto(scene,space,fr)
    return camera


def catalogue(scene):
    # Keep the strings alive across Blender's dynamic enum callbacks.
    items=[]
    for n,(fr,cn,en) in enumerate(STOPS,1):
        items.append((f'S{n}',f'站 {n:02}   {cn}  /  {en}    ·    {fr}',fr))
    for m in sorted(scene.timeline_markers,key=lambda m:m.frame):
        if m.camera and 'waverley_anchor' in m.camera:continue
        key='机位' if m.name.split(' ',1)[0].isdecimal() else '章节'
        items.append((f'M{m.frame}',f'{key}   {m.frame}   /   {m.name}',m.frame))
    for c in scene.collection.children:
        if c.get('waverley_photographs'):
            for cam in c.objects:
                if cam.type=='CAMERA'and 'waverley_anchor' in cam:
                    items.append((f'P{cam.as_pointer()}',f'自选   {cam.name}',cam))
    return items


def stop(context):
    if context.screen and context.screen.is_animation_playing:
        bpy.ops.screen.animation_cancel(restore_frame=False)


class StreetTool:
    @classmethod
    def poll(cls,context):
        return on_site(context.scene) and context.area and context.area.type=='VIEW_3D'


class WAVERLEY_OT_land(StreetTool,bpy.types.Operator):
    bl_idname='waverley.land'
    bl_label='转到这个机位'
    bl_description='定位到时间轴上的这一帧，恢复原来的镜头'
    frame: IntProperty(name='Frame',min=1,default=48201)

    def execute(self,context):
        stop(context)
        goto(context.scene,context.space_data,self.frame)
        return {'FINISHED'}


# The enum list has to stay alive while a search is open. Never store object
# references between file loads or save custom settings to the user's preferences.
_search=[]


def options(self,context):
    return _search


class WAVERLEY_OT_find(StreetTool,bpy.types.Operator):
    bl_idname='waverley.find'
    bl_label='寻找街道、站号或相机'
    bl_description='输入中英文地名、站号、帧号或路线章节，定位到三维场景中的原机位'
    bl_property='choice'
    choice: EnumProperty(name='站点',items=options)

    def invoke(self,context,event):
        _search[:]=[(key,title,'') for key,title,_ in catalogue(context.scene)]
        context.window_manager.invoke_search_popup(self)
        return {'RUNNING_MODAL'}

    def execute(self,context):
        scene=context.scene;space=context.space_data
        key=self.choice
        sel=next((o for k,title,o in catalogue(scene) if k==key),None)
        if sel is None:return {'CANCELLED'}
        stop(context)
        if isinstance(sel,int):goto(scene,space,sel)
        else:
            marker=next((m for m in scene.timeline_markers if m.camera==sel),None)
            if marker is None:
                self.report({'WARNING'},'该机位的时间标记已删除，请重新绑定相机')
                return {'CANCELLED'}
            goto(scene,space,marker.frame)
        return {'FINISHED'}


class WAVERLEY_OT_detach(StreetTool,bpy.types.Operator):
    bl_idname='waverley.detach'
    bl_label='从当前镜头出发'
    bl_description='保留视点与中心视线，解锁为普通透视视口。此时可以环顾或开始步行'

    def execute(self,context):
        stop(context);space=context.space_data
        if space.region_3d.view_perspective!='CAMERA':return {'CANCELLED'}
        camera=space.camera if space.use_local_camera else context.scene.camera
        if not camera or camera.type!='CAMERA':return {'CANCELLED'}
        detach(space,camera)
        return {'FINISHED'}


class WAVERLEY_OT_walk(StreetTool,bpy.types.Operator):
    bl_idname='waverley.walk'
    bl_label='自由步行'
    bl_description='在普通视口启动 Blender 步行模式。鼠标环顾，WASD 移动，左键结束，Esc 撤回'

    def invoke(self,context,event):
        stop(context)
        space=context.space_data
        if space.region_3d.view_perspective=='CAMERA':
            camera=space.camera if space.use_local_camera else context.scene.camera
            if not camera or camera.type!='CAMERA':return {'CANCELLED'}
            detach(space,camera)
        if space.region_3d.view_perspective!='PERSP':
            self.report({'INFO'},'请先回到相机或透视视图')
            return {'CANCELLED'}
        reg=next((r for r in context.area.regions if r.type=='WINDOW'),None)
        if not reg:return {'CANCELLED'}
        with context.temp_override(area=context.area,region=reg):
            if not bpy.ops.view3d.walk.poll():
                self.report({'INFO'},'已进入自由视角。可从视图菜单选择 Walk Navigation')
                return {'FINISHED'}
            bpy.ops.view3d.walk('INVOKE_DEFAULT')
        return {'FINISHED'}


class WAVERLEY_OT_save_angle(StreetTool,bpy.types.Operator):
    bl_idname='waverley.save_angle'
    bl_label='新建自选相机'
    bl_description='按当前眼位、朝向和所选焦距创建独立相机。按 F12 渲染，另存工程保留它'
    bl_options={'UNDO'}

    def execute(self,context):
        stop(context)
        try:cam=expose(context.scene,context.space_data,context.window_manager.waverley_lens)
        except ValueError as exc:
            self.report({'WARNING'},str(exc));return {'CANCELLED'}
        self.report({'INFO'},cam.name+'   /   F12 渲染')
        return {'FINISHED'}


def shortcut(ui,frame,title):
    ui.operator('waverley.land',text=title).frame=frame


class WAVERLEY_PT_street(StreetTool,bpy.types.Panel):
    bl_label='爱丁堡，雨后'
    bl_space_type='VIEW_3D'
    bl_region_type='UI'
    bl_category='Waverley'

    def draw(self,context):
        s=context.scene;space=context.space_data;ui=self.layout
        frame=s.frame_current
        cam=space.camera if space.use_local_camera else s.camera
        rv=space.region_3d
        eye=None
        if rv.view_perspective=='CAMERA' and cam and cam.type=='CAMERA':
            eye=cam.matrix_world.translation
        elif rv.view_perspective=='PERSP':eye=eye_from_view(rv)[0]
        if eye is not None:ui.label(text=f'{frame:05d}    /    {60+eye.z:.1f} m    /    镜头高程')
        ui.operator('waverley.find',icon='VIEWZOOM')
        ui.separator()
        ui.label(text='连续步行   /   J     ·     19′ 01″')
        grid=ui.grid_flow(row_major=True,columns=3,even_columns=True,align=True)
        for fr,title in LANDINGS:shortcut(grid,fr,title)
        shortcut(grid,1,'主机位')
        ui.label(text='分段路线   /   空格播放')
        grid=ui.grid_flow(row_major=True,columns=2,even_columns=True,align=True)
        for code,title in zip(CODES,ROUTES):
            camera=next((m.camera for m in s.timeline_markers if m.camera and m.name.startswith(code+'    ') and 'First frame'in m.camera),None)
            if camera:shortcut(grid,int(camera['First frame']),code+'  '+title)
        ui.separator()
        ui.label(text='离开路线   /   自由取景')
        if rv.view_perspective=='CAMERA':ui.operator('waverley.detach',icon='VIEW_PERSPECTIVE')
        ui.operator('waverley.walk',icon='ORIENTATION_VIEW')
        anchor=cam.get('waverley_anchor',frame) if cam else frame
        shortcut(ui,anchor,'回到时间轴相机')
        ui.label(text='WASD 移动，左键确认，Esc 撤回')
        ui.separator()
        ui.prop(context.window_manager,'waverley_lens',text='新镜头  mm')
        row=ui.row();row.enabled=rv.view_perspective=='PERSP'
        row.operator('waverley.save_angle',icon='CAMERA_DATA')
        if cam and 'waverley_anchor' in cam:ui.label(text='F12 渲染  /  另存工程保留相机')


classes=(WAVERLEY_OT_land,WAVERLEY_OT_find,WAVERLEY_OT_detach,WAVERLEY_OT_walk,WAVERLEY_OT_save_angle,WAVERLEY_PT_street)


def unregister():
    for cls in reversed(classes):
        prior=getattr(bpy.types,cls.__name__,None)
        if prior:bpy.utils.unregister_class(prior)
    if hasattr(bpy.types.WindowManager,'waverley_lens'):
        del bpy.types.WindowManager.waverley_lens
    _search.clear()


def register():
    unregister()
    bpy.types.WindowManager.waverley_lens=FloatProperty(name='Lens',default=32.,min=12.,max=135.,precision=1,options={'SKIP_SAVE'})
    for cls in classes:bpy.utils.register_class(cls)


if __name__=='__main__':register()
