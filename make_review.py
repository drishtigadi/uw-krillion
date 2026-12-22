"""Writes QUESTION-REVIEW.xlsx, a sheet for correcting rarity. apply_review.py reads it back."""
import json, pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.properties import PageSetupProperties
R = pathlib.Path(__file__).parent; Q = json.loads((R/"src/questions.json").read_text()); ADDR = json.loads((R/"src/addresses.json").read_text())
TN = ["Common","Too Clever","Uncommon","Rare","Deep Cut","One in a Krillion"]; PT = [10,15,30,60,85,100]
FILL = ["F3D9C2","DDEBD0","CFE8E4","F6D0CC","E3D3F0","FFE9A8"]
F = lambda **k: Font(name="Arial", size=k.pop("size",10), **k); fill = lambda c: PatternFill("solid", fgColor=c)
HEAD, YEL = fill("1F3B3A"), fill("FFFF00"); LINE = Border(top=Side(style="thin", color="999999")); wrap = Alignment(wrap_text=True, vertical="top"); top = Alignment(vertical="top")
Q.sort(key=lambda q: (len(q["answers"]) > 60, ["Food","Housing","Co-op","Campus","Sports","Clubs","Student life","The city","Traditions"].index(q["cat"]) if q["cat"] in ["Food","Housing","Co-op","Campus","Sports","Clubs","Student life","The city","Traditions"] else 9, q["cat"]))
wb = Workbook(); s = wb.active; s.title = "Start here"; p = wb.create_sheet("Prompts"); a = wb.create_sheet("Answers"); m = wb.create_sheet("Missing answers")
def header(ws, cols):
    for i, (n, w) in enumerate(cols, 1):
        c = ws.cell(1, i, n); c.font = F(bold=True, color="FFFFFF"); c.fill = HEAD; c.alignment = Alignment(wrap_text=True, vertical="center"); ws.column_dimensions[c.column_letter].width = w
    ws.row_dimensions[1].height = 30; ws.freeze_panes = "A2"
header(a, [("No.",6),("Category",14),("Prompt",44),("Answer",42),("Current tier",18),("Your tier",18),("Your note",30),("Also accepted",48),("Prompt ID",13),("Address in map data",34)])
r = 2; first = []
for k, q in enumerate(Q, 1):
    start = r
    for x in sorted(q["answers"], key=lambda x: (x["t"], x["n"])):
        for c, v in enumerate([k, q["cat"], q["q"], x["n"], TN[x["t"]], None, None, "; ".join(x["a"]), q["id"], ADDR.get(x["n"]) if q["id"][:2] in ("y-", "f-") else None], 1):
            d = a.cell(r, c, v); d.font = F(color="808080") if c in (8, 9, 10) else F(bold=c == 4); d.alignment = wrap if c in (3, 4, 7) else top
            if r == start: d.border = LINE
        a.cell(r, 5).fill = fill(FILL[x["t"]]); a.cell(r, 6).fill = YEL; a.cell(r, 7).fill = YEL; r += 1
    first.append((start, r - 1))
last = r - 1; a.auto_filter.ref = f"A1:J{last}"; a.freeze_panes = "E2"
dv = DataValidation(type="list", formula1='"' + ",".join(TN + ["Remove"]) + '"', allow_blank=True, showErrorMessage=True, error="Pick a tier from the list."); a.add_data_validation(dv); dv.add(f"F2:F{last}")
header(p, [("No.",6),("Category",14),("Prompt",60),("Hint shown to players",48),("Answers",10),("Changed by you",12),("Sources",70),("Prompt ID",13)])
for k, (q, (x, y)) in enumerate(zip(Q, first), 1):
    for c, v in enumerate([k, q["cat"], q["q"], q["hint"], f"=COUNTIF(Answers!$A$2:$A${last},A{k+1})", f'=COUNTIFS(Answers!$A$2:$A${last},A{k+1},Answers!$F$2:$F${last},"?*")', "\n".join(f"{t}: {u}" for t, u in q["sources"]), q["id"]], 1):
        d = p.cell(k + 1, c, v); d.font = F(); d.alignment = wrap
    d = p.cell(k + 1, 3); d.hyperlink = f"#Answers!A{x}"; d.font = F(color="0563C1", underline="single")
p.auto_filter.ref = f"A1:H{len(Q)+1}"
header(m, [("Prompt (pick from the list)",60),("Missing answer",40),("Tier",20),("Note",40)])
for i, v in enumerate(["Example: " + Q[0]["q"], "Tim Hortons (SLC)", "Common", "This row is an example and is ignored."], 1): m.cell(2, i, v).font = F(italic=True, color="808080")
for y in range(3, 153):
    for c in range(1, 5): m.cell(y, c).fill = YEL; m.cell(y, c).font = F()
d1 = DataValidation(type="list", formula1=f"=Prompts!$C$2:$C${len(Q)+1}", allow_blank=True); d2 = DataValidation(type="list", formula1='"' + ",".join(TN) + '"', allow_blank=True)
for d, g in ((d1, "A3:A152"), (d2, "C3:C152")): m.add_data_validation(d); d.add(g)
s.column_dimensions["A"].width = 26; s.column_dimensions["B"].width = 14; s.column_dimensions["C"].width = 95
rows = [("UW Krillion: question and answer review", None, None), (None,)*3, ("How to review", None, None),
 ("1. Answers tab", None, "Every answer is listed under its prompt. If a tier looks wrong, pick the right one in the yellow Your tier column. Leave it blank if the tier is fine."),
 ("2. Remove", None, "Choose Remove in the same column if an answer is wrong, closed or outdated."), ("3. Missing answers tab", None, "Add anything I left out. The first row is an example."),
 ("4. Prompts tab", None, "Click a prompt to jump to its answers. The sources are listed there too."), ("5. Send it back", None, "Save the file and send it to me. Your changes go straight into the game."), (None,)*3, ("Tier", "Points", "Meaning")]
MEAN = ["The first thing most students would say.","Feels obscure, but many people think of it.","A fairly well-known answer that isn't the first to come to mind.","Fewer students would think of it.","Very few students would think of it.","The hardest answer on the list. Each prompt starts with one."]
rows += [(n, PT[i], MEAN[i]) for i, n in enumerate(TN)] + [(None,)*3, ("Totals", None, None), ("Prompts", f"=COUNTA(Prompts!C2:C{len(Q)+1})", None), ("Answers", f"=COUNTA(Answers!D2:D{last})", None), ("Tiers changed by you", f'=COUNTIF(Answers!F2:F{last},"?*")', None), (None,)*3,
 ("Please check first", None, None), ("Every tier", None, "The tiers are my judgement. No survey of students stands behind them. Common is now the smallest group in most prompts, and a prompt can have several One in a Krillion answers. Very short lists have one or two answers per tier."),
 ("Tim Hortons", None, "Food Services lists Tim Hortons in SLC, DC, SCH, ML and EC5. For STC it lists a Starbucks. I made ML and EC5 the rare ones."),
 ("Off-campus food", None, "Checked against Overture Maps (December 2026). About 30 places had weak or no map data, including Pho Anh Vu, Xing Fu Tang, Hazukido, Sugar & Ice, Panda Kitchen, Sharetea and OneZo. Chains show one address only."),
 ("Off-campus apartments", None, "Names come from map data and older housing guides, so a building may have been renamed."),
 ("Student clubs", None, "WUSA's club directory blocks automated reading. Names come from its pages in search results (2026) and WUSA's Fall 2023 fair list, so some clubs may be missing or inactive."),
 ("Co-op employers", None, "The university says 8,000+ employers hire co-op students. The game only has the ones I found named in a source."),
 ("ION stops", None, "Willis Way is the one stop I added from general knowledge.")]
for y, row in enumerate(rows, 1):
    for c, v in enumerate(row, 1):
        d = s.cell(y, c, v); d.font = F(bold=c == 1); d.alignment = wrap
s["A1"].font = F(bold=True, size=16); s["A1"].alignment = Alignment(wrap_text=False)
for c in "ABC": s[f"{c}10"].font = F(bold=True, color="FFFFFF"); s[f"{c}10"].fill = HEAD
for i in range(6): s.cell(11 + i, 1).fill = fill(FILL[i])
for y in (3, 18, 23): s.cell(y, 1).font = F(bold=True, size=12)
for ws in wb: ws.sheet_view.showGridLines = ws.title != "Start here"
for ws in wb: ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True); ws.print_title_rows = None if ws.title == "Start here" else "1:1"
wb.save(R/"QUESTION-REVIEW.xlsx"); print(len(Q), "prompts,", last - 1, "answers")
