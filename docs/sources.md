# Survey and provenance

## Horizontal control

© OpenStreetMap contributors. Map data under the [Open Database License 1.0](https://www.openstreetmap.org/copyright). The filtered, projected extract in `survey/plan.json` remains available under ODbL 1.0. The [API map extent](https://api.openstreetmap.org/api/0.6/map.json?bbox=-3.1961,55.9484,-3.1873,55.9534) includes Market Street, Waverley Bridge, the closes and the City Chambers. Only relevant geometry and selected map tags are retained. The extract is fixed to the build. Rerunning the web query retrieves newer data.

## Vertical control

Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Scottish Government, [Scottish Public Sector LiDAR Phase 5](https://remotesensingdata.gov.scot/data#/list), Fugro 2020–21. [NT2573, 4 returns per square metre nominal](https://srsp-open-data.s3-eu-west-2.amazonaws.com/lidar/phase-5/laz/27700/gridded/NT2573_4PPM_LAS_PHASE5.laz), EPSG:27700. The registered height grids in `survey/height.npz` record nearby median returns. One is a 1 m sample of class 2 and the other uses all classes at 0.5 m. Surface returns include trees and roofs. A bridge or a narrow stairway can be classified incorrectly. Road heights are fitted to the data along each alignment. Cornices and individual roof planes are interpreted from sections and photographs.

World origin at OSGB E 325702, N 673738, 60 m above datum. Local X points 14 degrees north of grid east. Local Y follows the bridge approximately northwards. Local Z points up. Grid transformation via [OSTN15](https://cdn.proj.org/uk_os_OSTN15_NTv2_OSGBtoETRS.tif) from Ordnance Survey. Contains OS data © Crown copyright and database right 2016.

To refresh the survey, place the three linked files in `raw/` named `centre.json`, `edin.laz`, and `uk_os_OSTN15_NTv2_OSGBtoETRS.tif`. Run `python tools/register.py raw` with pyproj, laspy, lazrs, numpy and scipy installed. The model builds directly from the registered files without this step.

## Observation

- [Google Maps](https://www.google.com/maps/@55.95125,-3.19118,18z) and [Google Earth](https://earth.google.com/web/@55.95055,-3.19118,65a,390d,35y,170h,55t,0r) for visual context, street hierarchy and overlapping silhouettes.
- [Waverley Bridge, March 2021](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=55.9513367,-3.1914973&heading=165&pitch=6&fov=70) and [Market Street, October 2025](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=55.9509381,-3.1912967&heading=163&pitch=30&fov=75). Dates refer to panoramas consulted. Default imagery can change.
- [Cockburn Street](https://en.wikipedia.org/wiki/Cockburn_Street,_Edinburgh) on the 1856 intervention in the medieval street pattern and the Peddie & Kinnear frontages.

The following photographs on Wikimedia Commons were used for visual comparison only. No photographic plates, Street View pixels or Google 3D meshes are in the build.

- [Soggy view over Waverley Bridge, Edinburgh - geograph.org.uk - 8381917.jpg](https://commons.wikimedia.org/wiki/File:Soggy_view_over_Waverley_Bridge%2C_Edinburgh_-_geograph.org.uk_-_8381917.jpg)
- [The view south from Waverley Bridge, Edinburgh - geograph.org.uk - 3576500.jpg](https://commons.wikimedia.org/wiki/File:The_view_south_from_Waverley_Bridge%2C_Edinburgh_-_geograph.org.uk_-_3576500.jpg)
- [Waverley Bridge from the City Chambers - geograph.org.uk - 2622600.jpg](https://commons.wikimedia.org/wiki/File:Waverley_Bridge_from_the_City_Chambers_-_geograph.org.uk_-_2622600.jpg)
- [Edinburgh, Waverley Bridge and Market Street roundabout, January 2007.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh%2C_Waverley_Bridge_and_Market_Street_roundabout%2C_January_2007.jpg)
- [Cockburns Hotel at the foot of Cockburn Street, by Peddie & Kinnear.jpg](https://commons.wikimedia.org/wiki/File:Cockburns_Hotel_at_the_foot_of_Cockburn_Street%2C_by_Peddie_%26_Kinnear.jpg)
- [Former Cockburn Hotel - geograph.org.uk - 5563367.jpg](https://commons.wikimedia.org/wiki/File:Former_Cockburn_Hotel_-_geograph.org.uk_-_5563367.jpg)
- [The Doric and The Hebrides - geograph.org.uk - 1896771.jpg](https://commons.wikimedia.org/wiki/File:The_Doric_and_The_Hebrides_-_geograph.org.uk_-_1896771.jpg)
- [The southern entrance to Waverley Station - geograph.org.uk - 5129511.jpg](https://commons.wikimedia.org/wiki/File:The_southern_entrance_to_Waverley_Station_-_geograph.org.uk_-_5129511.jpg)
- [Edinburgh, westward view from North Bridge along south side of Waverley Station, 2006 - geograph.org.uk - 4842547.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh%2C_westward_view_from_North_Bridge_along_south_side_of_Waverley_Station%2C_2006_-_geograph.org.uk_-_4842547.jpg)
- [Edinburgh City Chambers from Cockburn Street.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_City_Chambers_from_Cockburn_Street.jpg)
- [Back of the City Chambers above Waverley Bridge - geograph.org.uk - 1944325.jpg](https://commons.wikimedia.org/wiki/File:Back_of_the_City_Chambers_above_Waverley_Bridge_-_geograph.org.uk_-_1944325.jpg)
- [Back of the City Chambers from Waverley Station ramp - geograph.org.uk - 1944337.jpg](https://commons.wikimedia.org/wiki/File:Back_of_the_City_Chambers_from_Waverley_Station_ramp_-_geograph.org.uk_-_1944337.jpg)
- [Back of the City Chambers, Cockburn Street - geograph.org.uk - 2147429.jpg](https://commons.wikimedia.org/wiki/File:Back_of_the_City_Chambers%2C_Cockburn_Street_-_geograph.org.uk_-_2147429.jpg)
- [Steps in Warriston Close, Cockburn Street - geograph.org.uk - 2126005.jpg](https://commons.wikimedia.org/wiki/File:Steps_in_Warriston_Close%2C_Cockburn_Street_-_geograph.org.uk_-_2126005.jpg)
- [View from Warriston Close - geograph.org.uk - 2378905.jpg](https://commons.wikimedia.org/wiki/File:View_from_Warriston_Close_-_geograph.org.uk_-_2378905.jpg)
- [Warriston Close, Cockburn Street - geograph.org.uk - 2479313.jpg](https://commons.wikimedia.org/wiki/File:Warriston_Close%2C_Cockburn_Street_-_geograph.org.uk_-_2479313.jpg)
- [Cockburn Street tenements - geograph.org.uk - 2176502.jpg](https://commons.wikimedia.org/wiki/File:Cockburn_Street_tenements_-_geograph.org.uk_-_2176502.jpg)
- [Cockburn Street, Edinburgh - 13 May 2026.jpg](https://commons.wikimedia.org/wiki/File:Cockburn_Street%2C_Edinburgh_-_13_May_2026.jpg)
- [Narrow building between Cockburn Street and Fleshmarket Close - geograph.org.uk - 1470426.jpg](https://commons.wikimedia.org/wiki/File:Narrow_building_between_Cockburn_Street_and_Fleshmarket_Close_-_geograph.org.uk_-_1470426.jpg)
- [South side of Cockburn Street from Old Stamp Office Close - geograph.org.uk - 2146380.jpg](https://commons.wikimedia.org/wiki/File:South_side_of_Cockburn_Street_from_Old_Stamp_Office_Close_-_geograph.org.uk_-_2146380.jpg)

## Surface library

Environment lighting and surface scans come from [Poly Haven](https://polyhaven.com/license) under CC0. The unmodified images are named for their sources, with meter calibration and procedural weathering in the Blender shading trees. The API manifest in `assets/library.json` records original download URLs and digests, including candidates considered during look development. Run `python tools/credits.py` to check the locally available files.

Fonts are redistributed under the SIL Open Font License 1.1. The licenses are included in `assets/fonts`. Lettering uses [EB Garamond](https://github.com/google/fonts/tree/main/ofl/ebgaramond), [Oswald](https://github.com/google/fonts/tree/main/ofl/oswald), and [Inter](https://github.com/google/fonts/tree/main/ofl/inter).

## Northern context

The north-facing views include a second [OpenStreetMap extract](https://api.openstreetmap.org/api/0.6/map.json?bbox=-3.197,55.9522,-3.1868,55.9553) continuing north of the railway to Princes Street. The resulting frozen footprints in `survey/context.json` are also © OpenStreetMap contributors, ODbL 1.0. Save the second download as `raw/north.json`, then run `python tools/context.py raw` after registering the main survey. Negative identifiers in this file denote relation outers. The buildings outside the dense elevation survey use estimated levels.
