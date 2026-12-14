"""In-file navigation, credits, source links and portable packed resource names."""
from pathlib import Path
import bpy
ROOT=Path(__file__).resolve().parents[1]
def embed(name,text):
    block=bpy.data.texts.new(name)
    block.write(text)
    block.cursor_set(0,character=0)
    block.use_fake_user=True
    return block
def guide(scene,edits):
    text=(ROOT/'docs/in_file.txt').read_text().replace('18001 起','18001–%d'%edits[-1]['end'])
    readme=embed('00  请从这里开始  •  Read me',text)
    scene['Guide']='Text Editor  /  00  请从这里开始  •  Read me'
    pts=sorted(scene.timeline_markers,key=lambda m:m.frame)
    listings='EDINBURGH    /    AFTER RAIN\n\n     FRAME    CAMERA & CHAPTER DIRECTORY    •    24 fps\n'
    for m in pts:
        if m.frame in (1,101,10201,15401,18001,20601,20701,27301,32601,38101,42501,48201):listings+='\n'
        listings+='     %05d    %s\n'%(m.frame,m.name)
    embed('01  Views  •  机位与章节',listings)
    embed('02  Survey  •  资料来源',(ROOT/'docs/sources.md').read_text())
    for i,p in enumerate(sorted((ROOT/'assets/fonts').glob('*OFL.txt')),3):embed('%02d  '%i+p.stem,p.read_text())
    for sc in bpy.data.screens:
        for area in sc.areas:
            if area.type=='TEXT_EDITOR':
                area.spaces.active.text=readme
                area.spaces.active.show_word_wrap=True
                area.spaces.active.show_line_numbers=False
def pack():
    bpy.ops.file.pack_all()
    items=list(bpy.data.images)+list(bpy.data.fonts)
    for asset in items:
        if asset.filepath in ('','<builtin>'):continue
        assert asset.packed_file is not None,asset.filepath
        name=Path(asset.filepath).name
        if isinstance(asset,bpy.types.Image):
            local='//textures/'+name
            for record in asset.packed_files:
                if not record.is_property_readonly('filepath'):record.filepath=local
            asset.filepath_raw=local
        else:asset.filepath='//fonts/'+name
    print('Portable archive',len(items),'image and font records',flush=True)
