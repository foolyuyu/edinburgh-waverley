"""Verify field guide navigation, frame codes, embedded fonts and the print/proof distinction."""
import sys
from pathlib import Path
from pypdf import PdfReader


def check(path,proof=False):
    pdf=PdfReader(path,strict=True)
    pages=pdf.pages
    assert len(pages)==len(pdf.outline)==20
    assert [pdf.get_destination_page_number(entry)for entry in pdf.outline]==list(range(20))
    refs={page.indirect_reference.idnum:i+1 for i,page in enumerate(pages)}
    texts=[];links=[];photos=set();fonts=set()
    for number,page in enumerate(pages,1):
        assert (page.mediabox.width,page.mediabox.height)==(1000,680)
        text=page.extract_text();texts.append(text)
        assert ('PROOF' in text)==proof and '\ufffd' not in text
        for f in page['/Resources']['/Font'].values():
            font=f.get_object()
            if font['/Subtype']!='/TrueType':continue
            assert '/FontFile2'in font['/FontDescriptor'] and '/ToUnicode'in font
            fonts.add(str(font['/BaseFont']).split('+')[-1])
        for obj in page['/Resources'].get('/XObject',{}).values():
            im=obj.get_object()
            if im.get('/Subtype')=='/Image':
                if not proof:assert im['/Width']>=940
                photos.add(obj.idnum)
        targets=[]
        for ref in page.get('/Annots',[]):
            a=ref.get_object();x1,y1,x2,y2=a['/Rect']
            assert 0<=x1<x2<=1000 and 0<=y1<y2<=680 and a['/Subtype']=='/Link'
            if '/Dest'in a:targets.append(refs[a['/Dest'][0].idnum])
            else:assert a['/A']['/URI']=='https://www.openstreetmap.org/copyright'
        if number!=2:assert 2 in targets,(number,targets)
        else:assert targets==[3,5,13,16,19]
        links.extend(targets)
    assert len(fonts)>=5 and len(photos)==30,(fonts,photos)
    assert all(str(v) in texts[3]for v in [48201,58281,64785,69969,75585])
    assert all(n in texts[i]for n,i in [('Waverley Station',12),('Victoria Street',13),('Grassmarket',14)])
    assert '20692'in texts[17]and 'OpenStreetMap'in texts[18]
    print(len(pages),'pages,',len(photos),'plates,',len(fonts),'embedded faces and',len(links),'internal links verified')


if __name__=='__main__':check(Path(sys.argv[1]),'--proof'in sys.argv)
