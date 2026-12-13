"""Countertop objects in metre units. One collection per display for fast relighting."""
from mesh import *
import hashlib

base='Library/Windows/'
f=Frame((0.,0.),(1.,0.))
small=random.Random(72)
WARE='Stock'
def metal(m,x,y,z,profile,n=14):
    spindle(m,x,y,[(z+h,r)for h,r in profile],n,key=WARE,smooth=True)
def rod(m,a,b,r):tube(m,a,b,r,8,key=WARE,smooth=True)
def stamp(t,x,y,z,h=.037,ink='Milk',w=.28,font='Sans'):
    f.txt(t,x,z,-y,h,ink,font,w,.0006)
def cup(x,y,z,m='Milk',flip=True):
    metal(m,x,y,z,[(0,.047),(.016,.049),(.056,.042),(.079,.033),(.084,.034)],14)
    pipe(m,[(x+.036+.027*sin(pi*i/8),y,z+.043-.022*cos(pi*i/8))for i in range(9)],.005,5,WARE)
    if flip:metal('Cream',x,y,z,[(.084,.031),(.085,.028)])
def machine():
    group(base+'Leith • espresso')
    for x in (-.36,.36):
        for y in (-.151,.146):metal('Black rubber',x,y,0,[(0,.026),(.064,.022)])
    box('Nickel',0,0,.074,.847,.501,.074,key=WARE)
    box('Piano',0,.117,.26,.817,.227,.314,key=WARE)
    box('Brushed aluminium',0,.005,.364,.882,.496,.143,key=WARE)
    box('Piano',0,-.246,.361,.846,.019,.104,key=WARE)
    box('Enamel ivory',0,.006,.439,.862,.478,.024,key=WARE)
    for s in (-1,1):
        a=.42*s
        box('Enamel ivory',a,.008,.249,.044,.47,.385,key=WARE)
        for h in [.123,.405]:
            rod('Brass',(a,-.233,h),(a,.244,h),.008)
        rod('Nickel',(.43*s,-.179,.437),(.43*s,-.179,.506),.007)
        rod('Nickel',(.43*s,-.179,.506),(.43*s,.219,.506),.007)
        for x in [.21*s,.36*s]:
            rod('Piano',(x,-.25,.355),(x,-.285,.355),.031)
            rod('Nickel',(x,-.282,.355),(x,-.288,.355),.018)
        pipe('Nickel',[(.352*s,-.18,.295),(.328*s,-.225,.219),(.407*s,-.244,.105)],.008,8,WARE)
        for x in [.111*s,.241*s]:
            metal('Stainless',x,-.162,.234,[(0,.033),(.016,.054),(.053,.047),(.071,.048)])
            rod('Steel',(x,-.156,.242),(x+.052,-.246,.242),.012)
            rod('Piano',(x+.052,-.246,.242),(x+.108,-.331,.242),.018)
            cup(x,-.117,.113,'Porcelain')
            for j in range(4):
                u=x+(j-1.5)*.017
                rod('Cool screen' if j==0 else 'Opal',(u,-.255,.387),(u,-.26,.387),.005)
    for j in range(32):
        x=(j-15.5)*.024
        rod('Stainless',(x,-.236,.111),(x,-.011,.111),.003)
    rod('Brass',(-.431,-.179,.504),(.431,-.179,.504),.007)
    for j in range(6):
        x=(j-2.5)*.134
        for k in range(1+(j+1)%3):
            cup(x,-.054,.451+k*.075)
        cup(x,.105,.451,'Porcelain')
    stamp('L E I T H',0,-.257,.354,.031,'Gilt',.149)
def grinder():
    group(base+'Burr grinder')
    box('Piano',0,0,.027,.217,.32,.049,key=WARE)
    metal('Bakelite',0,.05,.048,[(0,.087),(.018,.094),(.231,.071),(.285,.091),(.323,.089)])
    metal('Stainless',0,.05,.371,[(0,.093),(.032,.093),(.047,.061)])
    metal('Bottle brown',0,.05,.414,[(0,.046),(.065,.131),(.212,.123)],18)
    metal('Black rubber',0,.05,.621,[(0,.121),(.017,.126),(.021,.073)])
    box('Piano',0,-.027,.287,.134,.138,.09,key=WARE)
    box('Cool screen',0,-.099,.29,.094,.006,.052,key=WARE)
    metal('Nickel',0,-.069,.184,[(0,.021),(.013,.023),(.064,.049)])
    metal('Brushed aluminium',0,-.097,.051,[(0,.035),(.105,.042),(.112,.044)])
def baking():
    group(base+'Viennoiserie')
    for j in range(2):
        z=j*.182
        box('Wood B',0,.01,z+.031,.709,.411,.039,key=WARE)
        box('Ceramic',0,.009,z+.055,.67,.396,.018,key=WARE)
        for i in range(8):
            x=(i%4-1.5)*.158;y=(i//4-.5)*.177;h=z+.084
            if j:
                for k in range(7):
                    t=k/3-1
                    ball('Bread' if k%2 else 'Golden crust',(x+.057*t,y-.045*t*t,h+.011*(1-t*t)),(.014,.047-.033*t*t,.038-.021*t*t),8,WARE)
            else:
                metal('Pulp',x,y,h-.019,[(0,.044),(.047,.052)],9)
                ball('Golden crust',(x,y,h+.032),(.059,.061,.046),10,WARE)
                for k in range(7):
                    ball('Espresso',(x+.035*cos(k*1.8),y+.034*sin(k*1.8),h+.067),.006,5,WARE)
        for x,label in [(-.186,'BUTTER  •  3.20'),(.155,'BAKED  HERE')]:
            box('Ivory',x,-.199,z+.07,.142,.005,.06,key=WARE)
            stamp(label,x,-.202,z+.07,.02,'Espresso',.121)
    for x in (-.348,.348):
        for y in (-.201,.216):rod('Brass',(x,y,0),(x,y,.42),.006)
    box('Glass',0,.005,.418,.697,.424,.009,key=WARE)
    box('Glass',0,-.206,.219,.697,.005,.397,key=WARE)
def larder():
    group(base+'Single origins')
    for i in range(5):
        x=(i-2)*.123;y=.111
        c=['Coffee sack','Milk','Ochre','Muted','Coffee sack'][i]
        h=small.uniform(.22,.312)
        box(c,x,y,h*.5,.109,.119,h,key=WARE)
        box('Wood',x,y,h-.013,.113,.127,.015,key=WARE)
        box('Ivory',x,y-.062,h*.59,.083,.004,.095,key=WARE)
        stamp(['WEST','KENYA','HOUSE','COCOA','BRAZIL'][i],x,y-.066,h*.61,.019,'Charcoal',.077)
    for i in range(3):
        x=(i-1)*.199;y=-.074;h=.142+.05*(i%2)
        metal(['Bottle brown','Coffee sack','Espresso'][i],x,y,0,[(0,.065),(.01,.074),(h,.073),(h+.014,.059)])
        metal('Brass',x,y,h+.016,[(0,.072),(.021,.072),(.025,.014),(.04,.013)])
        box('Paper',x,y-.072,.073,.084,.004,.047,key=WARE)
        stamp(['BEANS','TEA','CACAO'][i],x,y-.076,.073,.019,'Charcoal',.078)
def drinks():
    group(base+'Malt • stepped')
    for k in range(3):
        y=(1-k)*.136;z=.332-.158*k
        box('Wood B',0,y,z*.5,.816,.14,z,key=WARE)
        box('Brass',0,y-.066,z-.016,.817,.013,.016,key=WARE)
        for j in range(7):
            x=(j-3)*.114+small.uniform(-.009,.009)
            h=small.uniform(.23,.365)
            m=small.choice(['Bottle glass','Honey whisky','Amber','Bottle','Glaze green','Bottle brown','Grape','Bitter'])
            metal(m,x,y,z,[(0,.039),(.011,.046),(h*.627,.044),(h*.691,.041),(h*.78,.018),(h,.0143)],10)
            wrap=small.choice(['Ivory','Milk','Charcoal','Coffee sack','Red mac'])
            metal(wrap,x,y,z,[(h*.166,.046),(h*.571,.045)],10)
            metal(small.choice(['Gold','Piano','Amber','Carmine']),x,y,z,[(h*.876,.017),(h-.012,.017),(h-.011,.019),(h+.008,.019)],10)
            metal('Gilt',x,y,z,[(h*.209,.0465),(h*.227,.0465)],10)
            if k==2 or j%3==1:
                stamp(small.choice(['ISLAY','GLEN','PEAT','MALT','THE 12']),x,y-.046,z+h*.401,.016,'Gilt' if wrap=='Charcoal' else 'Espresso',.064)
    group(base+'On draught')
    for q in [-1,1]:
        x=q*.239
        metal('Brass',x,.071,.0,[(0,.054),(.035,.042),(.04,.029),(.32,.029),(.35,.042)])
    rod('Brass',(-.29,.071,.355),(.29,.071,.355),.048)
    for j in range(4):
        x=(j-1.5)*.137
        rod('Brass',(x,.063,.354),(x,-.091,.354),.026)
        rod('Stainless',(x,-.089,.356),(x,-.117,.232),.014)
        rod('Iron dark',(x,-.072,.383),(x,-.063,.501),.013)
        ball('Dark leather',(x,-.063,.49),(.023,.025,.066),8,WARE)
        rod('Gilt',(x,-.079,.384),(x,-.119,.384),.051)
        rod(['Red','Ink blue','Cream','Bottle green'][j],(x,-.118,.384),(x,-.12,.384),.045)
        stamp(['IPA','CASK','DARK','1886'][j],x,-.122,.384,.026,'Espresso' if j==2 else 'Ivory',.077)
def print_shop():
    group(base+'Prints • rail')
    wc=['Parchment','Ochre','Coffee sack','Ivory','Canvas','Oxblood','Old lines','Fog','Indigo','Petrol','Rust','Worn red']
    for row in range(2):
        z=row*.47
        box('Wood',0,.014,z+.026,1.149,.246,.04,key=WARE)
        for i in range(4):
            x=(i-1.5)*.28;h=z+.24
            box('Paper',x,0,h,.253,.073,.374,key=WARE)
            f.ring('Espresso',x,h,.042,.255,.379,.016,.026,WARE)
            f.pane(small.choice(wc[:5]),x-.095,x+.095,h-.137,h+.134,.041,WARE)
            for j in range(10):
                a=x-.093+.0186*j;b=h+small.uniform(-.087,.022)
                f.pane(small.choice(wc[5:]),a,a+.0188,h-.093,b,.043+j*.0001,WARE)
                if j%3==2:f.panel('Indigo',[(a-.004,b),(a+.009,b+.05),(a+.022,b)],.044,.0448,WARE)
            rod('Cream',(x-.056,-.043,h+.048),(x-.056,-.046,h+.048),.021)
            stamp(['WAVERLEY','CALTON','THE MOUND','EDINBURGH'][i],x,-.046,h+.089,.02,'Charcoal',.17)
    group(base+'Vinyl • new releases')
    for r in range(3):
        h=r*.359
        box('Black',0,.022,h+.019,1.134,.263,.037,key=WARE)
        for j in range(3):
            x=(j-1)*.366;z=h+.195
            a,b=small.sample(wc,2)
            box(a,x,.021,z,.312,.202,.312,key=WARE)
            rod('Piano',(x,-.078,z),(x,-.081,z),.128)
            rod(b,(x,-.081,z),(x,-.083,z),.051)
            stamp(small.choice(['D U B','F I V E','JAZZ','S O U L','Nº 7','BEAT']),x,-.085,z+.069,.039,'Milk',.243)
            f.pane('Paper',x+.084,x+.148,z-.141,z-.112,.087,WARE)
def knitwear():
    group(base+'Lambswool')
    palette=['Green tartan','Forest tartan','Silk scarf','Calico','Berry','Navy','Tartan','Scarlet','Stone knit','Oat cashmere']
    for k in range(3):
        x=(k-1)*.292
        for j in range([8,11,7][k]):
            z=.035+j*.061;m=small.choice(palette)
            box(m,x,.034,z,.272,.377,.057,key=WARE)
            rod(m,(x-.134,-.154,z),(x+.134,-.154,z),.028)
            f.pane('Paper',x+.031,x+.096,z-.021,z+.012,.183,WARE)
    for i in [-1,1]:rod('Brass',(.443*i,.125,0),(.443*i,.125,1.272),.011)
    rod('Brass',(-.476,.125,1.266),(.476,.125,1.266),.013)
    for i in range(4):
        x=(i-1.5)*.218
        a,b=small.sample(palette,2)
        z=.771 if i in (1,2) else .609
        for j in range(8):
            l=x-.1+j*.025;d=-.096+cos(j*2.16)*.017;d2=-.096+cos((j+1)*2.16)*.017
            for q,u in enumerate(np.linspace(z,1.265,24)[:-1]):
                v=u+(1.265-z)/23
                m=b if q%8 in [1,2] or j in (1,5) else 'Cream' if q%8==6 else a
                face(m,[f.p(l,d,u),f.p(l+.025,d2,u),f.p(l+.025,d2,v),f.p(l,d,v)],key=WARE)
            rod(a,f.p(l,d,z),f.p(l+.01,d+.01,z-.046),.0024)
def library():
    machine();grinder();baking();larder();drinks();print_shop();knitwear()
def deck(f,l,r,z,top,name,kind):
    """Local coordinate +Y points into the shop. The worktop datum is at z + 1.021."""
    w=r-l;c=(l+r)*.5;h=top-z
    seed=int.from_bytes(hashlib.sha256((name+str(f.p(c))).encode()).digest()[:5],'big')
    gen=random.Random(seed)
    def prop(model,x,s=1.,y=-.88,v=1.021,a=0):
        copygroup(base+model,f.p(x,y,z+v),f.a+a,(s,s,s))
    if w<.55:return
    # Glass panes vary independently. Keep each textile rack lower than the transom.
    if kind in ('cafe','bar'):
        n=max(1,int((w-.16)/1.019))
        size=min(.995,(w-.16)/n/.949)
        if kind=='cafe':
            if 'Milkman' in name:stock=['Viennoiserie','Leith • espresso','Burr grinder','Single origins']
            else:stock=gen.sample(['Single origins','Leith • espresso','Viennoiserie','Burr grinder'],4)
        else:stock=['Malt • stepped','On draught','Malt • stepped']
        for j in range(n):
            model=stock[j%len(stock)]
            x=l+.082+(w-.164)*(j+.5)/n
            prop(model,x,size,-.89,1.021,gen.uniform(-.038,.044))
            if model=='Burr grinder' and size>.64:
                prop('Single origins',x+.316*size,size*.501)
        if w>2.8 and h>2.12:
            for side in [-1,1]:
                x=c+side*w*.405
                for k in range(2):
                    h1=(1.21+.564*k)
                    f.b('Wood B',x,-1.984,z+h1,w*.167,.378,.049,'Wall shelves')
                    if kind=='bar':prop('Malt • stepped',x,min(.651,w*.172),-1.991,h1+.0245)
                    else:prop('Single origins',x,min(.866,w*.237),-1.972,h1+.0245)
        if 'Milkman' in name or (gen.random()>.46 and w>1.6 and h>2.26):
            cx=l+w*.5/max(1,round(w/1.08))
            cz=z+min(1.41 if name=="The Milkman" else 1.79,h-.873)
            lines=['THE MILKMAN','ESPRESSO   •   FILTER','COCKBURN ST'] if 'Milkman' in name else (['MALT','& ALES','EDINBURGH'] if kind=='bar' else ['COFFEE','&  CAKE','TAKE AWAY'])
            for k,line in enumerate(lines):f.txt(line,cx,cz+.125*(1-k),.054,[.109,.058,.069][k],'Porcelain' if kind=='cafe' else 'Gilt','Roman',min(w*.76,.766),.0006)
            for a in [-1,1]:f.b('Cream',cx,.054,cz+.191*a,min(.479,w*.67),.002,.006,'Signwriting')
    else:
        m=' '.join(name.split()).upper()
        if 'UNDERGROUND' in m:typ='Vinyl • new releases'
        elif kind=='gallery' or any(q in m for q in ('ANTIQUES','MINALIMA','GALLERY','MUSEUM','JEWELLER','THISTLE','EDINBURGH','PRESS')):typ='Prints • rail'
        elif any(q in m for q in ('SWISH','KILT','N E S S','WEAVER','ARMSTRONG','SCOTTISH','GIFTS','GIFT','C O O K','MARCHBRAE','PERRE','P E R R E')):typ='Lambswool'
        else:typ=None
        if typ:
            n=max(1,int((w-.061)/1.251))
            for j in range(n):
                x=l+(j+.5)*w/n
                prop(typ,x,min(.941,(w-.074)/n/1.18,max(.34,(h-1.391)/1.277)),-.487)
                f.b('Wood B',x,-.482,z+1.002,w/n-.074,.501,.038,'Window ledge')
        else:
            for ix in range(max(1,round(w/1.07))):
                x=l+w*(ix+.5)/max(1,round(w/1.07))
                s=min(.804,w*.83)
                for j in range(4):
                    f.b('Paper',x,-.465,z+1.044+j*.044,.293*s,.234*s,.041,'Bindings')
                    f.b(gen.choice(['Ink','Carmine','Blue','Forest','Claret']),x,-.34,z+1.044+j*.044,.304*s,.022,.045,'Bindings')
                    f.txt(gen.choice(['SCOTT','EDINBURGH','POEMS','SKYE','R. L. STEVENSON']),x,z+1.044+j*.044,-.326,.025,'Gilt','Roman',.233*s,.0006)
                f.b('Wood B',x,-.476,z+.997,.46*s,.392,.053,'Window ledge')
    if h>=2.01 and w>.91:
        f.b('Wood B',c,-.292,z+.674,w-.088,.489,.031,'Window ledge')
        for x in [l+.191,r-.191]:
            f.b('Brass',x,-.094,z+.754,.022,.013,.128,'Window ledge')
        f.b('Brass',c,-.094,z+.811,w-.371,.013,.011,'Window ledge')
        if kind=='cafe':
            prop('Single origins',l+.37,.617,-.313,.69,gen.uniform(-.22,.13))
        elif kind=='bar':
            prop('Malt • stepped',c,.58,-.295,.691)
        if gen.random()>.35:
            f.b('Opal',r-.251,-.033,z+.775,.258,.009,.172,'Hours')
            for j,line in enumerate(['OPEN DAILY','9am   —   6pm','•    •    •']):
                f.txt(line,r-.251,z+.825-j*.052,-.026,.034,'Black','Roman',.243,.0004)
    if w>1.29 and h>2.122:
        light('Pelmet • '+name,f.p(c,-.283,top-.174),(1.,.726,.481),min(35,w*8.46),w*.87,'AREA',f.p(c,-.669,z+1.16),.159)
