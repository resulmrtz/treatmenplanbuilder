"""
natural.clinic — Combined Multi-Discipline Treatment Proposal
Mixes hair restoration + dental + aesthetic surgery in one document.

Pricing logic per discipline:
- Hair: fixed package price (Essential/Complete/Signature)
- Dental: sum of items at list price
- Aesthetic: highest procedure full + others at 50%, J Plasma always full
- Multi-discipline bundle discount: optional additional % off the grand total
"""

from weasyprint import HTML, CSS
from pathlib import Path
from datetime import datetime, timedelta

import sys
sys.path.insert(0, '/home/claude/proposals')
from catalog import PACKAGES as HAIR_PACKAGES
from dental_catalog import all_dental_items_flat
from aesthetic_catalog import (
    all_aesthetic_items_flat, J_PLASMA,
    ACCOMMODATION_RATE, COMBINED_STAY_NIGHTS,
    price_combination as aesthetic_price,
)
from generate_dental import SHORT_DESCRIPTIONS as DENTAL_SHORT_DESCS

OUTPUT_DIR = Path("/mnt/user-data/outputs")
DENTAL_CAT = all_dental_items_flat()
AESTHETIC_CAT = all_aesthetic_items_flat()


# ==============================================================
# CSS — Apple-level natural.clinic design
# ==============================================================
CSS_STR = r"""
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }

body {
    font-family: 'Helvetica Neue', 'Helvetica', 'Arial', sans-serif;
    color: #1d1d1f; font-size: 11pt; line-height: 1.5;
}

/* COVER */
.cover {
    width: 210mm; height: 297mm; background: #0a3a3a; color: #fff;
    position: relative; overflow: hidden; page-break-after: always;
}
.cover-bg {
    position: absolute; inset: 0;
    background:
        radial-gradient(ellipse at 50% 38%, rgba(255,255,255,0.04) 0%, transparent 50%),
        radial-gradient(ellipse at 70% 80%, rgba(201, 169, 97, 0.06) 0%, transparent 60%);
}
.cover-eyebrow {
    position: absolute; top: 22mm; left: 0; right: 0;
    text-align: center; font-size: 9pt; letter-spacing: 6px;
    text-transform: uppercase; color: rgba(255,255,255,0.55); font-weight: 500;
}
.cover-mark {
    position: absolute; top: 50%; left: 0; right: 0;
    transform: translateY(-58%); text-align: center;
}
.cover-mark .word {
    font-family: 'Georgia', serif; font-style: italic;
    font-size: 110pt; font-weight: 400; letter-spacing: -3px; color: #fff; line-height: 0.9;
}
.cover-mark .suffix {
    margin-top: 4mm; font-size: 13pt; letter-spacing: 8px;
    color: #c9a961; font-weight: 400; text-transform: lowercase;
}
.cover-divider {
    position: absolute; top: calc(50% + 35mm); left: 50%;
    transform: translateX(-50%); width: 12mm; height: 0.5pt;
    background: rgba(201, 169, 97, 0.5);
}
.cover-recipient {
    position: absolute; top: calc(50% + 45mm); left: 0; right: 0; text-align: center;
}
.cover-recipient .label {
    font-size: 9pt; letter-spacing: 4px; text-transform: uppercase;
    color: rgba(255,255,255,0.5); font-weight: 500;
}
.cover-recipient .name {
    margin-top: 4mm; font-size: 22pt; font-weight: 300; color: #fff; letter-spacing: -0.5px;
}
.cover-foot {
    position: absolute; bottom: 22mm; left: 22mm; right: 22mm;
    display: flex; justify-content: space-between;
    font-size: 8.5pt; letter-spacing: 2px; text-transform: uppercase;
    color: rgba(255,255,255,0.4); font-weight: 500;
}

/* PAGE */
.page {
    width: 210mm; min-height: 297mm; padding: 18mm 24mm;
    background: #fff; page-break-after: always; position: relative;
}
.page:last-child { page-break-after: auto; }

.page-mark {
    position: absolute; top: 14mm; right: 24mm;
    font-family: 'Georgia', serif; font-style: italic;
    font-size: 10pt; color: #1d1d1f;
}
.page-mark .suffix { color: #c9a961; font-style: normal; font-size: 7pt; letter-spacing: 1.5px; margin-left: 1mm; }

.page-num {
    position: absolute; bottom: 14mm; left: 0; right: 0;
    text-align: center; font-size: 8pt; color: #86868b; letter-spacing: 2px;
}

.eyebrow {
    font-size: 9pt; letter-spacing: 5px; text-transform: uppercase;
    color: #c9a961; font-weight: 600; margin-bottom: 6mm;
}
.headline {
    font-size: 44pt; font-weight: 600; letter-spacing: -2px;
    line-height: 1; color: #1d1d1f; margin-bottom: 6mm;
}
.headline.smaller {
    font-size: 28pt; letter-spacing: -1.2px; margin-bottom: 4mm; line-height: 1.05;
}
.headline em {
    font-style: italic; font-family: 'Georgia', serif;
    font-weight: 400; color: #0a3a3a;
}
.lede {
    font-size: 14pt; font-weight: 300; color: #1d1d1f;
    line-height: 1.4; letter-spacing: -0.2px; max-width: 140mm; margin-bottom: 10mm;
}
.muted { color: #86868b; }

/* HELLO */
.hello-wrap {
    height: calc(297mm - 60mm);
    display: flex; flex-direction: column;
    justify-content: center; align-items: center;
    text-align: center; padding: 0 10mm;
}
.hello-wrap .h-line {
    font-size: 56pt; font-weight: 300; letter-spacing: -2px; line-height: 1; color: #1d1d1f;
}
.hello-wrap .h-line em {
    font-family: 'Georgia', serif; font-style: italic; font-weight: 400; color: #0a3a3a;
}
.hello-wrap .h-sub {
    margin-top: 14mm; font-size: 14pt; font-weight: 300;
    color: #86868b; line-height: 1.5; max-width: 130mm; letter-spacing: -0.2px;
}
.hello-wrap .h-mark {
    margin-top: 22mm; color: #c9a961; font-size: 14pt; letter-spacing: 1px;
}

/* STATS */
.stats-section {
    margin-top: 14mm; display: grid; grid-template-columns: 1fr 1fr 1fr;
    gap: 0; border-top: 0.5pt solid #d2d2d7;
}
.stat-cell { padding: 10mm 6mm 10mm 0; border-bottom: 0.5pt solid #d2d2d7; }
.stat-cell + .stat-cell { padding-left: 8mm; border-left: 0.5pt solid #d2d2d7; }
.stat-num {
    font-size: 50pt; font-weight: 600; letter-spacing: -3px; line-height: 0.95; color: #0a3a3a;
}
.stat-num em {
    font-family: 'Georgia', serif; font-style: italic; font-weight: 400;
    font-size: 30pt; color: #c9a961;
}
.stat-caption {
    margin-top: 4mm; font-size: 10pt; color: #1d1d1f;
    font-weight: 600; text-transform: uppercase; letter-spacing: 2px;
}
.stat-detail { margin-top: 2mm; font-size: 10pt; color: #86868b; font-weight: 400; }

.press-row {
    margin-top: 14mm; padding-top: 10mm;
    border-top: 0.5pt solid #d2d2d7;
    display: flex; align-items: center; justify-content: space-between; gap: 8mm;
}
.press-row .press-label {
    font-size: 8.5pt; letter-spacing: 3px; text-transform: uppercase;
    color: #86868b; font-weight: 500; flex-shrink: 0;
}
.press-row .press-items { display: flex; gap: 12mm; align-items: center; flex: 1; justify-content: flex-end; }
.press-row .press-item {
    color: #1d1d1f; font-weight: 700; font-size: 11pt;
    letter-spacing: 1.5px; opacity: 0.7;
}
.press-row .press-item.bbc {
    background: #1d1d1f; color: #fff; padding: 1.2mm 2.5mm;
    font-family: 'Helvetica', sans-serif; font-size: 9.5pt; letter-spacing: 0.5px; opacity: 0.85;
}
.press-row .press-item.vogue {
    font-family: 'Times New Roman', serif; font-size: 14pt;
    font-weight: 800; letter-spacing: 1.5px;
}

/* OVERVIEW — discipline summary cards */
.overview-grid { margin-top: 6mm; }
.discipline-card {
    padding: 6mm 0; border-bottom: 0.5pt solid #d2d2d7;
    display: grid; grid-template-columns: 36mm 1fr auto;
    gap: 8mm; align-items: start; page-break-inside: avoid;
}
.discipline-card:last-child { border-bottom: 1pt solid #1d1d1f; }
.discipline-card .d-tag { display: flex; flex-direction: column; gap: 2mm; }
.discipline-card .d-num {
    font-family: 'Georgia', serif; font-style: italic;
    font-size: 32pt; color: #c9a961;
    line-height: 0.9; letter-spacing: -1px;
}
.discipline-card .d-label {
    font-size: 8pt; letter-spacing: 3px; text-transform: uppercase;
    color: #86868b; font-weight: 600;
}
.discipline-card .d-content { min-width: 0; }
.discipline-card .d-title {
    font-size: 16pt; font-weight: 500; letter-spacing: -0.4px;
    color: #1d1d1f; margin-bottom: 1.5mm; line-height: 1.2;
}
.discipline-card .d-subtitle {
    font-family: 'Georgia', serif; font-style: italic;
    font-size: 12pt; color: #0a3a3a; font-weight: 400;
    margin-bottom: 3mm;
}
.discipline-card .d-summary {
    font-size: 9.5pt; color: #86868b; line-height: 1.5; max-width: 110mm;
}
.discipline-card .d-meta {
    margin-top: 3mm; font-size: 8pt; letter-spacing: 1.5px;
    text-transform: uppercase; color: #86868b; font-weight: 600;
}
.discipline-card .d-price { text-align: right; padding-top: 1mm; }
.discipline-card .d-amount {
    font-size: 18pt; color: #0a3a3a; font-weight: 600;
    font-variant-numeric: tabular-nums; letter-spacing: -0.5px; line-height: 1;
}
.discipline-card .d-amount-base {
    display: block; font-size: 10pt; color: #86868b;
    text-decoration: line-through; margin-bottom: 1mm; font-weight: 400;
}

/* SUMMARY TOTALS */
.summary-totals { margin-top: 6mm; padding-top: 4mm; }
.summary-totals .stot-row {
    display: flex; justify-content: space-between; padding: 1.5mm 0;
    font-size: 10.5pt;
}
.summary-totals .stot-row .label { color: #86868b; }
.summary-totals .stot-row .value {
    font-weight: 500; color: #1d1d1f; font-variant-numeric: tabular-nums;
}
.summary-totals .stot-row.subtotal .value {
    color: #86868b; text-decoration: line-through;
}
.summary-totals .stot-row.total {
    margin-top: 4mm; padding-top: 4mm; border-top: 0.5pt solid #d2d2d7;
}
.summary-totals .stot-row.total .label {
    font-size: 13pt; color: #1d1d1f; font-weight: 500; letter-spacing: -0.3px;
}
.summary-totals .stot-row.total .value {
    font-size: 22pt; font-weight: 600; color: #0a3a3a; letter-spacing: -1px;
}

/* SECTION HEADER */
.section-header {
    margin-bottom: 6mm; padding-bottom: 4mm;
    border-bottom: 1pt solid #1d1d1f;
}
.section-header .s-num {
    display: inline-block;
    font-family: 'Georgia', serif; font-style: italic;
    font-size: 14pt; color: #c9a961; margin-right: 4mm;
    vertical-align: 2pt;
}
.section-header .s-eyebrow {
    display: inline-block;
    font-size: 9pt; letter-spacing: 3px; text-transform: uppercase;
    color: #86868b; font-weight: 600;
}

/* ITEM ROWS */
.items-list { margin-top: 1mm; }
.item-row {
    display: flex; align-items: flex-start;
    padding: 2mm 0; border-bottom: 0.5pt solid #d2d2d7;
    gap: 6mm; page-break-inside: avoid;
}
.item-row .item-name-col { flex: 1; min-width: 0; }
.item-row .item-name {
    font-size: 10pt; color: #1d1d1f; font-weight: 500; line-height: 1.2;
}
.item-row .item-desc {
    font-size: 7.5pt; color: #86868b; line-height: 1.3;
    margin-top: 0.3mm; font-weight: 400; max-width: 130mm;
}
.item-row .item-qty {
    font-size: 9.5pt; color: #86868b; font-weight: 400;
    min-width: 12mm; text-align: right;
    font-variant-numeric: tabular-nums; padding-top: 0.5mm;
}
.item-row .item-price {
    font-size: 10pt; color: #1d1d1f; font-weight: 500;
    font-variant-numeric: tabular-nums; min-width: 22mm;
    text-align: right; padding-top: 0.5mm;
}
.item-row.featured .item-name { font-weight: 600; color: #0a3a3a; }
.item-row.featured .item-name .badge {
    margin-left: 5mm; font-size: 7.5pt; letter-spacing: 1.5px;
    text-transform: uppercase; color: #c9a961; font-weight: 600;
    border: 0.5pt solid #c9a961; padding: 0.8mm 2.5mm; border-radius: 1.5mm;
    vertical-align: 1.5pt; white-space: nowrap; font-style: normal; display: inline-block;
}
.item-row.featured .item-price { color: #86868b; }
.item-row.featured .item-price s { color: #d2d2d7; margin-right: 2mm; font-weight: 400; }

.items-header {
    display: flex; justify-content: space-between; align-items: center;
    padding: 0 0 2mm 0; border-bottom: 1pt solid #1d1d1f;
    gap: 6mm; margin-top: 2mm;
}
.items-header .h-name, .items-header .h-qty, .items-header .h-price {
    font-size: 8pt; letter-spacing: 2px; text-transform: uppercase;
    color: #86868b; font-weight: 600;
}
.items-header .h-name { flex: 1; }
.items-header .h-qty { min-width: 12mm; text-align: right; }
.items-header .h-price { min-width: 22mm; text-align: right; }

/* AESTHETIC PROC ROWS */
.proc-list { margin-top: 4mm; }
.proc-row {
    display: flex; align-items: flex-start;
    padding: 3mm 0; border-bottom: 0.5pt solid #d2d2d7;
    gap: 6mm; page-break-inside: avoid;
}
.proc-row .p-name-col { flex: 1; min-width: 0; }
.proc-row .p-name {
    font-size: 11pt; color: #1d1d1f; font-weight: 600; line-height: 1.2;
    letter-spacing: -0.2px;
}
.proc-row .p-desc {
    font-size: 8pt; color: #86868b; line-height: 1.35;
    margin-top: 1mm; font-weight: 400; max-width: 130mm;
}
.proc-row .p-meta {
    font-size: 7.5pt; color: #86868b; margin-top: 1.5mm;
    letter-spacing: 1px; text-transform: uppercase; font-weight: 500;
}
.proc-row .p-price-col { text-align: right; min-width: 32mm; padding-top: 1mm; }
.proc-row .p-base {
    font-size: 8.5pt; color: #86868b; text-decoration: line-through;
    font-variant-numeric: tabular-nums; line-height: 1;
}
.proc-row .p-applied {
    font-size: 12pt; color: #1d1d1f; font-weight: 600;
    font-variant-numeric: tabular-nums; line-height: 1;
    margin-top: 1.5mm; letter-spacing: -0.3px;
}
.proc-row .p-rule {
    font-size: 7pt; color: #c9a961; margin-top: 1mm;
    letter-spacing: 1px; text-transform: uppercase; font-weight: 600;
}
.proc-row.primary .p-name { color: #0a3a3a; }
.proc-row.j-plasma {
    background: linear-gradient(90deg, rgba(201, 169, 97, 0.08) 0%, transparent 100%);
    margin: 0 -6mm; padding-left: 6mm; padding-right: 6mm;
}
.proc-row.j-plasma .p-name { color: #0a3a3a; }
.proc-row.j-plasma .p-name .badge {
    margin-left: 5mm; font-size: 7pt; letter-spacing: 1.2px;
    text-transform: uppercase; color: #c9a961; font-weight: 600;
    border: 0.5pt solid #c9a961; padding: 0.6mm 2mm; border-radius: 1.2mm;
    vertical-align: 1.5pt; white-space: nowrap; display: inline-block;
}

/* DISCIPLINE TOTAL */
.discipline-total-row {
    display: flex; justify-content: space-between;
    padding: 4mm 0 0; margin-top: 2mm;
    border-top: 0.5pt solid #d2d2d7;
}
.discipline-total-row .label {
    font-size: 10pt; color: #1d1d1f; font-weight: 600;
    text-transform: uppercase; letter-spacing: 1.5px;
}
.discipline-total-row .value {
    font-size: 13pt; color: #0a3a3a; font-weight: 600;
    font-variant-numeric: tabular-nums; letter-spacing: -0.3px;
}

/* RULES BANNER */
.rules-banner {
    margin: 3mm 0 4mm; padding: 4mm 5mm;
    background: #f5f5f7; border-radius: 3mm;
    font-size: 8.5pt; line-height: 1.5; color: #1d1d1f;
}
.rules-banner strong { color: #0a3a3a; font-weight: 600; }
.rules-banner .rule-item { display: flex; gap: 4mm; padding: 0.5mm 0; }
.rules-banner .rule-num {
    font-family: 'Georgia', serif; font-style: italic;
    color: #c9a961; font-weight: 400; min-width: 5mm;
}

/* JOURNEY */
.journey-list { margin-top: 4mm; }
.journey-step {
    display: grid; grid-template-columns: 26mm 1fr; gap: 6mm;
    padding: 5mm 0; border-bottom: 0.5pt solid #d2d2d7;
    page-break-inside: avoid;
}
.journey-step .step-num {
    font-family: 'Georgia', serif; font-style: italic;
    font-size: 26pt; font-weight: 400; color: #c9a961;
    line-height: 1; letter-spacing: -1px;
}
.journey-step .step-title {
    font-size: 15pt; font-weight: 500; letter-spacing: -0.5px;
    color: #1d1d1f; margin-bottom: 1.5mm;
}
.journey-step .step-text {
    font-size: 9.5pt; color: #86868b; line-height: 1.55; max-width: 130mm;
}

/* CERTIFICATIONS */
.cert-list { margin-top: 4mm; list-style: none; }
.cert-list li {
    padding: 3mm 0; border-bottom: 0.5pt solid #d2d2d7;
    font-size: 10.5pt; color: #1d1d1f; font-weight: 400;
    display: flex; align-items: baseline;
}
.cert-list li::before { content: '—'; color: #c9a961; margin-right: 5mm; font-weight: 600; }

.authority-block {
    margin-top: 10mm; padding-top: 8mm; border-top: 0.5pt solid #d2d2d7;
}
.authority-eyebrow {
    font-size: 9pt; letter-spacing: 4px; text-transform: uppercase;
    color: #c9a961; font-weight: 600; margin-bottom: 3mm;
}
.authority-name {
    font-size: 22pt; font-weight: 500; color: #1d1d1f;
    letter-spacing: -0.7px; line-height: 1.15; max-width: 150mm;
}
.cert-icons {
    margin-top: 10mm; padding-top: 8mm; border-top: 0.5pt solid #d2d2d7;
    display: grid; grid-template-columns: repeat(6, 1fr); gap: 6mm;
    page-break-inside: avoid;
}
.cert-icon { text-align: center; }
.cert-icon .ring {
    width: 14mm; height: 14mm; margin: 0 auto 3mm; border-radius: 50%;
    border: 0.5pt solid #d2d2d7; display: flex; align-items: center;
    justify-content: center; color: #0a3a3a; font-weight: 700;
    font-size: 8pt; letter-spacing: 0.5px; background: #fff;
}
.cert-icon .name { font-size: 7.5pt; color: #1d1d1f; font-weight: 600; text-transform: uppercase; letter-spacing: 0.8px; }
.cert-icon .meta { font-size: 6.5pt; color: #86868b; margin-top: 1mm; line-height: 1.3; }

/* CTA / CLOSING */
.cta-card {
    margin-top: 12mm; padding: 12mm 12mm;
    background: #f5f5f7; border-radius: 4mm;
}
.cta-card .cta-eyebrow {
    font-size: 9pt; letter-spacing: 4px; text-transform: uppercase;
    color: #c9a961; font-weight: 600; margin-bottom: 4mm;
}
.cta-card h3 {
    font-size: 22pt; font-weight: 500; color: #1d1d1f;
    letter-spacing: -0.6px; margin-bottom: 8mm;
}
.contact-grid {
    display: grid; grid-template-columns: 1fr 1fr; gap: 6mm 12mm;
}
.contact-grid .label {
    font-size: 8pt; letter-spacing: 2px; text-transform: uppercase;
    color: #86868b; font-weight: 600; margin-bottom: 1.5mm;
}
.contact-grid .value { font-size: 11pt; color: #1d1d1f; font-weight: 500; }

.signature-area {
    margin-top: 14mm; display: grid; grid-template-columns: 1fr 1fr; gap: 14mm;
}
.signature-area .sig {
    border-top: 0.5pt solid #1d1d1f; padding-top: 2mm;
    font-size: 8.5pt; letter-spacing: 2px; text-transform: uppercase;
    color: #86868b; font-weight: 600;
}

.fineprint {
    margin-top: 10mm; padding-top: 6mm; border-top: 0.5pt solid #d2d2d7;
    font-size: 8.5pt; color: #86868b; line-height: 1.6;
}

/* BACK COVER */
.back-cover {
    width: 210mm; height: 297mm; background: #0a3a3a;
    color: #fff; position: relative; overflow: hidden; page-break-before: always;
}
.back-bg {
    position: absolute; inset: 0;
    background: radial-gradient(ellipse at 50% 60%, rgba(201, 169, 97, 0.06) 0%, transparent 60%);
}
.back-mark {
    position: absolute; top: 50%; left: 0; right: 0;
    transform: translateY(-50%); text-align: center;
}
.back-mark .word {
    font-family: 'Georgia', serif; font-style: italic;
    font-size: 50pt; font-weight: 400; color: #c9a961;
    letter-spacing: -1.5px; line-height: 1;
}
.back-mark .group {
    margin-top: 4mm; font-size: 11pt; letter-spacing: 6px;
    color: rgba(255,255,255,0.6); text-transform: lowercase;
}
.back-mark .tag {
    margin-top: 18mm; font-size: 9pt; letter-spacing: 4px;
    color: rgba(255,255,255,0.4); text-transform: uppercase;
}
.back-foot {
    position: absolute; bottom: 22mm; left: 22mm; right: 22mm;
    display: flex; justify-content: space-between;
    font-size: 8.5pt; letter-spacing: 2px; text-transform: uppercase;
    color: rgba(255,255,255,0.35); font-weight: 500;
}
.brand-family-line {
    position: absolute; bottom: 60mm; left: 0; right: 0; text-align: center;
    font-size: 9.5pt; color: rgba(255,255,255,0.5); letter-spacing: 2.5px;
    text-transform: lowercase; font-family: 'Georgia', serif; font-style: italic;
}
"""


def page_mark():
    return """<div class="page-mark"><em>natural</em><span class="suffix">.clinic</span></div>"""

def page_num(n, total):
    return f'<div class="page-num">{n:02d} — {total:02d}</div>'


# ==============================================================
# COMBINED PLAN BUILDER
# ==============================================================
class CombinedPlan:
    def __init__(self, plan_id, filename, title, subtitle=""):
        self.id = plan_id
        self.filename = filename
        self.title = title
        self.subtitle = subtitle
        self.hair_package = None
        self.hair_summary = ""
        self.dental_items = []
        self.dental_summary = ""
        self.aesthetic_item_ids = []
        self.aesthetic_with_jp = False
        self.aesthetic_summary = ""
        self.bundle_discount_pct = 0

    def set_hair_package(self, pkg_id, summary=""):
        for p in HAIR_PACKAGES:
            if p["id"] == pkg_id:
                # Adapt catalog.py structure (price_eur, no items) → unified
                self.hair_package = {
                    "id": p["id"],
                    "name": f"{p['name']} — {p.get('subtitle', 'Hair Restoration')}",
                    "price": p["price_eur"],
                    "subtitle": p.get("subtitle", ""),
                    "description": p.get("description", ""),
                    "stay": p.get("stay", ""),
                    "items": self._build_hair_items(p),
                }
                self.hair_summary = summary or f"€{p['price_eur']:,} flat package"
                return
        raise ValueError(f"Hair package not found: {pkg_id}")

    def _build_hair_items(self, p):
        """Build the standard hair package items list from catalog.py package data."""
        # Standard items in every hair transplant package
        items = [
            {"name": "Hair Transplant Procedure (Sapphire FUE / DHI)",
             "desc": "Up to 7,000 grafts in a single session by our specialist team.",
             "qty": 1, "unit_price": 1700, "featured": False},
            {"name": "Doctor Examination",
             "desc": "Scalp analysis, hairline design, and final treatment plan on the day.",
             "qty": 1, "unit_price": 100, "featured": False},
            {"name": "1 Year Post-Operative Follow-Up",
             "desc": "Follow-up consultations at month 1, 3, 6, and 12 to monitor your growth.",
             "qty": 1, "unit_price": 150, "featured": False},
            {"name": "Online Consultation",
             "desc": "A private 30-minute consultation with our medical coordinator.",
             "qty": 1, "unit_price": 100, "featured": False},
            {"name": "Airport Pick-Up & VIP Transfer",
             "desc": "Driver greets you at the airport; transfers between airport, hotel, and clinic.",
             "qty": 1, "unit_price": 100, "featured": False},
            {"name": "Translation Service",
             "desc": "Translation support in your language across every step of your visit.",
             "qty": 1, "unit_price": 100, "featured": False},
            {"name": "Local Anesthesia",
             "desc": "Performed under gentle, modern local anaesthesia for full comfort throughout.",
             "qty": 1, "unit_price": 250, "featured": False},
            {"name": "After-Care Package",
             "desc": "Medication, products, hat, pillow, bandage, and detailed care instructions.",
             "qty": 1, "unit_price": 200, "featured": False},
            {"name": "Warranty Certificate",
             "desc": "A signed written guarantee on the longevity of your transplanted grafts.",
             "qty": 1, "unit_price": 100, "featured": False},
        ]
        # Hotel for E4002 and E4003
        if p["id"] in ("E4002", "E4003"):
            items.append({
                "name": "Hotel Accommodation — 3 Nights (Breakfast Included)",
                "desc": "Curated 3-night stay near the clinic, breakfast included.",
                "qty": 3, "unit_price": 90, "featured": False,
            })
        # Fibroblast for E4003
        if p["id"] == "E4003":
            items.append({
                "name": "Stem Cell Therapy — Fibroblast",
                "desc": "Regenerative therapy that activates collagen for firmer skin and scalp.",
                "qty": 1, "unit_price": 700, "featured": True,
            })
        return items

    def add_dental_items(self, item_specs, summary=""):
        for spec in item_specs:
            if isinstance(spec, dict):
                self.dental_items.append(spec)
            else:
                cat_id = spec[0]
                qty = spec[1] if len(spec) > 1 else 1
                override_name = spec[2] if len(spec) > 2 else None
                cat_item = DENTAL_CAT.get(cat_id, {})
                self.dental_items.append({
                    "name": override_name or cat_item.get("name", cat_id),
                    "desc": DENTAL_SHORT_DESCS.get(cat_id, ""),
                    "qty": qty,
                    "unit_price": cat_item.get("price_eur", 0) or 0,
                    "featured": False,
                })
        self.dental_summary = summary

    def set_aesthetic(self, item_ids, with_j_plasma=False, summary=""):
        self.aesthetic_item_ids = item_ids
        self.aesthetic_with_jp = with_j_plasma
        self.aesthetic_summary = summary

    def set_bundle_discount(self, pct):
        self.bundle_discount_pct = pct

    def hair_total(self):
        return self.hair_package["price"] if self.hair_package else 0

    def dental_total(self):
        return sum(it["unit_price"] * it["qty"] for it in self.dental_items)

    def aesthetic_pricing(self):
        if not self.aesthetic_item_ids:
            return None
        return aesthetic_price(self.aesthetic_item_ids, with_j_plasma=self.aesthetic_with_jp)

    def aesthetic_total(self):
        p = self.aesthetic_pricing()
        return p["procedure_total"] if p else 0

    def grand_total(self):
        sub = self.hair_total() + self.dental_total() + self.aesthetic_total()
        if self.bundle_discount_pct:
            return round(sub * (1 - self.bundle_discount_pct / 100))
        return sub


# ==============================================================
# RENDERS
# ==============================================================
def cover(plan, patient_name):
    return f"""
    <div class="cover">
        <div class="cover-bg"></div>
        <div class="cover-eyebrow">Combined Treatment Proposal</div>
        <div class="cover-mark">
            <div class="word">natural</div>
            <div class="suffix">.clinic</div>
        </div>
        <div class="cover-divider"></div>
        <div class="cover-recipient">
            <div class="label">Prepared for</div>
            <div class="name">{patient_name}</div>
        </div>
        <div class="cover-foot">
            <span>Istanbul · Türkiye</span>
            <span>Established 2010</span>
        </div>
    </div>
    """


def hello_page(plan, n, total):
    return f"""
    <div class="page">
        {page_mark()}
        <div class="hello-wrap">
            <div class="h-line">A complete<br>transformation,<br><em>one journey.</em></div>
            <div class="h-sub">
                Multiple treatments, refined together. One arrival, one team, one
                coordinated experience — designed around the result you came for.
            </div>
            <div class="h-mark">— natural.clinic</div>
        </div>
        {page_num(n, total)}
    </div>
    """


def stats_page(n, total):
    return f"""
    <div class="page">
        {page_mark()}
        <div class="eyebrow">By the numbers</div>
        <h1 class="headline">A clinic measured<br>in <em>experience.</em></h1>
        <p class="lede muted">
            Fourteen years. Eighty countries. Three medical disciplines under one roof —
            with the same attention to detail across every treatment.
        </p>
        <div class="stats-section">
            <div class="stat-cell">
                <div class="stat-num">14<em>+</em></div>
                <div class="stat-caption">Years</div>
                <div class="stat-detail">of clinical practice</div>
            </div>
            <div class="stat-cell">
                <div class="stat-num">100k<em>+</em></div>
                <div class="stat-caption">Patients</div>
                <div class="stat-detail">across 80 countries</div>
            </div>
            <div class="stat-cell">
                <div class="stat-num">4.8<em>★</em></div>
                <div class="stat-caption">Trustpilot</div>
                <div class="stat-detail">12,000+ verified reviews</div>
            </div>
        </div>
        <div class="press-row">
            <span class="press-label">As seen in</span>
            <div class="press-items">
                <span class="press-item bbc">BBC</span>
                <span class="press-item vogue">VOGUE</span>
                <span class="press-item">FORBES</span>
                <span class="press-item">LALIGA</span>
            </div>
        </div>
        {page_num(n, total)}
    </div>
    """


def overview_page(plan, patient_name, proposal_id, expiry_date, n, total):
    cards = ""
    idx = 1

    if plan.hair_package:
        pkg = plan.hair_package
        title = pkg['name'].split('—')[0].strip()
        subtitle = pkg['name'].split('—')[1].strip() if '—' in pkg['name'] else ''
        cards += f"""
        <div class="discipline-card">
            <div class="d-tag">
                <div class="d-num">0{idx}</div>
                <div class="d-label">Hair Restoration</div>
            </div>
            <div class="d-content">
                <div class="d-title">{title}</div>
                <div class="d-subtitle">{subtitle}</div>
                <div class="d-summary">{plan.hair_summary}</div>
                <div class="d-meta">Sapphire FUE / DHI · 1 day procedure · 1 year follow-up</div>
            </div>
            <div class="d-price">
                <div class="d-amount">€{plan.hair_total():,}</div>
            </div>
        </div>
        """
        idx += 1

    if plan.dental_items:
        cards += f"""
        <div class="discipline-card">
            <div class="d-tag">
                <div class="d-num">0{idx}</div>
                <div class="d-label">Dental</div>
            </div>
            <div class="d-content">
                <div class="d-title">Dental Treatment</div>
                <div class="d-subtitle">Tailored restoration plan</div>
                <div class="d-summary">{plan.dental_summary or f'{len(plan.dental_items)} dental items at the standard rate.'}</div>
                <div class="d-meta">Performed in our private dental studio</div>
            </div>
            <div class="d-price">
                <div class="d-amount">€{plan.dental_total():,}</div>
            </div>
        </div>
        """
        idx += 1

    if plan.aesthetic_item_ids:
        a = plan.aesthetic_pricing()
        is_combo = a["is_combination"]
        base_total = sum(b["base"] for b in a["breakdown"])
        applied = a["procedure_total"]
        base_html = f'<span class="d-amount-base">€{base_total:,}</span>' if (is_combo and base_total > applied) else ""
        cards += f"""
        <div class="discipline-card">
            <div class="d-tag">
                <div class="d-num">0{idx}</div>
                <div class="d-label">Aesthetic</div>
            </div>
            <div class="d-content">
                <div class="d-title">Aesthetic Surgery</div>
                <div class="d-subtitle">{"Combination procedure" if is_combo else "Single procedure"}</div>
                <div class="d-summary">{plan.aesthetic_summary or "Tailored aesthetic plan."}</div>
                <div class="d-meta">{a['accommodation_label']} · €{a['accommodation_value']} accommodation included</div>
            </div>
            <div class="d-price">
                {base_html}
                <div class="d-amount">€{applied:,}</div>
            </div>
        </div>
        """
        idx += 1

    raw_subtotal = plan.hair_total() + plan.dental_total() + plan.aesthetic_total()
    aesth = plan.aesthetic_pricing()
    aesth_separate = sum(b["base"] for b in aesth["breakdown"]) if aesth else 0
    full_separate = plan.hair_total() + plan.dental_total() + aesth_separate
    aesth_combo_saving = aesth_separate - plan.aesthetic_total() if aesth else 0
    bundle_amount = round(raw_subtotal * plan.bundle_discount_pct / 100) if plan.bundle_discount_pct else 0
    final = plan.grand_total()

    totals_html = ""
    if aesth_combo_saving > 0:
        totals_html += f"""
        <div class="stot-row subtotal">
            <span class="label">If charged separately</span>
            <span class="value">€{full_separate:,}</span>
        </div>
        <div class="stot-row">
            <span class="label">Aesthetic combination saving</span>
            <span class="value">−€{aesth_combo_saving:,}</span>
        </div>
        """
    if bundle_amount > 0:
        totals_html += f"""
        <div class="stot-row">
            <span class="label">Multi-discipline bundle ({plan.bundle_discount_pct}%)</span>
            <span class="value">−€{bundle_amount:,}</span>
        </div>
        """
    totals_html += f"""
    <div class="stot-row total">
        <span class="label">Total</span>
        <span class="value">€{final:,}</span>
    </div>
    """

    return f"""
    <div class="page">
        {page_mark()}

        <div class="eyebrow" style="margin-bottom: 4mm;">Your Plan, At a Glance</div>
        <h1 class="headline smaller">{plan.title}<br><em>{plan.subtitle}</em></h1>

        <div style="display:flex; justify-content:space-between; padding:3mm 0; border-top:0.5pt solid #d2d2d7; border-bottom:0.5pt solid #d2d2d7; margin-bottom: 3mm; font-size: 8.5pt; gap: 8mm;">
            <div><span style="color:#86868b; letter-spacing:1.5px; text-transform:uppercase; font-weight:600;">Prepared for</span> &nbsp; <span style="color:#1d1d1f; font-weight:500;">{patient_name}</span></div>
            <div><span style="color:#86868b; letter-spacing:1.5px; text-transform:uppercase; font-weight:600;">Ref</span> &nbsp; <span style="color:#1d1d1f; font-weight:500;">{proposal_id}</span></div>
            <div><span style="color:#86868b; letter-spacing:1.5px; text-transform:uppercase; font-weight:600;">Valid until</span> &nbsp; <span style="color:#1d1d1f; font-weight:500;">{expiry_date}</span></div>
        </div>

        <div class="overview-grid">{cards}</div>

        <div class="summary-totals">{totals_html}</div>

        {page_num(n, total)}
    </div>
    """


def hair_detail_page(plan, n, total):
    pkg = plan.hair_package
    if not pkg:
        return ""

    items_html = ""
    for it in pkg["items"]:
        name = it["name"]
        desc = it.get("desc", "")
        qty = it["qty"]
        unit_price = it["unit_price"]
        is_featured = it.get("featured", False)

        if is_featured:
            price_html = f'<s>€{unit_price:,}</s>  €0'
            badge = ' <span class="badge">Included</span>'
        elif unit_price == 0:
            price_html = '<span style="color:#c9a961; font-style:italic;">Included</span>'
            badge = ''
        else:
            if qty > 1:
                price_html = f'€{unit_price:,} <span style="color:#86868b; font-size:8pt;">/ unit</span>'
            else:
                price_html = f'€{unit_price:,}'
            badge = ''

        cls = ' featured' if is_featured else ''
        desc_html = f'<div class="item-desc">{desc}</div>' if desc else ''
        items_html += (
            f'<div class="item-row{cls}">'
            f'<div class="item-name-col">'
            f'<div class="item-name">{name}{badge}</div>'
            f'{desc_html}'
            f'</div>'
            f'<span class="item-qty">×{qty}</span>'
            f'<span class="item-price">{price_html}</span>'
            f'</div>'
        )

    title = pkg['name'].split('—')[0].strip()
    subtitle = pkg['name'].split('—')[1].strip() if '—' in pkg['name'] else ''

    return f"""
    <div class="page">
        {page_mark()}

        <div class="section-header">
            <span class="s-num">01</span>
            <span class="s-eyebrow">Hair Restoration</span>
        </div>

        <h1 class="headline smaller">{title}<br><em>{subtitle}</em></h1>

        <div class="items-header">
            <span class="h-name">Item</span>
            <span class="h-qty">Qty</span>
            <span class="h-price">Unit Price</span>
        </div>

        <div class="items-list">{items_html}</div>

        <div class="discipline-total-row">
            <span class="label">Hair restoration total</span>
            <span class="value">€{plan.hair_total():,}</span>
        </div>

        {page_num(n, total)}
    </div>
    """


def dental_detail_page(plan, n, total):
    if not plan.dental_items:
        return ""

    items_html = ""
    for it in plan.dental_items:
        name = it["name"]
        desc = it.get("desc", "")
        qty = it["qty"]
        unit_price = it["unit_price"]
        is_featured = it.get("featured", False)

        if is_featured:
            price_html = f'<s>€{unit_price:,}</s>  €0'
            badge = ' <span class="badge">Included</span>'
        elif unit_price == 0:
            price_html = '<span style="color:#c9a961; font-style:italic;">Included</span>'
            badge = ''
        else:
            if qty > 1:
                price_html = f'€{unit_price:,} <span style="color:#86868b; font-size:8pt;">/ unit</span>'
            else:
                price_html = f'€{unit_price:,}'
            badge = ''

        cls = ' featured' if is_featured else ''
        desc_html = f'<div class="item-desc">{desc}</div>' if desc else ''
        items_html += (
            f'<div class="item-row{cls}">'
            f'<div class="item-name-col">'
            f'<div class="item-name">{name}{badge}</div>'
            f'{desc_html}'
            f'</div>'
            f'<span class="item-qty">×{qty}</span>'
            f'<span class="item-price">{price_html}</span>'
            f'</div>'
        )

    discipline_idx = 2 if plan.hair_package else 1

    return f"""
    <div class="page">
        {page_mark()}

        <div class="section-header">
            <span class="s-num">0{discipline_idx}</span>
            <span class="s-eyebrow">Dental</span>
        </div>

        <h1 class="headline smaller">Dental Treatment<br><em>{plan.dental_summary or "Tailored restoration"}</em></h1>

        <div class="items-header">
            <span class="h-name">Item</span>
            <span class="h-qty">Qty</span>
            <span class="h-price">Unit Price</span>
        </div>

        <div class="items-list">{items_html}</div>

        <div class="discipline-total-row">
            <span class="label">Dental total</span>
            <span class="value">€{plan.dental_total():,}</span>
        </div>

        {page_num(n, total)}
    </div>
    """


def aesthetic_detail_page(plan, n, total):
    pricing = plan.aesthetic_pricing()
    if not pricing:
        return ""
    is_combo = pricing["is_combination"]

    rows_html = ""
    for i, b in enumerate(pricing["breakdown"]):
        cat_item = AESTHETIC_CAT.get(b["id"], {})
        desc = cat_item.get("description", "")
        short_desc = desc.split('.')[0] + '.' if desc else ''

        is_primary = i == 0 and is_combo and b["id"] != J_PLASMA["id"]
        is_jp = b["id"] == J_PLASMA["id"]

        cls = ""
        if is_primary:
            cls = " primary"
        elif is_jp:
            cls = " j-plasma"

        if is_jp:
            price_html = f'<div class="p-applied">€{b["applied"]:,}</div><div class="p-rule">Always full</div>'
            badge = ' <span class="badge">J Plasma</span>'
        elif is_combo and not is_primary:
            price_html = f'<div class="p-base">€{b["base"]:,}</div><div class="p-applied">€{b["applied"]:,}</div><div class="p-rule">−50% combination</div>'
            badge = ''
        elif is_primary:
            price_html = f'<div class="p-applied">€{b["applied"]:,}</div><div class="p-rule">Primary · full</div>'
            badge = ''
        else:
            price_html = f'<div class="p-applied">€{b["applied"]:,}</div>'
            badge = ''

        stay = cat_item.get("stay_nights", 0)
        hosp = cat_item.get("hospital", "—")
        meta_parts = []
        if stay and stay > 0:
            meta_parts.append(f"{stay}-night stay")
        if hosp and hosp != "—":
            meta_parts.append(f"{hosp} hospital")
        meta_html = ""
        if meta_parts and not is_jp:
            meta_html = f'<div class="p-meta">{" · ".join(meta_parts)}</div>'

        rows_html += (
            f'<div class="proc-row{cls}">'
            f'<div class="p-name-col">'
            f'<div class="p-name">{b["name"]}{badge}</div>'
            f'<div class="p-desc">{short_desc}</div>'
            f'{meta_html}'
            f'</div>'
            f'<div class="p-price-col">{price_html}</div>'
            f'</div>'
        )

    rules_banner = ""
    if is_combo:
        rules_banner = f"""
        <div class="rules-banner">
            <div class="rule-item"><span class="rule-num">01</span><span><strong>Highest-priced procedure</strong> at full price.</span></div>
            <div class="rule-item"><span class="rule-num">02</span><span><strong>All other procedures</strong> at 50% — combination saving applied automatically.</span></div>
            <div class="rule-item"><span class="rule-num">03</span><span><strong>{COMBINED_STAY_NIGHTS} nights of accommodation</strong> at €{ACCOMMODATION_RATE}/night included.</span></div>
            {'<div class="rule-item"><span class="rule-num">04</span><span><strong>J Plasma</strong> always full price — never combined into the discount.</span></div>' if pricing["with_j_plasma"] else ''}
        </div>
        """

    discipline_idx = 1 + (1 if plan.hair_package else 0) + (1 if plan.dental_items else 0)

    return f"""
    <div class="page">
        {page_mark()}

        <div class="section-header">
            <span class="s-num">0{discipline_idx}</span>
            <span class="s-eyebrow">Aesthetic Surgery</span>
        </div>

        <h1 class="headline smaller">Aesthetic Plan<br><em>{plan.aesthetic_summary or "Combination procedure"}</em></h1>

        {rules_banner}

        <div class="proc-list">{rows_html}</div>

        <div class="discipline-total-row">
            <span class="label">Aesthetic total</span>
            <span class="value">€{plan.aesthetic_total():,}</span>
        </div>

        {page_num(n, total)}
    </div>
    """


def journey_page(plan, n, total):
    has_hair = plan.hair_package is not None
    has_dental = bool(plan.dental_items)
    has_aesthetic = bool(plan.aesthetic_item_ids)

    stages = [
        ("01", "Arrival",
         "We meet you at the airport. A private transfer takes you to your hotel — quietly, comfortably, on your schedule."),
        ("02", "Pre-Op Consultation",
         "Comprehensive examination across all relevant disciplines. Blood work, imaging, and your final treatment sequence reviewed in detail with each specialist."),
    ]

    next_idx = 3
    if has_aesthetic:
        stages.append((f"0{next_idx}", "Aesthetic Surgery",
            "Performed first when combined with other treatments — surgery requires the longest dedicated recovery window. Hospital stay, then transfer to your hotel."))
        next_idx += 1

    if has_dental and has_hair:
        stages.append((f"0{next_idx}", "Dental & Hair Days",
            "Dental treatment and hair transplantation scheduled across consecutive days, sequenced to support recovery from your aesthetic procedure."))
        next_idx += 1
    elif has_dental:
        stages.append((f"0{next_idx}", "Dental Treatment",
            "Performed in our private dental studio. Most procedures completed in 1–2 visits depending on your treatment plan."))
        next_idx += 1
    elif has_hair:
        stages.append((f"0{next_idx}", "Hair Transplantation",
            "Performed under local anaesthesia by our specialist team. A full day at the clinic, with calm recovery the same evening."))
        next_idx += 1

    stages.append((f"0{next_idx}", "Hotel Recovery",
        "Restful days at your hotel between appointments. Daily clinic visits where applicable, dressing changes, and progress reviews from each specialist team."))
    next_idx += 1
    stages.append((f"0{next_idx}", "Departure & Follow-up",
        "Detailed aftercare brief before departure. A full year of post-op consultations across every discipline you received treatment in."))

    cards = ""
    for num, title, text in stages:
        cards += f"""
        <div class="journey-step">
            <div class="step-num">{num}</div>
            <div>
                <div class="step-title">{title}</div>
                <div class="step-text">{text}</div>
            </div>
        </div>
        """

    return f"""
    <div class="page">
        {page_mark()}
        <div class="eyebrow">Your journey</div>
        <h1 class="headline">One trip,<br><em>handled.</em></h1>
        <p class="lede muted">
            Multiple treatments require thoughtful sequencing. Here's how we coordinate
            your time in Istanbul to maximize comfort, recovery, and result.
        </p>
        <div class="journey-list">{cards}</div>
        {page_num(n, total)}
    </div>
    """


def quality_page(n, total):
    certs = [
        "Medical Center License — Ministry of Health, Republic of Türkiye",
        "International Health Tourism Authorization Certificate",
        "Group A Travel Agency License — Ministry of Culture and Tourism",
        "TÜRSAB alignment with UN Sustainable Development Goals (UNWTO)",
        "Data Protection Compliance — ISO 13485, ISO 14971, GDPR",
    ]
    cert_li = "".join(f"<li>{c}</li>" for c in certs)
    return f"""
    <div class="page">
        {page_mark()}
        <div class="eyebrow">Quality, in writing</div>
        <h1 class="headline">Trusted, audited,<br><em>certified.</em></h1>
        <p class="lede muted">
            European technique. Turkish hospitality. The same standards across every
            discipline we practice — documented and verifiable.
        </p>
        <ul class="cert-list">{cert_li}</ul>
        <div class="authority-block">
            <div class="authority-eyebrow">Certified by</div>
            <div class="authority-name">The Ministry of Health<br>of the Republic of Türkiye</div>
        </div>
        <div class="cert-icons">
            <div class="cert-icon"><div class="ring">EU</div><div class="name">EUIPO</div><div class="meta">EU Intellectual<br>Property</div></div>
            <div class="cert-icon"><div class="ring">TR</div><div class="name">TÜRSAB</div><div class="meta">Travel Agencies<br>Association</div></div>
            <div class="cert-icon"><div class="ring">ISO</div><div class="name">ISO 13485</div><div class="meta">Medical<br>Devices</div></div>
            <div class="cert-icon"><div class="ring">★</div><div class="name">NACo</div><div class="meta">Achievement<br>Award 2022</div></div>
            <div class="cert-icon"><div class="ring">+</div><div class="name">HRSA</div><div class="meta">Quality<br>Leader</div></div>
            <div class="cert-icon"><div class="ring">M</div><div class="name">MoH</div><div class="meta">Ministry of<br>Health, TR</div></div>
        </div>
        {page_num(n, total)}
    </div>
    """


def closing_page(plan, patient_name, proposal_id, expiry_date, n, total):
    has_name = patient_name and patient_name != "[Patient Name]"
    if has_name:
        first_name = patient_name.split()[0]
        greeting = f"Thank you for considering natural.clinic, {first_name}."
    else:
        greeting = "Thank you for considering natural.clinic."
    return f"""
    <div class="page">
        {page_mark()}
        <div class="eyebrow">Final step</div>
        <h1 class="headline">Ready when<br><em>you are.</em></h1>
        <p class="lede muted">
            {greeting} When you're ready, simply respond to this proposal.
            Your patient coordinator will arrange the entire schedule across all
            disciplines — surgical sequencing, hospital stays, hotel recovery, every detail.
        </p>
        <div class="cta-card">
            <div class="cta-eyebrow">Your patient coordinator</div>
            <h3>We'll take it from here.</h3>
            <div class="contact-grid">
                <div><div class="label">Email</div><div class="value">contact@natural.clinic</div></div>
                <div><div class="label">Phone &amp; WhatsApp</div><div class="value">+90 XXX XXX XX XX</div></div>
                <div><div class="label">Proposal Ref</div><div class="value">{proposal_id}</div></div>
                <div><div class="label">Valid until</div><div class="value">{expiry_date}</div></div>
            </div>
        </div>
        <div class="signature-area">
            <div><div class="sig">Patient name &amp; signature</div></div>
            <div><div class="sig">Date</div></div>
        </div>
        <div class="fineprint">
            This proposal is valid for 30 days from the date of issue. The quoted price
            covers the listed treatments across all disciplines and the accommodation
            specified. Additional procedures or upgrades identified during in-person
            examinations are quoted separately. A non-refundable deposit may be requested
            to confirm your booking. All treatments are subject to pre-operative health
            screening and final approval by each specialist team.
        </div>
        {page_num(n, total)}
    </div>
    """


def back_cover():
    return """
    <div class="back-cover">
        <div class="back-bg"></div>
        <div class="back-mark">
            <div class="word">natural</div>
            <div class="group">.clinic</div>
            <div class="tag">Designed in Istanbul</div>
        </div>
        <div class="brand-family-line">.clinic · .care · .academy · .suites · .dental</div>
        <div class="back-foot">
            <span>natural.clinic</span>
            <span>© Natural Clinic Group</span>
        </div>
    </div>
    """


# ==============================================================
# BUILD HTML & PDF
# ==============================================================
def build_html(plan, patient_name="[Patient Name]"):
    today = datetime.now()
    expiry_date = (today + timedelta(days=30)).strftime("%d %b %Y")
    proposal_id = f"NC-COMBO-{plan.id}-{today.strftime('%Y%m%d')}"

    pages = [
        ("hello", lambda n, t: hello_page(plan, n, t)),
        ("stats", lambda n, t: stats_page(n, t)),
        ("overview", lambda n, t: overview_page(plan, patient_name, proposal_id, expiry_date, n, t)),
    ]

    if plan.hair_package:
        pages.append(("hair", lambda n, t: hair_detail_page(plan, n, t)))
    if plan.dental_items:
        pages.append(("dental", lambda n, t: dental_detail_page(plan, n, t)))
    if plan.aesthetic_item_ids:
        pages.append(("aesthetic", lambda n, t: aesthetic_detail_page(plan, n, t)))

    pages.append(("journey", lambda n, t: journey_page(plan, n, t)))
    pages.append(("quality", lambda n, t: quality_page(n, t)))
    pages.append(("closing", lambda n, t: closing_page(plan, patient_name, proposal_id, expiry_date, n, t)))

    total = len(pages)
    inner = "".join(fn(i + 1, total) for i, (_, fn) in enumerate(pages))

    return f"""
    <!DOCTYPE html>
    <html><head><meta charset="utf-8"><title>natural.clinic — Combined Treatment Proposal</title></head>
    <body>
        {cover(plan, patient_name)}
        {inner}
        {back_cover()}
    </body>
    </html>
    """


def generate_pdf(plan, patient_name="[Patient Name]"):
    html = build_html(plan, patient_name)
    out = OUTPUT_DIR / plan.filename
    HTML(string=html).write_pdf(str(out), stylesheets=[CSS(string=CSS_STR)])
    print(f"✓ {out}")
    return out


# ==============================================================
# EXAMPLE PLANS
# ==============================================================
def build_example_plans():
    plans = []

    # 1. Hair + Aesthetic
    p1 = CombinedPlan(
        plan_id="HAIR-RHINO",
        filename="natural_clinic_combo_hair_rhinoplasty.pdf",
        title="Hair Restoration & Rhinoplasty",
        subtitle="A coordinated transformation",
    )
    p1.set_hair_package("E4002",
        summary="MaxDensity Complete — up to 7,000 grafts via Sapphire FUE / DHI, plus 3 nights accommodation.")
    p1.set_aesthetic(["E2101"],
        summary="Refined nasal aesthetic surgery — reshaping the bridge, tip, and nostrils for facial harmony.")
    p1.set_bundle_discount(5)
    plans.append(p1)

    # 2. Hair + Dental + Aesthetic (full transformation)
    p2 = CombinedPlan(
        plan_id="FULL-TRANSFORM",
        filename="natural_clinic_combo_full_transformation.pdf",
        title="Complete Transformation",
        subtitle="Hair, Smile & Aesthetic — one journey",
    )
    p2.set_hair_package("E4003",
        summary="MaxDensity Signature — flagship hair restoration with 3-night stay and Fibroblast skin renewal therapy included.")
    p2.add_dental_items(
        [("E1104", 16, "E-Max Crown / Veneer"),
         ("E1213", 1)],
        summary="Hollywood Smile — sixteen E-Max veneers across both jaws"
    )
    p2.set_aesthetic(["E2401", "E2304"], with_j_plasma=True,
        summary="Tummy tuck combined with four-zone liposuction and J Plasma skin tightening.")
    p2.set_bundle_discount(8)
    plans.append(p2)

    # 3. Dental + Aesthetic
    p3 = CombinedPlan(
        plan_id="SMILE-FACE",
        filename="natural_clinic_combo_smile_face.pdf",
        title="Smile & Face Refinement",
        subtitle="Dental aesthetics with facial harmony",
    )
    p3.add_dental_items(
        [("E1104", 8, "E-Max Crown / Veneer"),
         ("E1213", 1)],
        summary="Eight E-Max veneers across the upper smile line"
    )
    p3.set_aesthetic(["E2206", "E2203"],
        summary="Facelift combined with four-lid blepharoplasty for harmonized rejuvenation.")
    p3.set_bundle_discount(5)
    plans.append(p3)

    # 4. Hair + Dental
    p4 = CombinedPlan(
        plan_id="HAIR-SMILE",
        filename="natural_clinic_combo_hair_smile.pdf",
        title="Hair & Smile Refresh",
        subtitle="A confident look, refined together",
    )
    p4.set_hair_package("E4002",
        summary="MaxDensity Complete — Sapphire FUE / DHI hair restoration with 3 nights accommodation included.")
    p4.add_dental_items(
        [("E1102", 12, "Zirconia Crown — Upper Smile"),
         ("E1213", 1)],
        summary="Twelve zirconia crowns across the visible smile line"
    )
    p4.set_bundle_discount(5)
    plans.append(p4)

    return plans


def main(patient_name="[Patient Name]"):
    plans = build_example_plans()
    paths = []
    for plan in plans:
        paths.append(generate_pdf(plan, patient_name))
    print("\nDone.")
    return paths


if __name__ == "__main__":
    main(patient_name="[Patient Name]")
