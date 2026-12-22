# Off-campus food, drink and hangouts. Run after bank_extra.py.
# One master list feeds every prompt. Names and addresses were checked against Overture Maps (December 2026 release).
# Line: tier|Name|other accepted forms|tags. Tags pick the prompts, and a digit after a tag sets a different tier there.
#   P University Avenue plazas   N near campus   B bar   C cafe   T bubble tea   D dessert   K breakfast
#   F chain   A East or Southeast Asian   W shawarma, kabob, Middle Eastern   Z pizza   X not in the restaurant prompt
OV = ["Overture Maps places, December 2026", "https://overturemaps.org/"]
FOOD_LIST = """
0|Mel's Diner|mels; mels; diner|P N K0
0|Lazeez Shawarma|lazeez; laziz; lazeez shawerma|P N W0
0|Williams Fresh Café|williams; williams cafe; williams coffee|P N C0 K1
0|Campus Pizza||P N Z0
0|Molly Bloom's|molly blooms irish pub; mollys; molly bloom|P N B0
0|Harvey's|harveys burgers|P0 N F1
0|Burger King|bk|P0 N F0
0|Subway|subway sandwiches|P1 F0
0|McDonald's|mcdonalds; mcds; mcdonald; maccas|F0 K0
0|Tim Hortons|tims; timmies|F0 C0 N0 K1
0|Starbucks|starbs|F0 C0 N0
0|Popeyes|popeyes louisiana kitchen; popeyes chicken|F0 N1
0|Kinton Ramen|kinton|A0
0|Chatime|chatime bubble tea|T0 N1
0|CoCo Fresh Tea & Juice|coco; coco bubble tea; coco tea|T0 N0
0|The Alley|the alley bubble tea|T0 P0 N1
0|Gong Cha|gongcha; gong cha tea|T0 N1
0|Phil's Grandson's Place|phils; phils grandsons; phil|B0 X
0|Pizza Pizza||Z0 F0
0|Beertown|beertown public house; beer town|B1
0|The Pub on King|pub on king; pubking|B0 N1
1|Shawerma Plus|shawarma plus|P N W0
1|Osmow's|osmows; osmows shawarma|N W0 F1
1|Mozy's Shawarma|mozys; mozy|N W1
1|Tahini's|tahinis; tahini|N W1
1|Burrito Boyz|burrito boys|N
1|Fat Bastard Burrito|fat bastards; fat bastard|N F1
1|Chungchun Rice Hotdog|chungchun; chung chun; korean hot dog; korean corn dog; rice hotdog|P N
1|Sweet Dreams Teashop|sweet dreams; sweet dreams tea|P N T0
1|Gol's Lanzhou Noodle|gols; gols lanzhou; gols noodles; lanzhou noodle; gols noodle|P N A0
1|Shinwa|shinwa asian cuisine|P N A1
1|Seoul Soul||P N A0
1|KEN Sushi House|ken sushi; kens sushi; kens|N A1
1|Kabob Hut|kebab hut|P N W0
1|Morty's Pub|mortys|B0 N1
1|Ethel's Lounge|ethels|B1 N1
1|Prohibition Warehouse|prohibition; the prohibition warehouse; prohib|B1
1|Dallas Night Club|dallas; dallas nightclub|B1 X
1|Wendy's|wendys|F0
1|KFC|kentucky fried chicken|F0
1|A&W|a and w; aw|F0
1|Taco Bell||F0
1|Dairy Queen|dq; dairy queen grill and chill|F0 D0 N1
1|Domino's Pizza|dominos|F1 Z0
1|Pizza Hut||F1 Z0
1|Little Caesars|little caesers; little caesar|F1 Z0
1|Papa Johns|papa john|F1 Z1 N1
1|Chipotle|chipotle mexican grill|F0
1|Swiss Chalet||F1
1|Boston Pizza|bostons pizza; bp|F1 Z1
1|Marble Slab Creamery|marble slab|P N D0
1|Menchie's|menchies; menchies frozen yogurt|N D0
1|Crumbl|crumbl cookies; crumbl cookie|D0
1|Famoso|famoso neapolitan pizzeria; famoso pizza|Z1
1|Daldongnae|daldongnae korean bbq; daldongnae bbq|A1
1|Gyubee Japanese Grill|gyubee; gyu bee; japanese bbq|N A1
1|Hot Star Large Fried Chicken|hot star; hotstar|N A2
1|Smoke's Poutinerie|smokes; smokes poutine|N F2
1|bb.q Chicken|bbq chicken; bbq village; bb q chicken|P N A1
1|Bao Sandwich Bar|bao; bao bar; bao sandwich; baos|N A1
1|Abe Erb||B1
1|East Side Mario's|east side marios; east side mario|F2
1|Tsujiri|tsujiri waterloo; tsujiri matcha|N D1 T2
1|Midnight Run Café|midnight run; midnight run cafe|C1 B3 N2
1|Princess Café|princess cafe; princess|C1
1|Seven Shores Community Café|seven shores; seven shores cafe; 7 shores|C1
1|Café 22|cafe 22; 22; cafe22|C1 D2
1|Second Cup|second cup cafe; second cup coffee|C0 F1 N1
1|Balzac's|balzacs; balzacs coffee|C1
1|Four All Ice Cream|four all; 4 all; 4all ice cream|D1
1|Pür & Simple|pur and simple; pure and simple|K1
1|Cinnabon||D1
1|Gino's Pizza|ginos|Z1 N2 F2
1|Yi Fang|yifang; yi fang fruit tea; yi fang taiwan fruit tea|T1 N2
1|Kung Fu Tea|kungfu tea|T1
1|heytea|hey tea|T1 N2
1|Machi Machi|machimachi|T1 P2 N2
1|Now Tea||T1 N2
2|Hakka Nation||P N
2|Aunty's Kitchen|auntys; aunties kitchen; aunty|P N
2|Mr. Panino's Beijing House|mr paninos; mr panino; paninos; beijing house|P N A
2|Izna Poké Plus|izna; izna poke; poke plus; izna ramen; izna japanese ramen and donburi|P N A
2|Kismet|kismet restaurant|P N
2|Slap Burgers|slap burger; slap|P N
2|Fresh Burrito||P N
2|Nuri Village|nuri|P N A
2|Home Garden Taste of Taiwan|home garden; taste of taiwan; home garden taiwan|P N A
2|D Spot Desserts|d spot; dspot|P N D1
2|Kickoff|kick off; kickoff waterloo; kickoff sports bar|P N B2
2|Brown Donkatsu|donkatsu; brown donkatsu waterloo|P N A
2|Kabob Shack|kebab shack|P N W1
2|The Bingsu|bingsu; the bingsu cafe; bingsu cafe|P N D1 T C2
2|Asakusa||P N A
2|Matsu Sushi|matsu|P N A
2|Mr. Sushi|mr sushi|P N A
2|Pita Factory||P N
2|Rani Chettinad|rani|P N
2|Farah Foods|farahs; farah|P N
2|Indian Sweet Master|sweet master|P N D3
2|Yunshang Rice Noodle|yunshang; yun shang|P N A
2|Pizza Nova||P Z1 F2
2|Pho Anh Vu|anh vu|P A
2|Hooland Café & Bistro|hooland; hooland cafe|N A3 C3
2|Popular Pizza|popular|N Z2
2|Pizza Depot||N Z2
2|Sugar Marmalade||N D2 T3
2|Foodie Fruitie||N A3 D3
2|Kabob Place||N W2
2|Yomie's Yogurt|yomies; yomies rice yogurt|N D2
2|Los Rolling Tacos|rolling tacos|N
2|DoughBox Woodfired Pizza|doughbox; dough box|N Z2
2|Kuro Restaurant & Bar|kuro|N A3 B3
2|Chef on Call||N
2|HomeTaste|home taste|N
2|Wilf's|wilfs; wilfs pub|N B2
2|Exclamation|exclamation waterloo|N A3
2|Red Swan Pizza|red swan|N Z2
2|AGHA Turkish Restaurant|agha; agha restaurant|N W2
2|THG's Hot Chicken|thg; thg hot chicken; thgs|N
2|Church's Texas Chicken|churchs; churchs chicken; churchs texas; texas chicken|N F2
2|Philthy Philly's|philthy phillys; philly cheesesteak|N F2
2|Meltwich|meltwich food co|N F2
2|Jersey Mike's|jersey mikes; jersey mikes subs|N F2
2|Mucho Burrito||N F2
2|Quiznos|quiznos sub|F2
2|Mr. Sub|mr sub; mrsub|N F2
2|Pita Pit||F2
2|Freshii||N F2
2|Thai Express||N F2 A2
2|Penny's Hot Chicken|pennys; pennys chicken|N
2|The Poke Box|poke box|N
2|Burger Factory||N
2|Great Food Hall|the great food hall|N
2|Kajun Chicken & Seafood|kajun; kajun chicken|N
2|The Chef Signature|chef signature|N
2|Mr. Puffs|mr puffs|N D1
2|BOWLD|bowld|N
2|Rosel's|rosels|N
2|The China Bowl|china bowl|N A3
2|Crossroads Board Game Café|crossroads; crossroads cafe|N C2
2|Pair A Dice Café|pair a dice; pair of dice|N C2
2|Kim's Kitchen|kims; kims kitchen halal chicken|N A2
2|Bhima's Warung|bhimas|N A2
2|King Tin|king tin restaurant|N A3
2|La Plouc Crêperie|la plouc; la plouc creperie|N D3 K3
2|Kentucky Bourbon & BBQ|kentuckys; kentucky; kentucky bourbon and bbq|N B2
2|Proof Kitchen & Lounge|proof; proof kitchen|N B2
2|Harmony Lunch||N K2
2|Don Pablo's Tacos & Tequila|don pablo; don pablos; don pablos tacos|N B3
2|1858 Caesar Bar|caesar bar; 1858|N B2
2|Barley Works|barley works bar and grill|N B2
2|Jane Bond||N B2
2|Solé|sole; sole restaurant and wine bar|N
2|Thirsty's Bar & Grill|thirstys|N B2
2|Phillip's Shawarma|phillips shawarma; phillips; philip shawarma|N W2
2|Ming's Chinese Restaurant|mings; mings chinese|N A3
2|The Cactus|cactus|N
2|Koh-I-Noor|kohinoor; koh i noor|N
2|China Garden|china garden restaurant|N A3
2|Hop House||B2 N3
2|Stark & Perri|stark and perri|B2
2|Crown Bar & Social|crown; the crown|B2
2|White Rabbit|the white rabbit|B2
2|Loloan Lobby Bar|loloan|B2 A3 N3
2|McCabe's|mccabes; mccabes irish pub|B1
2|Revive Karaoke Bar|revive; revive karaoke|B2 X
2|Rare Nightclub|rare; rare nightclub and events centre|B2 X
2|Sirens|sirens karaoke; sirens waterloo|B3 X
2|Pin Up Arcade Bar|pin up; pinup; pin up arcade; pinup arcade bar|B2 X
2|Room 47||B3 X
2|Empire Lounge|empire; empire nightclub|B2 X
2|E Sharp Karaoke Lounge|e sharp|B3 X
2|Maxwell's|maxwells; maxwells concerts and events|B2 X
2|Taco Farm||
2|Watami Sushi|watami|A2
2|Champa Kitchen|champa|A2
2|Jinzakaya||A2
2|Fire Wheels BBQ|fire wheels|A3
2|Symposium Café|symposium; symposium cafe|C2 K2 D3
2|Dosa Boyz|dosa boys|
2|Coffee Culture|coffee culture cafe|C2 K3
2|Poppy's Bagel and Bakery|poppys; poppys bagels; poppy bagels|C2 K2
2|Café 1842|cafe 1842; 1842|C2
2|BRCH|brch coffee|C2
2|Pilot Coffee Roasters|pilot; pilot coffee|C2
2|Bridgehead|bridgehead coffee|C2
2|Geo's Anticafé|geos; geos anticafe; anticafe; anti cafe|C3
2|Games on Tap|games on tap board game cafe|C2 B3
2|Cafe Pyrus|pyrus; cafe pyrus outpost|C1
2|Boardwalk Fries Burgers Shakes|boardwalk burgers; boardwalk fries; boardwalk|
2|WingsUp!|wings up|
2|Guac Mexi Grill|guac|
2|Crabby Joe's|crabby joes; crabby joes bar and grill|B3 F3
2|Home Style Diner|homestyle diner; home style|K1
2|Nougat Bakery|nougat|C3 D2
2|Empress of India|empress|
2|Piper Arms|pipers arms; the piper arms; pipers|B2
2|Ennio's Pasta House|ennios; ennios pasta|
2|Wild Wing||B3 F2
2|Sweet Lou's Cookies|sweet lous; lous cookies|D1
2|Copper Branch||F3
2|Score Pizza|score|Z1
2|Twice the Deal Pizza|twice the deal; double deal|Z2
2|The WORKS|the works burgers; works; the works craft burgers and beer; the works gourmet burger bistro|F2
2|Sweet & Savoury Pie Company|sweet and savoury; sweet and savoury pie|D2 C3
2|Korner Kitchen|corner kitchen|K1
2|21Fir|21 fir|B3
2|Duke of Wellington|the duke; the duke of wellington; duke|B2
2|Johnny Fresco|johnny frescos|
2|Ha Noi Viet Eatery|ha noi; hanoi; hanoi viet eatery|A3
2|Cinnaholic||D2
2|Hungry Ninja||A2
2|Wildcraft|wildcraft grill|
2|Baskin-Robbins|baskin robbins|D0 F2
2|barBurrito|bar burrito|F2
2|Mary Brown's|mary browns; mary browns chicken|F2
2|Indulgence|indulgence restaurant|K2
2|Granny Bonn's Fish & Chips|granny bonns; granny bonn|
2|The Bauer Kitchen|bauer kitchen; bauer; bauer bakery; the bauer bakery and cafe|C2
2|Distinctly Tea||C3
2|The Burger's Priest|burgers priest; burger priest|F2
2|State & Main|state and main|B2 F3
2|Firehouse Subs|firehouse|F2
2|Quesada|quesada burritos and tacos|F2
2|Sunset Grill||K1 F2
2|Stacked Pancake & Breakfast House|stacked; stacked pancake house; stack pancake|K1 F2
2|Jimmy the Greek||F2
2|Pickle Barrel||F3
2|Kelseys|kelseys original roadhouse|F2 B3
2|The Keg|keg; the keg steakhouse and bar|F1
2|Milestones||F2
2|Montana's|montanas; montanas bbq|F2
2|Sushi 99||A2
2|Ye's Sushi|yes sushi|A2
2|Eclipse Café|eclipse; eclipse cafe|C3 D2
2|Laura Secord||D1
2|Lindt|lindt chocolate shop|D2
2|Yogen Früz|yogen fruz|D2 F3
2|Snowday Bingsu Café|snowday; snow day; snow day bingsu; snowday bingsu|D2 T2
2|Noon Moment||T2 D2 N
2|Hero Tea||T2 P3
2|Xing Fu Tang|xingfutang|T1
2|Hazukido||T2 D3
2|Together Boba|together boba bubble tea|T2
2|Sharetea|share tea|T2
2|OneZo Tapioca|onezo; one zo|T2 P3
2|Presotea||T2
2|Sugar & Ice|sugar and ice|T3 D3
3|Panda Kitchen||P
3|Souper Hot Pot|souper hotpot|P A
3|Better Chef|better chef waterloo|P N A
3|Ye House|yehouse|P A
3|Mizu|mizu restaurant|P N A
3|Yummy Chongqing|chongqing noodles|P A
3|Roosters Fried Chicken|roosters|P
3|Song's Lamian|songs lamian; songs|N A
3|Naija Jollof|naija jollof waterloo; jollof|N
3|Manna's Food Express|mannas; mannas food|N
3|The RedBox|red box; redbox|N
3|BerryBir & Beans|berrybir; berry bir|N C3
3|Rock Paper Scissors||N
3|Bogda|bogda restaurant|N A
3|Toma's Pizza|tomas pizza; tomas|N Z3
3|Metro on King||N
3|Omni Palace||N A
3|Pasha Resto Lounge|pasha|N B3
3|Sultan's Mediterranean Grill|sultans; sultans grill|N W2
3|Sugar Baba Dessert Café|sugar baba|N D2
3|Sweet Loop Café|sweet loop|N D3
3|Mist Restaurant & Café|mist|N
3|Shelby's Legendary Shawarma|shelbys; shelbys shawarma|N W1
3|Jigglepuff Japanese Cheesecake|jigglepuff; jiggle puff; japanese cheesecake|N D2
3|The Sobo|sobo|N
3|241 Pizza|two for one pizza; 2 4 1 pizza|N Z2
3|Fratello Pizzeria|fratello; fratellos|N Z2
3|Eggholic||N K3
3|Samosa Hut|samosa hut co|N
3|Royal Paan||N
3|Cherry's Desserts & Café|cherrys; cherrys desserts|N D3
3|Roost||N B3
3|Failte Irish Pub|failte|B3
3|OnCoal|on coal|W3
3|Crystal Palace|crystal palace restaurant|A3
3|Bianca's Pizza|biancas|Z3
3|Cheez-Us Pizza|cheezus; cheezus pizza; cheesus|Z3
3|Gourmet Pizza Café|gourmet pizza|Z3
3|Bodega Rose||
3|King Street Trio|trio; king street trio uptown|
3|Zoup!|zoup|
3|Crumby's Pantry|crumbys; crumbys cookie dough|D3
3|Scoop du Jour||D3
3|Twin City Pizza||Z3
3|Urwa's|urwas|
3|YUMMY Burgers||
3|Jimmy's Feed Co.|jimmys feed|
3|Marbles|marbles restaurant|
3|iShawarma|i shawarma|W2
3|Miga|miga waterloo|A
3|Dirty Drip||C3
3|Mad Over Spices||
3|LaLa Social House|lala; lalas|B3
3|The Mini Bar|mini bar|B3
3|Grand Malabar|the grand malabar|
3|Covenant Café|covenant|C3
3|Ghost Light Café|ghost light|C3
3|Maison Kookoo|kookoo; maison kookoo bakery|C3
3|Dearborn Restaurant|dearborn|K2
3|Hangry Vegan||
3|4 Seasons Shawarma|four seasons shawarma|W3
3|Double Taste Shawarma|double taste|W2
3|5 Star Shawarma|five star shawarma|W3
3|Vivo Pizza + Pasta|vivo|Z2
3|Karahi Point||
3|Noodlebox|noodle box|A
3|Pierogi House||
3|Halibut House|halibut house fish and chips|
3|Chopped Leaf||F3
3|Pho Ben Thanh|ben thanh|A
3|MJ's Gourmet Pizza|mjs pizza; mjs|Z3
3|S&N Pizza House|s and n pizza|Z3
3|Davenport Pizza||Z3
3|St. George Restaurant|st george|K3
3|City Café Bakery|city cafe; city cafe bakery|C2
3|Medusa Shisha Bar|medusa|B3
"""
places = []
for line in FOOD_LIST.strip().splitlines():
    t, n, a, tags = line.split("|"); al = [x.strip() for x in a.split(";") if x.strip()]
    places.append({"n": n, "t": int(t), "a": list(dict.fromkeys(al)), "g": {x[0]: int(x[1]) if len(x) > 1 else int(t) for x in tags.split()}})
def tagged(tag, gem, drop=()):
    out = [{"n": p["n"], "t": 4 if p["n"] == gem else p["g"][tag], "a": list(p["a"])} for p in places if tag in p["g"] and p["n"] not in drop]
    assert any(a["t"] == 4 for a in out), (tag, gem); return out
restaurants = [{"n": p["n"], "t": 4 if p["n"] == "Pierogi House" else p["t"], "a": list(p["a"])} for p in places if "X" not in p["g"]]
cap3 = lambda L: [dict(a, t=min(3, a["t"])) for a in L]
WID = ["restaurant","food","pizza","shawarma","sushi","ramen","burgers","chinese food","indian food","korean food","noodles","bubble tea","ice cream","breakfast"]
OK_CLOSED = "Places open and close often, so a real spot may be missing."
new("y-food",5,"The city","Name an off-campus place to eat in Waterloo.",[OV]+S("visit city plaza1"),restaurants,["Kinton Ramen","Famoso","Bao Sandwich Bar"],"Restaurants, cafés, chains and dessert shops all count.",WID,{"brubakers":"That one is on campus.","mudies":"That one is on campus."})
new("y-near",2,"Food","Name a place to eat or drink that's a short walk from campus.",[OV],tagged("N","Manna's Food Express"),["Gol's Lanzhou Noodle","KEN Sushi House"],"Think University Avenue, Phillip Street, Lester Street, Columbia Street and King near University.",WID,{"brubakers":"That one is on campus.","mudies":"That one is on campus."})
new("f-plaza",2,"Food","Name a place to eat or drink in the University Avenue plazas beside campus.",[OV,FLEXP]+S("plaza1 plaza2"),tagged("P","Better Chef"),["Gol's Lanzhou Noodle","Shinwa"],"This covers 140 to 170 University Avenue West.",WID,{"tim hortons":"Tim Hortons is on campus, not in the plaza."})
new("y-asian",2,"Food","Name a place in Waterloo for sushi, noodles, or Korean, Chinese or Thai food.",[OV]+S("visit"),tagged("A","Song's Lamian"),["KEN Sushi House","Bao Sandwich Bar"],"Other East and Southeast Asian restaurants count too.",WID)
new("y-chain",2,"Food","Name a restaurant or fast food chain with a location in Waterloo.",[OV],tagged("F","Copper Branch"),["Swiss Chalet","Harvey's"],"Fast food, coffee and sit-down chains all count.",WID,{"five guys":"It isn't in the December 2026 map data for Waterloo.","arbys":"It isn't in the December 2026 map data for Waterloo."})
new("y-shawarma",2,"Food","Name a place in Waterloo for shawarma or kabobs.",[OV]+S("plaza1"),tagged("W","OnCoal"),["Mozy's Shawarma","Tahini's"],"Turkish and Persian restaurants count too.",["shawarma","kabob","kebab"],{"shawarma hub":"That one is on campus."})
new("y-pizza",5,"The city","Name a pizza place in Waterloo.",[OV],tagged("Z","Cheez-Us Pizza"),["Famoso","Papa Johns"],"Chains count.",["pizza"])
new("y-break",5,"The city","Name a place in Waterloo to get breakfast or brunch.",[OV],tagged("K","La Plouc Crêperie"),["Pür & Simple"],"Diners, cafés and chains with a breakfast menu count.",["breakfast","brunch","diner"])
new("y-sweet",5,"The city","Name a place in Waterloo for dessert or ice cream.",[OV],tagged("D","Scoop du Jour"),["Tsujiri"],"Cookies, cakes, frozen yogurt and crêpes count.",["ice cream","dessert","cookies","frozen yogurt","cake"])
new("f-boba",5,"The city","Name a bubble tea shop in Waterloo.",[OV]+S("yelp visit"),tagged("T","Presotea"),["Machi Machi","Yi Fang"],"Shops that sell bubble tea along with other things count.",["bubble tea","boba","tea"])
new("y-bars",5,"The city","Name a bar, pub, club or karaoke spot in Waterloo Region.",[OV]+S("city visit town"),tagged("B","21Fir"),["Ethel's Lounge","Prohibition Warehouse"],"Restaurants with a bar count if people go there for drinks.",["bar","pub","karaoke","club"],{"bomber":"The Bombshelter Pub was on campus. Try one in the city.","bombshelter":"The Bombshelter Pub was on campus. Try one in the city."})
new("y-cafe",5,"The city","Name an off-campus café or bakery in the Waterloo area.",[OV]+S("study visit"),tagged("C","Ghost Light Café"),["Seven Shores Community Café","Balzac's"],"Coffee chains and board game cafés count.",["cafe","bakery","coffee"])
FUN = parse("""
0|Bowling|bowling alley; splitsville; splitsville bowl; victoria bowling lanes
0|Uptown Waterloo|uptown
0|Movie theatre (Galaxy, Landmark)|movies; movie theatre; cinema; galaxy cinemas; galaxy; landmark cinemas; landmark; cineplex; the movies
0|Escape room|escape rooms; kw escape; trapped; escapology; adventure rooms
1|Downtown Kitchener|downtown kitchener; dtk
1|Pool hall|pool; pool halls; billiards; 24 billiards; the break room; break room
1|Arcade|arcades; uniclaw; uni claw; pin up arcade bar; pin up; claw machines; d zone
1|Karaoke|sirens; e sharp karaoke; ktv
1|Skating rink in Uptown|skating; ice skating; public square rink; waterloo public square; public square; ice rink; skating rink
1|Rock climbing gym|rock climbing; climbing; grand river rocks; climbing gym; bouldering
1|Board game café|board games; board game cafe
1|Mini golf|putt social; mini putt; minigolf
2|The Boardwalk|boardwalk
2|Bingemans|bingemans big splash; big splash
2|Virtual reality arcade|ctrl v; vr arcade; virtual reality; mirage vr
2|Pottery studio|pottery; pottery painting
2|Roller skating|indoor roller skating; roller rink
2|RIM Park|
2|Golf course|golf; grey silo; golfing; grey silo golf course
2|Waterloo Memorial Recreation Complex|rec complex; memorial rec complex; waterloo rec
3|Belmont Village|
3|iDarts|idarts waterloo; darts
3|Cambridge Butterfly Conservatory|butterfly conservatory
""")
def notdupe(L, *skip): return [dict(copy.deepcopy(a)) for a in L if a["n"] not in skip]
hang = FUN + cap3(notdupe(tagged("B","21Fir"), "Pin Up Arcade Bar", "Sirens", "E Sharp Karaoke Lounge", "Games on Tap", "Crabby Joe's", "Kelseys", "State & Main", "Wild Wing", "Pasha Resto Lounge"))
have = {a["n"] for a in hang}
hang += [a for a in cap3(notdupe(tagged("C","Ghost Light Café"), "Tim Hortons", "Second Cup")) if a["n"] not in have]
have = {a["n"] for a in hang}
hang += [a for a in cap3(notdupe(tagged("D","Scoop du Jour")) + notdupe(tagged("T","Presotea"))) if a["t"] < 2 and a["n"] not in have]
seen_ = set(); hang = [a for a in hang if not (a["n"] in seen_ or seen_.add(a["n"]))]
hang += cap(notdupe(parks + shops + arts, "The Grand River", "University Shops Plaza", "Kitchener Market")) + parse("1|Kitchener Market|\n1|University Shops Plaza|the plaza; university plaza; plaza\n1|St. Jacobs|\n4|Waterloo Central Railway|central railway; steam train")
for a in hang: a["t"] = 4 if a["n"] == "Waterloo Central Railway" else min(3, a["t"])
owner = {}                                   # a short form shared by two places goes to the first one
for a in hang:
    a["a"] = [x for x in a["a"] if owner.setdefault(x, a["n"]) == a["n"]]
new("y-hang",5,"The city","Name a place to hang out off campus in Waterloo Region.",[OV]+S("city visit town free study must"),hang,["Princess Cinemas","Escape room"],"Parks, malls, cafés, bars, museums and activities all count.",["park","mall","bar","cafe","museum","market","restaurant","theatre"])
for q in Q: q["slot"] = {"y-pizza":2,"y-break":2,"y-sweet":2}.get(q["id"], q["slot"])
