"""Shared finish schedule. Swatches are sRGB. The shader builder converts them to scene linear."""
chips={}
def shades(lst,rough=.58,metal=0):
    for name,color in lst.items():chips[name]=(color,rough,metal)
shades({'Ashlar':'998a78','Whinstone':'74695d','Smoke':'665e53','Dressed':'b2a18b','Stuart':'877967','Royal':'a49175','Pale':'b9afa0','Close':'655e54','Silver':'918a82','Station':'b2a595','Basalt':'56534e','Soot':'423f3a','Repair':'b3a189','Sand':'a18e75','Whitewash':'e5d9c2','Granite':'797772','Sill':'a79c8d','Band':'7b7060','Base':'625a4d','Coping':'867d6e','Coal':'3c3833','Damp':'505045','Rubble':'696450','Brick':'84513f','Rosy':'a97c61','Weather':'756858','Pot':'ab7151','Redpot':'935d43','Pallor':'aea696','Roof':'414249','Blue slate':'3a4049','Leaded':'51575b','Zinc':'65696a','Copper':'547b77','Cap':'747069','NewTown':'a8a194','Flag':'827b72','Flag B':'756d62','Flag C':'8f8370','Flag D':'736f69','Walk':'837e76','Grout':'413f3e','Kerb':'827d74','Kerb B':'9a958b','Kerb C':'65605c','Asphalt':'484747','Patch':'333335','Setts':'605c58','White paint':'ddd9cb','Ochre paint':'c6a650','Old lines':'bda371','Studs':'efeccd','Earth':'3b3328','Grass':'475134','Moss':'5f6245','Mulch':'4a3f32','Woodland':'313d2d','Ballast':'494441','Render':'b7aa92','Pumice':'bfb9ae','Tunnel':'292421','Trackbed':'38373a','Shadows':'15130f','Soffit':'4b4236','Joint':'443e38','Flashing':'474749','Bank':'a2937f','North':'928474','Plinth':'60594e'})
shades({'Wood':'563d2d','Wood B':'70513b','Door':'2b3834','Claret':'541f24','Blue':'253547','Forest':'213f39','Putty':'c8bba2','Sash':'d5d3ca','Sash B':'bab5a4','Sash dark':'453e36','Sash black':'24211d','White':'e5e1d1','Charcoal':'242528','Black':'141516','Carmine':'822e26','Petrol':'2d5556','Turquoise':'3c7876','Cream':'ece0c7','Indigo':'1f2937','Taxi':'111417','Grape':'392b43','Pine':'233328','Prussian':'223443','Oxblood':'631d20','Peacock':'1b3644','Grey':'697071','White rail':'cccac1','Notice':'b7aa8d','Signal red':'b02927','Ochre':'dfab36','Red':'af3026','Sign blue':'214a79','Poster':'b7885f','Saltire':'195680','Violet':'513c52','Amber':'ad6a2c','Orange':'ce5b25','Books':'775e46','Luggage':'592e23','Porcelain':'d8ccaf','Glaze green':'284737','Highland':'49322c','Blue box':'283e50','Jade':'386153','Ivory':'d5d1b7','Slate paint':'51535a','Copper paint':'607b71','Cycle':'8b4a34','Shop wall':'97744f','Ceramic':'d6d2bc'},.35)
shades({'Iron':'323335','Iron green':'2d3937','Iron dark':'18191a','Pipe':'2d2d2b','Cast':'313130','Steel':'818486','Nickel':'b5b5b2','Brass':'ab8549','Gilt':'d8b577','Rail':'666265','Tin':'797972','Bronze':'5a4d3c','Patinated bronze':'3e504e','Gunmetal':'454544','Lantern':'2b2a25','Cover':'423c37','Edge':'545555','Rust':'5f4431','Tarnish':'856446','Gold':'b28c52','Sign':'7a7c77'},.34,.68)
shades({'Shut':'211f1c','Cavity':'100f0e','Deep':'191715','Curtain':'988775','Linen':'beb4a4','Umber':'53453c','Blind':'7e6d59','Curtain blue':'4c535a','Shutter':'51453a','Curtain dark':'373233','Shadow':'26211e','Interior':'453629','Floor':'594638','Leather':'624431','Paper':'cab894','Canvas':'bdae96','Cushion':'725136','Olive':'524e37','Bike rubber':'21201f','Cotton':'d8cead','Tarmac dark':'242222','Cabin':'191b19','Pulp':'b78a4c','Lace':'d6c9ad','Velvet':'693d37','Café':'70503c'},.84)
shades({'Pane':'202730','Pane pale':'343940','Pane blue':'22303b','Pane warm':'393029','Pane grey':'2b2d2d','Mirror':'4c5357','Skylight':'7b8b91','Train glass':'34494f','Bottle':'263428','Shop glass':'171511','Wet glass':'282929','Glass':'1f252d','Rail glass':'4a555b'},.137,.31)
shades({'Leaves':'485635','Leaves B':'657437','Leaves C':'726734','Leaves D':'2c3a2b','Leaves E':'787948','Holly':'26352a','Bark':'3e372e','Bark light':'685846','Trunk':'39352b','Branch':'353126','Fallen':'97612b','Fallen B':'76442a','Fallen C':'af8139','Ivy':'414f2e','Lime':'869050','Heather':'744657','Flower':'b8a2b2','Oat':'b09355','Fern':'5b682f','Lichen':'77805e','Foliage':'485338','Spruce':'2a392e','Stone moss':'5b593f'},.69)
shades({'Wool':'433e37','Ink':'26272b','Raincoat':'ae7230','Denim':'344251','Puffer':'35383b','Hair':'39281c','Skin':'aa755b','Skin B':'7d5444','Skin C':'be8e78','Wine':'683138','Teal':'25474b','Bottle green':'313f32','Shoe':'241e1b','Navy':'262f3b','Muted':'645b4c','Red coat':'89372b','Sweater':'74716a','Tartan':'4c5957','Stone coat':'817970','Hat':'604437','Russet':'964527','Fog':'8c8d86'},.72)
emission={
 'Warm':('ffb877',1.1),'Lampshade':('ffb56e',3.8),'Filament':('ffd08c',12.0),'Brass glow':('fdb063',2.0),'Gas':('ffce8d',8.5),'Shop light':('ffe2a9',4.4),'White light':('f8f2da',3.8),'Honey':('ffb86f',.46),'Curtain glow':('ffb97a',.69),'Soft':('f6c395',.34),'Lit':('ffc183',1.25),'Office':('ffecd8',.72),'Cafe glow':('ffc492',1.5),'Coal fire':('ff9146',2.2),'Daylight':('dfebfa',.51),'Beacon':('ffb33c',3.4),'Sign glow':('fff0d7',1.65),'Brake':('ff3528',3.5),'Lamp red':('ff3c28',4.5),'Lamp green':('51e3a1',3.5),'Clock face':('ffecc1',.87),'Screen':('9abbce',.5)}
for n,(h,e) in emission.items():chips[n]=(h,.41,0)
shades({'Sett A':'585652','Sett B':'544e48','Sett C':'605e5a','Sett D':'555556','Sett E':'72695b'},.326)

shades({'Pane chapel':'263442','Pane smoked':'383133'},.204,.28)
shades({'Leaves A':'58673b','Sycamore':'70773c','Copperleaf':'815435','Russet leaf':'8b4e27','Senescent':'a57931'},.636)

shades({'Crossing blocks':'898583','Road joint':'363435','Surface repair':'393737','Blackened gutter':'3f4041','Paving repair':'a39884','Worn red':'733b2e','Tar':'2d2a29'},.465)
shades({'GPO red':'9b201b','Post red':'ae231c','Council black':'222524','Hinges':'252a2b','Sand paint':'cdc296','Cobalt':'103969','Payphone':'263541','Milk':'e1ddce','Barrier yellow':'c39633','Blue enamel':'163866','Roadsign':'eceae3','Flagstone':'75746f','Enamel green':'26453c','Reflector':'b63a31','Damaged':'563f33','New blue':'315168','Ink blue':'23344b','Salt white':'e2ded3','Bottle brown':'775230','Red flower':'a52d31','White flower':'dbcfae','Tour':'a73538','Petals':'b37489','Lit glass':'99b3b2','Open':'bfcada'},.413)
shades({'Opal':'f1eee2','Parchment':'cec1a6','Printed':'a1aaac'},.59)
shades({'Stainless':'9a9d9b','Chain':'71726f','Reflective':'b4b7b5','Hub':'c4c5be'},.225,.79)
shades({'Bakelite':'111519','Bottle glass':'293632','Clear varnish':'362d23','Piano':'242527','Black rubber':'262423'},.235)
emission.update({'Cool screen':('a0ccb9',.53),'Porcelain globe':('ffe1af',1.33),'Mantle light':('ffe4bd',2.643)})
for n in ('Cool screen','Porcelain globe','Mantle light'):chips[n]=(emission[n][0],.27,0)

# Coachwork and vehicle interiors. Paint receives a weathered clearcoat in Cycles.
coachpaint={'Cab black':'10171a','Cab petrol':'1b4a50','Estate slate':'444e57','Van white':'d1d1c8','Maroon':'752734','Livery cream':'dcd2b9','Hatch blue':'203755','Hatch red':'742d26','Cab blue':'143146','Glass black':'13191b','Cab trim':'242425','Slate silver':'81827f','Bus slate':'232b2a','Prism':'b7cecc'}
shades(coachpaint,.239,.31)
shades({'Windshield':'102234','Cab glass':'162736','Bus glass':'1c3033','Van glass':'192b34','Mirror glass':'666965','Rear glass':'1b292e','Headlight':'a6a293','Marker glass':'5f1511','Indicator':'cc6420'},.132,.26)
shades({'Tyre':'19191a','Sidewall':'201f1f','Wheel arch':'0d0d0e','Headrest':'363337','Upholstery':'433f3b','Elastic':'0f0e0c','Wheel liner':'252423','Brake disk':'47474a','Rubber':'191b1e','Oil':'33302b','Carbon':'111319','Blue fabric':'303c48'},.57)
emission.update({'Front running':('ffe6bc',2.5),'Cab for hire':('fdbc46',1.89),'Running red':('db190f',1.174),'Side amber':('ff7c22',.87),'Bus display':('f6b237',1.863)})
for n in ('Front running','Cab for hire','Running red','Side amber','Bus display'):chips[n]=(emission[n][0],.214,.145)
skin_tones={'Skin D':'9d654b','Skin E':'694434','Skin F':'b17760','Skin G':'be8c70','Skin H':'c79778','Skin I':'81503d','Skin J':'532f24','Lip':'864c3d','Lip B':'61362d','Hands':'ad715b'}
shades(skin_tones,.557)
shades({'Chestnut hair':'48281b','Fair hair':'8a6e44','Copper hair':'63351d','Dark hair':'211b19','Black hair':'171718','Silver hair':'747374','Blond hair':'957550','Brow':'38231b','Eye':'392e25','White eye':'b29e89','Iris':'34383a','Pupil':'171717','Hairlight':'865941'},.52)
cloth={'Charcoal wool':'313134','Blue wool':'252f40','Indigo denim':'283849','Grey cotton':'777470','Khaki twill':'746a54','Oat cashmere':'b4a287','Red mac':'9f3029','Rubberised navy':'1b222e','Dijon':'a76925','Black wool':'1e1d21','Leaf coat':'324539','Calico':'d4ccc0','Berry':'6c263b','Walnut':'4a3227','Stone grey':'575655','Duffel':'635143','Peacoat':'182331','Scottish blue':'2d4857','Sea wool':'344e50','Plum':'473449','Cargo':'37362d','Heather wool':'66555d','Umbrella navy':'192537','Umbrella red':'792030','Umbrella moss':'253e37','Black silk':'19181c','Bottle silk':'193440','Green tartan':'28372e','Espresso':'2b211c','Waxed cotton':'4c4934','Saffron':'bd6422','Blue jeans':'354961','Windshell':'262d3c','Dove':'958b7f','Mid grey':'484649','Stitching':'777061','Forest tartan':'243b35','Silk scarf':'9d7b65','Marine':'263444','Stone knit':'978776','Felt':'483d37','Oxblood wool':'5c2d31','Scarlet':'a92d24','Slate wool':'414550','Terra':'894c30'}
shades(cloth,.68)
shades({'Satchel':'71432a','Vintage leather':'4d3426','Oiled boot':'36251e','Laced boot':'1c1919','Dark leather':'251e1d','Trainers':'3d3936','Boot sole':'1e1c1a','Laces':'776857','Fastener':'262423','Prescription':'252428','Backpack':'292d31','Brown bag':'53362b'},.36)

shades({'Signal box':'656766','Tan paving':'a18f75'},.57)
shades({'Dun leaf':'806138','Soaked leaf':'714527','Mud':'3c3326','Dead oak':'a68647','Tyres on tar':'454444'},.393)

shades({'Brushed aluminium':'adb2ae','Enamel ivory':'e3dbbf'},.212,.59)
shades({'Bitter':'342016','Honey whisky':'99511f'},.12,.23)
shades({'Bread':'cc8b42','Golden crust':'a6602b','Coffee sack':'b18f5f'},.61)

shades({'Smoked ashlar':'534a3f','Belfry stone':'413933','Lothian stone':'8d745f',
        'Pale ashlar':'a79680','Castle dressing':'907658','Gatehouse red':'936449',
        'Castle stone':'796f62','Castle rubble':'655f53','Rock face':'494641'})
emission.update({'Vent red':('fa7735',.283),'Vent gold':('f79d54',.388)})
shades({'Vent red':'fa7735','Vent gold':'f79d54'})
shades({'Vermilion':'ce2414','Hub red':'a71a0f'},.376)
# Pigmented masonry and the changing colour of the joinery below Victoria Terrace.
bowpaint={
    'Bow blue':'1477bb','French blue':'14459f','Kingfisher':'138992','Lake turquoise':'1faeb4',
    'Malachite':'174843','Bow ink':'22334b','Bow grey':'656a76','Pigeon grey':'757779',
    'Books blue':'647ac0','Quaker sage':'a6aaa1','Trades blue':'455a83','Parma':'50468a',
    'Plaster pink':'b63971','Oink pink':'d94b8d','Clove brown':'402a29',
    'Forty orange':'ee884a','Ochre lime':'e2b453','Bone white':'e6dfcd',
    'Bow vermilion':'d23423','Bow red':'b01c21','Heather lime':'946671','Marmalade':'da593f',
    'Fired ochre':'c07453','Leith red':'a84637','Church door':'982329','Writers white':'cabfa8',
    'Oxide green':'375851','Violet slate':'474157','Faded buff':'cbb797',
}
shades(bowpaint,.412)
shades({'Dumfries':'b4715b','Pink sandstone':'b67d6b','Red stone':'a36a57','Lime harl':'cbb997',
        'Door stone':'998576','Faded stucco':'c4aea2'},.65)
shades({'Dragon blue':'297285','Dragon edge':'59a1ab','Dragon shadow':'1e4b54','Oxidised green':'649083'},.395,.49)
shades({'Waxed rind':'c79955','Farmhouse':'dbcba1','Wine wax':'6f2c25','Burlap':'a69876','Wax paper':'e7dbc0'},.52)
