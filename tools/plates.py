"""Render the selected gallery directly from the scene with Cycles, AgX and the built-in compositor.

The full image is always saved in 16 bit RGB. WV_SELECT lists Blender frame numbers.
To produce the identical set a second time, supply an empty directory in WV_PLATES.
"""
from pathlib import Path
import os,sys,time,json,struct
# Frame, title, exposure compensation in EV, focus override (metres and f-number)
VIEWS=[
    (1,'Waverley-Bridge',0,None),
    (73,'The-Milkman',.29,(15.9,5.6)),
    (98,'Warriston-Landing',.52,(20.,7.1)),
    (25,'St-Giles',.16,None),
    (10,'Above-the-Railway',-.02,None),
    (75,'Under-the-Gas-Lamp',.46,(4.62,4.5)),
    (3,'Market-Street',.13,None),
    (57,'The-Pend',.54,None),
    (8,'Cockburn-Street',.38,None),
    (44,'High-Street',.18,None),
    (97,'Across-the-Tracks',.02,None),
    (7,'Warristons-Close',.32,None),
    (95,'City-Chambers',.28,None),
    (18,'North-Bridge',.13,None),
    (59,'Advocates-Close',.65,(10.,5.6)),
    (6,'The-Pavilion',.29,None),
    (70,'Wet-Setts',.28,(7.4,5.6)),
    (61,'Fleshmarket-Close',.39,None),
    (37,'West-Parliament-Square',.11,None),
    (81,'Crown-and-Chimneypots',.04,None),
    (93,'The-Colonnade',.50,(6.4,5.6)),
    (69,'Along-the-Kerb',.09,(10.,5.6)),
    (20614,'Victoria-Street',.26,None),
    (20684,'Inside-the-Gate',.23,None),
    (20612,'West-Bow-Well',.29,None),
    (20618,'The-Upper-Stair',.41,(6.32,7.1)),
    (20635,'The-Writers-Museum',.31,None),
    (20677,'The-Witchery',.40,(11.6,5.6)),
    (20673,'The-Great-Gate',.08,None),
    (20602,'Between-the-Libraries',.23,None),
    (20607,'The-Descent',.36,None),
    (20611,'West-Bow',.34,None),
    (20621,'Victoria-Terrace',.25,None),
    (20626,'The-Long-Curve',.31,None),
    (20627,'Lawnmarket',.16,None),
    (20629,'The-Red-Oriels',.23,None),
    (20632,'Lady-Stairs-Close',.56,(8.,5.6)),
    (20637,'Makars-Court',.33,None),
    (20639,'Blue-Dragons',.43,None),
    (20643,'Brodies-Close',.56,None),
    (20646,'Fishers-Close',.73,(9.4,5.6)),
    (20691,'Bank-of-Scotland',.19,None),
    (20650,'The-Hub',.22,None),
    (20660,'The-Clock-Tower',.18,None),
    (20667,'Castlehill',.25,None),
    (20671,'Cannonball-House',.20,None),
    (20681,'The-Gatehouse',.12,None),
    (20690,'The-Ridge',.07,None),
]
def verify(p,w,h):
    with p.open('rb') as f:
        header=f.read(29)
        assert header[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>IIBB',header[16:26])==(w,h,16,2),p
        f.seek(-12,2)
        assert f.read(8)==b'\0\0\0\0IEND',p
def render():
    import bpy
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'model'))
    from render_setup import enable_gpu
    env=os.environ
    folder=Path(env['WV_PLATES']).resolve()
    folder.mkdir(exist_ok=True,parents=True)
    s=bpy.context.scene
    enable_gpu(s)
    s.cycles.use_denoising=True
    s.cycles.adaptive_min_samples=8
    s.cycles.adaptive_threshold=float(env.get('WV_THR','.014'))
    s.cycles.samples=int(env.get('WV_SPP','96'))
    s.render.use_persistent_data=True
    s.render.image_settings.color_mode='RGB'
    s.render.image_settings.file_format='PNG'
    s.render.image_settings.color_depth='16'
    s.render.resolution_x=w=int(env.get('WV_WIDTH',3600))
    s.render.resolution_y=h=int(env.get('WV_HEIGHT',2194))
    exposure=s.view_settings.exposure
    selected=list(map(int,env['WV_SELECT'].split(','))) if env.get('WV_SELECT') else [a[0]for a in VIEWS]
    assert len(set(v[0] for v in VIEWS))==len(VIEWS)
    for fr,title,trim,focus in VIEWS:
        if fr not in selected:continue
        if (folder/'STOP').exists():break
        dest=folder/f'{fr:02d}-{title}.png'
        if dest.exists() and not env.get('WV_FORCE'):
            verify(dest,w,h)
            continue
        s.frame_set(fr)
        assert s.camera.name.startswith('%02d '%fr),s.camera.name
        s.view_settings.exposure=exposure+trim
        if focus:
            d=s.camera.data.dof
            d.use_dof=True;d.focus_distance,d.aperture_fstop=focus
            d.aperture_blades=9
        temp=folder/'.render.png'
        s.render.filepath=str(temp)
        start=time.time()
        print('Begin plate',dest.name,time.asctime(),flush=True)
        bpy.ops.render.render(write_still=True)
        verify(temp,w,h)
        temp.replace(dest)
        print('Finished plate',dest.name,round(time.time()-start,2),flush=True)
if __name__=='__main__':render()
