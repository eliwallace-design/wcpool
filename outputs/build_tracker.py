from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

wb = Workbook()

participants = ["Eli","Max","Lars","Sam","Luke","Liam","Andrew","Owen","Matt","Hunt","Eric","Brad"]

teams_data = sorted([
    ("Algeria","J"),("Argentina","J"),("Australia","D"),("Austria","J"),
    ("Belgium","G"),("Bosnia & Herzegovina","B"),("Brazil","C"),
    ("Canada","B"),("Cape Verde","H"),("Colombia","K"),
    ("Croatia","L"),("Curaçao","E"),("Czechia","A"),("DR Congo","K"),
    ("Ecuador","E"),("Egypt","G"),("England","L"),("France","I"),
    ("Germany","E"),("Ghana","L"),("Haiti","C"),("Iran","G"),
    ("Iraq","I"),("Ivory Coast","E"),("Japan","F"),("Jordan","J"),
    ("Mexico","A"),("Morocco","C"),("Netherlands","F"),("New Zealand","G"),
    ("Norway","I"),("Panama","L"),("Paraguay","D"),("Portugal","K"),
    ("Qatar","B"),("Saudi Arabia","H"),("Scotland","C"),("Senegal","I"),
    ("South Africa","A"),("South Korea","A"),("Spain","H"),("Sweden","F"),
    ("Switzerland","B"),("Tunisia","F"),("Türkiye","D"),("United States","D"),
    ("Uruguay","H"),("Uzbekistan","K"),
], key=lambda x: x[0])

matches_data = [
    (1,"A","Thu Jun 11","Mexico","South Africa"),
    (2,"A","Thu Jun 11","South Korea","Czechia"),
    (3,"B","Fri Jun 12","Canada","Bosnia & Herzegovina"),
    (4,"D","Fri Jun 12","United States","Paraguay"),
    (5,"B","Sat Jun 13","Qatar","Switzerland"),
    (6,"C","Sat Jun 13","Brazil","Morocco"),
    (7,"C","Sat Jun 13","Haiti","Scotland"),
    (8,"D","Sat Jun 13","Australia","Türkiye"),
    (9,"E","Sun Jun 14","Germany","Curaçao"),
    (10,"E","Sun Jun 14","Ivory Coast","Ecuador"),
    (11,"F","Sun Jun 14","Netherlands","Japan"),
    (12,"F","Sun Jun 14","Sweden","Tunisia"),
    (13,"G","Mon Jun 15","Belgium","Egypt"),
    (14,"G","Mon Jun 15","Iran","New Zealand"),
    (15,"H","Mon Jun 15","Spain","Cape Verde"),
    (16,"H","Mon Jun 15","Saudi Arabia","Uruguay"),
    (17,"I","Tue Jun 16","France","Senegal"),
    (18,"I","Tue Jun 16","Iraq","Norway"),
    (19,"J","Tue Jun 16","Argentina","Algeria"),
    (20,"J","Tue Jun 16","Austria","Jordan"),
    (21,"K","Wed Jun 17","Portugal","DR Congo"),
    (22,"K","Wed Jun 17","Uzbekistan","Colombia"),
    (23,"L","Wed Jun 17","England","Croatia"),
    (24,"L","Wed Jun 17","Ghana","Panama"),
    (25,"A","Thu Jun 18","Czechia","South Africa"),
    (26,"A","Thu Jun 18","Mexico","South Korea"),
    (27,"B","Thu Jun 18","Switzerland","Bosnia & Herzegovina"),
    (28,"B","Thu Jun 18","Canada","Qatar"),
    (29,"C","Fri Jun 19","Scotland","Morocco"),
    (30,"C","Fri Jun 19","Brazil","Haiti"),
    (31,"D","Fri Jun 19","United States","Australia"),
    (32,"D","Fri Jun 19","Türkiye","Paraguay"),
    (33,"E","Sat Jun 20","Germany","Ivory Coast"),
    (34,"E","Sat Jun 20","Ecuador","Curaçao"),
    (35,"F","Sat Jun 20","Netherlands","Sweden"),
    (36,"F","Sat Jun 20","Tunisia","Japan"),
    (37,"G","Sun Jun 21","Belgium","Iran"),
    (38,"G","Sun Jun 21","New Zealand","Egypt"),
    (39,"H","Sun Jun 21","Spain","Saudi Arabia"),
    (40,"H","Sun Jun 21","Uruguay","Cape Verde"),
    (41,"I","Mon Jun 22","France","Iraq"),
    (42,"I","Mon Jun 22","Norway","Senegal"),
    (43,"J","Mon Jun 22","Argentina","Austria"),
    (44,"J","Mon Jun 22","Jordan","Algeria"),
    (45,"K","Tue Jun 23","Portugal","Uzbekistan"),
    (46,"K","Tue Jun 23","Colombia","DR Congo"),
    (47,"L","Tue Jun 23","England","Ghana"),
    (48,"L","Tue Jun 23","Panama","Croatia"),
    (49,"A","Wed Jun 24","Czechia","Mexico"),
    (50,"A","Wed Jun 24","South Africa","South Korea"),
    (51,"B","Wed Jun 24","Switzerland","Canada"),
    (52,"B","Wed Jun 24","Bosnia & Herzegovina","Qatar"),
    (53,"C","Wed Jun 24","Scotland","Brazil"),
    (54,"C","Wed Jun 24","Morocco","Haiti"),
    (55,"D","Thu Jun 25","Türkiye","United States"),
    (56,"D","Thu Jun 25","Paraguay","Australia"),
    (57,"E","Thu Jun 25","Curaçao","Ivory Coast"),
    (58,"E","Thu Jun 25","Ecuador","Germany"),
    (59,"F","Thu Jun 25","Japan","Sweden"),
    (60,"F","Thu Jun 25","Tunisia","Netherlands"),
    (61,"G","Fri Jun 26","Egypt","Iran"),
    (62,"G","Fri Jun 26","New Zealand","Belgium"),
    (63,"H","Fri Jun 26","Cape Verde","Saudi Arabia"),
    (64,"H","Fri Jun 26","Uruguay","Spain"),
    (65,"I","Fri Jun 26","Norway","France"),
    (66,"I","Fri Jun 26","Senegal","Iraq"),
    (67,"J","Sat Jun 27","Jordan","Argentina"),
    (68,"J","Sat Jun 27","Algeria","Austria"),
    (69,"K","Sat Jun 27","Colombia","Portugal"),
    (70,"K","Sat Jun 27","DR Congo","Uzbekistan"),
    (71,"L","Sat Jun 27","Panama","England"),
    (72,"L","Sat Jun 27","Croatia","Ghana"),
]

# --- Style helpers ---
GRN_H  = "1B6B2F"  # dark green header
GRN_L  = "E8F5E9"  # light green row
GOLD   = "F9A825"
WHITE  = "FFFFFF"
BLUE_I = "DBEAFE"  # input blue
GRAY_H = "F3F4F6"

def hfont(sz=11): return Font(name="Arial", bold=True, color="FFFFFF", size=sz)
def bfont(sz=10): return Font(name="Arial", bold=True, size=sz)
def nfont(sz=10): return Font(name="Arial", size=sz)
def fill(hex_col): return PatternFill("solid", start_color=hex_col, fgColor=hex_col)
def center(): return Alignment(horizontal="center", vertical="center", wrap_text=True)
def left(): return Alignment(horizontal="left", vertical="center", wrap_text=True)
def thin_border():
    s = Side(style="thin", color="CCCCCC")
    return Border(left=s, right=s, top=s, bottom=s)

def set_hdr(ws, row, col, val, bg=GRN_H, sz=11, col_span=None):
    c = ws.cell(row=row, column=col, value=val)
    c.font = hfont(sz)
    c.fill = fill(bg)
    c.alignment = center()
    c.border = thin_border()
    return c

def set_cell(ws, row, col, val, bold=False, bg=None, align="left", fmt=None):
    c = ws.cell(row=row, column=col, value=val)
    c.font = bfont() if bold else nfont()
    if bg: c.fill = fill(bg)
    c.alignment = center() if align=="center" else left()
    c.border = thin_border()
    if fmt: c.number_format = fmt
    return c

def add_dv(ws, formula1, sqref, allow_blank=True):
    dv = DataValidation(type="list", formula1=formula1, allow_blank=allow_blank)
    dv.sqref = sqref
    ws.add_data_validation(dv)

# ============================================================
# 1. AUCTION TAB
# ============================================================
ws_auc = wb.active
ws_auc.title = "Auction"
ws_auc.sheet_view.showGridLines = False
ws_auc.freeze_panes = "A2"

# Title
ws_auc.merge_cells("A1:F1")
t = ws_auc["A1"]
t.value = "🏆 2026 FIFA WORLD CUP POOL — AUCTION TRACKER"
t.font = Font(name="Arial", bold=True, size=14, color="FFFFFF")
t.fill = fill(GRN_H)
t.alignment = center()
ws_auc.row_dimensions[1].height = 30

# Headers row 2
for col, hdr in enumerate(["Team","Group","Owner","Price Paid ($)","Notes"], 1):
    set_hdr(ws_auc, 2, col, hdr)
ws_auc.row_dimensions[2].height = 22

# Team data rows 3-50
for i, (team, grp) in enumerate(teams_data):
    r = i + 3
    bg = GRN_L if i % 2 == 0 else WHITE
    set_cell(ws_auc, r, 1, team, bg=bg)
    set_cell(ws_auc, r, 2, grp, bg=bg, align="center")
    set_cell(ws_auc, r, 3, "", bg=BLUE_I)   # Owner - input
    set_cell(ws_auc, r, 4, "", bg=BLUE_I, fmt='"$"#,##0')   # Price - input
    set_cell(ws_auc, r, 5, "", bg=bg)        # Notes

# Owner dropdown
owner_list = '"' + ",".join(participants) + '"'
add_dv(ws_auc, owner_list, "C3:C50")

# Column widths
ws_auc.column_dimensions["A"].width = 24
ws_auc.column_dimensions["B"].width = 8
ws_auc.column_dimensions["C"].width = 12
ws_auc.column_dimensions["D"].width = 16
ws_auc.column_dimensions["E"].width = 20

# --- BUDGET TRACKER (col G-L) ---
ws_auc.merge_cells("G1:L1")
bt = ws_auc["G1"]
bt.value = "BUDGET TRACKER"
bt.font = Font(name="Arial", bold=True, size=13, color="FFFFFF")
bt.fill = fill(GRN_H)
bt.alignment = center()

for col, hdr in enumerate(["Participant","Budget","Spent","Remaining","Extra Games","Game Cost","Final Remaining"], 1):
    set_hdr(ws_auc, 2, col+6, hdr, sz=10)

ws_auc.column_dimensions["G"].width = 12
ws_auc.column_dimensions["H"].width = 10
ws_auc.column_dimensions["I"].width = 10
ws_auc.column_dimensions["J"].width = 12
ws_auc.column_dimensions["K"].width = 13
ws_auc.column_dimensions["L"].width = 12
ws_auc.column_dimensions["M"].width = 15

for i, p in enumerate(participants):
    r = i + 3
    set_cell(ws_auc, r, 7, p, bold=True, bg=GRN_L if i%2==0 else WHITE)
    set_cell(ws_auc, r, 8, 200, bg=GRN_L if i%2==0 else WHITE, fmt='"$"#,##0')
    # Spent = SUMIF owner col = participant, price col
    set_cell(ws_auc, r, 9, f'=SUMIF($C$3:$C$50,G{r},$D$3:$D$50)', bg=GRN_L if i%2==0 else WHITE, fmt='"$"#,##0')
    # Remaining before extra games
    set_cell(ws_auc, r, 10, f'=H{r}-I{r}', bg=GRN_L if i%2==0 else WHITE, fmt='"$"#,##0')
    # Extra games bought - input
    set_cell(ws_auc, r, 11, 0, bg=BLUE_I, fmt='#,##0')
    # Game cost
    set_cell(ws_auc, r, 12, f'=K{r}*5', bg=GRN_L if i%2==0 else WHITE, fmt='"$"#,##0')
    # Final remaining
    set_cell(ws_auc, r, 13, f'=J{r}-L{r}', bg=GRN_L if i%2==0 else WHITE, fmt='"$"#,##0')

# Note
ws_auc.cell(row=16, column=7).value = "Note: Blue cells = enter data"
ws_auc.cell(row=16, column=7).font = Font(name="Arial", italic=True, size=9, color="555555")
ws_auc.cell(row=17, column=7).value = "Teams bid alphabetically | $5 increments | $200 budget"
ws_auc.cell(row=17, column=7).font = Font(name="Arial", italic=True, size=9, color="555555")

print("✓ Auction tab done")

# ============================================================
# 2. MATCH RESULTS TAB
# ============================================================
ws_mr = wb.create_sheet("Match Results")
ws_mr.sheet_view.showGridLines = False
ws_mr.freeze_panes = "A2"

ws_mr.merge_cells("A1:I1")
mr_t = ws_mr["A1"]
mr_t.value = "GROUP STAGE MATCH RESULTS — Enter actual scores here as games are played"
mr_t.font = Font(name="Arial", bold=True, size=12, color="FFFFFF")
mr_t.fill = fill(GRN_H)
mr_t.alignment = center()
ws_mr.row_dimensions[1].height = 28

for col, hdr in enumerate(["#","Group","Date","Home Team","Away Team","Actual Home","Score","Actual Away","Result"], 1):
    set_hdr(ws_mr, 2, col, hdr)
ws_mr.row_dimensions[2].height = 22

for m in matches_data:
    num, grp, date, home, away = m
    r = num + 2
    bg = GRN_L if num % 2 == 0 else WHITE
    set_cell(ws_mr, r, 1, num, bg=bg, align="center")
    set_cell(ws_mr, r, 2, grp, bg=bg, align="center")
    set_cell(ws_mr, r, 3, date, bg=bg)
    set_cell(ws_mr, r, 4, home, bg=bg)
    set_cell(ws_mr, r, 5, away, bg=bg)
    set_cell(ws_mr, r, 6, "", bg=BLUE_I, align="center", fmt="0")   # Actual Home - input
    # Score display
    c = ws_mr.cell(row=r, column=7)
    c.value = f'=IF(OR(F{r}="",H{r}=""),"vs",F{r}&" - "&H{r})'
    c.font = bfont()
    c.fill = fill(bg)
    c.alignment = center()
    c.border = thin_border()
    set_cell(ws_mr, r, 8, "", bg=BLUE_I, align="center", fmt="0")   # Actual Away - input
    # Result
    c = ws_mr.cell(row=r, column=9)
    c.value = f'=IF(OR(F{r}="",H{r}=""),"",IF(F{r}>H{r},D{r}&" Win",IF(H{r}>F{r},E{r}&" Win","Draw")))'
    c.font = nfont()
    c.fill = fill(bg)
    c.alignment = center()
    c.border = thin_border()

ws_mr.column_dimensions["A"].width = 5
ws_mr.column_dimensions["B"].width = 7
ws_mr.column_dimensions["C"].width = 12
ws_mr.column_dimensions["D"].width = 22
ws_mr.column_dimensions["E"].width = 22
ws_mr.column_dimensions["F"].width = 12
ws_mr.column_dimensions["G"].width = 10
ws_mr.column_dimensions["H"].width = 12
ws_mr.column_dimensions["I"].width = 20

print("✓ Match Results tab done")

# ============================================================
# 3. TOURNAMENT RESULTS TAB
# ============================================================
ws_tr = wb.create_sheet("Tournament Results")
ws_tr.sheet_view.showGridLines = False
ws_tr.freeze_panes = "A2"

ws_tr.merge_cells("A1:E1")
tr_t = ws_tr["A1"]
tr_t.value = "TOURNAMENT RESULTS — Set elimination round for each team as tournament progresses"
tr_t.font = Font(name="Arial", bold=True, size=12, color="FFFFFF")
tr_t.fill = fill(GRN_H)
tr_t.alignment = center()
ws_tr.row_dimensions[1].height = 28

for col, hdr in enumerate(["Team","Group","Owner","Elimination Round","Points Earned"], 1):
    set_hdr(ws_tr, 2, col, hdr)

round_opts = "Group Stage (R32),Round of 16,Quarterfinals,Semifinals,Final (Runner-up),Champion"
pts_formula = (
    '=IF(C{r}="","",IF(D{r}="Group Stage (R32)",5,'
    'IF(D{r}="Round of 16",10,'
    'IF(D{r}="Quarterfinals",15,'
    'IF(D{r}="Semifinals",20,'
    'IF(D{r}="Final (Runner-up)",25,'
    'IF(D{r}="Champion",30,0)))))))'
)

for i, (team, grp) in enumerate(teams_data):
    r = i + 3
    bg = GRN_L if i % 2 == 0 else WHITE
    set_cell(ws_tr, r, 1, team, bg=bg)
    set_cell(ws_tr, r, 2, grp, bg=bg, align="center")
    # Owner from auction
    c = ws_tr.cell(row=r, column=3)
    c.value = f'=IFERROR(VLOOKUP(A{r},Auction!$A:$D,3,FALSE),"Unowned")'
    c.font = nfont()
    c.fill = fill(bg)
    c.alignment = left()
    c.border = thin_border()
    # Round - input dropdown
    set_cell(ws_tr, r, 4, "", bg=BLUE_I)
    # Points
    c = ws_tr.cell(row=r, column=5)
    c.value = pts_formula.replace("{r}", str(r))
    c.font = nfont()
    c.fill = fill(bg)
    c.alignment = center()
    c.border = thin_border()
    c.number_format = '0" pts"'

add_dv(ws_tr, '"' + round_opts + '"', "D3:D50")

ws_tr.column_dimensions["A"].width = 24
ws_tr.column_dimensions["B"].width = 8
ws_tr.column_dimensions["C"].width = 14
ws_tr.column_dimensions["D"].width = 22
ws_tr.column_dimensions["E"].width = 14

print("✓ Tournament Results tab done")

# ============================================================
# 4. LEADERBOARD TAB
# ============================================================
ws_lb = wb.create_sheet("Leaderboard")
ws_lb.sheet_view.showGridLines = False

ws_lb.merge_cells("A1:F1")
lb_t = ws_lb["A1"]
lb_t.value = "🏆 2026 WORLD CUP POOL — LEADERBOARD"
lb_t.font = Font(name="Arial", bold=True, size=14, color="FFFFFF")
lb_t.fill = fill(GRN_H)
lb_t.alignment = center()
ws_lb.row_dimensions[1].height = 32

for col, hdr in enumerate(["Rank","Participant","Team Points","Prediction Points","Total Points","Teams Owned"], 1):
    set_hdr(ws_lb, 2, col, hdr)
ws_lb.row_dimensions[2].height = 22

# Participant data rows 3-14
for i, p in enumerate(participants):
    r = i + 3
    bg = GRN_L if i % 2 == 0 else WHITE
    # Rank (RANK formula based on total)
    c = ws_lb.cell(row=r, column=1)
    c.value = f'=IFERROR(RANK(E{r},$E$3:$E$14,0),"")'
    c.font = bfont()
    c.fill = fill(bg)
    c.alignment = center()
    c.border = thin_border()
    
    set_cell(ws_lb, r, 2, p, bold=True, bg=bg)
    
    # Team points - SUMIF from Tournament Results
    c = ws_lb.cell(row=r, column=3)
    c.value = f"=SUMIF('Tournament Results'!$C:$C,B{r},'Tournament Results'!$E:$E)"
    c.font = nfont()
    c.fill = fill(bg)
    c.alignment = center()
    c.border = thin_border()
    c.number_format = "0"
    
    # Prediction points - from participant tab (cell C8)
    c = ws_lb.cell(row=r, column=4)
    c.value = f"='{p}'!C8"
    c.font = nfont()
    c.fill = fill(bg)
    c.alignment = center()
    c.border = thin_border()
    c.number_format = "0"
    
    # Total
    c = ws_lb.cell(row=r, column=5)
    c.value = f"=C{r}+D{r}"
    c.font = bfont()
    c.fill = fill(bg)
    c.alignment = center()
    c.border = thin_border()
    c.number_format = "0"
    
    # Teams owned count
    c = ws_lb.cell(row=r, column=6)
    c.value = f"=COUNTIF(Auction!$C$3:$C$50,B{r})"
    c.font = nfont()
    c.fill = fill(bg)
    c.alignment = center()
    c.border = thin_border()

# Sorting note
ws_lb.cell(row=16, column=1).value = "Note: Rank auto-calculates. Ties shown with same rank."
ws_lb.cell(row=16, column=1).font = Font(name="Arial", italic=True, size=9, color="555555")

ws_lb.column_dimensions["A"].width = 8
ws_lb.column_dimensions["B"].width = 14
ws_lb.column_dimensions["C"].width = 15
ws_lb.column_dimensions["D"].width = 18
ws_lb.column_dimensions["E"].width = 14
ws_lb.column_dimensions["F"].width = 13

print("✓ Leaderboard tab done")

# ============================================================
# 5. PARTICIPANT TABS
# ============================================================
for p in participants:
    ws = wb.create_sheet(p)
    ws.sheet_view.showGridLines = False
    ws.freeze_panes = "A2"

    # --- TITLE ---
    ws.merge_cells("A1:J1")
    t = ws["A1"]
    t.value = f"⚽ {p.upper()} — 2026 World Cup Pool"
    t.font = Font(name="Arial", bold=True, size=13, color="FFFFFF")
    t.fill = fill(GRN_H)
    t.alignment = center()
    ws.row_dimensions[1].height = 28

    # --- SUMMARY SECTION rows 3-8 ---
    # Row 3: budget info
    ws.merge_cells("A3:B3")
    ws["A3"].value = "Budget Used:"
    ws["A3"].font = bfont()
    ws["A3"].alignment = right_a = Alignment(horizontal="right", vertical="center")
    ws["C3"].value = f"=SUMIF(Auction!$C$3:$C$50,\"{p}\",Auction!$D$3:$D$50)"
    ws["C3"].font = nfont()
    ws["C3"].number_format = '"$"#,##0'
    ws["C3"].alignment = center()

    ws.merge_cells("D3:E3")
    ws["D3"].value = "Remaining:"
    ws["D3"].font = bfont()
    ws["D3"].alignment = Alignment(horizontal="right", vertical="center")
    ws["F3"].value = f"=200-C3"
    ws["F3"].font = nfont()
    ws["F3"].number_format = '"$"#,##0'
    ws["F3"].alignment = center()

    # Row 4: prediction count
    ws.merge_cells("A4:B4")
    ws["A4"].value = "Predictions Entered:"
    ws["A4"].font = bfont()
    ws["A4"].alignment = Alignment(horizontal="right", vertical="center")
    ws["C4"].value = '=COUNTIFS(F24:F95,"<>",G24:G95,"<>")'
    ws["C4"].font = nfont()
    ws["C4"].number_format = '0" / 20"'
    ws["C4"].alignment = center()

    # Row 5: spacer label
    ws.merge_cells("A5:J5")
    ws["A5"].value = ""

    # Row 6: points headers
    for col, hdr in enumerate(["Team Points","Prediction Points","Total Points"], 2):
        c = ws.cell(row=6, column=col)
        c.value = hdr
        c.font = bfont(10)
        c.fill = fill(GRN_H)
        c.font = hfont(10)
        c.alignment = center()
        c.border = thin_border()

    # Row 7: blank label
    ws["A7"].value = "YOUR SCORE:"
    ws["A7"].font = bfont(10)
    ws["A7"].alignment = Alignment(horizontal="right", vertical="center")

    # Row 8: values  (B8=team pts, C8=pred pts, D8=total)
    # Team pts from Tournament Results
    c = ws["B8"]
    c.value = f"=SUMIF('Tournament Results'!$C:$C,\"{p}\",'Tournament Results'!$E:$E)"
    c.font = bfont(12)
    c.fill = fill(GOLD)
    c.alignment = center()
    c.border = thin_border()
    c.number_format = "0"

    # Prediction pts = count of 5s in col J (bonus pts col, rows 24-95)
    c = ws["C8"]
    c.value = "=COUNTIF(J24:J95,5)*5"
    c.font = bfont(12)
    c.fill = fill(GOLD)
    c.alignment = center()
    c.border = thin_border()
    c.number_format = "0"

    # Total
    c = ws["D8"]
    c.value = "=B8+C8"
    c.font = bfont(12)
    c.fill = fill(GOLD)
    c.alignment = center()
    c.border = thin_border()
    c.number_format = "0"

    # --- MY TEAMS section rows 10-21 ---
    ws.merge_cells("A10:D10")
    mth = ws["A10"]
    mth.value = "MY TEAMS (fill in team names after auction)"
    mth.font = hfont(11)
    mth.fill = fill(GRN_H)
    mth.alignment = center()
    ws.row_dimensions[10].height = 20

    for col, hdr in enumerate(["Team Name","Round","Points"], 1):
        set_hdr(ws, 11, col, hdr, bg="2E7D32", sz=10)

    for slot in range(10):
        r = 12 + slot
        bg = GRN_L if slot % 2 == 0 else WHITE
        set_cell(ws, r, 1, "", bg=BLUE_I)  # Team name - input
        # Round auto-fill from Tournament Results
        c = ws.cell(row=r, column=2)
        c.value = f'=IF(A{r}="","",IFERROR(VLOOKUP(A{r},\'Tournament Results\'!$A:$D,4,FALSE),"Not set"))'
        c.font = nfont()
        c.fill = fill(bg)
        c.alignment = center()
        c.border = thin_border()
        # Points auto-fill
        c = ws.cell(row=r, column=3)
        c.value = f'=IF(A{r}="","",IFERROR(VLOOKUP(A{r},\'Tournament Results\'!$A:$E,5,FALSE),0))'
        c.font = nfont()
        c.fill = fill(bg)
        c.alignment = center()
        c.border = thin_border()
        c.number_format = "0"

    # --- PREDICTIONS section rows 23-95 ---
    ws.merge_cells("A23:J23")
    ph = ws["A23"]
    ph.value = "SCORE PREDICTIONS — Fill in Predicted Home & Away for your chosen 20 games. Leave blank to skip."
    ph.font = hfont(10)
    ph.fill = fill(GRN_H)
    ph.alignment = center()
    ws.row_dimensions[23].height = 20

    pred_hdrs = ["#","Grp","Date","Home Team","Away Team","Pred\nHome","Pred\nAway","Act\nHome","Act\nAway","Bonus\nPts"]
    for col, hdr in enumerate(pred_hdrs, 1):
        set_hdr(ws, 24, col, hdr, sz=9)
    ws.row_dimensions[24].height = 30

    for m in matches_data:
        num, grp, date, home, away = m
        r = num + 23   # match 1 → row 24
        mr_row = num + 2  # Match Results row (match 1 → row 3)
        bg = GRN_L if num % 2 == 0 else WHITE

        set_cell(ws, r, 1, num, bg=bg, align="center")
        set_cell(ws, r, 2, grp, bg=bg, align="center")
        set_cell(ws, r, 3, date, bg=bg)
        set_cell(ws, r, 4, home, bg=bg)
        set_cell(ws, r, 5, away, bg=bg)
        # Predicted scores - input
        set_cell(ws, r, 6, "", bg=BLUE_I, align="center", fmt="0")
        set_cell(ws, r, 7, "", bg=BLUE_I, align="center", fmt="0")
        # Actual scores from Match Results
        for actcol, mrcol in [(8, "F"), (9, "H")]:
            c = ws.cell(row=r, column=actcol)
            c.value = f"='Match Results'!{mrcol}{mr_row}"
            c.font = nfont()
            c.fill = fill(GRAY_H)
            c.alignment = center()
            c.border = thin_border()
            c.number_format = "0"
        # Bonus pts formula
        # Give 5 if: both F&G filled, actual not blank, not 0-0 or 1-1, and predicted = actual
        bonus = (
            f'=IF(AND(F{r}<>"",G{r}<>""),'
            f'IF(OR(H{r}="",I{r}=""),0,'
            f'IF(OR(AND(H{r}=0,I{r}=0),AND(H{r}=1,I{r}=1)),0,'
            f'IF(AND(F{r}=H{r},G{r}=I{r}),5,0))),'
            f'"")'
        )
        c = ws.cell(row=r, column=10)
        c.value = bonus
        c.font = bfont()
        c.fill = fill(bg)
        c.alignment = center()
        c.border = thin_border()
        c.number_format = '0;-0;""'

    # Column widths for participant tabs
    ws.column_dimensions["A"].width = 5
    ws.column_dimensions["B"].width = 6
    ws.column_dimensions["C"].width = 11
    ws.column_dimensions["D"].width = 20
    ws.column_dimensions["E"].width = 20
    ws.column_dimensions["F"].width = 7
    ws.column_dimensions["G"].width = 7
    ws.column_dimensions["H"].width = 7
    ws.column_dimensions["I"].width = 7
    ws.column_dimensions["J"].width = 8

    print(f"  ✓ {p} tab done")

print("✓ All participant tabs done")

out = "/sessions/blissful-upbeat-maxwell/mnt/outputs/WorldCupPool2026.xlsx"
wb.save(out)
print(f"✓ Saved: {out}")
