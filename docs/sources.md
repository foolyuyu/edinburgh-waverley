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
