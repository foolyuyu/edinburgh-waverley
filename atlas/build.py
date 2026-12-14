"""Compile a portable, network-free panorama viewer. Re-encoding is only for distribution."""
from survey import read_data,ROOT,BUILD
from pathlib import Path
from base64 import b64encode
import argparse,io,os,sys,json,math
from PIL import Image
from fontTools import subset
from fontTools.ttLib import TTFont
here=Path(__file__).resolve().parent
def js(x):
    return json.dumps(x,separators=(',',':'),ensure_ascii=False).replace('</','<\\/')
def data(bytes):return b64encode(bytes).decode('ascii')
def texture(image_file,limit,quality):
    with Image.open(image_file) as pic:
        pic=pic.convert('RGB')
        if pic.width>limit:pic.thumbnail((limit,limit),Image.Resampling.LANCZOS)
        a=io.BytesIO();pic.save(a,format='WEBP',quality=quality,method=4)
        return data(a.getvalue())
def glyphs():
    q=TTFont(ROOT/'assets/fonts/Roman.ttf')
    t=subset.Subsetter()
    t.populate(unicodes=list(range(32,254))+[0x2013,0x2014,0x2018,0x2019,0x00B7])
    t.subset(q);q.flavor='woff2'
    a=io.BytesIO();q.save(a)
    return data(a.getvalue())
def make():
    parser=argparse.ArgumentParser()
    parser.add_argument('panoramas',type=Path)
    parser.add_argument('plates',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('--sound',type=Path)
    parser.add_argument('--draft',action='store_true')
    parser.add_argument('--light',action='store_true')
    args=parser.parse_args()
    g,model,_=read_data()
    poses=json.loads((args.panoramas/'survey.json').read_text())
    pages=json.loads((here/'stations.json').read_text())
    from optics import STOPS
    assert len(pages)==len(poses)==len(STOPS)
    assert [s['frame']for s in poses]==[st[0]for st in STOPS]
    links={i:page[4] for i,page in enumerate(pages,1)}
    for start in links:
        seen=set();todo=[start]
        while todo:
            i=todo.pop()
            if i in seen:continue
            seen.add(i);todo.extend(links[i])
        assert seen==set(links),start
    pp={key[1]:key for key in model['cams']}
    records=[];included=[]
    pictures=[]
    for j,(shot,(name,title,note,angle,links,zone))in enumerate(zip(poses,pages),1):
        source=args.panoramas/f'{j:02d}.jpg'
        if args.draft and not source.exists():continue
        included.append(j)
        print('Station',j,name,flush=True)
        st=dict(id=j,title=title,name=name,note=note,angle=angle,links=links,zone=zone,**shot)
        records.append(st)
        web=texture(source,2400 if args.light else 7168,84 if args.light else 93)
        pictures.append('<script type="application/octet-stream" id="view-%d">%s</script>'%(j,web))
        # Register a second, high-resolution angular texture within the long lens area.
        # Both exposures are made from the exact same position in the same Blender file.
        detail=args.panoramas/f'centre-{j:02d}.jpg'
        if detail.exists() and detail.with_suffix('.json').exists():
            st['insert']=json.loads(detail.with_suffix('.json').read_text())
            web=texture(detail,1840 if args.light else 3900,90 if args.light else 94)
            pictures.append('<script type="application/octet-stream" id="centre-%d">%s</script>'%(j,web))
        elif j==1:
            file=args.plates/'01-Waverley-Bridge.png'
            st['insert']={'h':2194/3600,'lens':pp[1][4],'shift':pp[1][5]}
            web=texture(file,1640 if args.light else 3200,89 if args.light else 96)
            pictures.append('<script type="application/octet-stream" id="centre-1">%s</script>'%web)
    for rec in records:rec['links']=[t for t in rec['links'] if t in included]
    sound=''
    if args.sound:
        if args.sound.is_dir():
            sound='data:audio/mpeg;base64,'+data((args.sound/'sky.mp3').read_bytes())
            for name in ['station','court','street','kirk']:
                sound_bytes=data((args.sound/(name+'.mp3')).read_bytes())
                pictures.append(f'<script type="application/octet-stream" id="sound-{name}">{sound_bytes}</script>')
        else:
            mime='audio/mpeg' if args.sound.suffix=='.mp3' else 'audio/mp4'
            sound='data:'+mime+';base64,'+data(args.sound.read_bytes())
    html=(here/'index.html').read_text()
    def sub(a,b):
        nonlocal html
        assert html.count('@@'+a+'@@')==1,a
        html=html.replace('@@'+a+'@@',b)
    sub('STYLE',(here/'style.css').read_text())
    sub('CODE',(here/'viewer.js').read_text().replace('/* LISTEN */',(here/'listen.js').read_text()))
    sub('BASEMAP',js(g))
    sub('CATALOG',js(records))
    sub('FONT',glyphs())
    sub('LICENCE',(ROOT/'assets/fonts/ebgaramond-OFL.txt').read_text())
    sub('SOUND',sound)
    sub('PICTURES','\n'.join(pictures))
    args.output.parent.mkdir(exist_ok=True,parents=True)
    temp=args.output.with_suffix('.part')
    temp.write_text(html);temp.replace(args.output)
    print(len(included),'stations, %.1f MiB'%(args.output.stat().st_size/1048576))
if __name__=='__main__':make()
