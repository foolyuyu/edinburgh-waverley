"""Generate repeatable street geometry and views. Run under system Python, followed by blend.py in Blender."""
from siteplan import *
def shots():
    def shot(name,p,q,fl,shift=0):
        i=len(world.cams)+1
        world.cams.append(['%02d  '%i+name,i,p,q,fl,shift])
    shot('Waverley Bridge',(4.022,127.33,zroad(4.022,127.33)+1.644),(5.628,-18.5,10.8),45,.026)
    shot('The approach',(3.91,49.18,zroad(3.91,49.18)+1.67),(3.12,-17.,8.14),31,.042)
    shot('Market Street',(1.236,3.213,zroad(1.236,3.213)+1.64),(2.,-18.,6.12),20.6,.104)
    shot('Cockburn Hotel',(-2.971,-4.94,zroad(-2.971,-4.94)+1.695),(13.68,-15.596,7.607),23.1,.132)
    shot('The Royal',(10.849,-6.1,zside(10.849,-6.1)+1.746),(-10.868,-19.07,8.39),23.4,.107)
    shot('Into Cockburn Street',(2.647,-18.948,zroad(2.647,-18.948)+1.692),(13.585,-42.671,8.172),23.712,.122)
    shot('Warriston’s Close',(11.196,-39.51,zroad(11.196,-39.51)+1.584),(10.488,-67.773,13.7),23.6,.067)
    shot('The curve',(22.673,-42.739,zroad(22.673,-42.739)+1.67),(52.,-53.38,10.413),30.2,.085)
    shot('Coffee window',(10.853,-29.829,zroad(10.853,-29.829)+1.567),(20.37,-31.23,5.6),30.2,.052)
    shot('Above the railway',(-54.,96.,69.),(24,-35.,11.37),26.7,0)
    shot('The station',(13.,-4.,zroad(13.,-4.)+1.6),(48.12,-1.8,2.89),26.2,.114)
    shot('Market to the Mound',(62.,-2.,zmarket(62.)+1.713),(16.,-5.89,5.9),34.,.083)
    shot('Down the closes',(10.004,-74.5,17.03),(11.097,-42.72,7.52),28.,.02)
    shot('Looking back',(99.327,-61.16,12.286),(56.982,-51.332,10.82),32.,.092)
    shot('The high bend',(146.153,-80.019,16.409),(167.622,-109.31,21.84),24.8,.098)
    shot('High Street',(162.,-138.,21.83),(51.,-138.,33.97),32.,.072)
def main():
    import ground,gateway,ridge,crown,bridge,rows
    world.start()
    ground.roads()
    rng.seed(1856)
    gateway.hotel_east()
    gateway.hotel_west()
    ridge.warriston()
    ridge.lowhouse()
    ridge.chambers()
    crown.stgiles()
    bridge.build()
    rows.build()
    ground.granite_setts()
    shots()
    world.done()
if __name__=='__main__':main()
