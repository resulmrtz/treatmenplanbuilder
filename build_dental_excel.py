"""
Generate Dental Treatments & Pricing Excel file.
Same look-and-feel as the hair products Excel.
"""

import sys
sys.path.insert(0, '/home/claude/proposals')
from dental_catalog import (
    DENTAL_PACKAGES, SINGLE_IMPLANTS, IMPLANT_PROSTHESIS,
    CROWNS_VENEERS, PROCEDURES, ABUTMENTS, DENTAL_FREE_SERVICES,
)

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from pathlib import Path

OUTPUT = Path('/mnt/user-data/outputs/Dental_Treatments_Pricing.xlsx')

# styles
HEADER_FILL = PatternFill('solid', start_color='0E6E6E')
HEADER_FONT = Font(name='Arial', bold=True, color='FFFFFF', size=10)
SECTION_FILL = PatternFill('solid', start_color='F0FDFA')
SECTION_FONT = Font(name='Arial', bold=True, color='0E6E6E', size=11)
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

HEADERS = ['Product ID', 'Category', 'Product Name', 'Description', 'Price (EUR)', 'Stay', 'Notes']

wb = Workbook()
ws = wb.active
ws.title = 'Dental'

ws.append(HEADERS)
for col_idx in range(1, len(HEADERS) + 1):
    c = ws.cell(row=1, column=col_idx)
    c.fill = HEADER_FILL
    c.font = HEADER_FONT
    c.alignment = CENTER
    c.border = BORDER
ws.row_dimensions[1].height = 26

current_row = 2


def add_section(title):
    global current_row
    ws.cell(row=current_row, column=1, value=title).font = SECTION_FONT
    for col in range(1, len(HEADERS) + 1):
        c = ws.cell(row=current_row, column=col)
        c.fill = SECTION_FILL
        if col == 1:
            c.font = SECTION_FONT
        c.alignment = WRAP_TOP
        c.border = BORDER
    ws.merge_cells(start_row=current_row, start_column=1,
                   end_row=current_row, end_column=len(HEADERS))
    ws.row_dimensions[current_row].height = 28
    current_row += 1


def add_item(item_id, category, name, description, price_eur, stay='', notes=''):
    global current_row
    row = current_row
    ws.cell(row=row, column=1, value=item_id).font = ID_FONT
    ws.cell(row=row, column=2, value=category).font = CATEGORY_FONT
    ws.cell(row=row, column=3, value=name).font = NAME_FONT
    ws.cell(row=row, column=4, value=description).font = DESC_FONT

    if price_eur is not None:
        c = ws.cell(row=row, column=5, value=price_eur)
        c.font = PRICE_FONT
        c.number_format = '€#,##0'
        c.alignment = RIGHT
    else:
        ws.cell(row=row, column=5, value='Quote').font = ID_FONT

    ws.cell(row=row, column=6, value=stay).font = BODY_FONT
    ws.cell(row=row, column=7, value=notes).font = BODY_FONT

    for col in range(1, len(HEADERS) + 1):
        cell = ws.cell(row=row, column=col)
        if col in (3, 4):
            cell.alignment = WRAP_TOP
        cell.border = BORDER

    desc_len = len(description) if description else 0
    ws.row_dimensions[row].height = max(40, min(120, 18 + desc_len // 4))
    current_row += 1


def blank_row():
    global current_row
    ws.row_dimensions[current_row].height = 8
    current_row += 1


# ============== SECTIONS ==============

add_section('SIGNATURE TREATMENT PACKAGES')
for p in DENTAL_PACKAGES:
    full_name = f"{p['name']} — {p['subtitle']}"
    add_item(p['id'], 'Dental', full_name, p['description'],
             p['price_eur'], p.get('stay', ''), 'Featured package')
blank_row()

add_section('SINGLE IMPLANTS — By Brand')
for s in SINGLE_IMPLANTS:
    notes = f"{s['origin']} · {s['tier']}"
    add_item(s['id'], 'Dental', s['name'], s['description'],
             s['price_eur'], '4 Nights', notes)
blank_row()

add_section('IMPLANT PROSTHESIS — All-on-4 / All-on-6 / Zygoma (Single Jaw)')
for s in IMPLANT_PROSTHESIS:
    add_item(s['id'], 'Dental', s['name'], s['description'],
             s['price_eur'], '4 + 6–7 Nights', 'Two-visit treatment')
blank_row()

add_section('CROWNS & VENEERS — Per Tooth')
for s in CROWNS_VENEERS:
    add_item(s['id'], 'Dental', s['name'], s['description'],
             s['price_eur'], '5 Nights', 'Per unit')
blank_row()

add_section('SURGICAL & TREATMENT PROCEDURES')
for s in PROCEDURES:
    add_item(s['id'], 'Dental', s['name'], s['description'],
             s['price_eur'], '', 'À la carte')
blank_row()

add_section('ABUTMENTS, PROSTHETICS & ACCESSORIES')
for s in ABUTMENTS:
    add_item(s['id'], 'Dental', s['name'], s['description'],
             s['price_eur'], '', '')
blank_row()

add_section('INCLUDED IN MAJOR TREATMENT PLANS')
for s in DENTAL_FREE_SERVICES:
    notes = 'Standard package value' if s['price_eur'] > 0 else 'Always complimentary'
    add_item(s['id'], 'General Services', s['name'], s['description'],
             s['price_eur'], '', notes)
blank_row()

# columns
widths = {1: 11, 2: 18, 3: 38, 4: 70, 5: 13, 6: 15, 7: 22}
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
