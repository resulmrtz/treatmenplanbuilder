"""
Generate Aesthetic Treatments & Pricing Excel file.
Same look-and-feel as Hair and Dental sheets.
"""

import sys
sys.path.insert(0, '/home/claude/proposals')
from aesthetic_catalog import (
    BREAST, RHINOPLASTY, FACE,
    LIPOSUCTION_CLASSIC, LIPOSUCTION_VASER,
    BODY_OTHER, TUMMY_BBL, BODY_LIFT, INTIMATE, SPECIAL,
    J_PLASMA, ACCOMMODATION_RATE, COMBINED_STAY_NIGHTS,
)

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from pathlib import Path

OUTPUT = Path('/mnt/user-data/outputs/Aesthetic_Treatments_Pricing.xlsx')

# styles
HEADER_FILL = PatternFill('solid', start_color='0E6E6E')
HEADER_FONT = Font(name='Arial', bold=True, color='FFFFFF', size=10)
SECTION_FILL = PatternFill('solid', start_color='F0FDFA')
SECTION_FONT = Font(name='Arial', bold=True, color='0E6E6E', size=11)
RULES_FILL = PatternFill('solid', start_color='FEF3C7')
RULES_FONT = Font(name='Arial', bold=True, color='78350F', size=10)
BODY_FONT = Font(name='Arial', size=10)
ID_FONT = Font(name='Arial', size=9, color='666666')
CATEGORY_FONT = Font(name='Arial', size=9, italic=True, color='C9A961')
NAME_FONT = Font(name='Arial', size=10, bold=True)
DESC_FONT = Font(name='Arial', size=9, color='444444')
PRICE_FONT = Font(name='Arial', size=10, bold=True, color='0E6E6E')

THIN = Side(border_style='thin', color='E0E7E7')
BORDER = Border(top=THIN, bottom=THIN, left=THIN, right=THIN)
WRAP_TOP = Alignment(wrap_text=True, vertical='top', horizontal='left')
CENTER = Alignment(horizontal='center', vertical='center')
RIGHT = Alignment(horizontal='right', vertical='center')

HEADERS = ['Product ID', 'Category', 'Product Name', 'Description',
           'Hospital', 'Stay (Nights)', 'Base Price (EUR)', 'Notes']

wb = Workbook()
ws = wb.active
ws.title = 'Aesthetic'

# header
ws.append(HEADERS)
for col_idx in range(1, len(HEADERS) + 1):
    c = ws.cell(row=1, column=col_idx)
    c.fill = HEADER_FILL
    c.font = HEADER_FONT
    c.alignment = CENTER
    c.border = BORDER
ws.row_dimensions[1].height = 26

current_row = 2


def add_section(title, fill=SECTION_FILL, font=SECTION_FONT):
    global current_row
    ws.cell(row=current_row, column=1, value=title).font = font
    for col in range(1, len(HEADERS) + 1):
        c = ws.cell(row=current_row, column=col)
        c.fill = fill
        if col == 1:
            c.font = font
        c.alignment = WRAP_TOP
        c.border = BORDER
    ws.merge_cells(start_row=current_row, start_column=1,
                   end_row=current_row, end_column=len(HEADERS))
    ws.row_dimensions[current_row].height = 28
    current_row += 1


def add_pricing_rules():
    """Add a yellow-highlighted pricing rules section at the top."""
    global current_row
    add_section('PRICING RULES — How combinations are calculated',
                fill=RULES_FILL, font=RULES_FONT)
    rules = [
        ("Single procedure",
         f"Base price already includes the listed Turkey Stay × €{ACCOMMODATION_RATE}/night accommodation."),
        ("Combination (2+ procedures)",
         f"Highest-priced procedure at full price. All other procedures at 50% off. {COMBINED_STAY_NIGHTS} nights × €{ACCOMMODATION_RATE} accommodation included in the bundle."),
        ("J Plasma exception",
         "Always charged at full price. Never participates in the combination discount."),
    ]
    for label, text in rules:
        ws.cell(row=current_row, column=1, value=label).font = Font(name='Arial', bold=True, size=9, color='78350F')
        ws.cell(row=current_row, column=2, value=text).font = Font(name='Arial', size=9, color='444444')
        ws.merge_cells(start_row=current_row, start_column=2,
                       end_row=current_row, end_column=len(HEADERS))
        for col in range(1, len(HEADERS) + 1):
            cell = ws.cell(row=current_row, column=col)
            cell.fill = PatternFill('solid', start_color='FEF9E7')
            cell.alignment = WRAP_TOP
            cell.border = BORDER
        ws.row_dimensions[current_row].height = 28
        current_row += 1
    blank_row()


def add_item(item_id, category, name, description, hospital, stay_nights, price_eur, notes=''):
    global current_row
    row = current_row
    ws.cell(row=row, column=1, value=item_id).font = ID_FONT
    ws.cell(row=row, column=2, value=category).font = CATEGORY_FONT
    ws.cell(row=row, column=3, value=name).font = NAME_FONT
    ws.cell(row=row, column=4, value=description).font = DESC_FONT
    ws.cell(row=row, column=5, value=hospital or '—').font = BODY_FONT

    if stay_nights and stay_nights > 0:
        ws.cell(row=row, column=6, value=f"{stay_nights} nights").font = BODY_FONT
    else:
        ws.cell(row=row, column=6, value='—').font = ID_FONT

    if price_eur is not None:
        c = ws.cell(row=row, column=7, value=price_eur)
        c.font = PRICE_FONT
        c.number_format = '€#,##0'
        c.alignment = RIGHT
    ws.cell(row=row, column=8, value=notes).font = BODY_FONT

    for col in range(1, len(HEADERS) + 1):
        cell = ws.cell(row=row, column=col)
        if col in (3, 4):
            cell.alignment = WRAP_TOP
        cell.border = BORDER

    desc_len = len(description) if description else 0
    ws.row_dimensions[row].height = max(38, min(110, 18 + desc_len // 4))
    current_row += 1


def add_simple(items, category):
    for s in items:
        add_item(s['id'], category, s['name'], s['description'],
                 s.get('hospital', ''), s.get('stay_nights', 0),
                 s['base_price'])


def blank_row():
    global current_row
    ws.row_dimensions[current_row].height = 8
    current_row += 1


# ============== BUILD SHEET ==============

add_pricing_rules()

add_section('BREAST PROCEDURES')
add_simple(BREAST, 'Breast')
blank_row()

add_section('RHINOPLASTY')
add_simple(RHINOPLASTY, 'Face')
blank_row()

add_section('FACE PROCEDURES')
add_simple(FACE, 'Face')
blank_row()

add_section('LIPOSUCTION — Classical')
add_simple(LIPOSUCTION_CLASSIC, 'Body Contouring')
blank_row()

add_section('LIPOSUCTION — Vaser / Laser')
add_simple(LIPOSUCTION_VASER, 'Body Contouring')
blank_row()

add_section('OTHER BODY CONTOURING')
add_simple(BODY_OTHER, 'Body Contouring')
blank_row()

add_section('TUMMY & BBL')
add_simple(TUMMY_BBL, 'Body Contouring')
blank_row()

add_section('BODY LIFT — Limbs & Trunk')
add_simple(BODY_LIFT, 'Body Lift')
blank_row()

add_section('INTIMATE')
add_simple(INTIMATE, 'Intimate')
blank_row()

add_section('SPECIAL')
add_simple(SPECIAL, 'Special')
blank_row()

# J PLASMA — special treatment
add_section('J PLASMA — Special Pricing Rule', fill=RULES_FILL, font=RULES_FONT)
add_item(J_PLASMA['id'], 'Body Contouring',
         J_PLASMA['name'], J_PLASMA['description'],
         J_PLASMA.get('hospital', '—'), J_PLASMA.get('stay_nights', 0),
         J_PLASMA['base_price'],
         notes='Always full price. Excluded from combination discount.')
blank_row()

# columns
widths = {1: 11, 2: 16, 3: 38, 4: 60, 5: 12, 6: 12, 7: 14, 8: 24}
for col_idx, w in widths.items():
    col_letter = ws.cell(row=1, column=col_idx).column_letter
    ws.column_dimensions[col_letter].width = w

ws.freeze_panes = 'A2'
ws.page_setup.orientation = ws.ORIENTATION_LANDSCAPE
ws.page_setup.paperSize = ws.PAPERSIZE_A4
ws.page_setup.fitToWidth = 1
ws.page_setup.fitToHeight = 0
ws.sheet_properties.pageSetUpPr.fitToPage = True
ws.print_options.gridLines = False
ws.page_margins.left = 0.4
ws.page_margins.right = 0.4
ws.page_margins.top = 0.5
ws.page_margins.bottom = 0.5
ws.print_title_rows = '1:1'

wb.save(OUTPUT)
print(f"✓ Saved: {OUTPUT}")
print(f"  Rows: {current_row - 1}")
