"""Encode the Cycles sequence and its mix, with two optional tracks of location captions."""
from pathlib import Path
from imageio_ffmpeg import get_ffmpeg_exe
import subprocess, json, wave, argparse, struct
root=Path(__file__).resolve().parents[1]
cutnames=['威弗利桥，朝南望向老城','车站上方的桥灯','铁路从两座城区之间穿过','市场街','桥南端的环岛',
'科伯恩街','咖啡馆的窗边','石阶下的街口','沃里斯顿小巷','穿楼拱道','律师巷','沿石阶回望谷地',
'科伯恩街的长坡','转过街弯','北桥下的市场街','肉市巷','最后一段石阶','街角的弧形橱窗',
'皇家一英里，走上高街','圣吉尔斯大教堂','西议会广场','从车站上空回望老城']
FPS=24
def stamp(frame):
    mins,n=divmod(round(frame*1000/FPS),60000)
    seconds,ms=divmod(n,1000)
    return f'{mins//60:02d}:{mins%60:02d}:{seconds:02d},{ms:03d}'
def encode(directory,mix,target,crf=16):
    plan=json.loads((directory/'edit.json').read_text())
    captions=[[],[]]
    chapter=[';FFMETADATA1','title=After Rain  /  Edinburgh','album=Waverley  ·  The Old Town',
             'comment=Cycles  /  moving views of the Blender environment']
    start=plan[0]['start']
    duration=plan[-1]['end']-start+1
    assert len(plan)==len(cutnames)
    assert duration==sum(i['frames']for i in plan)
    with wave.open(str(mix),'rb')as f:
        assert f.getnchannels()==2 and f.getframerate()==48000 and f.getnframes()==duration*2000
    for i in range(start,start+duration):
        f=directory/f'{i:05d}.png'
        with f.open('rb')as stream:
            header=stream.read(29)
            assert header[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>IIBB',header[16:26])==(1600,960,8,2),f
            stream.seek(-12,2)
            assert stream.read(8)==b'\0\0\0\0IEND',f
    for shot,cn in zip(plan,cutnames):
        en=shot['name']
        a=shot['start']-start
        b=shot['end']-start+1
        chapter+=['[CHAPTER]','TIMEBASE=1/24',f'START={a}',f'END={b}',f'title={en}']
        for track,label in zip(captions,(cn,en)):
            track.append(f"{shot['id']}\n{stamp(a+9)} --> {stamp(min(a+89,b-11))}\n{label}\n\n")
    names=[]
    for track,lang in zip(captions,('zho','eng')):
        sub=directory/f'locations.{lang}.srt'
        sub.write_text(''.join(track),encoding='utf-8')
        names+=['-i',str(sub)]
    meta=directory/'chapter.ffmeta'
    meta.write_text('\n'.join(chapter)+'\n',encoding='utf-8')
    target.parent.mkdir(exist_ok=True,parents=True)
    final=directory/'print.mp4'
    args=[get_ffmpeg_exe(),'-hide_banner','-nostdin','-v','warning','-stats','-stats_period','10','-y',
          '-threads','2','-framerate','24','-start_number',str(start),'-i',str(directory/'%05d.png'),'-i',str(mix),
          *names,'-f','ffmetadata','-i',str(meta),
          '-map','0:v','-map','1:a','-map','2:s','-map','3:s','-map_metadata','4','-map_chapters','4',
          '-metadata:s:s:0','language=zho','-metadata:s:s:1','language=eng',
          '-metadata:s:s:0','handler_name=沿途地点','-metadata:s:s:1','handler_name=Places',
          '-metadata:s:a:0','handler_name=Street / Stereo','-metadata:s:v:0','handler_name=After Rain',
          '-c:v','libx264','-threads:v','4','-preset','slow','-crf',str(crf),'-profile:v','high',
          '-tune','film','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
          '-vf',f'fade=out:s={duration-35}:n=34,scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd',
          '-force_key_frames',','.join(f"{(v['start']-start)/FPS:.5f}" for v in plan),'-g','72',
          '-c:a','aac','-b:a','256k','-ar','48000','-c:s','mov_text','-disposition:s:0','0','-disposition:s:1','0',
          '-movflags','+faststart','-t',f'{duration/FPS}',str(final)]
    print('Verified',duration,'frame headers, encoding',len(plan),'shots',flush=True)
    subprocess.run(args,check=True)
    verify(final,plan,target)
def verify(final,plan,target):
    duration=sum(i['frames'] for i in plan)
    directory=final.parent
    data=subprocess.run([get_ffmpeg_exe(),'-v','info','-nostdin','-xerror','-threads','3','-i',str(final),
                         '-map','0:v','-map','0:a','-f','null','-'],stderr=subprocess.PIPE,check=True).stderr.decode()
    (directory/'decode.txt').write_text(data)
    import re
    assert int(re.findall(r'frame=\s*(\d+)',data)[-1])==duration
    streams=data.partition('Stream mapping:')[0]
    assert streams.count('Chapter #0:')==len(plan) and streams.count('Subtitle: mov_text')==2
    for language,phrase in [(0,cutnames[-1]),(1,plan[-1]['name'])]:
        srt=subprocess.check_output([get_ffmpeg_exe(),'-nostdin','-loglevel','error','-i',str(final),
                         '-map',f'0:s:{language}','-f','srt','pipe:1']).decode('utf-8')
        assert srt.count(' --> ')==len(plan) and phrase in srt
    assert '48000 Hz, stereo' in data and 'yuv420p(tv, bt709' in data
    final.replace(target)
    print('Decoded',duration,'frames, verified stereo, BT.709 and both caption tracks.',flush=True)
    print(target.name,target.stat().st_size,'bytes')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('frames',type=Path,nargs='?',default=root/'build/film')
    parser.add_argument('mix',type=Path,nargs='?',default=root/'build/sound/After-Rain.wav')
    parser.add_argument('movie',type=Path,nargs='?',default=root/'build/After-Rain.mp4')
    args=parser.parse_args()
    encode(args.frames,args.mix,args.movie)
