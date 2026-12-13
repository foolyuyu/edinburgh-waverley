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

## The horizon

The long views behind North Bridge and the Mound use two additional extracts, [east](https://api.openstreetmap.org/api/0.6/map.json?bbox=-3.188,55.9479,-3.183,55.9538) and [west](https://api.openstreetmap.org/api/0.6/map.json?bbox=-3.2016,55.9479,-3.1954,55.9534), © OpenStreetMap contributors, ODbL 1.0. The reduced outer footprint data are in `survey/wings.json`. The wider terrain and roof return sampling includes [NT2574](https://srsp-open-data.s3-eu-west-2.amazonaws.com/lidar/phase-5/laz/27700/gridded/NT2574_4PPM_LAS_PHASE5.laz), [NT2673](https://srsp-open-data.s3-eu-west-2.amazonaws.com/lidar/phase-5/laz/27700/gridded/NT2673_4PPM_LAS_PHASE5.laz) and [NT2674](https://srsp-open-data.s3-eu-west-2.amazonaws.com/lidar/phase-5/laz/27700/gridded/NT2674_4PPM_LAS_PHASE5.laz), same OGL and attribution as NT2573. To repeat this preprocessing, save as east.json, west.json, NT2574.laz, NT2673.laz and NT2674.laz in the raw folder. Run `python tools/horizon.py raw` after the first two survey tools. This outer ring is for distant silhouettes and has no detailed street circulation.

These additional Commons studies informed the side and reverse views, including the contemporary parts of Market Street, the church's cross-shaped roof and the different levels of the bridges. They are visual references only.

- [File:Edinburgh Waverley Railway Station inc Market Street entrance from North Bridge.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_Waverley_Railway_Station_inc_Market_Street_entrance_from_North_Bridge.jpg)
- [File:Market St and North Bridge - geograph.org.uk - 2301105.jpg](https://commons.wikimedia.org/wiki/File:Market_St_and_North_Bridge_-_geograph.org.uk_-_2301105.jpg)
- [File:Market Street Hotel, Edinburgh - geograph.org.uk - 6114084.jpg](https://commons.wikimedia.org/wiki/File:Market_Street_Hotel%2C_Edinburgh_-_geograph.org.uk_-_6114084.jpg)
- [File:Edinburgh, Waverley Station, Balmoral Hotel, Calton Hill, 2 September 2003.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh%2C_Waverley_Station%2C_Balmoral_Hotel%2C_Calton_Hill%2C_2_September_2003.jpg)
- [File:City Art Centre Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:City_Art_Centre_Edinburgh.jpg)
- [File:00 103 0325 Balmoral Hotel, Edinburgh, Schottland.jpg](https://commons.wikimedia.org/wiki/File:00_103_0325_Balmoral_Hotel%2C_Edinburgh%2C_Schottland.jpg)
- [File:Old Town skyline with New College towers from Princes Street Gardens, Edinburgh (2026-11-09, LDLT1380).jpg](https://commons.wikimedia.org/wiki/File:Old_Town_skyline_with_New_College_towers_from_Princes_Street_Gardens%2C_Edinburgh_%282026-11-09%2C_LDLT1380%29.jpg)
- [File:North Bridge over Waverley Station - geograph.org.uk - 2306167.jpg](https://commons.wikimedia.org/wiki/File:North_Bridge_over_Waverley_Station_-_geograph.org.uk_-_2306167.jpg)
- [File:Az Óváros a Scott-emlékműből (The Old Town from the Scott Monument) - panoramio.jpg](https://commons.wikimedia.org/wiki/File:Az_%C3%93v%C3%A1ros_a_Scott-eml%C3%A9km%C5%B1b%C5%91l_%28The_Old_Town_from_the_Scott_Monument%29_-_panoramio.jpg)
- [File:Detail of the Scott Monument - geograph.org.uk - 739316.jpg](https://commons.wikimedia.org/wiki/File:Detail_of_the_Scott_Monument_-_geograph.org.uk_-_739316.jpg)
- [File:'The Scotsman' hotel, North Bridge, Edinburgh - geograph.org.uk - 3503585.jpg](https://commons.wikimedia.org/wiki/File:%27The_Scotsman%27_hotel%2C_North_Bridge%2C_Edinburgh_-_geograph.org.uk_-_3503585.jpg)
- [File:Bank of Scotland Headquarter.jpg](https://commons.wikimedia.org/wiki/File:Bank_of_Scotland_Headquarter.jpg)
- [File:Balmoral Hotel and North Bridge, Edinburgh - geograph.org.uk - 2819940.jpg](https://commons.wikimedia.org/wiki/File:Balmoral_Hotel_and_North_Bridge%2C_Edinburgh_-_geograph.org.uk_-_2819940.jpg)
- [File:Edinburgh castle (49736351737).jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_castle_%2849736351737%29.jpg)
- [File:Calton Hill & Waverley station, Edinburgh (34121836044).jpg](https://commons.wikimedia.org/wiki/File:Calton_Hill_%26_Waverley_station%2C_Edinburgh_%2834121836044%29.jpg)
- [File:St Giles Cathedral - 01.jpg](https://commons.wikimedia.org/wiki/File:St_Giles_Cathedral_-_01.jpg)
- [File:St Giles' Cathedral - aerial - 2025-04-19 04.jpg](https://commons.wikimedia.org/wiki/File:St_Giles%27_Cathedral_-_aerial_-_2025-04-19_04.jpg)
- [File:St Giles Cathedral - 04.jpg](https://commons.wikimedia.org/wiki/File:St_Giles_Cathedral_-_04.jpg)


## The north approach

The bridge camera has no survey-grade exterior orientation. A robust least-squares fit of the crown, pavilion, spires, public telephone, lamp columns and street level in the rainy southward photograph gives a camera near local (3.31, 162.65) at about 1.55 m eye height with a 52.85 mm rectilinear lens on a 36 mm gate. This estimates a viewpoint from the available public photograph. Construction dates and apparatus in the comparative views differ. The model keeps modern pedestrian build-outs, the telephone, the station pub and the historic filigree lamps together as a single interpretation.

- [Crowds of people in Edinburgh - geograph.org.uk - 3570807.jpg](https://commons.wikimedia.org/wiki/File:Crowds_of_people_in_Edinburgh_-_geograph.org.uk_-_3570807.jpg)
- [Jimmy Chung's Restaurant - geograph.org.uk - 2479301.jpg](https://commons.wikimedia.org/wiki/File:Jimmy_Chung%27s_Restaurant_-_geograph.org.uk_-_2479301.jpg)
- [Saturday afternoon in Edinburgh (50151278758).jpg](https://commons.wikimedia.org/wiki/File:Saturday_afternoon_in_Edinburgh_%2850151278758%29.jpg)
- [Saturday afternoon in Edinburgh (50151278903).jpg](https://commons.wikimedia.org/wiki/File:Saturday_afternoon_in_Edinburgh_%2850151278903%29.jpg)
- [Steps at Waverley Bridge - geograph.org.uk - 982387.jpg](https://commons.wikimedia.org/wiki/File:Steps_at_Waverley_Bridge_-_geograph.org.uk_-_982387.jpg)
- [The Streets of Edinburgh (50152051517).jpg](https://commons.wikimedia.org/wiki/File:The_Streets_of_Edinburgh_%2850152051517%29.jpg)
- [Waverley Bridge - geograph.org.uk - 6312059.jpg](https://commons.wikimedia.org/wiki/File:Waverley_Bridge_-_geograph.org.uk_-_6312059.jpg)
- [Waverley Bridge, Edinburgh - geograph.org.uk - 7085894.jpg](https://commons.wikimedia.org/wiki/File:Waverley_Bridge%2C_Edinburgh_-_geograph.org.uk_-_7085894.jpg)
- [Waverley Bridge.jpg](https://commons.wikimedia.org/wiki/File:Waverley_Bridge.jpg)

## Street life

Two small sets of portrait and hand geometry use the CC0 MakeHuman hm08 mesh. The [asset note and provenance](../assets/people/README.md) includes links to the source and its grant. The ensemble is fictional. The cars and buses are purpose-built approximations with illustrative registrations and destination signs. The rolling stock illustrates rail activity and does not reconstruct a particular service or timetable.


## The closes and the west-facing railway

The small relief signs, the iron rails and the light behind the arches were studied separately. The carved doors in the pend are an interpretation of the inscriptions visible in the photographs. The pubs, goods, timetables and passengers are illustrative. The Mound portal widths are set off the four rail alignments. The west wall and the colonnade beyond it were studied from within the station.

- [16th century doorway, Advocates Close.jpg](https://commons.wikimedia.org/wiki/File:16th_century_doorway%2C_Advocates_Close.jpg)
- [2-8 Advocate's Close, 357 High Street, Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:2-8_Advocate%27s_Close%2C_357_High_Street%2C_Edinburgh.jpg)
- [Advocate's Close - geograph.org.uk - 3678637.jpg](https://commons.wikimedia.org/wiki/File:Advocate%27s_Close_-_geograph.org.uk_-_3678637.jpg)
- [Advocate's Close doorways - geograph.org.uk - 1338550.jpg](https://commons.wikimedia.org/wiki/File:Advocate%27s_Close_doorways_-_geograph.org.uk_-_1338550.jpg)
- [Advocate's Close lintels - geograph.org.uk - 1338562.jpg](https://commons.wikimedia.org/wiki/File:Advocate%27s_Close_lintels_-_geograph.org.uk_-_1338562.jpg)
- [Advocate's Close off the High Street - geograph.org.uk - 3397660.jpg](https://commons.wikimedia.org/wiki/File:Advocate%27s_Close_off_the_High_Street_-_geograph.org.uk_-_3397660.jpg)
- [Advocate's Close, Market St - geograph.org.uk - 2479311.jpg](https://commons.wikimedia.org/wiki/File:Advocate%27s_Close%2C_Market_St_-_geograph.org.uk_-_2479311.jpg)
- [Advocate's Close, September 2025.jpg](https://commons.wikimedia.org/wiki/File:Advocate%27s_Close%2C_September_2025.jpg)
- [Advocates Close, Edinburgh - geograph.org.uk - 506170.jpg](https://commons.wikimedia.org/wiki/File:Advocates_Close%2C_Edinburgh_-_geograph.org.uk_-_506170.jpg)
- [Doorway in Advocate's Close - geograph.org.uk - 2126058.jpg](https://commons.wikimedia.org/wiki/File:Doorway_in_Advocate%27s_Close_-_geograph.org.uk_-_2126058.jpg)
- [Edinburgh 026.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_026.jpg)
- [Steps to Advocate's Close, Cockburn Street - geograph.org.uk - 2125987.jpg](https://commons.wikimedia.org/wiki/File:Steps_to_Advocate%27s_Close%2C_Cockburn_Street_-_geograph.org.uk_-_2125987.jpg)
- [UK - Edinburgh (30169986980).jpg](https://commons.wikimedia.org/wiki/File:UK_-_Edinburgh_%2830169986980%29.jpg)
- [A shwama shop, Fleshmarket Close - geograph.org.uk - 4570494.jpg](https://commons.wikimedia.org/wiki/File:A_shwama_shop%2C_Fleshmarket_Close_-_geograph.org.uk_-_4570494.jpg)
- [Edinburgh, ghost-sign, Fleshmarket Close - geograph.org.uk - 3147331.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh%2C_ghost-sign%2C_Fleshmarket_Close_-_geograph.org.uk_-_3147331.jpg)
- [Fleshmarket Close - geograph.org.uk - 2258854.jpg](https://commons.wikimedia.org/wiki/File:Fleshmarket_Close_-_geograph.org.uk_-_2258854.jpg)
- [Fleshmarket Close - geograph.org.uk - 2301111.jpg](https://commons.wikimedia.org/wiki/File:Fleshmarket_Close_-_geograph.org.uk_-_2301111.jpg)
- [Fleshmarket Close - geograph.org.uk - 3970447.jpg](https://commons.wikimedia.org/wiki/File:Fleshmarket_Close_-_geograph.org.uk_-_3970447.jpg)
- [Fleshmarket Close - geograph.org.uk - 4811872.jpg](https://commons.wikimedia.org/wiki/File:Fleshmarket_Close_-_geograph.org.uk_-_4811872.jpg)
- [Fleshmarket Close - geograph.org.uk - 5129514.jpg](https://commons.wikimedia.org/wiki/File:Fleshmarket_Close_-_geograph.org.uk_-_5129514.jpg)
- [Fleshmarket Close from Cockburn St - geograph.org.uk - 2301113.jpg](https://commons.wikimedia.org/wiki/File:Fleshmarket_Close_from_Cockburn_St_-_geograph.org.uk_-_2301113.jpg)
- [Fleshmarket Close off Cockburn St - geograph.org.uk - 2301116.jpg](https://commons.wikimedia.org/wiki/File:Fleshmarket_Close_off_Cockburn_St_-_geograph.org.uk_-_2301116.jpg)
- [Fleshmarket Close, Cockburn Street - geograph.org.uk - 2176504.jpg](https://commons.wikimedia.org/wiki/File:Fleshmarket_Close%2C_Cockburn_Street_-_geograph.org.uk_-_2176504.jpg)
- [Fleshmarket Close, Cockburn Street Edinburgh - geograph.org.uk - 8237613.jpg](https://commons.wikimedia.org/wiki/File:Fleshmarket_Close%2C_Cockburn_Street_Edinburgh_-_geograph.org.uk_-_8237613.jpg)
- [Fleshmarket Close, Edinburgh - at corner of Cockburn Street.jpg](https://commons.wikimedia.org/wiki/File:Fleshmarket_Close%2C_Edinburgh_-_at_corner_of_Cockburn_Street.jpg)
- [Fleshmarket Close, Edinburgh - geograph.org.uk - 5882023.jpg](https://commons.wikimedia.org/wiki/File:Fleshmarket_Close%2C_Edinburgh_-_geograph.org.uk_-_5882023.jpg)
- [Fleshmarket Close, Edinburgh - geograph.org.uk - 7467346.jpg](https://commons.wikimedia.org/wiki/File:Fleshmarket_Close%2C_Edinburgh_-_geograph.org.uk_-_7467346.jpg)
- [Fleshmarket Close, Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:Fleshmarket_Close%2C_Edinburgh.jpg)
- [A view west from Edinburgh Waverley Railway Station - geograph.org.uk - 8109280.jpg](https://commons.wikimedia.org/wiki/File:A_view_west_from_Edinburgh_Waverley_Railway_Station_-_geograph.org.uk_-_8109280.jpg)
- [A view west from Edinburgh Waverley Railway Station - geograph.org.uk - 8109283.jpg](https://commons.wikimedia.org/wiki/File:A_view_west_from_Edinburgh_Waverley_Railway_Station_-_geograph.org.uk_-_8109283.jpg)
- [Tunnels under the National Galleries of Scotland - geograph.org.uk - 7564968.jpg](https://commons.wikimedia.org/wiki/File:Tunnels_under_the_National_Galleries_of_Scotland_-_geograph.org.uk_-_7564968.jpg)
- [View to west end of Waverley Station from the National Gallery - geograph.org.uk - 7704926.jpg](https://commons.wikimedia.org/wiki/File:View_to_west_end_of_Waverley_Station_from_the_National_Gallery_-_geograph.org.uk_-_7704926.jpg)
- [Waverley Station from the west - geograph.org.uk - 7628824.jpg](https://commons.wikimedia.org/wiki/File:Waverley_Station_from_the_west_-_geograph.org.uk_-_7628824.jpg)


## Across Princes Street

The oculus surrounds, roof walks, sash divisions and return elevations were checked against the City Chambers photographs above. The north end of the bridge is informed by these additional studies. Waverley Gate, General Register House, the retail units, tram, bus stops, and displays are interpretations across several dates.

- [Former General Post Office, Waterloo Place - geograph.org.uk - 2400337.jpg](https://commons.wikimedia.org/wiki/File:Former_General_Post_Office%2C_Waterloo_Place_-_geograph.org.uk_-_2400337.jpg)
- [Junction of Princes Street and Leith Street - geograph.org.uk - 5093840.jpg](https://commons.wikimedia.org/wiki/File:Junction_of_Princes_Street_and_Leith_Street_-_geograph.org.uk_-_5093840.jpg)
- [Edinburgh, 47, 48, 49, 50, 51, 52 Princes Street, Jenners 03.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh%2C_47%2C_48%2C_49%2C_50%2C_51%2C_52_Princes_Street%2C_Jenners_03.jpg)
- [Edinburgh, 47, 48, 49, 50, 51, 52 Princes Street, Jenners.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh%2C_47%2C_48%2C_49%2C_50%2C_51%2C_52_Princes_Street%2C_Jenners.jpg)
- [Gutting Jenner's - geograph.org.uk - 7091579.jpg](https://commons.wikimedia.org/wiki/File:Gutting_Jenner%27s_-_geograph.org.uk_-_7091579.jpg)
- [Princes Street, Edinburgh, Nov 2013 (10924794383).jpg](https://commons.wikimedia.org/wiki/File:Princes_Street%2C_Edinburgh%2C_Nov_2013_%2810924794383%29.jpg)
- [Waverley Escalators - geograph.org.uk - 7576833.jpg](https://commons.wikimedia.org/wiki/File:Waverley_Escalators_-_geograph.org.uk_-_7576833.jpg)
- [Waverley Steps - geograph.org.uk - 2946037.jpg](https://commons.wikimedia.org/wiki/File:Waverley_Steps_-_geograph.org.uk_-_2946037.jpg)
- [Duke of Wellington monument at the east end of Princes Street in Edinburgh (geograph 3576495).jpg](https://commons.wikimedia.org/wiki/File:Duke_of_Wellington_monument_at_the_east_end_of_Princes_Street_in_Edinburgh_%28geograph_3576495%29.jpg)
- [Edinburgh , Princes Street - geograph.org.uk - 6656575.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_%2C_Princes_Street_-_geograph.org.uk_-_6656575.jpg)
- [Edinburgh - Edinburgh, Princes Street, General Register House - 20140421203539.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_-_Edinburgh%2C_Princes_Street%2C_General_Register_House_-_20140421203539.jpg)
- [Register House, Princes Street (geograph 2592442).jpg](https://commons.wikimedia.org/wiki/File:Register_House%2C_Princes_Street_%28geograph_2592442%29.jpg)
- [North Bridge from the Wellington statue - geograph.org.uk - 1353678.jpg](https://commons.wikimedia.org/wiki/File:North_Bridge_from_the_Wellington_statue_-_geograph.org.uk_-_1353678.jpg)
- [A7 crossroads in Old Edinburgh - geograph.org.uk - 3175306.jpg](https://commons.wikimedia.org/wiki/File:A7_crossroads_in_Old_Edinburgh_-_geograph.org.uk_-_3175306.jpg)
- [Balmoralhotel-Northbridge.jpg](https://commons.wikimedia.org/wiki/File:Balmoralhotel-Northbridge.jpg)
- [10-15 Princes Street - geograph.org.uk - 3222878.jpg](https://commons.wikimedia.org/wiki/File:10-15_Princes_Street_-_geograph.org.uk_-_3222878.jpg)
- [A Princes street (The Princes Street) - panoramio.jpg](https://commons.wikimedia.org/wiki/File:A_Princes_street_%28The_Princes_Street%29_-_panoramio.jpg)
- [Architect-designed bus shelter on Princes Street - geograph.org.uk - 4615259.jpg](https://commons.wikimedia.org/wiki/File:Architect-designed_bus_shelter_on_Princes_Street_-_geograph.org.uk_-_4615259.jpg)
- [Calton Hill & Balmoral Hotel from Princes Street EDINBURGH - panoramio.jpg](https://commons.wikimedia.org/wiki/File:Calton_Hill_%26_Balmoral_Hotel_from_Princes_Street_EDINBURGH_-_panoramio.jpg)
- [Closed shops and empty pavements, Princes Street - geograph.org.uk - 6792779.jpg](https://commons.wikimedia.org/wiki/File:Closed_shops_and_empty_pavements%2C_Princes_Street_-_geograph.org.uk_-_6792779.jpg)
- [Contrasting commercial buildings on Princes Street - geograph.org.uk - 8383935.jpg](https://commons.wikimedia.org/wiki/File:Contrasting_commercial_buildings_on_Princes_Street_-_geograph.org.uk_-_8383935.jpg)
- [East end of Princes Street, Edinburgh - geograph.org.uk - 5417316.jpg](https://commons.wikimedia.org/wiki/File:East_end_of_Princes_Street%2C_Edinburgh_-_geograph.org.uk_-_5417316.jpg)
- [Edinburgh , Princes Street - geograph.org.uk - 4959185.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_%2C_Princes_Street_-_geograph.org.uk_-_4959185.jpg)
- [Edinburgh Princes Street (48890479821).jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_Princes_Street_%2848890479821%29.jpg)
- [Edinburgh – Princes Street - panoramio.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_%E2%80%93_Princes_Street_-_panoramio.jpg)
- [Edinburgh, Princes Street - geograph.org.uk - 6232475.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh%2C_Princes_Street_-_geograph.org.uk_-_6232475.jpg)
- [Edinburgh- Princes Street - 51231102498.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh-_Princes_Street_-_51231102498.jpg)


## At the ends of the walk

These visual studies informed the west return of Parliament Square, the rusticated openings of Lothian Chambers and views below North Bridge.

- [Consulat Général France Édimbourg 1.jpg](https://commons.wikimedia.org/wiki/File:Consulat_G%C3%A9n%C3%A9ral_France_%C3%89dimbourg_1.jpg)
- [Consulat Général France Édimbourg 2.jpg](https://commons.wikimedia.org/wiki/File:Consulat_G%C3%A9n%C3%A9ral_France_%C3%89dimbourg_2.jpg)
- [Consulat Général France Édimbourg 5.jpg](https://commons.wikimedia.org/wiki/File:Consulat_G%C3%A9n%C3%A9ral_France_%C3%89dimbourg_5.jpg)
- [Consulate General of France, Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:Consulate_General_of_France%2C_Edinburgh.jpg)
- [Edinburgh - Edinburgh, George Iv Bridge, Midlothian County Buildings - 20140421003609.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_-_Edinburgh%2C_George_Iv_Bridge%2C_Midlothian_County_Buildings_-_20140421003609.jpg)
- [Edinburgh img 3136 (3657398607).jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_img_3136_%283657398607%29.jpg)
- [Colonnade, Parliament Square - geograph.org.uk - 2396841.jpg](https://commons.wikimedia.org/wiki/File:Colonnade%2C_Parliament_Square_-_geograph.org.uk_-_2396841.jpg)
- [Court of Session - geograph.org.uk - 7047376.jpg](https://commons.wikimedia.org/wiki/File:Court_of_Session_-_geograph.org.uk_-_7047376.jpg)
- [High Court Of Justiciary And Court Of Session, Edinburgh 2.jpg](https://commons.wikimedia.org/wiki/File:High_Court_Of_Justiciary_And_Court_Of_Session%2C_Edinburgh_2.jpg)
- [Law Courts entrance, Parliament Square.JPG](https://commons.wikimedia.org/wiki/File:Law_Courts_entrance%2C_Parliament_Square.JPG)
- [Buildings along Market Street, Edinburgh, 06.08.2015.jpg](https://commons.wikimedia.org/wiki/File:Buildings_along_Market_Street%2C_Edinburgh%2C_06.08.2015.jpg)
- [East Market Street - geograph.org.uk - 5138998.jpg](https://commons.wikimedia.org/wiki/File:East_Market_Street_-_geograph.org.uk_-_5138998.jpg)
- [Edinburgh , Market Street - geograph.org.uk - 4960054.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_%2C_Market_Street_-_geograph.org.uk_-_4960054.jpg)
- [Hotel and restaurant, Market Street - geograph.org.uk - 5549930.jpg](https://commons.wikimedia.org/wiki/File:Hotel_and_restaurant%2C_Market_Street_-_geograph.org.uk_-_5549930.jpg)
- [Market Street - geograph.org.uk - 4086106.jpg](https://commons.wikimedia.org/wiki/File:Market_Street_-_geograph.org.uk_-_4086106.jpg)
- [Market Street - geograph.org.uk - 8236676.jpg](https://commons.wikimedia.org/wiki/File:Market_Street_-_geograph.org.uk_-_8236676.jpg)


## The courtyard of the former Royal Exchange

Street and courtyard views used to check the seven arches and the relative heights of High Street and the inner court, stone balusters, fanlights, giant order and equestrian group.

- [Ayuntamiento - panoramio (10).jpg](https://commons.wikimedia.org/wiki/File:Ayuntamiento_-_panoramio_%2810%29.jpg)
- [British and Scottish flags at Edinburgh City Chambers.jpg](https://commons.wikimedia.org/wiki/File:British_and_Scottish_flags_at_Edinburgh_City_Chambers.jpg)
- [City Chambers - geograph.org.uk - 233195.jpg](https://commons.wikimedia.org/wiki/File:City_Chambers_-_geograph.org.uk_-_233195.jpg)
- [City Chambers courtyard, Edinburgh - geograph.org.uk - 5995775.jpg](https://commons.wikimedia.org/wiki/File:City_Chambers_courtyard%2C_Edinburgh_-_geograph.org.uk_-_5995775.jpg)
- [City Chambers Courtyard, High Street, Edinburgh - geograph.org.uk - 4579116.jpg](https://commons.wikimedia.org/wiki/File:City_Chambers_Courtyard%2C_High_Street%2C_Edinburgh_-_geograph.org.uk_-_4579116.jpg)
- [City Chambers Édimbourg 1.jpg](https://commons.wikimedia.org/wiki/File:City_Chambers_%C3%89dimbourg_1.jpg)
- [City Chambers Édimbourg 2.jpg](https://commons.wikimedia.org/wiki/File:City_Chambers_%C3%89dimbourg_2.jpg)
- [City Chambers Édimbourg 3.jpg](https://commons.wikimedia.org/wiki/File:City_Chambers_%C3%89dimbourg_3.jpg)
- [City Chambers Édimbourg 4.jpg](https://commons.wikimedia.org/wiki/File:City_Chambers_%C3%89dimbourg_4.jpg)
- [City Chambers Édimbourg 5.jpg](https://commons.wikimedia.org/wiki/File:City_Chambers_%C3%89dimbourg_5.jpg)
- [City Chambers, High Street - geograph.org.uk - 1339886.jpg](https://commons.wikimedia.org/wiki/File:City_Chambers%2C_High_Street_-_geograph.org.uk_-_1339886.jpg)
- [City Chambers, Royal Mile - geograph.org.uk - 2050275.jpg](https://commons.wikimedia.org/wiki/File:City_Chambers%2C_Royal_Mile_-_geograph.org.uk_-_2050275.jpg)


## Market Street, north side

These references informed the treatment of the stone arched bays, local travel posters, glazing and station entrance on the railway side of the street.

- [Fruitmarket - geograph.org.uk - 3015907.jpg](https://commons.wikimedia.org/wiki/File:Fruitmarket_-_geograph.org.uk_-_3015907.jpg)
- [Market St and North Bridge - geograph.org.uk - 2301105.jpg](https://commons.wikimedia.org/wiki/File:Market_St_and_North_Bridge_-_geograph.org.uk_-_2301105.jpg)
- [Market Street - geograph.org.uk - 6230580.jpg](https://commons.wikimedia.org/wiki/File:Market_Street_-_geograph.org.uk_-_6230580.jpg)
- [Market Street - geograph.org.uk - 6311990.jpg](https://commons.wikimedia.org/wiki/File:Market_Street_-_geograph.org.uk_-_6311990.jpg)
- [Market Street entrance to Waverley Station - geograph.org.uk - 2481681.jpg](https://commons.wikimedia.org/wiki/File:Market_Street_entrance_to_Waverley_Station_-_geograph.org.uk_-_2481681.jpg)
- [Market Street, Edinburgh - geograph.org.uk - 2475566.jpg](https://commons.wikimedia.org/wiki/File:Market_Street%2C_Edinburgh_-_geograph.org.uk_-_2475566.jpg)

## The double street and western closes

A fifth [OpenStreetMap extract](https://api.openstreetmap.org/api/0.6/map.json?bbox=-3.1999,55.9469,-3.1906,55.9506) extends the registered street network to the West Bow and supplements the original footprint outlines with the upper paths, the named passages and the counts of risers on the connecting stair. The projected, filtered data in `survey/bow.json` are © OpenStreetMap contributors under ODbL 1.0. To prepare this local survey again, save the response as `raw/bow.json`, then run `python tools/bow.py raw` using the same NT2573 laser cloud and OSTN15 grid listed above. Scottish Government LiDAR Phase 5, Open Government Licence v3.0. Contains OS data © Crown copyright and database right 2016.

The raw near-ground return at the foot of a retaining wall often belongs to the street below. Ground classification alone cannot describe the level above the shop roofs. The separate grids in `survey/bow.npz` are queried along both paths. Their 0.25 m and 0.5 m cell sizes refer to rasterisation and do not indicate the precision or native density of the measurements. The connecting stair, balcony and upper paving are modelled independently.


## Victoria Street, the West Bow, the Lawnmarket and Makars’ Court

Wikimedia Commons studies for comparison of the two street levels, arched shop bays, colours of joinery, the church buttresses, Scottish baronial details, the well, the closes and the Writers’ Museum. The photographs are not included in the scene or repository.

- [11-15 Victoria Street - geograph.org.uk - 6590253.jpg](https://commons.wikimedia.org/wiki/File:11-15_Victoria_Street_-_geograph.org.uk_-_6590253.jpg)
- [City of Edinburgh - 11, 13, 15 Victoria Street, Edinburgh - 20240928113359.jpg](https://commons.wikimedia.org/wiki/File:City_of_Edinburgh_-_11%2C_13%2C_15_Victoria_Street%2C_Edinburgh_-_20240928113359.jpg)
- [City of Edinburgh - 3-4 India Buildings, Victoria Street, Edinburgh - 20240928113810.jpg](https://commons.wikimedia.org/wiki/File:City_of_Edinburgh_-_3-4_India_Buildings%2C_Victoria_Street%2C_Edinburgh_-_20240928113810.jpg)
- [City of Edinburgh - 34-38 Victoria Street, Edinburgh - 20240928114118.jpg](https://commons.wikimedia.org/wiki/File:City_of_Edinburgh_-_34-38_Victoria_Street%2C_Edinburgh_-_20240928114118.jpg)
- [City of Edinburgh - 40-46 Victoria Street, Edinburgh - 20240928114151.jpg](https://commons.wikimedia.org/wiki/File:City_of_Edinburgh_-_40-46_Victoria_Street%2C_Edinburgh_-_20240928114151.jpg)
- [Colourful shopfronts on Victoria Street, Edinburgh (2026-11-08, LDLT0166).jpg](https://commons.wikimedia.org/wiki/File:Colourful_shopfronts_on_Victoria_Street%2C_Edinburgh_%282026-11-08%2C_LDLT0166%29.jpg)
- [Edinburgh - Edinburgh, 22, 24, 26, 28, 30, 32 Victoria Street - 20140421171117.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_-_Edinburgh%2C_22%2C_24%2C_26%2C_28%2C_30%2C_32_Victoria_Street_-_20140421171117.jpg)
- [Edinburgh - Edinburgh, Victoria Terrace With Pavement, Railings, Lamps And Steps - 20140421171006.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_-_Edinburgh%2C_Victoria_Terrace_With_Pavement%2C_Railings%2C_Lamps_And_Steps_-_20140421171006.jpg)
- [Edinburgh Victora Street 20211019.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_Victora_Street_20211019.jpg)
- [Edinburgh, Victoria Street, 5 - 6 India Buildings.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh%2C_Victoria_Street%2C_5_-_6_India_Buildings.jpg)
- [George IV Bridge.jpg](https://commons.wikimedia.org/wiki/File:George_IV_Bridge.jpg)
- [India Buildings Front.jpg](https://commons.wikimedia.org/wiki/File:India_Buildings_Front.jpg)
- [India Buildings, Victoria Street - geograph.org.uk - 6590383.jpg](https://commons.wikimedia.org/wiki/File:India_Buildings%2C_Victoria_Street_-_geograph.org.uk_-_6590383.jpg)
- [St. Columba's Free Church, Victoria Street, Edinburgh. - geograph.org.uk - 243916.jpg](https://commons.wikimedia.org/wiki/File:St._Columba%27s_Free_Church%2C_Victoria_Street%2C_Edinburgh._-_geograph.org.uk_-_243916.jpg)
- [Victoria Street - geograph.org.uk - 8387884.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street_-_geograph.org.uk_-_8387884.jpg)
- [Victoria Street from George IV Bridge - geograph.org.uk - 2175638.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street_from_George_IV_Bridge_-_geograph.org.uk_-_2175638.jpg)
- [Multi-layered Edinburgh (6090599846).jpg](https://commons.wikimedia.org/wiki/File:Multi-layered_Edinburgh_%286090599846%29.jpg)
- [Old Town Bookshop, Victoria Street - geograph.org.uk - 3128771.jpg](https://commons.wikimedia.org/wiki/File:Old_Town_Bookshop%2C_Victoria_Street_-_geograph.org.uk_-_3128771.jpg)
- [Shops on Victoria Street - geograph.org.uk - 2436058.jpg](https://commons.wikimedia.org/wiki/File:Shops_on_Victoria_Street_-_geograph.org.uk_-_2436058.jpg)
- [The colourful Victoria Street in Edinburgh - geograph.org.uk - 8247813.jpg](https://commons.wikimedia.org/wiki/File:The_colourful_Victoria_Street_in_Edinburgh_-_geograph.org.uk_-_8247813.jpg)
- [The northeastern part of Victoria Street, Edinburgh, 07.08.2015.jpg](https://commons.wikimedia.org/wiki/File:The_northeastern_part_of_Victoria_Street%2C_Edinburgh%2C_07.08.2015.jpg)
- [Victoria Street and Terrace - geograph.org.uk - 2081787.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street_and_Terrace_-_geograph.org.uk_-_2081787.jpg)
- [Victoria Street and West Bow, Edinburgh - geograph.org.uk - 7670589.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street_and_West_Bow%2C_Edinburgh_-_geograph.org.uk_-_7670589.jpg)
- [Victoria Street at early morning - Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street_at_early_morning_-_Edinburgh.jpg)
- [Victoria Street leading into West Bow - geograph.org.uk - 4586977.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street_leading_into_West_Bow_-_geograph.org.uk_-_4586977.jpg)
- [Victoria Street, Edinburgh - 2025-04-19 01.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street%2C_Edinburgh_-_2025-04-19_01.jpg)
- [Victoria Street, Edinburgh - 2025-04-19 02.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street%2C_Edinburgh_-_2025-04-19_02.jpg)
- [Victoria Street, Edinburgh - 2025-04-19 03.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street%2C_Edinburgh_-_2025-04-19_03.jpg)
- [Victoria Street, Edinburgh - 2025-04-19 04.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street%2C_Edinburgh_-_2025-04-19_04.jpg)
- [Victoria Street, Edinburgh - 2025-04-19 05.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street%2C_Edinburgh_-_2025-04-19_05.jpg)
- [Victoria Street, from Grassmarket - geograph.org.uk - 892848.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street%2C_from_Grassmarket_-_geograph.org.uk_-_892848.jpg)
- [Victoria Terrace to Johnston Terrace Steps - geograph.org.uk - 485682.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Terrace_to_Johnston_Terrace_Steps_-_geograph.org.uk_-_485682.jpg)
- [Edinburgh IMG 3929 (14918999642).jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_IMG_3929_%2814918999642%29.jpg)
- [The dramatic rear of Johnston Terrace as seen from Victoria Street, Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:The_dramatic_rear_of_Johnston_Terrace_as_seen_from_Victoria_Street%2C_Edinburgh.jpg)
- [Victoria Terrace - geograph.org.uk - 128903.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Terrace_-_geograph.org.uk_-_128903.jpg)
- [Victoria Terrace - geograph.org.uk - 2131802.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Terrace_-_geograph.org.uk_-_2131802.jpg)
- [Victoria Terrace - geograph.org.uk - 346425.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Terrace_-_geograph.org.uk_-_346425.jpg)
- [Victoria Terrace - geograph.org.uk - 3529575.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Terrace_-_geograph.org.uk_-_3529575.jpg)
- [Victoria Terrace - geograph.org.uk - 6586573.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Terrace_-_geograph.org.uk_-_6586573.jpg)
- [Victoria Terrace from Victoria Street - geograph.org.uk - 2131796.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Terrace_from_Victoria_Street_-_geograph.org.uk_-_2131796.jpg)
- [4 Upper Bow, Off Royal Mile, Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:4_Upper_Bow%2C_Off_Royal_Mile%2C_Edinburgh.jpg)
- [Edinburgh (4513559095).jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_%284513559095%29.jpg)
- [Edinburgh img 3130 (3657401485).jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_img_3130_%283657401485%29.jpg)
- [Looking down the Magic Mile in Edinburgh - panoramio.jpg](https://commons.wikimedia.org/wiki/File:Looking_down_the_Magic_Mile_in_Edinburgh_-_panoramio.jpg)
- [Steps from the Upper Bow to Victoria Terrace - geograph.org.uk - 2131785.jpg](https://commons.wikimedia.org/wiki/File:Steps_from_the_Upper_Bow_to_Victoria_Terrace_-_geograph.org.uk_-_2131785.jpg)
- [Upper Bow - geograph.org.uk - 3529579.jpg](https://commons.wikimedia.org/wiki/File:Upper_Bow_-_geograph.org.uk_-_3529579.jpg)
- [Upper Bow, access for steps to West Bow - geograph.org.uk - 3505227.jpg](https://commons.wikimedia.org/wiki/File:Upper_Bow%2C_access_for_steps_to_West_Bow_-_geograph.org.uk_-_3505227.jpg)
- [Upper Bow, off Castlehill - geograph.org.uk - 2143276.jpg](https://commons.wikimedia.org/wiki/File:Upper_Bow%2C_off_Castlehill_-_geograph.org.uk_-_2143276.jpg)
- [Aitken founts 1.jpg](https://commons.wikimedia.org/wiki/File:Aitken_founts_1.jpg)
- [Foot of the West Bow - geograph.org.uk - 3452533.jpg](https://commons.wikimedia.org/wiki/File:Foot_of_the_West_Bow_-_geograph.org.uk_-_3452533.jpg)
- [Grassmarket - 02.jpg](https://commons.wikimedia.org/wiki/File:Grassmarket_-_02.jpg)
- [Looking up the West Bow from the Grassmarket - geograph.org.uk - 7976536.jpg](https://commons.wikimedia.org/wiki/File:Looking_up_the_West_Bow_from_the_Grassmarket_-_geograph.org.uk_-_7976536.jpg)
- [SCO Edinburgh West Bow 001.jpg](https://commons.wikimedia.org/wiki/File:SCO_Edinburgh_West_Bow_001.jpg)
- [Shop on West Bow, Edinburgh - geograph.org.uk - 502443.jpg](https://commons.wikimedia.org/wiki/File:Shop_on_West_Bow%2C_Edinburgh_-_geograph.org.uk_-_502443.jpg)
- [Street performer at West Bow - geograph.org.uk - 6230604.jpg](https://commons.wikimedia.org/wiki/File:Street_performer_at_West_Bow_-_geograph.org.uk_-_6230604.jpg)
- [West Bow - geograph.org.uk - 1253551.jpg](https://commons.wikimedia.org/wiki/File:West_Bow_-_geograph.org.uk_-_1253551.jpg)
- [West Bow and Victoria Street - 01.jpg](https://commons.wikimedia.org/wiki/File:West_Bow_and_Victoria_Street_-_01.jpg)
- [West Bow from Victoria Terrace, Edinburgh - geograph.org.uk - 6344558.jpg](https://commons.wikimedia.org/wiki/File:West_Bow_from_Victoria_Terrace%2C_Edinburgh_-_geograph.org.uk_-_6344558.jpg)
- [West Bow Well, Grassmarket - geograph.org.uk - 1340073.jpg](https://commons.wikimedia.org/wiki/File:West_Bow_Well%2C_Grassmarket_-_geograph.org.uk_-_1340073.jpg)
- [West Bow, Edinburgh - geograph.org.uk - 638388.jpg](https://commons.wikimedia.org/wiki/File:West_Bow%2C_Edinburgh_-_geograph.org.uk_-_638388.jpg)
- [Bertie's Restaurant ^ Bar - geograph.org.uk - 8240878.jpg](https://commons.wikimedia.org/wiki/File:Bertie%27s_Restaurant_%5E_Bar_-_geograph.org.uk_-_8240878.jpg)
- [Fountain at the foot of Victoria Street - geograph.org.uk - 2464176.jpg](https://commons.wikimedia.org/wiki/File:Fountain_at_the_foot_of_Victoria_Street_-_geograph.org.uk_-_2464176.jpg)
- [West Bow and Victoria Street - 01.jpg](https://commons.wikimedia.org/wiki/File:West_Bow_and_Victoria_Street_-_01.jpg)
- [West Bow and Victoria Street - 02.jpg](https://commons.wikimedia.org/wiki/File:West_Bow_and_Victoria_Street_-_02.jpg)
- [A bidge over street (547734310).jpg](https://commons.wikimedia.org/wiki/File:A_bidge_over_street_%28547734310%29.jpg)
- [DSCN4619 Institut francais d'Ecosse.jpg](https://commons.wikimedia.org/wiki/File:DSCN4619_Institut_francais_d%27Ecosse.jpg)
- [Edinburgh G8 The number 35 is late (23086201).jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_G8_The_number_35_is_late_%2823086201%29.jpg)
- [George IV Bridge - 2025-04-19.jpg](https://commons.wikimedia.org/wiki/File:George_IV_Bridge_-_2025-04-19.jpg)
- [George IV Bridge - geograph.org.uk - 2427455.jpg](https://commons.wikimedia.org/wiki/File:George_IV_Bridge_-_geograph.org.uk_-_2427455.jpg)
- [George IV Bridge - geograph.org.uk - 3249404.jpg](https://commons.wikimedia.org/wiki/File:George_IV_Bridge_-_geograph.org.uk_-_3249404.jpg)
- [George IV Bridge - geograph.org.uk - 6582319.jpg](https://commons.wikimedia.org/wiki/File:George_IV_Bridge_-_geograph.org.uk_-_6582319.jpg)
- [George IV Bridge from the Royal Mile - geograph.org.uk - 7043610.jpg](https://commons.wikimedia.org/wiki/File:George_IV_Bridge_from_the_Royal_Mile_-_geograph.org.uk_-_7043610.jpg)
- [George IV Bridge, Edinburgh - geograph.org.uk - 933445.jpg](https://commons.wikimedia.org/wiki/File:George_IV_Bridge%2C_Edinburgh_-_geograph.org.uk_-_933445.jpg)
- [George IV Bridge.jpg](https://commons.wikimedia.org/wiki/File:George_IV_Bridge.jpg)
- [McCall Barbour Christian Bookshop - geograph.org.uk - 3652403.jpg](https://commons.wikimedia.org/wiki/File:McCall_Barbour_Christian_Bookshop_-_geograph.org.uk_-_3652403.jpg)
- [Protestant Institute, George IV Bridge, Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:Protestant_Institute%2C_George_IV_Bridge%2C_Edinburgh.jpg)
- [Shops and cafes, George IV Bridge - geograph.org.uk - 979530.jpg](https://commons.wikimedia.org/wiki/File:Shops_and_cafes%2C_George_IV_Bridge_-_geograph.org.uk_-_979530.jpg)
- [Staying cool, George IV Bridge - geograph.org.uk - 3110026.jpg](https://commons.wikimedia.org/wiki/File:Staying_cool%2C_George_IV_Bridge_-_geograph.org.uk_-_3110026.jpg)
- [Towers on George IV Bridge, Edinburgh - geograph.org.uk - 934168.jpg](https://commons.wikimedia.org/wiki/File:Towers_on_George_IV_Bridge%2C_Edinburgh_-_geograph.org.uk_-_934168.jpg)
- [U Edinburghu rano ujutro.jpg](https://commons.wikimedia.org/wiki/File:U_Edinburghu_rano_ujutro.jpg)
- [Capper block, Lawnmarket, Edinburgh.JPG](https://commons.wikimedia.org/wiki/File:Capper_block%2C_Lawnmarket%2C_Edinburgh.JPG)
- [Changing lights... - geograph.org.uk - 5621087.jpg](https://commons.wikimedia.org/wiki/File:Changing_lights..._-_geograph.org.uk_-_5621087.jpg)
- [Detail, entrance to Wardop's Court, Lawnmarket, Edinburgh.JPG](https://commons.wikimedia.org/wiki/File:Detail%2C_entrance_to_Wardop%27s_Court%2C_Lawnmarket%2C_Edinburgh.JPG)
- [DSCN6041 453-463 Lawnmarket.jpg](https://commons.wikimedia.org/wiki/File:DSCN6041_453-463_Lawnmarket.jpg)
- [DSCN6042 475-479 Lawnmarket.jpg](https://commons.wikimedia.org/wiki/File:DSCN6042_475-479_Lawnmarket.jpg)
- [Edinburgh , Lawnmarket - geograph.org.uk - 4959158.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_%2C_Lawnmarket_-_geograph.org.uk_-_4959158.jpg)
- [Edinburgh - Edinburgh, 519 Lawnmarket - 20140421143902.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_-_Edinburgh%2C_519_Lawnmarket_-_20140421143902.jpg)
- [Edinburgh Royal Mile at Deacon Brodies - panoramio.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_Royal_Mile_at_Deacon_Brodies_-_panoramio.jpg)
- [High Court, Lawnmarket, Edinburgh - geograph.org.uk - 5621082.jpg](https://commons.wikimedia.org/wiki/File:High_Court%2C_Lawnmarket%2C_Edinburgh_-_geograph.org.uk_-_5621082.jpg)
- [Lawnmarket - aerial - 2025-04-19.jpg](https://commons.wikimedia.org/wiki/File:Lawnmarket_-_aerial_-_2025-04-19.jpg)
- [Lawnmarket - geograph.org.uk - 1253621.jpg](https://commons.wikimedia.org/wiki/File:Lawnmarket_-_geograph.org.uk_-_1253621.jpg)
- [Lawnmarket - geograph.org.uk - 6230617.jpg](https://commons.wikimedia.org/wiki/File:Lawnmarket_-_geograph.org.uk_-_6230617.jpg)
- [Lawnmarket buildings from Wardrop's Court - geograph.org.uk - 2143432.jpg](https://commons.wikimedia.org/wiki/File:Lawnmarket_buildings_from_Wardrop%27s_Court_-_geograph.org.uk_-_2143432.jpg)
- [North side of the Lawnmarket - geograph.org.uk - 2140522.jpg](https://commons.wikimedia.org/wiki/File:North_side_of_the_Lawnmarket_-_geograph.org.uk_-_2140522.jpg)
- [South side of the Lawnmarket - geograph.org.uk - 2140519.jpg](https://commons.wikimedia.org/wiki/File:South_side_of_the_Lawnmarket_-_geograph.org.uk_-_2140519.jpg)
- [The bank is now open - geograph.org.uk - 1866145.jpg](https://commons.wikimedia.org/wiki/File:The_bank_is_now_open_-_geograph.org.uk_-_1866145.jpg)
- [2 Lady Stair's Close, Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:2_Lady_Stair%27s_Close%2C_Edinburgh.jpg)
- [2 Lady Stairs Close - geograph.org.uk - 6195575.jpg](https://commons.wikimedia.org/wiki/File:2_Lady_Stairs_Close_-_geograph.org.uk_-_6195575.jpg)
- [Back of Gladstone's Land, Lady Stair's Close - geograph.org.uk - 2420056.jpg](https://commons.wikimedia.org/wiki/File:Back_of_Gladstone%27s_Land%2C_Lady_Stair%27s_Close_-_geograph.org.uk_-_2420056.jpg)
- [Doorway in Lady Stair's Close, off the Lawnmarket - geograph.org.uk - 2143441.jpg](https://commons.wikimedia.org/wiki/File:Doorway_in_Lady_Stair%27s_Close%2C_off_the_Lawnmarket_-_geograph.org.uk_-_2143441.jpg)
- [Doorway to Lady Stair's House - geograph.org.uk - 2705419.jpg](https://commons.wikimedia.org/wiki/File:Doorway_to_Lady_Stair%27s_House_-_geograph.org.uk_-_2705419.jpg)
- [Edinburgh - Edinburgh, Lawnmarket, Lady Stair's Close, Lady Stair's House - 20140421142708.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_-_Edinburgh%2C_Lawnmarket%2C_Lady_Stair%27s_Close%2C_Lady_Stair%27s_House_-_20140421142708.jpg)
- [Forestair next to Lady Stair's Close, Lawnmarket - geograph.org.uk - 2420032.jpg](https://commons.wikimedia.org/wiki/File:Forestair_next_to_Lady_Stair%27s_Close%2C_Lawnmarket_-_geograph.org.uk_-_2420032.jpg)
- [Lady Stair's Close Entrance from Lawnmarket.jpg](https://commons.wikimedia.org/wiki/File:Lady_Stair%27s_Close_Entrance_from_Lawnmarket.jpg)
- [Lady Stair's House (the Writers Museum), Lawnmarket, Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:Lady_Stair%27s_House_%28the_Writers_Museum%29%2C_Lawnmarket%2C_Edinburgh.jpg)
- [Buildings in the Old Town - geograph.org.uk - 2786088.jpg](https://commons.wikimedia.org/wiki/File:Buildings_in_the_Old_Town_-_geograph.org.uk_-_2786088.jpg)
- [Edinburgh (17329808046).jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_%2817329808046%29.jpg)
- [Flagstone commemorating Elizabeth Melville (c1578-c1640), Lady Culross, Makars' Court, Lawnmarket, Edinburgh, Scotland.JPG](https://commons.wikimedia.org/wiki/File:Flagstone_commemorating_Elizabeth_Melville_%28c1578-c1640%29%2C_Lady_Culross%2C_Makars%27_Court%2C_Lawnmarket%2C_Edinburgh%2C_Scotland.JPG)
- [John Barbour.JPG](https://commons.wikimedia.org/wiki/File:John_Barbour.JPG)
- [Makars' Court - 01.jpg](https://commons.wikimedia.org/wiki/File:Makars%27_Court_-_01.jpg)
- [Makars' Court, Sir Walter Scott.jpg](https://commons.wikimedia.org/wiki/File:Makars%27_Court%2C_Sir_Walter_Scott.jpg)
- [UK - Edinburgh (30381737031).jpg](https://commons.wikimedia.org/wiki/File:UK_-_Edinburgh_%2830381737031%29.jpg)
- [Dragon angle brackets at entrance to Wardrop's Court - geograph.org.uk - 1260465.jpg](https://commons.wikimedia.org/wiki/File:Dragon_angle_brackets_at_entrance_to_Wardrop%27s_Court_-_geograph.org.uk_-_1260465.jpg)
- [Entrance to Wardrop's Court, Lawnmarket - geograph.org.uk - 2143427.jpg](https://commons.wikimedia.org/wiki/File:Entrance_to_Wardrop%27s_Court%2C_Lawnmarket_-_geograph.org.uk_-_2143427.jpg)
- [Wardop's Court - geograph.org.uk - 5358867.jpg](https://commons.wikimedia.org/wiki/File:Wardop%27s_Court_-_geograph.org.uk_-_5358867.jpg)
- [Wardrop's Court, Lawnmarket - geograph.org.uk - 1338911.jpg](https://commons.wikimedia.org/wiki/File:Wardrop%27s_Court%2C_Lawnmarket_-_geograph.org.uk_-_1338911.jpg)
- [Alexis-Simon Belle (1674-1734) (circle of) - James, 5th Earl of Linlithgow and 4th Earl of Callendar - 203.32 - Gladstone's Land.jpg](https://commons.wikimedia.org/wiki/File:Alexis-Simon_Belle_%281674-1734%29_%28circle_of%29_-_James%2C_5th_Earl_of_Linlithgow_and_4th_Earl_of_Callendar_-_203.32_-_Gladstone%27s_Land.jpg)
- [Edinburgh (Dùn Èideann) 129.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_%28D%C3%B9n_%C3%88ideann%29_129.jpg)
- [Edinburgh - Gladstone's Land - 20140421143516.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_-_Gladstone%27s_Land_-_20140421143516.jpg)
- [Edinburgh img 3134 (3657399823).jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_img_3134_%283657399823%29.jpg)
- [Entrance to Gladstone's Land, Lawnmarket - geograph.org.uk - 3489593.jpg](https://commons.wikimedia.org/wiki/File:Entrance_to_Gladstone%27s_Land%2C_Lawnmarket_-_geograph.org.uk_-_3489593.jpg)
- [Entrance to Gladstone's Land, Lawnmarket, Edinburgh.JPG](https://commons.wikimedia.org/wiki/File:Entrance_to_Gladstone%27s_Land%2C_Lawnmarket%2C_Edinburgh.JPG)
- [Gladstone's Land Edinburgh - geograph.org.uk - 1597466.jpg](https://commons.wikimedia.org/wiki/File:Gladstone%27s_Land_Edinburgh_-_geograph.org.uk_-_1597466.jpg)
- [Gladstone's Land, Edinburgh - July 1993 - geograph.org.uk - 6734325.jpg](https://commons.wikimedia.org/wiki/File:Gladstone%27s_Land%2C_Edinburgh_-_July_1993_-_geograph.org.uk_-_6734325.jpg)
- [Gladstone's Land, Lawnmarket - geograph.org.uk - 2380714.jpg](https://commons.wikimedia.org/wiki/File:Gladstone%27s_Land%2C_Lawnmarket_-_geograph.org.uk_-_2380714.jpg)
- [Gladstone's Land, Lawnmarket - geograph.org.uk - 973139.jpg](https://commons.wikimedia.org/wiki/File:Gladstone%27s_Land%2C_Lawnmarket_-_geograph.org.uk_-_973139.jpg)
- [Gladstone's Land, Lawnmarket, Edinburgh.JPG](https://commons.wikimedia.org/wiki/File:Gladstone%27s_Land%2C_Lawnmarket%2C_Edinburgh.JPG)
- [Haus am Lawnmarket, Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:Haus_am_Lawnmarket%2C_Edinburgh.jpg)


## End of the sightline down George IV Bridge

The [southern approach](https://api.openstreetmap.org/api/0.6/map.json?bbox=-3.1975,55.9454,-3.1881,55.9493) completes the view past the National Library to Augustine United Church and the end of the road. The road and building plans in `survey/gate.json` are © OpenStreetMap contributors under ODbL 1.0. Save the extract as `raw/south.json` and run `python tools/gate.py raw`. Adjacent ground heights and the sampled roof quantiles use the same NT2573 points as above, Scottish Government LiDAR Phase 5, OGL v3.0. Contains OS data © Crown copyright and database right 2016. The elevation sample on the Cowgate underpass falls on the roadway above, so the lower profile is interpolated between points outside the arch.

The two libraries, the fluted urn at the well and the former hotel are modelled as individual façades. Allegories on the National Library of Scotland are small relief studies, not measured sculptures. Shop lettering, exhibition titles and colours combine several dates. South of the first bridge arch and on the Grassmarket, buildings are for middle and long views.


## At the two libraries and down the Old Town skyline

Visual comparisons of the two library elevations, the rise of the West Bow, the Hub and the southward skyline. Photographs stay outside the Blender file.

- [Carnegie motto, Edinburgh Central Library.JPG](https://commons.wikimedia.org/wiki/File:Carnegie_motto%2C_Edinburgh_Central_Library.JPG)
- [CarnegielibraryEdinburghScotlanddoor.jpg](https://commons.wikimedia.org/wiki/File:CarnegielibraryEdinburghScotlanddoor.jpg)
- [Central Library Edinburgh pano3.jpg](https://commons.wikimedia.org/wiki/File:Central_Library_Edinburgh_pano3.jpg)
- [Central Library from Greyfriars Kirkyard.JPG](https://commons.wikimedia.org/wiki/File:Central_Library_from_Greyfriars_Kirkyard.JPG)
- [Central Library, Edinburgh - 2025-04-19.jpg](https://commons.wikimedia.org/wiki/File:Central_Library%2C_Edinburgh_-_2025-04-19.jpg)
- [Central Library, Edinburgh - geograph.org.uk - 4363280.jpg](https://commons.wikimedia.org/wiki/File:Central_Library%2C_Edinburgh_-_geograph.org.uk_-_4363280.jpg)
- [Central library, Edinburgh 016 (front door).jpg](https://commons.wikimedia.org/wiki/File:Central_library%2C_Edinburgh_016_%28front_door%29.jpg)
- [City of Edinburgh - Balustrade, Gates, Gatepiers and Lamp Standards, Central Library, George IV Bridge, Edinburgh - 20240928112748.jpg](https://commons.wikimedia.org/wiki/File:City_of_Edinburgh_-_Balustrade%2C_Gates%2C_Gatepiers_and_Lamp_Standards%2C_Central_Library%2C_George_IV_Bridge%2C_Edinburgh_-_20240928112748.jpg)
- [Edinburgh Central Library.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_Central_Library.jpg)
- [Edinburgh Public Library 2019.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_Public_Library_2019.jpg)
- [Edinburgh, George Iv Bridge, Central Public Library, Fine Art Department.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh%2C_George_Iv_Bridge%2C_Central_Public_Library%2C_Fine_Art_Department.jpg)
- [THE LIBRARY PLAQUE (14577870015).jpg](https://commons.wikimedia.org/wiki/File:THE_LIBRARY_PLAQUE_%2814577870015%29.jpg)
- [National Library of Scotland - geograph.org.uk - 612101.jpg](https://commons.wikimedia.org/wiki/File:National_Library_of_Scotland_-_geograph.org.uk_-_612101.jpg)
- [Open Data, Edinburgh 0001.JPG](https://commons.wikimedia.org/wiki/File:Open_Data%2C_Edinburgh_0001.JPG)
- [The Cowgate Arch of George IV Bridge, Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:The_Cowgate_Arch_of_George_IV_Bridge%2C_Edinburgh.jpg)
- [Wrought Iron Parapet - geograph.org.uk - 3678723.jpg](https://commons.wikimedia.org/wiki/File:Wrought_Iron_Parapet_-_geograph.org.uk_-_3678723.jpg)
- [Edinburgh buildings (39356179315).jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_buildings_%2839356179315%29.jpg)
- [Edinburgh Victoria Street (49188910783).jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_Victoria_Street_%2849188910783%29.jpg)
- [Edinburgh Victoria Street01.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_Victoria_Street01.jpg)
- [Queueing for the pub - geograph.org.uk - 5294660.jpg](https://commons.wikimedia.org/wiki/File:Queueing_for_the_pub_-_geograph.org.uk_-_5294660.jpg)
- [Restaurant, Victoria Street - geograph.org.uk - 929193.jpg](https://commons.wikimedia.org/wiki/File:Restaurant%2C_Victoria_Street_-_geograph.org.uk_-_929193.jpg)
- [Sign for Finnegan's Wake - geograph.org.uk - 8240885.jpg](https://commons.wikimedia.org/wiki/File:Sign_for_Finnegan%27s_Wake_-_geograph.org.uk_-_8240885.jpg)
- [Victoria st., Edinburgh - panoramio.jpg](https://commons.wikimedia.org/wiki/File:Victoria_st.%2C_Edinburgh_-_panoramio.jpg)
- [Victoria Street (18878919).jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street_%2818878919%29.jpg)
- [Victoria Street - geograph.org.uk - 1253555.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street_-_geograph.org.uk_-_1253555.jpg)
- [Victoria Street - geograph.org.uk - 1253565.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street_-_geograph.org.uk_-_1253565.jpg)
- [Victoria Street - geograph.org.uk - 6586550.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street_-_geograph.org.uk_-_6586550.jpg)
- [Victoria street - panoramio.jpg](https://commons.wikimedia.org/wiki/File:Victoria_street_-_panoramio.jpg)
- [Victoria Street in Edinburgh - geograph.org.uk - 7360096.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street_in_Edinburgh_-_geograph.org.uk_-_7360096.jpg)
- [Victoria street, Edinburgh (40316411770).jpg](https://commons.wikimedia.org/wiki/File:Victoria_street%2C_Edinburgh_%2840316411770%29.jpg)
- [Victoria Street, Edinburgh, Nov 2013 (11016332764).jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street%2C_Edinburgh%2C_Nov_2013_%2811016332764%29.jpg)
- [Winter days around Edinburgh town centre-1811 (11516205963).jpg](https://commons.wikimedia.org/wiki/File:Winter_days_around_Edinburgh_town_centre-1811_%2811516205963%29.jpg)
- [348-350 Castlehill, The Hub Festival Centre, Edinburgh (1).jpg](https://commons.wikimedia.org/wiki/File:348-350_Castlehill%2C_The_Hub_Festival_Centre%2C_Edinburgh_%281%29.jpg)
- [348-350 Castlehill, The Hub Festival Centre, Edinburgh (3).jpg](https://commons.wikimedia.org/wiki/File:348-350_Castlehill%2C_The_Hub_Festival_Centre%2C_Edinburgh_%283%29.jpg)
- [348-350 Castlehill, The Hub Festival Centre, Edinburgh (5).jpg](https://commons.wikimedia.org/wiki/File:348-350_Castlehill%2C_The_Hub_Festival_Centre%2C_Edinburgh_%285%29.jpg)
- [Centro The Hub Festival.jpg](https://commons.wikimedia.org/wiki/File:Centro_The_Hub_Festival.jpg)
- [City of Edinburgh - The Hub - 20230412122523.jpg](https://commons.wikimedia.org/wiki/File:City_of_Edinburgh_-_The_Hub_-_20230412122523.jpg)
- [City of Edinburgh - The Hub - 20230412151340.jpg](https://commons.wikimedia.org/wiki/File:City_of_Edinburgh_-_The_Hub_-_20230412151340.jpg)
- [Eastward view along Castlehill, Edinburgh towards Tolbooth Kirk (June 2009).jpg](https://commons.wikimedia.org/wiki/File:Eastward_view_along_Castlehill%2C_Edinburgh_towards_Tolbooth_Kirk_%28June_2009%29.jpg)
- [Edinburgh , St Columba's Free Church of Scotland - geograph.org.uk - 4959157.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_%2C_St_Columba%27s_Free_Church_of_Scotland_-_geograph.org.uk_-_4959157.jpg)
- [Edinburgh The Hub tower-20110902-RM-132556.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_The_Hub_tower-20110902-RM-132556.jpg)
- [Former Highland-Tolbooth Church from Candlemaker Row - geograph.org.uk - 2522728.jpg](https://commons.wikimedia.org/wiki/File:Former_Highland-Tolbooth_Church_from_Candlemaker_Row_-_geograph.org.uk_-_2522728.jpg)
- [Former Highland-Tolbooth Kirk from Castlehill - geograph.org.uk - 2248349.jpg](https://commons.wikimedia.org/wiki/File:Former_Highland-Tolbooth_Kirk_from_Castlehill_-_geograph.org.uk_-_2248349.jpg)
- [PXL 20241214 093020925 Tolbooth Kirk 537 Royal Mile, Edinburgh, United Kingdom 03.jpg](https://commons.wikimedia.org/wiki/File:PXL_20241214_093020925_Tolbooth_Kirk_537_Royal_Mile%2C_Edinburgh%2C_United_Kingdom_03.jpg)
- [St Columbia's Free Church of Scotland Edinburgh - panoramio.jpg](https://commons.wikimedia.org/wiki/File:St_Columbia%27s_Free_Church_of_Scotland_Edinburgh_-_panoramio.jpg)
- [The Hub (2828905202).jpg](https://commons.wikimedia.org/wiki/File:The_Hub_%282828905202%29.jpg)
- [The Hub - geograph.org.uk - 7043622.jpg](https://commons.wikimedia.org/wiki/File:The_Hub_-_geograph.org.uk_-_7043622.jpg)
- [The Hub Edinburgh - 01.jpg](https://commons.wikimedia.org/wiki/File:The_Hub_Edinburgh_-_01.jpg)
- [Banners at NLS George IV Bridge building 2013.jpg](https://commons.wikimedia.org/wiki/File:Banners_at_NLS_George_IV_Bridge_building_2013.jpg)
- [Front Facade, Flag, people, NLS June 2013.jpg](https://commons.wikimedia.org/wiki/File:Front_Facade%2C_Flag%2C_people%2C_NLS_June_2013.jpg)
- [Hew Lorimer NLS figures.JPG](https://commons.wikimedia.org/wiki/File:Hew_Lorimer_NLS_figures.JPG)
- [National Library of Scotland (15751547100).jpg](https://commons.wikimedia.org/wiki/File:National_Library_of_Scotland_%2815751547100%29.jpg)
- [National Library of Scotland - geograph.org.uk - 6586545.jpg](https://commons.wikimedia.org/wiki/File:National_Library_of_Scotland_-_geograph.org.uk_-_6586545.jpg)
- [National Library of Scotland 2018-08-21 by Marcok.jpg](https://commons.wikimedia.org/wiki/File:National_Library_of_Scotland_2018-08-21_by_Marcok.jpg)
- [National Library of Scotland view b.jpg](https://commons.wikimedia.org/wiki/File:National_Library_of_Scotland_view_b.jpg)
- [National Library of Scotland, George IV Bridge - geograph.org.uk - 2037208.jpg](https://commons.wikimedia.org/wiki/File:National_Library_of_Scotland%2C_George_IV_Bridge_-_geograph.org.uk_-_2037208.jpg)
- [National Library of Scotland, George IV Bridge - geograph.org.uk - 3135839.jpg](https://commons.wikimedia.org/wiki/File:National_Library_of_Scotland%2C_George_IV_Bridge_-_geograph.org.uk_-_3135839.jpg)
- [NLS face to road June 2013.jpg](https://commons.wikimedia.org/wiki/File:NLS_face_to_road_June_2013.jpg)
- [NLS George IV bridge Edinburgh June 2013.jpg](https://commons.wikimedia.org/wiki/File:NLS_George_IV_bridge_Edinburgh_June_2013.jpg)
- [South side of NLS 2013.jpg](https://commons.wikimedia.org/wiki/File:South_side_of_NLS_2013.jpg)
- [Street cafe outside National Library of Scotland - geograph.org.uk - 2050441.jpg](https://commons.wikimedia.org/wiki/File:Street_cafe_outside_National_Library_of_Scotland_-_geograph.org.uk_-_2050441.jpg)
- [Telephone booths in Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:Telephone_booths_in_Edinburgh.jpg)
- [THE NATIONAL LIBRARY OF SCOTLAND (21880127804).jpg](https://commons.wikimedia.org/wiki/File:THE_NATIONAL_LIBRARY_OF_SCOTLAND_%2821880127804%29.jpg)
- [Victoria Street - geograph.org.uk - 1253607.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Street_-_geograph.org.uk_-_1253607.jpg)
- [Augustine United Church tower, George IV Bridge - geograph.org.uk - 2143407.jpg](https://commons.wikimedia.org/wiki/File:Augustine_United_Church_tower%2C_George_IV_Bridge_-_geograph.org.uk_-_2143407.jpg)
- [Augustine United Church, George IV Bridge - geograph.org.uk - 2143397.jpg](https://commons.wikimedia.org/wiki/File:Augustine_United_Church%2C_George_IV_Bridge_-_geograph.org.uk_-_2143397.jpg)
- [Augustine United Church, George IV Bridge - geograph.org.uk - 3135922.jpg](https://commons.wikimedia.org/wiki/File:Augustine_United_Church%2C_George_IV_Bridge_-_geograph.org.uk_-_3135922.jpg)
- [Edinburgh - George IV Bridge - Museum of Scotland - Augustine United Church - Bank of Scotland - panoramio.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_-_George_IV_Bridge_-_Museum_of_Scotland_-_Augustine_United_Church_-_Bank_of_Scotland_-_panoramio.jpg)
- [Edinburgh June 2008 P1040619 (1141805308).jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_June_2008_P1040619_%281141805308%29.jpg)
- [Pend edinburgh merchant street.jpg](https://commons.wikimedia.org/wiki/File:Pend_edinburgh_merchant_street.jpg)
- [The Augustine United Church, George IV Bridge - geograph.org.uk - 8247812.jpg](https://commons.wikimedia.org/wiki/File:The_Augustine_United_Church%2C_George_IV_Bridge_-_geograph.org.uk_-_8247812.jpg)
- [Towers on George IV Bridge, Edinburgh - geograph.org.uk - 934168.jpg](https://commons.wikimedia.org/wiki/File:Towers_on_George_IV_Bridge%2C_Edinburgh_-_geograph.org.uk_-_934168.jpg)
- [Bedlam Theatre (Edinburgh)-George IV Bridge.jpg](https://commons.wikimedia.org/wiki/File:Bedlam_Theatre_%28Edinburgh%29-George_IV_Bridge.jpg)
- [City of Edinburgh - 21, 22, 23, 24, 25 George Iv Bridge, Edinburgh - 2026-09-22 22-27-08 001.jpg](https://commons.wikimedia.org/wiki/File:City_of_Edinburgh_-_21%2C_22%2C_23%2C_24%2C_25_George_Iv_Bridge%2C_Edinburgh_-_2026-09-22_22-27-08_001.jpg)
- [Edinburgh , George IV Bridge - geograph.org.uk - 4959173.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_%2C_George_IV_Bridge_-_geograph.org.uk_-_4959173.jpg)
- [Former Protestant Institute of Scotland - geograph.org.uk - 3652390.jpg](https://commons.wikimedia.org/wiki/File:Former_Protestant_Institute_of_Scotland_-_geograph.org.uk_-_3652390.jpg)
- [George IV Bridge - geograph.org.uk - 2001122.jpg](https://commons.wikimedia.org/wiki/File:George_IV_Bridge_-_geograph.org.uk_-_2001122.jpg)
- [George IV Bridge - geograph.org.uk - 4809683.jpg](https://commons.wikimedia.org/wiki/File:George_IV_Bridge_-_geograph.org.uk_-_4809683.jpg)
- [George IV Bridge arch, Cowgate - geograph.org.uk - 1349800.jpg](https://commons.wikimedia.org/wiki/File:George_IV_Bridge_arch%2C_Cowgate_-_geograph.org.uk_-_1349800.jpg)
- [George IV Bridge, crossing Cowgate - geograph.org.uk - 637788.jpg](https://commons.wikimedia.org/wiki/File:George_IV_Bridge%2C_crossing_Cowgate_-_geograph.org.uk_-_637788.jpg)


## The Lawnmarket, Bank Street and the writers

Elevation checks for the double gable and hanging bird, red oriels, paired pends, carved dragons, Deacon Brodie’s, two faces of the Royal Mile, the stair in the Writers’ Museum and the light shift along Fisher’s Close. The covered walkway is modelled without the temporary works hoarding shown on some recent photographs. The second exit follows the passage surveyed through Victoria Hall.

- [12 Bank Street, Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:12_Bank_Street%2C_Edinburgh.jpg)
- [16 Bank Street, Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:16_Bank_Street%2C_Edinburgh.jpg)
- [17, 18, 19, 20 Bank Street, Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:17%2C_18%2C_19%2C_20_Bank_Street%2C_Edinburgh.jpg)
- [Bank Street - geograph.org.uk - 1253639.jpg](https://commons.wikimedia.org/wiki/File:Bank_Street_-_geograph.org.uk_-_1253639.jpg)
- [Bank Street tenement - geograph.org.uk - 2037048.jpg](https://commons.wikimedia.org/wiki/File:Bank_Street_tenement_-_geograph.org.uk_-_2037048.jpg)
- [Bank Street, Edinburgh - geograph.org.uk - 7415357.jpg](https://commons.wikimedia.org/wiki/File:Bank_Street%2C_Edinburgh_-_geograph.org.uk_-_7415357.jpg)
- [Blackie House, 2-6 (Inclusive Nos) North Bank Street and Wardrop's Court.jpg](https://commons.wikimedia.org/wiki/File:Blackie_House%2C_2-6_%28Inclusive_Nos%29_North_Bank_Street_and_Wardrop%27s_Court.jpg)
- [Edinburgh , Bank Street - geograph.org.uk - 6656522.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_%2C_Bank_Street_-_geograph.org.uk_-_6656522.jpg)
- [Edinburgh June 2008 P1040536 (1116083001).jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_June_2008_P1040536_%281116083001%29.jpg)
- [North Bank Street - geograph.org.uk - 2248077.jpg](https://commons.wikimedia.org/wiki/File:North_Bank_Street_-_geograph.org.uk_-_2248077.jpg)
- [Consulat Général France Édimbourg 4.jpg](https://commons.wikimedia.org/wiki/File:Consulat_G%C3%A9n%C3%A9ral_France_%C3%89dimbourg_4.jpg)
- [Consulate General of France, Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:Consulate_General_of_France%2C_Edinburgh.jpg)
- [Edinburgh - Edinburgh, George Iv Bridge, Midlothian County Buildings - 20140421003609.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_-_Edinburgh%2C_George_Iv_Bridge%2C_Midlothian_County_Buildings_-_20140421003609.jpg)
- [Edinburgh IMG 3935 (14919354605).jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_IMG_3935_%2814919354605%29.jpg)
- [French consulate Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:French_consulate_Edinburgh.jpg)
- [Lothian Chambers (geograph 4959266).jpg](https://commons.wikimedia.org/wiki/File:Lothian_Chambers_%28geograph_4959266%29.jpg)
- [2017-08-26 09-09 Schottland 067 Edinburgh, The Royal Mile (37570836126).jpg](https://commons.wikimedia.org/wiki/File:2017-08-26_09-09_Schottland_067_Edinburgh%2C_The_Royal_Mile_%2837570836126%29.jpg)
- [Brodie by day.jpg](https://commons.wikimedia.org/wiki/File:Brodie_by_day.jpg)
- [Brodie by night.jpg](https://commons.wikimedia.org/wiki/File:Brodie_by_night.jpg)
- [Deacon Brodie's Tavern - geograph.org.uk - 6590409.jpg](https://commons.wikimedia.org/wiki/File:Deacon_Brodie%27s_Tavern_-_geograph.org.uk_-_6590409.jpg)
- [Deacon Brodie's Tavern on the Royal Mile - geograph.org.uk - 3505304.jpg](https://commons.wikimedia.org/wiki/File:Deacon_Brodie%27s_Tavern_on_the_Royal_Mile_-_geograph.org.uk_-_3505304.jpg)
- [Deacon Brodie's Tavern, Lawnmarket junction with Bank Street - geograph.org.uk - 739835.jpg](https://commons.wikimedia.org/wiki/File:Deacon_Brodie%27s_Tavern%2C_Lawnmarket_junction_with_Bank_Street_-_geograph.org.uk_-_739835.jpg)
- [Deacon Brodie's Tavern, Lawnmarket, Edinburgh, 2.jpg](https://commons.wikimedia.org/wiki/File:Deacon_Brodie%27s_Tavern%2C_Lawnmarket%2C_Edinburgh%2C_2.jpg)
- [Edinburgh (Dùn Èideann) 128.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_%28D%C3%B9n_%C3%88ideann%29_128.jpg)
- [Edinburgh DSC 3344 (8550106875).jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_DSC_3344_%288550106875%29.jpg)
- [Hello, hello - geograph.org.uk - 3162187.jpg](https://commons.wikimedia.org/wiki/File:Hello%2C_hello_-_geograph.org.uk_-_3162187.jpg)
- [Police box and telephone box, Royal Mile - geograph.org.uk - 2316496.jpg](https://commons.wikimedia.org/wiki/File:Police_box_and_telephone_box%2C_Royal_Mile_-_geograph.org.uk_-_2316496.jpg)
- [Scottish Tardis - geograph.org.uk - 1974145.jpg](https://commons.wikimedia.org/wiki/File:Scottish_Tardis_-_geograph.org.uk_-_1974145.jpg)
- [Ceiling, Riddle's Court (15349398086).jpg](https://commons.wikimedia.org/wiki/File:Ceiling%2C_Riddle%27s_Court_%2815349398086%29.jpg)
- [Painted Ceiling in Riddle's Court - geograph.org.uk - 7618360.jpg](https://commons.wikimedia.org/wiki/File:Painted_Ceiling_in_Riddle%27s_Court_-_geograph.org.uk_-_7618360.jpg)
- [Riddle's Court - geograph.org.uk - 3677503.jpg](https://commons.wikimedia.org/wiki/File:Riddle%27s_Court_-_geograph.org.uk_-_3677503.jpg)
- [Window in Riddle's Court - geograph.org.uk - 7618352.jpg](https://commons.wikimedia.org/wiki/File:Window_in_Riddle%27s_Court_-_geograph.org.uk_-_7618352.jpg)
- [Az Írómúzeum (The Writer's Museum) - panoramio.jpg](https://commons.wikimedia.org/wiki/File:Az_%C3%8Dr%C3%B3m%C3%BAzeum_%28The_Writer%27s_Museum%29_-_panoramio.jpg)
- [Edinburgh (4514178152).jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_%284514178152%29.jpg)
- [Edinburgh - Edinburgh, Lawnmarket, Lady Stair's Close, Lady Stair's House - 20140421142449.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_-_Edinburgh%2C_Lawnmarket%2C_Lady_Stair%27s_Close%2C_Lady_Stair%27s_House_-_20140421142449.jpg)
- [Edinburgh - Edinburgh, Lawnmarket, Lady Stair's Close, Lady Stair's House - 20140421142514.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_-_Edinburgh%2C_Lawnmarket%2C_Lady_Stair%27s_Close%2C_Lady_Stair%27s_House_-_20140421142514.jpg)
- [Edinburgh - Edinburgh, Lawnmarket, Lady Stair's Close, Lady Stair's House - 20140421142708.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_-_Edinburgh%2C_Lawnmarket%2C_Lady_Stair%27s_Close%2C_Lady_Stair%27s_House_-_20140421142708.jpg)
- [Edinburgh - Edinburgh, Lawnmarket, Lady Stair's Close, Lady Stair's House - 20140421142748.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_-_Edinburgh%2C_Lawnmarket%2C_Lady_Stair%27s_Close%2C_Lady_Stair%27s_House_-_20140421142748.jpg)
- [Edinburgh 2013-09-12 16.21.19 (9860271276).jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_2013-09-12_16.21.19_%289860271276%29.jpg)
- [Lady Stair's House (The Writers' Museum) - geograph.org.uk - 3529594.jpg](https://commons.wikimedia.org/wiki/File:Lady_Stair%27s_House_%28The_Writers%27_Museum%29_-_geograph.org.uk_-_3529594.jpg)
- [Lady Stair's House (Writers' Museum) - geograph.org.uk - 2140532.jpg](https://commons.wikimedia.org/wiki/File:Lady_Stair%27s_House_%28Writers%27_Museum%29_-_geograph.org.uk_-_2140532.jpg)
- [Lady Stair's House upper storey and balcony - geograph.org.uk - 2140534.jpg](https://commons.wikimedia.org/wiki/File:Lady_Stair%27s_House_upper_storey_and_balcony_-_geograph.org.uk_-_2140534.jpg)
- [Lady Stair's House, Lady Stair's Close - geograph.org.uk - 2140530.jpg](https://commons.wikimedia.org/wiki/File:Lady_Stair%27s_House%2C_Lady_Stair%27s_Close_-_geograph.org.uk_-_2140530.jpg)
- [Makars' Court, Sir Walter Scott.jpg](https://commons.wikimedia.org/wiki/File:Makars%27_Court%2C_Sir_Walter_Scott.jpg)
- [Pavement poem (William Soutar) Writers Museum, Edinburgh.jpg](https://commons.wikimedia.org/wiki/File:Pavement_poem_%28William_Soutar%29_Writers_Museum%2C_Edinburgh.jpg)
- [Scottish Writers' Museum.jpg](https://commons.wikimedia.org/wiki/File:Scottish_Writers%27_Museum.jpg)
- [Seventeenth Century Door way - geograph.org.uk - 1597689.jpg](https://commons.wikimedia.org/wiki/File:Seventeenth_Century_Door_way_-_geograph.org.uk_-_1597689.jpg)
- [The Writers' Museum sign, Lady Stair's House.JPG](https://commons.wikimedia.org/wiki/File:The_Writers%27_Museum_sign%2C_Lady_Stair%27s_House.JPG)
- [Edinburgh , Lawnmarket - geograph.org.uk - 4959159.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_%2C_Lawnmarket_-_geograph.org.uk_-_4959159.jpg)
- [Edinburgh , Lawnmarket - geograph.org.uk - 4959177.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_%2C_Lawnmarket_-_geograph.org.uk_-_4959177.jpg)
- [Edinburgh , Lawnmarket - geograph.org.uk - 4959178.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_%2C_Lawnmarket_-_geograph.org.uk_-_4959178.jpg)
- [Edinburgh Townscape , The Lawnmarket, Royal Mile - geograph.org.uk - 2271346.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_Townscape_%2C_The_Lawnmarket%2C_Royal_Mile_-_geograph.org.uk_-_2271346.jpg)
- [Edinburgh. Brodie's Close. Deacon's House Cafe.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh._Brodie%27s_Close._Deacon%27s_House_Cafe.jpg)
- [Heritage of Scotland, Edinburgh - geograph.org.uk - 7304305.jpg](https://commons.wikimedia.org/wiki/File:Heritage_of_Scotland%2C_Edinburgh_-_geograph.org.uk_-_7304305.jpg)
- [Lawn Market - geograph.org.uk - 6034157.jpg](https://commons.wikimedia.org/wiki/File:Lawn_Market_-_geograph.org.uk_-_6034157.jpg)
- [Lawnmarket - geograph.org.uk - 3500934.jpg](https://commons.wikimedia.org/wiki/File:Lawnmarket_-_geograph.org.uk_-_3500934.jpg)
- [Lawnmarket tenement - geograph.org.uk - 2037170.jpg](https://commons.wikimedia.org/wiki/File:Lawnmarket_tenement_-_geograph.org.uk_-_2037170.jpg)
- [Lawnmarket tenement - geograph.org.uk - 2037177.jpg](https://commons.wikimedia.org/wiki/File:Lawnmarket_tenement_-_geograph.org.uk_-_2037177.jpg)
- [Lawnmarket Tenement - geograph.org.uk - 2516572.jpg](https://commons.wikimedia.org/wiki/File:Lawnmarket_Tenement_-_geograph.org.uk_-_2516572.jpg)
- [Lawnmarket tenements - geograph.org.uk - 3452247.jpg](https://commons.wikimedia.org/wiki/File:Lawnmarket_tenements_-_geograph.org.uk_-_3452247.jpg)
- [Lawnmarket, Edinburgh - geograph.org.uk - 3503671.jpg](https://commons.wikimedia.org/wiki/File:Lawnmarket%2C_Edinburgh_-_geograph.org.uk_-_3503671.jpg)
- [Lawnmarket, Edinburgh - geograph.org.uk - 3505279.jpg](https://commons.wikimedia.org/wiki/File:Lawnmarket%2C_Edinburgh_-_geograph.org.uk_-_3505279.jpg)
- [Lawnmarket, Edinburgh - geograph.org.uk - 3933474.jpg](https://commons.wikimedia.org/wiki/File:Lawnmarket%2C_Edinburgh_-_geograph.org.uk_-_3933474.jpg)
- [Lawnmarket, Edinburgh - geograph.org.uk - 6304975.jpg](https://commons.wikimedia.org/wiki/File:Lawnmarket%2C_Edinburgh_-_geograph.org.uk_-_6304975.jpg)
- [Lawnmarket, Edinburgh - geograph.org.uk - 8411844.jpg](https://commons.wikimedia.org/wiki/File:Lawnmarket%2C_Edinburgh_-_geograph.org.uk_-_8411844.jpg)
- [Shops at the Royal Mile, Edinburgh - geograph.org.uk - 505952.jpg](https://commons.wikimedia.org/wiki/File:Shops_at_the_Royal_Mile%2C_Edinburgh_-_geograph.org.uk_-_505952.jpg)
- [Tenements and Shops - geograph.org.uk - 1597778.jpg](https://commons.wikimedia.org/wiki/File:Tenements_and_Shops_-_geograph.org.uk_-_1597778.jpg)
- [The Lawnmarket, Royal Mile - geograph.org.uk - 2140516.jpg](https://commons.wikimedia.org/wiki/File:The_Lawnmarket%2C_Royal_Mile_-_geograph.org.uk_-_2140516.jpg)
- [Edinburgh - Edinburgh, Lawnmarket, 5 - 6 Riddle's Court, Bailie John Mcmorran's House - 20140421151841.jpg](https://commons.wikimedia.org/wiki/File:Edinburgh_-_Edinburgh%2C_Lawnmarket%2C_5_-_6_Riddle%27s_Court%2C_Bailie_John_Mcmorran%27s_House_-_20140421151841.jpg)
- [Riddle's Court - geograph.org.uk - 3677503.jpg](https://commons.wikimedia.org/wiki/File:Riddle%27s_Court_-_geograph.org.uk_-_3677503.jpg)
- [The view from David Hume's house, Riddle's Court - geograph.org.uk - 3258066.jpg](https://commons.wikimedia.org/wiki/File:The_view_from_David_Hume%27s_house%2C_Riddle%27s_Court_-_geograph.org.uk_-_3258066.jpg)
- [Window in Riddle's Court - geograph.org.uk - 7618352.jpg](https://commons.wikimedia.org/wiki/File:Window_in_Riddle%27s_Court_-_geograph.org.uk_-_7618352.jpg)
- [Entrance to Fisher's Close, Victoria Terrace - geograph.org.uk - 2143369.jpg](https://commons.wikimedia.org/wiki/File:Entrance_to_Fisher%27s_Close%2C_Victoria_Terrace_-_geograph.org.uk_-_2143369.jpg)
- [Fisher's Close Interior.jpg](https://commons.wikimedia.org/wiki/File:Fisher%27s_Close_Interior.jpg)
- [Fisher's Close, 17 November 2026 (01).jpg](https://commons.wikimedia.org/wiki/File:Fisher%27s_Close%2C_17_November_2026_%2801%29.jpg)
- [Fisher's Close, 17 November 2026 (02).jpg](https://commons.wikimedia.org/wiki/File:Fisher%27s_Close%2C_17_November_2026_%2802%29.jpg)
- [Fisher's Close, 17 November 2026 (03).jpg](https://commons.wikimedia.org/wiki/File:Fisher%27s_Close%2C_17_November_2026_%2803%29.jpg)
- [Fisher's Close, 17 November 2026 (04).jpg](https://commons.wikimedia.org/wiki/File:Fisher%27s_Close%2C_17_November_2026_%2804%29.jpg)
- [Fisher's Close, 17 November 2026 (05).jpg](https://commons.wikimedia.org/wiki/File:Fisher%27s_Close%2C_17_November_2026_%2805%29.jpg)
- [Fisher's Close, 17 November 2026 (06).jpg](https://commons.wikimedia.org/wiki/File:Fisher%27s_Close%2C_17_November_2026_%2806%29.jpg)
- [Fisher's Close, 17 November 2026 (07).jpg](https://commons.wikimedia.org/wiki/File:Fisher%27s_Close%2C_17_November_2026_%2807%29.jpg)
- [Fisher's Close, Lawnmarket - geograph.org.uk - 1338626.jpg](https://commons.wikimedia.org/wiki/File:Fisher%27s_Close%2C_Lawnmarket_-_geograph.org.uk_-_1338626.jpg)
- [Fisher's Close.JPG](https://commons.wikimedia.org/wiki/File:Fisher%27s_Close.JPG)
