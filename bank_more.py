# The wider question bank. Run by build_questions.py, which defines parse(), U, Q, TOO_CLEVER and the first lists.
# Every prompt belongs to one of 7 slots. A dive takes one prompt from each slot, so no dive has two alike.
import copy
MAP = Q[0]["sources"]; PROG = Q[1]["sources"]; TEAM = U + "sedra-student-design-centre/catalogs/directory-teams/category/"
code = lambda a: re.search(r"\((\w+)\)$", a["n"])[1]

def pick(parent, keep, gem, common=()):
    """A slice of a longer list. Tiers carry over; `common` names become Common and `gem` becomes the one in a Krillion."""
    out = [copy.deepcopy(a) for a in parent if keep(a)]
    names = {a["n"] for a in out}; assert gem in names, gem; assert set(common) <= names, set(common) - names
    for a in out:
        if a["t"] == 4: a["t"] = 3
        if a["n"] in common: a["t"] = 0
        if a["n"] == gem: a["t"] = 4
    low = min(a["t"] for a in out)
    if low: 
        for a in out: a["t"] = a["t"] - low if a["t"] < 4 else 4
    return out
named = lambda *n: (lambda a: a["n"] in n)
def has(*n):
    n = set(n); return lambda a: a["n"] in n
def simple(text, tiers, alias={}, gem=None):
    """names from a saved official list, one per line, with tiers given by name (default Rare)"""
    look = {n: t for t, s in tiers.items() for n in s.split("|")}; out = []
    for n in text: out.append({"n": n, "t": look.pop(n, 2), "a": alias.get(n, "").split(";") if alias.get(n) else []})
    assert not look, look
    return out
def add(slot, id, cat, q, hint, sources, answers, clever=(), vague=(), nope={}):
    Q.append(dict(id=id, slot=slot, cat=cat, q=q, hint=hint, sources=sources, answers=answers, vague=list(vague), nope=nope)); TOO_CLEVER[id] = list(clever)

# ---------------------------------------------------------------- slot 0: campus
by = {code(a): a["n"] for a in buildings}; B = lambda *c: [by[x] for x in c]
add(0, "b-person", "Buildings", "Name a campus building with a person's name in it.", "First or last name, full title or building code.", MAP,
    pick(buildings, has(*B(*"LIB DC PSE QNC RCH HH TC REV CMH NH DWE CPH BMH MKV CGR REN STJ MHR LHI TJB BRH BAU".split())), by["TJB"], B("LIB","DC","QNC","REV")), B("MKV","TC"), nope={"slc":"No person in that name."})
PEOPLE = {"DC":"davis; bill davis; william davis","LIB":"porter","PSE":"sullivan","QNC":"lazaridis; mike lazaridis; ophelia lazaridis","RCH":"coutts; rod coutts","HH":"hagey; gerald hagey","TC":"tatham; william tatham","REV":"eydt","CMH":"millar","NH":"needles; ira needles","DWE":"wright; doug wright; douglas wright","CPH":"pollock; carl pollock","BMH":"matthews; burt matthews","MKV":"mackenzie king; king; william lyon mackenzie king","CGR":"conrad grebel","STJ":"jerome; st jerome","LHI":"hallman; lyle hallman","TJB":"jenkins","MHR":"minota","BAU":"bauer"}
for a in Q[-1]["answers"]: a["a"] += [x for x in PEOPLE.get(code(a), "").split("; ") if x and x not in a["a"]]
add(0, "b-number", "Buildings", "Name a campus building with a number in its name.", "Engineering 5 or E5 style answers both count.", MAP,
    pick(buildings, has(*B(*"PSE M3 E5 E6 E2 E3 V1 M4 B1 B2 C2 EV1 EV2 EV3 EC1 EC2 EC3 EC4 EC5 RA2".split())), by["RA2"], B("PSE","E5","V1","M3")), B("EV3","M4"), ["engineering","math","biology","chemistry","environment","east campus","village"], {"e4":"There's no E4 on the campus map.","b3":"There's no B3 on the campus map.","c1":"There's no C1 on the campus map.","m1":"Try a different math building.","m2":"Try a different math building."})
add(0, "b-hall", "Buildings", "Name a campus building with Hall, House or Village in its name.", "Full names and building codes both count.", MAP,
    pick(buildings, has(*B(*"RCH HH AL SCH V1 REV CMH NH CPH BMH FED MKV CLV GH ECH TH BRH".split())), by["BRH"], B("HH","SCH","V1","CMH")), B("FED","GH"), ["hall","house","village"])
add(0, "b-centre", "Buildings", "Name a campus building with Centre, Complex or Institute in its name.", "Full names and building codes both count.", MAP,
    pick(buildings, has(*B(*"SLC DC PAC STC QNC TC EIT ERC GSC RAC RA2 CIM LHI BSC".split())), by["CIM"], B("SLC","DC","QNC","STC","PAC")), B("EIT"), ["centre","complex","institute"])
codes = [{"n": f"{code(a)} ({a['n'][:a['n'].rindex(' (')]})", "t": a["t"], "a": [code(a)] + (["PSE"] if code(a) == "PSE" else [])} for a in buildings if len(code(a)) == 3]
add(0, "b-codes", "Buildings", "Name a three-letter building code at Waterloo.", "Letters and numbers count. Use the code, such as the ones on your timetable.", MAP,
    [dict(a, t=(0 if a["n"][:3] in ("SLC","PAC","STC","QNC") else 4 if a["n"][:3] == "WFE" else 3 if a["t"] == 4 else max(1, a["t"]))) for a in codes], [a["n"] for a in codes if a["n"][:3] in ("EIT","ESC","PAS")], nope={"mc":"That code has two characters.","dc":"That code has two characters.","dp":"That code has two characters.","e7":"That code has two characters."})

# ---------------------------------------------------------------- slot 1: programs
P = lambda s: has(*s.split("|"))
FAC = [["Programs by faculty", U + "future-students/programs/by-faculty"]]
add(1, "p-eng", "Programs", "Name an undergraduate program in the Faculty of Engineering.", "Short forms count.", FAC,
    pick(programs, P("Architectural Engineering|Architecture|Biomedical Engineering|Chemical Engineering|Civil Engineering|Computer Engineering|Electrical Engineering|Environmental Engineering|Geological Engineering|Management Engineering|Mechanical Engineering|Mechatronics Engineering|Nanotechnology Engineering|Software Engineering|Systems Design Engineering"), "Geological Engineering"), ["Nanotechnology Engineering","Systems Design Engineering"], ["engineering"], {"computer science":"That one is in the Faculty of Mathematics.","cs":"That one is in the Faculty of Mathematics.","aerospace engineering":"Aerospace isn't on Waterloo's program list.","industrial engineering":"Not on the list under that name."})
add(1, "p-math", "Programs", "Name an undergraduate program in the Faculty of Mathematics.", "Majors and double degrees count. Short forms count.", FAC,
    pick(programs, P("Actuarial Science|Applied Mathematics|Applied Mathematics with Scientific Computing and Scientific Machine Learning|Biostatistics|Business Administration (Laurier) and Computer Science (Waterloo) Double Degree|Business Administration (Laurier) and Mathematics (Waterloo) Double Degree|Combinatorics and Optimization|Computational Mathematics|Computer Science|Computing and Financial Management|Data Science|Information Technology Management|Mathematical Economics|Mathematical Finance|Mathematical Optimization|Mathematical Physics|Mathematical Studies|Mathematics|Mathematics/Business Administration|Mathematics/Chartered Professional Accountancy|Mathematics/Financial Analysis and Risk Management|Mathematics/Teaching|Pure Mathematics|Software Engineering|Statistics"), "Mathematical Economics", ["Statistics","Actuarial Science"]), ["Combinatorics and Optimization","Pure Mathematics"], ["business","double degree"])
add(1, "p-arts", "Programs", "Name an undergraduate program in the Faculty of Arts.", "Short forms count.", FAC,
    pick(programs, P("Accounting and Financial Management|Anthropology|Classical Studies|Communication Studies|Economics|English|Fine Arts|French|Gender and Social Justice|Global Business and Digital Arts|History|Honours Arts|Honours Arts and Business|Legal Studies|Liberal Studies|Medieval Studies|Music|Peace and Conflict Studies|Philosophy|Political Science|Psychology|Religion, Culture, and Spirituality|Sexualities, Relationships, and Families|Social Development Studies|Social Development Studies and Bachelor of Social Work (BSW) Double Degree|Sociology|Theatre and Performance"), "Medieval Studies", ["English","History","Economics"]), ["Global Business and Digital Arts","Philosophy"], ["arts","studies"])
add(1, "p-sci", "Programs", "Name an undergraduate program in the Faculty of Science.", "Majors and professional programs count.", FAC,
    pick(programs, P("Biomedical Sciences|Environmental Sciences|Honours Science|Life Sciences|Biochemistry|Biology|Psychology|Medical Sciences (Waterloo) and Doctor of Medicine (St. George's University)|Physical Sciences|Biological and Medical Physics|Chemistry|Earth Sciences|Materials and Nanosciences|Mathematical Physics|Medicinal Chemistry|Physics|Physics and Astronomy|Optometry|Pharmacy|Science and Aviation|Science and Business|Science and Financial Management"), "Materials and Nanosciences", ["Chemistry","Physics"]), ["Optometry","Pharmacy"], ["science"], {"kinesiology":"That one is in the Faculty of Health.","computer science":"That one is in the Faculty of Mathematics."})
add(1, "p-envhealth", "Programs", "Name an undergraduate program in the Faculty of Environment or the Faculty of Health.", "Either faculty counts.", FAC,
    pick(programs, P("Climate and Environmental Change|Environment and Business|Environment, Resources and Sustainability|Geography and Aviation|Geography and Environmental Management|Planning|Sustainability and Financial Management|Health Sciences|Kinesiology|Public Health|Recreation and Leisure Studies|Recreation, Leadership and Health|Sport and Recreation Management|Therapeutic Recreation") , "Therapeutic Recreation", ["Geography and Environmental Management","Planning"]) + parse("2|Geospatial Data Science|geospatial; geospatial data analysis"), ["Geography and Aviation","Public Health"], ["environment","health"], {"nursing":"Nursing isn't on Waterloo's program list.","environmental engineering":"That one is in the Faculty of Engineering."})
minors = parse("""
0|Psychology|psych
0|Economics|econ
0|English|
0|Mathematics|math
0|Computing|computer science; cs; comp sci
0|Biology|bio
0|French|
0|History|
0|Music|
1|Philosophy|phil
1|Political Science|poli sci
1|Sociology|soc
1|Chemistry|chem
1|Physics|
1|Spanish|
1|German|
1|Anthropology|anthro
1|Entrepreneurship|entrepreneurship minor; entrepreneurship option
1|Management Studies|management
1|Communication Studies|communications
1|Legal Studies|
1|Pure Mathematics|pure math; pmath
1|Applied Mathematics|applied math; amath
1|Combinatorics and Optimization|co; c&o; combinatorics
1|Biochemistry|biochem
1|Fine Arts Studio|fine arts; fine arts studio; studio art
1|Human Resources Management|hrm; human resources; hr
2|Cognitive Science|cog sci; cogsci
2|Neuroscience|
2|Astrophysics|
2|Aviation|
2|Digital Arts Communication|dac; digital arts
2|Tourism|
2|Classical Studies|classics
2|Gender and Social Justice|gender studies; gsj
2|International Studies|
2|International Trade|
2|Business Economics|
2|Economic Theory|
2|Economic Policy|
2|Econometrics and Data Analysis|econometrics
2|Peace and Conflict Studies|pacs
2|Religion, Culture, and Spirituality|religion; religious studies
2|Sexualities, Relationships, and Families|srf
2|Social Development Studies|sds
2|Social Innovation|
2|Knowledge Integration|ki
2|Human Rights|
2|Human Sciences|
2|East Asian Studies|east asian
2|Canadian Studies|
2|Indigenous Studies|
2|Italian Studies|italian
2|Jewish Studies|
2|Earth Sciences|earth science
2|Biophysics|
2|Human Nutrition|nutrition
2|Medical Physiology|physiology
2|Gerontology|
2|Environment, Resources and Sustainability|ers
2|Geography and Environmental Management|geography
2|Urban Studies|
2|Event Management|event planning
2|Technical Writing|
2|Applied Language Studies|applied linguistics
3|Medieval Studies|medieval
3|Canadian Politics and Public Policy|public policy; canadian politics
3|Catholic Studies|
3|Politics and Business|
3|Indigenous Entrepreneurship|
3|Cultural Identities|
3|Russian and East European Studies|russian
3|Studies in Islamic and Arab Cultures|islamic studies; arab cultures
3|Parks|
3|Performance Creation|theatre; theater
3|Visual Culture in a Global Context|visual culture
3|Addictions, Mental Health, and Policy|addictions
3|Ergonomics and Injury Prevention|ergonomics
3|Mennonite Studies|mennonite
4|Church Music and Worship|church music
""")
add(1, "p-minors", "Programs", "Name a minor open to all undergraduate students at Waterloo.", "Any subject on the university's minors page counts.", [["Minors", U + "future-students/programs/minors"]], minors, ["Astrophysics","Cognitive Science","Digital Arts Communication"], ["business","science","arts"])
CODE_T = {0:"CS MATH PSYCH ECON BIOL CHEM PHYS ENGL STAT", 1:"ECE ME CHE CIVE SE SYDE MTE AFM CO PMATH AMATH ACTSC PHIL HIST SOC KIN HLTH PSCI FR SPAN GEOG ARTS NE BME CFM MSCI ANTH COMMST ARCH GBDA MUSIC FINE JAPAN PLAN SCI PD COOP GENE",
          3:"GRK LAT CMW CROAT DUTCH MENN HUMSC REES BASE MTHEL ITALST SI WKRPT PDPHRM PDARCH SWREN INDENT APPLS GERON HHUM VCULT CDNST BLKST UNIV JS CI", 4:"MOHAWK"}
ct = {c: t for t, s in CODE_T.items() for c in s.split()}
crs = [l.split("|") for l in (R/"src/course-codes.txt").read_text().splitlines()]
crs = [c for c in crs if c[0] != "BUS"]
add(1, "p-codes", "Courses", "Name a course subject code used at Waterloo.", "Just the letters that come before a course number.", [["Undergraduate Calendar 2023-2024, course index", "https://academic-calendar-archive.uwaterloo.ca/undergraduate-studies/2023-2024/page/Course-Descriptions-Index.html"]],
    [{"n": f"{c} ({n})", "t": ct.pop(c, 2), "a": [c]} for c, n in crs], ["CO (Combinatorics and Optimization)","PMATH (Pure Mathematics)","KIN (Kinesiology)"]); assert not ct, ct
grad = [l for l in (R/"src/grad-subjects.txt").read_text().splitlines() if l != "Business and Entrepreneurship"]
GA = {"Computer Science":"cs;comp sci","Electrical and Computer Engineering":"ece;electrical engineering;computer engineering","Mechanical and Mechatronics Engineering":"mme;mechanical engineering;mechatronics engineering;mechanical;mechatronics","Systems Design Engineering":"syde;systems design","Civil Engineering":"civil","Chemical Engineering":"chem eng","Biomedical Engineering":"bme","Business, Entrepreneurship and Technology":"mbet;business and entrepreneurship","Psychology":"psych","Economics":"econ","Statistics":"stats","Pure Mathematics":"pure math","Applied Mathematics":"applied math","Combinatorics and Optimization":"c&o;co;combinatorics","Computational Mathematics":"computational math;comp math","Political Science":"poli sci","Peace and Conflict Studies":"pacs;peace studies","Taxation":"tax;mtax","Vision Science":"optometry","Data Science and Artificial Intelligence":"mdsai;artificial intelligence;ai","Development Practice":"mdp","Digital Experience Innovation":"mdei","French Studies":"french","Fine Arts":"fine art;studio art","Public Health":"mph","Cybersecurity and Privacy":"cybersecurity","Quantitative Finance":"mqf","Theological Studies":"theology","Recreation and Leisure Studies":"leisure studies;recreation","Mathematics for Teachers":"mmt;math for teachers","Management Science and Engineering":"management engineering","Management Science":"management sciences","Classical Studies":"classics","Social Work":"msw","Actuarial Science":"act sci"}
add(1, "p-grad", "Graduate studies", "Name a subject you can study in a graduate program at Waterloo.", "Master's, doctoral and graduate diploma subjects all count.", [["Graduate programs A-Z", U + "future-graduate-students/programs"]],
    simple(grad, {0:"Computer Science|Physics|Chemistry|Biology|Economics|Psychology|Accounting|Electrical and Computer Engineering|Mechanical and Mechatronics Engineering|Statistics|English|History", 1:"Applied Mathematics|Architecture|Biomedical Engineering|Chemical Engineering|Civil Engineering|Kinesiology|Philosophy|Political Science|Public Health|Pharmacy|Data Science|Sociology|Systems Design Engineering|Pure Mathematics|Social Work|Combinatorics and Optimization|Actuarial Science|Planning|Geography|Business, Entrepreneurship and Technology|Cybersecurity and Privacy|Taxation|Data Science and Artificial Intelligence|Anthropology", 3:"Development Practice|Digital Experience Innovation|Electric Power Engineering|Health Evaluation|Health Informatics and Analytics|Climate Risk Management|Public Service|Religion, Culture, and Society|Entrepreneurship and Organization|Social and Ecological Sustainability|Social and Legal Studies|Sport and Recreation Leadership|Mathematics for Teachers|Economic Development and Innovation|Theological Studies|Kinesiology and Health Sciences|Actuarial Science and Quantitative Finance", 4:"Catholic Thought"}, GA), ["Taxation","Cybersecurity and Privacy"], ["engineering","business","math","science"])

# ---------------------------------------------------------------- slot 2: campus life
FOOD = [["Food Services locations", U + "food-services/locations-and-hours"]]
food = parse("""
0|Tim Hortons|tims; timmies; tim hortons slc; tim hortons dc
0|Starbucks|starbucks stc; starbucks exp
0|Subway|
0|Pizza Pizza|
1|Brubakers Food Court|brubakers; brubaker's; slc food court; food court
1|Mudie's|mudies; mudies residence dining hall; v1 cafeteria; village 1 cafeteria
1|Browsers Café|browsers; browsers cafe; library cafe
1|Shawarma Hub|shawarma
1|Teriyaki Experience|teriyaki
1|Jugo Juice|jugo
1|Quesada|quesada burritos
2|REVelation|revelation; rev cafeteria; rev dining hall
2|The Market|market; cmh market; cmh dining hall; cmh cafeteria
2|South Side Marketplace|southside marketplace; south side; sch food court
2|Liquid Assets Café|liquid assets; liquid assets cafe
2|Ev3rgreen Café|evergreen; evergreen cafe; ev3rgreen; ev3rgreen cafe; ev3 cafe
2|CEIT Café|ceit; ceit cafe; eit cafe
2|Masala|
2|ML's Diner|mls diner; ml diner; mls
2|Rolltation|
3|Chef and the Farmer: Smokehouse|chef and the farmer; smokehouse
3|The Pasta Lab|pasta lab
3|The Whet Noodle|whet noodle; wet noodle
3|DC Bytes|bytes
4|Warriors Fuel|warrior fuel
""")
add(2, "f-all", "Food", "Name a Food Services location at Waterloo.", "Cafés, dining halls, restaurants and food courts all count.", FOOD, food, ["Browsers Café","Jugo Juice"], ["cafe","cafeteria","coffee","pizza"], {"lazeez":"It isn't a Food Services location.","mcdonalds":"It isn't a Food Services location.","math cnd":"The Math CnD is run by students, not Food Services.","cnd":"Student coffee shops aren't run by Food Services."})
FL = {"LIB":0,"SLC":0,"DC":0,"STC":0,"V1":0,"REV":1,"CMH":1,"SCH":1,"HH":2,"ML":2,"EV3":2,"EIT":2,"EXP":2,"EC5":3,"CIF":4}
fb = [copy.deepcopy(a) for a in buildings if code(a) in FL]
for a in fb: a["t"] = FL[code(a)]
assert len(fb) == len(FL)
add(2, "f-where", "Food", "Name a campus building where you can find a Food Services location.", "Building names and codes both count.", FOOD + MAP[:1], fb, [by["HH"],by["SCH"]], ["library","residence"], {"mc":"Food Services doesn't list a location there."})
flex = parse("""
0|Campus Pizza|
0|Williams Fresh Café|williams; williams fresh cafe; williams cafe
1|Chaska|
1|Flock Stop|
1|Farah Foods|farahs; farah
2|Izna Poké Plus|izna; izna poke; izna poke plus
2|Wok Stop|
2|Smarty Pants|
3|Score Pizza|score
3|Chef on Call|
4|Sweet Lou's Cookies|sweet lous; sweet lous cookies
""")
add(2, "f-flex", "Food", "Name a restaurant that accepts Flex Dollars as a Flex Partner.", "These are separate from the university's own Food Services locations.", [["Flex Partners", U + "food-services/about-us/flex-partners"]], flex, ["Farah Foods"], ["pizza","cafe","cookies"], {"tim hortons":"That's a Food Services location. Flex Partners are listed separately.","lazeez":"It isn't on the Flex Partners list."})
sports = parse("""
0|Basketball|mens basketball; womens basketball
0|Hockey|ice hockey; mens hockey; womens hockey
0|Football|
0|Soccer|mens soccer; womens soccer
0|Volleyball|mens volleyball; womens volleyball
1|Swimming and Diving|swimming; swim; diving
1|Badminton|
1|Track and Field|track; track & field
1|Rugby|mens rugby; womens rugby
1|Tennis|
1|Baseball|
1|Golf|
2|Cross Country|cross country running; xc
2|Curling|
2|Squash|
2|Rowing|
2|Field Hockey|
2|Cheerleading|cheer
3|Fencing|
3|Figure Skating|skating
4|Nordic Skiing|cross country skiing; nordic
""")
add(2, "sports", "Athletics", "Name a sport with a Waterloo Warriors team.", "Teams with a page on the Warriors athletics site count.", [["Waterloo Warriors athletics", "https://athletics.uwaterloo.ca/"], ["Sports and recreation", U + "future-students/student-life/sports-recreation"]], sports, ["Badminton","Rugby","Curling"], nope={"quidditch":"The Warriors athletics site doesn't list a team.","lacrosse":"The Warriors athletics site doesn't list a team."})
SLCF = "Tim Hortons|Subway|Pizza Pizza|Brubakers Food Court|Shawarma Hub|Teriyaki Experience|Jugo Juice|Quesada|Masala|Chef and the Farmer: Smokehouse"
slcf = pick(food, P(SLCF), "Chef and the Farmer: Smokehouse") + pick(flex, P("Chaska|Flock Stop|Smarty Pants|Wok Stop"), "Wok Stop", ["Chaska"])
for a in slcf: 
    if a["n"] in ("Wok Stop","Smarty Pants"): a["t"] = 3
    if a["n"] in ("Chaska","Flock Stop"): a["t"] = 2
add(2, "f-slc", "Food", "Name a place to get food in the Student Life Centre.", "Food Services locations and Flex Partners in the SLC both count.", FOOD + [["Flex Partners", U + "food-services/about-us/flex-partners"]], slcf, ["Jugo Juice","Quesada"], ["pizza","coffee"], {"starbucks":"Starbucks is in STC and the Health Expansion Building.","mudies":"Mudie's is in Village 1."})

# ---------------------------------------------------------------- slot 3: student life
T = lambda s: [n for n in s.split("|")]
def team(id, q, hint, cats, names, gem, common, clever):
    add(3, id, "Student life", q, hint, [[f"Design team directory: {c.replace('-', ' ')}", TEAM + c] for c in cats], pick(teams, has(*T(names)), gem, common), clever, ["formula","concrete","car team"])
team("t-move", "Name a design team that builds something that drives or flies.", "Teams listed under Automotives & Transportation or Aerospace & Space Technology count.", ["automotives-transportation","aerospace-space-technology"],
     "Baja SAE|Electrium Mobility|Midnight Sun Solar Car Team|UW Formula Electric (UWFE)|UWAFT (University of Waterloo Automotive Future Team)|UW Orbital|WatArrow|Waterloo Aerial Robotics Group (WARG)|Waterloo Rocketry|Waterloo Space Research Team (WSRT)", "WatArrow", ["Baja SAE"], ["UW Orbital"])
team("t-hard", "Name a design team that works on hardware and firmware.", "Teams listed under Hardware & Firmware count.", ["hardware-firmware"],
     "Baja SAE|Midnight Sun Solar Car Team|Robotics Team (UWRT)|UW Formula Electric (UWFE)|UW High Performance Computing (UWHPC)|UW Orbital|UW VEX U Robotics|UWAFT (University of Waterloo Automotive Future Team)|WATBOTs|Waterloo Aerial Robotics Group (WARG)|Waterloo Rocketry|WATOLINK", "UW High Performance Computing (UWHPC)", ["Robotics Team (UWRT)"], ["WATOLINK","Waterloo Aerial Robotics Group (WARG)"])
team("t-soft", "Name a design team that does software or artificial intelligence.", "Teams listed under Software Development or Artificial Intelligence count.", ["software-development","artificial-intelligence"],
     "UW Blueprint|UW High Performance Computing (UWHPC)|UW Reality Labs|UW VEX U Robotics|Wat Street|WAT.ai|WATonomous|MedTechRobotics", "Wat Street", ["UW Blueprint"], ["UW Reality Labs"])
asoc = parse("""
0|Economics Society|economics; econ society; econsoc; econ
0|Psychology Society|psychology; psych society; psychsoc; psych
0|English Society|english
0|History Society|history
1|Accounting and Finance Student Association|afsa; accounting and finance; accounting
1|Arts and Business Society|arts and business
1|Philosophy Society|philosophy; philsoc
1|Political Science Students Association|political science; poli sci; pssa
1|Sociology Society|sociology
1|Global Business and Digital Arts (GBDA) Society|gbda; gbda society; global business and digital arts
1|Music Society|music
1|Legal Studies Society|legal studies
1|Anthropology Society|anthropology
2|Communication Arts Society|communication arts
2|Human Resources Society|human resources; hr society; hr
2|French Society (Le Cercle Français)|french; le cercle francais; cercle francais; french society
2|Gender and Social Justice Society|gender and social justice
2|Peace and Conflict Society|peace and conflict; pacs; peace and conflict studies
2|Sexualities, Relationships and Families Society|srf; sexualities relationships and families
2|Theatre Students Union|theatre; theater; theatre union
3|Classics and Medieval Society|classics; medieval; classics and medieval
4|Society of Fine Artists (SOFA)|sofa; society of fine artists; fine arts
""")
add(3, "s-arts", "Student life", "Name a student society in the Faculty of Arts.", "Naming its subject is enough.", [["Student life in Arts", U + "future-students/student-life/arts"]], asoc, ["Philosophy Society","Legal Studies Society"], ["arts"])
msoc = parse("""
0|Computer Science Club|csc; cs club; csclub; computer science
0|Mathematics Society|mathsoc; math society; math soc
0|Women in Computer Science (WiCS)|wics; women in computer science; women in cs
1|Data Science Club|dsc; data science
1|Women in Mathematics (WIM)|wim; women in math; women in mathematics
1|Actuarial Sciences Club|actsci club; actuarial science club; act sci club; actuarial science
1|Statistics Club|stats club; stat club; statistics
1|Pure Math, Applied Math and Combinatorics & Optimization Club|pmc; pmamco club; pure math club; pure math applied math and combinatorics and optimization club
1|Physics Undergraduate Society (PhysClub)|physclub; physics club; physics
1|Chemistry Club (ChemClub)|chemclub; chem club; chemistry
2|Women in Science, Technology, Engineering, and Mathematics (WiSTEM)|wistem; women in stem
2|Entrepreneurship Society|entrepreneurship
2|Financial Analysis and Risk Management Student Association|farmsa; farm student association; farm
2|Biology Undergraduate Student Society (BUGS)|bugs; biology society; biology
2|Biochem Student Association (BSA)|bsa; biochem; biochemistry; biochem student association
2|Biomedical Science Student Association (BMSA)|bmsa; biomed; biomedical sciences
2|Science and Business Students' Association (SBSA)|sbsa; science and business
3|Materials & Nanosciences Society (MNS)|mns; mns society; materials and nanosciences
4|Earth Sciences Undergraduate Society (WATROX)|watrox; earth sciences; earth science
""")
add(3, "s-mathsci", "Student life", "Name a student club or society in the Faculty of Mathematics or the Faculty of Science.", "Either faculty counts, and so do short forms.", [["Student life in Mathematics", U + "future-students/student-life/mathematics"], ["Student life in Science", U + "future-students/student-life/science"]], msoc, ["Actuarial Sciences Club","Data Science Club"], ["science","math","women in"], {"engsoc":"The Engineering Society belongs to a different faculty."})

# ---------------------------------------------------------------- slot 4: academics and research
ACAD = [["Faculties and academics", U + "faculties-academics"]]
starts = lambda w: (lambda a: w in a["n"])
add(4, "r-inst", "Research", "Name a research institute at the University of Waterloo.", "It needs the word Institute in its name.", ACAD, pick(research, lambda a: "Institute" in a["n"], "Institute for Polymer Research (IPR)", ["Water Institute"]), ["Games Institute"], ["quantum","nano","water","ai","institute","energy"], {"perimeter":"The Perimeter Institute is independent of the university.","perimeter institute":"The Perimeter Institute is independent of the university.","balsillie":"That's a school, so it doesn't count here."})
add(4, "r-centre", "Research", "Name a research centre at the University of Waterloo.", "It needs the word Centre in its name.", ACAD, pick(research, lambda a: "Centre" in a["n"], "Heritage Resources Centre", ["Waterloo Centre for Automotive Research (WatCAR)"]), ["Waterloo Centre for Astrophysics (WCA)"], ["centre","research centre"], {"davis centre":"That's a building. This prompt is about research centres.","student life centre":"That's a building. This prompt is about research centres."})
schools = parse("""
0|School of Pharmacy|pharmacy
0|School of Architecture|architecture
0|School of Accounting and Finance|accounting and finance; saf; accounting
0|David R. Cheriton School of Computer Science|cheriton; cheriton school; computer science; school of computer science; cs
1|School of Optometry and Vision Science|optometry; optometry and vision science
1|Conrad School of Entrepreneurship and Business|conrad; conrad school; entrepreneurship
1|School of Planning|planning
1|School of Public Health Sciences|public health; public health sciences; sphs
1|Balsillie School of International Affairs|balsillie; bsia; balsillie school; international affairs
1|Stratford School of Interaction Design and Business|stratford; stratford school; interaction design
2|School of Economics|economics
2|School of Psychology|psychology
2|School of Social Work|social work
2|School of Environment, Resources and Sustainability|sers; environment resources and sustainability
3|School of Environment, Enterprise and Development|seed; environment enterprise and development
3|School of Social, Political and Historical Research|social political and historical research
4|School of Critical and Creative Humanities|critical and creative humanities; humanities
""")
add(4, "a-schools", "Academics", "Name a school within the University of Waterloo.", "It needs to have School in its name, such as a professional school.", ACAD, schools, ["Balsillie School of International Affairs","School of Optometry and Vision Science"], ["school","engineering","business","environment"], {"ivey":"Ivey is part of Western University.","lazaridis":"The Lazaridis School is at Wilfrid Laurier University.","school of engineering":"Engineering is a faculty."})
facs = parse("""
0|Faculty of Engineering|engineering
0|Faculty of Mathematics|math; mathematics
0|Faculty of Arts|arts
0|Faculty of Science|science
1|Faculty of Environment|environment
1|Faculty of Health|health
1|St. Jerome's University|st jeromes; sju; saint jeromes
1|Conrad Grebel University College|grebel; conrad grebel; cguc
1|Renison University College|renison
2|United College|st pauls
2|Cambridge campus|cambridge
2|Kitchener campus|kitchener
4|Stratford campus|stratford
""")
add(4, "a-parts", "Academics", "Name a faculty, university college or satellite campus of Waterloo.", "All three kinds count.", ACAD, facs, ["Conrad Grebel University College","Renison University College"], nope={"laurier":"That's the other university down the road.","ahs":"That faculty has a shorter name now.","applied health sciences":"That faculty has a shorter name now."})
depts = parse("""
0|Computer Science (David R. Cheriton School of)|computer science; cs; cheriton school
0|Psychology (School of)|psychology; psych
0|Biology|bio
0|Chemistry|chem
0|Physics and Astronomy|physics; astronomy
0|Economics (School of)|economics; econ
0|Electrical and Computer Engineering|ece; electrical engineering; computer engineering
0|Mechanical and Mechatronics Engineering|mme; mechanical engineering; mechatronics engineering; mechanical; mechatronics
0|History|
1|Philosophy|
1|Chemical Engineering|chem eng
1|Civil and Environmental Engineering|cee; civil engineering; environmental engineering; civil
1|Systems Design Engineering|syde; systems design
1|Software Engineering|se
1|Architecture (School of)|architecture
1|Pharmacy (School of)|pharmacy
1|Optometry and Vision Science (School of)|optometry
1|Accounting and Finance (School of)|saf; accounting; accounting and finance
1|Pure Mathematics|pure math; pmath
1|Applied Mathematics|applied math; amath
1|Combinatorics and Optimization|co; c&o; combinatorics
1|Statistics and Actuarial Science|statistics; actuarial science; stats; act sci
1|Political Science|poli sci
1|Sociology and Legal Studies|sociology; legal studies
1|English Language and Literature|english
1|Kinesiology and Health Sciences|kinesiology; kin
1|Biomedical Engineering|bme
1|Nanotechnology Engineering|nano; nanotechnology
1|Fine Arts|
1|Anthropology|
1|Geography and Environmental Management|geography; gem
1|Music|
2|Biochemistry|
2|Planning (School of)|planning
2|Public Health Sciences (School of)|public health; public health sciences
2|Earth and Environmental Sciences|earth sciences; earth science
2|Management Science and Engineering|management engineering; management sciences; management science
2|Recreation and Leisure Studies|recreation; leisure studies
2|French Studies|french
2|Classical Studies|classics
2|Communication Arts|communications; communication studies
2|Global Business and Digital Arts|gbda
2|Science and Business|
2|Peace and Conflict Studies|pacs
2|Gender and Social Justice|
2|Social Work (School of)|social work
2|Social Development Studies|sds
2|Knowledge Integration|ki
2|Conrad School of Entrepreneurship and Business|conrad school; entrepreneurship
2|Balsillie School of International Affairs|balsillie; international affairs
2|Stratford School of Interaction Design and Business|stratford school; interaction design
2|Environment, Resources and Sustainability (School of)|sers; environment resources and sustainability
2|Environment, Enterprise and Development (School of)|seed; environment enterprise and development
2|Religion, Culture and Spirituality|religious studies
2|Sexuality, Relationships, and Families|srf
2|Culture & Language Studies|culture and language studies
3|Applied Language Studies|
3|Critical and Creative Humanities (School of)|critical and creative humanities
3|English Language Institute (Renison ELI)|eli; english language institute
3|Germanic and Slavic Studies|german; germanic
3|Italian Studies|italian
3|Jewish Studies|
3|Medieval Studies|medieval
3|Social, Political and Historical Research (School of)|social political and historical research
3|Theological Studies|theology
4|Spanish and Latin American Studies|spanish; latin american studies
""")
add(4, "a-depts", "Academics", "Name an academic department or school at Waterloo.", "Departments, schools and program units on the university's official list count.", ACAD, depts, ["Combinatorics and Optimization","Systems Design Engineering","Philosophy"], ["engineering","science","arts","math","environment","health"])

# ---------------------------------------------------------------- slot 5: history and innovation
pres = lambda w: (lambda a: w in a["n"])
add(5, "l-pres", "History", "Name someone who has been president of the University of Waterloo.", "Current and former presidents count. A last name is enough.", [Q[5]["sources"][0], Q[5]["sources"][2]], pick(leaders, pres("(president"), "James Downey (president, 1993-1999)"), ["J. Gerald Hagey (president, 1958-1969)"], nope={"lazaridis":"Mike Lazaridis was chancellor, not president.","porter":"Dana Porter was chancellor, not president."})
add(5, "l-chan", "History", "Name someone who has been chancellor of the University of Waterloo.", "Current and former chancellors count. A last name is enough.", [Q[5]["sources"][1], Q[5]["sources"][3]], pick(leaders, pres("(chancellor"), "J. Page Wadsworth (chancellor, 1985-1991)", ["Mike Lazaridis (chancellor, 2003-2009)"]), ["Dana Porter (chancellor, 1960-1966)"], nope={"goel":"Vivek Goel was president, not chancellor.","johnston":"David Johnston was president, not chancellor.","hamdullahpur":"Feridun Hamdullahpur was president, not chancellor."})
N = U + "news/"; NEWS = [["Velocity companies surpass $3 billion", N + "velocity-companies-surpass-3-billion-funding-0"], ["Waterloo-linked startups", N + "waterloo-linked-startups-track-billion-dollar-annual"], ["Narwhal List", N + "waterloo-alumni-are-climbing-narwhal-list"], ["Made by Waterloo", N + "made-waterloo"], ["Top 100 tech companies to watch", N + "waterloo-startups-well-represented-top-100-tech-companies"], ["Waterloo's history", U + "about/history"]]
firms = parse("""
0|BlackBerry|rim; research in motion
0|Instacart|
0|Faire|
0|OpenText|open text
0|D2L (Desire2Learn)|d2l; desire2learn; desire to learn; brightspace
0|ApplyBoard|apply board
1|Kik Interactive|kik
1|Vidyard|
1|Clearpath Robotics|clearpath
1|PagerDuty|pager duty
1|Databricks|
1|Wish|
1|Embark Trucks|embark
1|Miovision|
1|Maplesoft|maple
1|Arctic Wolf|
1|Avidbots|
1|ClearCo|clearbanc
2|MappedIn|mapped in
2|Axonify|
2|eSentire|
2|Auvik Networks|auvik
2|Netskope|
2|Blend|
2|Float|
2|GooseChase|goose chase
2|Ecopia|
2|Alchemy|exoshield
2|Solink|
2|Trusscore|
2|Paytm Labs|paytm
2|MedMe Health|medme
2|Uvaro|
2|Able Innovations|
3|GeoMate|
3|ISARA|
3|IntelliCulture|
3|LabsCubed|labs cubed
3|MinuteBox|
3|Aterlo Networks|aterlo
3|Agilicus|
3|Shinydocs|
3|ProNavigator|
3|Pocketed|
3|Surex|
3|Edgecom Energy|edgecom
3|Mandel Diagnostics|
3|CELLECT Laboratories|cellect
3|Lumatus Semiconductor|lumatus
3|Huex Labs|huex
3|DirtMarket|
3|Chocolate Soup|
3|Crux OCM|crux
3|Pronti|
3|Adaptive Pulse|
3|Jeeves|
3|WFHomie|
3|Perfect Recall|
3|1Mentor|
3|TAMVOES Health|tamvoes
3|Brightly|
3|Optimyzed Brain|
4|Super PawBox|pawbox; paw box
""")
add(5, "c-all", "Innovation", "Name a company that the University of Waterloo lists as having a Waterloo connection.", "Founders, senior staff or support from Velocity can be the connection.", NEWS, firms, ["Kik Interactive","Clearpath Robotics","Maplesoft"], nope={"velocity":"That's the incubator. Which company came out of it?","google":"It hires here, but it isn't on the university's lists.","shopify":"It isn't in the university articles this list uses.","microsoft":"It hires here, but it isn't on the university's lists.","communitech":"It supports startups. Name a company instead."})
F = lambda s: P(s)
add(5, "c-billion", "Innovation", "Name a company with a Waterloo connection that has been valued at more than $1 billion.", "Companies the university has described this way or called a unicorn count.", NEWS[:3], pick(firms, F("Instacart|Faire|ApplyBoard|PagerDuty|Databricks|Wish|Embark Trucks|Arctic Wolf|ClearCo|eSentire|Netskope|Blend"), "Blend"), ["Wish","PagerDuty"], nope={"blackberry":"The articles behind this prompt don't list it. Try a newer company.","shopify":"It isn't in the university articles this list uses."})
add(5, "c-velocity", "Innovation", "Name a company that came through Waterloo's Velocity incubator.", "Companies the university has linked to Velocity count.", NEWS + [["Inside the ecosystem", N + "inside-ecosystem-behind-waterloos-entrepreneurial-success"]], pick(firms, F("ApplyBoard|Faire|Embark Trucks|Vidyard|Ecopia|Avidbots|Alchemy|Trusscore|Float|Able Innovations|MedMe Health|GeoMate|Mandel Diagnostics|CELLECT Laboratories"), "GeoMate", ["Vidyard"]), ["Avidbots"], nope={"blackberry":"BlackBerry is older than Velocity.","velocity":"That's the incubator. Which company came out of it?","kik":"The articles behind this prompt don't link it to Velocity."})

# ---------------------------------------------------------------- slot 6: people
prof = parse("""
0|Donna Strickland (2025)|strickland; donna strickland
1|Robert Jan van Pelt (2005)|van pelt; robert van pelt; robert jan van pelt
1|Linda Nazar (2016)|nazar; linda nazar
1|Anita Layton (2025)|layton; anita layton
1|Stuart McGill (2010)|mcgill; stuart mcgill; stu mcgill
1|Robert Mann (2022)|mann; robert mann; robb mann
2|Raouf Boutaba (2024)|boutaba; raouf boutaba
2|Philip Beesley (2023)|beesley; philip beesley
2|Doug Stinson (2013)|stinson; doug stinson; douglas stinson
2|Ming Li (2009)|li; ming li
2|Ian Munro (2006)|munro; ian munro
2|Tamer Özsu (2018)|ozsu; tamer ozsu
2|N. Asokan (2026)|asokan; n asokan
2|Phelim Boyle (2006)|boyle; phelim boyle
2|William Cook (2015)|cook; william cook; bill cook
2|Janusz Pawliszyn (2010)|pawliszyn; janusz pawliszyn
2|Geoffrey Fong (2023)|fong; geoffrey fong; geoff fong
2|Jennifer Clapp (2021)|clapp; jennifer clapp
2|Daniel Scott (2025)|scott; daniel scott
2|John McPhee (2026)|mcphee; john mcphee
2|Randy Harris (2026)|harris; randy harris
2|Mary Thompson (2004)|thompson; mary thompson
2|Sherman Shen (2017)|shen; sherman shen
2|Lyndon Jones (2020)|jones; lyndon jones
3|Claudio Cañizares (2020)|canizares; claudio canizares
3|Richard J. Cook (2020)|richard cook
3|John Hirdes (2022)|hirdes; john hirdes
3|Philippe Van Cappellen (2024)|van cappellen; philippe van cappellen
3|En-Hui Yang (2024)|yang; en-hui yang
3|Weihua Zhuang (2021)|zhuang; weihua zhuang
3|Roy Cameron (2008)|cameron; roy cameron
3|William Coleman (2015)|coleman; william coleman
3|Ken Davidson (2007)|davidson; ken davidson
3|Keith Hipel (2007)|hipel; keith hipel
3|Ellsworth LeDrew (2009)|ledrew; ellsworth ledrew
3|Terry McMahon (2005)|mcmahon; terry mcmahon
3|Flora Ng (2008)|ng; flora ng
3|Jacob Sivak (2007)|sivak; jacob sivak
3|Cameron Stewart (2004)|stewart; cameron stewart
3|Joanne Wood (2017)|wood; joanne wood
4|François Paré (2012)|pare; francois pare
""")
add(6, "x-uprof", "People", "Name someone who has held the title of University Professor at Waterloo.", "This is a special honour, held by about 40 people. A last name is enough.", [["University Professors", U + "faculty-academic-life/honors-and-awards/university-professors"]], prof, ["Stuart McGill (2010)","Linda Nazar (2016)"], nope={"goose":"The goose is still waiting for tenure."})
HON = Q[6]["sources"]; hn = {a["n"]: a for a in honorary}
def full(x):
    m = [n for n in hn if x in n]; assert len(m) == 1, (x, m); return m[0]
def hon(id, q, hint, keep, gem, common, clever):
    add(6, id, "People", q, hint + " A last name is usually enough.", HON, pick(honorary, keep, full(gem), [full(c) for c in common]), [full(c) for c in clever], sorted(SURNAMES), nope={"goose":"The goose is still waiting for one."})
hon("h-math", "Name someone with an honorary Doctor of Mathematics from Waterloo.", "Mathematicians and computer scientists are a good place to start.", lambda a: a["_d"] == "Doctor of Mathematics", "Cleve", ["Vinton","Tutte","Shamir","Rivest"], ["Tarjan","Alan Kay"])
hon("h-eng", "Name someone with an honorary Doctor of Engineering from Waterloo.", "Engineers, founders and business leaders are a good place to start.", lambda a: a["_d"] == "Doctor of Engineering", "Awuah", ["Altman","Mike Lazaridis"], ["Fregin","Abdul Kalam"])
hon("h-sci", "Name someone with an honorary Doctor of Science from Waterloo.", "Think of Nobel Prize winners and astronauts.", lambda a: a["_d"] == "Doctor of Science", "Hogg", ["Hadfield","Penrose"], ["Payette"])
hon("h-laws", "Name someone with an honorary Doctor of Laws from Waterloo.", "Think of politicians, authors, broadcasters and business leaders.", lambda a: a["_d"] == "Doctor of Laws", "Hitschmanova", ["David Lloyd Johnston","Rick Hansen"], ["Berton","Davis"])
hon("h-let", "Name someone with an honorary Doctor of Letters from Waterloo.", "Writers and scholars are a good place to start.", lambda a: a["_d"] == "Doctor of Letters", "Galdikas", ["Margaret Atwood","Gladwell"], ["Balsillie","Knuth"])
hon("h-new", "Name someone who received an honorary degree from Waterloo in 2010 or later.", "Granted between 2010 and 2026.", lambda a: a["_y"] >= 2010, "Maracle", ["Altman","Hadfield"], ["Rick Hansen","Cerf"])
hon("h-old", "Name someone who received an honorary degree from Waterloo before 1990.", "Granted between 1960 and 1989.", lambda a: a["_y"] < 1990, "Barker Fairley", ["Margaret Atwood"], ["Tutte","Berton"])
