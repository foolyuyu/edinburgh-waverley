"""What is seen on turning round, on the lane behind the Royal and on the railway side of Market St."""
from gateway import *
import wynds
from market import screen
def courtyard():
    group('02  The gateway/08  Downpipe court · Advocate’s Close')
    f=Frame((-30.119,-30.238),(-20.173,-30.206))
    # At the lower end of the dogleg a substantial planted eaves course closes the mansard.
    f.b('Damp',f.L*.5,.057,6.527,f.L,.139,.621,WALL)
    f.b('Close',f.L*.5,.019,8.444,f.L,.046,3.206,WALL)
    z=6.319
    for j in range(3):
        g=f.offset(j*f.L/3,(j+1)*f.L/3,.094)
        x=g.L*.5
        if j==0:
            g.b('Damp',x,.01,8.216,g.L,.151,4.074,WALL)
        elif j==1:
            door(g,x,z,1.539,2.579,'Iron green','Band',True,'',.093)
            archfill(g,x,8.896,.793,.166,'Pane smoked',.843)
            arch(g,x,8.896,.816,.217,.216,'Sill',.832,15)
            for a in np.linspace(0,pi,9):
                g.line('Sash B',x,8.896,x+cos(a)*.802,8.896+.664*sin(a),.185,.021,.022,TIMBER)
        else:
            window(g,x,z+.515,1.341,2.138,'Sash B','Dressed',2,0,2,False,'Pane grey')
            for i in range(8):
                g.cyl('Iron',x-.673+i*.192,.187,z+.477,z+2.69,.018,7,IRON)
            for u in [.633,2.622]:g.b('Cast',x,.196,z+u,1.421,.065,.047,IRON)
        for k in range(3):
            window(g,x,10.756+k*3.555,1.183,2.008 if k<2 else 1.772,'Sash B','Band',2,1,2,False)
    for h in (9.999,17.261,20.714,21.758):ledge(f,h,'Band',.281,.283)
    for u in (2.616,6.987,9.638):pipework(f,u,6.128,21.834,.194,.074,'Pipe')
    wynds.lamp(f,6.61,9.067,.633,.572)
    wynds.nameplate(f,2.734,9.571,'ADVOCATE’S CLOSE',1.787)
    t=Frame((-30.04,-42.609),(-30.09,-30.246))
    for u in (1.75,5.343,9.151):
        for h in (10.672,14.193,17.779):window(t,u,h,1.178,2.043,'Sash B','Dressed',2,1,2,False)
    for u in (.912,7.214,10.639):pipework(t,u,6.236,21.665,.171,.064)
    ledge(t,10.051,'Band',.269,.268)
    # The upper volume is closed by a slate hip within the historic roof outline.
    g=Frame((-20.267,-30.206),(-1.123,-29.799))
    t=g.offset(0,g.L,-.02)
    for u in [.089,6.614,10.944,17.327]:pipework(t,u,6.629,18.889,.176,.053)
    for u in [3.013,12.91,15.77]:
        dormer(g,u,19.013,1.415,1.821,-.521,'Zinc','flat','Sash',1,1.643)
    ledge(g,18.914,'Band',.281,.247)
    gutter(g,19.061)
    # Low vernacular return behind the sign in the wynd.
    g=Frame((-31.307,-42.057),(-28.673,-41.917))
    g.b('Close',g.L*.5,0,8.631,g.L,.574,5.068,WALL)
    for j in range(3):g.b('Kerb',g.L*.5,.574+j*.286,9.188-j*.156,g.L,.337,.168,TRIM)
def market():
    group('07  Market Street/12  Gallery glazing and travel posters')
    f=Frame((79.91,4.12),(140.485,3.451))
    # Black steel glazing over the old loading bays, small stencilled lettering and a zinc canopy.
    for lo,hi in [(0.,26.52),(36.67,f.L)]:
        g=f.offset(lo,hi,.103)
        for j in range(4):
            x=g.L*(j+.5)/4
            t=g.offset(x-1.835,x+1.835,.126)
            screen(t,-2.068,4.747,4,3,'Gunmetal',('Pane grey','Pane pale','Pane grey','Pane'),0.)
            for k in range(4):
                t.b('Iron',.443+k*.917,.089,2.558,.024,.079,.137,IRON)
            if (lo==0 and j==2)or (lo and j==1):
                t.b('Milk',1.836,.096,.137,2.448,.073,2.493,SHOP)
                t.b('Claret',1.836,.146,.57,2.146,.058,1.167,SHOP)
                t.txt('GALLERY',1.838,.698,.179,.343,'Milk','Sans',1.918)
                t.txt('E D I N B U R G H',1.838,.212,.179,.161,'Milk','Sans',1.982)
                t.txt('F R U I T M A R K E T',1.838,-.508,.151,.132,'Coal','Sans',2.092)
            ledge(g,-2.134,'Dressed',.326,.14,x-1.98,x+1.98)
        for a in np.linspace(.18,g.L-.18,5):
            g.b('Dressed',a,.071,.278,.293,.257,5.656,TRIM)
            g.b('Pallor',a,.063,2.957,.423,.321,.138,TRIM)
    f.b('Zinc',f.L*.5,.347,3.135,f.L,.978,.09,IRON)
    for u in np.linspace(.532,f.L-.53,20):
        f.b('Iron',u,.383,3.041,.051,.79,.124,IRON)
        tube('Iron',f.p(u,.084,3.816),f.p(u,.726,3.134),.026,7,key=IRON)
    f=Frame((44.76,5.421),(79.91,4.12))
    for j in range(10):
        x=(j+.5)*f.L/10
        arch(f,x,2.96,1.169,.183,.216,'Band',.924,15,False,.02)
        archfill(f,x,2.96,1.155,.167,'Pane grey',.926)
        for a in np.linspace(.0,pi,9):
            f.line('Sash B',x,2.956,x+cos(a)*1.162,2.96+sin(a)*1.058,.189,.037,.034,TIMBER)
        for s in [-1.,1.]:
            f.b('Band',x+s*1.21,.068,.684,.256,.281,4.718,TRIM)
        if j%4!=3:continue
        f.b('Iron',x,.291,1.676,2.219,.111,2.583,SHOP)
        f.b('Blue enamel',x,.364,1.673,2.074,.071,2.409,SHOP)
        f.txt('HIGHLANDS',x,2.433,.409,.296,'Milk','Sans',1.803)
        for m,d,y in [('Sash B',.406,1.884),('Iron green',.421,1.791),('Forest',.454,1.414)]:
            v=[(x-.96,.874)]+[(x+.957*k*.1,y+rng.uniform(-.195,.129))for k in range(-10,11,2)]+[(x+.96,.874)]
            f.panel(m,v,d-.011,d,SHOP)
        f.txt('SCOTTISH  DAY  TOURS',x,.654,.433,.127,'Milk','Sans',1.899)
    for x in [3.151,9.218,13.36,24.611,31.189]:
        f.b('Cast',x,.299,4.244,.193,.877,.111,IRON)
        f.b('Gas',x,.663,4.147,.294,.121,.079,IRON)
def build():
    saved=rng.getstate()
    rng.seed(1892);courtyard();market()
    rng.setstate(saved)
