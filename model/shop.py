"""Deep street displays, painted shutters, shop doors and lighting."""
from stonework import *
def door(f,x,z,w=1.37,h=2.64,paint='Door',stone='Dressed',transom=True,number='',d=.045):
    depth=.075
    f.b(paint,x,d,z+h/2,w,depth,h,SHOP)
    for i in (-1.,1.):
        f.b(stone,x+i*(w+.19)*.5,d+.057,z+h*.5,.196,.26,h+.07,TRIM)
        f.b('Band',x+i*(w+.055)*.5,d+.164,z+h*.5,.046,.064,h,TRIM)
    f.b(stone,x,d+.073,z+h+.098,w+.51,.26,.226,TRIM)
    f.b('Sill',x,d+.12,z+.016,w+.43,.421,.124,TRIM)
    s=h*.818 if transom else h
    if transom:
        f.pane('Pane warm',x-w*.48,x+w*.48,z+s,z+h-.03,d+.045,GLASS)
        f.b(paint,x,d+.076,z+s,w,.111,.11,TIMBER)
        for i in range(1,5):f.b('Brass',x-w/2+i*w/5,d+.056,z+(s+h)*.5,.016,.013,h-s,TIMBER)
    for xx in (x-w*.215,x+w*.215):
        for a,b in [(.11,.383),(.47,.94)]:
            f.ring(paint,xx,z+s*(a+b)*.5,d+.052,w*.351,s*(b-a),.044,.056,SHOP)
            f.b(paint,xx,d+.06,z+s*(a+b)*.5,w*.351-.135,.055,s*(b-a)-.145,SHOP)
    f.b('Brass',x,d+.074,z+.881,.312,.046,.074,SHOP)
    f.b('Iron dark',x,d+.098,z+.881,.24,.011,.032,SHOP)
    ball('Brass',f.p(x+w*.406,d+.124,z+1.07),.057,8,SHOP)
    if number:f.txt(str(number),x,z+1.74,d+.093,.156,'Gilt','Sans',w*.64)
def plaque(f,x,z,name='COCKBURN STREET',w=1.94,d=.22,code=''):
    f.b('Iron',x,d,z,w+.04,.05,.272,SHOP)
    f.b('White',x,d+.03,z,w,.036,.243,SHOP)
    f.txt(name,x,z+.002,d+.057,.198,'Black','Condensed',w*.935,.001)
    for i in (-1,1):
        for j in (-1,1):ball('Iron',f.p(x+i*(w*.5-.034),d+.055,z+j*.091),.014,6,SHOP)
def wall_lamp(f,x,z,d=.68,h=.52,lit=True):
    f.b('Iron',x,.055,z+.355,.227,.136,.468,IRON)
    beam('Iron',f.p(x,.04,z+.5),f.p(x,d,z+.42),.064,.071,IRON)
    beam('Iron',f.p(x,.095,z+.22),f.p(x,d*.81,z+.457),.035,.035,IRON)
    def lat(m,profile,n=4):
        spindle(m,*f.p(x,d),[(z+h*a,h*b)for a,b in profile],n,key=IRON,offset=f.a+pi/4)
    lat('Iron',[(.42,.025),(.57,.085),(.84,.061)],8)
    lat('Lantern',[(.243,.363),(.306,.409),(.382,.28),(.49,.104)])
    lat('Gas' if lit else 'Linen',[(-.399,.217),(.236,.333)])
    lat('Lantern',[(-.536,.079),(-.391,.254),(-.318,.246)])
    for i,j in circle(4,f.a+pi/4):
        a,b=f.p(x,d)
        tube('Lantern',(a+.244*h*i,b+.244*h*j,z-.369*h),(a+.36*h*i,b+.36*h*j,z+.252*h),.017,5,key=IRON)
    finial(f.p(x,d,z-.697*h),.25*h,'Iron',IRON)
    if lit:light('Gas mantle',f.p(x,d-.025,z-.28),(1.,.53,.218),13.,.17)
def board(f,x,z,t,m='Forest',ink='Gilt',w=.83,h=.644,ft='Roman'):
    x0=x;q=f.p(x0,.186);r=f.p(x0,w+.186)
    a=Frame(q,r)
    f.b('Iron dark',x,.045,z+.26,.083,.195,.682,SHOP)
    f.b('Iron',x,(w+.36)/2,z+h*.5+.275,.057,w+.36,.058,SHOP)
    f.b(m,x,w*.5+.186,z,.077,w,h,SHOP)
    for u in [.15,w-.15]:
        tube('Iron',a.p(u,0,z+h*.499),a.p(u,0,z+h*.5+.285),.015,6,key=SHOP)
    for g in (a,Frame(r,q)):
        g.ring(ink,w*.5,z,.044,w-.07,h-.07,.013,.006,SHOP)
        lines=t.split('|')
        for j,word in enumerate(lines):g.txt(word,w*.5,z+(len(lines)*.5-.5-j)*.189,.053,.215,ink,ft,w*.824)
def a_board(f,x,z,d,title,subtitle='COFFEE',paint='Wood'):
    # hinged pavement sign, two inclined boards
    for side in (-1,1):
        g=f.offset(x-.314,x+.314,d)
        if side<0:g=Frame(g.p(g.L),g.p(0))
        for xx in (0,g.L):
            beam(paint,g.p(xx,.245,z),g.p(xx,.016,z+1.049),.052,.053,SHOP)
        for h in [.141,1.033]:g.b(paint,g.L*.5,.241-h*.207,z+h,g.L+.05,.06,.059,SHOP)
        face('Charcoal',[g.p(.02,.21,z+.15),g.p(g.L-.02,.21,z+.15),g.p(g.L-.02,.02,z+1.03),g.p(.02,.02,z+1.03)],key=SHOP)
        for s,t,h in [(title,.863,.156),('•',.766,.082),(subtitle,.644,.102),('–  –  –',.563,.075),('SERVED',.44,.065),('TODAY',.351,.079)]:
            g.txt(s,g.L*.5,z+t,.292-t*.217,h,'Cream','Roman',.493)
    tube('Brass',f.p(x-.32,d,z+1.074),f.p(x+.32,d,z+1.074),.026,7,key=SHOP)
def awning(f,l,r,z,out,paint,second=None,title=None):
    for j,(a,b) in enumerate(pairs(np.linspace(l,r,round((r-l)/.37)+1).tolist())):
        m=paint if j%2==0 or not second else second
        face(m,[f.p(a,.21,z),f.p(a,out,z-.42),f.p(b,out,z-.42),f.p(b,.21,z)],key=SHOP)
        f.panel(m,[(a,z-.42),(b,z-.42),(b,z-.562),((a+b)*.5,z-.609),(a,z-.562)],out-.021,out,SHOP)
    for x in np.arange(l+.05,r,1.75):beam('Steel',f.p(x,.16,z-.41),f.p(x,out,z-.436),.022,.028,SHOP)
    if title:f.txt(title,(l+r)*.5,z-.51,out+.012,.127,'Cream','Sans',r-l-.37)
def lamps(f,x,z,d,h=.5,n=1):
    p=f.p(x,d)
    spindle('Iron dark',*p,[(z-h,.009),(z,.009)],6,key=INT)
    spindle(rng.choice(['Brass','Copper','Black']),*p,[(z-h-.138,.181),(z-h-.096,.172),(z-h-.042,.094),(z-h+.065,.041)],10,key=INT)
    ball('Filament',f.p(x,d,z-h-.141),.076,8,INT)
def shop_room(f,l,r,z,top,kind,bright=True,deep=2.1,detail=2):
    w=r-l;mid=(r+l)*.5;h=top-z
    f.b('Floor',mid,-deep*.48,z+.04,w,deep+.1,.151,INT)
    f.b('Soffit',mid,-deep*.489,top-.033,w,deep+.069,.099,INT)
    f.b('Shop wall' if bright else 'Deep',mid,-deep,z+h*.5,w,.112,h,INT)
    for i in [l,r]:f.b('Interior',i,-deep*.48,z+h*.5,.075,deep,h,INT)
    if not bright:
        f.pane('Curtain dark',l,r,z+.05,top-.04,-.43,INT)
        for j in np.arange(z+.08,top,.12):f.b('Shutter',mid,-.403,j,w,.047,.026,INT)
        return
    f.b('Wood',mid,-.886,z+.507,w-.19,.5,.817,INT)
    f.b('Wood B',mid,-.886,z+.97,w-.119,.562,.102,INT)
    for j in range(1+int(w//2.1)):
        x=l+(j+.56)*w/(1+int(w//2.1));lamps(f,x,top-.03,-rng.uniform(.71,1.37),rng.uniform(.357,.709))
    if kind=='cafe' or kind=='bar':
        f.b('Charcoal',mid,-deep+.08,z+1.935,w*.61,.093,.768,INT)
        f.ring('Wood B',mid,z+1.935,-deep+.13,w*.63,.802,.04,.06,INT)
        for i,wrd in enumerate(('B R E W S','White coffee   ·   Tea','Fresh bread   ·   Cake') if kind=='cafe' else ('O N   T A P','Local ale    •    Porter','Cask    •    Malt')):
            f.txt(wrd,mid,z+2.129-i*.203,-deep+.169,.142 if i==0 else .088,'Cream','Roman',w*.543)
        if detail>1:
            for j in range(round(w*3.3)):
                x=l+.2+(w-.4)*rng.random()
                if kind=='bar':
                    hh=rng.uniform(.238,.414)
                    spindle(rng.choice(['Bottle','Amber','Glaze green','Grape']),*f.p(x,-.89),[(z+1.028,.06),(z+hh+.913,.059),(z+hh+.94,.024),(z+hh+1.04,.022)],6,key=INT)
                    f.cyl('Paper',x,-.89,z+1.08,z+1.165,.061,6,INT)
                else:
                    f.cyl('Porcelain',x,-.754,z+1.024,z+1.124,.053,8,INT)
                    f.cyl('White',x,-.754,z+1.124,z+1.139,.059,8,INT)
    else:
        for a in [1.025,1.43,1.84]:
            f.b('Wood',mid,-.811,z+a,w-.12,.321,.039,INT)
            x=l+.131
            while x<r-.14:
                dh=rng.uniform(.134,.327);dw=rng.uniform(.067,.158)
                m=rng.choice(['Paper','Leather','Red','Blue','Olive','Ochre','Ceramic','Teal','Peacock','Canvas','Oxblood','Black'])
                f.b(m,x,-.802,z+a+.023+dh/2,dw,.23,dh,INT)
                if rng.random()<.22:f.pane('Gilt',x-dw*.46,x+dw*.46,z+a+.06,z+a+.086,-.683,INT)
                x+=dw+.009
    light('Display • '+kind,f.p(mid,-.91,top-.32),(1,.557,.285),min(102,w*29.),max(.71,w*.55),'AREA',f.p(mid,-.62,z+.45),.56)
def shopfront(f,z,top,name,paint='Forest',ink='Gilt',kind='cafe',doorpos=0,lit=True,canopy=False,sign=False,detail=2,font='Roman'):
    L=f.L;mid=L*.5
    if L<2. or top-z<2.51:
        f.pane('Silver',0,L,z-1.46,top,.011,SHOP)
        door(f,mid,z,min(1.32,L*.72),max(2.19,min(2.71,top-z-.171)),paint)
        return
    faciah=clamp((top-z)*.152,.388,.684)
    head=top-faciah-.225
    doorw=clamp(L/4.1,.987,1.47)
    dx=mid if doorpos==0 else .29+doorw*.5 if doorpos<0 else L-.29-doorw*.5
    f.b(paint,mid,.084,top-faciah*.5-.11,L,.334,faciah,SHOP)
    ledge(f,top-.06,paint,.351,.19,0,L,2,SHOP)
    ledge(f,top-faciah-.151,paint,.263,.094,0,L,1,SHOP)
    f.b(ink,mid,.254,top-.167,L-.218,.014,.021,SHOP)
    f.b(ink,mid,.254,head+.117,L-.218,.015,.012,SHOP)
    if name:f.txt(name,mid,top-faciah*.5-.131,.263,faciah*.764,ink,font,L-.396,.006)
    shelves=[(.137,dx-doorw*.5),(dx+doorw*.5,L-.137)]
    f.b('Band',mid,-.064,z-.664,L,.243,1.461,SHOP)
    for xx in [.138,L-.138,dx-doorw*.5,dx+doorw*.5]:
        f.b(paint,xx,.07,(z+head)*.5-.116,.218,.329,head-z+.364,SHOP)
        for v,w,h in [(head-.079,.313,.16),(head-.21,.28,.062),(z+.184,.286,.536),(z+.468,.302,.073)]:
            f.b(paint,xx,.112,v,w,.328,h,SHOP)
        f.b(ink,xx,.237,(z+head)*.5+.13,.016,.021,head-z-.954,SHOP)
    for l,r in shelves:
        w=r-l
        if w<.218:continue
        shop_room(f,l,r,z,head,kind,lit,2.31,detail)
        f.pane('Shop glass',l,r,z+.47,head,.051,GLASS)
        f.b(paint,(l+r)/2,.077,z+.246,w,.336,.521,SHOP)
        f.b(paint,(l+r)/2,.127,z+.521,w+.05,.344,.081,SHOP)
        for i in range(max(1,round(w/1.3))):
            ww=w/max(1,round(w/1.3))
            f.ring(paint,l+ww*(i+.5),z+.245,.248,ww-.242,.335,.028,.045,SHOP)
        f.b(paint,(l+r)/2,.095,head-.446,w,.12,.092,SHOP)
        nn=max(1,round(w/1.08))
        for j in range(1,nn*2):
            if j%2==0:
                f.b(paint,l+w*j/(nn*2),.086,(head+z+.47)*.5,.051,.093,head-z-.47,SHOP)
            else:f.b(paint,l+w*j/(nn*2),.086,head-.223,.04,.075,.443,SHOP)
    f.b('Sill',dx,.003,z+.053,doorw+.071,.85,.124,SHOP)
    f.b(paint,dx,-.184,(z+head)*.5,doorw,.13,head-z,SHOP)
    for a in [-1,1]:f.b(paint,dx+a*(doorw-.145)*.5,-.042,(z+head)*.5,.102,.326,head-z,SHOP)
    f.pane('Pane warm' if not lit else 'Pane',dx-doorw*.388,dx+doorw*.388,z+.68,head-.16,-.103,GLASS)
    f.ring(paint,dx,(z+.68+head-.16)*.5,-.091,doorw*.768,head-.84-z,.069,.062,SHOP)
    f.ring(paint,dx,z+.391,-.079,doorw*.736,.413,.034,.082,SHOP)
    f.b('Brass',dx+doorw*.322,-.026,z+1.091,.038,.078,.342,SHOP)
    f.b('Paper',dx,-.082,z+1.55,.281,.018,.144,SHOP)
    f.txt('OPEN' if lit else 'CLOSED',dx,z+1.55,-.063,.079,'Black','Sans',.238)
    if sign:board(f,L-.37,head-.426,sign,paint,ink,.914,.712,font)
    if canopy:awning(f,.12,L-.12,head+.021,1.25,paint,None,kind.upper())
