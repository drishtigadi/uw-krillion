# Prompts added for the full game: co-op, food by location, housing, clubs, sports and the city. Run after bank_more.py.
# Tier numbers: 0 Common, 1 Uncommon, 2 Rare, 3 Deep Cut, 4 One in a Krillion.
SRC = {k: [t, (u if u.startswith("http") else U + u)] for k, t, u in [
 ("study","Where to study","future-students/missing-manual/student-life/where-study"),("best","Best places to study on campus (2018)","writing-and-communication-centre/blog/best-places-study-campus"),
 ("land","10 Waterloo landmarks","news/10-waterloo-landmarks-shape-student-experience"),("tour","Self-guided tour","current-graduate-students/incoming-students/self-guided-tour"),("lingo","Campus terminology","future-students/welcome/campus-lingo"),
 ("word","Waterloo Magazine word search","alumni/wordsearch"),("v1","Village 1","campus-housing/residences/v1"),("rev","Ron Eydt Village","campus-housing/residences/rev"),("mkv","Mackenzie King Village","campus-housing/residences/mkv"),("uwp","UW Place","campus-housing/residences/uwp"),
 ("res","Residence overview","future-students/residence"),("ourres","Our residences","campus-housing/residences"),("stream","Co-op study/work sequences","engineering/undergraduate-students/co-op-experience/co-op-study-sequences"),("seq","Co-op work/study schedules","future-students/co-op/study-work-sequences"),
 ("coop","Co-op programs","future-students/co-op"),("jobs","Sample co-op jobs","future-students/co-op/sample-co-op-jobs"),("play","PlayStation, Amazon and Tesla co-op story","co-operative-education/blog/compiling-success-lessons-playstation-amazon-and-tesla"),("hima","Google co-op story","co-operative-education/blog/post/ground-to-google-in-two-years-himas-coop-journey"),
 ("a25","2025 Co-op Students of the Year","co-operative-education/co-op-student-awards/co-op-student-year-awards/2025-recipients"),("a24","2024 Co-op Students of the Year","co-operative-education/co-op-student-awards/co-op-student-year-awards/2024-recipients"),("a19","2019 Co-op Students of the Year","co-operative-education/co-op-student-awards/co-op-student-year-award-recipients"),
 ("cel","Co-op honourable mentions","co-operative-education/news/celebrating-co-op-achievements"),("shop","Shopify employer story","hire/news/shopping-innovation-e-commerce-giant-hinges-growth-employee"),("snap","Snapcommerce co-op story","news/global-impact/co-op-students-play-integral-role-canadas-fastest-growing"),
 ("csc","Student-made co-op data (unofficial)","https://csclub.uwaterloo.ca/~s455wang/vlyubine/companies/"),("csp","2022 CS class profile (student-made)","https://csclub.uwaterloo.ca/classprofile/2022/coop/"),
 ("cnd","Science CnD","science-society/science-cnd"),("es","ES Coffee Shop","environment-students-society/welcome-es-coffee-shop"),("visit","Visiting Waterloo","future-students/missing-manual/student-life/visiting-waterloo"),("town","The ultimate student town","future-students/missing-manual/student-life/waterloo-ultimate-student-town"),
 ("free","Six free things to do","future-students/missing-manual/student-life/six-free-things-do-waterloo-region"),("city","A city to call home","future-students/student-life/life-city-waterloo"),("wclub","Warrior Recreation sports clubs","https://athletics.uwaterloo.ca/sports/2012/9/4/Warrior_Recreation_Clubs.aspx"),
 ("intra","Intramurals","https://athletics.uwaterloo.ca/sports/2022/4/27/intramurals.aspx"),("sport","Sports and recreation","future-students/student-life/sports-recreation"),("clubs","Clubs and activities","future-students/student-life/clubs"),("clubw","Clubs at Waterloo","future-students/missing-manual/student-life/clubs-waterloo"),
 ("wusa","WUSA club listings (read through search results)","https://clubs.wusa.ca/club_listings"),("health","Student life in Health","future-students/student-life/health"),("mathl","Student life in Mathematics","future-students/student-life/mathematics"),("ent","Entrepreneurship","future-students/student-life/entrepreneurship"),("facts","Quick facts","about/facts"),
 ("meng","Engineering alumni medals","engineering/alumni-achievement-medal-past-recipients"),("mstar","Engineering rising star medals","engineering/rising-star-alumni-achievement-medal-past-recipients"),("mmath","Mathematics alumni medals","math/alumni-friends/faculty-mathematics-alumni-awards/gallery-past-recipients/recipients-faculty-mathematics-alumni-achievement-medal"),
 ("ion","ION light rail (Grand River Transit)","https://www.grt.ca/en/ion-light-rail.aspx"),("iw","Iron Warrior: Waterloo traditions","https://iwarrior.uwaterloo.ca/2026/06/29/52637/the-ridges-the-rites-and-the-rust-university-of-waterloo-traditions/"),
 ("plaza1","Halal restaurants at University Shops Plaza (third party)","https://halalfoodpass.ca/university-shops-plaza-waterloo/"),("plaza2","University Shops Plaza listing (third party)","https://restaurantguru.com/University-Shops-Plaza-Waterloo-ml"),("yelp","Yelp bubble tea list (third party)","https://www.yelp.ca/search?cflt=bubbletea&find_near=university-of-waterloo-waterloo"),
 ("off","Best places to live near Waterloo (third party, 2021)","https://campusguides.ca/2021/09/03/best-places-to-live-at-near-the-university-of-waterloo/"),("off2","Student Housing Canada (third party)","https://studenthousingcanada.ca/institution/university-of-waterloo/"),("must","Waterloo Region attractions","https://explorewaterloo.ca/2026/06/waterloo-regions-must-see-attractions/")]}
S = lambda s: [SRC[k] for k in s.split()]
FS, FLEXP = FOOD[0], ["Flex Partners", U + "food-services/about-us/flex-partners"]
DROP = {"h-eng","h-laws","h-let","h-new","h-old","p-envhealth","f-all"}
Q[:] = [q for q in Q if q["id"] not in DROP]
def new(id, slot, cat, q, src, block, clever, hint="Short forms count.", vague=(), nope={}):
    add(slot, id, cat, q, hint, src if isinstance(src, list) else S(src), parse(block) if isinstance(block, str) else block, clever, vague, nope)

# ---- campus
new("k-study",0,"Campus","Name a place on campus where you could study.","study best land tour","""
0|Dana Porter Library|dp; dana porter; porter; dana porter library first floor
0|Davis Centre Library|dc; dc library; davis centre; davis library
0|Student Life Centre (SLC)|slc
0|Mathematics & Computer Building (MC)|mc; math building; mc classrooms; mc lecture rooms
0|Pearl Sullivan Engineering (E7)|e7; pse; engineering 7
1|Quantum-Nano Centre (QNC)|qnc; qnc basement; quantum nano centre
1|Science Teaching Complex (STC)|stc; stc second floor
1|Environment 3 (EV3)|ev3; environment 3
2|MC Comfy Lounge|comfy lounge; math comfy; comfy; the comfy
2|Arts Quad|
2|Hagey Hall Arts Hub|arts hub; hagey hub; hagey hall; hh
2|CMH Great Hall|cmh; claudette millar hall; great hall
2|Modern Languages (ML)|ml; modern languages
2|Mathematics 3 (M3)|m3; math 3; m3 quiet study room
2|PAS classrooms|pas
2|Starbucks (Health Expansion Building)|starbucks; exp; health expansion building
3|Environment Courtyard (EV1)|environment courtyard; ev1 courtyard; ev1; environment 1
3|ES Coffee Shop Lounge|es coffee shop; es lounge
3|Funcken Café (St. Jerome's)|funcken cafe; funcken; st jeromes
4|Grad Lounge (SLC 3216)|grad lounge; graduate lounge
""",["Quantum-Nano Centre (QNC)"],"Libraries, lounges and buildings all count.",["library","cafe","lounge","classroom"])
new("k-out",0,"Campus","Name an outdoor spot or landmark on campus.","land lingo word sport tour iw","""
0|Ring Road|
0|Arts Quad|
0|The goose nests|geese; goose nest; goose nests
1|Columbia Lake|
1|Porcellino the boar|porcellino; boar; the boar; boar statue; arts boar
1|Warrior Field|
1|University of Waterloo ION station|ion station; ion stop; lrt station; ion
1|Overhead bridges between buildings|bridges; bridge; skywalks
2|Peter Russell Rock Garden|rock garden
2|BMH Green|bmh; matthews hall green
2|Grad House|graduate house
2|MC patio|
2|Indigenous Outdoor Gathering Space|outdoor gathering space; indigenous gathering space
3|Brubacher House|
3|Beach volleyball courts (Columbia Icefield)|beach volleyball courts; beach volleyball; volleyball courts
4|Disc golf course|disc golf; frisbee golf
""",["Porcellino the boar"],"Roads, statues, lakes and courts count.")
new("k-mascot",3,"Traditions","Name a mascot or symbol from Waterloo, one of its faculties or a residence.","word v1 rev mkv uwp","""
0|King Warrior|warrior; the warrior; warriors
0|The Rigid Tool (Engineering)|the tool; tool; rigid tool; ridgid tool; wrench; pipe wrench
0|Pink Tie (Mathematics)|pink tie; the pink tie; math tie
1|Porcellino (Arts)|porcellino; boar; the boar; wild boar
2|Big Banana (Environment)|big banana; banana; the banana
2|Cobalt (Science)|cobalt; dinosaur; dino
2|Ahssie (Health)|ahssie; kangaroo; aussie
3|V1 Groundhog|groundhog
3|MKV Crown|crown
3|REV Moustache|moustache; mustache
4|UWP Unicorn|unicorn
""",["Porcellino (Arts)"],"You can name the mascot or what it is.",nope={"goose":"The goose is flattered. It isn't on the official list.","mr goose":"The goose is flattered. It isn't on the official list."})
new("k-slc",0,"Campus","Name something you can find inside the Student Life Centre.",S("tour lingo")+[FS,FLEXP],"""
0|Tim Hortons|tims; timmies
0|Food court (Brubakers)|food court; brubakers; brubakers food court
0|Turnkey Desk|turnkey; the turnkey desk
0|Study spaces|study space; tables; couches; seating
1|Subway|
1|Pizza Pizza|
1|WUSA offices|wusa; student union; feds
1|Climbing wall|rock climbing; rock wall; climbing gym; bouldering
1|Flock Stop|convenience store
1|Shawarma Hub|shawarma
1|Jugo Juice|
2|CIBC|bank; cibc bank
2|Fitness studio|gym; fitness centre
2|Quesada|
2|Chaska|
2|Teriyaki Experience|teriyaki
3|Graduate Student Association (GSA)|gsa; graduate student association
3|Grad Lounge|graduate lounge
3|Smarty Pants|
3|Wok Stop|
4|Imprint office|imprint; student newspaper; newspaper
""",["Flock Stop","Climbing wall"],"Food, services and offices count.",["food","store"])
new("k-service",3,"Student life","Name a student service or office at Waterloo.","lingo tour clubs","""
0|Health Services|campus wellness; student health clinic; health clinic; doctor
0|Counselling Services|counselling; counseling; counseling services
0|AccessAbility Services|accessability; accessibility services
0|Athletics and Recreation|warrior recreation; athletics; recreation
0|The library|library; libraries; uw library
1|Student Success Office (SSO)|sso; student success; student success office
1|Centre for Career Development|career centre; cca; career development; centre for career action; career services
1|Campus Housing|housing
1|Writing and Communication Centre|writing centre; wcc
1|Co-operative Education|coop office; co-op office; coop; co-op; cee
1|Food Services|
2|The Centre (Needles Hall)|the centre; registrar; registrars office; student service centre
2|WatCard office|watcard
2|Turnkey Desk|turnkey
2|Graduate Student Association|gsa
2|Off-Campus Community|off campus community; off campus housing
2|WUSA legal protection service|legal protection; legal service; legal
2|WUSA health and dental plan|dental plan; health and dental plan; health plan
3|Graduate Studies and Postdoctoral Affairs|gspa; graduate studies
3|Library Accessibility Services|
4|Geospatial Centre|map library; geospatial
""",["Student Success Office (SSO)"],"Offices, centres and support services count.")
new("k-lingo",3,"Student life","Name a short form or nickname students use at Waterloo.","lingo","""
0|SLC|student life centre
0|DC|davis centre
0|MC|
0|DP|dana porter
0|CnD (coffee and donut shop)|cnd; c and d; coffee and donut
0|WUSA|
0|1A, 1B, 2A and other term names|1a; 1b; 2a; 2b; 3a; 3b; 4a; 4b
0|TA|teaching assistant
1|PAC|
1|CIF|columbia icefield
1|MathSoc|math soc
1|EngSoc|eng soc
1|WatCard|wat card
1|GRT|grand river transit
1|OSAP|
1|Don|dons
2|SciSoc|sci soc
2|ESS|environment students society
2|SSO|student success office
2|Stream 4 or Stream 8|stream 4; stream 8
2|Imprint|
3|OCC (Off-Campus Community)|occ; occs
3|LLC (Living Learning Community)|llc; living learning community
4|ASU (Arts Student Union)|asu; arts student union
""",["PAC","CIF"],"Buildings, groups, terms and services all count.")
new("b-eng",0,"Buildings","Name a campus building with Engineering in its name.",MAP,pick(buildings,has(*B(*"PSE E5 E6 E2 E3 RCH DWE".split())),by["DWE"],B("PSE","E5")),[by["RCH"]],"Codes count.",["engineering"],{"e4":"There's no E4 on the campus map.","cph":"Good try. That name doesn't include Engineering."})
new("b-sci",0,"Buildings","Name a campus building with a science subject in its name.",MAP,pick(buildings,has(*B(*"STC QNC PHY B1 B2 C2 ESC PAS OPT PHR EV1 EV2 EV3".split())),by["ESC"],B("STC","QNC","PHY")),[by["PAS"]],"Biology, physics, psychology and similar subjects count. Codes count.",["biology","chemistry","science","environment"],{"mc":"Math has its own buildings. Try a science."})

# ---- programs and co-op
eng = lambda t, extra="": parse("\n".join(f"{v}|{n}|{a}" for n, (v, a) in t.items()))
EA = {"Software":"se; software","Computer":"ce; comp eng; computer","Electrical":"ee; electrical; elec eng","Mechanical":"mech; mech eng; mechanical","Mechatronics":"tron; mechatronics","Civil":"civil; civ eng; cive","Management":"management; mgte; msci","Biomedical":"bme; biomedical; biomed","Nanotechnology":"nano; nanotechnology; nano eng","Systems Design":"syde; systems design","Chemical":"chem eng; chemical; cheme","Environmental":"environmental; enviro eng","Architectural":"architectural; arch eng","Geological":"geological; geo eng"}
E_ = lambda s: [{"n": f"{n} Engineering", "t": int(t), "a": EA[n].split("; ")} for n, t in (x.split(":") for x in s.split("|"))]
ENOPE = {"architecture":"Architecture co-op starts in second year.","arch":"Architecture co-op starts in second year.","computer science":"Computer Science is in Mathematics.","cs":"Computer Science is in Mathematics."}
new("c-s8",1,"Co-op","Name an engineering program with a stream 8 co-op schedule.","stream",E_("Software:0|Computer:0|Mechanical:0|Mechatronics:1|Electrical:0|Civil:1|Management:1|Biomedical:1|Chemical:2|Nanotechnology:2|Systems Design:4"),["Mechatronics Engineering"],"The first work term is in May of first year. Programs that offer both streams count.",["engineering"],dict(ENOPE,**{"environmental engineering":"That one is stream 4.","geological engineering":"That one is stream 4.","architectural engineering":"That one is stream 4."}))
new("c-s4",1,"Co-op","Name an engineering program with a stream 4 co-op schedule.","stream",E_("Computer:0|Electrical:0|Mechanical:0|Mechatronics:1|Systems Design:1|Chemical:1|Environmental:2|Architectural:2|Geological:4"),["Systems Design Engineering"],"The first work term is in January of first year. Programs that offer both streams count.",["engineering"],dict(ENOPE,**{"software engineering":"That one is stream 8.","se":"That one is stream 8.","civil engineering":"That one is stream 8.","biomedical engineering":"That one is stream 8.","nanotechnology engineering":"That one is stream 8.","management engineering":"That one is stream 8."}))
new("c-dual",1,"Co-op","Name an engineering program that places students in either stream 4 or stream 8.","stream",E_("Computer:0|Mechanical:0|Electrical:1|Mechatronics:1|Chemical:4"),["Electrical Engineering"],"Students are assigned a stream in the summer before first year.",["engineering"],dict(ENOPE,**{"software engineering":"That one is only stream 8.","se":"That one is only stream 8.","civil engineering":"That one is only stream 8.","systems design engineering":"That one moved from stream 4 to stream 8 in Fall 2026."}))
arts_ = "|".join(a["n"] for q in Q if q["id"] == "p-arts" for a in q["answers"])
new("c-second",1,"Co-op","Name an undergraduate program where co-op starts in second year or later.","seq",pick(programs,P(arts_ + "|" + "Architecture|Honours Arts and Business|Economics|English|Fine Arts|Global Business and Digital Arts|Climate and Environmental Change|Environment and Business|Environment, Resources and Sustainability|Geography and Environmental Management|Planning|Health Sciences|Public Health|Kinesiology|Recreation and Leisure Studies|Biochemistry|Biology|Chemistry|Earth Sciences|Environmental Sciences|Medicinal Chemistry|Science and Business|Biological and Medical Physics|Physics|Physics and Astronomy|Materials and Nanosciences|Psychology|Science and Financial Management|Accounting and Financial Management|Sustainability and Financial Management"),"Biological and Medical Physics",["Kinesiology","Economics"]),["Architecture","Global Business and Digital Arts"],"Based on the co-op schedule page for September 2026.",["science","arts"],{"software engineering":"Its first work term is in first year.","computer science":"Computer Science can start in first year, so it isn't on this list.","cs":"Computer Science can start in first year, so it isn't on this list."})
tech = parse("""
0|Google|alphabet
0|Shopify|
0|Amazon|aws; amazon web services
0|Microsoft|microsoft canada
0|Tesla|
0|Meta|facebook; instagram
0|Apple|
1|NVIDIA|
1|RBC|royal bank; royal bank of canada; borealis; rbc borealis
1|Bloomberg|
1|IBM|ibm canada
1|D2L (Desire2Learn)|d2l; desire2learn; brightspace
1|Jane Street|
1|X (Twitter)|twitter; x
1|PlayStation (Sony)|playstation; sony; sony interactive entertainment
1|xAI|x ai
1|Ford|ford motor company; ford canada
2|Slack|
2|HubSpot|
2|Autodesk|
2|Wispr Flow|wispr
2|Sanctuary AI|
2|BDO|bdo canada
3|Rootly AI|rootly
3|Trexo Robotics|trexo
3|Swap Robotics|
3|MPAC|municipal property assessment corporation
3|Rocket Innovation Studio|rocket
4|Maisha Meds|maisha
""")
new("c-swe",1,"Co-op","Name a company where Waterloo co-op students have worked in software or another tech job.","coop jobs play hima a25 a24 a19 cel shop snap csc csp",tech,["Jane Street","Bloomberg"],"Thousands of employers hire co-op students, so some real ones may be missing here.",nope={"openai":"That one isn't on our list yet. Try another.","uber":"That one isn't on our list yet. Try another.","stripe":"That one isn't on our list yet. Try another.","databricks":"That one isn't on our list yet. Try another.","citadel":"That one isn't on our list yet. Try another."})
new("c-any",1,"Co-op","Name an employer outside big tech that has hired Waterloo co-op students.","coop jobs a24 a25","""
0|RBC|royal bank; royal bank of canada
0|KPMG|
0|Deloitte|
0|University of Waterloo|uwaterloo; uw; waterloo
0|TD Insurance|td; td bank
0|Canada Revenue Agency|cra
1|Canadian Tire|
1|Sun Life|sun life financial
1|Mastercard|
1|Hospital for Sick Children|sickkids; sick kids
1|BMW|bmw north america
1|Bosch|
1|American Express|amex
1|Canadian Space Agency|csa
1|Purolator|
1|University Health Network|uhn
1|Maple Leaf Sports & Entertainment|mlse; maple leaf sports and entertainment
1|CPP Investments|cpp; canada pension plan
1|Sunnybrook Health Sciences Centre|sunnybrook; odette cancer centre
2|Region of Waterloo|
2|City of Ottawa|
2|Environment and Climate Change Canada|environment canada; eccc
2|Habitat for Humanity|
2|United Way|
2|Food Bank of Waterloo Region|food bank
2|Region of Peel|peel region
2|MIT|massachusetts institute of technology
2|Mount Sinai Hospital|mount sinai
2|National Research Council Canada|nrc; national research council
2|SC Johnson|
2|Sheridan College|sheridan
2|University of Toronto|uoft; u of t
3|Regional Municipality of York|york region
3|Ontario Medical Association|oma
3|Canadian Institute for Health Information|cihi
3|Policy Horizons Canada|policy horizons
3|Centennial College|centennial
3|Graz University of Technology|tu graz; graz
4|Alberta Newsprint Company|alberta newsprint
""",["Canadian Space Agency","CPP Investments"],"Banks, hospitals, governments and non-profits count.",["government","bank","hospital"],{"google":"This one is about employers outside big tech."})
new("p-env",1,"Programs","Name an undergraduate program in the Faculty of Environment.",FAC,pick(programs,P("Climate and Environmental Change|Environment and Business|Environment, Resources and Sustainability|Geography and Aviation|Geography and Environmental Management|Planning|Sustainability and Financial Management"),"Climate and Environmental Change",["Geography and Environmental Management","Planning"])+parse("2|Geospatial Data Science|geospatial; geospatial data analysis"),["Geography and Aviation"],vague=["environment"],nope={"environmental engineering":"That one is in the Faculty of Engineering."})
new("p-health",1,"Programs","Name an undergraduate program in the Faculty of Health.",FAC,pick(programs,P("Health Sciences|Kinesiology|Public Health|Recreation and Leisure Studies|Recreation, Leadership and Health|Sport and Recreation Management|Therapeutic Recreation"),"Therapeutic Recreation",["Kinesiology","Health Sciences"]),["Recreation and Leisure Studies"],vague=["health"],nope={"nursing":"Nursing isn't on Waterloo's program list.","pharmacy":"Pharmacy is in the Faculty of Science.","optometry":"Optometry is in the Faculty of Science."})
new("p-biz",1,"Programs","Name an undergraduate program with Business, Management, Finance, Financial or Accounting in its name.",PROG,pick(programs,lambda a: re.search(r"Business|Management|Financ|Account",a["n"]),"Science and Financial Management",["Honours Arts and Business","Computing and Financial Management"]),["Global Business and Digital Arts","Mathematics/Financial Analysis and Risk Management"],vague=["business","management","finance","double degree"])
new("p-studies",1,"Programs","Name an undergraduate program with Studies in its name.",PROG,pick(programs,lambda a: "Studies" in a["n"] and "Degree" not in a["n"],"Medieval Studies",["Legal Studies","Communication Studies"]),["Peace and Conflict Studies"],vague=["studies"])

# ---- food, by location. The bare name goes to the busiest location.
LOC = {"SLC":"slc; student life centre","DC":"dc; davis centre","SCH":"sch; south campus hall","ML":"ml; modern languages","EC5":"ec5; east campus 5","STC":"stc; science teaching complex","EXP":"exp; health expansion; health expansion building"}
def at(name, code_, t, also="", bare=False):
    names = [name] + [x.strip() for x in also.split(";") if x.strip()]
    return {"n": f"{name} ({code_})", "t": t, "a": (names if bare else []) + [f for n in names for l in LOC[code_].split("; ") for f in (f"{n} {l}", f"{l} {n}")]}
TIM, SB, PZ, SH = "tims; timmies; tim horton", "starbs", "pizza pizza pizza", "shawarma"
tims = [at("Tim Hortons","SLC",0,TIM,True), at("Tim Hortons","DC",0,TIM), at("Tim Hortons","SCH",1,TIM), at("Tim Hortons","ML",2,TIM), at("Tim Hortons","EC5",3,TIM)]
col = parse("""
2|Funcken Café (St. Jerome's)|funcken cafe; funcken; st jeromes cafe
2|St. Jerome's dining hall|st jeromes cafeteria; st jeromes; sju cafeteria; st jeromes caf
2|Conrad Grebel dining room|grebel cafeteria; grebel; grebel dining hall; conrad grebel cafeteria; conrad grebel
2|Renison dining hall|renison cafeteria; renison; renison caf
3|United College dining hall|united college cafeteria; united college; united cafeteria
""")
halls = parse("""
0|Mudie's (Village 1)|mudies; v1 cafeteria; village 1 cafeteria; mudies v1; v1 mudies; v1 dining hall; v1 caf
1|REVelation (Ron Eydt Village)|revelation; rev cafeteria; rev dining hall; rev caf
1|The Market (Claudette Millar Hall)|the market; market; cmh market; cmh dining hall; cmh cafeteria; cmh caf
""")
cnds = parse("""
0|Math CnD (MC)|math cnd; math c and d; math coffee and donut shop; mathsoc cnd; mc cnd; math coffee shop
1|Engineering CnD|eng cnd; engsoc cnd; engineering c and d; engineering coffee and donut shop
2|Science CnD (B1)|science cnd; science c and d; sci cnd; science coffee and donut shop; b1 cnd
3|ES Coffee Shop (EV1)|es coffee shop; environment cnd; environment coffee shop; environment c and d; ev1 coffee shop; env cnd
""")
notslc = tims[1:] + [at("Starbucks","STC",0,SB,True), at("Starbucks","EXP",1,SB)] + parse("""
1|Browsers Café (Dana Porter)|browsers cafe; browsers; library cafe; dp cafe; dana porter cafe
2|Liquid Assets Café (Hagey Hall)|liquid assets cafe; liquid assets; hh cafe; hagey hall cafe
2|Ev3rgreen Café (EV3)|ev3rgreen cafe; ev3rgreen; evergreen; evergreen cafe; ev3 cafe
2|CEIT Café (EIT)|ceit cafe; ceit; eit cafe
2|South Side Marketplace (SCH)|south side marketplace; south side; southside marketplace; sch food court
2|ML's Diner (ML)|mls diner; ml diner; mls
2|Rolltation (EXP)|rolltation; sushi burrito
3|The Pasta Lab (SCH)|the pasta lab; pasta lab
3|The Whet Noodle (SCH)|the whet noodle; whet noodle; wet noodle
""") + [at("Pizza Pizza","SCH",2), at("Shawarma Hub","SCH",3,SH)]
fuel = parse("4|Warriors Fuel (Columbia Icefield)|warriors fuel; warrior fuel; cif cafe")
inslc = [tims[0], at("Pizza Pizza","SLC",0,"",True), at("Shawarma Hub","SLC",0,SH,True)] + parse("""
0|Subway (SLC)|subway; subway slc; slc subway
1|Brubakers Food Court (SLC)|brubakers food court; brubakers; slc food court; food court
1|Jugo Juice (SLC)|jugo juice; jugo
1|Quesada (SLC)|quesada; quesada burritos
1|Teriyaki Experience (SLC)|teriyaki experience; teriyaki
1|Chaska (SLC)|chaska
1|Flock Stop (SLC)|flock stop
2|Masala (SLC)|masala
2|Smarty Pants (SLC)|smarty pants
2|Wok Stop (SLC)|wok stop
2|Chef and the Farmer: Smokehouse (SLC)|chef and the farmer: smokehouse; chef and the farmer; smokehouse
""")
FN = {"tim hortons stc":"Food Services lists a Starbucks in STC, but no Tim Hortons.","stc tim hortons":"Food Services lists a Starbucks in STC, but no Tim Hortons.","stc tims":"Food Services lists a Starbucks in STC, but no Tim Hortons.","tims stc":"Food Services lists a Starbucks in STC, but no Tim Hortons.","dc bytes":"DC Bytes is closed during the Mathematics 4 construction.","lazeez":"That's off campus, in the plaza.","lazeez shawarma":"That's off campus, in the plaza.","campus pizza":"That's off campus, in the plaza.","williams":"That's off campus, in the plaza.","bomber":"The Bombshelter Pub isn't on the current list."}
cp = copy.deepcopy; FALL = [FS, FLEXP] + S("study res tour cnd es")
add(2,"f-all","Food","Name a place to eat or get coffee on campus.","Add the building if there's more than one. A quieter location is rarer.",FALL,cp(inslc+notslc+halls+cnds+col+fuel),["Browsers Café (Dana Porter)","Math CnD (MC)"],["cafe","cafeteria","coffee","cnd","pizza","sushi","bubble tea","noodles","sandwiches"],FN)
new("f-notslc",2,"Food","Name a place to eat or get coffee on campus that isn't in the SLC.",FALL,[dict(a,t=1) if a["n"].startswith("Engineering CnD") else a for a in cp(notslc+halls+cnds+col+fuel)],["Browsers Café (Dana Porter)"],"Add the building if there's more than one. A quieter location is rarer.",["cafe","cafeteria","coffee","cnd","pizza","sushi","bubble tea","noodles","sandwiches"],FN)
new("f-coffee",2,"Food","Name a place to buy coffee on campus.",FALL,cp(tims+[a for a in notslc if re.search("Starbucks|Café",a["n"])]+cnds)+parse("4|Funcken Café (St. Jerome's)|funcken cafe; funcken; st jeromes cafe"),["Browsers Café (Dana Porter)","Math CnD (MC)"],"Add the building if there's more than one. A quieter location is rarer.",["cafe","coffee","cnd"],FN)
new("f-tims",2,"Food","Name a campus building that has a Tim Hortons.",[FS],[dict(cp(a),t=t) for a in buildings for c,t in {"SLC":0,"DC":0,"SCH":1,"ML":2,"EC5":4}.items() if code(a)==c],[by["SCH"]],"Based on the Food Services location list.",nope={"stc":"STC has a Starbucks on the Food Services list, not a Tim Hortons.","science teaching complex":"STC has a Starbucks on the Food Services list, not a Tim Hortons."})
new("f-res",2,"Food","Name a residence dining hall on campus.",[FS]+S("res study"),cp(halls)+[dict(a,t=4) if a["n"].startswith("United") else a for a in cp(col[1:])],["REVelation (Ron Eydt Village)"],"University Colleges count. You can name the hall or the residence.",["cafeteria","residence"])
for a in Q[-1]["answers"]: a["a"] += {"Mudie's (Village 1)":["v1","village 1"],"REVelation (Ron Eydt Village)":["rev","ron eydt village"],"The Market (Claudette Millar Hall)":["cmh","claudette millar hall"]}.get(a["n"],[])
new("f-cnd",2,"Food","Name a coffee shop on campus that students run.",S("lingo tour cnd es"),[dict(a,t={0:0,1:0,2:1,3:4}[a["t"]]) for a in cp(cnds)],["Science CnD (B1)"],"Naming the faculty is enough.",["cnd","coffee shop"],{"tim hortons":"Students don't run that one."})
for a,x in zip(Q[-1]["answers"],[["math","mathsoc"],["engineering","engsoc"],["science","scisoc"],["environment","ess"]]): a["a"] += x
new("f-sch",2,"Food","Name a place to eat in South Campus Hall.",[FS],"""
0|Tim Hortons|tims; timmies
0|Pizza Pizza|
1|Shawarma Hub|shawarma
2|South Side Marketplace|south side; southside marketplace
2|The Pasta Lab|pasta lab
4|The Whet Noodle|whet noodle; wet noodle
""",["Shawarma Hub"],"This is the building by the main entrance on University Avenue.")
new("f-chain",2,"Food","Name a restaurant chain with a location on campus.",[FS,FLEXP],"""
0|Tim Hortons|tims; timmies
0|Starbucks|
0|Subway|
0|Pizza Pizza|
1|Jugo Juice|jugo
1|Quesada|quesada burritos
2|Shawarma Hub|
2|Teriyaki Experience|teriyaki
2|Chaska|
4|Rolltation|
""",["Quesada"],"Based on the Food Services and Flex Partner lists.",nope={"mcdonalds":"There isn't one on campus.","popeyes":"There isn't one on campus.","chatime":"It isn't on the campus food lists."})

# ---- housing
new("h-college",3,"Housing","Name one of the four University Colleges on campus.","res lingo","""
0|St. Jerome's University|st jeromes; sju; saint jeromes; jeromes
0|Conrad Grebel University College|grebel; conrad grebel
1|Renison University College|renison
4|United College|united; st pauls; saint pauls
""",["Renison University College"],nope={"laurier":"That's the other university down the road."})
new("h-camp",3,"Housing","Name a residence run by Campus Housing.","res ourres","""
0|Village 1 (V1)|v1; village 1
0|Ron Eydt Village (REV)|rev; ron eydt
0|UW Place (UWP)|uwp; uw place
0|Claudette Millar Hall (CMH)|cmh; claudette millar
1|Mackenzie King Village (MKV)|mkv; mackenzie king
2|Columbia Lake Village (CLV)|clv; columbia lake village south
3|Columbia Lake Village North (CLN)|cln; clv north
4|New Residence|the new residence
""",["Mackenzie King Village (MKV)"],"University Colleges run their own residences, so they don't count.",["village"],{"grebel":"University Colleges run their own residences.","renison":"University Colleges run their own residences.","st jeromes":"University Colleges run their own residences.","united college":"University Colleges run their own residences."})
new("h-trad",3,"Housing","Name a dorm-style residence on campus where a meal plan is required.","res v1 rev","""
0|Village 1 (V1)|v1; village 1
0|Ron Eydt Village (REV)|rev; ron eydt
0|Claudette Millar Hall (CMH)|cmh; claudette millar
1|St. Jerome's University|st jeromes; sju
1|Conrad Grebel University College|grebel; conrad grebel
2|Renison University College|renison
4|United College|united; st pauls
""",["Conrad Grebel University College"],"University Colleges count.",["village"],{"uwp":"UW Place is suite-style, so its meal plan is optional.","uw place":"It's suite-style, so its meal plan is optional.","mkv":"It's suite-style, so its meal plan is optional.","new residence":"Its meal plan is optional."})
new("h-single",3,"Housing","Name a campus residence that has single rooms for first-year students.","res","""
0|Village 1 (V1)|v1; village 1
0|Claudette Millar Hall (CMH)|cmh; claudette millar
0|UW Place (UWP)|uwp; uw place
1|Mackenzie King Village (MKV)|mkv; mackenzie king
2|St. Jerome's University|st jeromes; sju
2|Renison University College|renison
4|New Residence|the new residence
""",["Mackenzie King Village (MKV)"],"Based on the 2026-2027 fee list.",["village"],{"rev":"The fee list only shows double rooms there.","ron eydt village":"The fee list only shows double rooms there.","grebel":"The fee list only shows double rooms there.","united college":"The fee list only shows double rooms there."})
new("h-uwp",3,"Housing","Name a hall or court in UW Place.",Q[2]["sources"],"""
0|Beck Hall|beck
1|Eby Hall|eby
1|Waterloo Court|
2|Wellesley Court|wellesley
2|Wilmot Court|wilmot
4|Woolwich Court|woolwich
""",["Eby Hall"],"There are two halls and four courts.",["court","hall"])
new("h-amen",3,"Housing","Name something you can find in a Campus Housing residence.","ourres v1 rev mkv uwp","""
0|Laundry room|laundry; washing machines; washer; dryer; laundry machines
0|Dining hall|cafeteria; food; dining halls
0|Don|dons; residence don; ra
0|Bed|beds; twin bed
0|Desk|desks; desk lamp; chair
0|Wi-Fi|wifi; internet; wi fi; high speed internet
0|Front desk|24 hour front desk
1|Lounge|lounges; common room; tv lounge
1|Gym|fitness centre; fitness room; weight room
1|Study room|study spots; study space; study rooms
1|Kitchen|kitchens; fridge; stove; microwave
1|Basketball court|basketball courts; basketball
1|Closet|closets; dresser
1|Shared washroom|washroom; bathroom; washrooms; showers; bathrooms
2|Music room|music rooms; piano
2|Ping pong table|ping pong; table tennis
2|Pool table|pool tables; billiards
2|Multi-faith prayer room|prayer room; multi faith space; multi faith room; prayer rooms
2|Board games|games
2|Air conditioning|ac; air conditioner
3|Esports gaming space|esports room; gaming room; esports
3|Foosball table|foosball
3|Equipment storage room|storage room; hockey storage
4|Indoor bike storage|bike storage; bike room
""",["Music room"],"Rooms, furniture, people and equipment count.",["room"])
new("h-llc",3,"Housing","Name a Living Learning Community theme.","res","""
0|Science|
0|Women in Engineering|wie
0|Global Business and Digital Arts|gbda
0|Kinesiology|kin
1|Environment|faculty of environment
1|Public Health and Health Sciences|public health; health sciences; health
2|Recreation and Leisure Studies|recreation; rec and leisure
2|Social Development Studies|sds
2|Human Rights and Law|human rights
3|Bridge to Academic Success in English|base; bridge to academic success
4|La Bastille (French language and culture)|la bastille; french; bastille
""",["Women in Engineering"],"These groups live together in residence because they share a program or an interest.")
new("h-off",3,"Housing","Name an off-campus student apartment building near campus.",S("off off2")+[["Overture Maps places, December 2026","https://overturemaps.org/"]],"""
0|ICON|icon waterloo; icon 330
1|Preston House|preston
1|Fergus House|fergus
1|Hespeler House|hespeler
1|Blair House|blair
1|Bridgeport House|bridgeport
1|King Street Towers|kst
2|MyRez on Lester|myrez; my rez
2|308 King|308 king street
3|K2 Apartments|k2
0|WCRI|waterloo cooperative residence; waterloo co-op residence; wcri coop; waterloo co operative residence incorporated
1|Sage|sage 5; sage condos; sage 1; sage 2; sage 3
1|Luxe|luxe waterloo; luxe condos
1|The MARQ|marq
2|The HUB|hub
2|University View|
2|Elora House|elora
2|The LinQ|linq
3|Avenue Apartments|avenue
3|Sunview Suites|sunview
3|The Onyx|onyx
4|58 Cardill|58 cardill crescent; cardill
""",["Fergus House"],"Building names count, not the companies that run them.",nope={"rez one":"That's the company. Try one of its buildings.","rezone":"That's the company. Try one of its buildings.","accommod8u":"That's the company. Try a building.","kw4rent":"That's the company. Try a building."})

# ---- sports, clubs and teams
wc = parse("""
0|Badminton Club|badminton
0|Table Tennis Club|table tennis; ping pong
0|Tennis Club|tennis
0|Ultimate Club|ultimate; ultimate frisbee; frisbee
0|Climbing Club|climbing; rock climbing
0|Karate & Jujitsu Club|karate; jujitsu; jiu jitsu; karate and jujitsu
0|Taekwondo Club|taekwondo; tae kwon do; tkd
0|Serve Volleyball Club|volleyball; serve volleyball
1|Running Club|running
1|Archery Club|archery
1|Cycling Club|cycling; biking
1|Dragon Boat Club|dragon boat; dragon boating
1|Pickleball Club|pickleball
1|Fencing Club|fencing
1|Judo Club|judo
1|Muay Thai Club|muay thai
1|Wrestling Club|wrestling
1|Cricket Club|cricket
1|Quadball Club|quadball; quidditch
1|Esports|
1|Strength Club|strength; powerlifting; weightlifting
1|Figure Skating Club|figure skating
1|Curling Club|curling
2|Outers Club|outers; outdoors club; hiking
2|Triathlon Club|triathlon
2|Ball Hockey Club|ball hockey
2|Floorball Club|floorball
2|Ballroom Dance Club|ballroom dance; ballroom
2|Waterloo Dance Club|dance; dance club
2|Kendo Club|kendo
2|Chinese Martial Arts Club|chinese martial arts; kung fu; wushu
2|Softball Club|softball
2|Women's Football Club|womens football
2|Women's Field Lacrosse Club|lacrosse; field lacrosse; womens lacrosse
2|Artistic Swimming Club|artistic swimming; synchronized swimming
2|Equestrian Club|equestrian; horseback riding
2|Lifesaving Club|lifesaving; lifeguarding
2|Ringette Club|ringette
2|Spirit Squad Club|spirit squad; cheerleading
3|Warriors Band|band
3|Juggling Club|juggling
4|Underwater Hockey|
""")
new("s-wclub",4,"Sports","Name a Warrior Recreation sports club.","wclub",wc,["Quadball Club","Archery Club"],"These are recreational clubs, not the varsity teams. Naming the sport is enough.",["martial arts"],{"basketball":"Basketball is a varsity and intramural sport, but it isn't on this club list.","soccer":"Soccer is a varsity and intramural sport, but it isn't on this club list."})
new("s-intra",4,"Sports","Name an intramural sport at Waterloo.","intra","""
0|Soccer|indoor soccer; outdoor soccer
0|Basketball|
0|Volleyball|
0|Ice Hockey|hockey
0|Dodgeball|
1|Badminton|
1|Ultimate Frisbee|ultimate; frisbee
1|Flag Football|football
1|Beach Volleyball|
1|Pickleball|
2|Squash|
2|Slo Pitch|slow pitch; slopitch; softball; baseball
2|Spikeball|spike ball; roundnet
3|Multi-Sport|multisport
4|Innertube Water Polo|water polo; inner tube water polo
""",["Dodgeball"],"Fall, winter and spring leagues count.",nope={"tennis":"Tennis isn't on the intramural list.","cricket":"Cricket isn't on the intramural list."})
new("s-place",4,"Sports","Name a place on campus to play a sport or work out.","sport lingo tour rev uwp","""
0|Physical Activities Complex (PAC)|pac; pac gym
0|Columbia Icefield (CIF)|cif; columbia icefield; columbia ice field
0|Pool|swimming pool; pac pool
1|Climbing wall|climbing and bouldering walls; bouldering wall; rock wall
1|Warrior Field|football field
1|CIF Field House|field house; cif fieldhouse; the bubble
1|Ice rink|rink; arena; cif arena; hockey arena
1|Squash courts|squash court; squash
1|Residence gym|rev gym; cmh gym
1|Basketball courts in residence|basketball court; rev basketball court; v1 basketball court; basketball courts
2|SLC fitness studio|slc gym; slc; fitness studio
2|Beach volleyball courts|beach volleyball court; beach volleyball
2|Ball diamond|baseball diamond; ball diamonds
3|Racquetball court|racquetball; racquetball courts
3|Golf simulator|golf
4|Disc golf course|disc golf; frisbee golf
""",["Climbing wall"],"Buildings, fields, courts and rooms count.",["gym","field","court"])
new("s-combat",4,"Sports","Name a martial art or combat sport with a club at Waterloo.","wclub","""
0|Karate|karate and jujitsu
0|Taekwondo|tae kwon do; tkd
0|Judo|
1|Jujitsu|jiu jitsu; ju jitsu; bjj; jiujitsu
1|Muay Thai|kickboxing
1|Wrestling|
1|Fencing|
2|Kendo|
4|Chinese Martial Arts|kung fu; wushu; tai chi
""",["Fencing"],"Based on the Warrior Recreation club list.",["martial arts"],{"boxing":"Boxing isn't on the club list."})
new("s-racket",4,"Sports","Name a racket or paddle sport you can play at Waterloo.","wclub intra sport lingo","""
0|Badminton|
0|Tennis|
0|Table Tennis|ping pong
1|Squash|
1|Pickleball|
4|Racquetball|racketball
""",["Squash"],"Varsity, intramural, club and drop-in sports count.")
new("s-ice",4,"Sports","Name a Warriors sport played on ice, snow or water.",[q for q in Q if q["id"]=="sports"][0]["sources"],pick(sports,has("Hockey","Swimming and Diving","Rowing","Curling","Figure Skating","Nordic Skiing"),"Nordic Skiing"),["Rowing"],"Varsity teams only.",nope={"dragon boat":"That's a club, not a varsity team.","water polo":"That's intramural, not varsity."})
new("s-ball",4,"Sports","Name a Warriors sport that uses a ball.",[q for q in Q if q["id"]=="sports"][0]["sources"],pick(sports,has("Basketball","Football","Soccer","Volleyball","Rugby","Tennis","Baseball","Golf","Squash","Field Hockey"),"Field Hockey"),["Rugby"],"Varsity teams only.",nope={"hockey":"Ice hockey uses a puck. Try another.","badminton":"Badminton uses a shuttlecock. Try another.","cricket":"That's a club, not a varsity team."})
new("s-soc",3,"Student life","Name a student society or association that represents a faculty or a whole student group.","lingo health clubs tour mathl","""
0|Mathematics Society (MathSoc)|mathsoc; math soc; math society
0|Engineering Society (EngSoc)|engsoc; eng soc; engineering society
0|Waterloo Undergraduate Student Association (WUSA)|wusa; feds
1|Science Society (SciSoc)|scisoc; sci soc; science society
1|Arts Student Union (ASU)|asu; arts student union
2|Environment Students Society (ESS)|ess; environment students society; environment society
2|Graduate Student Association (GSA)|gsa; graduate student association
4|Association of Health Students (AHSUM)|ahsum; association of health students; health society; ahs
""",["Science Society (SciSoc)"])
new("t-civil",4,"Student life","Name a design team in civil and structural engineering.",[["Design team directory: civil and structural engineering",TEAM+"civil-structural-engineering"]],pick(teams,has("UW Concrete Canoe","UW Concrete Toboggan","Steel Bridge Design Team","ACI Student Design Team","WATreat"),"WATreat",["UW Concrete Canoe"]),["UW Concrete Toboggan"],"Based on the design team directory.",["concrete"])
new("t-bio",4,"Student life","Name a design team in biotech and health technologies.",[["Design team directory: biotech and health",TEAM+"biotech-health-technologies"]],pick(teams,has("International Genetically Engineered Machine team (iGEM)","MedTechRobotics","UW Biomechatronics Design Team (Biotron)","Waterloo Alternative Protein Project","WATOLINK"),"Waterloo Alternative Protein Project",["International Genetically Engineered Machine team (iGEM)"]),["UW Biomechatronics Design Team (Biotron)"],"Based on the design team directory.")
new("t-help",4,"Student life","Name a design team focused on community impact, outreach or mentorship.",[["Design team directory: community impact",TEAM+"community-impact-outreach-and-mentorship"]],pick(teams,has("Engineers Without Borders (EWB)","Industry 4.0","UW Blueprint","UW Repair Club","UWaterloo IISE","Warrior Home Design Team","WAT.ai"),"UWaterloo IISE",["UW Blueprint","WAT.ai"]),["Engineers Without Borders (EWB)"],"Based on the design team directory.")
# ---- the city and traditions
parks = parse("""
0|Waterloo Park|
0|Victoria Park|
1|Laurel Creek Conservation Area|laurel creek
1|The Grand River|grand river
1|Chicopee|chicopee ski; chicopee tube park; ski hill
2|McLennan Park|mclennan
2|Huron Natural Area|huron
2|Riverside Park|
4|Cambridge to Paris Rail Trail|rail trail; paris rail trail
""")
new("y-park",5,"The city","Name a park, trail or outdoor area in Waterloo Region.","visit free city must",parks,["Laurel Creek Conservation Area"],"Kitchener and Cambridge count.",["park","trail"])
shops = parse("""
0|Conestoga Mall|conestoga
0|St. Jacobs Farmers' Market|st jacobs; st jacobs market; st jacobs farmers market
0|Fairview Park Mall|fairview; cf fairview park; fairview mall; fairview park
1|Kitchener Market|
1|University Shops Plaza|university plaza; the plaza; plaza
1|Waterloo Town Square|town square
4|Luster and Oak|luster & oak; lustre and oak
""")
new("y-shop",5,"The city","Name a mall, market or shopping spot in Waterloo Region.","city visit study",shops,["Kitchener Market"],"Kitchener counts.",["mall","market"])
new("y-fest",5,"The city","Name a festival or yearly event in Waterloo Region.","city free visit","""
0|Oktoberfest|kitchener waterloo oktoberfest; kw oktoberfest
1|Christkindl Market|christkindl; christmas market
1|Kitchener Blues Festival|bluesfest; blues fest; kitchener bluesfest
1|Uptown Waterloo Jazz Festival|jazz festival; jazz fest
1|Movies in the Park|
1|Wonders of Winter|
1|Multicultural Festival|
1|Rib Fest|ribfest
2|Winterloo|
2|Waterloo Buskers|buskers; busker carnival; buskers carnival; busker festival
2|Tri-Pride|pride; tri pride
2|Stratford Festival|
4|Kultrun World Music Festival|kultrun; kultrun festival
""",["Christkindl Market"],"Kitchener counts.",["music festival"],{"hack the north":"That's a campus event. Try one in the city."})
new("y-ion",5,"The city","Name a stop on the ION light rail line.","ion","""
0|University of Waterloo|uwaterloo; uw; waterloo; university of waterloo station; uw station; uwaterloo station
0|Conestoga|conestoga mall
0|Fairway|fairview; fairview park
0|Laurier-Waterloo Park|laurier; waterloo park; laurier waterloo park
1|Waterloo Public Square|public square; uptown; uptown waterloo
1|Research and Technology|r and t; r&t; r and t park
1|Northfield|
1|Kitchener City Hall|city hall
1|Victoria Park|
1|Willis Way|
1|Kitchener Market|market
1|Central|central station; innovation district
2|Allen|allen street
2|Grand River Hospital|hospital; grh
2|Queen|queen street
2|Frederick|frederick street
2|Mill|mill street
2|Borden|borden avenue
4|Block Line|blockline
""",["Research and Technology"],"The line runs between Waterloo and Kitchener.")
arts = parse("""
0|Princess Cinemas|princess cinema; princess; princess twin; princess theatre; princess twin cinemas; princess movie theatre
0|Centre in the Square|centre in the square kitchener
1|Canadian Clay and Glass Gallery|clay and glass; clay and glass gallery
1|Ken Seiling Waterloo Region Museum|waterloo region museum; ken seiling
1|Kitchener-Waterloo Art Gallery|kwag; kw art gallery; art gallery
1|Earth Sciences Museum|earth science museum
1|Stratford Festival|
2|Button Factory Arts|button factory; community arts centre
2|Schneider Haus|schneider haus national historic site
2|St. Jacobs Country Playhouse|country playhouse; st jacobs playhouse
2|Brubacher House|brubacher house museum
4|Hamilton Family Theatre Cambridge|hamilton family theatre
""")
new("y-arts",5,"The city","Name a museum, gallery, theatre or cinema in the Waterloo area.","city visit free land must",arts,["Canadian Clay and Glass Gallery"],"Kitchener, Cambridge and Stratford count.",["museum","gallery","theatre","cinema"],{"themuseum":"That one isn't on our list yet. Try another.","perimeter institute":"That's a research institute."})
cap = lambda L: [dict(cp(a), t=min(3, a["t"] + (a["t"] == 1))) for a in L]
new("y-event",5,"Traditions","Name a yearly event or competition at the university.","clubs jobs city lingo word","""
0|Hack the North|htn
0|Orientation|orientation week; o week; frosh week; frosh; oweek
0|Convocation|graduation
0|Welcome Week|
1|Clubs and Societies Day|clubs day; clubs fair; club fair; clubs and societies days
1|TEDxUW|tedx; ted talk; tedx uw
2|Velocity Fund Finals|velocity fund; velocity pitch competition; velocity finals
2|Fall carnival|carnival
2|International Education Week|
2|Iron Ring ceremony|iron ring; ritual of the calling of an engineer
4|ENVigorate|envigorate festival
""",["TEDxUW"],"Student-run events count.",nope={"oktoberfest":"That one is in the city. Try a campus event."})
new("y-trad",5,"Traditions","Name a campus tradition, legend or symbol at Waterloo.","iw word lingo land","""
0|Pink Tie|the pink tie; pink ties; pink tie ceremony
0|The Rigid Tool|the tool; tool; ridgid tool; rigid tool
0|Iron Ring|iron ring ceremony; iron ring day
0|Geese|goose; the geese; goose attacks; mr goose
0|Rubbing Porcellino's nose|porcellino; boar; the boar; rubbing the boars nose
1|Engineering coveralls|coveralls; covvies; customizing coveralls
1|Purpling|dyeing skin purple; purple; dyeing yourself purple
1|Orientation|frosh week; orientation week; o week
2|Big Banana|the big banana; banana
2|Iron Ring Stag|irs; stag
2|Bridge funeral|funeral for a bridge; funeral for the bridge
2|Orange shades (Arts)|orange shades; orange sunglasses
3|Chop & Swap|chop and swap
3|Lettuce Club|lettuce eating contest; lettuce club contest
4|Junior (the small Tool)|junior
""",["Purpling"],"Faculty traditions count.")
new("y-ride",5,"The city","Name a transit service or type of transit you can use to get around or out of Waterloo.","city tour clubs lingo","""
0|ION light rail|ion; lrt; train; light rail; the ion
0|Grand River Transit (GRT)|grt; bus; city bus; grand river transit
0|GO Transit|go bus; go train; go
1|VIA Rail|via; via train
4|WUSA bus to Toronto and London|wusa bus; feds bus; student union bus
""",["VIA Rail"],"Local and long-distance services count.",nope={"flixbus":"That one isn't on our list yet. Try another.","uber":"Try public transit."})

# ---- people, companies and academics
new("a-fac",6,"Academics","Name one of Waterloo's six faculties.",ACAD,"""
0|Engineering|faculty of engineering; eng
0|Mathematics|math; faculty of mathematics; faculty of math
0|Science|faculty of science; sci
0|Arts|faculty of arts
1|Health|faculty of health; ahs; applied health sciences; applied health
4|Environment|faculty of environment; env; enviro
""",["Health"],"One faculty is much easier to forget.",nope={"business":"Waterloo has no business faculty.","law":"Waterloo has no law faculty.","medicine":"Waterloo has no medicine faculty."})
new("x-found",6,"People","Name a Waterloo graduate who founded or co-founded a company.","meng mstar mmath","""
0|John Baker (D2L)|john baker; baker; john a baker
0|Michael Litt (Vidyard)|michael litt; litt
1|Martin Basiri (ApplyBoard)|martin basiri; basiri
1|Matei Zaharia (Databricks)|matei zaharia; zaharia
1|Kurtis McBride (Miovision)|kurtis mcbride; mcbride
1|Henry Shi (Super.com)|henry shi; shi
2|Natalie Gordon (Babylist)|natalie gordon; gordon
2|Jacob Jackson (Supermaven)|jacob jackson; jackson
2|Kim Tremblay (Arctic Wolf)|kim tremblay; tremblay
2|Sam Pasupalak (Maluuba)|sam pasupalak; pasupalak
2|William Zhou (Chalk.com)|william zhou; zhou
2|Ian MacKinnon (Later)|ian mackinnon; mackinnon
2|Newsha Ghaeli (Biobot Analytics)|newsha ghaeli; ghaeli
2|Sheldon Fernandez (Infusion)|sheldon fernandez; fernandez
2|Greg Kiessling (Bullfrog Power)|greg kiessling; kiessling
3|Patrick Hayes (SigOpt)|patrick hayes; hayes
3|Dhananja Jayalath (Athos)|dhananja jayalath; jayalath
3|Samuel Mazin (RefleXion Medical)|samuel mazin; sam mazin; mazin
3|Cameron Piron (Sentinelle Medical)|cameron piron; piron
3|Frank Gerencser (triOS College)|frank gerencser; gerencser
4|Juan-Carlos de Oliveira (Cast Connex)|juan carlos de oliveira; carlos de oliveira; de oliveira
""",["Henry Shi (Super.com)"],"The list has graduates who won a university alumni medal. A last name is enough.",nope={"mike lazaridis":"This list only has graduates who won an alumni medal.","lazaridis":"This list only has graduates who won an alumni medal.","chamath palihapitiya":"This list only has graduates who won an alumni medal.","chamath":"This list only has graduates who won an alumni medal."})
new("x-start",6,"Innovation","Name a Waterloo program or place that helps students start a business.","ent facts","""
0|Velocity|velocity incubator; velocity garage
1|Conrad School of Entrepreneurship and Business|conrad school; conrad; mbet
1|GreenHouse (United College)|greenhouse; green house
1|E Co-op|enterprise coop; enterprise co-op; e coop; entrepreneurship coop
2|Problem Lab|the problem lab
2|Grebel Peace Incubator|peace incubator; grebel incubator; kindred credit union centre
2|Entrepreneurship minor|entrepreneurship option
3|Bridging Entrepreneurs to Students (BETS)|bets; bridging entrepreneurs to students
4|FlintHub|flint hub
""",["GreenHouse (United College)"],"Incubators, schools and co-op options count.")

# ---- final groups: a dive takes one prompt from each
SLOT = {"f-where":2,"s-arts":3,"s-mathsci":3,"teams":4,"t-move":4,"t-hard":4,"t-soft":4,"sports":4,"residences":3,"research":6,"r-inst":6,"r-centre":6,"a-schools":6,"a-parts":6,"a-depts":6,"c-all":6,"c-billion":6,"c-velocity":6}
for q in Q: q["slot"] = SLOT.get(q["id"], q["slot"])
