"""Cycles materials. Each texture set uses real-world metre UVs, plus a world-space weather layer."""
import bpy,os,math
from pathlib import Path
from palette import chips,emission,coachpaint,cloth,skin_tones,bowpaint
from functools import lru_cache
ROOT=Path(__file__).resolve().parents[1]
TILES=ROOT/'assets/tiles'
FAST=os.getenv('WV_CLAY')=='1'
def rgb(h,m=1):
    def linear(c):
        c=c/255
        return m*(c/12.92 if c<.04045 else ((c+.055)/1.055)**2.4)
    return tuple(linear(int(h[j:j+2],16)) for j in [0,2,4])+(1.,)
def c(v):return(v,v,v,1.)
def vec(v):return(v,v,v)
def set_in(tree,node,i,val):
    if isinstance(val,bpy.types.NodeSocket):tree.links.new(val,node.inputs[i])
    else:node.inputs[i].default_value=val
@lru_cache(None)
def image(filename,data=False):
    p=(Path(os.environ.get('WV_BUILD',ROOT/'build')) if filename=='runoff.png' else TILES)/filename
    im=bpy.data.images.load(str(p),check_existing=True)
    if data:im.colorspace_settings.name='Non-Color'
    return im
class Graph:
    def __init__(self,tree):
        self.g=tree;self.ns=tree.nodes
    def put(self,node,i,x):set_in(self.g,node,i,x)
    def n(self,kind,kw=None,**attr):
        t=self.ns.new('ShaderNode'+kind)
        for a,b in attr.items():setattr(t,a,b)
        for i,v in (kw or {}).items():self.put(t,i,v)
        return t
    def math(self,op,a,b=None,saturate=False):
        args={0:a}
        if b is not None:args[1]=b
        return self.n('Math',args,operation=op,use_clamp=saturate).outputs[0]
    def mul(self,a,b):return self.math('MULTIPLY',a,b)
    def add(self,a,b):return self.math('ADD',a,b)
    def remap(self,v,a,b,c,d):
        return self.n('MapRange',{0:v,1:a,2:b,3:c,4:d},clamp=True).outputs[0]
    def mix(self,f,a,b,op='MIX'):
        return self.n('MixRGB',{0:f,1:a,2:b},blend_type=op).outputs[0]
    def mult(self,a,b):return self.mix(1.,a,b,'MULTIPLY')
    def scale(self,x,y):
        return self.n('VectorMath',{0:x,1:y},operation='MULTIPLY').outputs[0]
    def noise(self,s,v=None,detail=4.,rough=.59,warp=.09):
        return self.n('TexNoise',{'Vector':v if v!=None else self.pos,'Scale':s,'Detail':detail,'Roughness':rough,'Distortion':warp}).outputs[0]
    def tex(self,name,key,uv):
        t=self.n('TexImage',{'Vector':uv},image=image(name+'_'+key+'.jpg',key!='color'))
        t.extension='REPEAT';t.label=name+' / '+key
        return t.outputs[0]
    def bump(self,v,dist=.01,power=1.,normal=None):
        args={'Strength':power,'Distance':dist,'Height':v}
        if normal is not None:args['Normal']=normal
        return self.n('Bump',args).outputs[0]
    def tidy(self,node):
        # Longest-path layout makes every material self-explanatory when opened.
        levels={}
        def visit(x,d):
            if x in levels and levels[x]>=d:return
            levels[x]=d
            for slot in x.inputs:
                for link in slot.links:visit(link.from_node,d+1)
        visit(node,0);ys={}
        for x,d in levels.items():
            if x.type=='TEX_IMAGE':x.width=235
            if x.type=='BSDF_PRINCIPLED':x.width=260
            x.location=(800-310*d,ys.get(d,320))
            ys[d]=ys.get(d,320)-{'BSDF_PRINCIPLED':740,'TEX_IMAGE':370,'TEX_NOISE':405,'VALTORGB':310,'TEX_COORD':275,'MAPPING':345,'MAP_RANGE':314,'VECTOR_MATH':262,'BUMP':250,'MIX_RGB':205}.get(x.type,220)
        for x in list(self.ns):
            if x not in levels:self.ns.remove(x)
class Finish(Graph):
    def __init__(self,m,k):
        super().__init__(m.node_tree);self.ns.clear()
        self.key=k;self.base=rgb(chips[k][0]);self.out=self.n('OutputMaterial')
        self.bs=self.n('BsdfPrincipled')
        self.b('Base Color',self.base);self.b('Roughness',chips[k][1]);self.b('Metallic',chips[k][2])
        self.put(self.out,'Surface',self.bs.outputs[0])
        co=self.n('TexCoord');self.uv=co.outputs['UV']
        self.pos=self.n('NewGeometry').outputs['Position']
    def b(self,k,v):
        self.put(self.bs,k,v)
    def surface(self,tex,tile,value,normal=1.,u=None):
        uv=self.scale(self.uv,(1/tile,1/tile,1)) if u is None else u
        pic=self.tex(tex,'color',uv)
        mono=self.n('RGBToBW',{0:pic}).outputs[0]
        hue=self.mix(.79,pic,mono)
        tint=self.mult(hue,tuple(x/value for x in self.base[:3])+(1.,))
        if normal:
            nm=self.n('NormalMap',{'Color':self.tex(tex,'normal',uv),'Strength':normal}).outputs[0]
            self.b('Normal',nm)
        return tint,uv
    def masonry(self,tex,tile,value,power=1.,soot=1.):
        tint,uv=self.surface(tex,tile,value,power)
        # Deposits accumulate unevenly and bleed down the facade. Vertical streaks continue between solids.
        p=self.scale(self.pos,(1.22,1.22,.13))
        rain=self.noise(2.6,p,4.5,.66,.26)
        layer=self.noise(.38,detail=6.5,rough=.7,warp=.33)
        mix=self.add(self.mul(rain,.53),self.mul(layer,.47))
        dark=self.remap(mix,.374,.623,1.21,max(.05,1-.89*soot))
        dye=self.mix(self.remap(layer,.36,.64,0,1),(1.13,1.03,.89,1),(.8,.84,.91,1))
        deposits=self.noise(.146,self.scale(self.pos,(1.4,1.4,.66)),detail=4.2,rough=.67)
        bloom=self.remap(deposits,.41,.67,1.,.415)
        # A calibrated three-channel mask is baked from the window and drainage schedule.
        raw=self.mult(self.mult(tint,self.mul(bloom,dark)),dye)
        self.patina(raw,mix)
    def cutstone(self):
        """Metres in the facade plane, with the same wetting field around corners."""
        k=self.key
        # Colour pairs from clean repairs and the darkest dressed margins.
        values={
            'Smoked ashlar':('292623','776353',.533,1.),
            'Belfry stone':('1e1b19','594c3f',.593,1.),
            'Lothian stone':('3e3731','a58863',.28,1.),
            'Pale ashlar':('57504c','bda387',.27,.9),
            'Castle dressing':('574938','c09c75',.351,1.34),
            'Gatehouse red':('553b30','b57856',.287,1.09),
            'Castle stone':('4c4942','a1937c',.352,1.),
            'Castle rubble':('43403d','90836f',.397,.854),
            'Rock face':('292829','736b5b',.421,1.79)
        }
        deep,pale,point,scale=values[k]
        rough=k in {'Castle rubble','Castle stone','Rock face'}
        pat='fieldstone' if rough else 'course'
        s=1./((8.92 if rough else 7.812)*scale)
        uv=self.scale(self.uv,(s,s,1.))
        node=self.n('TexImage',{'Vector':uv},image=image(pat+'.png',True))
        node.label='Relief   /   exposed stone   /   block variation'
        h,w,slab=self.n('SeparateColor',{0:node.outputs['Color']}).outputs[:3]
        leaks=self.noise(2.187,self.scale(self.pos,(1.4,1.4,.113)),4.3,.63,.494)
        stain=self.noise(.281,self.scale(self.pos,(1.,1.,.457)),5.6,.646,.331)
        pitting=self.noise(39.,detail=3.4,rough=.641)
        grain=self.noise(203.,detail=2.31,rough=.606)
        washed=self.add(w,self.add(self.mul(leaks,-.331),self.mul(stain,-.611)))
        factor=self.remap(washed,point-.714,point-.092,.008,.957)
        if k in ('Castle stone','Castle rubble'):
            # Vary weathering continuously across adjacent arcs, independently
            # of the local UVs used for the mortar bed and the individual blocks.
            cloud=self.noise(.094,self.scale(self.pos,(1.,1.,.746)),5.23,.677,.451)
            damp=self.add(self.mul(cloud,.658),self.mul(stain,.342))
            film=self.add(self.mul(leaks,.291),self.mul(damp,.709))
            wash=self.remap(film,.346,.681,1.074,.091)
            factor=self.add(self.mul(factor,.441),self.mul(wash,.559))
        v=self.mix(factor,rgb(deep),rgb(pale))
        hue=self.mix(self.remap(slab,.171,.879,.0,1.),(.691,.743,.871,1.),(1.21,1.108,.922,1.))
        v=self.mult(v,hue)
        fresh=self.remap(self.add(pitting,self.mul(grain,.681)),.492,1.179,.611,1.376)
        raw=self.mult(v,fresh)
        a=self.bump(h,.054 if rough else .032,.891)
        b=self.bump(pitting,.0037 if rough else .0027,.712,a)
        self.b('Normal',self.bump(grain,.00118,.651,b))
        self.patina(raw,self.add(self.mul(leaks,.38),self.mul(stain,.62)))
    def patina(self,raw,mix):
        patina=Path(os.environ.get('WV_BUILD',ROOT/'build'))/'runoff.png'
        if not patina.exists():
            self.b('Base Color',raw)
            self.b('Roughness',self.remap(mix,.27,.69,.83,.47))
            return
        uv2=self.n('UVMap',uv_map='Patina')
        art=self.n('TexImage',{'Vector':uv2.outputs['UV']},image=image('runoff.png',True),extension='CLIP')
        art.label='Sill washes   /   repair & salt   /   iron'
        stain,repair,iron=self.n('SeparateColor',{0:art.outputs['Color']}).outputs[:3]
        freckles=self.noise(17.62,self.scale(self.pos,(1.,1.,.428)),detail=3.61,rough=.638)
        fresh=self.remap(freckles,.321,.684,.481,1.167)
        deposit=self.remap(self.mul(stain,fresh),.01,.826,0.,.887)
        tint=self.mix(deposit,raw,self.mult(raw,(.181,.216,.249,1.)))
        tint=self.mix(self.mul(repair,fresh),tint,self.mult(self.base,(1.464,1.504,1.307,1.)))
        ironwash=self.mult(self.mult(self.base,(.517,.267,.145,1.)),fresh)
        tint=self.mix(iron,tint,ironwash)
        self.b('Base Color',tint)
        roughness=self.remap(mix,.27,.69,.83,.47)
        self.b('Roughness',self.mix(deposit,roughness,c(.357)))
    def stone(self):
        k=self.key
        ash={'Ashlar','Dressed','Stuart','Royal','Whinstone','Pale','Silver','Smoke','Sand','Station','North','NewTown','Bank','Dumfries','Pink sandstone','Red stone','Door stone'}
        if k in {'Smoked ashlar','Belfry stone','Lothian stone','Pale ashlar','Castle rubble',
                 'Castle stone','Rock face','Castle dressing','Gatehouse red'}:self.cutstone()
        elif k in ash:
            if k in ['Stuart','Whinstone','North','Smoke']:self.masonry('old_stone_wall_02',3.48,.174,1.0,1.04)
            elif k in ['Silver','Station','Bank','NewTown']:self.masonry('seaworn_sandstone_brick',2.67,.199,.71,.71)
            else:self.masonry('seaworn_sandstone_brick',2.81,.199,.86,1.08)
        elif k in {'Rubble','Close','Base','Basalt'}:self.masonry('rock_wall_08',3.15,.068,1.,1.22)
        elif k in {'Weather','Coping','Plinth','Coal'}:self.masonry('large_sandstone_blocks_01',1.78,.24,.67,.99)
        elif k in {'Brick','Rosy'}:self.masonry('castle_brick_01',1.8,.21,.83,.88)
        elif k=='Damp':self.masonry('mossy_sandstone',2.1,.132,.96,1.)
        elif k in {'Soot','Sill','Band','Pallor','Granite','Repair','Pumice','Cap','Pot','Redpot','Render','Whitewash','White rail','Kerb','Kerb B','Kerb C','Joint','Lime harl','Faded stucco'}:
            tint,u=self.surface('sandstone_blocks_04',1.9,.387,.67)
            leaks=self.noise(4.4,self.scale(self.pos,(2,2,.4)),detail=5.,rough=.68)
            salt=self.remap(leaks,.336,.7,1.07,.38)
            self.b('Base Color',self.mult(tint,salt))
            self.b('Roughness',self.remap(self.noise(.65),.36,.61,.68,.36))
        elif k in {'Roof','Blue slate'}:
            tint,u=self.surface('roof_slates_03',3.7,.158,1.32)
            self.b('Base Color',self.mult(tint,self.remap(self.noise(.81),.34,.66,.982,.552)))
            self.b('Roughness',self.remap(self.noise(1.62),.32,.57,.336,.578))
        elif k in {'Earth','Mulch','Grass','Woodland','Bark','Bark light','Trunk','Ballast','Moss','Stone moss'}:
            tint,u=self.surface('mossy_rock',3.2,.15,1.07)
            self.b('Base Color',self.mult(tint,self.remap(self.noise(.8),.24,.68,.36,1.2)))
            self.b('Roughness',.73)
        else:return False
        return True
    def paving(self):
        k=self.key
        asphalt=k in ['Asphalt','Patch','Tarmac dark','Surface repair','Road joint','Blackened gutter','Tar','Tyres on tar']
        block=k.startswith('Sett ')
        wet=asphalt or block or k in ('Crossing blocks','Paving repair') or k.startswith('Flag') or k in {'Walk','Setts','Asphalt','Tarmac dark','Patch','Grout','White paint','Old lines','Ochre paint','Studs'}
        if not wet:return False
        if block:tex='asphalt_04';scale=1.58;val=.235
        elif k=='Setts':tex='cobblestone_pavement';scale=2.95;val=.128
        elif asphalt:tex='asphalt_02';scale=3.48;val=.105
        elif k in ('Walk','Crossing blocks','Paving repair'):tex='concrete_pavement_02';scale=2.66 if k=='Walk' else 1.937;val=.215
        else:tex='asphalt_04';scale=2.47;val=.229
        color,u=self.surface(tex,scale,val,0)
        if asphalt:
            # The cracked aggregate section is interrupted by worn, finer patches.
            f=self.remap(self.noise(.47,detail=5),.215,.68,.2,.97)
            t2,uv2=self.surface('asphalt_04',4.62,.216,0)
            color=self.mix(f,color,t2)
        ht=self.tex(tex,'height',u)
        cloud=self.noise(.52,detail=4.,rough=.62,warp=.64)
        pools=self.noise(.88,self.scale(self.pos,(1,.65,1)),detail=5.,rough=.61,warp=.44)
        height=self.add(self.mul(.49,pools),self.mul(.51,cloud))
        level=self.add(height,self.mul(ht,.045 if asphalt else .098))
        puddle=self.remap(level,.401 if asphalt else .466,.467 if asphalt else .566,1.,0.)
        if block:puddle=self.remap(level,.432,.512,.89,0.)
        if k.startswith('Flag'):
            # Every flag drains independently into a shared shallow water film.
            bias={'Flag':.0,'Flag B':-.019,'Flag C':.024,'Flag D':.046}.get(k,0.)
            puddle=self.remap(self.add(level,bias),.462,.547,1.,0.)
        if k=='Walk':puddle=self.remap(level,.432,.526,1.,0.)
        if asphalt:
            # Continuous, broken wheel polishing along the shallows on the bridge.
            x,y,z=self.n('SeparateXYZ',{0:self.pos}).outputs[0:3]
            left=self.math('ABSOLUTE',x)
            joint=self.math('ABSOLUTE',self.add(left,-4.986))
            eddy=self.remap(joint,.347,1.212,1.,0.)
            edge=self.mul(eddy,self.remap(y,10.,28.,0.,1.))
            track=self.noise(1.79,self.scale(self.pos,(4.72,.204,1.)),detail=4.29,rough=.531)
            runoff=self.add(level,self.add(self.mul(edge,-.053),self.mul(self.add(track,-.5),.136)))
            puddle=self.remap(runoff,.403,.477,1.,0.)
            if k in ('Road joint','Blackened gutter','Tyres on tar','Tar'):puddle=self.mul(puddle,.762)
        pigment=self.mult(color,self.mult(self.remap(cloud,.28,.73,.53,1.19),self.mix(puddle,c(.612 if asphalt else .73),c(.36))))
        nrm=self.tex(tex,'normal',u)
        rough=self.tex(tex,'rough',u)
        dry=self.remap(rough,.18,.91,.427 if asphalt else .225,.812 if asphalt else .445)
        if asphalt:
            # Lift the aggregate out of the water film. Lateral seams and tyre noise are at real scale.
            chips=self.noise(68.,detail=2.37,rough=.643,warp=.17)
            coarse=self.noise(19.67,detail=3.,rough=.629,warp=.311)
            tooth=self.mul(self.remap(chips,.302,.698,.186,2.168),self.remap(coarse,.324,.671,.667,1.476))
            pigment=self.mult(pigment,self.mul(self.mix(puddle,tooth,c(.744)),self.remap(track,.32,.683,.764,1.061)))
            t=self.remap(chips,.24,.72,.623,1.091)
            dry=self.mul(t,dry)
            if k in ('Road joint','Tar'):dry=self.mul(dry,.692)
        if k in ('White paint','Old lines','Ochre paint'):
            damage=self.noise(33.,detail=3.,rough=.62)
            loss=self.add(self.mul(self.noise(3.9),.289),self.mul(damage,.711))
            faded=self.remap(loss,.32,.64,.423,1.13)
            pigment=self.mult(pigment,faded)
            ft=self.remap(loss,.335 if k!='Old lines' else .402,.39 if k!='Old lines' else .493,0.,1.)
            self.put(self.out,0,self.n('MixShader',{0:ft,1:self.n('BsdfTransparent').outputs[0],2:self.bs.outputs[0]}).outputs[0])
        self.b('Base Color',pigment)
        self.b('Specular IOR Level',self.mix(puddle,c(.139 if asphalt else .338),c(.485)))
        self.b('Roughness',self.mix(puddle,dry,c(.057)))
        self.b('Coat Weight',self.mix(puddle,c(.0 if asphalt else .064),c(.53)))
        self.b('Coat Roughness',self.mix(puddle,c(.376),c(.041)))
        self.b('Coat IOR',1.333)
        n=self.n('NormalMap',{'Strength':self.mix(puddle,c(1.16 if k=='Setts' else .86),c(.027)),'Color':nrm}).outputs[0]
        if asphalt:n=self.bump(chips,.0047,self.mix(puddle,c(1.),c(.0)),n)
        if asphalt or k.startswith('Flag') or k in ('Walk','Setts'):
            # Fading capillary rings in occasional water pockets. No independent plane to intersect shoes.
            xy=self.scale(self.pos,(1.,1.,.0001))
            cells=self.n('TexVoronoi',{'Vector':xy,'Scale':3.37},voronoi_dimensions='2D')
            density=self.n('SeparateColor',{0:cells.outputs['Color']}).outputs[1]
            radius=cells.outputs['Distance']
            envelope=self.mul(self.remap(radius,.056,.44,.89,0.),self.remap(density,.893,.936,0.,1.))
            rings=self.mul(envelope,self.math('SINE',self.mul(radius,57.)))
            n=self.bump(rings,.000278,self.mul(puddle,.931),n)
        waviness=self.bump(self.noise(3.7,detail=3),.0058,.64,n)
        self.b('Normal',waviness)
        self.b('Coat Normal',self.bump(self.noise(22,detail=2),.00039,.64,waviness))
        return True
    def apply(self):
        k=self.key
        if k in emission:
            if k in ('Soft','Honey','Office','Curtain glow','Lit'):
                # Muted fabric, illumination pooling near a lamp and interrupted by folds.
                w=self.noise(1.37,self.scale(self.pos,(1.,1.,.76)),detail=3.)
                bands=self.noise(10.,self.scale(self.pos,(1.,1.,.031)),detail=2.,warp=.18)
                variation=self.remap(self.noise(.217,detail=2.),.41,.69,.064,.792)
                intensity=self.mul(variation,self.mul(self.remap(w,.29,.75,.076,1.33),self.remap(bands,.33,.66,1.2,.35)))
                self.b('Base Color',self.mult(self.base,self.remap(w,.3,.68,.076,.369)))
                self.b('Emission Color',self.base);self.b('Emission Strength',self.mul(intensity,emission[k][1]))
                self.b('Coat Weight',.242);self.b('Coat Roughness',.107)
            else:
                self.b('Emission Color',self.base);self.b('Emission Strength',emission[k][1])
        elif k in cloth or k in {'Satchel','Brown bag','Backpack','Oiled boot','Dark leather','Laced boot','Vintage leather'}:
            fleck=self.noise(326.,detail=2.,warp=.03)
            iridescence=self.noise(6.2,detail=4.,warp=.08)
            tint=self.mult(self.base,self.remap(iridescence,.302,.708,.653,1.25))
            if k in ('Forest tartan','Green tartan'):
                u,v=self.n('SeparateXYZ',{0:self.pos}).outputs[0:2]
                w=self.n('SeparateXYZ',{0:self.pos}).outputs[2]
                for phase in (self.add(u,v),w):
                    phase=self.mul(phase,8.032)
                    p=self.math('FRACT',phase)
                    tint=self.mix(self.remap(p,.68,.695,.0,.52),tint,rgb('172131'))
                    line=self.math('ABSOLUTE',self.add(p,-.424))
                    tint=self.mix(self.remap(line,.017,.039,.537,.0),tint,rgb('9f7536'))
            self.b('Base Color',self.mult(tint,self.remap(fleck,.28,.69,.811,1.222)))
            self.b('Normal',self.bump(fleck,.00071,.434))
            if k in cloth:
                shell=k.startswith('Umbrella') or k in ('Red mac','Rubberised navy','Windshell','Waxed cotton','Black silk','Bottle silk','Dijon','Scarlet')
                self.b('Sheen Weight',.143 if shell else .31)
                self.b('Sheen Tint',self.base)
                self.b('Roughness',.451 if shell else .771)
                if shell:self.b('Coat Weight',.172);self.b('Coat Roughness',.354)
            else:self.b('Coat Weight',.137);self.b('Coat Roughness',.239)
        elif k in skin_tones:
            grain=self.noise(28.4,detail=4.,rough=.629)
            self.b('Base Color',self.mult(self.base,self.remap(grain,.228,.66,.782,1.19)))
            self.b('Specular IOR Level',.273)
        elif k.endswith(' hair'):
            self.b('Sheen Weight',.125);self.b('Sheen Tint',self.base)
            self.b('Normal',self.bump(self.noise(162.,detail=2.),.0015,.52))
        elif k in coachpaint:
            speck=self.noise(96.,detail=2.,rough=.53)
            film=self.noise(2.2,self.scale(self.pos,(1.4,1.4,.43)),detail=4.,rough=.69)
            self.b('Base Color',self.mult(self.base,self.remap(speck,.31,.67,.72,1.36)))
            self.b('Roughness',self.remap(film,.26,.69,.162,.36))
            self.b('Metallic',.53)
            self.b('Coat Weight',.801);self.b('Coat Roughness',.079)
            self.b('Coat Normal',self.bump(self.noise(1.43,detail=2.),.0024,.428))
        elif k in ['Windshield','Cab glass','Bus glass','Rear glass','Van glass']:
            self.b('Roughness',.063);self.b('Metallic',.371)
            self.b('Coat Weight',.539);self.b('Coat Roughness',.049)
            t=self.n('BsdfTransparent',{'Color':(.614,.721,.759,1.)})
            fres=self.n('Fresnel',{'IOR':1.57}).outputs[0]
            f=self.remap(fres,.0,1.,.334 if k in ('Windshield','Cab glass') else .706,.97)
            self.put(self.out,0,self.n('MixShader',{0:f,1:t.outputs[0],2:self.bs.outputs[0]}).outputs[0])
        elif k in ['Shop glass','Wet glass','Glass','Rail glass']:
            bs=self.n('BsdfTransparent')
            # A single sheet with an angle-dependent reflection and streaks.
            if k=='Shop glass':
                # Residual beads, wipe marks and vertical rain tracks on the old panes.
                track=self.noise(14.32,self.scale(self.pos,(2.1,2.1,.135)),detail=3.,rough=.65,warp=.28)
                bloom=self.noise(2.08,detail=4.,rough=.639)
                damp=self.add(self.mul(.46,bloom),self.mul(.54,track))
                self.b('Roughness',self.remap(damp,.386,.721,.046,.187))
                bs.inputs[0].default_value=(.912,.947,.944,1.)
            else:self.b('Roughness',.087)
            self.b('Metallic',.82);self.b('Base Color',(.64,.67,.68,1))
            self.b('Normal',self.bump(self.noise(1.8,detail=2),.008 if k=='Shop glass' else .012,.62))
            fres=self.n('Fresnel',{'IOR':1.51}).outputs[0]
            f=self.remap(fres,0.,1.,(.167 if k=='Shop glass' else .088),1.)
            mx=self.n('MixShader',{0:f,1:bs.outputs[0],2:self.bs.outputs[0]}).outputs[0]
            self.put(self.out,0,mx)
        elif k.startswith('Pane') or k in {'Skylight','Train glass','Mirror'}:
            self.b('Metallic',.24);self.b('Roughness',.192)
            self.b('Coat Weight',.37);self.b('Coat Roughness',.078)
            w=self.noise(.93,self.scale(self.pos,(3.6,3.6,1)),detail=2.,warp=.46)
            self.b('Normal',self.bump(w,.018,.76))
            self.b('Base Color',self.mult(self.base,self.remap(w,.32,.68,.46,1.29)))
        elif not self.paving() and not self.stone():
            if k in ('Iron','Iron dark','Iron green','Brass','Pipe','Cast','Gilt','Steel','Cover','Rust','Copper','Flashing','Leaded','Zinc','Lantern','Bark','Bronze','Patinated bronze','Rail','Tarnish'):
                worn=self.noise(6.6,detail=5,rough=.68)
                chip=self.remap(worn,.615,.718,0.,1.)
                self.b('Base Color',self.mix(chip,self.mult(self.base,self.remap(worn,.3,.62,.66,1.22)),rgb('67412c')))
                self.b('Roughness',self.remap(worn,.39,.69,.27,.69))
                self.b('Normal',self.bump(worn,.0035,.68))
            elif k in bowpaint:
                # Painted masonry. A dilute lime wash follows the joints beneath it. The exposed
                # undercoat is local to the broken edge of each flake, even in a close-up.
                uv=self.scale(self.uv,(.351,.351,1.))
                tooth=self.tex('seaworn_sandstone_brick','normal',uv)
                surface=self.n('NormalMap',{'Color':tooth,'Strength':.235}).outputs[0]
                rain=self.noise(2.4,self.scale(self.pos,(1.39,1.39,.211)),4.86,.67,.308)
                dust=self.noise(.716,detail=4.,rough=.603)
                fine=self.noise(53.1,detail=3.49,rough=.61,warp=.144)
                flake=self.add(self.mul(rain,.646),self.mul(fine,.354))
                chip=self.remap(flake,.652,.677,0.,1.)
                outer=self.remap(flake,.636,.664,0.,1.)
                dry=self.remap(dust,.269,.727,1.148,.719)
                tint=self.mult(self.base,self.mul(dry,self.remap(rain,.351,.679,1.138,.588)))
                under=self.mix(outer,tint,rgb('85786a'))
                self.b('Base Color',self.mix(chip,under,self.mult(rgb('62584a'),fine)))
                irregular=self.bump(self.math('SUBTRACT',1.,chip),.0024,.64,surface)
                self.b('Normal',self.bump(fine,.0019,.57,irregular))
                self.b('Roughness',self.remap(flake,.371,.689,.323,.661))
                self.b('Coat Weight',self.remap(rain,.34,.612,.217,.037))
                self.b('Coat Roughness',.277)
            elif k in ('Vermilion','Hub red'):
                timber=self.noise(4.72,self.scale(self.pos,(4.28,4.28,.381)),detail=4.,rough=.681)
                self.b('Base Color',self.mult(self.base,self.remap(timber,.32,.663,1.036,.857)))
                self.b('Normal',self.bump(timber,.0004,.57))
                self.b('Coat Weight',.133)
                self.b('Coat Roughness',.214)
            elif k in ('Wood','Wood B','Door','Sash','Sash B','Sash dark','Forest','Carmine','Cream','Peacock','Pine','White','Sash black','Claret','Oxblood','Prussian','Charcoal'):
                flake=self.noise(7.,self.scale(self.pos,(1.8,1.8,.41)),detail=5,rough=.59)
                self.b('Base Color',self.mult(self.base,self.remap(flake,.28,.696,1.27 if k=='Sash' else 1.14,.78 if k=='Sash' else .59)))
                self.b('Normal',self.bump(flake,.002,.6))
                self.b('Coat Weight',.13);self.b('Coat Roughness',.25)
            elif k in {'Leaves','Leaves A','Leaves B','Leaves C','Leaves D','Leaves E','Sycamore','Copperleaf','Russet leaf','Senescent','Fallen','Fallen B','Fallen C','Holly','Ivy','Lime','Heather','Fern','Spruce','Foliage'}:
                self.b('Base Color',self.mult(self.base,self.remap(self.noise(1.6),.28,.68,.57,1.78)))
                self.b('Sheen Weight',.051)
                # A small amount of transmission keeps clusters airy in the skylight.
                ff=self.n('BsdfTranslucent',{'Color':self.mult(self.base,c(1.48))})
                self.put(self.out,0,self.n('MixShader',{0:.228,1:self.bs.outputs[0],2:ff.outputs[0]}).outputs[0])
        self.tidy(self.out)
@lru_cache(None)
def material(k):
    if k not in chips:raise KeyError('Finish missing: '+k)
    h,r,m=chips[k]
    a=bpy.data.materials.new(k);a.diffuse_color=rgb(h)
    a.roughness=r;a.metallic=m;a.use_nodes=True
    if not FAST:Finish(a,k).apply()
    else:
        p=a.node_tree.nodes.get('Principled BSDF')
        p.inputs['Base Color'].default_value=rgb(h)
        p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=m
    return a
