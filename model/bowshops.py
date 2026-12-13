"""Painted shops between the West Bow and George IV Bridge.

The retaining structure is walked on at the top, cut into for the shops below,
and pierced completely at the foot of the stairs. All arch openings are geometry.
"""
from bowplan import *
from shop import *
from furnishings import basket, LIB
from bowground import B

def cutround(f,c,r,b,h,t,m,ret=-.37,rise=None,edge=None,n=16):
    """One round-headed void per section, from b to the spring at h, with curved soffit."""
    if rise is None:rise=r
    lo,hi=c-r,c+r
    x0,x1=(0.,f.L) if edge is None else edge
    f.pane(m,x0,lo,b,t,0.,WALL)
    f.pane(m,hi,x1,b,t,0.,WALL)
    arc=[(c-r*cos(i*pi/n),h+rise*sin(i*pi/n))for i in range(n+1)]
    for (x,z),(u,w) in pairs(arc):
        face(m,[f.p(x,0,z),f.p(u,0,w),f.p(u,0,t),f.p(x,0,t)],key=WALL)
    profile=[(lo,b)]+arc+[(hi,b)]
    ribbon(m,[f.p(x,0,z)for x,z in profile],[f.p(x,ret,z)for x,z in profile],key=TRIM)
    if ret<-.786:
        # Interior skin: the masonry is visible from both sides under a covered walk.
        g=Frame(f.p(x1,ret),f.p(x0,ret))
        cutround(g,x1-c,r,b,h,t,m,-.003,rise,n=n)

def lightfan(f,x,h,r,d=-.197,trim='Sash',gl='Pane',rise=None,bars=5,blind=False):
    if rise is None:rise=r
    y=rise/r
    archfill(f,x,h,r,d-.074,gl,y,16)
    if blind:return
    archfill(f,x,h,r,d,'Glass',y,16)
    # Spokes and a small concentric half-light.
    a=max(.111,.301*r)
    for j in range(1,bars+1):
        v=pi*j/(bars+1)
        f.line(trim,x+a*cos(v),h+y*a*sin(v),x+r*cos(v),h+rise*sin(v),d+.017,.028,.026,TIMBER)
    for i in range(10):
        p=i*pi/10;q=p+pi/10
        f.line(trim,x+a*cos(p),h+y*a*sin(p),x+a*cos(q),h+y*a*sin(q),d+.018,.027,.029,TIMBER)
    f.b(trim,x,d+.024,h,2*r+.021,.057,.069,TIMBER)
    for i in range(14):
        p=i*pi/14;q=p+pi/14
        f.line(trim,x+r*cos(p),h+rise*sin(p),x+r*cos(q),h+rise*sin(q),d+.007,.085,.064,TIMBER)

def trough(f,x,z,w=1.2,k=0):
    f.b('Iron green',x,.243,z-.107,w,.353,.247,IRON)
    f.b('Iron',x,.246,z+.02,w+.052,.391,.052,IRON)
    f.b('Mulch',x,.252,z+.059,w-.008,.34,.035,IRON)
    for a in (-1.,1.):
        b=x+w*.393*a
        beam('Cast',f.p(b,.379,z-.228),f.p(b,.037,z-.487),.042,.052,IRON)
        f.b('Cast',b,.258,z-.24,.054,.442,.067,IRON)
    for i in range(3):
        p=f.p(x+(i-1)*w*.319,.311,z+.064)
        size=rng.uniform(.523,.789)
        copygroup(LIB+['Window geranium','Hanging heather','Trailing ivy'][(k+i)%3],p,rng.random()*tau,
                  (size,size,size*rng.uniform(.83,1.15)))

def archsash(g,b,t,sill,h,r,m,rim,trim='Sash',double=False,flowers=False,blank=False,lit=.28):
    L=g.L;x=L*.5;l=x-r;u=x+r
    aa=min(sill-.251,b)
    cutround(g,x,r,aa,h,t,m,-.312)
    if sill>b:g.pane(m,l-.001,u+.001,aa,sill,0.,WALL)
    lightfan(g,x,h,r,-.108,trim,m if blank else wglass(lit),bars=4,blind=blank)
    w=clamp((L-2*r)*.235,.088,.179)
    arch(g,x,h,r,w,.126,rim,1.,16,False,-.044,False)
    arch(g,x,h,r+w*.936,.061,.162,rim,1.,14,False,-.036,False)
    g.panel(rim,[(x-.099,h+r-.045),(x+.099,h+r-.045),(x+.182,h+r+w+.19),(x-.182,h+r+w+.19)],.01,.181,ORN)
    for a in [-1,1]:
        q=x+a*(r+.5*w)
        g.b(rim,q,.029,(sill+h)*.5-.092,w+.011,.165,h-sill+.187,TRIM)
        g.b(rim,q,.082,h+.018,w+.074,.191,.186,TRIM)
        g.b(rim,q,.084,sill-.197,w,.134,.221,TRIM)
        g.b(rim,q,.123,h-.034,w+.129,.16,.048,TRIM)
    ledge(g,sill-.068,rim,.212,.153,l-w-.045,u+w+.045)
    d=-.116
    if blank:
        g.pane(m,l,u,sill,h,d,TRIM)
        return
    if double:
        split=lerp(sill,h,.497)
        for a,c in [(sill+.17,split-.376),(split+.322,h)]:
            sashes(g,x,a,r*2,c-a,d,trim,3,detail=2,lit=lit)
        for a,c in [(sill,sill+.176),(split-.376,split+.322)]:
            g.pane(m,l,u,a,c,.0,TRIM)
            g.b(rim,x,.053,a+.013,2*r,.11,.064,TRIM)
            g.b(rim,x,.051,c-.032,2*r,.158,.095,TRIM)
            g.ring(rim,x,(c+a)*.5,.033,2*r-.047,c-a-.126,.039,.03,TRIM)
    else:
        sub=clamp((h-sill)*.19,.184,.462)
        g.pane(m,l,u,sill,sill+sub,.002,TRIM)
        g.b(rim,x,.058,sill+sub,2*r,.129,.089,TRIM)
        sashes(g,x,sill+sub,r*2,h-sill-sub,d,trim,3,detail=3,lit=lit)
    if flowers:trough(g,x,sill+.058,r*2+.106,rng.randint(0,2))

def cornice_slope(f,t0,t1,m,d=.088):
    for v,h,z,mt in [(.18,.085,-.314,m),(.132,.161,-.225,m),(.226,.045,-.194,m),(.271,.042,-.151,'Band')]:
        beam(mt,f.p(0,d,t0+z),f.p(f.L,d,t1+z),v,h,TRIM)

def book_stand(f,x,z,d,m='Books blue'):
    g=f.offset(x-.485,x+.485,d)
    for v in [-1,1]:
        a=Frame(g.p(g.L,0),g.p(0,0)) if v<0 else g
        for u in [.037,a.L-.037]:
            beam(m,a.p(u,.259,z-.043),a.p(u,.036,z+1.157),.053,.053,SHOP)
        for k in range(3):
            y=z+.138+.32*k;h=.249-k*.061
            a.b(m,.485,h,y,.909,.225,.046,SHOP)
            a.b(m,.485,h+.115,y+.034,.911,.031,.091,SHOP)
            a.b(m,.485,h-.075,y+.12,.9,.024,.269,SHOP)
            b=.074
            while b<.812:
                w=min(.911-b,rng.uniform(.102,.206))
                a.b(rng.choice(['Cream','Peacock','Printed','Wine','Paper','Milk','Pine','Parchment']),b+w*.5,h+.028,
                    y+.158,w-.004,.097,rng.uniform(.217,.311),SHOP)
                a.b('Gold',b+w*.5,h+.078,y+.209,w*.717,.006,.015,SHOP)
                b+=w
        a.b(m,.485,.054,z+1.127,.957,.056,.184,SHOP)
        a.txt('BOOKS  ·  PRINTS',.485,z+1.133,.092,.109,'Cream','Roman',.832)

# Curvature of the façade is independent of its vertical subdivision. At the western
# corner one frontage turns through three facets without imposing a row of false doors.
specs={
    2:[('CLARKSONS','Forest','Gilt','gallery',-1,'Pigeon grey','Charcoal',1.)],
    3:[('CLARKSONS','Forest','Gilt','gallery',1,'Pigeon grey','Charcoal',1.)],
    4:[('Walker  Slater','Forest','Cream','cloth',-1,'Bow grey','Charcoal',1.)],
    5:[('44','Forest','Cream','cloth',0,'Bow grey','Charcoal',1.)],
    6:[('LADIESWEAR','Forest','Cream','cloth',1,'Bow grey','Charcoal',1.)],
    7:[('red door gallery','Pigeon grey','Bow red','gallery',0,'Bone white','Bow grey',1.)],
    8:[('M U S E U M','Clove brown','Gilt','gallery',-1,'Forty orange','Clove brown',.458),
       ('MUSEUM  CONTEXT','Bow blue','Cream','gallery',0,'Bow blue','Bone white',1.)],
    9:[('Whirlybird','Bow blue','Gilt','gallery',1,'Bow blue','Bone white',.5),
       ('Oink','Violet slate','Oink pink','larder',0,'Bow grey','Oink pink',1.)],
    10:[('THE EDINBURGH NATURAL SKINCARE CO.','Bone white','Clove brown','apothecary',1,'Malachite','Bow vermilion',.325),
        ('I. J. MELLIS & SON','Clove brown','Bone white','dairy',1,'Heather lime','Bow vermilion',.493),
        ('The ELEPHANT HOUSE','Bow vermilion','Bone white','cafe',-1,'Heather lime','Bow vermilion',.66),
        ('THE WHISKY SHOP','Bow ink','Bone white','bar',-1,'Ochre lime','Bow vermilion',1.)],
    11:[('C u t t e a   S a r k','Bow ink','Gilt','cafe',0,'French blue','Bow vermilion',.498),
        ('','Lake turquoise','Bone white','cloth',-1,'Lake turquoise','Lake turquoise',1.)],
    12:[('S W I S H','Lake turquoise','White','cloth',0,'Lake turquoise','Lake turquoise',1.)],
}

def stock(g,name,z):
    # A small set of separately turned wheels on a walnut shelf and their price tickets.
    is_cheese='MELLIS' in name
    a,b=(.316,1.153) if is_cheese else (.562,g.L-1.895)
    key='12 • Retail stock'
    height=z+.661
    for j in range(3):
        g.b('Wood B',(a+b)*.5,-.225,height,b-a,.368,.052,key)
        n=max(1,int((b-a)/(.291 if is_cheese else .145)))
        for i in range(n):
            x=lerp(a,b,(i+.5)/n)
            if is_cheese:
                size=min(.134,(b-a)/n*.477)
                u,v=g.p(x,-.231)
                choice=rng.choice(['Waxed rind','Farmhouse','Wine wax'])
                for q in range(2):
                    k=height+.026+.119*q
                    spindle(choice,u,v,[(k,.938*size),(k+.016,size),(k+.107,size),(k+.119,size*.938)],16,key=key)
                    spindle('Wax paper',u,v,[(k+.03,size+.003),(k+.076,size+.003)],16,key=key)
            else:
                u,v=g.p(x,-.206);a0=height+.024
                a1=a0+rng.uniform(.139,.18)
                spindle('Bottle brown',u,v,[(a0,.048),(a1-.039,.051),(a1-.008,.024),(a1,.021)],10,key=key)
                spindle('Black',u,v,[(a1,.024),(a1+.031,.024)],10,key=key)
                spindle('Cream',u,v,[(a0+.019,.051),(a1-.047,.053)],10,key=key)
            if i%3==0:
                g.b('Charcoal',x,-.031,height+.062,.123,.014,.089,key)
                g.txt(['CHEDDAR','MULL','CROWDIE'][j] if is_cheese else ['ROSE','OLIVE','LAVENDER'][j],x,height+.068,-.022,.024,'White','Sans',.111,.0003)
        height+=.369
def threshold(g,z,fn):
    p=g.p(.5*g.L)
    a,b=[fn(*g.p(u))for u in (0,g.L)]
    t=z+.029;lim=min(a,b)-.923
    g.b('Base',g.L/2,-.092,(lim+t)*.5,g.L,.216,t-lim,WALL)
    g.b('Coping',g.L/2,.066,z-.075,g.L,.298,.181,WALL)
    gap=z-min(a,b)
    if gap>.188:
        n=int(gap/.176)
        for j in range(n):
            width=g.L*(1-(j+1)/(n+1))
            h=t-.147*(j+1)
            g.b('Granite',width*.5,.256+.137*j,h-.09,width,.513,.18,TRIM)

def lower(j,f,a,b):
    t0,t1=terracez(*a),terracez(*b)
    end=min(t0,t1)-.2
    t=max(t0,t1)-.088
    L=f.L;c=L*.5;z=bfoot(*f.p(c))+.029
    if j<2:
        n=round(L/3.66)
        for i in range(n):
            g=f.offset(L*i/n,L*(i+1)/n)
            u=g.L*.5;p=g.p(u);b0=bfoot(*p);z1=terracez(*p)
            archsash(g,b0-2.28,t,b0+5.59,z1-1.672,.713,'Whinstone','Band','Sash B',blank=(i%5==1),lit=.087)
            # Rubble and iron-bound boarded storage openings face the back court.
            g.b('Door',u,.026,b0+1.568,2.224,.067,3.374,SHOP)
            for v in np.arange(-1.,1.08,.114):g.b('Sash dark',u+v,.068,b0+1.537,.099,.022,3.22,SHOP)
            for h in [.614,2.527]:g.b('Iron',u,.091,b0+h,2.143,.041,.104,SHOP)
            arch(g,u,b0+3.18,1.127,.202,.156,'Sill',.671)
            archfill(g,u,b0+3.18,1.128,.097,'Charcoal',.67)
        cornice_slope(f,t0,t1,'Band')
        return
    if j in specs:
        a0=0.
        for k,(name,paint,ink,kind,dx,base,trim,a1) in enumerate(specs[j]):
            g=f.offset(a0*L,a1*L);a0=a1
            s=g.L*.5;xx,yy=g.p(s)
            z=bfoot(xx,yy)+.063
            head=sample([(-272,20.631),(-260,21.219),(-254,21.401),(-246.,21.776),(-238.3,22.257),
                         (-236.,22.633),(-228.,22.831),(-224.,22.996),(-218.,23.108),(-204.,23.665)],xx)
            head=max(z+2.755,head)
            # Profile returns to the deck and the slope over the door.
            threshold(g,z,bfoot)
            if j in (5,6):
                g.b(paint,s,.048,head-.392,g.L,.268,.768,SHOP)
                g.txt(name,s,head-.363,.192,.263,ink,'Roman',g.L-.183)
                ledge(g,head-.06,paint,.317,.132)
                shop_room(g,.123,g.L-.123,z,head-.776,'cloth',True,2.08,2,'SWISH')
                g.pane('Shop glass',.083,g.L-.083,z+.414,head-.743,.068,GLASS)
                g.b(paint,s,.014,z+.208,g.L,.298,.421,SHOP)
                for x in [.1,g.L-.1]:pilaster(g,x,z,head-.711,.162,.169,paint)
            else:
                sign={'Whirlybird':'THE|WHIRLYBIRD','Walker  Slater':'Walker|Slater','M U S E U M':'No 40',
                      'Oink':'Oink','C u t t e a   S a r k':'TEA|COFFEE'}.get(name,False)
                shopfront(g,z,head,name,paint,ink,kind,dx,True,False,sign,2,
                    'Sans' if name in ('Oink','THE WHISKY SHOP','S W I S H') else 'Roman')
            if j==7:
                # The bright scarlet door is the only red part of the otherwise grey gallery.
                g.b('Bow red',s,.11,z+1.348,1.04,.209,2.69,SHOP)
                g.ring('Bow red',s,z+1.717,.211,.941,1.714,.061,.051,SHOP)
                g.pane('Pane warm',s-.416,s+.416,z+.923,z+2.519,.217,GLASS)
                g.ring('Bow red',s,z+.497,.222,.868,.577,.044,.034,SHOP)
                g.b('Brass',s-.386,.268,z+1.131,.044,.062,.283,SHOP)
                g.txt('42',s,z+2.798,.197,.147,'Cream','Roman',.263)
            if j==8 and k==0:g.txt('40',s,head+1.76,.075,.784,'Clove brown','Roman',.818)
            if j==10 and k<2:stock(g,name,z)
            if j==10 and k==2:
                g.b('Bow ink',g.L-.366,.282,z+1.373,.416,.044,.796,SHOP)
                g.ring('Gold',g.L-.366,z+1.373,.308,.417,.798,.014,.009,SHOP)
                for i,line in enumerate(['THE CAFÉ','•','TEA','COFFEE','CAKES']):
                    g.txt(line,g.L-.366,z+1.61-.119*i,.319,.063,'Milk','Roman',.362)
            n=1 if j in (4,5,6) or (j==10 and k in (1,2)) else 3 if j==12 else 2
            if j<9:
                holes=[]
                for i in range(n):
                    u=(i+.5)*g.L/n
                    w=min(1.27,g.L/n*.511)
                    holes.append((u,head+.571,w,2.035))
                    holes.append((u,end-2.412,w*.901,1.84,dict(style=-1,g='Shut' if j==8 and k==1 else None)))
                    if j==8 and k==1:trough(g,u,head+.586,w+.089,i)
                pierce(g,holes,head-.057,t,base,2,'Sash black' if j<8 else 'Sash B',trim,1,0,.245)
                if j in [3,4,7,8]:
                    for i in range(round(g.L/.167)):
                        g.b(paint,.087+.167*i,.266,head-.129,.081,.082,.115,ORN)
            else:
                for i in range(n):
                    h=g.offset(g.L*i/n,g.L*(i+1)/n)
                    r=min(.623,h.L*.271)
                    sill=head+.437 if j==9 else head+.595 if j==10 else head+.397
                    spring=end-r-.531
                    archsash(h,head-.047,t,sill,spring,r,base,trim,'Sash',j==9,
                             (j==9 and k==0) or (j==10 and (k==0 or k==3)),j==12 and i==1,.247)
                g.b(base,s,.033,end-1.364,g.L,.096,.047,TRIM)
            if (j==8 and k==1) or (j==9 and k==0) or (j==10 and k==3):
                basket(g,.312,head-1.014,j%3)
            if j==8 and k==1:
                book_stand(g,1.027,bfoot(*g.p(1.027,.712)),.712,paint)
            if j==11 and k==0:
                a_board(g,g.L-.732,bfoot(*g.p(g.L-.732,.87)),.87,'TEA','COFFEE',paint)
            if k==0 and j in (4,7,9,11,12):pipework(g,.127,z-.218,t-.111,.322,.049,paint,.167)
            cornice_slope(g,terracez(*g.p(0)),terracez(*g.p(g.L)),base)
        return
    if j==13:
        cutround(f,c,.935,z-.563,end-1.229,t,'Whinstone',-.903)
        arch(f,c,end-1.229,.95,.148,.117,'Band',1.,13,False,-.127)
        for u in [.071,L-.071]:f.b('Band',u,0.,z+2.442,.131,.272,5.331,TRIM)
        for u in [.099,L-.099]:f.b('Dressed',u,.026,end-1.196,.332,.375,.184,TRIM)
        f.b('Blue enamel',.123,.175,z+1.812,.291,.041,.584,SHOP)
        for h,line in enumerate(['UPPER','BOW','↑']):f.txt(line,.123,z+1.932-.119*h,.204,.078,'White','Sans',.243)
        cornice_slope(f,t0,t1,'Coping')
        return
    if j in vaulted:
        masonry(f,j,t0,t1)
    else:
        # The vaulted shop range narrows to bricked and boarded arches as the two walks meet.
        n={20:2,21:5,22:1,23:1,24:4}[j]
        for i in range(n):
            g=f.offset(L*i/n,L*(i+1)/n)
            u=g.L*.5;p=g.p(u);b0=bfoot(*p);z1=terracez(*p)
            if j>=22 or z1-b0<1.92:
                g.pane('Stuart',0,g.L,b0-1.612,t,0.,WALL)
                continue
            r=min(.874,g.L*.358)
            m='Trades blue' if j==20 or i>2 else 'Bone white'
            h=z1-.317-r
            cutround(g,u,r,b0-1.52,h,t,m,-.312)
            archfill(g,u,h,r,-.224,'Iron dark')
            arch(g,u,h,r,.106,.041,m,1.,13,False,-.022,False)
            g.pane('Shutter',u-r,u+r,b0-.53,h,-.221,SHOP)
            for t1x in np.arange(-r+.034,r,.126):
                g.b('Bow ink',u+t1x,-.211,(b0+h)*.5-.134,.118,.074,h-b0+.276,SHOP)
            for sy in (.226,.591):
                g.b('Iron',u,-.146,b0+(h-b0)*sy,r*1.934,.065,.059,SHOP)
        cornice_slope(f,t0,t1,'Sill')

# The individual vaults contract as the street comes up to the height of the deck.
vaulted={
    14:('Quaker sage','Charcoal','Bone white',['WALKER','', 'SLATER',''],'cloth',{1}),
    15:('Quaker sage','Bow grey','Cream',['WALKER','', 'SLATER'],'cloth',{1}),
    16:('Parma','Black','Gilt',['','HOWIES',''],'cafe',{2}),
    17:('Parma','Black','Bone white',['HOWIES','','SCOTTISH CUISINE'],'cafe',{0}),
    18:('Bow ink','Prussian','Gilt',["JOHN KAY’S",'PRINTS','BOOKS'],'books',{1}),
    19:('Books blue','Books blue','Bone white',['ANTIQUARIAN','BOOKS','PRINTS','MAPS'],'books',{1}),
}
def masonry(f,j,t0,t1):
    m,frame,ink,signs,kind,entrances=vaulted[j]
    n=len(signs)
    for i,word in enumerate(signs):
        g=f.offset(f.L*i/n,f.L*(i+1)/n)
        u=g.L*.5;x,y=g.p(u)
        z=bfoot(x,y)+.039
        h0=terracez(x,y)
        top=max(terracez(*g.p(0)),terracez(*g.p(g.L)))-.079
        r=min(u*.794,1.199);s=h0-.617-r*.942
        height=s-z
        head=max(z+2.264,min(s-.396,z+2.944))
        cutround(g,u,r,z-1.651,s,top,m,-.429,.944*r)
        arch(g,u,s,r,.094,.046,m,.944,17,True,-.057,False)
        if j in [14,15,16,17]:
            arch(g,u,s,r+.083,.041,.087,m,.947,16,False,-.033,False)
        depth=-.239
        for k in [-1,1]:
            q=u+k*(r+.041)
            g.b(m,q,.017,z+height*.5-.491,.089,.094,height+.982,TRIM)
            g.b(m,q,.046,s-.036,.162,.17,.085,TRIM)
            g.b(m,q,.047,z+.142,.177,.153,.747,TRIM)
        lightfan(g,u,s,r,depth,frame if j!=19 else 'Cream','Pane pale' if i%2==0 else 'Pane warm',r*.946)
        if s>head+.365:
            sashes(g,u,head+.295,r*2,s-head-.295,depth,frame,3,detail=2)
        if j==19:head=s-.296
        g.b(frame,u,depth+.036,head+.109,r*2,.174,.39,SHOP)
        g.b(ink,u,depth+.119,head+.269,r*2,.019,.018,SHOP)
        if word:g.txt(word,u,head+.1,depth+.139,.214,ink,'Roman',r*1.833)
        g.b('Base',u,-.198,z-.837,2*r,.423,1.784,TRIM)
        if i in entrances:
            q=g.offset(u-r,u+r,depth+.006)
            q.b(frame,r,.015,(z+head)*.5,2*r+.014,.153,head-z+.159,SHOP)
            q.b('Sill',r,.073,z+.056,2*r,.729,.117,SHOP)
            ndoor=2 if r>.774 else 1
            for k in range(ndoor):
                w=r*2/ndoor
                a=(k+.5)*w
                q.ring(frame,a,(z+head)*.5,.09,w-.049,head-z-.139,.061,.091,SHOP)
                q.pane('Pane warm',a-w*.347,a+w*.347,z+.684,head-.254,.113,GLASS)
                q.ring(frame,a,z+.413,.131,w*.694,.346,.047,.055,SHOP)
                q.b('Brass',a+(.294 if k==0 else -.294)*w,.169,z+1.085,.037,.054,.453,IRON)
            q.b('Charcoal',r,.153,z+1.646,.28,.042,.152,SHOP)
            q.txt('OPEN',r,z+1.649,.178,.088,'Cream','Sans',.242)
        else:
            gg=g.offset(0,g.L,depth-.031)
            shop_room(gg,u-r,u+r,z,head-.059,kind,True,1.85,2,'N E S S' if kind=='cloth' else word)
            g.pane('Shop glass',u-r,u+r,z+.373,head,depth,GLASS)
            for k in (-1,1):g.b(frame,u+k*(r-.045),depth+.012,(z+head)*.5,.09,.104,head-z,SHOP)
            g.b(m,u,-.115,z+.184,2*r+.024,.374,.442,SHOP)
            g.b('Sill',u,-.083,z+.396,2*r+.037,.388,.068,SHOP)
            if j in (18,19):
                g.b(frame,u,depth+.018,(z+.359+head)/2,.049,.061,head-z-.345,SHOP)
            if j==18 and i==2:book_stand(g,u,bfoot(*g.p(u,.661)),.661,'Bow ink')
    if j==14:
        board(f,.467,3.143+bfoot(*f.p(.467)),'WALKER|SLATER','Forest','Gilt',.846,.622)
        wall_lamp(f,f.L-.248,bfoot(*f.p(f.L-.248))+3.716)
    if j==17:
        a_board(f,2.846,bfoot(*f.p(2.846,.739)),.739,'HOWIES','LUNCH','Parma')
        basket(f,f.L-.17,bfoot(*f.p(f.L-.17))+2.878)
    if j==18:board(f,f.L-.206,bfoot(*f.p(f.L-.206))+2.78,'JOHN|KAY’S','Bow ink','Gilt',.676,.752)
    if j==19:
        f.b('Bone white',f.L*.351,.057,t0-.47,f.L*.646,.143,.357,SHOP)
        f.txt('THE OLD TOWN BOOKSHOP',f.L*.351,t0-.496,.134,.296,'Bow ink','Roman',f.L*.579)
        book_stand(f,1.074,bfoot(*f.p(1.074,.847)),.847)
    if j in (15,18):pipework(f,.067,bfoot(*f.p(.067)),t0-.179)
    cornice_slope(f,t0,t1,'Sill')

def build():
    rng.seed(1837)
    for j,(a,b) in enumerate(pairs(fa)):
        group(B+f'/07  Under the walk/{j+1:02d}  '+('Vaults' if j<2 else
              (' · '.join(t[0] for t in specs[j]) if j in specs else 'The Upper Bow stair' if j==13 else
               'Arched windows' if j<20 else 'Former stores')))
        f=Frame(a,b)
        lower(j,f,a,b)
        # Bedding below the projecting stone. Its back is only 150mm inside the vault.
        a1,a2=terracez(*a),terracez(*b)
        beam('Coping',f.p(0,-.058,a1-.084),f.p(f.L,-.058,a2-.084),.184,.159,TRIM)
    world.status()
