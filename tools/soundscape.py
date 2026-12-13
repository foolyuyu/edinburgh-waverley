"""Make a stereo film mix and five seamless, independently positioned sound beds.

No network or external FFmpeg executable is necessary. Sources are CC0. Levels in the
cue list are dBFS RMS before fades, environmental attenuation and final headroom.
"""
from pathlib import Path
from hashlib import sha256
import json,sys,subprocess,math,argparse,wave
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from imageio_ffmpeg import get_ffmpeg_exe
ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'assets/audio'
RATE=48000
def frames(t):return round(RATE*t)
def db(loudness):return 10**(loudness/20)
def rms(x):return np.sqrt(np.mean(x*x,dtype='float64')+1.e-10)
def verify_audio():
    refs=json.loads((LIB/'recordings.json').read_text())
    for key,details in refs.items():
        audio=LIB/(key+'.mp3')
        assert details['license']=='cc0'
        assert sha256(audio.read_bytes()).hexdigest()==details['sha256'],key
    print(len(refs),'CC0 recordings verified',flush=True)
def clip(file,offset,duration,rate=1.):
    width=round(RATE/rate)
    cmd=[get_ffmpeg_exe(),'-nostdin','-v','error','-ss',str(offset),'-i',str(LIB/(file+'.mp3')),
         '-t',str(duration*rate+.02),'-ar',str(width),'-ac','2','-f','f32le','pipe:1']
    a=np.frombuffer(subprocess.check_output(cmd),'<f4').reshape(-1,2)
    assert len(a)>frames(duration)-512,(file,offset,duration,rate,len(a)/RATE)
    return a[:frames(duration)].copy()
def filter_sound(x,low,high):
    sos=butter(2,(low,high),fs=RATE,btype='bandpass',output='sos').astype('f4')
    return sosfilt(sos,x,axis=0).astype('f4')
def arcade(x,wet,seed):
    # Small stone return on the opposite side of the stereo field, then irregular tail.
    rng=np.random.default_rng(seed)
    t=np.arange(frames(.61),dtype='f4')/RATE
    out=x.copy()
    for side in (0,1):
        ir=rng.standard_normal(len(t)).astype('f4')*np.exp(-t*12.6)
        ir[:frames(.024)]=0
        ir*=.29/np.linalg.norm(ir)
        for sec,amp in ((.012,.45),(.029,.31),(.056,.16),(.103,.11),(.180,.067)):
            ir[frames(sec+rng.uniform(-.003,.006))]+=amp
        out[:,side]+=wet*fftconvolve(x[:,1-side],ir)[:len(x)]
    return out
def bell(sec,hz):
    # Deliberately inharmonic. Split the hum, nominal and tierce into beating pairs.
    y=np.zeros((frames(sec),2),dtype='f4')
    t=np.arange(len(y))/RATE
    for i,(r,a,k)in enumerate(((.495,.24,.57),(.501,.2,.66),(1.,.79,.61),(1.004,.45,.64),
                             (1.193,.52,.89),(1.501,.17,1.01),(2.006,.74,.87),(2.014,.19,1.22),
                             (2.61,.12,1.5),(3.033,.27,1.31),(3.985,.27,1.88),(4.49,.1,2.48),
                             (5.978,.12,3.68),(8.132,.13,4.11),(9.064,.07,5.9))):
        envelope=a*(1-np.exp(-t*172.))*np.exp(-t*k)
        phase=t*2*np.pi*hz*r+i*.54
        y[:,0]+=envelope*np.sin(phase)
        y[:,1]+=envelope*np.sin(phase+.37*np.sin(3*i))
    # A brief hammer contact and high, quickly dying partials.
    n=frames(.094)
    hit=np.random.default_rng(482).normal(0.,1.,(n,2)).astype('f4')
    hit=filter_sound(hit,770.,5950.)
    y[:n]+=.42*hit*(np.exp(-t[:n]*56.)*(1.-np.exp(-t[:n]*890.)))[:,None]
    return arcade(y,.71,310)
def ramp(n):
    return np.sin(np.linspace(0.,np.pi/2,n,dtype='f4'))[:,None]
def pan(x,p):
    if isinstance(p,tuple):
        progress=np.linspace(p[0],p[1],len(x),dtype='f4')
    else:progress=p
    x[:,0]*=np.sqrt(1.-progress)
    x[:,1]*=np.sqrt(1.+progress)
class Track:
    def __init__(self,duration):
        self.y=np.zeros((frames(duration),2),dtype='f4')
        self.duration=duration
    def add(self,what,start,dur,seek,level,fade=(.25,.35),band=(45,12000),pos=0,wet=0.,rate=1.,motion=None):
        if what=='bell':x=bell(dur,seek)
        else:x=clip(what,seek,dur,rate)
        x=filter_sound(x,*band)
        if wet:x=arcade(x,wet,frames(start))
        x*=db(level)/rms(x)
        pan(x,pos)
        a,b=[min(len(x),frames(f)) for f in fade]
        if a:x[:a]*=ramp(a)
        if b:x[-b:]*=ramp(b)[::-1]
        if motion:
            xp,yp=zip(*motion)
            envelope=np.interp(np.arange(len(x))/RATE+start,xp,yp)
            x*=db(envelope)[:,None]
        i=frames(start)
        assert i>=0 and i+len(x)<=len(self.y),(what,i+len(x),len(self.y))
        self.y[i:i+len(x)]+=x
    def loop(self,overlap):
        n=frames(overlap)
        # Move the maximum overlap away from the opening of the file.
        fade=ramp(n)
        tail=self.y[-n:]*fade[::-1]+self.y[:n]*fade
        self.y[:n]=tail
        self.y=np.roll(self.y[:-n],-n//2,axis=0)
    def master(self,destination,level):
        y=self.y
        y-=np.mean(y,axis=0,dtype='float64')
        y*=db(level)/rms(y)
        # Only the loudest, short transients should reach this curve.
        y=.81*np.tanh(y/.81)
        print(destination.name,'%.2f s   %.2f dB average   %.2f dB peak'%(len(y)/RATE,20*np.log10(rms(y)),20*np.log10(np.max(abs(y)))),flush=True)
        if destination.suffix=='.wav':
            with wave.open(str(destination),'wb')as a:
                a.setnchannels(2);a.setsampwidth(3);a.setframerate(RATE)
                raw=(y*8388607.).round().astype('<i4').view('u1').reshape((-1,4))
                a.writeframes(raw[:,:3].tobytes())
        else:
            cmd=[get_ffmpeg_exe(),'-y','-loglevel','error','-f','f32le','-ar',str(RATE),'-ac','2',
                 '-i','pipe:0','-c:a','libmp3lame','-b:a','160k','-write_xing','1',str(destination)]
            subprocess.run(cmd,input=y.astype('<f4',copy=False).tobytes(),check=True)
def cinema(out,edit):
    cuts=json.loads(edit.read_text())
    assert len(cuts)==22 and sum(a['frames']for a in cuts)==2580
    length=sum(s['frames'] for s in cuts)/24.
    mix=Track(length);cue=mix.add
    # A continuous city horizon. Sounds roll off before we cross the thresholds.
    sky=[(0,0),(21,-1),(30,-3),(37,-3),(39,-8),(43,-9),(44,-13),(47,-11),(48,-9),
         (51,-8),(55,-4),(59,-3),(66,-2),(68,0),(71,-2),(73,-12),(79,-8),(82,-3),
         (87,0),(96,-2),(101,2),(107.5,1)]
    cue('city',0,length,119,-30,(1.4,2.75),(55,5350),motion=sky)
    cue('rain',0,31,2.,-41,(.9,5.),(305,10300),.27)
    cue('rain',24,30,.6,-44,(6.,5.),(143,8600),-.44,motion=sky)
    cue('rain',52,28,4.3,-42,(5.,7.),(330,11100),-.17)
    cue('rain',74,33.5,.7,-42,(5.,3.),(229,9500),.32)
    # 01–04. A distant tram on Princes Street, departing on our left.
    cue('crowd',.2,10.8,37.,-34,(1.6,2.5),(155,2750),(-.41,.06))
    cue('eaves',.08,11.8,14.,-37,(1.75,3.),(290,10400),-.68)
    cue('tram',1.05,2.34,.91,-39,(.19,.51),(212,4580),-.39,.58)
    cue('tram',3.15,2.18,3.27,-43,(.38,.65),(213,4180),-.27,.37)
    cue('boots',4.9,5.7,11.,-35,(2.5,1.93),(96,5330),(.55,-.46))
    cue('train',6.1,12.9,9.91,-29,(2.,3.),(56,6590),(.5,-.56))
    cue('crowd',13.91,11.28,81.,-35,(2.,3.5),(153,2640),.19)
    cue('birds',14.9,4.76,14.73,-43,(1.,1.4),(1551,6590),.6)
    cue('splash',16.24,3.39,2.64,-39,(1.41,1.22),(349,6830),-.64)
    # 05–08. Roundabout, the coffee shop and the start of the stair.
    cue('tyres',17.91,7.7,13.53,-32,(2.2,2.72),(85,8750),(-.71,.55))
    cue('sneakers',22.73,7.,5.75,-37,(1.83,1.67),(78,5800),.1,.21)
    cue('eaves',24.2,15.1,4.,-34,(1.8,2.3),(91,9200),.48)
    cue('crowd',26.1,11.27,16.78,-35,(3.4,3.3),(211,1720),(-.26,.32),.26)
    cue('pipe',29.3,3.72,7.6,-44.5,(.99,1.44),(263,5441),-.69,.39)
    cue('boots',32.9,5.73,32.9,-36,(1.2,1.38),(98,8500),-.23,.38,.93)
    # 09–12. Enclosed flights return sound quickly. The sky nearly disappears in the pend.
    cue('sneakers',37.7,5.44,1.4,-33,(.72,1.52),(119,7410),.09,.7,1.01)
    cue('pipe',38.,6.8,10.15,-45.5,(2.11,1.51),(270,7350),(.71,.1),.74)
    cue('stone',42.15,7.89,3.68,-35.7,(1.38,1.47),(91,4155),-.06,.36,1.15)
    cue('city',42.62,11.,22.,-32.5,(1.,1.63),(117,704),.28,.59)
    cue('crowd',45.8,4.22,95.,-40,(1.45,1.35),(267,1938),.47,.52)
    cue('eaves',47.7,12.39,17.8,-33,(1.39,2.76),(127,9900),-.59,.36)
    cue('boots',50.14,7.91,22.1,-36,(1.82,2.69),(131,5214),-.01,.55,.89)
    cue('birds',52.02,4.78,9.03,-40,(.8,1.63),(1280,7320),-.24,.24)
    # 13–18. The bridge arch and a second, tighter stair.
    cue('tyres',56.59,8.78,4.61,-35,(2.96,3.76),(85,6600),(.54,-.16))
    cue('crowd',57.2,10.8,4.,-35,(3.57,1.5),(161,3320),-.47)
    cue('splash',59.41,3.87,11.3,-41,(1.36,1.64),(294,5330),.53)
    cue('sneakers',62.,6.32,10.25,-38,(1.78,1.6),(96,6860),-.43,.23)
    cue('train',64.35,8.23,10.81,-31,(3.17,1.74),(92,3390),(.31,-.71),.33,.94)
    cue('tyres',66.,6.4,22.,-37,(1.64,1.29),(121,9500),-.47)
    cue('eaves',69.,12.5,3.8,-36,(2.82,2.),(122,7621),.39,.25)
    cue('stone',71.86,6.89,19.76,-36.,(1.67,1.46),(110,4542),.09,.43,1.02)
    cue('pipe',73.3,6.,20.,-43.5,(2.,2.),(336,7000),(-.62,.16),.75)
    cue('sneakers',76.78,5.41,7.1,-35,(1.28,1.66),(119,7410),-.18,.67,1.08)
    cue('crowd',79.32,7.22,47.,-33,(1.93,2.92),(189,2163),.53,.17)
    cue('eaves',79.72,17.39,5.7,-36,(3.,3.51),(78,8250),-.33)
    # 19–22. The tower comes into view. Let its harmonic decay carry across the last cut.
    cue('boots',84.7,6.73,40.25,-36,(2.4,2.43),(119,8878),(.48,-.19),.13)
    cue('crowd',84.56,16.93,25.9,-35,(3.73,4.),(146,3230),.12)
    cue('birds',87.73,5.51,32.04,-41,(1.4,1.8),(841,6550),.54)
    for t,gain,lr in ((91.21,-30.6,-.36),(95.46,-31.4,-.23),(99.87,-32.2,.16)):
        cue('bell',t,7.49,218.,gain,(0,1.58),(75,3990),lr)
    cue('train',99.98,7.52,12.36,-40,(3.23,2.47),(73,1551),.28)
    mix.y[-frames(2.4):]*=ramp(frames(2.4))[::-1]**2
    mix.master(out/'After-Rain.wav',-23.0)
def promenade(out):
    # Independent loop periods delay repetition. All files are gapless MP3 with Xing data.
    m=Track(65)
    m.add('city',0,65,127.4,-29,(0,0),(65,4400))
    m.add('rain',0,32,1.36,-42,(0,3.3),(172,10500),.27)
    m.add('rain',25,30,3.,-40,(4.7,4.2),(193,10400),-.49)
    m.add('rain',49,16,9.4,-42,(4.,0),(121,9900),.33)
    m.add('eaves',1,35,2.39,-34,(3.,4.),(237,8680),-.25)
    m.add('eaves',31,31,7.98,-35,(5.,6.),(176,8270),.33)
    m.add('birds',9.,6.1,14.,-42,(1.3,1.67),(980,6610),.45)
    m.add('birds',38.,7.1,31.,-42,(1.6,1.41),(1067,6420),-.52)
    m.loop(6.)
    m.master(out/'sky.mp3',-25.)
    m=Track(57)
    m.add('city',0,57,65.,-39,(0,0),(42,569))
    m.add('tram',6.61,2.52,.62,-38,(.34,.5),(120,3438),-.53,.51)
    m.add('tram',8.51,2.12,3.5,-41,(.28,.53),(105,3900),-.54,.34)
    m.add('tyres',10.,10.,4.86,-37,(3.,5.),(91,7000),(-.16,.2))
    m.add('train',16.,22.,4.5,-30,(4.,5.),(81,5480),(.6,-.55))
    m.add('tram',35.95,10.,13.64,-35,(3.3,4.5),(102,4590),(-.47,.09))
    m.add('boots',42.,7.5,4.3,-38,(2.8,2.32),(133,4470),.18)
    m.loop(4)
    m.master(out/'station.mp3',-28.)
    m=Track(51.)
    m.add('eaves',0,30.,6.21,-34,(0,5.),(240,8630),-.35,.26)
    m.add('pipe',4.9,12.12,1.67,-43.5,(3.,3.44),(257,7350),.41,.44)
    m.add('stone',13.3,9.71,1.89,-38.5,(3.36,4.18),(103,4883),-.41,.47,1.05)
    m.add('eaves',23.,28.,11.,-33,(5.,0),(242,7670),.21,.26)
    m.add('pipe',29.,11.7,15.42,-44.5,(3.4,4.12),(212,6630),-.56,.3)
    m.add('sneakers',36.55,8.72,4.32,-36,(2.25,3.9),(96,6262),(.48,-.28),.63)
    m.loop(4)
    m.master(out/'court.mp3',-27.)
    m=Track(69)
    m.add('crowd',0,69.,13.,-35,(0,0),(185,2750),.11,.19)
    m.add('boots',8.,7.,19.,-38,(2.69,3.3),(107,6830),(-.41,.34))
    m.add('sneakers',35.,7.5,4.98,-37,(2.6,3.4),(113,7740),(.32,-.26),.3)
    m.add('splash',49.,4.58,8.91,-42,(2.,2.1),(411,7732),-.32)
    m.loop(6)
    m.master(out/'street.mp3',-30.)
    m=Track(88.)
    for cursor,gain in ((14.,-33),(18.32,-34),(22.64,-34.4)):
        m.add('bell',cursor,8.,218.,gain,(0.,1.5),(82,4111),.03)
    m.add('city',0,88,4.66,-53,(0,0),(42,751))
    m.loop(5.)
    m.master(out/'kirk.mp3',-37.)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path,nargs='?',default=ROOT/'build/sound')
    p.add_argument('--edit',type=Path,default=ROOT/'build/edit.json')
    p.add_argument('--only',choices=['atlas','film','verify'])
    args=p.parse_args()
    verify_audio()
    args.folder.mkdir(parents=True,exist_ok=True)
    if args.only in (None,'film'):cinema(args.folder,args.edit)
    if args.only in (None,'atlas'):promenade(args.folder)
