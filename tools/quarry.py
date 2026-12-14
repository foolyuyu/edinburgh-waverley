"""Generate two repeatable, non-colour stone masks in millimetre coordinates.
R = physical profile, G = exposed sandstone, B = differences in the parent stone.
Joints and bedding course heights vary independently. Division by course and
vertical distortion are periodic across both edges of the bake.
"""
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, spline_filter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def tile(file='course',rough=False,n=3072):
    rng=np.random.default_rng(1844 if not rough else 1390)
    span=7812 if not rough else 8920
    height=31.8 if not rough else 56.
    joints=9.3 if not rough else 21.2
    irregular=1 if rough else 0
    def noise(p,q=None):
        q=q or p
        nx=max(2,round(span/p))
        ny=max(2,round(span/q))
        raw=rng.standard_normal((ny,nx),dtype=np.float32)
        return spline_filter(raw,3,output=np.float32,mode='grid-wrap')
    # Record the course boundaries and independent perpends.
    def spacing(a,width,spread):
        x=rng.uniform(1-spread,1+spread,a).cumsum()
        return np.r_[0.,x*width/x[-1]]
    rules=spacing(22 if not rough else 28,span,.256+.298*irregular)
    rows=[]
    for i,h in enumerate(np.diff(rules)):
        count=round(span/(rng.uniform(675,965) if not rough else rng.uniform(181,325)+.831*h))
        split=spacing(count,span,.47 if not rough else .69)
        shift=rng.uniform(-713,713)
        z=rng.normal(0.,1.19+irregular*4.2,count)
        wear=rng.uniform(.19,.81,count)
        rock=rng.uniform(.207,.78,count)
        repair=rng.random(count)<.052
        wear[repair]=rng.uniform(.701,.94,repair.sum())
        rock[repair]=rng.uniform(.68,.92,repair.sum())
        rows.append((split,shift,z,wear,rock,rng.uniform(.55,1.81,count)))
    patches=[noise(*args)for args in [(424,1720),(1671,1298),(241,114),(96,65),(29,27),(11,9),(55,723),(12,193)]]
    def clip(x):return np.clip(x,0.,1.)
    def ease(x):
        x=clip(x)
        return x*x*(3.-2.*x)
    tex=np.empty((n,n,3),dtype=np.uint8)
    for start in range(0,n,192):
        end=min(start+192,n)
        v,u=np.mgrid[start:end,0:n].astype('f')+.5
        u/=n
        v/=n
        def field(k):
            raw=patches[k]
            return map_coordinates(raw,[v*raw.shape[0],u*raw.shape[1]],order=3,
                                   prefilter=False,mode='grid-wrap')
        wash,sky,bed,roughness,blister,pits,leak,rivulet=map(field,range(len(patches)))
        dust=rng.standard_normal(u.shape,dtype=np.float32)
        x,y=u*span,v*span
        y=(y+bed*(1.34+5.9*irregular)+roughness*(.88+3.1*irregular)
            +blister*(.47+1.34*irregular)+pits*(.31+.85*irregular)+.268*dust)%span
        x=(x+roughness*(1.31+8.2*irregular)+blister*(.933+2.11*irregular)
            +pits*(.652+1.42*irregular)+.275*dust)%span
        i=np.searchsorted(rules,y,side='right')-1
        d=np.empty_like(u);wear=d.copy();rock=d.copy();out=d.copy();run=d.copy();mortar=d.copy()
        for j in np.unique(i):
            mask=i==j
            split,shift,z,s,a,weight=rows[j]
            xx=(x[mask]+shift)%span
            idx=np.searchsorted(split,xx,side='right')-1
            left=xx-split[idx]
            right=split[idx+1]-xx
            b=y[mask]-rules[j]
            t=rules[j+1]-y[mask]
            # Worn arrises are rounded and irregular near the corners.
            radius=11.+irregular*23.+5.*roughness[mask]
            dx=np.minimum(left,right)-radius
            dy=np.minimum(b,t)-radius
            d[mask]=radius+np.maximum(0,np.minimum(dx,dy))-np.hypot(np.minimum(0,dx),np.minimum(0,dy))
            wear[mask]=s[idx]
            rock[mask]=a[idx]
            out[mask]=z[idx]
            run[mask]=b
            mortar[mask]=weight[idx]
        pitting=clip(.19*blister+.279*pits+.084*dust-.134)
        abrade=clip(roughness*.31+bed*.21+blister*.236+pits*.102+.113)
        seam=d-joints*(.47+.157*blister)
        edge=ease((seam-abrade*(4.31+irregular*8.22))/(8.45+mortar*(4.527+irregular*8.133)))
        rise=ease(seam/4.41)
        cut=rise*.36+edge*.64
        split=(.337*bed+.272*roughness+.213*wash+.131*blister+.047*pits)
        surface=height*(.237+.368*cut)+cut*out+split*(1.27+5.17*irregular)
        surface+=.49*blister+.376*pits+.345*dust-cut*(pitting*2.88+abrade*2.63)
        ground=clip(surface/height)
        drains=np.exp(-run/(106.+25.*irregular))*clip(.31+.564*leak+.218*rivulet)
        exposed=wear+.163*wash+.213*sky+.105*bed+.076*roughness+.057*blister+.033*pits+.032*dust
        exposed=exposed+.161*abrade-.241*drains-.087*leak-.044*rivulet
        # The first clean strips are at the corners. Lime and older, blackened mortar coexist.
        clear=clip(exposed+.255*(1-edge))
        lime=clip(.576+.104*sky+.148*pits+.121*roughness+.171*blister+.067*dust)
        clear=rise*clear+(1.-rise)*lime
        rock=clip((rock+.031*bed+.034*blister+.044*pits+.037*dust)*cut+.53*(1.-cut))
        tex[start:end]=(np.stack([ground,clear,rock],axis=2)*255+.5).astype('uint8')
    Image.fromarray(tex).save(ROOT/'assets/tiles'/(file+'.png'),compress_level=5)
if __name__=='__main__':
    tile()
    tile('fieldstone',True)
