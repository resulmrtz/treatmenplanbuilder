"""
natural.clinic — Dental Treatment Proposal Generator
Apple-level design language, mirroring the hair proposals.
Supports both pre-defined packages and custom treatment plans.
"""

from weasyprint import HTML, CSS
from pathlib import Path
from datetime import datetime, timedelta

import sys
sys.path.insert(0, '/home/claude/proposals')
from dental_catalog import (
    DENTAL_PACKAGES, SINGLE_IMPLANTS, IMPLANT_PROSTHESIS,
    CROWNS_VENEERS, PROCEDURES, ABUTMENTS, DENTAL_FREE_SERVICES,
    all_dental_items_flat,
)

OUTPUT_DIR = Path("/mnt/user-data/outputs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
CATALOG = all_dental_items_flat()


# ==============================================================
# CSS — Apple-level design language (same as hair proposal)
# ==============================================================
CSS_STR = r"""
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }

body {
    font-family: 'Helvetica Neue', 'Helvetica', 'Arial', sans-serif;
    color: #1d1d1f;
    font-size: 11pt;
    line-height: 1.5;
}

/* COVER */
.cover {
    width: 210mm; height: 297mm;
    background: #0a3a3a; color: #fff;
    position: relative; overflow: hidden;
    page-break-after: always;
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
    font-family: 'Georgia', 'Times New Roman', serif; font-style: italic;
    font-size: 110pt; font-weight: 400; letter-spacing: -3px;
    color: #fff; line-height: 0.9;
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
    margin-top: 4mm; font-size: 22pt; font-weight: 300;
    color: #fff; letter-spacing: -0.5px;
}
.cover-foot {
    position: absolute; bottom: 22mm; left: 22mm; right: 22mm;
    display: flex; justify-content: space-between;
    font-size: 8.5pt; letter-spacing: 2px; text-transform: uppercase;
    color: rgba(255,255,255,0.4); font-weight: 500;
}

/* PAGE */
.page {
    width: 210mm; min-height: 297mm; padding: 18mm 24mm 18mm 24mm;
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

/* TYPE */
.eyebrow {
    font-size: 9pt; letter-spacing: 5px; text-transform: uppercase;
    color: #c9a961; font-weight: 600; margin-bottom: 6mm;
}
.headline {
    font-size: 44pt; font-weight: 600; letter-spacing: -2px;
    line-height: 1; color: #1d1d1f; margin-bottom: 6mm;
}
.headline.smaller {
    font-size: 26pt; letter-spacing: -1.2px; margin-bottom: 3mm; line-height: 1.05;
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
    font-size: 56pt; font-weight: 300; letter-spacing: -2px;
    line-height: 1; color: #1d1d1f;
}
.hello-wrap .h-line em {
    font-family: 'Georgia', serif; font-style: italic;
    font-weight: 400; color: #0a3a3a;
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
    margin-top: 18mm; display: grid; grid-template-columns: 1fr 1fr 1fr;
    gap: 0; border-top: 0.5pt solid #d2d2d7;
}
.stat-cell {
    padding: 12mm 6mm 12mm 0; border-bottom: 0.5pt solid #d2d2d7;
}
.stat-cell + .stat-cell { padding-left: 8mm; border-left: 0.5pt solid #d2d2d7; }
.stat-num {
    font-size: 56pt; font-weight: 600; letter-spacing: -3px;
    line-height: 0.95; color: #0a3a3a;
}
.stat-num em {
    font-family: 'Georgia', serif; font-style: italic; font-weight: 400;
    font-size: 36pt; color: #c9a961;
}
.stat-caption {
    margin-top: 5mm; font-size: 10pt; color: #1d1d1f;
    font-weight: 600; text-transform: uppercase; letter-spacing: 2px;
}
.stat-detail { margin-top: 2mm; font-size: 10pt; color: #86868b; font-weight: 400; }

.press-row {
    margin-top: 22mm; padding-top: 14mm;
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

/* TESTIMONIAL */
.testimonial-q {
    font-family: 'Georgia', serif; font-style: italic;
    font-size: 28pt; font-weight: 400; line-height: 1.35;
    color: #1d1d1f; letter-spacing: -0.5px; max-width: 150mm; text-align: center;
}
.testimonial-mark {
    font-family: 'Georgia', serif; font-size: 60pt; color: #c9a961;
    line-height: 0.5; margin-bottom: 14mm;
}
.testimonial-attribution {
    margin-top: 14mm; display: flex; align-items: center; gap: 6mm;
}
.testimonial-stars { color: #c9a961; letter-spacing: 2px; font-size: 13pt; }
.testimonial-byline {
    font-size: 9pt; color: #86868b; letter-spacing: 3px;
    text-transform: uppercase; font-weight: 600;
}

/* TREATMENT DETAIL — items */
.items-list { margin-top: 1mm; }
.item-row {
    display: flex; align-items: flex-start;
    padding: 1.5mm 0; border-bottom: 0.5pt solid #d2d2d7;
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

/* category sub-headers between item groups */
.item-section-header {
    padding: 3mm 0 1.2mm;
    border-bottom: 1pt solid #1d1d1f;
    font-size: 8pt; letter-spacing: 2px; text-transform: uppercase;
    color: #86868b; font-weight: 600;
}
.item-section-header:first-child { padding-top: 0.5mm; }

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

/* compact services grid — used at the bottom of the treatment list */
.services-compact {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0 8mm;
    border-bottom: 0.5pt solid #d2d2d7;
    padding: 1mm 0 2mm;
}
.services-compact .svc {
    display: flex; justify-content: space-between; align-items: baseline;
    padding: 1.2mm 0;
    font-size: 9pt; color: #1d1d1f; line-height: 1.25;
    border-bottom: 0.5pt dotted #e5e7eb;
}
.services-compact .svc:nth-last-child(-n+2) { border-bottom: none; }
.services-compact .svc .s-name { color: #1d1d1f; font-weight: 400; }
.services-compact .svc .s-price {
    color: #86868b; font-variant-numeric: tabular-nums;
    margin-left: 4mm; white-space: nowrap; font-size: 8.5pt;
}

/* TOTALS */
.totals-bar {
    margin-top: 5mm; padding-top: 5mm;
    border-top: 1pt solid #1d1d1f; page-break-inside: avoid;
}
.totals-row { display: flex; justify-content: space-between; padding: 1.5mm 0; font-size: 10.5pt; }
.totals-row .label { color: #86868b; }
.totals-row .value { font-weight: 500; color: #1d1d1f; font-variant-numeric: tabular-nums; }
.totals-row.subtotal .value { color: #86868b; text-decoration: line-through; }
.totals-row.total {
    margin-top: 4mm; padding-top: 4mm; border-top: 0.5pt solid #d2d2d7;
}
.totals-row.total .label {
    font-size: 13pt; color: #1d1d1f; font-weight: 500; letter-spacing: -0.3px;
}
.totals-row.total .value {
    font-size: 22pt; font-weight: 600; color: #0a3a3a; letter-spacing: -1px;
}

/* INCLUDED LIST */
.included-list {
    margin-top: 4mm; columns: 2; column-gap: 14mm; column-rule: 0.5pt solid #d2d2d7;
}
.included-list .inc {
    break-inside: avoid; padding: 3mm 0; border-bottom: 0.5pt solid #d2d2d7;
    font-size: 11pt; color: #1d1d1f; font-weight: 400;
    display: flex; align-items: baseline;
}
.included-list .inc::before {
    content: ''; width: 4mm; height: 4mm; background: #c9a961;
    border-radius: 50%; margin-right: 4mm; flex-shrink: 0; transform: translateY(1mm);
}

/* TIMELINE — for two-visit treatments */
.timeline-grid {
    margin-top: 4mm; display: grid; grid-template-columns: 1fr 1fr; gap: 0;
    border-top: 0.5pt solid #d2d2d7;
}
.timeline-col { padding: 8mm 6mm 6mm 0; }
.timeline-col + .timeline-col { padding-left: 10mm; border-left: 0.5pt solid #d2d2d7; }
.timeline-col h3 {
    font-size: 9pt; letter-spacing: 3px; text-transform: uppercase;
    color: #c9a961; font-weight: 600; margin-bottom: 4mm;
}
.timeline-col .v-num {
    font-family: 'Georgia', serif; font-style: italic;
    font-size: 32pt; color: #0a3a3a; font-weight: 400; line-height: 1;
    letter-spacing: -1px; margin-bottom: 4mm;
}
.timeline-col .v-stay {
    font-size: 16pt; font-weight: 500; color: #1d1d1f;
    letter-spacing: -0.4px; margin-bottom: 4mm;
}
.timeline-col ul { list-style: none; padding: 0; }
.timeline-col li {
    padding: 2mm 0; padding-left: 6mm; position: relative;
    font-size: 10pt; color: #86868b; line-height: 1.5;
    border-bottom: 0.5pt dotted #e5e7eb;
}
.timeline-col li::before {
    content: '—'; position: absolute; left: 0; color: #c9a961;
}
.timeline-col li:last-child { border-bottom: none; }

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
    margin-top: 14mm; padding: 14mm 12mm;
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
    margin-top: 16mm; display: grid; grid-template-columns: 1fr 1fr; gap: 14mm;
}
.signature-area .sig {
    border-top: 0.5pt solid #1d1d1f; padding-top: 2mm;
    font-size: 8.5pt; letter-spacing: 2px; text-transform: uppercase;
    color: #86868b; font-weight: 600;
}

.fineprint {
    margin-top: 12mm; padding-top: 8mm; border-top: 0.5pt solid #d2d2d7;
    font-size: 8.5pt; color: #86868b; line-height: 1.6;
}

/* NOTE STRIP */
.note-strip {
    margin-top: 8mm; padding-top: 6mm;
    border-top: 0.5pt solid #d2d2d7;
    font-size: 9.5pt; color: #86868b; line-height: 1.55; max-width: 150mm;
}
.note-strip strong { color: #1d1d1f; font-weight: 600; }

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


# ==============================================================
# SHARED RENDERERS (cover, hello, stats, testimonial, journey, quality, closing, back)
# ==============================================================
def page_mark():
    return """<div class="page-mark"><em>natural</em><span class="suffix">.clinic</span></div>"""

def page_num(n, total):
    return f'<div class="page-num">{n:02d} — {total:02d}</div>'


def cover(plan, patient_name):
    return f"""
    <div class="cover">
        <div class="cover-bg"></div>
        <div class="cover-eyebrow">Dental Treatment Proposal</div>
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


def hello_page(n, total):
    return f"""
    <div class="page">
        {page_mark()}
        <div class="hello-wrap">
            <div class="h-line">A smile,<br><em>by design.</em></div>
            <div class="h-sub">
                Every detail of your dental treatment journey — from the first online
                consultation to your one-year follow-up — has been considered, refined,
                and prepared specifically for your visit.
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
            Fourteen years. Eighty countries. Tens of thousands of restorations.
            Each one prepared with the same attention to detail.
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


def testimonial_page(n, total):
    return f"""
    <div class="page">
        {page_mark()}
        <div class="hello-wrap">
            <div class="testimonial-mark">"</div>
            <div class="testimonial-q">
                I came to natural.clinic for full-mouth restoration. The care, the precision,
                and the result — they exceeded everything I'd hoped for.
            </div>
            <div class="testimonial-attribution">
                <span class="testimonial-stars">★★★★★</span>
                <span class="testimonial-byline">Verified Patient · Trustpilot</span>
            </div>
        </div>
        {page_num(n, total)}
    </div>
    """


def journey_page(n, total, two_visit=False):
    if two_visit:
        stages = [
            ("01", "Arrival", "We meet you at the airport. A private transfer takes you to your hotel — quietly, comfortably, on your schedule."),
            ("02", "Consultation & X-Ray", "Comprehensive examination, panoramic X-ray, and your final treatment plan reviewed in detail."),
            ("03", "First Visit Treatment", "Surgery, extractions, and immediate temporary teeth where applicable. You leave Istanbul smiling."),
            ("04", "Healing at Home", "3–6 months of osseointegration and healing back home, supported by remote check-ins from our team."),
            ("05", "Second Visit", "Return to Istanbul for measurements, fittings, and placement of your final permanent restoration."),
            ("06", "Follow-up", "A full year of post-op consultations. We stay with you through every stage of your new smile."),
        ]
    else:
        stages = [
            ("01", "Arrival", "We meet you at the airport. A private transfer takes you to your hotel — quietly, comfortably, on your schedule."),
            ("02", "Settle in", "Your hotel sanctuary, just minutes from the clinic. Designed for restful days between appointments."),
            ("03", "Consultation & X-Ray", "Comprehensive examination, panoramic X-ray, and your final treatment plan tailored to your case."),
            ("04", "Treatment", "Performed under gentle local anaesthesia. Calm environment, meticulous detail, expert hands."),
            ("05", "Final Fitting", "Precise fitting and adjustments of your final restoration before you leave Istanbul."),
            ("06", "Follow-up", "A full year of post-op consultations. We stay with you for every milestone."),
        ]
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
        <h1 class="headline">Six steps,<br><em>handled.</em></h1>
        <p class="lede muted">
            From the moment you land to the moment you see your final result — every stage
            of the experience has been considered, prepared, and is in safe hands.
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
            European materials. Turkish hospitality. The same standards you'd expect from
            a hospital anywhere in the world — documented and verifiable.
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
            Your patient coordinator will arrange travel dates, finalize hotel
            selection, and prepare every detail for your arrival.
        </p>
        <div class="cta-card">
            <div class="cta-eyebrow">Your patient coordinator</div>
            <h3>We'll take it from here.</h3>
            <div class="contact-grid">
                <div><div class="label">Email</div><div class="value">dental@natural.clinic</div></div>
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
            covers all services listed in your treatment plan. Additional procedures identified
            during your in-person examination are quoted separately. A non-refundable deposit
            may be requested to confirm your booking date. All treatments are subject to
            pre-operative health screening and final approval by our medical team.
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
# DENTAL-SPECIFIC PAGES
# ==============================================================

def treatment_page(plan, patient_name, proposal_id, expiry_date, n, total):
    """Render the 'Your Treatment' page with itemized list."""
    items_html = ""
    in_services = False
    services_buffer = []

    def flush_services():
        nonlocal items_html, services_buffer
        if not services_buffer:
            return
        svc_html = ""
        for svc in services_buffer:
            price_str = f"€{svc['unit_price']:,}" if svc["unit_price"] > 0 else "Included"
            svc_html += (
                f'<div class="svc">'
                f'<span class="s-name">{svc["name"]}</span>'
                f'<span class="s-price">{price_str}</span>'
                f'</div>'
            )
        items_html += f'<div class="services-compact">{svc_html}</div>'
        services_buffer = []

    for it in plan["items"]:
        if it.get("section"):
            flush_services()
            section_name = it["section"]
            in_services = section_name.lower() == "included services"
            items_html += f'<div class="item-section-header">{section_name}</div>'
            continue

        if in_services:
            services_buffer.append(it)
            continue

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

    # flush any remaining services at end
    flush_services()

    # total math — sum unit_price × qty for non-section rows
    subtotal = sum(it["unit_price"] * it["qty"]
                   for it in plan["items"] if not it.get("section"))
    discount = subtotal - plan["price"]

    plan_title = plan['title']
    plan_qualifier = plan.get('subtitle', '')

    return f"""
    <div class="page">
        {page_mark()}

        <div class="eyebrow" style="margin-bottom: 4mm;">Your Treatment</div>
        <h1 class="headline smaller">{plan_title}<br><em>{plan_qualifier}</em></h1>

        <div style="display:flex; justify-content:space-between; padding:3mm 0; border-top:0.5pt solid #d2d2d7; border-bottom:0.5pt solid #d2d2d7; margin-bottom: 3mm; font-size: 8.5pt;">
            <div><span style="color:#86868b; letter-spacing:1.5px; text-transform:uppercase; font-weight:600;">Prepared for</span> &nbsp; <span style="color:#1d1d1f; font-weight:500;">{patient_name}</span></div>
            <div><span style="color:#86868b; letter-spacing:1.5px; text-transform:uppercase; font-weight:600;">Ref</span> &nbsp; <span style="color:#1d1d1f; font-weight:500;">{proposal_id}</span></div>
            <div><span style="color:#86868b; letter-spacing:1.5px; text-transform:uppercase; font-weight:600;">Valid until</span> &nbsp; <span style="color:#1d1d1f; font-weight:500;">{expiry_date}</span></div>
        </div>

        <div class="items-header">
            <span class="h-name">Item</span>
            <span class="h-qty">Qty</span>
            <span class="h-price">Unit Price</span>
        </div>

        <div class="items-list">
            {items_html}
        </div>

        <div class="totals-bar">
            <div class="totals-row subtotal">
                <span class="label">Items at standard pricing</span>
                <span class="value">€{subtotal:,}</span>
            </div>
            <div class="totals-row">
                <span class="label">Package savings</span>
                <span class="value">−€{discount:,}</span>
            </div>
            <div class="totals-row total">
                <span class="label">Total</span>
                <span class="value">€{plan['price']:,}</span>
            </div>
        </div>

        {page_num(n, total)}
    </div>
    """


def included_page(plan, n, total):
    """Render 'What's Included' page — services covered with the plan."""
    services = plan.get("included_services", [
        "Online Consultation", "Airport Pick-Up", "VIP Transfer",
        "Local Anesthesia", "Doctor Examination", "Panoramic X-Ray",
        "Translation Service", "Warranty Certificate",
        "1 Year Post-Op Follow-Up",
    ])
    items_html = "".join(f'<div class="inc">{s}</div>' for s in services)

    return f"""
    <div class="page">
        {page_mark()}
        <div class="eyebrow">What's included</div>
        <h1 class="headline">Everything,<br><em>thought through.</em></h1>
        <p class="lede muted">
            Every service below is included in your €{plan['price']:,} treatment plan —
            no hidden fees, no surprises, just the care you'd expect.
        </p>
        <div class="included-list">{items_html}</div>
        {page_num(n, total)}
    </div>
    """


def timeline_page(plan, n, total):
    """Render two-visit timeline page (only for All-on-X / Full-Mouth treatments)."""
    return f"""
    <div class="page">
        {page_mark()}
        <div class="eyebrow">Your timeline</div>
        <h1 class="headline">Two visits,<br><em>one new smile.</em></h1>
        <p class="lede muted">
            Implant treatments require two trips to Istanbul — separated by 3–6 months
            of healing at home. Both visits are fully managed by our team.
        </p>
        <div class="timeline-grid">
            <div class="timeline-col">
                <h3>First Visit</h3>
                <div class="v-num">01</div>
                <div class="v-stay">4 Nights in Istanbul</div>
                <ul>
                    <li>Comprehensive examination &amp; X-ray</li>
                    <li>Extractions where required</li>
                    <li>Implant surgery under local anaesthesia</li>
                    <li>Immediate temporary prosthesis (where applicable)</li>
                    <li>Detailed post-op care instructions</li>
                </ul>
            </div>
            <div class="timeline-col">
                <h3>Second Visit</h3>
                <div class="v-num">02</div>
                <div class="v-stay">6–7 Nights in Istanbul</div>
                <ul>
                    <li>Healing review &amp; X-ray confirmation</li>
                    <li>Digital impressions for final prosthesis</li>
                    <li>Multiple fittings &amp; aesthetic adjustments</li>
                    <li>Placement of permanent zirconium bridge</li>
                    <li>Final review &amp; aftercare briefing</li>
                </ul>
            </div>
        </div>
        <div class="note-strip">
            <strong>Between visits.</strong> 3–6 months of osseointegration at home, supported
            by remote check-ins from our team. We coordinate both trips end-to-end —
            flights, transfers, and accommodation.
        </div>
        {page_num(n, total)}
    </div>
    """


# ==============================================================
# CUSTOM PLAN BUILDER
# Build a treatment plan from catalog item IDs, mixing categories.
# ==============================================================

# Short, proposal-friendly descriptions for items used in custom plans.
# These override the longer Excel descriptions for cleaner in-document copy.
SHORT_DESCRIPTIONS = {
    # Single implants
    "E1002": "Reliable Swiss-engineered titanium implant. Predictable osseointegration.",
    "E1003": "Refined Korean implant — strong clinical track record.",
    "E1004": "American-engineered titanium implant for fast osseointegration.",
    "E1005": "German precision under the Straumann umbrella.",
    "E1007": "World-renowned Nobel Biocare — gold standard for complex cases.",
    "E1006": "Premium Straumann SLActive — accelerated healing, demanding cases.",
    "E1008": "Long-format zygomatic implant for severe upper-jaw bone loss.",
    "E1009": "Straumann zygomatic system for severe maxillary atrophy.",
    # Crowns
    "E1101": "Hand-sculpted composite resin, single visit completion.",
    "E1102": "Advanced zirconia — natural aesthetics with extreme strength.",
    "E1104": "Lithium disilicate ceramic with exceptional translucency.",
    "E1105": "Ultra-thin no-prep veneer, conservative and reversible.",
    # Procedures
    "E1201": "Surgical removal of a sizeable jaw-bone cyst.",
    "E1202": "Conservative removal of a small jaw-bone cyst.",
    "E1203": "Bone augmentation with the patient's own graft material.",
    "E1204": "Bone augmentation with premium ready-graft material.",
    "E1205": "Localized bone grafting to support implant placement.",
    "E1206": "Sinus floor elevation for upper-jaw implant placement.",
    "E1207": "Minimally-invasive sinus lift through the implant socket.",
    "E1208": "Careful removal of a failed or compromised implant.",
    "E1209": "Surgical removal of a wisdom tooth, including impacted cases.",
    "E1210": "Surgical removal of a complex or fractured tooth.",
    "E1211": "Routine extraction of a non-surgical case.",
    "E1212": "Custom retainer worn at night for alignment maintenance.",
    "E1213": "In-clinic whitening session, single visit.",
    "E1214": "Professional plaque, tartar, and stain removal.",
    "E1215": "Re-treatment of a previously root-canal-treated tooth.",
    "E1216": "Removal of infected pulp and sealing of the canal.",
    "E1217": "Tooth-coloured composite restoration matched to your shade.",
    "E1218": "Routine composite restoration for decay or minor damage.",
    "E1219": "Botox injections to relax jaw muscles and reduce grinding.",
    "E1220": "Clear aligner orthodontics for both arches.",
    "E1221": "Tooth-coloured ceramic brackets — discreet alternative to metal.",
    "E1222": "Reliable, time-tested orthodontic alignment correction.",
    "E1223": "Professional removal and finishing post-orthodontics.",
    "E1224": "Comprehensive 2D imaging of your jaws — diagnostic essential.",
    "E1225": "Surgical reshaping of the gum line around a single tooth.",
    "E1226": "Surgical reshaping of bone for prosthetic preparation.",
    "E1227": "Deep cleaning under the gum line to treat periodontal disease.",
    "E1228": "Reinforcing post for a root-canal-treated tooth.",
    "E1229": "Specialised maxillary sinus preparation for advanced implant work.",
    "E1235": "Surgery to address infection at the root tip.",
    "E1236": "Substantial bone augmentation using a block graft.",
    # Abutments / accessories
    "E1024": "Custom titanium bar for maximum prosthesis stability.",
    "E1025": "Multi-unit abutment for full-arch Straumann prostheses.",
    "E1026": "Multi-unit abutment for Straumann Medentika prostheses.",
    "E1027": "Multi-unit abutment for Nobel Biocare prostheses.",
    "E1028": "Multi-unit abutment for Hiossen prostheses.",
    "E1029": "Multi-unit abutment for Osstem prostheses.",
    "E1030": "Multi-unit abutment for Swiss implant prostheses.",
    "E1106": "Immediate temporary crown during the healing phase.",
    "E1107": "Immediate PMMA prosthesis worn during osseointegration.",
    "E1109": "Custom occlusal guard for nighttime grinding protection.",
    "E1110": "Traditional removable denture — single jaw, custom-made.",
    "E1111": "Full set of upper and lower acrylic dentures.",
    "E1112": "Decorative diamond bonded to the tooth surface.",
}


def custom_plan(plan_id, filename, title, subtitle, item_specs,
                price=None, two_visit=False, discount_pct=None,
                included_services=True):
    """
    Build a custom dental treatment plan.

    item_specs: list of (catalog_id, qty) tuples or
                {"section": "..."}, or
                {"name": "...", "desc": "...", "qty": N, "unit_price": N, "featured": bool}

    price: explicit final price. If None, computed as subtotal × (1 - discount_pct/100)
           or equal to subtotal if no discount.
    """
    items = []

    for spec in item_specs:
        if isinstance(spec, dict):
            # already a full item or a section
            items.append(spec)
        else:
            # tuple — (catalog_id, qty) or (catalog_id, qty, override_name)
            cat_id = spec[0]
            qty = spec[1] if len(spec) > 1 else 1
            override_name = spec[2] if len(spec) > 2 else None

            cat_item = CATALOG.get(cat_id, {})
            name = override_name or cat_item.get("name", cat_id)
            desc = SHORT_DESCRIPTIONS.get(cat_id, "")
            price_eur = cat_item.get("price_eur", 0) or 0

            items.append({
                "name": name,
                "desc": desc,
                "qty": qty,
                "unit_price": price_eur,
                "featured": False,
            })

    # add included services section if requested
    if included_services:
        items.append({"section": "Included Services"})
        items.extend(included_service_items())

    # compute subtotal
    subtotal = sum(it["unit_price"] * it["qty"]
                   for it in items if not it.get("section"))

    if price is None:
        if discount_pct:
            price = round(subtotal * (1 - discount_pct / 100))
        else:
            price = subtotal

    return {
        "id": plan_id,
        "filename": filename,
        "title": title,
        "subtitle": subtitle,
        "price": price,
        "two_visit": two_visit,
        "items": items,
    }


# ==============================================================
# TREATMENT PLANS
# ==============================================================

# Helper: included services as items for the treatment table
def included_service_items():
    """Returns service entries to embed under 'Included Services' section in the table."""
    return [
        {"name": "Doctor Examination", "desc": "In-person dental examination on your first visit.", "qty": 1, "unit_price": 100},
        {"name": "Panoramic X-Ray", "desc": "Full-mouth diagnostic imaging.", "qty": 1, "unit_price": 150},
        {"name": "Online Consultation", "desc": "Pre-arrival consultation with our dental coordinator.", "qty": 1, "unit_price": 100},
        {"name": "Airport Pick-Up & VIP Transfer", "desc": "Private transfers throughout your visit.", "qty": 1, "unit_price": 150},
        {"name": "Local Anesthesia", "desc": "All procedures under modern, gentle local anaesthesia.", "qty": 1, "unit_price": 250},
        {"name": "Translation Service", "desc": "Translation in your language across every step.", "qty": 1, "unit_price": 100},
        {"name": "Warranty Certificate", "desc": "Written warranty on all implants and crowns.", "qty": 1, "unit_price": 100},
        {"name": "1 Year Post-Op Follow-Up", "desc": "Structured follow-ups across the first year.", "qty": 1, "unit_price": 150},
    ]


PLANS = [
    # ----------------------------------------------------------
    # 1. HOLLYWOOD SMILE — 16 E-Max veneers
    # ----------------------------------------------------------
    {
        "id": "DENT-HS",
        "filename": "natural_clinic_dental_hollywood_smile.pdf",
        "title": "Hollywood Smile",
        "subtitle": "E-Max Veneers, Two Jaws",
        "price": 3200,
        "two_visit": False,
        "items": [
            {"section": "Aesthetic Restoration"},
            {"name": "E-Max Crown / Veneer",
             "desc": "Premium lithium disilicate ceramic for unmatched translucency and natural light behaviour.",
             "qty": 16, "unit_price": 200},
            {"name": "Digital Smile Design",
             "desc": "Custom 3D smile design and approval before any preparation begins.",
             "qty": 1, "unit_price": 0},
            {"name": "Professional Whitening",
             "desc": "Pre-treatment whitening of remaining natural teeth for shade matching.",
             "qty": 1, "unit_price": 160, "featured": True},

            {"section": "Included Services"},
            *included_service_items(),
        ],
    },

    # ----------------------------------------------------------
    # 2. ALL-ON-4 (Swiss) — Single Jaw
    # ----------------------------------------------------------
    {
        "id": "DENT-AO4",
        "filename": "natural_clinic_dental_all_on_4.pdf",
        "title": "All-on-4 Restoration",
        "subtitle": "Full-Arch Implant Bridge",
        "price": 3250,
        "two_visit": True,
        "items": [
            {"section": "Implant & Prosthesis"},
            {"name": "Swiss · All-on-4 · Single Jaw",
             "desc": "Four Swiss implants supporting a fixed full-arch prosthesis.",
             "qty": 1, "unit_price": 3250},
            {"name": "PMMA Temporary Prosthesis",
             "desc": "Immediate temporary teeth worn during the 3–6 month healing phase.",
             "qty": 1, "unit_price": 120, "featured": True},
            {"name": "Multi-Unit Abutments — Swiss",
             "desc": "Four abutments connecting implants to the final prosthesis.",
             "qty": 4, "unit_price": 40, "featured": True},

            {"section": "Included Services"},
            *included_service_items(),
        ],
    },

    # ----------------------------------------------------------
    # 3. FULL-MOUTH RECONSTRUCTION (All-on-4 Both Jaws)
    # ----------------------------------------------------------
    {
        "id": "DENT-FULL",
        "filename": "natural_clinic_dental_full_mouth.pdf",
        "title": "Full-Mouth Reconstruction",
        "subtitle": "All-on-4, Both Jaws",
        "price": 6200,
        "two_visit": True,
        "items": [
            {"section": "Upper Jaw"},
            {"name": "Swiss · All-on-4 · Upper Jaw",
             "desc": "Four Swiss implants supporting a fixed full-arch prosthesis.",
             "qty": 1, "unit_price": 3250},
            {"name": "PMMA Temporary — Upper",
             "desc": "Immediate temporary teeth during osseointegration.",
             "qty": 1, "unit_price": 120, "featured": True},

            {"section": "Lower Jaw"},
            {"name": "Swiss · All-on-4 · Lower Jaw",
             "desc": "Four Swiss implants supporting a fixed full-arch prosthesis.",
             "qty": 1, "unit_price": 3250},
            {"name": "PMMA Temporary — Lower",
             "desc": "Immediate temporary teeth during osseointegration.",
             "qty": 1, "unit_price": 120, "featured": True},

            {"section": "Prosthetic Components"},
            {"name": "Multi-Unit Abutments — Swiss",
             "desc": "Eight abutments (four per jaw) connecting implants to bridges.",
             "qty": 8, "unit_price": 40, "featured": True},

            {"section": "Included Services"},
            *included_service_items(),
        ],
    },

    # ----------------------------------------------------------
    # 4. ALL-ON-6 (Swiss) — Premium Single Jaw
    # ----------------------------------------------------------
    {
        "id": "DENT-AO6",
        "filename": "natural_clinic_dental_all_on_6.pdf",
        "title": "All-on-6 Restoration",
        "subtitle": "Premium Full-Arch Bridge",
        "price": 3700,
        "two_visit": True,
        "items": [
            {"section": "Implant & Prosthesis"},
            {"name": "Swiss · All-on-6 · Single Jaw",
             "desc": "Six Swiss implants for maximum stability and bite distribution.",
             "qty": 1, "unit_price": 3700},
            {"name": "PMMA Temporary Prosthesis",
             "desc": "Immediate temporary teeth worn during the 3–6 month healing phase.",
             "qty": 1, "unit_price": 120, "featured": True},
            {"name": "Multi-Unit Abutments — Swiss",
             "desc": "Six abutments connecting implants to the final prosthesis.",
             "qty": 6, "unit_price": 40, "featured": True},

            {"section": "Why Six Implants"},
            {"name": "Maximum bite distribution",
             "desc": "Six load points across the arch — the most stable foundation we offer.",
             "qty": 1, "unit_price": 0},
            {"name": "Suited for adequate bone volume",
             "desc": "Recommended when CT analysis confirms sufficient native bone.",
             "qty": 1, "unit_price": 0},

            {"section": "Included Services"},
            *included_service_items(),
        ],
    },

    # ----------------------------------------------------------
    # 5. ZYGOMA — for severe upper-jaw bone loss
    # ----------------------------------------------------------
    {
        "id": "DENT-ZYG",
        "filename": "natural_clinic_dental_zygoma.pdf",
        "title": "Zygoma Restoration",
        "subtitle": "For Severe Bone Loss",
        "price": 10800,
        "two_visit": True,
        "items": [
            {"section": "Implant & Prosthesis"},
            {"name": "Zygoma Straumann · 4 Implants + 12 Zirconium Crowns",
             "desc": "Four Straumann zygomatic implants anchored in the cheekbone, supporting twelve zirconium crowns.",
             "qty": 1, "unit_price": 10800},

            {"section": "Why Zygoma"},
            {"name": "When conventional implants are not possible",
             "desc": "Specialist solution for patients with severe maxillary bone loss who would otherwise require extensive grafting.",
             "qty": 1, "unit_price": 0},
            {"name": "Fixed teeth without bone grafting",
             "desc": "Avoids long, multi-stage grafting procedures — most patients leave Istanbul with teeth.",
             "qty": 1, "unit_price": 0},
            {"name": "Long-term clinical success",
             "desc": "Decades of evidence supporting zygomatic implant longevity in complex cases.",
             "qty": 1, "unit_price": 0},

            {"section": "Included Services"},
            *included_service_items(),
        ],
    },

    # ----------------------------------------------------------
    # 6. SINGLE IMPLANT RESTORATION — extraction → implant → crown
    # Built using the custom plan helper
    # ----------------------------------------------------------
    custom_plan(
        plan_id="DENT-SIR",
        filename="natural_clinic_dental_single_implant.pdf",
        title="Single Implant Restoration",
        subtitle="Extraction, Implant & Crown",
        two_visit=True,
        item_specs=[
            {"section": "Procedure"},
            ("E1211", 1),  # Standard extraction
            ("E1205", 1),  # Bone graft
            ("E1003", 1),  # Osstem implant
            ("E1106", 1),  # Temporary crown
            {"section": "Final Restoration"},
            ("E1102", 1),  # Zirconia crown
        ],
        price=900,  # bundled price
    ),

    # ----------------------------------------------------------
    # 7. EXAMPLE CUSTOM TREATMENT PLAN — patient-specific case
    # 3 extractions + 4 Swiss implants + 12 zirconia crowns
    # ----------------------------------------------------------
    custom_plan(
        plan_id="DENT-CUS",
        filename="natural_clinic_dental_custom_example.pdf",
        title="Personalized Treatment Plan",
        subtitle="Extractions, Implants & Crowns",
        two_visit=True,
        item_specs=[
            {"section": "Surgical Phase"},
            ("E1210", 3),  # 3 surgical extractions
            ("E1205", 2),  # 2 bone grafts
            ("E1003", 4),  # 4 Osstem implants
            ("E1207", 1),  # Closed sinus lift
            {"section": "Restorative Phase"},
            ("E1102", 12),  # 12 zirconia crowns
            ("E1106", 1),  # Temporary crowns
        ],
        discount_pct=15,  # 15% bundled discount
    ),
]


# ==============================================================
# BUILD HTML
# ==============================================================
def build_html(plan, patient_name="[Patient Name]"):
    today = datetime.now()
    expiry_date = (today + timedelta(days=30)).strftime("%d %b %Y")
    proposal_id = f"NC-D-{plan['id']}-{today.strftime('%Y%m%d')}"

    pages = []
    pages.append(("hello", lambda n, t: hello_page(n, t)))
    pages.append(("stats", lambda n, t: stats_page(n, t)))
    pages.append(("testimonial", lambda n, t: testimonial_page(n, t)))
    pages.append(("treatment", lambda n, t: treatment_page(plan, patient_name, proposal_id, expiry_date, n, t)))
    pages.append(("included", lambda n, t: included_page(plan, n, t)))
    if plan.get("two_visit"):
        pages.append(("timeline", lambda n, t: timeline_page(plan, n, t)))
    pages.append(("journey", lambda n, t: journey_page(n, t, two_visit=plan.get("two_visit", False))))
    pages.append(("quality", lambda n, t: quality_page(n, t)))
    pages.append(("closing", lambda n, t: closing_page(plan, patient_name, proposal_id, expiry_date, n, t)))

    total = len(pages)
    inner = "".join(fn(i + 1, total) for i, (_, fn) in enumerate(pages))

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>natural.clinic — Dental Treatment Proposal</title>
    </head>
    <body>
        {cover(plan, patient_name)}
        {inner}
        {back_cover()}
    </body>
    </html>
    """


def generate_pdf(plan, patient_name="[Patient Name]"):
    html = build_html(plan, patient_name)
    out = OUTPUT_DIR / plan["filename"]
    HTML(string=html).write_pdf(str(out), stylesheets=[CSS(string=CSS_STR)])
    print(f"✓ {out}")
    return out


def main(patient_name="[Patient Name]"):
    paths = []
    for plan in PLANS:
        paths.append(generate_pdf(plan, patient_name))
    print("\nDone.")
    return paths


if __name__ == "__main__":
    main(patient_name="[Patient Name]")
