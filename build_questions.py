"""Builds src/questions.json.
In the lists below: 0 Common, 1 Uncommon, 2 Rare, 3 Deep Cut, 4 One in a Krillion (exactly one per prompt).
TOO_CLEVER then marks the go-to "obscure" picks, which score 15.
Answers come from the official pages listed under `sources`. Tiers are editorial judgement."""
import json, re, pathlib
R = pathlib.Path(__file__).parent
U = "https://uwaterloo.ca/"

def parse(block):
    """Each line: tier | display name | alias; alias; ..."""
    out = []
    for line in block.strip().splitlines():
        t, n, *a = [x.strip() for x in line.split("|")]
        out.append({"n": n, "t": int(t), "a": [x.strip() for x in a[0].split(";") if x.strip()] if a else []})
    return out

buildings = parse("""
0|Mathematics & Computer Building (MC)|MC; math and computer; mathematics and computer; math building; mathematics and computer building
0|Student Life Centre (SLC)|SLC; student life centre; student life center; student centre
0|Dana Porter Library (LIB)|DP; LIB; dana porter; dana porter library; porter library
0|William G. Davis Computer Research Centre (DC)|DC; davis centre; davis center; william g davis computer research centre; davis library
0|Engineering 7 / Pearl Sullivan Engineering (PSE)|E7; PSE; engineering 7; pearl sullivan engineering; pearl sullivan
0|Physical Activities Complex (PAC)|PAC; physical activities complex
0|Science Teaching Complex (STC)|STC; science teaching complex
0|Mike & Ophelia Lazaridis Quantum-Nano Centre (QNC)|QNC; quantum nano centre; quantum nano center; lazaridis centre
1|Mathematics 3 (M3)|M3; math 3; mathematics 3
1|Engineering 5 (E5)|E5; engineering 5
1|Engineering 6 (E6)|E6; engineering 6
1|Engineering 2 (E2)|E2; engineering 2
1|Engineering 3 (E3)|E3; engineering 3
1|J.R. Coutts Engineering Lecture Hall (RCH)|RCH; coutts engineering lecture hall; coutts lecture hall; rod coutts hall; j r coutts engineering lecture hall
1|J.G. Hagey Hall of the Humanities (HH)|HH; hagey hall; hagey hall of the humanities; humanities theatre
1|William M. Tatham Centre (TC)|TC; tatham centre; tatham center; william m tatham centre; co-op building
1|Arts Lecture Hall (AL)|AL; arts lecture hall
1|South Campus Hall (SCH)|SCH; south campus hall
1|Student Village 1 (V1)|V1; village 1; student village 1
1|Ron Eydt Village (REV)|REV; ron eydt village; ron eydt
1|Claudette Millar Hall (CMH)|CMH; claudette millar hall; claudette millar
1|University of Waterloo Place (UWP)|UWP; uw place; university of waterloo place; waterloo place
1|Ira G. Needles Hall (NH)|NH; needles hall; ira g needles hall; ira needles hall
1|Physics (PHY)|PHY; physics; physics building
1|Health Services (HS)|HS; health services
1|Columbia Icefield (CIF)|CIF; columbia icefield; columbia ice field; columbia icefields
1|Psychology, Anthropology, Sociology (PAS)|PAS; psychology anthropology sociology; psychology anthropology and sociology; psychology building
2|Mathematics 4 (M4)|M4; math 4; mathematics 4
2|Douglas Wright Engineering Building (DWE)|DWE; douglas wright engineering; douglas wright engineering building; doug wright engineering
2|Carl A. Pollock Hall (CPH)|CPH; carl pollock hall; carl a pollock hall; pollock hall
2|Biology 1 (B1)|B1; biology 1
2|Biology 2 (B2)|B2; biology 2
2|Chemistry 2 (C2)|C2; chemistry 2
2|Earth Sciences & Chemistry (ESC)|ESC; earth sciences and chemistry
2|Centre for Environmental & Information Technology (EIT)|EIT; centre for environmental and information technology; environmental and information technology
2|Environment 1 (EV1)|EV1; environment 1
2|Environment 2 (EV2)|EV2; environment 2
2|Environment 3 (EV3)|EV3; environment 3
2|Modern Languages (ML)|ML; modern languages; theatre of the arts
2|B.C. Matthews Hall (BMH)|BMH; matthews hall; b c matthews hall; burt matthews hall
2|Health Expansion Building (EXP)|EXP; health expansion building; health expansion
2|School of Optometry and Vision Science (OPT)|OPT; optometry; school of optometry; optometry building; school of optometry and vision science
2|Federation Hall (FED)|FED; fed hall; federation hall
2|William Lyon Mackenzie King Village (MKV)|MKV; mackenzie king village; william lyon mackenzie king village
2|Columbia Lake Village (CLV)|CLV; columbia lake village
2|Graduate House (GH)|GH; grad house; graduate house
2|East Campus Hall (ECH)|ECH; east campus hall
2|Conrad Grebel University College (CGR)|CGR; conrad grebel; grebel; conrad grebel university college
2|Renison University College (REN)|REN; renison; renison university college
2|St. Jerome's University (STJ)|STJ; st jeromes; st jeromes university; saint jeromes
2|United College (UTD)|UTD; united college
2|School of Pharmacy (PHR)|PHR; pharmacy; school of pharmacy; pharmacy building
2|School of Architecture (ARC)|ARC; architecture; school of architecture; architecture building
3|East Campus 1 (EC1)|EC1; east campus 1
3|East Campus 2 (EC2)|EC2; east campus 2
3|East Campus 3 (EC3)|EC3; east campus 3
3|East Campus 4 (EC4)|EC4; east campus 4
3|East Campus 5 (EC5)|EC5; east campus 5
3|Energy Research Centre (ERC)|ERC; energy research centre
3|University Club (UC)|UC; university club
3|Tutors' Houses (TH)|TH; tutors houses; tutors house
3|Commissary (COM)|COM; commissary
3|General Services Complex (GSC)|GSC; general services complex
3|Central Services Building (CSB)|CSB; central services building
3|Minota Hagey Residence (MHR)|MHR; minota hagey; minota hagey residence
3|Lyle S. Hallman Institute for Health Promotion (LHI)|LHI; lyle hallman institute; hallman institute; lyle s hallman institute for health promotion
3|Research Advancement Centre (RAC)|RAC; research advancement centre; RAC1
3|Research Advancement Centre 2 (RA2)|RA2; RAC2; research advancement centre 2
3|Toby Jenkins Applied Health Research Building (TJB)|TJB; toby jenkins; toby jenkins building; toby jenkins applied health research building
3|Autonomous Vehicle Research & Intelligence Laboratory (AVR)|AVR; AVRIL; autonomous vehicle research and intelligence laboratory
3|Waterloo Centre for Integrated Manufacturing (CIM)|CIM; centre for integrated manufacturing; integrated manufacturing
3|Waterloo Free Electron Laser (WFE)|WFE; waterfel; free electron laser; waterloo free electron laser
3|Columbia Greenhouses (COG)|COG; columbia greenhouses; greenhouses; columbia greenhouse
3|Bright Starts Co-operative Early Learning Centre (BSC)|BSC; bright starts; bright starts daycare
3|Indigenous Outdoor Gathering space (IOG)|IOG; indigenous outdoor gathering space
3|Integrated Health Building (IHB)|IHB; integrated health building
3|Digital Media Stratford (DMS)|DMS; digital media stratford; stratford campus
3|Bauer Warehouse (BAU)|BAU; bauer warehouse
4|Brubacher House (BRH)|BRH; brubacher house; brubacher
""")

programs = parse("""
0|Computer Science|CS; comp sci; compsci
0|Software Engineering|SE; software eng; softeng
0|Mechanical Engineering|mech eng; mechanical
0|Computer Engineering|CE; comp eng
0|Electrical Engineering|EE; elec eng; electrical
0|Mathematics|math; maths; honours math; honours mathematics
0|Accounting and Financial Management|AFM; accounting; accounting and finance
0|Biology|bio
0|Psychology|psych; psychology bachelor of arts; psychology bachelor of science
0|Civil Engineering|civil; civ eng
0|Mechatronics Engineering|mechatronics; tron
1|Systems Design Engineering|SYDE; systems design; systems engineering
1|Chemical Engineering|chem eng
1|Management Engineering|MGTE; management eng; msci
1|Biomedical Engineering|biomedical; BME; biomedical eng; biomed eng
1|Nanotechnology Engineering|nano; nano eng; nanotechnology
1|Environmental Engineering|enviro eng
1|Architecture|arch
1|Economics|econ
1|Kinesiology|kin
1|Chemistry|chem
1|Physics|
1|Actuarial Science|act sci; actsci
1|Statistics|stats; stat
1|Data Science|
1|Health Sciences|health science; health studies
1|Computing and Financial Management|CFM
1|Business Administration (Laurier) and Computer Science (Waterloo) Double Degree|bba bcs; cs bba; bba cs; cs bba double degree; bba cs double degree; business administration and computer science
1|Business Administration (Laurier) and Mathematics (Waterloo) Double Degree|math bba; bba math; bba bmath; math bba double degree; business administration and mathematics
1|History|
1|English|english literature
1|Political Science|poli sci; polisci
1|Honours Arts and Business|arts and business
1|Optometry|
1|Pharmacy|
1|Biochemistry|biochem
1|Global Business and Digital Arts|GBDA
1|Sociology|soc
1|Philosophy|phil
1|Applied Mathematics|applied math; amath
1|Pure Mathematics|pure math; pmath
2|Combinatorics and Optimization|C&O; combinatorics; CO; c and o; combinatorics & optimisation
2|Mathematical Finance|math finance
2|Mathematical Economics|math econ
2|Mathematical Physics|math physics; math phys
2|Mathematical Studies|math studies
2|Mathematical Optimization|math optimization
2|Computational Mathematics|computational math; comp math
2|Mathematics/Business Administration|math business administration; math business; math and business
2|Mathematics/Chartered Professional Accountancy|math cpa; math accounting
2|Mathematics/Financial Analysis and Risk Management|FARM; math farm; financial analysis and risk management
2|Mathematics/Teaching|math teaching
2|Architectural Engineering|arch eng
2|Geological Engineering|geo eng; geological
2|Biomedical Sciences|biomed; biomedical science
2|Biostatistics|biostats
2|Earth Sciences|earth science
2|Environmental Sciences|environmental science; enviro sci
2|Environment and Business|enviro business; ENBUS
2|Environment, Resources and Sustainability|ERS
2|Climate and Environmental Change|
2|Geography and Environmental Management|geography; GEM
2|Geography and Aviation|geo and aviation
2|Science and Aviation|science aviation
2|Aviation|
2|Science and Business|sci bus; science business
2|Science and Financial Management|SFM
2|Sustainability and Financial Management|
2|Planning|urban planning
2|Public Health|
2|Legal Studies|
2|Communication Studies|communications
2|Music|
2|French|
2|Fine Arts|fine art; art
2|Anthropology|anthro
2|Social Development Studies|SDS
2|Information Technology Management|ITM
2|Theatre and Performance|theatre; theater
2|Physics and Astronomy|astronomy
2|Liberal Studies|
2|Honours Science|
2|Honours Arts|
2|Life Sciences|life science
2|Physical Sciences|physical science
2|Materials and Nanosciences|materials and nanoscience; nanoscience
2|Education (teaching)|education; teaching
3|Medicinal Chemistry|med chem
3|Classical Studies|classics
3|Geospatial Data Analysis|geospatial
3|Peace and Conflict Studies|PACS; peace studies
3|Religion, Culture, and Spirituality|religious studies; religion
3|Sexualities, Relationships, and Families|SRF; sexuality relationships and families
3|Gender and Social Justice|gender studies
3|Recreation and Leisure Studies|rec and leisure; leisure studies; recreation
3|Recreation, Leadership and Health|
3|Sport and Recreation Management|sport management; sports management
3|Therapeutic Recreation|
3|Human Rights and Law (LLB)|human rights and law; human rights
3|Biological and Medical Physics|medical physics; biological physics
3|Applied Mathematics with Scientific Computing and Scientific Machine Learning|scientific computing; scientific machine learning
3|Social Development Studies and Bachelor of Social Work (BSW) Double Degree|social work; bsw; bachelor of social work
3|Medical Sciences (Waterloo) and Doctor of Medicine (St. George's University)|medical sciences; doctor of medicine
4|Medieval Studies|medieval
""")
programs = [p for p in programs if p["n"] != "Aviation"]
for p in programs:
    if p["n"] == "Geography and Aviation": p["a"].append("aviation")

teams = parse("""
0|WATonomous|
0|Waterloo Rocketry|rocketry; rocketry team; rocket team; waterloo rocketry team
0|Midnight Sun Solar Car Team|midnight sun; solar car; solar car team; midnight sun solar rayce car
0|UW Formula Electric (UWFE)|formula electric; UWFE; formula e; formula e team; formula sae; fsae; formula motorsports
0|UW Blueprint|blueprint
0|WAT.ai|wat ai; watai
0|Robotics Team (UWRT)|UWRT; robotics; robotics team
1|International Genetically Engineered Machine team (iGEM)|igem; waterloo igem
1|Baja SAE|baja; uw baja
1|UW Orbital|orbital
1|UW Reality Labs|reality labs
1|Waterloo Aerial Robotics Group (WARG)|WARG; aerial robotics; aerial robotics group
1|Engineers Without Borders (EWB)|EWB; engineers without borders
1|UW Biomechatronics Design Team (Biotron)|biotron; biomechatronics; biomechatronics design team
1|UW Concrete Canoe|concrete canoe; concrete canoe team
1|Electrium Mobility|electrium
1|UWASIC|uw asic; asic
1|WATOLINK|
2|UW Concrete Toboggan|concrete toboggan; toboggan; toboggan team; concrete toboggan team
2|Steel Bridge Design Team|steel bridge; steel bridge team
2|UWAFT (University of Waterloo Automotive Future Team)|UWAFT; alternative fuels team; alternative fuel team; automotive future team; ecocar
2|Wat Street|watstreet
2|WatArrow|wat arrow
2|WATBOTs|watbot; wat bots
2|Waterloo Space Research Team (WSRT)|WSRT; space research; space research team; uw space research
2|Warrior Home Design Team|warrior home
2|UW VEX U Robotics|vex; vexu; vex u; vex robotics; vex u robotics
2|MedTechRobotics|med tech robotics; medtech robotics
2|WATFlow|wat flow
2|WATreat|wat treat; wattreat
2|WATurbine|wat turbine
2|Waterloo Hacker Fab|hacker fab
2|UW Nanorobotics Group|UWNRG; nanorobotics; nanorobotics group
3|UW High Performance Computing (UWHPC)|UWHPC; high performance computing
3|Formula Nano|
3|Industry 4.0|industry 4
3|ACI Student Design Team|ACI; american concrete institute
3|UWaterloo IISE|IISE; institute of industrial and systems engineers
3|UW Repair Club|repair club
4|Waterloo Alternative Protein Project|alternative protein project; alt protein project; alternative protein; alt protein
""")

residences = parse("""
0|Village 1 (V1)|V1; village 1; student village 1; village one
0|Claudette Millar Hall (CMH)|CMH; claudette millar; claudette millar hall
0|Ron Eydt Village (REV)|REV; ron eydt; ron eydt village
0|UW Place (UWP)|UWP; uw place; university of waterloo place; waterloo place
1|Mackenzie King Village (MKV)|MKV; mackenzie king; mackenzie king village; william lyon mackenzie king village
1|Columbia Lake Village (CLV)|CLV; columbia lake; columbia lake village
1|St. Jerome's University|STJ; st jeromes; st jeromes university; saint jeromes; sju
1|Conrad Grebel University College|CGR; CGUC; grebel; conrad grebel; conrad grebel university college
1|Renison University College|REN; renison; renison university college; ruc
2|United College|UTD; united; united college; st pauls; st pauls university college
2|Beck Hall|beck
2|Eby Hall|eby
2|Columbia Lake Village North (CLN)|CLN; CLV north; clvn; columbia lake village north
3|Wellesley Court|wellesley
3|Wilmot Court|wilmot
3|Waterloo Court|waterloo court north; waterloo court south
4|Woolwich Court|woolwich
""")

leaders = parse("""
0|Bill Rosehart (president, 2026 to present)|rosehart; bill rosehart; william rosehart
0|Vivek Goel (president, 2021-2026)|goel; vivek goel
1|Feridun Hamdullahpur (president, 2010-2021)|hamdullahpur; feridun hamdullahpur; feridun
1|David Johnston (president, 1999-2010)|johnston; david johnston; dave johnston
1|Mike Lazaridis (chancellor, 2003-2009)|lazaridis; mike lazaridis; mihalis lazaridis
1|J. Gerald Hagey (president, 1958-1969)|hagey; gerald hagey; gerry hagey; j g hagey; j gerald hagey; joseph gerald hagey
1|Dana Porter (chancellor, 1960-1966)|porter; dana porter; dana harris porter
2|Dominic Barton (chancellor, 2018-2024)|barton; dominic barton; dom barton
2|Jagdeep Singh Bachher (chancellor, 2024 to present)|bachher; jagdeep bachher; jagdeep singh bachher; jagdeep
2|Tom Jenkins (chancellor, 2015-2018)|jenkins; tom jenkins
2|Douglas Wright (president, 1981-1993)|wright; doug wright; douglas wright; d t wright
2|Ira Needles (chancellor, 1966-1975)|needles; ira needles; ira g needles; ira george needles
3|Prem Watsa (chancellor, 2009-2015)|watsa; prem watsa
3|James Downey (president, 1993-1999)|downey; james downey; jim downey
3|Burton Matthews (president, 1970-1981)|matthews; burt matthews; burton matthews; b c matthews
3|Sylvia Ostry (chancellor, 1991-1997)|ostry; sylvia ostry
3|Carl Pollock (chancellor, 1975-1978)|pollock; carl pollock; carl a pollock
3|Val O'Donovan (chancellor, 1997-2003)|o'donovan; val o'donovan; valentine o'donovan
3|J. Page Wadsworth (chancellor, 1985-1991)|wadsworth; page wadsworth; j page wadsworth
4|Josef Kates (chancellor, 1979-1985)|kates; josef kates; joseph kates
""")

research = parse("""
0|Institute for Quantum Computing (IQC)|IQC; quantum computing; quantum institute; institute of quantum computing
0|Waterloo Institute for Nanotechnology (WIN)|WIN; nanotechnology institute; institute for nanotechnology
0|Waterloo Artificial Intelligence Institute (Waterloo.ai)|waterloo ai; waterloo ai institute; ai institute; artificial intelligence institute
1|Water Institute|the water institute
1|Games Institute|GI
1|Cybersecurity and Privacy Institute (CPI)|CPI; cyber security and privacy institute; cybersecurity institute
1|Waterloo Climate Institute|climate institute
1|Centre for Education in Mathematics & Computing (CEMC)|CEMC; centre for education in mathematics and computing; centre for education in math and computing
1|Waterloo Centre for Automotive Research (WatCAR)|watcar; centre for automotive research; automotive research
2|Waterloo Centre for Astrophysics (WCA)|WCA; centre for astrophysics; astrophysics
2|Waterloo Institute for Sustainable Energy (WISE)|WISE; institute for sustainable energy; sustainable energy
2|Waterloo Institute for Sustainable Aeronautics (WISA)|WISA; institute for sustainable aeronautics; sustainable aeronautics
2|Centre for Theoretical Neuroscience (CTN)|CTN; theoretical neuroscience
2|Centre for Applied Cryptographic Research (CACR)|CACR; cryptographic research; cryptography centre
2|Centre for Bioengineering & Biotechnology (CBB)|CBB; centre for bioengineering and biotechnology
2|Centre for Ocular Research and Education (CORE)|CORE; ocular research; centre for contact lens research; contact lens research
2|Future Cities Institute|future cities
2|Schlegel-UW Research Institute for Aging (RIA)|RIA; research institute for aging; schlegel; schlegel research institute for aging
2|Centre for Mental Health Research and Treatment (CMHRT)|CMHRT; mental health research
2|Waterloo Free Electron Laser (WaterFEL)|waterfel; free electron laser
3|Waterloo Centre for Microbial Research (WCMR)|WCMR; microbial research; centre for microbial research
3|Centre for Accounting Research & Education (CARE)|CARE; accounting research; centre for accounting research and education
3|Centre for Advanced Materials Joining (CAMJ)|CAMJ; advanced materials joining
3|Centre for Computational Mathematics in Industry & Commerce (CCMIC)|CCMIC; centre for computational mathematics in industry and commerce; computational mathematics
3|Centre for Control of Emerging Contaminants (CCEC)|CCEC; emerging contaminants
3|Centre for Groundwater Research (CGR)|CGR; groundwater research; waterloo centre for groundwater research; groundwater
3|Centre for Pattern Analysis and Machine Intelligence (CPAMI)|CPAMI; pattern analysis; pattern analysis and machine intelligence
3|Centre for Pavement Engineering and Transportation Technology (CPATT)|CPATT; pavement engineering; pavement
3|Global Health Policy and Innovation Research Centre|global health policy
3|Heritage Resources Centre|heritage resources
3|Institute for Polymer Research (IPR)|IPR; polymer research
3|Southwestern Ontario Research Data Centre (SWORDC)|SWORDC; research data centre
3|Statistical Consulting and Survey Research Unit (SCSRU)|SCSRU; survey research; survey research centre
3|Waterloo Centre for German Studies (WCGS)|WCGS; german studies; centre for german studies
3|Waterloo Centre for the Advancement of Co-operative Education (WatCACE)|watcace; advancement of cooperative education; co-operative education
3|Waterloo Institute for Complexity and Innovation (WICI)|WICI; complexity and innovation
3|Waterloo Institute for Social Innovation and Resilience (WISIR)|WISIR; social innovation and resilience
3|Waterloo Advanced Analytical Research Facility (WAARF)|WAARF; advanced analytical research facility
4|Waterloo Institute for Hellenistic Studies (WIHS)|WIHS; hellenistic studies; institute for hellenistic studies
""")

# Honorary degrees: the full official list. Anyone not named below is a Deep Cut.
FAME = {
 0: "Glaswell, Malcolm|Altman, Sam|Hadfield, Chris|Lazaridis, Mike|Atwood, Margaret|Balsillie, Jim",
 1: "Johnston, David Lloyd|Jenkins, Tom|Watsa, Prem|Davis, William Grenville|Knuth, Donald E.|Payette, Julie|Penrose, Sir Roger|Cerf, Vinton|Hansen, Rick|Tutte, Bill|Fregin, Douglas|Kalam, Abdul|Lewis, Stephen|Berton, Pierre|Axworthy, Lloyd|McDonald, Art|Hagey, Joseph Gerald|Downey, James|Wright, Douglas T.|Matthews, Burton Clare|Porter, Dana Harris|Needles, Ira George",
 2: "Rivest, Ronald|Shamir, Adi|Karp, Richard M.|Cook, Stephen|Goldwasser, Shafrira (Shafi)|Liskov, Barbara|Kay, Alan|Yao, Andrew Chi-Chih|Zadeh, Lotfi|Viterbi, Andrew|Aho, Alfred|Atiyah, Sir Michael|Weinberg, Steven|Polanyi, John Charles|Bandura, Albert|Frye, Northrop|Davies, W. Robertson|Hill, Lawrence|Kogawa, Joy|MacLennan, Hugh|Robarts, John Parmenter|Schlegel, Ronald|Coutts, J. Roderick|Tatham, William M.|Ostry, Sylvia|Kates, Josef|O'Donovan, Val|Wadsworth, Jeffery Page Rein|Mirvish, Edwin|Arbour, Louise|Fraser, Sheila|Wallin, Pamela|Romanow, Roy|Hennessey, John|Jacobs, Irwin Mark|Lambert, Phyllis|Abella, Judge Rosalie Silberman|Conrad, Manfred|Cody, Gina|Sutherland, Ivan|Phillips, David|Brassard, Gilles|Hallman, Lyle|Blackstock, Cindy|Bronfman, Samuel|Bronfman, Charles|Coxeter, Harold Scott MacDonald|Graham, Ronald|Polya, George|Tarjan, Robert|Valiant, Leslie|Klawe, Maria",
 4: "Galdikas, Biruté",
}
fame = {n: t for t, s in FAME.items() for n in s.split("|")}
TITLES = {"sir","judge","colonel","general","senator","hon.","fr.","col.","cardinal","m.","jr."}
honorary, seen = [], set()
rows = [l.strip() for l in (R/"src/honorary-list.txt").read_text().splitlines()]
raw = [(rows[i], rows[i+1]) for i in range(len(rows)-1) if re.fullmatch(r"(19|20)\d\d", rows[i])]
DEGREE = {(rows[i], rows[i+1]): rows[i+2] for i in range(len(rows)-2) if re.fullmatch(r"(19|20)\d\d", rows[i])}
expanded = []
for y, n in raw:
    if n == "Desmarais, Paul & Helene": expanded += [(y, "Desmarais, Paul, Jr."), (y, "Desmarais, Hélène")]
    else: expanded.append((y, n))
for y, n in expanded:
    last, _, first = n.partition(",")
    first = first.strip()
    core = re.sub(r"\(.*?\)", "", first)
    toks = [w.strip(",") for w in core.split() if w.lower().strip(",") not in TITLES]
    full = [w for w in toks if len(w.strip(".")) > 1 and not re.fullmatch(r"([A-Z]\.)+", w)]
    al = {last, " ".join(toks + [last])}
    for w in full: al.add(f"{w} {last}")
    for nick in re.findall(r"\((.*?)\)", first): al.add(f"{nick} {last}")
    if n == "Davis, William Grenville": al.add("Bill Davis")
    if n == "Hennessey, John": al.add("John Hennessy")
    if n == "Lazaridis, Mike": al.add("Mihalis Lazaridis")
    if n == "Mirvish, Edwin": al |= {"Ed Mirvish", "Honest Ed"}
    if n == "Coutts, J. Roderick": al.add("Rod Coutts")
    if n == "Wright, Douglas T.": al.add("Doug Wright")
    if n == "Kalam, Abdul": al.add("APJ Abdul Kalam")
    if n == "Glaswell, Malcolm": first, last = "Malcolm", "Gladwell"; al |= {"Gladwell", "Malcolm Gladwell"}  # misspelled on the official page
    show = f"{first} {last}"
    show = show.replace(", Jr.", "").strip() if "Paul, Jr." in show else show
    show = re.sub(r"^Jr\.,? (.*)$", r"\1 Jr.", show)
    show = " ".join(w[:1].upper() + w[1:] for w in show.split())
    honorary.append({"n": f"{show} ({y})", "t": fame.pop(n, 3), "a": sorted(al), "_y": int(y), "_d": DEGREE.get((y, n), "Doctor of Laws")})
assert not fame, fame
# A very common last name alone shouldn't score a Deep Cut by luck, so those need a first name too.
SURNAMES = set("smith lee wong wang chan johnson brown wilson anderson stewart murray scott martin singh jackson lewis wright hall clark king jones white davis miller taylor harris thompson moore young allen green baker adams nelson hill campbell mitchell roberts carter phillips evans turner parker collins edwards morris murphy cook rogers morgan cooper reed bell bailey howard ward cox richardson wood watson brooks bennett gray james hughes price myers long foster ross simpson fisher graham marshall murray peters ferguson stone fraser hunter gordon robertson robinson lin li xu wu tang yang tse cain holmes henderson palmer sims frank george peter daniel johnston kerr mcdonald macdonald dyck conrad bourne douglas david ryan mckay woo yau park reid".split())
for a in honorary:
    if a["t"] == 3: a["a"] = [x for x in a["a"] if x.lower() not in SURNAMES]

Q = [
 dict(id="buildings", cat="Buildings", q="Name a building at the University of Waterloo.", hint="Full names, nicknames and building codes all count.",
      sources=[["2026 campus map", U+"about/sites/default/files/uploads/documents/fp3990_campusmap_2026_tour-lr-1-final-ua.pdf"], ["Floor plans index", U+"plant-operations/floor-plans"]], answers=buildings,
      vague=["engineering","math","village","environment","east campus","biology","chemistry","library","residence"], nope={"laurier":"That's the other university down the road.","dps":"Close. Try the building's code or full name."}),
 dict(id="programs", cat="Programs", q="Name an undergraduate program offered at Waterloo.", hint="Majors, double degrees and professional programs count.",
      sources=[["Undergraduate programs A-Z", U+"future-students/programs"]], answers=programs,
      vague=["engineering","science","arts","business","environment","health","studies","double degree","co-op","coop"], nope={"law":"Waterloo has no law school. Which related program do you mean?","nursing":"Nursing isn't on Waterloo's program list."}),
 dict(id="residences", cat="Residences", q="Name a student residence on Waterloo's campus.", hint="University Colleges count, and so do the halls and courts in UW Place.",
      sources=[["Residence overview", U+"future-students/residence"], ["UW Place", U+"campus-housing/residences/uwp"], ["2026 campus map", U+"about/sites/default/files/uploads/documents/fp3990_campusmap_2026_tour-lr-1-final-ua.pdf"]], answers=residences,
      vague=["village","court","hall","college"], nope={"icon":"Off campus. Only on-campus residences count.","rez one":"Off campus. Only on-campus residences count.","village 2":"Think of its current name."}),
 dict(id="teams", cat="Student life", q="Name a student design team at Waterloo.", hint="Short forms count.",
      sources=[["Sedra Student Design Centre directory", U+"sedra-student-design-centre/catalogs/directory-teams/category/all-student-design-teams"]], answers=teams,
      vague=["formula","concrete","car team","racing"], nope={"hack the north":"That's a hackathon, so it doesn't count here."}),
 dict(id="research", cat="Research", q="Name a University of Waterloo research centre or institute.", hint="Short forms count.",
      sources=[["Faculties and academics", U+"faculties-academics"], ["Science centres and institutes", U+"science/research/centres-and-institutes"]], answers=research,
      vague=["quantum","nano","water","energy","ai","climate","health"], nope={"perimeter":"The Perimeter Institute is independent of the university.","perimeter institute":"The Perimeter Institute is independent of the university.","velocity":"That's a startup incubator. Try a research centre."}),
 dict(id="leaders", cat="History", q="Name someone who has been president or chancellor of the University of Waterloo.", hint="Current and former both count. A last name is enough.",
      sources=[["Former presidents", U+"president/governance-leadership/former-presidents"], ["Former chancellors", U+"secretariat/chancellor/former-chancellors"], ["Current president", U+"president/"], ["Current chancellor", U+"secretariat/chancellor"]], answers=leaders,
      vague=[], nope={"mr goose":"Not yet.","goose":"Not yet."}),
 dict(id="honorary", cat="People", q="Name someone with an honorary degree from the University of Waterloo.", hint="Granted between 1960 and 2026. A last name is usually enough.",
      sources=[["Honorary degrees granted", U+"secretariat/honorary-degrees-granted-alphabetical-order"]], answers=honorary,
      vague=["smith"], nope={"goose":"The goose is still waiting for one."}),
]
Q[6]["vague"] = []
Q[6]["vague"] = sorted(SURNAMES)
for q, slot in zip(Q, [0, 1, 2, 3, 4, 5, 6]): q["slot"] = slot
TOO_CLEVER = {
 "buildings": ["Federation Hall (FED)", "Columbia Icefield (CIF)", "Graduate House (GH)"],
 "programs": ["Nanotechnology Engineering", "Combinatorics and Optimization", "Global Business and Digital Arts", "Actuarial Science"],
 "residences": ["Mackenzie King Village (MKV)", "Conrad Grebel University College"],
 "teams": ["UW Concrete Canoe", "UW Concrete Toboggan", "International Genetically Engineered Machine team (iGEM)"],
 "research": ["Games Institute", "Waterloo Institute for Sustainable Energy (WISE)"],
 "leaders": ["Dana Porter (chancellor, 1960-1966)", "J. Gerald Hagey (president, 1958-1969)"],
 "honorary": ["Chris Hadfield (2014)", "Mike Lazaridis (2000)", "Bill Tutte (1987)"],
}
exec((R/"bank_more.py").read_text())   # the wider bank: adds to Q and TOO_CLEVER
exec((R/"bank_extra.py").read_text()); exec((R/"bank_food.py").read_text()); exec((R/"bank_clubs.py").read_text()); exec((R/"bank_wide.py").read_text()); exec((R/"bank_aliases.py").read_text())  # co-op, food by location, housing, clubs, sports, the city
OVER = json.loads((R/"src/tier-overrides.json").read_text()) if (R/"src/tier-overrides.json").exists() else {}   # written by apply_review.py
def balance(A):   # keeps Common the smallest group: the first few listed stay Common and every rarer tier gets more
    n = len(A); k = max(1, min(6 if n < 100 else 10, (n - 5) // 5)); rank = sorted((a for a in A if a["t"] != 1), key=lambda a: a["t"])
    c = {t: sum(a["t"] == t for a in rank) for t in (0, 2, 3, 4, 5)}
    if c[0] > k: c[2] += c[0] - k; c[0] = k
    least = c[0] + 1 if n >= 10 else 1
    for t in (5, 4, 3, 2):   # take from the nearest tier that can spare one
        while c[t] < least:
            give = [x for x in (4, 3, 2) if x < t and c[x] > least] or [x for x in (3, 4) if x > t and c[x] > least] or [x for x in (4, 3, 2) if x < t and c[x] > 1 and c[t] < 1]
            if not give: break
            c[give[0]] -= 1; c[t] += 1
    i = 0
    for t in (0, 2, 3, 4, 5):
        for a in rank[i:i + c[t]]: a["t"] = t
        i += c[t]
TN = ["Common","Too Clever","Uncommon","Rare","Deep Cut","One in a Krillion"]; PT = [10,15,30,60,85,100]
for q in Q:
    names = [a["n"] for a in q["answers"]]
    assert len(names) == len(set(names)), [n for n in names if names.count(n) > 1]
    clever = set(TOO_CLEVER[q["id"]]); assert clever <= set(names), clever - set(names)
    for a in q["answers"]: a["t"] = 1 if a["n"] in clever else a["t"] + (a["t"] > 0)
    balance(q["answers"])
    edits = OVER.get(q["id"], {}); have = {a["n"] for a in q["answers"]}   # a tier of -1 removes an answer, a new name adds one
    for a in q["answers"]: a["t"] = edits.get(a["n"], a["t"])
    q["answers"] = [a for a in q["answers"] if a["t"] >= 0] + [{"n": n, "t": t, "a": []} for n, t in edits.items() if n not in have and t >= 0]
    assert OVER.get(q["id"]) or sum(a["t"] == 5 for a in q["answers"]) >= 1, q["id"]
    for a in q["answers"]: a.pop("_y", None); a.pop("_d", None)
    print(q["slot"], q["id"], len(names), [sum(a["t"] == i for a in q["answers"]) for i in range(6)])
print(len(Q), "prompts,", sum(len(q["answers"]) for q in Q), "answers, per slot", [sum(q["slot"] == s for q in Q) for s in range(7)])
(R/"src/questions.json").write_text(json.dumps(Q, ensure_ascii=False, separators=(",", ":")))
