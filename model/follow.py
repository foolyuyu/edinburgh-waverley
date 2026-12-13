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
