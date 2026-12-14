"""Check the native Blender F-curves against the scene. Nothing here runs at playback.

Check sightline, local up direction, body clearance, foot height and frame-to-frame
steps. With no environment settings, tests every integer frame of all eight paths.
"""
import bpy,os,math,json
from math import cos,sin,tau
from mathutils import Vector,Euler
s=bpy.context.scene
s.frame_set(1)
first=s.camera
origin=first.matrix_world.copy()
deps=bpy.context.evaluated_depsgraph_get()
stride=int(os.environ.get('WV_STRIDE','1'))
def probe(p,vec=(0,0,-1),d=2.79):
    hit,co,n,j,ob,ma=s.ray_cast(deps,p,vec,distance=d)
    if not hit:return None,'[VOID]'
    return co,ob.get('district_path','').split('/')[-1]+'/'+ob.get('part',ob.name)
def glasses(q):
    return q @ Vector((0.,0.,-1.))
def playback(o):
    f={(c.data_path,c.array_index):c for c in o.animation_data.action.fcurves}
    def at(frame,k,i):
        channel=f.get((k,i))
        return channel.evaluate(frame) if channel is not None else getattr(o,k)[i]
    def state(frame):
        pos=Vector([at(frame,'location',i) for i in range(3)])
        rot=Euler([at(frame,'rotation_euler',i) for i in range(3)])
        return pos,rot.to_quaternion()
    return state
def run(o):
    start,end=o['First frame'],o['Final frame']
    state=playback(o)
    print(o.name,start,end,flush=True)
    for fr in [start,(start+end)//2,end]:
        s.frame_set(fr)
        assert s.camera==o,(fr,s.camera.name,o.name)
        x,q=state(fr)
        assert (x-o.matrix_world.translation).length<.001
        assert (glasses(q)-glasses(o.matrix_world.to_quaternion())).length<.0001
        if fr==101:
            assert (x-origin.translation).length<.001
            assert (glasses(q)-glasses(origin.to_quaternion())).length<.0001
            assert abs(first.data.lens-o.data.lens)<.001
    graph=bpy.context.evaluated_depsgraph_get()
    results=[]
    def problem(i,p,n,z):
        if results and n==results[-1][2] and i<=results[-1][1]+stride*2:
            results[-1][1]=int(i)
            results[-1][4]=min(results[-1][4],z)
            results[-1][5]=max(results[-1][5],z)
            return
        results.append([int(i),int(i),n,[round(q,3)for q in p],z,z])
    maxspeed=maxturn=maxstep=0.
    low=5.
    high=0.
    last=None
    offsets=[(cos(tau*i/6),sin(tau*i/6),0.)for i in range(6)]
    count=0
    for fr in range(start,end+1,stride):
        pos,q=state(fr)
        assert (q@Vector((0.,1.,0.))).z>.78,(fr,'roll')
        x,y,z=pos
        co,n=probe((x,y,z+.221))
        count+=1
        eye=round(z-co.z,3) if co else 0.
        low=min(low,eye)
        high=max(high,eye)
        if not co or abs(eye-1.648)>(.174 if o.name[0]=='A' else .26):
            problem(fr,pos,n,eye)
        if last:
            old,oldq,floor=last
            speed=(old-pos).length*24/stride
            turn=math.degrees(q.rotation_difference(oldq).angle)*24/stride
            maxspeed=max(speed,maxspeed)
            maxturn=max(turn,maxturn)
            if co and floor:
                step=abs(co.z-floor.z)
                maxstep=max(step,maxstep)
                if stride==1 and step>.24:problem(fr,pos,'Step '+n,round(step,3))
        last=(pos,q,co)
        for v in offsets:
            for u in (z,z-.946):
                hit,ob=probe((x,y,u),v,.309)
                if hit:
                    problem(fr,pos,'Contact '+ob,0.)
                    break
            else:continue
            break
        else:
            hit,ob=probe(pos,glasses(q),1.03)
            if hit:problem(fr,pos,'View '+ob,0.)
    for row in results:print(*row)
    print('Samples %d, eye %.3f–%.3f m, largest floor step %.3f m, speed %.3f m/s, pan %.2f deg/s, possible conflicts %d'%
          (count,low,high,maxstep,maxspeed,maxturn,len(results)),flush=True)
    return len(results)
walks=sorted([o for o in s.objects if 'First frame' in o],key=lambda o:o['First frame'])
assert [o.name[0] for o in walks]==list('ABCEFGHI')
errors=sum(run(o)for o in walks if o.name[0] in os.environ.get('WV_TEST','ABCEFGHI'))
assert errors==0,errors
