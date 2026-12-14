"""Bake navigation splines as editable native Blender animation."""
import bpy,json,numpy as np
from render_setup import create_camera

def curves(id,name,tracks,values):
    # Blender 4.5 one slot per animated data block. All key times are integral frames.
    action=bpy.data.actions.new(name)
    id.animation_data_create()
    for path,axis,column in tracks:
        curve=action.fcurves.new(path,index=axis)
        points=curve.keyframe_points
        points.add(count=len(values))
        points.foreach_set('co',values[:,[0,column]].astype('f').ravel())
        for p in points:
            p.interpolation='BEZIER'
            p.handle_left_type=p.handle_right_type='AUTO_CLAMPED'
        curve.update()
    id.animation_data.action=action
    return action
def bind(s,folder,col):
    routes=json.loads((folder/'walks.json').read_text())
    for run in routes:
        name=run['name']
        keys=np.array(run['keys'])
        pos=keys[0,1:4]
        cam=create_camera(name,pos,pos+[0.,-1.,.03],keys[0,6],keys[0,7],col)
        cam['First frame']=int(run['start'])
        cam['Final frame']=int(run['end'])
        cam['Path length (m)']=float(run['metres'])
        cam.data.display_size=.57
        cam.rotation_euler=(keys[0,4],0.,keys[0,5])
        curves(cam,name+'  /  Eye',[('location',i,1+i)for i in range(3)]+[('rotation_euler',0,4),('rotation_euler',2,5)],keys)
        curves(cam.data,name+'  /  Lens',[('lens',0,6),('shift_y',0,7)],keys)
        s.timeline_markers.new(name,frame=run['start']).camera=cam
        for fr,chapter in run['chapters']:s.timeline_markers.new(chapter,frame=fr)
        print('Walk',name,len(keys),'knots',run['metres'],'metres',flush=True)
    return routes[-1]['end']

def continuous(scene,col):
    """One uninterrupted walk. Sample the seven source channels in local frame time.

    The editable splines stay in A/E/F/I. Bake the evaluated poses at 24 Hz so that
    joining chapters cannot change the Bezier handles near a landing or a railing.
    """
    from math import tau
    src={o.name[0]:o for o in scene.objects if 'First frame' in o}
    start=t=48201
    pose=[('location',0,1),('location',1,2),('location',2,3),('rotation_euler',0,4),('rotation_euler',2,5)]
    glass=[('lens',0,6),('shift_y',0,7)]
    values=[];length=0.;handover=[]
    for code in 'AEFI':
        o=src[code]
        f={(c.data_path,c.array_index):c for obj in (o,o.data) for c in obj.animation_data.action.fcurves}
        channels=[f[path,i].evaluate for path,i,colno in pose+glass]
        first=o['First frame'];last=o['Final frame']
        length+=o['Path length (m)']
        offset=0.
        handover.append((t,code,o.name[5:]))
        if values:
            offset=tau*round((values[-1][5]-channels[4](first))/tau)
            values.pop()
        for fr in range(first,last+1):
            row=[t+fr-first]+[sample(fr) for sample in channels]
            row[5]+=offset
            values.append(row)
        t+=last-first
    v=np.array(values);title='J    Waverley Bridge to the Castle Gate'
    cam=create_camera(title,v[0,1:4],v[0,1:4]+[0.,-1.,.03],v[0,6],v[0,7],col)
    cam.data.display_size=.6
    cam.rotation_euler=(v[0,4],0.,v[0,5])
    cam['Sources']='A + E + F + I, baked at 24 fps'
    cam['Distance (m)']=round(length,3)
    cam['Begin']=start;cam['End']=t
    for target,tracks,suffix in ((cam,pose,'Eye'),(cam.data,glass,'Lens')):
        action=bpy.data.actions.new(title+'  /  '+suffix)
        target.animation_data_create()
        for path,i,j in tracks:
            fc=action.fcurves.new(path,index=i)
            fc.keyframe_points.add(len(v))
            fc.keyframe_points.foreach_set('co',v[:,[0,j]].astype('f').ravel())
            for point in fc.keyframe_points:point.interpolation='LINEAR'
            fc.update()
        target.animation_data.action=action
    for frame,code,name in handover:
        m=scene.timeline_markers.new('J · '+code+'    '+name,frame=frame)
        if frame==start:m.camera=cam
    scene['Continuous walk']='J    %d–%d   /   %.3f km'%(start,t,length/1000.)
    scene.frame_end=t
    print('Through walk',start,t,len(values),length,flush=True)
    return start
