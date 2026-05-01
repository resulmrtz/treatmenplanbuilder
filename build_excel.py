"""
Generate the updated Hair Products & Services catalog Excel file.
"""

import sys
sys.path.insert(0, '/home/claude/proposals')
from catalog import PACKAGES, STANDALONE, FREE_SERVICES, PROCEDURE_ADDONS, MEDICAL_AESTHETIC, HAIR_GROW_SETS, HOTELS

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from pathlib import Path

OUTPUT = Path('/mnt/user-data/outputs/Hair_Products_Services.xlsx')

# ----- styles -----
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
WRAP_CENTER = Alignment(wrap_text=True, vertical='center', horizontal='left')
CENTER = Alignment(horizontal='center', vertical='center')
RIGHT = Alignment(horizontal='right', vertical='center')

HEADERS = ['Product ID', 'Category', 'Product Name', 'Description', 'Price (EUR)', 'Price (TRY)', 'Notes']

wb = Workbook()
ws = wb.active
ws.title = 'Catalog'

# header row
ws.append(HEADERS)
for col_idx, _ in enumerate(HEADERS, start=1):
    c = ws.cell(row=1, column=col_idx)
    c.fill = HEADER_FILL
    c.font = HEADER_FONT
    c.alignment = CENTER
    c.border = BORDER
ws.row_dimensions[1].height = 26

current_row = 2


def add_section(title):
    """Add a colored section header row spanning all columns."""
    global current_row
    ws.cell(row=current_row, column=1, value=title).font = SECTION_FONT
    for col in range(1, len(HEADERS) + 1):
        c = ws.cell(row=current_row, column=col)
        c.fill = SECTION_FILL
        if col == 1:
            c.font = SECTION_FONT
        c.alignment = WRAP_CENTER
        c.border = BORDER
    ws.merge_cells(start_row=current_row, start_column=1,
                   end_row=current_row, end_column=len(HEADERS))
    ws.row_dimensions[current_row].height = 28
    current_row += 1


def add_item(item_id, category, name, description, price_eur, price_try=None, notes=''):
    """Add a single product row."""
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
        ws.cell(row=row, column=5, value='Quote on request').font = ID_FONT
    if price_try is not None:
        c = ws.cell(row=row, column=6, value=price_try)
        c.font = BODY_FONT
        c.number_format = '#,##0 ₺'
        c.alignment = RIGHT
    ws.cell(row=row, column=7, value=notes).font = BODY_FONT

    for col in range(1, len(HEADERS) + 1):
        cell = ws.cell(row=row, column=col)
        if col in (3, 4):
            cell.alignment = WRAP_TOP
        cell.border = BORDER

    # adjust row height by description length
    desc_len = len(description) if description else 0
    ws.row_dimensions[row].height = max(45, min(120, 20 + desc_len // 4))
    current_row += 1


def blank_row():
    global current_row
    ws.row_dimensions[current_row].height = 8
    current_row += 1


# ============ SECTIONS ============

add_section('HAIR RESTORATION PACKAGES')
for p in PACKAGES:
    notes = f"Stay: {p['stay']}" if p['stay'] != '—' else ''
    full_name = f"{p['name']} — {p['subtitle']}"
    add_item(p['id'], p['category'], full_name, p['description'],
             p['price_eur'], p.get('price_try'), notes)
blank_row()

add_section('STANDALONE PROCEDURES')
for s in STANDALONE:
    add_item(s['id'], s['category'], s['name'], s['description'],
             s['price_eur'], s.get('price_try'),
             'Custom quotation provided after consultation')
blank_row()

add_section('INCLUDED IN EVERY HAIR / BEARD / EYEBROW TRANSPLANT')
for s in FREE_SERVICES:
    notes = 'Standard package value' if s['price_eur'] and s['price_eur'] > 0 else 'Always complimentary'
    add_item(s['id'], s['category'], s['name'], s['description'],
             s['price_eur'], None, notes)
blank_row()

add_section('PROCEDURE ENHANCEMENTS — Optional Add-Ons')
for s in PROCEDURE_ADDONS:
    add_item(s['id'], s['category'], s['name'], s['description'],
             s['price_eur'], None, 'Optional')
blank_row()

add_section('MEDICAL AESTHETIC — Optional Add-Ons')
for s in MEDICAL_AESTHETIC:
    add_item(s['id'], s['category'], s['name'], s['description'],
             s['price_eur'], None, 'Optional')
blank_row()

add_section('HAIR GROW SETS — At-Home Care Programs')
for s in HAIR_GROW_SETS:
    add_item(s['id'], s['category'], s['name'], s['description'],
             s['price_eur'], None, 'Optional')
blank_row()

add_section('ACCOMMODATIONS — Hotel Selection (per night)')
for h in HOTELS:
    # First, add hotel-level descriptive header row
    global_row = current_row
    star_str = '★' * h['stars'] + ' ' + str(h['stars']) + '-Star'
    ws.cell(row=global_row, column=1, value='').font = ID_FONT
    ws.cell(row=global_row, column=2, value=star_str).font = CATEGORY_FONT
    ws.cell(row=global_row, column=3, value=h['name']).font = NAME_FONT
    ws.cell(row=global_row, column=4, value=h['description']).font = DESC_FONT
    for col in range(1, len(HEADERS) + 1):
        cell = ws.cell(row=global_row, column=col)
        cell.fill = PatternFill('solid', start_color='FAFAFA')
        cell.alignment = WRAP_TOP
        cell.border = BORDER
    desc_len = len(h['description'])
    ws.row_dimensions[global_row].height = max(40, min(80, 20 + desc_len // 4))
    current_row += 1

    # Then each room as its own row
    for sku_id, room_type, price in h['rooms']:
        add_item(sku_id, 'Accommodation', f"  {room_type}",
                 f"Room rate at {h['name']} (€{price}/night).",
                 price, None, 'Per night')
blank_row()

# ----- column widths -----
widths = {1: 11, 2: 18, 3: 36, 4: 70, 5: 13, 6: 13, 7: 22}
for col_idx, w in widths.items():
    col_letter = ws.cell(row=1, column=col_idx).column_letter
    ws.column_dimensions[col_letter].width = w

# Freeze header row
ws.freeze_panes = 'A2'

# Print settings — landscape, fit to page width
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
# Repeat header row on every printed page
ws.print_title_rows = '1:1'

wb.save(OUTPUT)
print(f"✓ Saved: {OUTPUT}")
print(f"  Rows: {current_row - 1}")
