"""An assembly of moving views. Distances and speeds are in metres and frames at 24 fps."""
from mathutils import Vector, Euler
from render_setup import create_camera, aim
from follow import curves
import numpy as np, math, json

START=18001
# title, source frame, duration, playback speed, exposure trim, sound perspective
# A photograph with a move is specified by its initial view number and a world-space displacement.
CUTS=[
 ('Waverley Bridge',101,6,1.,0.,'bridge'),
 ('The station lamps',858,4.5,.94,.06,'bridge'),
 ('Railway cutting',66,4,(4.6,-1.6,.93),.10,'rail'),
 ('Market Street',1833,5,1.28,.13,'bridge'),
 ('The roundabout',2338,5,1.17,.14,'road'),
 ('Cockburn Street',2646,5,1.16,.27,'road'),
 ('Coffee at the window',75,4,(-.22,-.75,.08),.34,'cafe'),
 ('The foot of the steps',3060,4.5,1.17,.31,'road'),
 ('Warriston’s Close',10325,5,1.06,.48,'steps'),
 ('The old pend',11848,5,1.,.43,'passage'),
 ('Advocate’s Close',12887,5.5,1.14,.37,'passage'),
 ('Down to the valley',13476,4.5,1.11,.38,'steps'),
 ('The long ascent',3631,5.5,1.32,.32,'road'),
 ('After the bend',4231,4,1.24,.31,'road'),
 ('North Bridge',15466,4.5,1.03,.12,'rail'),
 ('Fleshmarket Close',15954,4.5,1.15,.51,'steps'),
 ('The last flight',17046,4.5,1.12,.39,'steps'),
 ('The curved corner',73,4,(1.12,-1.125,.077),.27,'cafe'),
 ('The High Street',6833,5.5,1.31,.14,'mile'),
 ('St Giles’ Kirk',7616,5.5,1.16,.16,'mile'),
 ('West Parliament Square',37,4.5,(2.72,.46,-.09),.18,'mile'),
 ('Above the railway',10,7,(12.23,-5.34,4.74),.0,'wind')]
def cutlist():
    start=START
    for n,(name,frame,dur,speed,trim,sound) in enumerate(CUTS,1):
        count=round(dur*24)
        yield dict(id=n,name=name,source=frame,start=start,end=start+count-1,frames=count,
                   speed=speed,trim=trim,sound=sound)
        start+=count
def assemble(scene,col):
    sources={m.frame:m.camera for m in scene.timeline_markers if m.camera}
    out=[]
    for shot in cutlist():
        a,b=shot['start'],shot['end']
        fr=shot['source'];step=shot['speed']
        src=sources[max(t for t in sources if t<=fr)]
        name='D%02d  '%shot['id']+shot['name']
        def graph(obj):
            return {(f.data_path,f.array_index):f for f in obj.animation_data.action.fcurves}
        keys=[]
        if isinstance(step,tuple):
            base=src.location.copy()
            motion=Vector(step)
            pivot=base+src.rotation_euler.to_quaternion()@Vector((0,0,-{66:129,75:4.68,73:19.38,37:42.7,10:153.}[fr]))
        else:
            rot=graph(src);lens=graph(src.data)
        for i in list(range(a,b,3))+[b]:
            t=(i-a)/(b-a)
            if isinstance(step,tuple):
                travel=(t-.5)*(.78+.22*4*t*(1-t)) if fr==10 else (t-.5)
                p=base+motion*travel
                r=aim(p,pivot+motion*travel*.42)
                row=[i,*p,r.x,r.z,src.data.lens,src.data.shift_y]
            else:
                u=fr+(i-a)*step
                assert u<=src['Final frame']
                p=[rot['location',j].evaluate(u) for j in range(3)]
                row=[i,*p,rot['rotation_euler',0].evaluate(u),rot['rotation_euler',2].evaluate(u),
                     lens['lens',0].evaluate(u),lens['shift_y',0].evaluate(u)]
            keys.append(row)
        values=np.array(keys)
        values[:,5]=np.unwrap(values[:,5])
        cam=create_camera(name,(0,0,0),(0,1,0),values[0,6],0.,col)
        cam['Master']=src.name;cam['Source frame']=fr;cam['Cut in']=a;cam['Cut out']=b
        cam['Exposure trim']=shot['trim']
        cam.data.display_size=.36
        if fr in (75,73):
            dof=cam.data.dof;dof.use_dof=True;dof.aperture_fstop=3.2 if fr==75 else 5.6
            dof.focus_distance=4.43 if fr==75 else 15.91;dof.aperture_blades=9
        curves(cam,name+' • move',[('location',j,1+j) for j in range(3)]+[('rotation_euler',0,4),('rotation_euler',2,5)],values)
        curves(cam.data,name+' • lens',[('lens',0,6),('shift_y',0,7)],values)
        scene.timeline_markers.new(name,frame=a).camera=cam
        out.append(shot)
    scene['Film edit']=str(START)+'–'+str(b)+'   D    After Rain   /   24 fps'
    return out
