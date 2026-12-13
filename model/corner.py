"""Cockburn Street at the head of the curve, 52 and its return to the close.

The corner is a shop window across the entire nose. The upper room has its own
floor and a projecting square lintel above the curved line of the lower ashlar.
"""
from shop import *
def cafe():
    left=(156.736,-98.47);right=(153.639,-99.348)
    ctr=(155.312,-99.282)
    eye=16.674
    head=20.956
    top=24.772
    # Seven narrow chords carry the window beads in plan, the upper sashes span alternate pairs.
    def at(t):
        a=lerp(turn(ctr,left),turn(ctr,right)+tau,t)
        r=lerp(dist(ctr,left),dist(ctr,right),t)
        return ctr[0]+r*cos(a),ctr[1]+r*sin(a)
    def span(a,b):return Frame(at(a),at(b))
    edge=[at(j/18) for j in range(19)]
    body=[(153.384,-102.115),(157.38,-102.115)]
    low=eye+.291;lght=head-.593;h=lght-low
    slab('Soot',edge+body,13.1,eye+.061,WALL)
    slab('Floor',edge+body,eye+.061,eye+.103,INT)
    slab('Interior',edge+body,head-.17,head+.016,INT)
    slab('Floor',edge+body,top-.11,top+.016,INT)
    bck=Frame((157.321,-101.17),(153.475,-101.17))
    # Dark back cases, a small window seat and tables at both levels.
    for k,(z0,z1) in enumerate([(eye,head),(head,top)]):
        bck.b('Shop wall' if k else 'Interior',1.922,-.143,(z0+z1)*.5,3.852,.18,z1-z0,INT)
        for i in range(9):
            bck.b('Wood B',.11+.45*i,.009,(z1+z0)*.5,.065,.162,z1-z0,INT)
        for i,t in enumerate([.655,1.295,1.882,2.468]):
            bck.b('Wood B',1.9,.069,z0+t,3.587,.302,.052,INT)
        for j in range(3):
            copygroup('Library/Windows/Single origins',bck.p(j+.911,.103,z0+1.321),bck.a)
        bck.b('Wood',1.916,1.324,z0+.427,2.377,.64,.754,INT)
        bck.b('Wood B',1.916,1.32,z0+.842,2.44,.721,.071,INT)
        for i in range(3):
            t=bck.p(1.071+i*.751,1.866)
            spindle('Dark leather',*t,[(z0+.099,.14),(z0+.12,.147),(z0+.143,.035),(z0+.586,.018),(z0+.607,.152),(z0+.651,.155)],12,key=INT)
            spindle('Milk',*bck.p(1.071+i*.751,1.48),[(z0+.879,.035),(z0+.955,.043)],10,key=INT)
        light('Amber • reading room' if k else 'Rain • counter',(155.236,-99.619,z1-.862),(1.,.487,.156),138 if k else 99,.54)
        for i in range(3):
            x=155.165+(i-1)*.341;y=-99.084+cos(i*2)*.16
            pend=z1-(1.553 if k else 1.337)-.19*(i%2)
            spindle('Iron dark',x,y,[(pend,.007),(z1,.007)],6,key=INT)
            spindle('Brass',x,y,[(pend-.118,.046),(pend,.038)],8,key=INT)
            ball('Filament' if k else 'Lampshade',(x,y,pend-.196),(.106,.106,.153),12,INT)
    for j,(p,q) in enumerate(pairs(edge)):
        f=Frame(p,q)
        # Deeply chamfered base and a continuous limestone shop fascia.
        f.b('Base',f.L*.5,.027,eye+.143,f.L+.011,.18,.292,TRIM)
        f.b('Pale',f.L*.5,.011,head-.307,f.L+.023,.222,.568,TRIM)
        f.b('Iron',f.L*.5,.11,head-.536,f.L+.04,.062,.044,TRIM)
        ledge(f,head+.046,'Band',.221,.161,-.021,f.L+.021)
        f.pane('Sash dark',-.017,f.L+.017,lght-.238,lght+.097,.036,SHOP)
        for z1,z2 in [(head+.084,head+.628),(top-.771,top)]:
            f.pane('Whinstone',-.008,f.L+.008,z1,z2,.011,WALL)
        f.b('Band',f.L*.5,.034,head+.574,f.L+.026,.151,.126,TRIM)
    for i,(a,b) in enumerate(pairs([0,.149,.332,.522,.731,.888,1.])):
        f=span(a,b);w=f.L;c=w*.5
        dark=i in [0,4,5]
        if dark:
            f.b('Ashlar',c,-.021,(low+lght)*.5,w+.048,.191,h+.021,TRIM)
            f.b('Piano',c,.103,(low+lght)*.5,w-.105,.074,h-.077,SHOP)
            f.ring('Slate paint',c,(low+lght)*.5,.146,w-.169,h-.153,.011,.013,SHOP)
            if i==4:
                # Read from the pavement upward on the black vertical enamel panel.
                f.txt('T H E   M I L K M A N',c,(low+lght)*.5,.151,.18,'Opal','Sans',2.669,.0011,'Vertical')
            if i==0:
                for n,line in enumerate(['52','•','DRIP','BREW','BAKE']):
                    f.txt(line,c,low+2.459-.247*n,.151,.202 if n==0 else .076,'Opal','Sans',w-.221)
            continue
        f.b('Piano',c,-.016,lght-.1,w+.027,.231,.26,SHOP)
        f.ring('Milk',c,lght-.108,.102,w-.107,.171,.018,.022,SHOP)
        f.pane('Shop glass',-.011,w+.011,low,lght-.19,-.034,GLASS)
        for x in [0,w]:
            f.b('Milk',x,-.009,(low+lght)*.5,.071,.149,h,SHOP)
            f.b('Charcoal',x,.064,(low+lght)*.5,.041,.047,h,SHOP)
        for z0,width in [(low,.12),(low+h*.632,.077),(lght-.914,.042),(lght-.255,.092)]:
            f.b('Milk',c,.038,z0,w,.084,width,SHOP)
        for x in [w*.333,w*.666]:f.b('Milk',x,.032,(low+h*.63+lght-.21)*.5,.028,.055,h*.37-.21,SHOP)
        ledge(f,low-.046,'Pallor',.102,.131)
    # Illuminated sashes set into masonry, over the glazed shop drum.
    for j,(a,b) in enumerate(pairs([0.,.26,.516,.774,1.])):
        f=span(a,b);w=f.L;x=w*.5
        l=head+.591;r=top-.711
        for u in [0,w]:f.b('Whinstone',u,-.061,(l+r)*.5,.339,.391,r-l+.134,WALL)
        f.pane('Shop glass',.123,w-.123,l,r,-.124,GLASS)
        f.ring('Milk',x,(l+r)*.5,-.104,w-.286,r-l,.046,.085,TIMBER)
        f.b('Milk',x,-.079,lerp(l,r,.54),w-.296,.082,.063,TIMBER)
        f.b('Cream',x,-.092,(l+r)*.5,.026,.039,r-l,TIMBER)
        f.b('Sill',x,.023,l-.021,w-.167,.315,.129,TRIM)
        f.b('Stuart',x,.01,r+.153,w+.035,.262,.29,TRIM)
        for u in (0,w):f.b('Band',u,.093,r+.132,.331,.129,.204,TRIM)
    for j,ch in enumerate('THE MILKMAN'):
        if ch==' ':continue
        u=.484+(j-5)*.0325
        title=span(u-.015,u+.015)
        title.txt(ch,title.L*.5,head-.256,.124,.236,'Black','Sans',.137,.009)
    # Above the corbelled transition the attic is square, with a single sash facing the bend.
    a,b=(157.14,-97.829),(153.532,-97.512)
    pts=[a,b]+body
    slab('Band',pts,top-.18,top+.057,TRIM)
    for j,(p,q) in enumerate([(left,a),(a,b),(b,right)]):
        f=Frame(p,q)
        for k in range(3):ledge(f,top-.179+.096*k,'Band',.099+.064*k,.104,-.052,f.L+.052)
        if j==1:
            facade(f,top+.041,29.317,'Silver',[(top+.918,1.184,2.173)],1,2,'Sash','Band',0,2)
            for x in [.31,1.002,2.61,3.31]:
                f.b('Band',x,-.068,top-.266,.225,.459,.267,TRIM)
            gutter(f,29.278)
        else:f.pane('Silver',0,f.L,top+.029,29.312,0,WALL)
        ledge(f,29.197,'Band',.224,.176)
    slab('Roof',pts,29.302,29.364,ROOF)
    f=Frame(a,b);gable(f,f.L*.5,29.29,f.L,2.236,'Silver',.238,'peak',.048,'Coping',False,False)
    pitch(f,29.326,3.224,2.079,'Roof','Stuart')
    # The built return down the close is visible beyond the curved window.
    f=Frame(right,(152.604,-112.127))
    door(f,3.842,17.17,1.236,2.477,'Pine','Band',False,'52',.093)
    wall_lamp(f,2.726,19.913,.517,.431)
    pipework(f,.427,16.39,24.676,.128,.047)
    plaque(f,1.239,20.827,'COCKBURN STREET',1.437,.1)
