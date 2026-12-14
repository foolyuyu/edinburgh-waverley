"""Street life above the Waverley valley. Distances use each local road alignment."""
from bowplan import *
from hillplan import hill,john,fork,parade
from stonework import *
from makars import post
from tidemark import dry_leaf

def build():
    from vehicles import park,T
    from promenade import LIB
    group(T+'/07  The libraries, the Bank and Johnston Terrace')
    # +d is on the right of an oriented road. Oncoming vehicles drive on their left.
    for line,fn,items in [
        (g4,bstreet,[(21.14,3.712,'Hatchback'),(43.814,-3.735,'Black hackney'),
          (91.027,-3.413,'Estate'),(126.173,-3.581,'Lothian double decker'),
          (171.853,3.329,'Turquoise cab'),(188.911,-3.612,'Maroon hatch'),(202.242,3.052,'Van')]),
        (bankway,bstreet,[(39.218,2.914,'Black hackney'),(72.322,-2.322,'Lothian double decker'),(91.556,2.51,'Estate')]),
        (john,fork,[(37.728,-2.053,'Black hackney'),(72.831,2.242,'Hatchback'),(88.357,-2.037,'Van'),(136.27,-1.981,'Maroon hatch')])]:
        for s,d,n in items:park(n,*line.pos(s,d),line.angles[line.seg(s)]+(pi if d>0 else 0),.006,surface=fn)
    rng.seed(1642)
    group('15  Street furniture/11  From the Bank to the libraries')
    for line,fn,items in [(g4,bstreet,[(11.06,-6.691),(18.007,6.759),(36.216,-6.719),(48.675,6.621),
                (79.139,-6.783),(84.804,6.734),(108.493,-6.669),(120.739,6.789),
                (135.728,-6.853),(141.126,6.694),(164.741,6.713),(173.724,-6.793),(196.661,6.735)]),
            (bankway,bstreet,[(19.151,-5.568),(34.721,-5.681),(43.021,5.351),(61.193,5.699),(69.124,-5.623)]),
            (john,fork,[(27.913,4.615),(52.44,-4.731),(65.689,4.771),(87.593,-4.743)])]:
        for s,d in items:
            x,y=line.pos(s,d)
            post(x,y,fn(x,y)+.114,5.115 if line!=g4 else 5.797)
    for line,fn,items in [(g4,bstreet,[(37.65,-6.866),(88.121,6.734),(136.916,-6.84),(174.942,-6.698)]),
           (bankway,bstreet,[(47.226,-5.639)]),(bow,vz,[(39.067,4.49),(75.716,-4.445),(116.859,4.531),(184.117,-4.377)]),
           (hill,fork,[(33.814,-3.927),(76.517,4.073),(110.184,-4.161)])]:
        for s,d in items:
            x,y=line.pos(s,d)
            copygroup(LIB+'Litter',(x,y,fn(x,y)+.139),line.angles[line.seg(s)])
    group('15  Street furniture/12  Bank Street · gulley and repairs')
    from bowground import yellow
    for side in (-1,1):
        for d in (4.594,4.711):yellow(bankway,9.5,98.264,d,bstreet,.064,side,.013)
    for s in np.arange(10.,99.,7.73):yellow(bankway,s,s+3.22,.0,bstreet,.109,1,.009,'White paint')
    for line,fn,S in [(bankway,bstreet,[26.,66.]),(g4,bstreet,[13.,39.,86.,134.,165.,198.]),(hill,fork,[17.,39.,96.,116.])]:
        for s in S:
            x,y=line.pos(s,rng.choice((-1,1))*1.561)
            for r,h,m in [(.389,.027,'Rust'),(.342,.031,'Cover'),(.292,.034,'Iron dark')]:
                face(m,[(x+a*r,y+b*r,fn(x+a*r,y+b*r)+h)for a,b in circle(30)],key='Access covers')
            for i in range(-5,6):
                dy=i*.049;dx=sqrt(.281**2-dy*dy)
                beam('Tarnish',(x-dx,y+dy,fn(x-dx,y+dy)+.04),(x+dx,y+dy,fn(x+dx,y+dy)+.04),.019,.009,'Access covers')
    group('15  Street furniture/13  After the storm · west')
    count=0
    for line,fn,lo,hi,w,z in [(g4,bstreet,9.,203.,6.08,.014),(bankway,bstreet,12.,98.,4.869,.015),
               (bow,vz,19.,190.,3.74,.029),(hill,fork,12.,123.,3.29,.028),(john,fork,13.,99.,4.13,.014)]:
        for i in range(int((hi-lo)*.54)):
            s=rng.uniform(lo,hi);side=rng.choice([-1.,1.]);c=rng.randint(1,8)
            for j in range(c):
                a=s+rng.uniform(-.829,.816);d=side*(w-.032-min(2.124,rng.expovariate(4.)))
                x,y=line.pos(a,d);f=frame_at(x,y,0,1.)
                if abs(d)>w-.111 and line==g4 and 59<a<75:continue
                dry_leaf(f,.5,0.,fn(x,y)+z,rng.uniform(.055,.148),rng.choice(['Fallen','Fallen B','Fallen C','Dun leaf','Mud','Soaked leaf','Dead oak']),'Sodden leaves')
                count+=1
    world.prop['Fallen leaves']+=count
