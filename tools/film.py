"""Render the built-in director's edit to a restartable frame sequence with Cycles."""
import os,time,sys,json,bpy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'model'))
from render_setup import enable_gpu
from edit import cutlist
s=bpy.context.scene
env=os.environ
out=Path(env['WV_FRAMES']).resolve();out.mkdir(exist_ok=True,parents=True)
plan=list(cutlist())
(out/'edit.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2))
s.render.resolution_x=int(env.get('WV_WIDTH',1600));s.render.resolution_y=int(env.get('WV_HEIGHT',960))
s.cycles.samples=int(env.get('WV_SPP',12))
s.cycles.adaptive_min_samples=min(s.cycles.samples,6)
s.cycles.adaptive_threshold=.037
s.cycles.max_bounces=5;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2
s.cycles.use_denoising=True;s.cycles.use_animated_seed=False
s.render.use_persistent_data=True
s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='8'
s.render.image_settings.compression=18
enable_gpu(s)
exposure=s.view_settings.exposure
for shot in plan:
    s.view_settings.exposure=exposure+shot['trim']
    start=max(int(env.get('WV_BEGIN',1)),shot['start'])
    end=min(int(env.get('WV_END',100000)),shot['end'])
    for fr in range(start,end+1):
        if (out/'STOP').is_file():sys.exit(0)
        path=out/('%05d.png'%fr)
        if path.is_file() and path.stat().st_size>16384:continue
        begin=time.time()
        s.frame_set(fr)
        if s.camera.get('Cut in')!=shot['start']:raise ValueError((fr,s.camera.name))
        s.render.filepath=str(out/'rendering.png')
        bpy.ops.render.render(write_still=True)
        (out/'rendering.png').replace(path)
        with (out/'frames.tsv').open('a') as f:f.write('%d\t%d\t%d\t%.2f\t%d\n'%(fr,shot['id'],s.cycles.samples,time.time()-begin,time.time()))
        print('Finished film frame',fr,shot['name'],time.strftime('%H:%M:%S'),flush=True)
