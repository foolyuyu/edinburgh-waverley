"""Optional publication fonts. Subset the two OFL variable fonts to the book's glyphs."""
from pathlib import Path
from hashlib import sha256
import sys, argparse
from fontTools.ttLib import TTFont
from fontTools.subset import Subsetter,Options
from fontTools.varLib.instancer import instantiateVariableFont
ROOT=Path(__file__).resolve().parents[1]
INPUTS={
 'Sans':('a3041811a78c361b1de50f953c805e0244951c21c5bd412f7232ef0d899af0da',420),
 'Serif':('050080d9255a86808f2945bffac582b31ef32bc36411ce29563b4961670c66f9',565),
}

def build(folder):
    texts=''.join(p.read_text()for p in [ROOT/'atlas/stations.json',ROOT/'book/guide.py',ROOT/'docs/in_file.txt'])
    chars={ord(c) for c in texts if c.isprintable()}|set(range(32,127))
    for name,(digest,weight) in INPUTS.items():
        path=folder/(name+'.ttf')
        assert sha256(path.read_bytes()).hexdigest()==digest,path
        font=TTFont(path)
        opt=Options();opt.layout_features=[];opt.hinting=False
        part=Subsetter(options=opt);part.populate(unicodes=chars);part.subset(font)
        instantiateVariableFont(font,{'wght':weight},inplace=True,updateFontNames=False)
        dest=ROOT/'book'/('Edin'+name+'.ttf')
        font.save(dest)
        licence='\n'.join(x.rstrip() for x in (folder/(name+'.txt')).read_text().splitlines())+'\n'
        (dest.parent/('Edin'+name+'-OFL.txt')).write_text(licence)
        print(dest.name,len(chars),dest.stat().st_size)
if __name__=='__main__':build(Path(sys.argv[1]))
