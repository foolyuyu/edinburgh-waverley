"""Compare every position, orientation, focal length and lens shift on J against its source."""
import bpy,math
from mathutils import Vector
s=bpy.context.scene

def channels(o):
    f={(c.data_path,c.array_index):c for a in (o,o.data) for c in a.animation_data.action.fcurves}
    return [f[p,i].evaluate for p,i in [('location',0),('location',1),('location',2),('rotation_euler',0),('rotation_euler',2),('lens',0),('shift_y',0)]]

def check():
    cam=next(o for o in s.objects if o.name.startswith('J    ') and 'Begin' in o)
    assert s.frame_current==cam['Begin']==48201 and s.camera==cam
    assert s.render.fps==24 and s.frame_end==cam['End']==75585
    source={o.name[0]:o for o in s.objects if 'First frame' in o}
    out=channels(cam);begin=cam['Begin'];count=0
    worst=[0.]*7
    for code in 'AEFI':
        o=source[code];c=channels(o)
        a=o['First frame'];b=o['Final frame']
        for t in range(a,b+1):
            i=begin+t-a
            for j,(f,g) in enumerate(zip(c,out)):
                delta=f(t)-g(i)
                if j==4:delta=math.remainder(delta,math.tau)
                worst[j]=max(abs(delta),worst[j])
            if t in (a,a+1,(a+b)//2,b-1,b):
                s.frame_set(i)
                assert s.camera==cam
                assert (cam.matrix_world.translation-Vector([k(t)for k in c[:3]])).length<.0001
                assert abs(cam.data.lens-c[5](t))<.0001
            count+=1
        begin+=b-a
    assert max(worst)<.0001,worst
    assert begin==cam['End'] and count-3==27385
    assert abs(cam['Distance (m)']-1538.407)<.001
    print('Through walk OK',count-3,'frames incl. three shared joins, max errors',worst,flush=True)
check()
