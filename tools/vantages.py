"""First-hit distances and orientation integrity for all the photographic markers."""
import bpy,sys
from mathutils import Vector
s=bpy.context.scene
s.frame_set(1)
dep=bpy.context.evaluated_depsgraph_get()
def forward(cam,u,v,lim=1800.):
    w=cam.data.sensor_width/cam.data.lens
    ray=cam.matrix_world.to_quaternion() @ Vector((u*w,(v+cam.data.shift_y)*w,-1.))
    hit,p,n,i,ob,_=s.ray_cast(dep,cam.matrix_world.translation,ray.normalized(),distance=lim)
    return ((cam.location-p).length,ob.get('district_path',ob.name)) if hit else (lim,'sky')
errors=[];skies=[];count=0
for m in sorted(s.timeline_markers,key=lambda m:m.frame):
    if not m.camera or not m.camera.name.split()[0].isdigit():continue
    cam=m.camera
    depth,part=forward(cam,0.,0.)
    dist=[forward(cam,u,v,15.)[0]for u in [-.38,-.17,0,.17,.38] for v in [-.24,0,.24]]
    count+=1
    if min(dist)<.653 or depth<1.68:errors.append((m.frame,min(dist),depth))
    if depth>1210:skies.append(m.frame)
    print('%d %.2f %.2f %2d %s %s'%(m.frame,depth,min(dist),sum(d<1.5 for d in dist),m.name.split(maxsplit=1)[-1],part))
print('Tested',count,'static views. Near obstructions',errors,'sky on centre ray',skies,flush=True)
assert count==190 and not errors,(count,errors)
