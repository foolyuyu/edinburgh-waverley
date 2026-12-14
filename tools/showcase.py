"""Lightweight previews for the repository, derived from the verified 16-bit Cycles plates."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import argparse
from plates import VIEWS,verify
root=Path(__file__).resolve().parents[1]
names={f:t for f,t,_,_ in VIEWS}


def preview(plates,public,group):
    public.mkdir(exist_ok=True,parents=True)
    def source(fr):
        path=plates/f'{fr:02d}-{names[fr]}.png'
        verify(path,3600,2194)
        return Image.open(path)
    def photo(fr,name,width=1680):
        with source(fr)as frame:
            frame.thumbnail((width,width),Image.Resampling.LANCZOS)
            frame.save(public/name,quality=92,subsampling=0,optimize=True)
    def sheet(frs,name,w=832,numbered=False):
        h=round(w*2194/3600);margin=max(4,w//105);caption=36 if numbered else 0
        output=Image.new('RGB',(2*w+margin,((len(frs)+1)//2)*(h+caption+margin)-margin),'#142629')
        pen=ImageDraw.Draw(output);face=ImageFont.truetype(str(root/'assets/fonts/Sans.ttf'),16)
        for index,fr in enumerate(frs):
            x=index%2*(w+margin);y=index//2*(h+caption+margin)
            with source(fr)as img:output.paste(img.resize((w,h),Image.Resampling.LANCZOS),(x,y))
            if numbered:
                pen.text((x+8,y+h+8),f'{fr:05d}',font=face,fill='#EAB192')
                pen.text((x+84,y+h+8),names[fr].replace('-',' '),font=face,fill='#FAF7ED')
        output.save(public/name,quality=92,subsampling=0,optimize=True)
    if group in ('both','east'):
        photo(1,'Waverley.jpg')
        sheet([3,73,57,25],'Cockburn.jpg',numbered=True)
        sheet([69,70,75,59],'Rain.jpg',numbered=True)
    if group in ('both','west'):
        photo(20614,'Victoria.jpg');photo(20684,'Gate.jpg')
        sheet([20614,20612,20618,20621],'Bow.jpg',numbered=True)
        sheet([20635,20677,20673,20684],'Castlehill.jpg',numbered=True)
    if group=='both':
        sheet([73,57,20614,20684],'Walk.jpg',w=760)
    for p in public.glob('*.jpg'):
        with Image.open(p)as im:im.verify()
        print(p.name,p.stat().st_size)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('plates',type=Path)
    p.add_argument('public',type=Path,nargs='?',default=root/'docs/plates')
    p.add_argument('--group',choices=['east','west','both'],default='both')
    args=p.parse_args();preview(args.plates,args.public,args.group)
