"""
natural.clinic — Aesthetic Treatment Proposal Generator
Apple-level design language. Supports single procedures, combinations,
and J Plasma add-ons with the proper pricing rules.
"""

from weasyprint import HTML, CSS
from pathlib import Path
from datetime import datetime, timedelta

import sys
sys.path.insert(0, '/home/claude/proposals')
from aesthetic_catalog import (
    BREAST, RHINOPLASTY, FACE,
    LIPOSUCTION_CLASSIC, LIPOSUCTION_VASER,
    BODY_OTHER, TUMMY_BBL, BODY_LIFT, INTIMATE, SPECIAL,
    J_PLASMA, ACCOMMODATION_RATE, COMBINED_STAY_NIGHTS,
    all_aesthetic_items_flat, price_combination,
)

OUTPUT_DIR = Path("/mnt/user-data/outputs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
CATALOG = all_aesthetic_items_flat()


# ==============================================================
# CSS — same Apple-level design language
# ==============================================================
CSS_STR = r"""
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }

body {
    font-family: 'Helvetica Neue', 'Helvetica', 'Arial', sans-serif;
    color: #1d1d1f; font-size: 11pt; line-height: 1.5;
}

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
    margin-top: 18mm; display: grid; grid-template-columns: 1fr 1fr 1fr;
    gap: 0; border-top: 0.5pt solid #d2d2d7;
}
.stat-cell {
    padding: 12mm 6mm 12mm 0; border-bottom: 0.5pt solid #d2d2d7;
}
.stat-cell + .stat-cell { padding-left: 8mm; border-left: 0.5pt solid #d2d2d7; }
.stat-num {
    font-size: 56pt; font-weight: 600; letter-spacing: -3px; line-height: 0.95; color: #0a3a3a;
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

/* TREATMENT — procedure rows */
.proc-list { margin-top: 4mm; }
.proc-row {
    display: flex; align-items: flex-start;
    padding: 4mm 0; border-bottom: 0.5pt solid #d2d2d7;
    gap: 6mm; page-break-inside: avoid;
}
.proc-row .p-name-col { flex: 1; min-width: 0; }
.proc-row .p-name {
    font-size: 11.5pt; color: #1d1d1f; font-weight: 600; line-height: 1.25;
    letter-spacing: -0.2px;
}
.proc-row .p-desc {
    font-size: 8.5pt; color: #86868b; line-height: 1.4;
    margin-top: 1mm; font-weight: 400; max-width: 130mm;
}
.proc-row .p-meta {
    font-size: 8pt; color: #86868b; margin-top: 2mm;
    letter-spacing: 1px; text-transform: uppercase; font-weight: 500;
}
.proc-row .p-price-col {
    text-align: right; min-width: 36mm; padding-top: 1mm;
}
.proc-row .p-base {
    font-size: 9pt; color: #86868b; text-decoration: line-through;
    font-variant-numeric: tabular-nums; line-height: 1;
}
.proc-row .p-applied {
    font-size: 13pt; color: #1d1d1f; font-weight: 600;
    font-variant-numeric: tabular-nums; line-height: 1;
    margin-top: 2mm; letter-spacing: -0.3px;
}
.proc-row .p-rule {
    font-size: 7.5pt; color: #c9a961; margin-top: 1mm;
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

/* PRICING-RULES BANNER */
.rules-banner {
    margin: 6mm 0 6mm; padding: 5mm 6mm;
    background: #f5f5f7; border-radius: 3mm;
    font-size: 9pt; line-height: 1.55; color: #1d1d1f;
}
.rules-banner strong {
    color: #0a3a3a; font-weight: 600;
}
.rules-banner .rule-item {
    display: flex; gap: 4mm; padding: 1mm 0;
}
.rules-banner .rule-num {
    font-family: 'Georgia', serif; font-style: italic;
    color: #c9a961; font-weight: 400; min-width: 5mm;
}

/* TOTALS */
.totals-bar {
    margin-top: 5mm; padding-top: 5mm;
    border-top: 1pt solid #1d1d1f; page-break-inside: avoid;
}
.totals-row { display: flex; justify-content: space-between; padding: 1.5mm 0; font-size: 10.5pt; }
.totals-row .label { color: #86868b; }
.totals-row .value { font-weight: 500; color: #1d1d1f; font-variant-numeric: tabular-nums; }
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

/* ACCOMMODATION CARD */
.accommodation-card {
    margin-top: 6mm;
    padding: 6mm 8mm;
    background: #f5f5f7; border-radius: 3mm;
    display: flex; align-items: center; gap: 8mm;
}
.accommodation-card .acc-eyebrow {
    font-size: 8pt; letter-spacing: 2.5px; text-transform: uppercase;
    color: #c9a961; font-weight: 600; margin-bottom: 2mm;
}
.accommodation-card .acc-value {
    font-size: 18pt; color: #1d1d1f; font-weight: 500;
    letter-spacing: -0.5px;
}
.accommodation-card .acc-value em {
    font-family: 'Georgia', serif; font-style: italic;
    color: #0a3a3a; font-weight: 400;
}
.accommodation-card .acc-detail {
    font-size: 9pt; color: #86868b; margin-top: 1mm;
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


def page_mark():
    return """<div class="page-mark"><em>natural</em><span class="suffix">.clinic</span></div>"""

def page_num(n, total):
    return f'<div class="page-num">{n:02d} — {total:02d}</div>'


# ==============================================================
# SHARED PAGES
# ==============================================================
def cover(plan, patient_name):
    return f"""
    <div class="cover">
        <div class="cover-bg"></div>
        <div class="cover-eyebrow">Aesthetic Treatment Proposal</div>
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
            <div class="h-line">A transformation,<br><em>refined.</em></div>
            <div class="h-sub">
                Every detail of your aesthetic surgery journey — from the first consultation
                to your final follow-up — has been considered, refined, and prepared
                specifically for you.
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
            Fourteen years. Eighty countries. Tens of thousands of refined transformations.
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
                The team at natural.clinic took such genuine care of me — every detail,
                every check-in, every quiet reassurance. The result, of course, was beautiful.
            </div>
            <div class="testimonial-attribution">
                <span class="testimonial-stars">★★★★★</span>
                <span class="testimonial-byline">Verified Patient · Trustpilot</span>
            </div>
        </div>
        {page_num(n, total)}
    </div>
    """


# ==============================================================
# AESTHETIC-SPECIFIC PAGES
# ==============================================================

def treatment_page(plan, patient_name, proposal_id, expiry_date, n, total):
    """Render the 'Your Treatment' page with combination pricing breakdown."""
    pricing = plan["pricing"]
    is_combo = pricing["is_combination"]

    # Title and subtitle
    title = plan.get("title")
    subtitle = plan.get("subtitle", "")
    if not title:
        if is_combo:
            title = "Combination Procedure"
            subtitle = f"{len([b for b in pricing['breakdown'] if b['id'] != J_PLASMA['id']])} procedures, refined together"
        else:
            primary = pricing["breakdown"][0]
            cat_item = CATALOG.get(primary["id"], {})
            title = primary["name"]
            subtitle = "Single procedure"

    # Render rows
    rows_html = ""
    for i, b in enumerate(pricing["breakdown"]):
        cat_item = CATALOG.get(b["id"], {})
        desc = cat_item.get("description", "")
        # Use first sentence for compactness
        short_desc = desc.split('.')[0] + '.' if desc else ''

        is_primary = i == 0 and is_combo and b["id"] != J_PLASMA["id"]
        is_jp = b["id"] == J_PLASMA["id"]

        cls = ""
        if is_primary:
            cls = " primary"
        elif is_jp:
            cls = " j-plasma"

        # Price display
        if is_jp:
            price_html = (
                f'<div class="p-applied">€{b["applied"]:,}</div>'
                f'<div class="p-rule">Always full</div>'
            )
            badge = ' <span class="badge">J Plasma</span>'
        elif is_combo and not is_primary:
            price_html = (
                f'<div class="p-base">€{b["base"]:,}</div>'
                f'<div class="p-applied">€{b["applied"]:,}</div>'
                f'<div class="p-rule">−50% combination</div>'
            )
            badge = ''
        elif is_primary:
            price_html = (
                f'<div class="p-applied">€{b["applied"]:,}</div>'
                f'<div class="p-rule">Primary · full</div>'
            )
            badge = ''
        else:
            # single procedure
            price_html = f'<div class="p-applied">€{b["applied"]:,}</div>'
            badge = ''

        # Meta line: stay + hospital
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

    # Pricing rules banner — only shown for combinations
    rules_banner = ""
    if is_combo:
        rules_banner = f"""
        <div class="rules-banner">
            <div class="rule-item">
                <span class="rule-num">01</span>
                <span><strong>Highest-priced procedure</strong> charged at full price.</span>
            </div>
            <div class="rule-item">
                <span class="rule-num">02</span>
                <span><strong>All other procedures</strong> at 50% of base price — combination saving applied automatically.</span>
            </div>
            <div class="rule-item">
                <span class="rule-num">03</span>
                <span><strong>{COMBINED_STAY_NIGHTS} nights of accommodation</strong> at €{ACCOMMODATION_RATE}/night included.</span>
            </div>
            {'<div class="rule-item"><span class="rule-num">04</span><span><strong>J Plasma</strong> always charged at full price — never combined into the discount.</span></div>' if pricing["with_j_plasma"] else ''}
        </div>
        """

    # Totals math
    base_total = sum(b["base"] for b in pricing["breakdown"])
    applied_total = pricing["procedure_total"]
    savings = base_total - applied_total

    return f"""
    <div class="page">
        {page_mark()}

        <div class="eyebrow" style="margin-bottom: 4mm;">Your Treatment</div>
        <h1 class="headline smaller">{title}<br><em>{subtitle}</em></h1>

        <div style="display:flex; justify-content:space-between; padding:3mm 0; border-top:0.5pt solid #d2d2d7; border-bottom:0.5pt solid #d2d2d7; margin-bottom: 3mm; font-size: 8.5pt;">
            <div><span style="color:#86868b; letter-spacing:1.5px; text-transform:uppercase; font-weight:600;">Prepared for</span> &nbsp; <span style="color:#1d1d1f; font-weight:500;">{patient_name}</span></div>
            <div><span style="color:#86868b; letter-spacing:1.5px; text-transform:uppercase; font-weight:600;">Ref</span> &nbsp; <span style="color:#1d1d1f; font-weight:500;">{proposal_id}</span></div>
            <div><span style="color:#86868b; letter-spacing:1.5px; text-transform:uppercase; font-weight:600;">Valid until</span> &nbsp; <span style="color:#1d1d1f; font-weight:500;">{expiry_date}</span></div>
        </div>

        {rules_banner}

        <div class="proc-list">
            {rows_html}
        </div>

        <div class="accommodation-card">
            <div style="flex: 1;">
                <div class="acc-eyebrow">Accommodation</div>
                <div class="acc-value"><em>€{pricing['accommodation_value']:,}</em> · {pricing['accommodation_label']}</div>
                <div class="acc-detail">€{ACCOMMODATION_RATE} per night · already included in your total</div>
            </div>
        </div>

        <div class="totals-bar">
            {'<div class="totals-row subtotal" style="text-decoration:line-through;color:#86868b;"><span class="label">If charged separately</span><span class="value" style="color:#86868b;">€' + f'{base_total:,}' + '</span></div>' if is_combo else ''}
            {'<div class="totals-row"><span class="label">Combination saving</span><span class="value">−€' + f'{savings:,}' + '</span></div>' if is_combo else ''}
            <div class="totals-row total">
                <span class="label">Total</span>
                <span class="value">€{applied_total:,}</span>
            </div>
        </div>

        {page_num(n, total)}
    </div>
    """


def included_page(plan, n, total):
    services = [
        "Online Consultation", "Airport Pick-Up", "VIP Transfer",
        "Local & General Anaesthesia", "Doctor Examination",
        "Hospital Stay (as listed)",
        "Translation Service", "Warranty",
        "1 Year Post-Op Follow-Up",
    ]
    items_html = "".join(f'<div class="inc">{s}</div>' for s in services)
    pricing = plan["pricing"]
    return f"""
    <div class="page">
        {page_mark()}
        <div class="eyebrow">What's included</div>
        <h1 class="headline">Everything,<br><em>thought through.</em></h1>
        <p class="lede muted">
            Every service below is included in your €{pricing['procedure_total']:,} treatment plan —
            with {pricing['accommodation_nights']} nights of hotel accommodation already covered.
        </p>
        <div class="included-list">{items_html}</div>
        {page_num(n, total)}
    </div>
    """


def journey_page(n, total):
    stages = [
        ("01", "Arrival", "We meet you at the airport. A private transfer takes you to your hotel — quietly, comfortably, on your schedule."),
        ("02", "Pre-Op Consultation", "Comprehensive examination, blood work, and final surgical plan reviewed in detail with your surgeon."),
        ("03", "Surgery Day", "Performed by our specialist team in our fully-equipped private hospital. Calm environment, expert hands."),
        ("04", "Hospital Stay", "Recovery in our clinic with continuous medical monitoring before transfer back to your hotel."),
        ("05", "Hotel Recovery", "Restful days at your hotel with daily clinic visits, dressing changes, and progress reviews."),
        ("06", "Follow-up", "A full year of post-op consultations. We stay with you through every milestone of your recovery."),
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
            European technique. Turkish hospitality. The same standards you'd expect from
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
            Your patient coordinator will arrange travel dates, finalize hospital
            and hotel logistics, and prepare every detail for your arrival.
        </p>
        <div class="cta-card">
            <div class="cta-eyebrow">Your patient coordinator</div>
            <h3>We'll take it from here.</h3>
            <div class="contact-grid">
                <div><div class="label">Email</div><div class="value">aesthetic@natural.clinic</div></div>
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
            covers the listed surgical procedures and the accommodation noted above. Additional
            procedures or upgrades identified during your in-person examination are quoted
            separately. A non-refundable deposit may be requested to confirm your booking date.
            All surgeries are subject to pre-operative health screening and final approval by
            our surgical team.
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
# PLAN BUILDER
# ==============================================================
def aesthetic_plan(plan_id, filename, item_ids, with_j_plasma=False,
                   title=None, subtitle=None):
    """Build an aesthetic treatment plan from item IDs."""
    pricing = price_combination(item_ids, with_j_plasma=with_j_plasma)
    return {
        "id": plan_id,
        "filename": filename,
        "title": title,
        "subtitle": subtitle,
        "pricing": pricing,
    }


def build_html(plan, patient_name="[Patient Name]"):
    today = datetime.now()
    expiry_date = (today + timedelta(days=30)).strftime("%d %b %Y")
    proposal_id = f"NC-A-{plan['id']}-{today.strftime('%Y%m%d')}"

    pages = [
        ("hello", lambda n, t: hello_page(plan, n, t)),
        ("stats", lambda n, t: stats_page(n, t)),
        ("testimonial", lambda n, t: testimonial_page(n, t)),
        ("treatment", lambda n, t: treatment_page(plan, patient_name, proposal_id, expiry_date, n, t)),
        ("included", lambda n, t: included_page(plan, n, t)),
        ("journey", lambda n, t: journey_page(n, t)),
        ("quality", lambda n, t: quality_page(n, t)),
        ("closing", lambda n, t: closing_page(plan, patient_name, proposal_id, expiry_date, n, t)),
    ]
    total = len(pages)
    inner = "".join(fn(i + 1, total) for i, (_, fn) in enumerate(pages))

    return f"""
    <!DOCTYPE html>
    <html><head><meta charset="utf-8"><title>natural.clinic — Aesthetic Treatment Proposal</title></head>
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


# ==============================================================
# EXAMPLE PLANS
# ==============================================================
PLANS = [
    # 1. Single procedure — Rhinoplasty
    aesthetic_plan(
        plan_id="AES-RHINO",
        filename="natural_clinic_aesthetic_rhinoplasty.pdf",
        item_ids=["E2101"],
        title="Rhinoplasty",
        subtitle="Refined nasal aesthetics",
    ),

    # 2. Single procedure — Breast Augmentation Round
    aesthetic_plan(
        plan_id="AES-BREAST",
        filename="natural_clinic_aesthetic_breast_aug.pdf",
        item_ids=["E2001"],
        title="Breast Augmentation",
        subtitle="Round Implant",
    ),

    # 3. Mommy Makeover — Tummy + Breast Aug + BBL
    aesthetic_plan(
        plan_id="AES-MOMMY",
        filename="natural_clinic_aesthetic_mommy_makeover.pdf",
        item_ids=["E2401", "E2001", "E2406"],
        title="Mommy Makeover",
        subtitle="Tummy Tuck, Breast Augmentation & BBL",
    ),

    # 4. Combination + J Plasma — Liposuction (4 areas) + Abdominoplasty + J Plasma
    aesthetic_plan(
        plan_id="AES-CONTOUR",
        filename="natural_clinic_aesthetic_contour_jplasma.pdf",
        item_ids=["E2304", "E2401"],
        with_j_plasma=True,
        title="Body Contour Plus",
        subtitle="Liposuction, Tummy Tuck & J Plasma",
    ),

    # 5. Face Combination — Facelift + Blepharoplasty + Bichectomy
    aesthetic_plan(
        plan_id="AES-FACE",
        filename="natural_clinic_aesthetic_face_combination.pdf",
        item_ids=["E2206", "E2203", "E2201"],
        title="Face Refinement",
        subtitle="Facelift, Four-Lid Blepharoplasty & Bichectomy",
    ),
]


def main(patient_name="[Patient Name]"):
    paths = []
    for plan in PLANS:
        paths.append(generate_pdf(plan, patient_name))
    print("\nDone.")
    return paths


if __name__ == "__main__":
    main(patient_name="[Patient Name]")
