"""A portable, bookmarked field guide to the measured scene. Build after tools/plates.py."""
from pathlib import Path
import sys,json,math,argparse,io,os
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import numpy as np
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
sys.path[:0]=[str(ROOT/'atlas'),str(ROOT/'model'),str(ROOT/'tools')]
from survey import read_data,BUILD
from optics import STOPS
from plates import VIEWS
W,H=1000,680
paper='#F5F3EC';ink='#142D32';red='#953E30';fog='#DAE2DE';muted='#415C60';chalk='#FAF9F5'
colors=['#155562','#943C49','#93611D','#164D58','#A13845','#93611D','#514B86','#164D58']
faces={'cn':HERE/'EdinSans.ttf','song':HERE/'EdinSerif.ttf',
       'book':ROOT/'assets/fonts/Roman.ttf','italic':ROOT/'assets/fonts/Italic.ttf','sans':ROOT/'assets/fonts/Sans.ttf'}

def run():
    global pdf,plates,proof,geo,scene,walks,cams,stations,tracked,poses
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('gallery',type=Path);parser.add_argument('output',type=Path)
    parser.add_argument('--poses',type=Path,default=BUILD/'panorama/survey.json')
    parser.add_argument('--proof',type=Path,help='Only to proof the layout with smaller test frames.')
    args=parser.parse_args();plates=args.gallery;proof=args.proof
    for name,p in faces.items():pdfmetrics.registerFont(TTFont(name,str(p)))
    geo,scene,walks=read_data();cams={s[1]:s for s in scene['cams']}
    stations=json.loads((ROOT/'atlas/stations.json').read_text());tracked={v[0] for v in VIEWS}
    poses=json.loads(args.poses.read_text())
    assert [p['frame'] for p in poses]==[a[0]for a in STOPS]
    assert len(cams)==190 and len(stations)==len(STOPS)==47
    assert sum(a['end']-a['start']+1 for a in walks)==44456
    folder=args.output.parent;folder.mkdir(exist_ok=True,parents=True)
    file=args.output.with_suffix('.draft')
    pdf=canvas.Canvas(str(file),pagesize=(W,H),pageCompression=1,invariant=1)
    pdf.setTitle('爱丁堡，雨后   /   Edinburgh after rain')
    pdf.setAuthor('Waverley   /   Old Town study')
    pdf.setSubject('A street atlas from Waverley Bridge to Castle Rock, with a Blender camera index')
    pdf.setViewerPreference('DisplayDocTitle','true')
    cover();using();survey();profile();series()
    for i in range(3):local(i)
    for i in range(3):directory(i)
    colophon();outro()
    assert pdf.getPageNumber()==21
    pdf.save();file.replace(args.output)
    print(args.output,args.output.stat().st_size,len(used),'distinct plates',flush=True)

def rect(x,y,w,h,c):
    pdf.setFillColor(HexColor(c));pdf.rect(x,H-y-h,w,h,stroke=0,fill=1)

def line(x,y,u,v,color=muted,width=.6):
    pdf.setStrokeColor(HexColor(color));pdf.setLineWidth(width);pdf.line(x,H-y,u,H-v)

def dot(x,y,r,c):
    pdf.setFillColor(HexColor(c));pdf.circle(x,H-y,r,stroke=0,fill=1)

def text(x,y,s,font='cn',size=12,color=ink,align='l',limit=None):
    s=str(s)
    width=pdfmetrics.stringWidth(s,font,size)
    if limit and width>limit:
        size*=limit/width;width=limit
    assert x-(0 if align=='l' else width*(1 if align=='r' else .5))>=-1,(s,x,width)
    assert x+(0 if align=='r' else width*(1 if align=='l' else .5))<=W+1,(s,x,width)
    assert 0<=y<=H,(s,y)
    missing=[ch for ch in s if ord(ch) not in pdfmetrics.getFont(font).face.charWidths]
    if missing:raise ValueError((font,missing,s))
    pdf.setFont(font,size);pdf.setFillColor(HexColor(color))
    {'l':pdf.drawString,'r':pdf.drawRightString,'c':pdf.drawCentredString}[align](x,H-y,s)

def para(x,y,content,maxw,size=12.4,pitch=21,color=muted,font='cn'):
    for original in content.split('\n'):
        linebuf=''
        for ch in original:
            t=linebuf+ch
            if pdfmetrics.stringWidth(t,font,size)>maxw and linebuf and ch not in '、。；，）》」：。':
                cut=len(linebuf)
                if ch.isascii() and ch.isalpha() and ' 'in linebuf[-12:]:cut=linebuf.rindex(' ')+1
                while cut>0 and linebuf[cut-1]in '、（《「':cut-=1
                if not cut:cut=len(linebuf)
                text(x,y,linebuf[:cut].rstrip(),font,size,color)
                y+=pitch;linebuf=t[cut:].lstrip()
            else:linebuf=t
        if linebuf:text(x,y,linebuf,font,size,color)
        y+=pitch
    return y

def spread(chapter,label,dark=False):
    global current,current_dark
    current=pdf.getPageNumber();current_dark=dark
    rect(0,0,W,H,ink if dark else paper)
    pdf.bookmarkPage('p%d'%current);pdf.addOutlineEntry(f'{current:02d}   {chapter}', 'p%d'%current)
    color=fog if dark else muted
    text(45,34,'EDINBURGH     /     AFTER RAIN','sans',9.3,color)
    text(955,34,label,'sans',9.3,color,'r')
    line(45,48,955,48,'#547075'if dark else '#A2B2B0')

def finish(label='WAVERLEY BRIDGE     /     CASTLEHILL',num=True):
    if num:
        color=fog if current_dark else muted
        line(45,634,955,634,'#547075'if current_dark else '#A2B2B0')
        text(45,655,label,'sans',8.4,color)
        if current!=2:
            text(500,655,'返回目录','cn',9,color,'c');jump(2,459,638,82,30)
        text(955,657,'%02d'%current,'book',16,color,'r')
    if proof:text(23,673,'PROOF','sans',7,red)
    pdf.showPage()

def jump(page,x,y,w,h):
    pdf.linkRect('',f'p{page}',(x,H-y-h,x+w,H-y),relative=0,thickness=0)

def heading(title,en):
    text(45,102,title,'song',33,ink,limit=510)
    text(955,101,en,'italic',25,red,'r',375)

used=set(); thumbs={}
def pic(fr,x,y,w,h,fx=.5,fy=.5):
    assert fr in tracked,fr
    used.add(fr)
    a,slug,ev,focus=next(q for q in VIEWS if q[0]==fr)
    src=plates/f'{fr:02d}-{slug}.png'
    if proof and not src.exists():
        candidates=[proof/f'life-{fr}.png']+sorted(proof.glob('*-%d.png'%fr))
        src=next((f for f in candidates if f.exists()),proof/'life-20614.png')
    maxpx=820 if proof else min(2850,round(w*3.2))
    with Image.open(src)as im:
        if not proof:assert im.size==(3600,2194)
        glyph=(fr,w,h,fx,fy)
        if glyph not in thumbs:
            sw,sh=im.size
            sx=min(sw,sh*w/h);sy=min(sh,sw*h/w)
            u=(sw-sx)*fx;v=(sh-sy)*fy
            tile=im.crop((round(u),round(v),round(u+sx),round(v+sy)))
            tile.thumbnail((maxpx,round(maxpx*h/w)),Image.Resampling.LANCZOS)
            stream=io.BytesIO();tile.convert('RGB').save(stream,format='JPEG',quality=93,subsampling=0,optimize=True)
            stream.seek(0);thumbs[glyph]=ImageReader(stream)
    pdf.drawImage(thumbs[glyph],x,H-y-h,w,h)

def platekey(x,y,fr,title,light=False):
    text(x,y,f'{fr:05d}','sans',9.4,'#F1AD80'if light else red)
    text(x+46,y,title,'cn',11.6,chalk if light else ink)

def cover():
    spread('封面','')
    pic(1,0,0,1000,521,.5,.18)
    text(43,562,'WAVERLEY BRIDGE     /     EDINBURGH CASTLE                                  55° 57′ N     3° 11′ W','sans',10.4,red)
    text(42,636,'Edinburgh after rain','book',69)
    text(955,601,'爱丁堡，雨后','song',30,ink,'r')
    text(955,634,'老城步行图册   /   Blender 取景手册','cn',13.5,muted,'r')
    jump(2,0,0,W,H);finish(num=False)

def using():
    spread('打开工程与目录','FIELD GUIDE     /     CONTENTS')
    heading('从桥上出发','Waverley Bridge to the gate')
    pic(10,45,132,532,324,.5,.43)
    text(45,482,'从车站上空看路的走向','song',21)
    para(45,511,'看图中靠下的环岛。沿弯街走，先后经过咖啡馆、红色电话亭和教堂西门。若走进楼间的暗巷，几十级台阶就能把你送到另一层街道。',518,13.3,23)
    text(45,606,'10    /    ABOVE THE RAILWAY                                      BLENDER   4.5 LTS','sans',9.3,red)
    for j,(num,txt,sub) in enumerate([(3,'街区总图与纵剖面','全程起点在第 48201 帧'),(5,'八组街景','点击街景可跳转到对应机位'),(13,'分区地图','在离线全景中按站号找位置'),(16,'摄影机目录','190 个独立机位，按帧号排列'),(19,'建模与资料','测绘依据、材质和取舍')]):
        y=158+j*63;line(611,y-24,955,y-24,'#B6BEB8')
        text(611,y+9,f'{num:02d}','book',26,red);text(661,y,txt,'song',15.3);text(661,y+20,sub,'cn',11.3,muted)
        jump(num,610,y-22,345,60)
    text(611,480,'怎么走','song',19)
    for i,(a,b) in enumerate([('空格','在初始视口播放或暂停全程'),('小键盘 0','离开相机，选择 Walk Navigation'),('F12','用 Cycles 渲染当前镜头'),('M','在离线导览中打开分区地图')]):
        y=511+i*28;text(611,y,a,'cn',12.2,red);text(700,y,b,'cn',12.2)
    finish('SELECT A CHAPTER     /     PDF BOOKMARKS')

codes='ABCEFGHI'
routes=['从桥到圣吉尔斯','穿行两条石巷','车站与肉市巷','下坡到老井','折梯与上露台','作家庭院与费舍尔巷','北岸街与银行','尖塔到门楼']
names=['The bridge and the Mile','Two closes','The station stair','The West Bow','Victoria Terrace','Makars’ Court','North Bank Street','Castlehill']
coords=[[-169,-230,386,421],[-316,16,273,295],[-558,-34,378,411]]
shifts={3:(-12,-7),4:(-12,-1),16:(-11,5),5:(-8,8),6:(9,-5),8:(-4,-5),9:(5,5),11:(11,5),14:(-5,5),23:(-2,-6),28:(5,-2),29:(-4,3),30:(7,2),31:(-4,3),32:(-4,-6),35:(-4,-4),36:(4,1),40:(-7,4),46:(-9,9),47:(0,-14)}

def brush(pts,fill=None,stroke=None,weight=.65,closed=False):
    if not len(pts):return
    path=pdf.beginPath();path.moveTo(pts[0][0],H-pts[0][1])
    for x,y in pts[1:]:path.lineTo(x,H-y)
    if closed:path.close()
    if stroke:pdf.setStrokeColor(HexColor(stroke));pdf.setLineWidth(weight)
    if fill:pdf.setFillColor(HexColor(fill))
    pdf.drawPath(path,fill=int(bool(fill)),stroke=int(bool(stroke)))

def north(x,y):
    dot(x,y,20,chalk)
    pdf.saveState();pdf.translate(x,H-y);pdf.rotate(-14)
    pdf.setFillColor(HexColor(ink));pdf.setFont('sans',7.6);pdf.drawCentredString(0,8,'N')
    p=pdf.beginPath();p.moveTo(0,6.5);p.lineTo(-5,-13);p.lineTo(0,-9);p.lineTo(5,-13);p.close()
    pdf.drawPath(p,stroke=0,fill=1)
    p=pdf.beginPath();p.moveTo(.4,2);p.lineTo(3.8,-11);p.lineTo(.4,-8.3);p.close()
    pdf.setFillColor(HexColor(chalk));pdf.drawPath(p,stroke=0,fill=1);pdf.restoreState()

def base(viewport,box,selected,pins=(),labels=()):
    x,y,w,h=viewport;u,v,du,dv=box;k=min(w/du,h/dv);overview=not pins
    x0=x+(w-k*du)/2-u*k;y0=y+(h-k*dv)/2-v*k
    def xy(a,b):return x0+a*k,y0+b*k
    def trace(points,c,s,t):
        plot=[xy(a,-b)for a,b in points]
        if not plot or max(q[0]for q in plot)<x-4 or min(q[0]for q in plot)>x+w+4 or max(q[1]for q in plot)<y-4 or min(q[1]for q in plot)>y+h+4:return
        brush(plot,c,s,t,closed=bool(c))
    def layer(key,c,s,t):
        for p in geo[key]:trace(p,c,s,t)
    pdf.saveState();pdf.setLineJoin(1);pdf.setLineCap(1)
    p=pdf.beginPath();p.rect(x,H-y-h,w,h);pdf.clipPath(p,stroke=0)
    rect(x,y,w,h,'#E6E9E4')
    layer('park','#CCDCCA','#B4C7BC',.55)
    layer('terrain',None,'#AEC3B6',.43)
    layer('other',None,chalk,4.6*k)
    layer('paths',None,chalk,1.35*k)
    pdf.setDash(.85,1.35);layer('steps',None,'#B69975',1.55*k);pdf.setDash()
    for a,b,r in geo['trees']:
        i,j=xy(a,-b)
        if x-10<i<x+w+10 and y-10<j<y+h+10:dot(i,j,k*r,'#AEC4B3')
    layer('blocks','#B8C7CA','#F4F6F3',.55)
    layer('station','#D4DFDE','#9FB3B6',.65)
    layer('tracks',None,'#839FA0',.56*k)
    layer('roads',None,'#FDFDFA',8.3*k)
    for m in (3,5):trace(geo['roads'][m],None,'#FDFDFA',15.4*k)
    for i in selected:
        trace(geo['main'][i],None,'#FFFFFF',4.4 if overview else 5.6)
        trace(geo['main'][i],None,colors[i],2.5 if overview else 3.0)
    for a,b,t,angle,size in labels:
        X,Y=xy(a,b);pdf.saveState();pdf.translate(X,H-Y);pdf.rotate(-angle)
        font='italic';length=pdfmetrics.stringWidth(t,font,size)
        # Save the graphics state so the stroke does not carry into the fill pass.
        for mode in [1,0]:
            pdf.saveState()
            tx=pdf.beginText(-length/2,-.28*size);tx.setFont(font,size);tx.setTextRenderMode(mode)
            pdf.setLineWidth(2.4);pdf.setStrokeColor(HexColor('#F5F6F2'));pdf.setFillColor(HexColor('#28484E'))
            tx.textOut(t);pdf.drawText(tx);pdf.restoreState()
        pdf.restoreState()
    for i in pins:
        a,b,_=poses[i-1]['position'];dx,dy=shifts.get(i,(0,0));X,Y=xy(a+dx,-b+dy);sx,sy=xy(a,-b)
        assert x+7<X<x+w-7 and y+7<Y<y+h-7,i
        if dx or dy:line(sx,sy,X,Y,ink,.95);dot(sx,sy,1.55,ink)
        dot(X,Y,9.15,chalk);dot(X,Y,8.15,red if i in (1,12,29,33,40,46) else ink)
        text(X,Y+3,f'{i:02d}','sans',8.6,chalk,'c')
    north(x+31,y+32);scale=100 if overview else 50
    a=x+16;b=y+h-17;d=k*scale
    rect(a-6,b-15,d+12,22,chalk)
    line(a,b,a+d,b,ink,1.25)
    for j in range(3):line(a+j*d/2,b-3.4,a+j*d/2,b,ink,1.1)
    text(a+d/2,b-5,f'{scale} m','sans',8.3,ink,'c')
    pdf.restoreState()
    return xy

def mapcredit():
    finish('© OpenStreetMap contributors    /    ODbL 1.0      +      Scottish Government LiDAR    /    OGL v3.0')

def survey():
    spread('街区总图','01     /     THE GROUND PLAN')
    heading('桥、山脊与城门','A walk through the Old Town')
    xy=base((45,128,662,486),[-570,-256,818,600],range(8),labels=[
        (-302,-182,'Princes Street Gardens',-4,16),(-85,-214,'Princes Street',-3,13),
        (112,-99,'Waverley Station',-8,13),(-222,-35,'The Mound',-14,13),
        (-362,98,'Ramsay Garden',-5,12),(-425,174,'Esplanade',-3,12),
        (-346,278,'Grassmarket',-10,16),(-48,235,'Cowgate',-4,14),
        (82,178,'High Street',-3,13),(100,28,'Market Street',0,12)])
    for i,dx,dy,label in [(1,49,7,'Waverley Bridge'),(12,0,-30,'St Giles’'),(29,22,19,'West Bow'),(33,-16,-26,'Lawnmarket'),(46,-5,-31,'Castle Gate')]:
        a,b,_=poses[i-1]['position'];x,y=xy(a,-b);u=x+dx;v=y+dy
        line(x,y,u,v,red,.85);dot(x,y,4.9,chalk);dot(x,y,3.6,red)
        tw=pdfmetrics.stringWidth(label,'sans',10.2);rect(u-tw/2-4,v-9,tw+8,16,chalk)
        text(u,v+2.4,label,'sans',10.2,red,'c')
    text(732,150,'八条步行线路','song',19)
    para(732,177,'按字母在时间轴找到相机。串联 A、E、F、I 的长镜头是 J。',217,11.6,19)
    for i in range(8):
        y=231+i*42;line(733,y-5,755,y-5,colors[i],2.8)
        text(767,y,codes[i],'sans',12,colors[i]);text(790,y,routes[i],'cn',12.2)
        text(790,y+16,names[i],'italic',12.6,muted)
        jump([13,14,15][0 if i<3 else 1 if i<7 else 2],730,y-16,220,39)
    line(732,558,955,558,'#B6BEB8')
    para(732,578,'彩线取自相机轨迹。等高距 5 米，地形经过平滑处理。图上方沿桥向北，箭头指向格网北。',222,10.4,16)
    mapcredit()

def timing(w):
    seconds=round((w['end']-w['start'])/24)
    return '%02d:%02d'%divmod(seconds,60)

def profile():
    spread('路线和高程','02     /     LONGITUDINAL SECTION')
    heading('从谷底到山脊','Along the camera path')
    text(46,136,'J     /     48 201 – 75 585                                      1 538 m       /       19 min 01 s','sans',11.2,red)
    text(955,136,'相机镜头中心高程，单位为米','cn',11,muted,'r')
    def xy(x,h):return 90+x/1538.407*833,308-(h-55)*1.88
    for h in range(60,111,10):
        x,y=xy(0,h);line(x,y,923,y,'#C5D0CB',.57);text(x-13,y+3,h,'sans',9.5,muted,'r')
    dist=0;walkpoints=[]
    for i in (0,3,4,7):
        w=walks[i];arr=np.array(w['keys'])[:,1:4]
        d=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(arr,axis=0),axis=1))];d*=w['metres']/d[-1]
        points=[xy(dist+dx,z+60)for dx,z in zip(d,arr[:,2])]
        walkpoints.append(points[0]);xx=(points[0][0]+points[-1][0])/2
        brush([xy(dist,55)]+points+[xy(dist+w['metres'],55)],['#D4E5DE','#E9DDD2','#EAD9D8','#D4E5DE'][len(walkpoints)-1],closed=True)
        brush(points,stroke=colors[i],weight=2.05)
        text(xx,294,codes[i],'sans',11.3,colors[i],'c');dist+=w['metres']
    walkpoints.append(points[-1]);assert abs(dist-1538.407)<.01
    for (x,y),name,fr,side,delta in zip(walkpoints,['桥上','教堂西侧','西弯街老井','尖塔下','门楼里'],[48201,58281,64785,69969,75585],['l','c','c','c','r'],[33,25,33,26,21]):
        line(x,y,x,y-delta+4,muted,.6);dot(x,y,4.6,chalk);dot(x,y,3,red)
        text(x,y-delta,name,'cn',11,ink,side);text(x,326,fr,'sans',10.6,red,side)
    line(45,347,955,347,muted,.72)
    for x,n in [(46,'路线'),(87,'分段相机'),(319,'英文名'),(605,'开始帧'),(701,'结束帧'),(822,'时长'),(955,'长度（米）')]:text(x,368,n,'cn',10.6,muted,'r'if x>=605 else 'l')
    for i,w in enumerate(walks):
        y=393+26*i;line(45,y-17,955,y-17,'#CAD3CD',.5)
        text(47,y,codes[i],'sans',11.8,colors[i]);text(87,y,routes[i],'cn',12)
        text(319,y,names[i],'book',14.8)
        for x,num in zip([605,701,822,955],[w['start'],w['end'],timing(w),f"{w['metres']:.1f}"]):text(x,y,num,'sans',11,ink,'r')
    para(45,614,'横轴按镜头行进距离绘制，下方数字是 J 的关键帧号。各段时长按 24 帧每秒计算。D 为独立短片剪辑，始于第 18001 帧。',900,11.65,17)
    finish('J     /     WAVERLEY BRIDGE TO THE CASTLE GATE')

# Each essay follows a specific line of sight that changes as the observer moves.
essays=[
 ('在桥上看石冠','The crown above the railway',
  '沿路缘把视线放低，水洼里只剩天空和栏杆。走近车站再抬头，圣吉尔斯的石冠会在一排烟囱之间露出来。',
  [(69,'贴着路缘',.43,.66),(97,'桥下的铁轨',.56,.55),(81,'烟囱后的石冠',.49,.3)]),
 ('转过弯去','The curve of Cockburn Street',
  '两排石楼在弯道上互相遮挡。经过街角的咖啡店，再回头看，来时的路已经消失了。',
  [(73,'咖啡馆转角',.72,.50),(70,'湿石路面',.53,.78),(75,'靠窗的两张桌子',.48,.49)]),
 ('穿过楼底','A stair through the houses',
  '从沃里斯顿巷往上走，回头能看见谷底的车站。穿过最后一道石拱，视野里换成了教堂北墙。',
  [(57,'高街出口',.47,.46),(98,'回看市场街',.50,.62),(7,'石阶入口',.65,.42)]),
 ('高街的两侧','A square and a courtyard',
  '南侧的教堂把街道分成两股。站在东窗前转身，隔街能看见市政厅拱廊。走进拱廊才会发现里面还围着一座院子。',
  [(25,'圣吉尔斯东窗',.32,.47),(44,'红色电话亭',.38,.58),(95,'市政厅内院',.45,.44)]),
 ('下坡去井边','Down to the Bow Well',
  '从图书馆之间向西转弯，商铺沿下坡逐间展开。走到老井旁再回首，彩色拱窗已被楼角挡住。',
  [(20614,'维多利亚街',.21,.47),(20607,'从上口下行',.65,.5),(20612,'西弯街老井',.69,.66)]),
 ('一条街的两层','Above the shop windows',
  '从井边折回，穿进拱廊里的石梯。等到红门出现，脚下已是刚才那排商铺的屋顶。沿栏杆走到尽头，还能再往上爬。',
  [(20618,'折梯里的壁灯',.52,.53),(20621,'露台上的石板路',.5,.54),(20626,'从街面看栏杆',.37,.44)]),
 ('门里的庭院','The close and the court',
  '窄巷顶上只留一线天光。走进庭院，作家博物馆的转角塔楼才显出完整轮廓。从另一侧下坡，可以绕到银行门前。',
  [(20635,'作家博物馆',.51,.27),(20646,'费舍尔巷',.52,.67),(20691,'银行的铜穹顶',.46,.28)]),
 ('山脊尽头','The last stretch of Castlehill',
  '沿尖塔北侧上坡，经过红色招牌，店面和屋檐在炮弹屋外突然收住。走出最后一个街角，才看得清广场另一端的门楼。',
  [(20673,'城堡广场',.52,.47),(20677,'临街的招牌',.35,.64),(20671,'炮弹屋外',.43,.48)])]

def series():
    for n,(title,eng,note,frames) in enumerate(essays):
        dark=n in (2,5,7);fg=chalk if dark else ink;sm=fog if dark else muted;spot='#F1AD80'if dark else red
        spread(title,'STREET STUDIES     /     %02d  OF  08'%(n+1),dark)
        text(45,98,title,'song',30,fg);text(955,97,eng,'italic',25,spot,'r')
        if n%2==0:
            slots=[(45,122,592,385),(654,122,301,183),(654,342,301,183)]
            desc=(45,569,595)
        else:
            slots=[(361,122,594,385),(45,122,299,183),(45,342,299,183)]
            desc=(361,569,594)
        for (fr,label,fx,fy),(x,y,w,h) in zip(frames,slots):
            pic(fr,x,y,w,h,fx,fy);platekey(x,y+h+19,fr,label,dark)
            text(x+w,y+h+19,'%.1f mm'%cams[fr][4],'sans',9.8,sm,'r')
            jump(16+list(sorted(cams)).index(fr)//66,x,y,w,h+22)
        assert para(desc[0],desc[1],note,desc[2],13.2,23,sm)<632
        x=654 if n%2==0 else 45
        line(x,565,x+300,565,'#617A79' if dark else '#B7C6C0')
        text(x,587,['A    /    101 – 2524','A    /    2867 – 6409','B    /    10414 – 11872','A    /    7096 – 10181','E    /    23230 – 27205','F    /    27301 – 31708','G    /    34084 – 37321','I    /    42811 – 48117'][n],'sans',11.2,spot)
        text(x,607,['在导览第 01 站向东转，俯视车站。','在第 08 站向窄楼旁的小巷看。','第 13 站回望石阶，第 14 站通向高街。','第 11 站和第 23 站隔着市政厅的拱廊。','第 27 站可看彩色拱窗，第 29 站是老井。','第 30 站和第 31 站分处楼梯与露台。','第 35 站去庭院，第 39 站看银行。','第 43 站越过广场，第 46 站回望来路。'][n],'cn',10.8,sm,limit=297)
        jump(13 if n<4 else 14 if n<7 else 15,x,567,300,50)
        finish('CYCLES     /     36 mm SENSOR WIDTH     /     CROPPED FOR PRINT')

mapwords=[
 [(-74,-207,'Princes Street',-2,13),(-88,-148,'Princes St Gardens',-3,12),(102,-104,'Waverley Station',-7,15),(19,-93,'Waverley Bridge',-90,12.6),(103,18,'Market Street',0,12),(77,38,'Cockburn Street',10,12),(194,-64,'North Bridge',-90,12),(-90,113,'Old Town',-4.4,16),(69,167,'High Street',-4,13)],
 [(-218,57,'North Bank St',-4,12),(-94,65,'The Mound',9,12),(-204,88,'Makars’ Court',-7,12),(-195,126,'Lawnmarket',-4,12),(-98,209,'George IV Bridge',90,12),(-222,220,'Victoria Street',-12,12),(-258,247,'West Bow',65,12),(-203,275,'Cowgate',-6,12),(-275,132,'The Hub',0,13)],
 [(-373,63,'Princes Street Gardens',-4,15),(-371,101,'Ramsay Garden',-4,12.3),(-435,169,'Esplanade',-2.3,13.4),(-318,125,'Castlehill',-3,12.4),(-270,184,'The Hub',-2,13),(-386,217,'Johnston Terrace',-8,14),(-366,285,'Grassmarket',-11,16),(-499,89,'Castle Rock',-6,14.6)]]

def local(i):
    title=['从铁路到高街','双层街道与庭院','从尖塔到城堡'][i]
    en=['Waverley & the Mile','Victoria Street & Lawnmarket','Castlehill & the Esplanade'][i]
    spread(title,'WALKING ATLAS     /     SHEET  %02d  OF  03'%(i+1));heading(title,en)
    pins=[list(range(1,24)),[12]+list(range(24,41)),[33]+list(range(40,48))][i]
    selected=[[0,1,2],[3,4,5,6],[7]][i]
    base((45,122,455,496),coords[i],selected,pins,mapwords[i])
    text(527,133,'站号','cn',10,red);text(571,133,'导览位置','cn',10,muted)
    text(709,133,'PLACE','sans',9,muted);text(955,133,'拍摄帧号','cn',10,muted,'r')
    for j,a in enumerate(pins):
        y=158+j*20.35;fr=poses[a-1]['frame'];line(527,y-14,955,y-14,'#BFCCC6',.46)
        text(527,y,f'{a:02d}','sans',10.45,red);text(571,y,stations[a-1][1],'cn',10.86,ink,limit=135)
        text(709,y,stations[a-1][0],'book',13.5,muted,limit=192);text(955,y,fr,'sans',10.05,ink,'r')
        if fr in cams:jump(16+list(sorted(cams)).index(fr)//66,527,y-13,430,19)
        else:jump(4,527,y-13,430,19)
    if i:
        y=158+len(pins)*20.35+5
        line(527,y-11,955,y-11,'#B3C3BE')
        if i==1:
            text(527,y+12,'从井边上露台','song',16,red)
            para(527,y+35,'29 站沿原路回到彩色拱廊。30 站穿过墙内折梯，31 站回望弯街。到了 33 站，可以进庭院，也可从 40 站继续上山。',423,11.6,18)
        else:
            pic(20681,527,y+1,428,187,.5,.32);platekey(527,y+208,20681,'门楼上的徽章与旗帜')
            para(527,y+237,'46 站就在拱门里，转身可以望见整条来路。47 站升到城堡上空，镜头离开地面。',425,11.5,18)
    mapcredit()

def directory(i):
    index=sorted(cams)[i*66:(i+1)*66]
    spread('机位目录  '+['1–66','67–98  /  20601–20634','20635–20692'][i],'CAMERA REGISTER     /     %02d  OF  03'%(i+1))
    heading('摄影机目录',['Frames 1 – 66','67 – 98   /   20601 – 20634','Frames 20635 – 20692'][i])
    for col in range(3):
        x=45+col*309;y=138
        text(x,y,'帧号','cn',10.2,red);text(x+47,y,'镜头名称','cn',10.2,muted);text(x+290,y,'mm','sans',9.6,muted,'r')
        for j,fr in enumerate(index[col*22:(col+1)*22]):
            y=162+20.1*j;line(x,y-14,x+290,y-14,'#C4CFCB',.53)
            info=cams[fr];title=info[0].split('  ',1)[1];mark=fr in tracked
            if mark:dot(x+1.8,y-4,2.25,red)
            text(x+9,y,str(fr),'sans',10.1,red if mark else muted)
            text(x+47,y,title,'book',13,ink,limit=208);text(x+290,y,f'{info[4]:.1f}','sans',9.75,muted,'r')
            link=next((5+q for q,e in enumerate(essays) if fr in [f[0]for f in e[-1]]),{1:1,10:2,20681:15,20684:20}.get(fr))
            if link:jump(link,x,y-12,290,18)
    dot(48,610,2.5,red);text(61,614,'朱红圆点标出 48 张原尺寸成片。镜头焦距按 36 毫米传感器宽度标注。部分成片另调了曝光与焦点。','cn',11,muted)
    finish('BLENDER     /     STILL CAMERAS')

def colophon():
    spread('建模与资料','COLOPHON     /     SOURCES')
    heading('这个街区是怎样搭起来的','Notes on the reconstruction')
    pic(3,45,126,447,202,.5,.52);pic(93,508,126,447,202,.47,.48)
    platekey(45,348,3,'旅馆之间的街口');platekey(508,348,93,'柱廊里的灯和雨渍')
    for x,title,note in [(45,'地块与坡度','原点在市场街环岛，英国国家格网坐标为 E 325702、N 673738，基准高程 60 米。以 OpenStreetMap 轮廓和苏格兰激光雷达数据控制街道与屋顶。桥面、铁路和上层露台分别建模，台阶与坡面衔接。'),(508,'石材与街景','用建筑登记资料、街景和公开摄影比对开间、窗套和屋顶。为石墙单独展开雨水流痕，按窗台、檐口和街面定位污迹。店内陈设、行人及部分立面带有推断，年代有所混合。城堡可走到门楼内。')]:
        text(x,388,title,'song',18.8);assert para(x,412,note,440,12.2,20)<507
    line(45,496,955,496,'#ABBDB5')
    text(45,518,'成片说明','cn',11.7,red)
    para(128,518,'短片、东段 22 张图与前 23 个全景站拍摄于向西扩建之前，远景、人物和材质可能与最终工程略有不同。',810,11.6,17)
    text(45,548,'资料来源','cn',11.7,red)
    for j,s in enumerate(['Map data © OpenStreetMap contributors, ODbL 1.0    /    openstreetmap.org/copyright    /    Scottish Government LiDAR Phase 5',
                          'Contains public sector information licensed under the Open Government Licence v3.0. Contains OS data © Crown copyright and database right 2016.',
                          'Poly Haven, MakeHuman, Freesound    /    CC0        ·        EB Garamond, Inter, Oswald, Noto Sans SC, Noto Serif SC    /    SIL OFL 1.1']):
        text(128,548+16*j,s,'sans',9.35,muted,limit=824)
    pdf.linkURL('https://www.openstreetmap.org/copyright',(126,H-554,677,H-536),relative=0,thickness=0)
    text(128,607,'工程内的 02  Survey 和源代码仓库的 docs 目录收录地理数据、参考影像、材质及录音清单。','cn',11.3,muted)
    finish('EDINBURGH     /     AFTER RAIN                                      1.0')

def outro():
    spread('在门洞回头','',True);pic(20684,0,0,1000,564,.5,.53)
    text(44,617,'回头看那座尖塔。','song',23,chalk)
    text(45,650,'20684     /     FROM THE CASTLE GATE','sans',10.1,fog)
    text(954,618,'Edinburgh after rain','italic',34,chalk,'r')
    text(954,650,'返回目录','cn',11.1,fog,'r');jump(2,0,0,W,H);finish(num=False)

if __name__=='__main__':run()
