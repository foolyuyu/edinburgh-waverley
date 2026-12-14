"""Copy just the optional panel, manual and launchers next to a delivered blend."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import argparse,shutil


def package(output,dest):
    root=Path(__file__).resolve().parent
    items={
        'Waverley.py':root/'Waverley.py',
        'Open-Waverley.command':root.parent/'tools/Open-Waverley.command',
        'Explore-Waverley.command':root/'Explore-Waverley.command',
        'Navigation.md':root/'README.md',
    }
    output.mkdir(parents=True,exist_ok=True);dest.mkdir(parents=True,exist_ok=True)
    archive=dest/'Navigation.zip'
    with ZipFile(archive,'w',compression=ZIP_DEFLATED) as z:
        for name,source in items.items():
            local=output/name
            if local.resolve()!=source.resolve():shutil.copyfile(source,local)
            mode=0o755 if name.endswith('.command') else 0o644
            local.chmod(mode)
            z.write(local,name)
    with ZipFile(archive)as z:
        assert z.testzip() is None and set(z.namelist())==set(items)
        for name,source in items.items():
            assert z.read(name)==source.read_bytes()
            if name.endswith('.command'):assert (z.getinfo(name).external_attr>>16)&0o111==0o111
    print(archive,archive.stat().st_size)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path);p.add_argument('dest',type=Path)
    args=p.parse_args();package(args.output,args.dest)
