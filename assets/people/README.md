# Portrait geometry

The two derived vertex tables in `hm08-details.npz` are taken from the head and hand of [MakeHuman hm08](https://github.com/makehumancommunity/makehuman/blob/master/makehuman/data/3dobjs/base.obj). The original file header records the release of this asset under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) in September 2020. The release names Data Collection AB, Joel Palmius and Jonas Hauquier. See also [MakeHuman's assets licence](https://github.com/makehumancommunity/makehuman/blob/master/LICENSE.md#c-the-license-for-the-bundled-assets).

`python tools/portrait.py path/to/base.obj` reproduces the tables. It verifies SHA-256 of the exact source before conversion. The rest of the mesh and the MakeHuman application are not needed to build the project.

The residents, poses, faces, hair, coats, umbrellas, accessories, garments and shoes are interpreted in the street generator. They do not depict identifiable visitors or derive their appearance from a photograph.
