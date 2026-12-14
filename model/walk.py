"""Continuous walks. Each is a continuous exposure with a real eye path.

Plan position, vertical control and the operator's gaze are separate splines.
Headings are in degrees anticlockwise from local east, deliberately unwrapped.
No camera tracking constraints, drivers, scripts or external paths at playback.
"""
from siteplan import *
from scipy.ndimage import gaussian_filter1d

FPS=24
STEP=6
EYE=1.648
# Ends of straight flights, first and final levels, number of risers, landing frequency.
flights=[
 ((10.993,-45.73),(9.973,-81.839),4.606,19.386,98,24),
 ((9.81,-91.76),(9.524,-100.01),20.92,23.705,22,999),
 ((11.41,-110.887),(17.239,-111.08),24.72,26.538,12,999),
 ((.224,-31.689),(-7.89,-31.994),3.079,6.21,21,999),
 ((-27.429,-32.422),(-27.352,-47.696),6.328,9.877,23,999),
 ((-27.35,-61.584),(-25.3,-112.871),11.73,25.383,76,18),
 ((155.327,-10.155),(155.618,-30.93),-2.061,4.539,39,17),
 ((155.53,-45.66),(154.34,-73.731),7.76,14.598,38,19)]
class Walk:
    def __init__(self,name,start,secs):
        self.name=name
        self.start=start
        self.frames=round(FPS*secs)
        self.rows=[]
        self.markers={}
        self.adjust={}
    def point(self,x,y,z=None,az=None,el=None,lens=None,shift=None,speed=1.,mark=None):
        if z is None:z=zroad(x,y)
        if mark:self.markers[len(self.rows)]=mark
        self.rows.append((x,y,z,az,el,lens,shift,speed))
    def solve(self):
        a=np.asarray(self.rows,float)
        d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(a[:,:2],axis=0),axis=1))]
        assert np.all(np.diff(d)>.05)
        # Use finely sampled arc length, keeping inertia out of the actual vertex positions.
        u=np.linspace(0,d[-1],int(d[-1]*18)+1)
        path=CubicSpline(d,a[:,:2],bc_type='natural')(u)
        elev=PchipInterpolator(d,a[:,2])(u)
        # Track a person on the actual treads, including the longer landings.
        # Smooth the carried eye vertically over about two strides.
        if 101<self.start<20701:
            for origin,end,low,high,n,landing in flights:
                vec=np.subtract(end,origin)
                length=np.linalg.norm(vec)
                direction=vec/length
                delta=path-origin
                forward=delta@direction
                side=delta@np.array([direction[1],-direction[0]])
                use=(forward>=-.02)&(forward<length+.005)&(abs(side)<2.24)
                if not np.any(use):continue
                dx=(length-(n-1)//landing*.57)/n
                edge=[j*dx+j//landing*.57 for j in range(1,n+1)]
                tread=np.clip(np.searchsorted(edge,forward[use])+1,1,n)
                elev[use]=low+(high-low)*tread/n
        if self.start>=20701:
            # On short flights a cubic running through the landings stays level
            # during the first two treads. Interpolate *between* nosings, then
            # integrate the vertical movement over a single step.
            elev=np.interp(u,d,a[:,2])
            sigma=5.85
        else:
            sigma=8.4 if self.start==101 else 10.8
        z=gaussian_filter1d(elev,sigma,mode='nearest')
        path=np.c_[path,z]
        arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
        velocity=PchipInterpolator(d,a[:,7])(u)
        sec=np.r_[0,np.cumsum(np.diff(arc)/velocity[1:])]
        tm=np.linspace(0.,self.frames/FPS,self.frames//STEP+1)
        T=tm[-1]
        # Cubic ease over the first and last two seconds, constant speed on the long runs.
        r=2.28
        clock=tm-r/2
        def ease(q):return q**3/r**2-.5*q**4/r**3
        clock[tm<r]=ease(tm[tm<r])
        clock[tm>T-r]=T-r-ease(T-tm[tm>T-r])
        clock*=sec[-1]/(T-r)
        idx=np.interp(clock,sec,u)
        xyz=CubicSpline(u,path)(idx)
        def spline(j,window):
            use=np.isfinite(a[:,j])
            val=PchipInterpolator(d[use],a[use,j])(u)
            val=gaussian_filter1d(val,window*18.,mode='nearest')
            return np.interp(idx,u,val)
        az=spline(3,1.52)
        tilt=spline(4,1.19)
        focal=spline(5,1.81)
        rise=spline(6,1.91)
        # The first station is held at the exact still-camera settings.
        eye=np.full_like(tm,EYE)
        if self.start==101:
            dt=np.clip(tm/4.,0,1)
            f=dt*dt*(3-2*dt)
            eye=1.554+f*(EYE-1.554)
            for j,v in enumerate((az,tilt,focal,rise)):
                v[:]=a[0,3+j]*(1-f)+v*f
            xyz[0,:]=a[0,:3]
        xyz[:,2]+=eye
        frames=tm*FPS+self.start
        keys=np.c_[frames,xyz,np.radians(tilt+90.),np.radians(az-90.),focal,rise]
        markers=[[int(round(np.interp(d[j],idx,frames))),n]for j,n in self.markers.items()]
        dist=float(arc[-1])
        # A dense schedule is retained only for inspecting the built floor and head clearance.
        print(self.name,'frames',self.start,self.start+self.frames,'length %.2f m'%dist,'%.2f m/s'%(dist/T),'rise %.2f m'%(z[-1]-z[0]),flush=True)
        return dict(name=self.name,start=self.start,end=self.start+self.frames,metres=round(dist,3),chapters=markers,
                    keys=keys.round(7).tolist())
def main_walk():
    w=Walk('A    Waverley to St Giles',101,420)
    p=w.point
    x=3.3087;y=162.6512
    a=atan2(-15.-y,3.6957-x)*180/pi
    h=atan2(10.756-zroad(x,y)-1.554,hypot(-15.-y,3.6957-x))*180/pi
    p(x,y,None,a,h,52.852,.0006,1.)
    p(3.297,156.,None,-89.8,2.39,49.,.006)
    p(3.067,145.,None,-86.5,1.55,36.5,.031)
    p(2.713,135.3,None,-88.,2.3,32.,.042,mark='A1  Public telephone')
    p(1.811,123.,None,-89.,2.31,31.5,.044)
    p(.973,117.2,None,-91.,2.4,30.7,.043)
    p(.21,106.,None,-89.,2.412,30.,.047)
    p(.014,95.,None,-83.,3.163,29.2,.052,mark='A2  The Booking Office')
    p(-.322,85.4,None,-73.,2.713,28.9,.061)
    p(-.043,76.,None,-77.,2.86,28.4,.063)
    p(.428,68.,None,-86.,3.4,30.1,.061)
    p(.895,59.,None,-91.,4.3,31.5,.055)
    p(1.464,49.2,None,-91.9,5.6,31.3,.053,mark='A3  The station exit')
    p(1.945,38.,None,-95.,7.1,29.7,.06)
    p(1.915,26.,None,-101.,8.4,27.9,.073)
    p(1.213,15.1,None,-95.,8.1,26.,.083)
    p(.68,8.71,None,-89.,8.,24.1,.09)
    p(.83,.32,None,-82.,9.17,23.4,.116,.91,'A4  Market Street')
    # Follow the street through both curves. A change in viewing direction reveals the stairs.
    def c(s,d,az,el,lens,shift=.075,v=1.,mark=None):
        x,y=cock.pos(s,d)
        p(x,y,zroad(x,y)+.014,az,el,lens,shift,v,mark)
    c(6.,-.824,-81.,11.,23.72,.118,.83)
    c(12.,-.461,-76.,10.6,24.68,.108,.86)
    c(20.,.231,-65.,9.21,25.73,.094,.93,'A5  Cockburn Street')
    c(27.,.413,-49.,9.4,25.6,.092,.83)
    c(31.,.091,-45.,8.1,24.75,.08,.8)
    c(35.,-.638,-63.,9.72,24.,.075,.72,'A6  Below Warriston’s Close')
    c(39.35,-.845,-89.,15.17,23.3,.068,.61)
    c(41.4,-.697,-85.,16.94,23.3,.068,.66)
    c(46.9,-.113,-40.,10.16,24.6,.079,.81)
    c(54.,.157,-21.,7.34,27.2,.08,.92)
    c(66.,.296,-15.,6.8,29.94,.077,.96,'A7  The long ascent')
    c(78.,.26,-9.4,8.19,31.18)
    c(88.,.0,-6.3,7.7,30.32)
    c(98.,-.49,-8.1,6.27,28.6)
    c(108.,-.673,-14.,7.47,27.9)
    c(117.,-.43,-18.,10.4,27.7)
    c(128.,.081,-20.8,9.2,28.8,.076,1.,'A8  Halfway to the Mile')
    c(140.,.36,-18.31,7.6,30.1)
    c(152.,.672,-19.7,8.12,30.4)
    c(162.,.714,-25.05,7.1,28.7)
    c(174.,.458,-31.8,7.55,26.8,.091,.98,'A9  Upper Cockburn')
    c(183.,-.053,-37.1,10.74,25.3,.094,.9)
    c(190.,-.563,-46.93,11.37,24.7,.096,.85,'A10  Fleshmarket Close')
    c(196.,-.734,-55.9,10.191,24.6,.093,.89)
    c(205.,-.681,-70.13,8.46,25.3,.091,.94)
    c(214.,-.237,-80.71,7.31,26.7)
    c(224.,.098,-89.9,7.129,27.3)
    c(233.,-.049,-96.816,7.4,27.)
    c(239.,-.031,-108.,8.41,26.,.073,.842)
    c(243.6,.492,-126.,9.613,25.6,.075,.76,'A11  Turn onto High Street')
    p(164.326,-137.124,None,-151.1,8.551,26.,.078,.764)
    def m(x,off,az,el,lens,shift=.074,mark=None):
        p(x,yhigh(x)+off,None,az,el,lens,shift,1.,mark)
    m(160.,.137,-174.,6.293,29.)
    m(148.,-.518,-181.1,4.989,33.8)
    m(137.,-1.169,-180.43,4.791,33.86)
    m(124.,-1.691,-177.41,4.11,31.5,.062,'A12  The telephone boxes')
    m(113.,-1.84,-175.,4.12,29.4,.061)
    m(103.,-1.14,-178.1,4.832,28.64)
    m(91.,-.421,-180.23,5.47,30.8)
    m(72.,.219,-179.262,6.457,31.36,.083,'A13  Royal Mile')
    m(57.,.645,-176.2,8.134,29.65,.093)
    m(44.,.91,-170.5,9.122,27.9,.113)
    m(32.,1.079,-163.1,10.611,25.183,.123,'A14  St Giles • east window')
    m(21.,1.271,-158.3,11.227,23.99,.122)
    m(10.,1.17,-165.,12.716,23.8,.127)
    m(-1.,.792,-174.22,13.471,23.8,.117)
    m(-12.,.06,-181.7,10.467,24.33,.104)
    m(-26.,-.218,-182.83,8.916,25.17,.094,'A15  Across the closes')
    m(-39.,.347,-179.71,8.602,25.24)
    # Round the western end before turning back towards the church.
    m(-51.,.185,-161.,8.671,24.67)
    m(-60.,-.621,-125.,9.808,23.7)
    m(-66.,-1.1,-90.,10.2,23.3,.091,'A16  The west door')
    m(-72.,-1.82,-49.6,10.43,23.6,.113)
    m(-78.,-2.311,-27.4,10.61,24.6,.117)
    m(-83.,-2.812,-18.9,11.72,25.37,.119)
    return w
def closes():
    w=Walk('B    The two closes',10201,211)
    p=w.point
    p(10.998,-34.18,None,-86.3,13.91,25.,.074)
    p(11.452,-39.383,None,-90.,18.66,24.9,.061)
    p(11.96,-43.43,4.56,-92.,20.63,24.44,.058,.91)
    p(12.06,-45.88,4.75,-92.5,21.1,24.32,.041,.88,'B1  Warriston’s Close')
    p(11.933,-56.071,8.87,-91.51,19.72,24.4,.04,.81)
    p(11.76,-66.2,13.041,-93.,18.92,24.83,.04,.81)
    p(11.59,-74.877,16.557,-94.6,18.47,24.83,.044,.82)
    p(11.11,-81.919,19.416,-93.6,14.14,25.04,.043)
    p(10.73,-89.361,20.58,-90.31,13.85,25.71,.04)
    p(10.741,-92.14,21.078,-89.,15.3,25.55,.042,.8)
    p(10.57,-99.994,23.72,-92.,11.09,24.84,.042,.79,'B2  The upper court')
    p(9.976,-104.71,24.16,-84.,6.04,24.2,.038,.82)
    p(9.943,-108.091,24.454,-58.,7.14,23.21,.039,.66)
    p(10.56,-110.131,24.668,-24.,9.38,22.84,.039,.582)
    p(11.89,-110.792,24.913,-6.,11.97,22.83,.035,.554)
    p(15.134,-110.921,25.821,-12.,10.41,22.87,.033,.659)
    p(17.295,-111.547,26.432,-58.,5.9,22.4,.034,.548)
    p(17.964,-113.227,26.564,-86.,2.01,22.3,.035,.66,'B3  The pend')
    p(18.164,-119.482,26.636,-89.73,.99,23.,.046)
    p(18.293,-124.01,26.738,-98.,3.43,23.48,.054,.87)
    p(17.119,-129.5,26.747,-132.,9.31,23.46,.099,.82)
    p(12.572,-132.183,26.721,-159.,11.68,23.89,.117,1.,'B4  The crown')
    p(3.173,-132.171,26.97,-165.,12.14,24.6,.112,1.211)
    p(-7.371,-131.601,27.23,-175.,10.19,24.97,.107,1.236)
    p(-17.214,-131.301,27.45,-203.,10.15,24.24,.086,1.163)
    p(-22.367,-129.74,27.522,-249.,5.84,23.4,.072,.831)
    p(-24.366,-127.175,27.623,-267.,-.8,22.72,.052,.75,'B5  Advocate’s Close')
    p(-24.794,-123.35,27.266,-268.,-6.17,23.22,.041)
    p(-25.072,-116.45,25.927,-268.12,-9.48,24.31,.032)
    p(-25.239,-111.244,25.042,-267.66,-10.41,24.8,.033)
    p(-25.587,-102.448,22.625,-268.,-11.67,25.22,.034,.902)
    p(-25.91,-91.951,19.912,-267.19,-10.61,25.44,.031,.891)
    p(-26.318,-81.568,17.205,-268.1,-10.14,25.4,.032,.891,'B6  Down to the station')
    p(-26.866,-72.413,14.616,-267.8,-12.56,25.4,.031,.89)
    p(-27.251,-61.836,11.88,-268.1,-10.74,25.6,.033)
    p(-27.357,-55.498,11.03,-270.,-7.17,24.6,.031)
    p(-27.433,-47.45,9.937,-270.2,-9.16,24.42,.033,.88)
    p(-27.443,-39.297,8.062,-276.,-11.42,23.48,.032,.84)
    p(-27.331,-34.41,6.78,-303.,-8.264,22.46,.031,.61)
    p(-26.393,-32.78,6.43,-344.61,-1.45,22.72,.042,.63)
    p(-23.121,-32.399,6.381,-358.,2.21,23.34,.068,.95,'B7  The dogleg')
    p(-14.027,-32.077,6.35,-359.6,.61,24.17,.059,1.124)
    p(-8.151,-31.941,6.278,-357.8,-6.789,24.21,.05,.92)
    p(-2.634,-31.745,4.221,-357.,-10.84,24.211,.046,.852)
    p(.44,-31.711,3.146,-355.,-2.38,23.92,.052,.85)
    p(4.694,-31.877,3.032,-336.,5.243,24.1,.078)
    p(7.262,-30.219,None,-302.,7.123,24.52,.079)
    p(6.663,-26.774,None,-264.,5.847,25.05,.078)
    p(2.913,-19.531,None,-258.,4.881,27.4,.074,1.13,'B8  Waverley Bridge')
    p(.931,-11.069,None,-268.9,3.63,33.17,.066)
    return w
def fleshmarket():
    w=Walk('C    The station stair',15401,93)
    p=w.point
    p(132.121,-3.65,None,1.432,4.58,29.84,.078)
    p(141.873,-3.021,None,9.7,4.116,27.6,.079)
    p(148.666,-3.166,None,-12.122,4.389,24.8,.072,.84)
    p(153.213,-4.442,None,-58.341,8.832,23.33,.073,.674)
    p(155.137,-7.9,-2.05,-86.89,13.164,23.2,.062,.641,'C1  Fleshmarket Close')
    p(155.294,-10.226,-2.026,-89.,15.09,23.33,.052,.703)
    p(155.487,-20.167,1.31,-90.,14.12,24.17,.046,.79)
    p(155.647,-30.922,4.547,-91.,11.172,24.62,.046,.89)
    p(155.54,-39.661,6.513,-91.3,10.55,24.21,.052,1.,'C2  The landings')
    p(155.521,-45.71,7.92,-92.74,11.81,24.198,.05,.91)
    p(155.017,-59.63,11.231,-93.3,11.531,24.33,.052,.821)
    p(154.415,-72.601,14.49,-94.88,10.03,24.77,.059,.858)
    p(153.864,-77.22,15.012,-98.92,9.462,24.263,.061)
    p(153.772,-81.225,15.393,-115.1,9.729,23.932,.083,.89,'C3  Upper Cockburn')
    p(151.99,-83.074,15.336,-161.,8.626,24.782,.08,.836)
    p(147.03,-80.422,None,-189.3,6.161,25.827,.079)
    p(141.27,-77.13,None,-202.05,5.186,27.329,.077)
    return w
def write():
    from westwalk import westbow,upperbow,courtwalk,bankstair,castlewalk
    routes=[r().solve()for r in (main_walk,closes,fleshmarket,westbow,upperbow,courtwalk,bankstair,castlewalk)]
    # Match exact end points and gaze across the handovers. Unroll heading in
    # the new walk's coordinates, holding the previous lens through the ease.
    for before,after in ((0,3),(3,4),(4,5),(4,7)):
        ref=np.array(routes[before]['keys'][-1][1:])
        seq=np.asarray(routes[after]['keys'])
        ref[4]+=round((seq[0,5]-ref[4])/tau)*tau
        t=np.clip((seq[:,0]-seq[0,0])/71.,0.,1.)
        q=(t*t*(3.-2.*t))[:,None]
        seq[:,1:]=ref+(seq[:,1:]-ref)*q
        routes[after]['keys']=seq.round(7).tolist()
    (BUILD/'walks.json').write_text(json.dumps(routes,ensure_ascii=False,indent=None))
    world.prop['Walks']='  |  '.join(f"{w['start']}–{w['end']}   {w['name']}" for w in routes)
    return routes
if __name__=='__main__':write()
