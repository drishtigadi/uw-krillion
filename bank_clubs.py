# Student clubs. One master list feeds every club prompt. Run after bank_extra.py.
# Names come from WUSA's club directory (read through search results, 2026) and Warrior Recreation.
# Line format: tier|Full name|everyday words and short forms|tags
# M music, dance and arts; C culture and faith; G games, hobbies and social; H academic, career and health; V volunteering, politics and causes
CLUBS = """
0|UW A Cappella Club|acapella; a capella; a cappella; acapella club; singing; singing club; choir; vocal|M
0|Hip Hop, UW|hip hop; uw hip hop; uwhh; hip hop club; hip hop dance; street dance|M
0|Concert Band, UW|concert band; concert band club; band; orchestra; music; music club; instruments|M
1|DJ Club, UW|dj; dj club; djing; mixing music|M
1|Breakers, UW|breakdancing; uw breakers; breaking; breakdance club; breakdance; breakers|M
1|University of Waterloo Bhangra|uw bhangra; bhangra club; bhangra; uwaterloo bhangra; punjabi dance|M
2|UW Dhamaka|dhamaka; bollywood dance; bollywood; indian dance|M
2|CariVybz Dance Company|carivybz; caribbean dance; caribbean dance club; soca|M
2|Mambo Club|mambo; salsa; salsa club; salsa dancing; latin dance; bachata|M
2|UW Cuban Salsa Club|cuban salsa; casino rueda; rueda; cuban dance|M
3|UW Chinese Classical Dance Club|chinese classical dance; chinese dance; classical dance|M
3|Animusic Ensembles|animusic; anime music; video game music; game music|M
1|UW Kpop Club|kpop; k pop; kpop dance; k pop club; korean pop|M
3|The AcaBellas|acabellas; all female a cappella|M
3|The Unaccompanied Minors|unaccompanied minors|M
3|The Musical InterDudes|musical interdudes; interdudes|M
3|ACE (A Cappella Affiliate)|ace; ace a cappella|M
2|Creators Collective|creators; art; art club; arts club; artists; creative arts; drawing; painting|M
2|Creative Writing Club|creative writing; writing; writing club; poetry; writers|M
2|UW Films|films; film; film club; filmmaking; films creator club; movie making; video making|M
2|UW Sew-Ciety|sewing; sew ciety; sewciety; sewing club; upcycling|M
0|Fashion for Change|f4c; ffc; fashion; fashion show; charity fashion show; fashion club|M V
4|UWaterloo Chai and Verse|chai and verse; chai; south asian poetry|M C
2|Stand-up Club|stand up; stand up comedy; comedy; comedy club; standup; stand up comedy club|M G
0|Chinese Students Association (CSA), UW|chinese students association; uwcsa; csa; chinese student association; chinese; chinese club|C
0|Muslim Students' Association (MSA)|msa; muslim student association; muslim students association; muslim; islam; islamic; muslim club|C
0|University of Waterloo Korean Students' Association|uwksa; ksa; korean student association; korean students association; korean; korean club|C
0|Hindu Students Council at the University of Waterloo|hsc; hindu student council; hindu students council; hindu; hinduism; hindu club|C
0|Pakistani Students' Association|pakistani students association; psa; pakistani student association; pakistani; pakistan|C
0|UW Indian Cultural Association|indian cultural association; indian; indian students association; indian student association; indian club|C
1|Sikh Students Association (SSA)|ssa; sikh student association; sikh students association; sikh; sikhism|C
1|Waterloo Punjabi Association (WPA)|punjabi association; waterloo punjabi association; punjabi; punjabi students association; wpa|C
1|Hillel Waterloo|hillel; jewish club; jewish; judaism; jewish students association; jewish student association|C
1|University of Waterloo Tamil Networking Association (UWATNA)|uwatna; tamil; tamil students association; tamil student association; tamil networking association|C
1|University of Waterloo Vietnamese Student Association (UWVSA)|uwvsa; vsa; vietnamese; vietnamese student association; vietnamese students association|C
1|University of Waterloo Filipino Students' Association|filipino; filipino students association; filipino student association; philippines|C
1|Hong Kong Students' Association (UWHKSA)|hong kong; hksa; uwhksa; hong kong students association; hong kong student association|C
1|University of Waterloo Japanese Students Association (UW JSA)|japanese; jsa; uw jsa; japanese student association; japanese students association; japan|C
1|Black Association for Student Expression (UW BASE)|uw base; base; black; black association for student expression; black students association; black student association|C
1|African Student Association (ASA)|african; asa; african student association; african students association; africa|C
1|Association of Caribbean Students (ACS)|caribbean; acs; association of caribbean students; caribbean students association; caribbean student association|C
1|Iranian Students' Association of Waterloo (ISAW)|iranian; isaw; persian; iranian students association; iranian student association; persian club; iran|C
1|Waterloo Arab Student Association|arab; arab student association; arab students association; arabic; arab club|C
1|Power to Change|p2c; power 2 change; campus crusade for christ; christian; christianity; christian club; jesus|C
2|Gujarati Students Association (GSA)|gujarati; gujarati students association; gujarati student association|C
2|University of Waterloo Malayalee Association|uwma; malayalee; malayali; malayalee association; kerala|C
2|Ukrainian Cultural Student Association (UCSA)|ucsa; ukrainian; ukrainian students club; ukrainian cultural student association; ukrainian student association; ukraine|C
2|Bangladeshi Students' Association|bangladeshi; bangladeshi students association; bangladeshi student association; bengali; bangladesh|C
2|Sri Lankan Students' Association|sri lankan; sri lankan students association; sri lankan student association; sri lanka|C
3|Sri Lankan Student Alliance of Waterloo (SLSAW)|slsaw; sri lankan student alliance|C
2|Egyptian Student Association|egyptian; egyptian students association; egypt|C
2|Turkish Students Association|turkish; turkish student association; turkey|C
2|Romanian Student Association|romanian; romanian students association; romania|C
2|Eritrean and Ethiopian Students Association|eritrean; ethiopian; ethiopian students association; eritrean students association; ethiopia; eritrea|C
2|Somali Student Association|somali; somali students association; somalia|C
2|Telugu Student Association|telugu; telugu students association|C
2|Waterloo Sudanese Students' Association|sudanese; sudanese students association; sudanese student association; sudan|C
2|Waterloo Ismaili Students' Association|ismaili; ismaili students association; ismaili student association|C
3|North African Student Association|north african; north african students association|C
2|Association of Latin American Students (ALAS)|alas; latin american; association of latin american students; latin american student association; latin; hispanic|C
2|Culture and Language Exchange Club, UW (UWCLEC)|uwclec; language exchange; culture and language exchange club; languages; language club|C G
3|Waterloo Laadliyan|laadliyan|C
2|QTPOC KW|qtpoc; queer trans people of colour kitchener waterloo; queer and trans people of colour|C V
2|Chinese Christian Fellowship, UW|chinese christian fellowship; ccf; uwccf|C
3|UW Cantonese Chinese Christian Fellowship|uwcccf; cantonese chinese christian fellowship; cantonese christian fellowship; cantonese|C
3|Mandarin Chinese Christian Fellowship|mandarin christian fellowship; mandarin|C
3|Korean Christian Fellowship|kcf|C
3|Korean Catholic Gathering|korean catholic; catholic|C
3|Christians on Campus|christian students on campus|C
3|Youth Alive Fellowship|youth alive|C
4|Kingdom Come|kingdom come ministry|C
3|Christian Orthodox Campus-Ministry Association|orthodox christian; orthodox; christian orthodox; coptic|C
3|Thaqalayn Muslim Association (TMA)|tma; thaqalayn; shia; shia muslim|C
3|Islamic Information Center of the University of Waterloo (IICUW)|iicuw; islamic information; islamic information center|C
3|Campus Association for Bahá'í Studies at UW (CABS)|bahai; cabs; bahai studies; campus association for bahai studies|C
0|Chess Club, UW|chess; chess club|G
0|Club That Really Likes Anime (CTRL-A)|ctrl a; ctrla; anime; anime club; anime club ctrl a; club that really likes anime; manga|G
0|UW Board Games Club|board games; board game club; board games club; games; gaming; tabletop games; dungeons and dragons; dnd|G
0|UW Poker Studies Club|poker; poker club; poker studies club; texas holdem; cards|G
0|Photography Club, UW|photography; photography club; photo club; photos; camera club; cameras|G M
1|Campus Crusade for Cheese|cheese club; cheese; crusade for cheese|G
1|University of Waterloo GeoGuessr Club (UWGG)|geoguessr; geoguessr club; uwgg; geo guesser; geoguesser|G
1|UW Mario Kart|mario kart; mario kart club; nintendo|G
1|UW Cooking Club|cooking; cooking club; food club; baking; baking club; cook|G
1|Game Development Club|game dev club; game dev; game development; making video games; game design; video game development; gamedev|G H
1|Tea and Culture Club|tea club; tea; tea and culture; tea drinking|G
1|UWBobaTime|boba time; bubble tea; bubble tea club; boba club; boba|G
1|UW Book Club|book club; books; reading; reading club; literature|G
1|Smash, UW|smash; smash club; super smash bros; smash bros; uw smash|G
1|Pokemon Club|pokemon; pokemon club; pokemon go; pokemon cards|G
1|Fighting Game Club (UWFGC)|uwfgc; fgc; fighting games; fighting game; fighting game club; street fighter; tekken|G
1|UW Cubing Club|cubing; rubiks cube; rubiks cube club; rubiks; twisty puzzles; speedcubing; puzzles; cube club|G
2|UW Tetris Club|tetris; tetris club|G
2|UW Scrabble|scrabble; scrabble club; word games|G
2|UW Quizbowl|quizbowl; quiz bowl; trivia club; trivia; quiz club|G
2|MOTORLOO|car club; motor loo; cars; motorsport club; car enthusiasts; motorcycles|G
2|UW Builders Club|builders club; building things; makers club|G
2|Riichi Mahjong UW (RMUW)|riichi mahjong; mahjong; mahjong club; rmuw; japanese mahjong|G
2|Crafts 4 Charity|crafts for charity; crafts; crafting; arts and crafts; craft club|G M V
2|UW Charity Knitting Circle|knitting; knitting club; crochet; crocheting; knitting circle; charity knitting circle; knit; yarn|G V
3|Deception Board Games Club|deception; deception club; social deduction club; blood on the clocktower; mafia; werewolf; social deduction games; among us|G
2|University of Waterloo Skateboarding Club|skateboarding; skateboarding club; skateboard; skating; rollerblading; scootering; skate club|G
2|Waterloo Movie Watchers Club|movie club; movie watchers; movie watchers club; movies; watching movies|G C
2|UW Soccer Viewership Club|soccer viewership; soccer viewership club; watching soccer; soccer; watching football|G
2|UW Parks Canada Club|parks canada; parks canada club; parks; national parks; camping|G V
2|University of Waterloo Airsoft and Precision Sports Club (UWAPC)|airsoft; uwapc; airsoft club; airsoft and precision sports club; shooting|G
3|University of Waterloo Undergraduate Furry Club (UWU FC)|furry; furry club; uwu fc; furries|G
2|Yugioh Club|yugioh; yu gi oh; yugioh club; trading cards|G
3|osu! Club, UW|osu; osu club|G
3|University of Waterloo Rhythm Gaming Club|rhythm games; rhythm gaming; rhythm game; rhythm game club; dance dance revolution; ddr|G
3|Legend of the Three Kingdoms Club|three kingdoms; legend of the three kingdoms|G
3|Chinese Hip-Hop (Rap) Club|chinese hip hop; chinese rap; rap; rap club|M
3|UW Tesla Club|tesla; tesla club|G
2|Greek Council|greek life; fraternity; fraternities; sorority; sororities; frats; frat|G
0|Computer Science Club|csc; cs club; computer science; coding; coding club; programming; programming club; computers|H
0|UW Pre-Med Club|premed club; pre med; premed; pre med club; pre medical society; medicine; medical; doctors; med school|H
0|Data Science Club|dsc; data science; data; machine learning|H
0|Women in Computer Science (WiCS)|wics; women in computer science; women in cs; women in tech|H
0|Debate Society, UW|debate; debate society; debate club; debating; uw debate|H
1|UW Toastmasters|toastmasters; waterloo toastmasters club|H
2|UW Public Speaking Club|public speaking; public speaking club; speech; speaking|H
1|Women in STEM (WiSTEM)|wistem; women in stem; women in science|H
1|Stocks Club|stocks; stock market; investing; investment club; trading; finance club; finance; investment; stock trading|H
1|DECA|deca; deca uw; business; business club; business competitions; case competitions|H
1|UW Management Consulting Club|management consulting club; consulting; consulting club; management consulting|H
1|Product Management Club|product management; pm club; product managers; product club|H
2|UW ACE Chapter|ace chapter|H
2|Universal Finance Organization|universal finance; personal finance; budgeting|H
2|Tech+ UW|tech plus; tech plus uw; tech; tech club; technology|H
2|The Women's Network (TWN)|womens network; twn; the womens network; women in business|H
1|Waterloo Quantum Club|quantum club; quantum; quantum computing; quantum computing club; quantum physics|H
1|University of Waterloo Mock Trial Club|mock trial; mock trial club; law; law club; trial|H
2|University of Waterloo Moot Court Club|moot court; moot; moot court club|H
2|Women in Pre-Law|pre law; prelaw; women in law; women in pre law; pre law club|H
1|Model United Nations, UW|model un; mun; model united nations; united nations; uwmun|H V
1|Pre-Optometry Club, UW (UWPREOPT)|pre optometry; preoptometry; uwpreopt; pre optometry club; preopt; eye doctors|H
1|Pre-Pharmacy, UW|pre pharmacy; prepharmacy; pre pharmacy club; pharmacy|H
1|UW Pre-Dental Club|pre dental; predental; pre dental club; dentistry; dental; dentists; predent|H
2|UW Futures in Rehabilitation Sciences|rehabilitation; rehab; rehab sciences; futures in rehabilitation sciences; pre rehab club; pre rehabilitation; physiotherapy; physio|H
2|University of Waterloo Zoology Club|zoology; zoology club; animals; animal club; wildlife|H
2|UW Geospatial Club|geospatial; geospatial club; gis; maps; mapping|H
2|UW Bioethics Society|bioethics; bioethics society; medical ethics; ethics|H
2|HOSA UW|hosa; health occupations; future health professionals|H
2|Women in Healthcare|women in health; women in healthcare|H
3|Black Medical Leaders of Tomorrow|bmlt; black medical leaders|H
2|UWaterloo Healthcare Symposium|healthcare symposium; health symposium; health conference|H
3|Low Vision Interest Group|low vision; lvig; vision|H
3|University of Waterloo Canadian Association on Gerontology Student Connection (UWCAG)|uwcag; gerontology; aging; canadian association on gerontology|H
3|Geriatric Interest Group|uw geriatric interest group; geriatrics; geriatric; seniors|H
2|UW Canadian Association for Global Health (UW CAGH)|uwcagh; cagh; global health; canadian association for global health|H V
2|oSTEM @ UWaterloo|ostem; ostem uwaterloo; queer in stem; lgbtq in stem; out in stem|H V
3|University of Waterloo Environmental Assessment Review Society|environmental assessment; environmental assessment review society|H
2|Entomology Club|entomology; insects; bugs club; insect club|H
0|Campus Response Team|crt; first aid; first responders; campus response; emergency response|H V
2|Her Campus Waterloo|her campus; hercampus; magazine; womens magazine|H G
1|SMILE|students for mental health and inner life enrichment; mental health; mental health club; wellness|V H
0|Engineers Without Borders|ewb; engineers without borders canada|V
1|Animal Rights Society|animal rights; animal rights club; animal welfare; animal rights society|V
2|Vegeration|vegan; vegetarian; vegan club; vegetarian club; veganism|V G
2|University of Waterloo New Democratic Party|ndp; ndp club; campus ndp; new democratic party; new democratic party club; new democrats|V
2|University of Waterloo Conservatives|conservatives; conservative; conservative party; campus conservatives; conservative club; uw conservatives|V
2|Young Liberals, UW|young liberals; liberals; liberal; liberal party; liberal club; uw liberals; politics; political club|V
2|Amnesty International|amnesty; human rights; human rights club|V
2|Circle K International Club|circle k; circle k international; cki; volunteering; volunteer; volunteer club; community service|V
2|Socialist Fightback Club|socialist fightback; socialist; socialism; marxist; socialist club|V
3|Revolutionary Communist Party Club|communist; communism; communist party; rcp|V
2|Voices for Palestine|palestine; palestinian|V
2|UW Relay for Life|relay for life; cancer; cancer fundraising; canadian cancer society|V
2|UW Stem Cell Club|stem cell; stem cells; stem cell club; stem cell donation|V H
2|UNICEF, UW|unicef; uw unicef; childrens rights|V
2|UW Supporting SickKids|sickkids; sick kids; supporting sickkids; sick kids hospital|V
2|United for Literacy|literacy; frontier college; tutoring; united for literacy university of waterloo|V
2|UW Campus Compost (UWCC)|campus compost; compost; composting; uwcc; sustainability; sustainability club; environment; environmental club; recycling|V
2|Impact Alliance|sdg; sustainable development goals; sdg hub; sustainable development|V
2|MEDLIFE UW|medlife; medical volunteering|V H
2|UW Operation Smile|operation smile; cleft|V H
3|Global Medical and Dental Brigades|global brigades; medical brigades; dental brigades; global dental brigades; global medical brigades|V H
3|Project Sunshine|sunshine; pediatric patients|V
3|One Step At A Time|one step; underprivileged children|V
2|UW Breast Cancer Awareness Initiative|breast cancer; breast cancer awareness|V H
2|UW Neurodivergence Alliance (NeuroDivers)|neurodivergence; neurodivers; neurodivergent; adhd; autism; neurodiversity|V
2|EDGE Waterloo|edge; diversity and inclusion; diversity|V
1|UW Blueprint|blueprint; uw blueprint club; blueprint club; software for nonprofits; nonprofit software; tech for social good|H V
2|Concrete Canoe Team|concrete canoe; uw concrete canoe; canoe; canoe team|H
2|Industry 4.0|industry 4; industry four; smart manufacturing|H
2|Waterloo Snow Coalition|snow coalition; skiing; snowboarding; ski club; snowboard club; ski; snowboard; ski and snowboard club|G
2|Taylor Swift Society|taylor swift; swifties; swiftie|G
2|UW Astronomy Club|astronomy; astronomy club; space; stars; stargazing; telescopes|H G
2|Improv Club|improv; improv comedy; improvisation|M
2|UW Chinese Orchestra|chinese orchestra; chinese music|M
2|UW Drag|drag; drag club; drag show|M
2|UW Ceramic Club|ceramics; ceramic club; ceramics club; pottery; pottery club; clay|M G
2|EngPlay|eng play; engineering play|M
2|FASS Theatre Company|fass; theatre; theatre club; acting; plays; musicals; drama; musical theatre|M
2|UW Street Dance|street dance club|M
2|AfroXDance|afro dance; afrobeats; african dance; afro x dance|M
2|Jam Network|jam; jamming; jam club; bands; rock music; guitar|M
2|UW Cybersecurity Club|cybersecurity; cyber security; hacking; security; cybersecurity club|H
2|Waterloo Marketing Association|marketing; marketing club|H
2|UW Energy Network|energy; energy network|H
2|AIESEC|aiesec waterloo|H
2|National Society of Black Engineers|nsbe; black engineers|H C
2|FemPhys|fem phys; women in physics|H
2|Psychology Society|psychsoc; psychology; psych|H
2|Iron Warrior Newspaper Club|iron warrior; the iron warrior; engineering newspaper; newspaper; student newspaper|H G
2|WATSFIC|sci fi; science fiction; fantasy; sci fi club; roleplaying; warhammer; magic the gathering|G
2|Humans vs. Zombies|humans versus zombies; hvz; human vs zombies; zombies; nerf|G
3|Yes Theory UW|yes theory|G
3|Big Spoon Lil' Spoon|big spoon little spoon; big spoon lil spoon|G
3|Waterloo Hockey Club|hockey; hockey club|G
2|HanVoice|han voice; north korean refugees; north korea|V
2|Make-A-Wish|make a wish; make a wish foundation|V
2|UW Lions Club|lions club; lions|V
2|Fossil Free UW|fossil free; divestment; climate change; fossil fuels|V
2|UW Gives Blood|blood donation; blood; blood donors; give blood; donate blood; canadian blood services|V H
3|UW Cancer Foundation|cancer foundation|V H
3|UW Students for Life|students for life; pro life|V
3|Brain Exercise Initiative|brain exercise|V H
2|Buddha's Light Community Club|buddhas light; buddhist; buddhism; buddhist club|C
3|UW Soka Gakkai International|soka gakkai; sgi|C
4|Universities Allied for Essential Medicines|uaem; essential medicines|V H
"""
CLOSED = "That club is listed as inactive. Try another."
INACTIVE = ["blockchain", "uw blockchain club", "blockchain club", "fintech", "fintech club", "polish society", "nepalese students association", "bhakti yoga club", "beatmakers club", "uw beatmakers club", "shuffle dancing club", "zine club", "watiszine", "entech computer club", "kidney awareness association", "beyond ideas club", "journal of undergraduate health research", "juhr"]
def key(s):
    import unicodedata; return " ".join(re.sub(r"[^a-z0-9]+", " ", re.sub(r"['’.]", "", "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower())).replace("theater", "theatre").replace("center", "centre").split())
def merge(*groups):   # joins lists; the first answer listed keeps a shared short form
    out, used = [], set()
    for g in groups:
        for a in g:
            if any(key(a["n"]) == key(b["n"]) for b in out): continue
            al = [x for x in a["a"] if key(x) not in used]; used |= {key(x) for x in al} | {key(a["n"])}
            out.append(dict(a, a=al))
    return out
clubs_, tags_ = [], {}
for line in CLUBS.strip().splitlines():
    t, n, al, tg = line.split("|"); clubs_ += parse(f"{t}|{n}|{al}"); tags_[n] = tg.split()
def clubs_of(tag, gem):
    got = [dict(a, t=4 if a["n"] == gem else min(a["t"], 3)) for a in clubs_ if tag is None or tag in tags_[a["n"]]]
    assert gem is None or any(a["n"] == gem for a in got), gem
    return merge(got)
by_id = {q["id"]: q for q in Q}
for a in by_id["s-wclub"]["answers"] + wc:
    if a["n"] == "Climbing Club": a["n"] = "University of Waterloo Climbing Club"; a["a"] = sorted(set(a["a"]) | {"climbing club", "bouldering", "wloocc", "rock climbing club", "indoor climbing", "top rope"})
cap3 = lambda L, up=0: [dict(a, t=min(a["t"] + up, 3)) for a in L]
SRC["f23"] = ["WUSA Clubs and Societies Day booth list, Fall 2023","https://wusa.ca/wp-content/uploads/2023/09/Clubs-and-Societies-Day-Booth-Allocation-F23.pdf"]; CSRC = "wusa f23 clubs clubw"; NO = {k: CLOSED for k in INACTIVE}
new("cl-music",4,"Clubs","Name a student dance, music or arts club at Waterloo.",CSRC,clubs_of("M","UWaterloo Chai and Verse"),["Breakers, UW","UW Kpop Club"],"Naming the activity is enough.",["dance","dance club"],NO)
new("cl-culture",4,"Clubs","Name a student culture, faith or identity club at Waterloo.",CSRC,clubs_of("C","Kingdom Come"),["Hillel Waterloo","Iranian Students' Association of Waterloo (ISAW)"],"Naming the culture or faith is enough.",["asian","culture"],NO)
new("cl-games",4,"Clubs","Name a student games, hobby or social club at Waterloo.",CSRC,clubs_of("G","Legend of the Three Kingdoms Club"),["Campus Crusade for Cheese","UW Cubing Club"],"Naming the activity is enough.",["hobby","social"],NO)
new("cl-work",3,"Clubs","Name an academic, career or health club at Waterloo.",CSRC+" mathl health",clubs_of("H","Low Vision Interest Group"),["Waterloo Quantum Club","UW Pre-Dental Club"],"Naming the subject or career is enough.",["health","science","academic"],NO)
new("cl-cause",3,"Clubs","Name a student club for volunteering, politics or a cause.",CSRC,clubs_of("V","Universities Allied for Essential Medicines"),["SMILE","Amnesty International"],"Naming the cause is enough.",["charity","health"],NO)
new("cl-all",4,"Clubs","Name a student club at Waterloo.",CSRC+" health mathl",merge(clubs_of(None,"Low Vision Interest Group"),cap3(wc,1),cap3([cp(a) for a in by_id["s-mathsci"]["answers"] if a["n"] not in ("Women in Science, Technology, Engineering, and Mathematics (WiSTEM)",)],1),cap3([cp(a) for a in by_id["s-arts"]["answers"]],1)),["Campus Crusade for Cheese","UW Toastmasters"],"Naming the activity is enough. Most design teams have their own prompts.",["culture","social"],NO)

# ---- food and services listed on wusa.ca (December 2026)
WS = ["WUSA food, retail and services", "https://wusa.ca/clubs/"]
def more(ids, block):
    for i in ids:
        q = by_id[i]; have = {key(x) for a in q["answers"] for x in [a["n"]] + a["a"]}
        q["answers"] += [dict(a, a=[x for x in a["a"] if key(x) not in have]) for a in parse(block)]; q["sources"] = q["sources"] + [WS]
BOM = "|bomber; the bomber; bombshelter; the bombshelter; bombshelter pub; the bombshelter pub; burgers; burger; fries; waffle fries; campus pub"
more(["f-all"], "0|The Bomber (SLC)" + BOM); more(["f-slc", "k-slc"], "0|The Bomber" + BOM)
DIS = "3|The Dispensary Café & Lounge (Pharmacy building)|dispensary; the dispensary; dispensary cafe; the dispensary cafe; pharmacy cafe; pharmacy building cafe"
more(["f-all", "f-notslc", "f-coffee"], DIS)
more(["k-service"], """
2|Glow Centre|glow; glow centre for sexual and gender diversity; lgbtq; queer centre; pride centre
2|Women's Centre|womens centre; the womens centre; womxns centre
2|Food Support Service|food bank; free food; campus food bank; food hampers; food support
2|Bike Centre|bike repair; bike shop; bikes; the bike centre
2|RAISE|racial advocacy for inclusion solidarity and equity; racial equity; anti racism
2|MATES|peer support; mates peer support; peer counselling
2|International and Canadian Student Network (ICSN)|icsn; international student network; international canadian student network
2|Co-op Connection|coop connection; co op connection
2|Centre for Academic Policy Support (CAPS)|caps; academic policy support
2|Ombuds Office|ombuds; ombudsperson; ombudsman
1|GRT U-Pass|u pass; upass; bus pass; grt pass; transit pass
1|WUSA Thrift|thrift; thrift store; thrift shop; second hand clothes
""")
more(["k-slc"], """
2|WUSA Thrift|thrift; thrift store; thrift shop
2|Flock Stop|convenience store; snacks
""" if not any(a["n"] == "Flock Stop" for a in by_id["k-slc"]["answers"]) else "2|WUSA Thrift|thrift; thrift store; thrift shop")
