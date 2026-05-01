"""
natural.clinic — Treatment Proposal
Apple-level design language: typography-led, generous whitespace,
restrained decoration, single-idea-per-page composition.
"""

from weasyprint import HTML, CSS
from pathlib import Path
from datetime import datetime, timedelta

OUTPUT_DIR = Path("/mnt/user-data/outputs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ==============================================================
# DESIGN TOKENS
# ----
# Type:    Apple SF-style (Helvetica fallback). Light/regular/medium/semibold.
# Color:   Near-black text, premium teal, refined gold, Apple-style off-white.
# Spacing: Generous. Vertical rhythm matters more than dense layout.
# ==============================================================

CSS_STR = r"""
@page {
    size: A4;
    margin: 0;
}

* { box-sizing: border-box; margin: 0; padding: 0; }

:root {
    /* not used by weasyprint but documents intent */
}

body {
    font-family: 'Helvetica Neue', 'Helvetica', 'Arial', sans-serif;
    color: #1d1d1f;
    font-size: 11pt;
    line-height: 1.5;
    -weasy-font-feature-settings: 'kern' on;
}

/* =================================================================
   1.  COVER
   Deep, intentional. The brand wordmark earns the page.
   ================================================================= */
.cover {
    width: 210mm;
    height: 297mm;
    background: #0a3a3a;
    color: #fff;
    position: relative;
    overflow: hidden;
    page-break-after: always;
}

.cover-bg {
    position: absolute;
    inset: 0;
    background:
        radial-gradient(ellipse at 50% 38%, rgba(255,255,255,0.04) 0%, transparent 50%),
        radial-gradient(ellipse at 70% 80%, rgba(201, 169, 97, 0.06) 0%, transparent 60%);
}

.cover-eyebrow {
    position: absolute;
    top: 22mm;
    left: 0;
    right: 0;
    text-align: center;
    font-size: 9pt;
    letter-spacing: 6px;
    text-transform: uppercase;
    color: rgba(255,255,255,0.55);
    font-weight: 500;
}

.cover-mark {
    position: absolute;
    top: 50%;
    left: 0;
    right: 0;
    transform: translateY(-58%);
    text-align: center;
}

.cover-mark .word {
    font-family: 'Georgia', 'Times New Roman', serif;
    font-style: italic;
    font-size: 110pt;
    font-weight: 400;
    letter-spacing: -3px;
    color: #fff;
    line-height: 0.9;
}

.cover-mark .suffix {
    margin-top: 4mm;
    font-size: 13pt;
    letter-spacing: 8px;
    color: #c9a961;
    font-weight: 400;
    text-transform: lowercase;
}

.cover-divider {
    position: absolute;
    top: calc(50% + 35mm);
    left: 50%;
    transform: translateX(-50%);
    width: 12mm;
    height: 0.5pt;
    background: rgba(201, 169, 97, 0.5);
}

.cover-recipient {
    position: absolute;
    top: calc(50% + 45mm);
    left: 0;
    right: 0;
    text-align: center;
}

.cover-recipient .label {
    font-size: 9pt;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: rgba(255,255,255,0.5);
    font-weight: 500;
}

.cover-recipient .name {
    margin-top: 4mm;
    font-size: 22pt;
    font-weight: 300;
    color: #fff;
    letter-spacing: -0.5px;
}

.cover-foot {
    position: absolute;
    bottom: 22mm;
    left: 22mm;
    right: 22mm;
    display: flex;
    justify-content: space-between;
    font-size: 8.5pt;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: rgba(255,255,255,0.4);
    font-weight: 500;
}

/* =================================================================
   2.  GENERIC PAGE
   Off-white background, generous padding, minimal chrome.
   ================================================================= */
.page {
    width: 210mm;
    min-height: 297mm;
    padding: 22mm 24mm 22mm 24mm;
    background: #fff;
    page-break-after: always;
    position: relative;
}

.page:last-child { page-break-after: auto; }

/* tiny brand mark in corners of inner pages */
.page-mark {
    position: absolute;
    top: 14mm;
    right: 28mm;
    font-family: 'Georgia', serif;
    font-style: italic;
    font-size: 10pt;
    color: #1d1d1f;
}

.page-mark .suffix {
    color: #c9a961;
    font-style: normal;
    font-size: 7pt;
    letter-spacing: 1.5px;
    margin-left: 1mm;
}

.page-num {
    position: absolute;
    bottom: 14mm;
    left: 0;
    right: 0;
    text-align: center;
    font-size: 8pt;
    color: #86868b;
    letter-spacing: 2px;
}

/* ---------- typography components ---------- */
.eyebrow {
    font-size: 9pt;
    letter-spacing: 5px;
    text-transform: uppercase;
    color: #c9a961;
    font-weight: 600;
    margin-bottom: 6mm;
}

.headline {
    font-size: 44pt;
    font-weight: 600;
    letter-spacing: -2px;
    line-height: 1;
    color: #1d1d1f;
    margin-bottom: 6mm;
}

.headline.smaller {
    font-size: 34pt;
    letter-spacing: -1.5px;
}

.headline em {
    font-style: italic;
    font-family: 'Georgia', serif;
    font-weight: 400;
    color: #0a3a3a;
}

.lede {
    font-size: 14pt;
    font-weight: 300;
    color: #1d1d1f;
    line-height: 1.4;
    letter-spacing: -0.2px;
    max-width: 140mm;
    margin-bottom: 10mm;
}

.body-text {
    font-size: 11pt;
    color: #1d1d1f;
    line-height: 1.6;
    max-width: 140mm;
}

.body-text + .body-text { margin-top: 4mm; }

.muted {
    color: #86868b;
}

.divider {
    height: 0.5pt;
    background: #d2d2d7;
    margin: 12mm 0;
    border: none;
}

/* =================================================================
   3.  HELLO PAGE — single statement
   ================================================================= */
.hello-wrap {
    height: calc(297mm - 60mm);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    padding: 0 10mm;
}

.hello-wrap .h-line {
    font-size: 56pt;
    font-weight: 300;
    letter-spacing: -2px;
    line-height: 1;
    color: #1d1d1f;
}

.hello-wrap .h-line em {
    font-family: 'Georgia', serif;
    font-style: italic;
    font-weight: 400;
    color: #0a3a3a;
}

.hello-wrap .h-sub {
    margin-top: 14mm;
    font-size: 14pt;
    font-weight: 300;
    color: #86868b;
    line-height: 1.5;
    max-width: 130mm;
    letter-spacing: -0.2px;
}

.hello-wrap .h-mark {
    margin-top: 22mm;
    color: #c9a961;
    font-size: 14pt;
    letter-spacing: 1px;
}

/* =================================================================
   4.  STATS PAGE — Apple-style numbers
   ================================================================= */
.stats-section {
    margin-top: 18mm;
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 0;
    border-top: 0.5pt solid #d2d2d7;
}

.stat-cell {
    padding: 12mm 6mm 12mm 0;
    border-bottom: 0.5pt solid #d2d2d7;
}

.stat-cell + .stat-cell {
    padding-left: 8mm;
    border-left: 0.5pt solid #d2d2d7;
}

.stat-num {
    font-size: 56pt;
    font-weight: 600;
    letter-spacing: -3px;
    line-height: 0.95;
    color: #0a3a3a;
}

.stat-num em {
    font-family: 'Georgia', serif;
    font-style: italic;
    font-weight: 400;
    font-size: 36pt;
    color: #c9a961;
}

.stat-caption {
    margin-top: 5mm;
    font-size: 10pt;
    color: #1d1d1f;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 2px;
}

.stat-detail {
    margin-top: 2mm;
    font-size: 10pt;
    color: #86868b;
    font-weight: 400;
}

.press-row {
    margin-top: 22mm;
    padding-top: 14mm;
    border-top: 0.5pt solid #d2d2d7;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8mm;
}

.press-row .press-label {
    font-size: 8.5pt;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: #86868b;
    font-weight: 500;
    flex-shrink: 0;
}

.press-row .press-items {
    display: flex;
    gap: 12mm;
    align-items: center;
    flex: 1;
    justify-content: flex-end;
}

.press-row .press-item {
    color: #1d1d1f;
    font-weight: 700;
    font-size: 11pt;
    letter-spacing: 1.5px;
    opacity: 0.7;
}

.press-row .press-item.bbc {
    background: #1d1d1f;
    color: #fff;
    padding: 1.2mm 2.5mm;
    font-family: 'Helvetica', sans-serif;
    font-size: 9.5pt;
    letter-spacing: 0.5px;
    opacity: 0.85;
}

.press-row .press-item.vogue {
    font-family: 'Times New Roman', serif;
    font-size: 14pt;
    font-weight: 800;
    letter-spacing: 1.5px;
}

/* =================================================================
   5.  TESTIMONIAL — refined editorial
   ================================================================= */
.quote-block {
    margin-top: 14mm;
    padding: 14mm 0;
    border-top: 0.5pt solid #d2d2d7;
    border-bottom: 0.5pt solid #d2d2d7;
}

.quote-block .q {
    font-family: 'Georgia', serif;
    font-style: italic;
    font-size: 22pt;
    font-weight: 400;
    line-height: 1.35;
    color: #1d1d1f;
    letter-spacing: -0.5px;
    max-width: 140mm;
}

.quote-block .q::before {
    content: '"';
    color: #c9a961;
    font-size: 30pt;
    margin-right: 1mm;
    line-height: 0.5;
}

.quote-block .attribution {
    margin-top: 6mm;
    font-size: 10pt;
    color: #86868b;
    text-transform: uppercase;
    letter-spacing: 2px;
}

.quote-block .stars {
    color: #c9a961;
    margin-right: 4mm;
    letter-spacing: 1px;
    font-size: 11pt;
}

/* =================================================================
   6.  TREATMENT DETAIL — invoice, refined
   ================================================================= */
.proposal-meta-block {
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 8mm;
    margin-bottom: 10mm;
    padding-top: 6mm;
    border-top: 0.5pt solid #d2d2d7;
}

.proposal-meta-block .m-label {
    font-size: 8pt;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #86868b;
    font-weight: 600;
    margin-bottom: 2mm;
}

.proposal-meta-block .m-value {
    font-size: 11pt;
    color: #1d1d1f;
    font-weight: 500;
}

.items-list {
    margin-top: 1mm;
}

.item-row {
    display: flex;
    align-items: flex-start;
    padding: 2mm 0;
    border-bottom: 0.5pt solid #d2d2d7;
    gap: 6mm;
    page-break-inside: avoid;
}

.item-row .item-name-col {
    flex: 1;
    min-width: 0;
}

.item-row .item-name {
    font-size: 10pt;
    color: #1d1d1f;
    font-weight: 500;
    line-height: 1.25;
}

.item-row .item-desc {
    font-size: 7.5pt;
    color: #86868b;
    line-height: 1.4;
    margin-top: 0.5mm;
    font-weight: 400;
    max-width: 130mm;
}

.item-row .item-qty {
    font-size: 9.5pt;
    color: #86868b;
    font-weight: 400;
    min-width: 12mm;
    text-align: right;
    font-variant-numeric: tabular-nums;
    padding-top: 0.5mm;
}

.item-row .item-price {
    font-size: 10pt;
    color: #1d1d1f;
    font-weight: 500;
    font-variant-numeric: tabular-nums;
    min-width: 22mm;
    text-align: right;
    padding-top: 0.5mm;
}

.item-row .item-price.zero {
    color: #c9a961;
    font-weight: 600;
    font-style: italic;
}

.item-row.featured .item-name {
    font-weight: 600;
    color: #0a3a3a;
}

.item-row.featured .item-name .badge {
    margin-left: 5mm;
    font-size: 7.5pt;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: #c9a961;
    font-weight: 600;
    border: 0.5pt solid #c9a961;
    padding: 0.8mm 2.5mm;
    border-radius: 1.5mm;
    vertical-align: 1.5pt;
    white-space: nowrap;
    font-style: normal;
    display: inline-block;
}

.item-row.featured .item-price {
    color: #86868b;
}

.item-row.featured .item-price s {
    color: #d2d2d7;
    margin-right: 2mm;
    font-weight: 400;
}

.items-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0 0 2mm 0;
    border-bottom: 1pt solid #1d1d1f;
    gap: 6mm;
    margin-top: 2mm;
}

.items-header .h-name,
.items-header .h-qty,
.items-header .h-price {
    font-size: 8pt;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #86868b;
    font-weight: 600;
}

.items-header .h-name { flex: 1; }
.items-header .h-qty { min-width: 12mm; text-align: right; }
.items-header .h-price { min-width: 22mm; text-align: right; }

.totals-bar {
    margin-top: 6mm;
    padding-top: 6mm;
    border-top: 1pt solid #1d1d1f;
    page-break-inside: avoid;
}

.totals-row {
    display: flex;
    justify-content: space-between;
    padding: 1.5mm 0;
    font-size: 10.5pt;
}

.totals-row .label {
    color: #86868b;
}

.totals-row .value {
    font-weight: 500;
    color: #1d1d1f;
    font-variant-numeric: tabular-nums;
}

.totals-row.subtotal .value {
    color: #86868b;
    text-decoration: line-through;
}

.totals-row.total {
    margin-top: 4mm;
    padding-top: 4mm;
    border-top: 0.5pt solid #d2d2d7;
}

.totals-row.total .label {
    font-size: 13pt;
    color: #1d1d1f;
    font-weight: 500;
    letter-spacing: -0.3px;
}

.totals-row.total .value {
    font-size: 22pt;
    font-weight: 600;
    color: #0a3a3a;
    letter-spacing: -1px;
}

/* =================================================================
   7.  WHAT'S INCLUDED — refined two-column list
   ================================================================= */
.included-list {
    margin-top: 4mm;
    columns: 2;
    column-gap: 14mm;
    column-rule: 0.5pt solid #d2d2d7;
}

.included-list .inc {
    break-inside: avoid;
    padding: 3mm 0;
    border-bottom: 0.5pt solid #d2d2d7;
    font-size: 11pt;
    color: #1d1d1f;
    font-weight: 400;
    display: flex;
    align-items: baseline;
}

.included-list .inc::before {
    content: '';
    width: 4mm;
    height: 4mm;
    background: #c9a961;
    border-radius: 50%;
    margin-right: 4mm;
    flex-shrink: 0;
    transform: translateY(1mm);
}

.included-list .inc.featured {
    color: #0a3a3a;
    font-weight: 600;
}

.included-list .inc.featured::before {
    background: #0a3a3a;
}

/* package contents (after care + hair grow) */
.contents-pair {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0;
    margin-top: 10mm;
    border-top: 0.5pt solid #d2d2d7;
}

.contents-col {
    padding: 7mm 6mm 6mm 0;
}

.contents-col + .contents-col {
    padding-left: 10mm;
    border-left: 0.5pt solid #d2d2d7;
}

.contents-col h3 {
    font-size: 9pt;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: #c9a961;
    font-weight: 600;
    margin-bottom: 5mm;
}

.contents-col ul {
    list-style: none;
}

.contents-col li {
    font-size: 10.5pt;
    color: #1d1d1f;
    padding: 1.5mm 0;
    font-weight: 400;
}

.contents-col .note {
    margin-top: 5mm;
    font-size: 9pt;
    color: #86868b;
    font-style: italic;
}

/* =================================================================
   8.  HOTELS — compact summary
   ================================================================= */
.hotel-rate-card {
    margin-top: 2mm;
    margin-bottom: 8mm;
    padding: 6mm 8mm;
    background: #f5f5f7;
    border-radius: 4mm;
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 8mm;
}

.hotel-rate-card .rc-block {
    text-align: left;
}

.hotel-rate-card .rc-label {
    font-size: 8pt;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #86868b;
    font-weight: 600;
    margin-bottom: 2mm;
}

.hotel-rate-card .rc-value {
    font-size: 14pt;
    color: #1d1d1f;
    font-weight: 500;
    letter-spacing: -0.3px;
}

.hotel-rate-card .rc-value em {
    font-family: 'Georgia', serif;
    font-style: italic;
    font-weight: 400;
    color: #0a3a3a;
}

.hotel-rate-card .rc-detail {
    font-size: 9pt;
    color: #86868b;
    margin-top: 1mm;
}

.hotel-summary-list {
    margin-top: 2mm;
}

.hotel-summary-row {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    padding: 2.8mm 0;
    border-bottom: 0.5pt solid #d2d2d7;
    gap: 6mm;
}

.hotel-summary-row .hs-name {
    font-size: 11pt;
    color: #1d1d1f;
    font-weight: 500;
    flex: 1;
}

.hotel-summary-row .hs-stars {
    font-size: 9pt;
    color: #c9a961;
    letter-spacing: 1px;
    min-width: 18mm;
    text-align: center;
}

.hotel-summary-row .hs-from {
    font-size: 10.5pt;
    color: #1d1d1f;
    font-weight: 500;
    font-variant-numeric: tabular-nums;
    min-width: 30mm;
    text-align: right;
}

.hotel-summary-row .hs-from em {
    color: #86868b;
    font-style: normal;
    font-weight: 400;
    font-size: 9pt;
}

.note-strip {
    margin-top: 8mm;
    padding-top: 6mm;
    border-top: 0.5pt solid #d2d2d7;
    font-size: 9.5pt;
    color: #86868b;
    line-height: 1.55;
    max-width: 150mm;
}

.note-strip strong {
    color: #1d1d1f;
    font-weight: 600;
}

/* =================================================================
   9.  ADD-ONS — clean editorial pricing
   ================================================================= */
.addon-list {
    margin-top: 4mm;
}

.addon-row {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    padding: 2mm 0;
    border-bottom: 0.5pt solid #d2d2d7;
    gap: 6mm;
    page-break-inside: avoid;
}

.addon-row .a-name-col {
    flex: 1;
    min-width: 0;
}

.addon-row .a-name {
    font-size: 10pt;
    color: #1d1d1f;
    font-weight: 500;
    line-height: 1.25;
}

.addon-row .a-desc {
    font-size: 7.5pt;
    color: #86868b;
    line-height: 1.4;
    margin-top: 0.5mm;
    font-weight: 400;
    max-width: 130mm;
}

.addon-row .a-price {
    font-size: 10pt;
    color: #1d1d1f;
    font-weight: 500;
    font-variant-numeric: tabular-nums;
    min-width: 22mm;
    text-align: right;
    padding-top: 0.5mm;
    white-space: nowrap;
}

.addon-row.included {
    background: linear-gradient(90deg, rgba(201, 169, 97, 0.07) 0%, rgba(201, 169, 97, 0.0) 100%);
    margin: 0 -6mm;
    padding-left: 6mm;
    padding-right: 6mm;
}

.addon-row.included .a-name {
    color: #0a3a3a;
    font-weight: 600;
}

.addon-row.included .a-name .badge {
    margin-left: 5mm;
    font-size: 7.5pt;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: #c9a961;
    font-weight: 600;
    border: 0.5pt solid #c9a961;
    padding: 0.8mm 2.5mm;
    border-radius: 1.5mm;
    vertical-align: 1.5pt;
    white-space: nowrap;
    font-style: normal;
    display: inline-block;
}

.addon-row.included .a-price {
    color: #86868b;
}

.addon-row.included .a-price s {
    color: #d2d2d7;
    margin-right: 2mm;
    font-weight: 400;
}

/* =================================================================
   10.  JOURNEY — Apple-style sequential storytelling
   ================================================================= */
.journey-list {
    margin-top: 4mm;
}

.journey-step {
    display: grid;
    grid-template-columns: 26mm 1fr;
    gap: 6mm;
    padding: 5mm 0;
    border-bottom: 0.5pt solid #d2d2d7;
    page-break-inside: avoid;
}

.journey-step .step-num {
    font-family: 'Georgia', serif;
    font-style: italic;
    font-size: 26pt;
    font-weight: 400;
    color: #c9a961;
    line-height: 1;
    letter-spacing: -1px;
}

.journey-step .step-title {
    font-size: 15pt;
    font-weight: 500;
    letter-spacing: -0.5px;
    color: #1d1d1f;
    margin-bottom: 1.5mm;
}

.journey-step .step-text {
    font-size: 9.5pt;
    color: #86868b;
    line-height: 1.55;
    max-width: 130mm;
}

/* =================================================================
   11.  CERTIFICATIONS / QUALITY
   ================================================================= */
.cert-block {
    margin-top: 4mm;
}

.cert-list {
    margin-top: 4mm;
    list-style: none;
}

.cert-list li {
    padding: 3mm 0;
    border-bottom: 0.5pt solid #d2d2d7;
    font-size: 10.5pt;
    color: #1d1d1f;
    font-weight: 400;
    display: flex;
    align-items: baseline;
}

.cert-list li::before {
    content: '—';
    color: #c9a961;
    margin-right: 5mm;
    font-weight: 600;
}

.authority-block {
    margin-top: 10mm;
    padding-top: 8mm;
    border-top: 0.5pt solid #d2d2d7;
}

.authority-eyebrow {
    font-size: 9pt;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: #c9a961;
    font-weight: 600;
    margin-bottom: 3mm;
}

.authority-name {
    font-size: 22pt;
    font-weight: 500;
    color: #1d1d1f;
    letter-spacing: -0.7px;
    line-height: 1.15;
    max-width: 150mm;
}

.cert-icons {
    margin-top: 10mm;
    padding-top: 8mm;
    border-top: 0.5pt solid #d2d2d7;
    display: grid;
    grid-template-columns: repeat(6, 1fr);
    gap: 6mm;
    page-break-inside: avoid;
}

.cert-icon {
    text-align: center;
}

.cert-icon .ring {
    width: 14mm;
    height: 14mm;
    margin: 0 auto 3mm;
    border-radius: 50%;
    border: 0.5pt solid #d2d2d7;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #0a3a3a;
    font-weight: 700;
    font-size: 8pt;
    letter-spacing: 0.5px;
    background: #fff;
}

.cert-icon .name {
    font-size: 7.5pt;
    color: #1d1d1f;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.8px;
}

.cert-icon .meta {
    font-size: 6.5pt;
    color: #86868b;
    margin-top: 1mm;
    line-height: 1.3;
}

/* =================================================================
   12.  CLOSING / CTA
   ================================================================= */
.cta-card {
    margin-top: 14mm;
    padding: 14mm 12mm;
    background: #f5f5f7;
    border-radius: 4mm;
}

.cta-card .cta-eyebrow {
    font-size: 9pt;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: #c9a961;
    font-weight: 600;
    margin-bottom: 4mm;
}

.cta-card h3 {
    font-size: 22pt;
    font-weight: 500;
    color: #1d1d1f;
    letter-spacing: -0.6px;
    margin-bottom: 8mm;
}

.contact-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 6mm 12mm;
}

.contact-grid .label {
    font-size: 8pt;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #86868b;
    font-weight: 600;
    margin-bottom: 1.5mm;
}

.contact-grid .value {
    font-size: 11pt;
    color: #1d1d1f;
    font-weight: 500;
}

.signature-area {
    margin-top: 16mm;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 14mm;
}

.signature-area .sig {
    border-top: 0.5pt solid #1d1d1f;
    padding-top: 2mm;
    font-size: 8.5pt;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #86868b;
    font-weight: 600;
}

.fineprint {
    margin-top: 12mm;
    padding-top: 8mm;
    border-top: 0.5pt solid #d2d2d7;
    font-size: 8.5pt;
    color: #86868b;
    line-height: 1.6;
}

/* =================================================================
   13.  BACK COVER
   ================================================================= */
.back-cover {
    width: 210mm;
    height: 297mm;
    background: #0a3a3a;
    color: #fff;
    position: relative;
    overflow: hidden;
    page-break-before: always;
}

.back-bg {
    position: absolute;
    inset: 0;
    background: radial-gradient(ellipse at 50% 60%, rgba(201, 169, 97, 0.06) 0%, transparent 60%);
}

.back-mark {
    position: absolute;
    top: 50%;
    left: 0;
    right: 0;
    transform: translateY(-50%);
    text-align: center;
}

.back-mark .word {
    font-family: 'Georgia', serif;
    font-style: italic;
    font-size: 50pt;
    font-weight: 400;
    color: #c9a961;
    letter-spacing: -1.5px;
    line-height: 1;
}

.back-mark .group {
    margin-top: 4mm;
    font-size: 11pt;
    letter-spacing: 6px;
    color: rgba(255,255,255,0.6);
    text-transform: lowercase;
}

.back-mark .tag {
    margin-top: 18mm;
    font-size: 9pt;
    letter-spacing: 4px;
    color: rgba(255,255,255,0.4);
    text-transform: uppercase;
}

.back-foot {
    position: absolute;
    bottom: 22mm;
    left: 22mm;
    right: 22mm;
    display: flex;
    justify-content: space-between;
    font-size: 8.5pt;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: rgba(255,255,255,0.35);
    font-weight: 500;
}

.brand-family-line {
    position: absolute;
    bottom: 60mm;
    left: 0;
    right: 0;
    text-align: center;
    font-size: 9.5pt;
    color: rgba(255,255,255,0.5);
    letter-spacing: 2.5px;
    text-transform: lowercase;
    font-family: 'Georgia', serif;
    font-style: italic;
}
"""


# ==============================================================
# DATA — pulled from catalog.py (single source of truth)
# ==============================================================
import sys
sys.path.insert(0, '/home/claude/proposals')
from catalog import (
    PACKAGES as CATALOG_PACKAGES,
    FREE_SERVICES as CATALOG_FREE,
    PROCEDURE_ADDONS,
    MEDICAL_AESTHETIC,
    HAIR_GROW_SETS,
    HOTELS as CATALOG_HOTELS,
    all_items_flat,
)

CATALOG = all_items_flat()


def lookup(item_id):
    """Get item dict from catalog by ID."""
    return CATALOG.get(item_id)


# Build the FREE_SERVICES list for the "What's Included" page (display names only)
FREE_SERVICES = [
    "Online Consultation", "Airport Pick-Up", "VIP Transfer",
    "Local Anesthesia", "1 Year Post-Op Follow-Up", "Doctor Examination",
    "Warranty", "Translation Service", "After-Care Package",
]

# Hotels for the hotel page (preserve the existing rendering format)
HOTELS = []
for h in CATALOG_HOTELS:
    HOTELS.append({
        "name": h["name"],
        "stars": "5 STARS" if h["stars"] == 5 else "4 STARS",
        "rooms": [(room.replace(" (Breakfast Included)", "").replace("Standard Suite", "Standard").replace("Triple Suite", "Triple"), price)
                  for sku, room, price in h["rooms"]],
        "description": h.get("description", ""),
    })

# Add-ons for the add-ons page
ADDONS = []
for s in PROCEDURE_ADDONS + MEDICAL_AESTHETIC + HAIR_GROW_SETS:
    name = s["name"]
    ADDONS.append((name, s["price_eur"]))

# Short, proposal-friendly descriptions for add-ons (one line each).
ADDON_DESCRIPTIONS = {
    "Chest Hair Follicle Extraction": "Expand your donor area with chest follicles when scalp capacity isn't enough.",
    "Beard Hair Follicle Extraction": "Thicker beard follicles for crown reconstruction and visual density.",
    "Sedation": "IV-administered sedation supervised by an anaesthesiologist for full relaxation.",
    "Ozone Therapy": "IV ozone session for oxygenation, immunity, and faster post-op recovery.",
    "Glutathione and Vitamin C": "IV antioxidant cocktail for skin brightening and accelerated tissue repair.",
    "Redox Vitamin C": "High-dose IV vitamin C for collagen synthesis and luminous skin.",
    "Stem Cell Therapy — Alloblast": "Ethically-sourced stem cells for tissue regeneration and follicle activation.",
    "Stem Cell Therapy — Fibroblast": "Activates your own fibroblasts for firmer skin and improved scalp health.",
    "Hair PRP Treatment": "Your own platelets, concentrated and injected to strengthen follicles.",
    "Hair Grow Set — 1 Month": "Multivitamins, shampoo, serum + one mesotherapy and PRP session.",
    "Hair Grow Set — 3 Months": "Three months of products + three mesotherapy and PRP sessions.",
    "Hair Grow Set — 6 Months": "Six months of products + six mesotherapy and PRP sessions.",
    "Hair Grow Set — 12 Months": "A full-year program — every product, every session, every checkpoint.",
}

HAIR_GROW = ["Multivitamin Tablet", "Shampoo", "Hair Serum", "Mesotherapy", "Platelet-Rich Plasma (PRP)"]

AFTER_CARE = ["Painkiller", "Antibiotic", "Swelling Reducer", "Stomach Protector",
              "Aspirin", "Protective Hat", "Supportive Pillow", "Hair Bandage",
              "Hair Shampoo", "Hair Lotion"]


# ==============================================================
# PACKAGES — items lists pulled from catalog with unit prices
# ==============================================================

# Short proposal-friendly descriptions (one line each).
# Used under item names in the "Your Treatment" page.
ITEM_DESCRIPTIONS = {
    "PROC": "Up to 7,000 grafts in a single session via Sapphire FUE or DHI.",
    "E9006": "Scalp analysis, hairline design, and final treatment plan on the day.",
    "E9005": "Follow-up consultations at month 1, 3, 6, and 12 to monitor your growth.",
    "E9017": "A private 30-minute consultation with our medical coordinator.",
    "E9001": "Driver greets you at the airport; transfers between airport, hotel, and clinic.",
    "E9008": "Translation support in your language across every step of your visit.",
    "E9003": "Performed under gentle, modern local anaesthesia for full comfort throughout.",
    "E4104": "Medication, products, hat, pillow, bandage, and detailed care instructions.",
    "E9007": "A signed written guarantee on the longevity of your transplanted grafts.",
    "HOTEL": "Curated 3-night stay near the clinic, breakfast included.",
    "E3605": "Regenerative therapy that activates collagen for firmer skin and scalp.",
}


# Standard items included in all hair transplant packages.
# Each tuple: (item_id_from_catalog, qty, override_name?, override_price?)
COMMON_INCLUDED = [
    ("PROC", 1, "Hair Transplant Procedure (Sapphire FUE / DHI)", 1700),
    ("E9006", 1, None, None),
    ("E9005", 1, "1 Year Post-Operative Follow-Up", 150),
    ("E9017", 1, None, None),
    ("E9001", 1, "Airport Pick-Up & VIP Transfer", 100),
    ("E9008", 1, "Translation Service", 100),
    ("E9003", 1, None, None),
    ("E4104", 1, "After-Care Package", 200),
    ("E9007", 1, "Warranty Certificate", 100),
]


def get_item_price(item_id, override):
    if override is not None:
        return override
    item = lookup(item_id)
    if item is None:
        return 0
    p = item.get("price_eur")
    return p if p is not None else 0


def get_item_name(item_id, override):
    if override is not None:
        return override
    item = lookup(item_id)
    if item is None:
        return item_id
    return item.get("name", item_id)


def get_item_desc(item_id):
    """Get short description for proposal display."""
    return ITEM_DESCRIPTIONS.get(item_id, "")


def items_p1():
    """Essential — procedure only, no hotel, no fibroblast"""
    items = []
    for item_id, qty, name_override, price_override in COMMON_INCLUDED:
        items.append({
            "name": get_item_name(item_id, name_override),
            "desc": get_item_desc(item_id),
            "qty": qty,
            "unit_price": get_item_price(item_id, price_override),
            "featured": False,
        })
    return items


def items_p2():
    """Complete — adds 3 nights stay"""
    base = items_p1()
    base.append({
        "name": "Hotel Accommodation — 3 Nights (Breakfast Included)",
        "desc": get_item_desc("HOTEL"),
        "qty": 3,
        "unit_price": 90,
        "featured": False,
    })
    return base


def items_p3():
    """Signature — adds Fibroblast Stem Cell Therapy"""
    base = items_p2()
    fib = lookup("E3605")
    base.append({
        "name": fib["name"],
        "desc": get_item_desc("E3605"),
        "qty": 1,
        "unit_price": fib["price_eur"],
        "featured": True,
    })
    return base


PACKAGES = [
    {
        "id": 1,
        "filename": "natural_clinic_proposal_essential.pdf",
        "name": "MaxDensity Essential — Hair Restoration",
        "price": 1600,
        "includes_hotel": False,
        "free_addons": [],
        "items": items_p1(),
        "catalog_id": "E4001",
    },
    {
        "id": 2,
        "filename": "natural_clinic_proposal_complete.pdf",
        "name": "MaxDensity Complete — Hair Restoration with Stay",
        "price": 1800,
        "includes_hotel": True,
        "free_addons": [],
        "items": items_p2(),
        "catalog_id": "E4002",
    },
    {
        "id": 3,
        "filename": "natural_clinic_proposal_signature.pdf",
        "name": "MaxDensity Signature — Hair, Stay & Skin Renewal",
        "price": 2100,
        "includes_hotel": True,
        "free_addons": ["Stem Cell Therapy — Fibroblast"],
        "items": items_p3(),
        "catalog_id": "E4003",
    },
]


# ==============================================================
# RENDERERS
# ==============================================================

def page_mark():
    return """<div class="page-mark"><em>natural</em><span class="suffix">.clinic</span></div>"""


def page_num(n, total):
    return f'<div class="page-num">{n:02d} — {total:02d}</div>'


def cover(pkg, patient_name):
    return f"""
    <div class="cover">
        <div class="cover-bg"></div>
        <div class="cover-eyebrow">Treatment Proposal</div>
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


def hello_page(pkg, n, total):
    return f"""
    <div class="page">
        {page_mark()}
        <div class="hello-wrap">
            <div class="h-line">A treatment plan,<br><em>designed for you.</em></div>
            <div class="h-sub">
                Every detail of your hair restoration journey — from the first online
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
            Fourteen years. Eighty countries. One hundred thousand stories.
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
            <div style="font-family: 'Georgia', serif; font-size: 60pt; color: #c9a961; line-height: 0.5; margin-bottom: 14mm;">"</div>
            <div style="font-family: 'Georgia', serif; font-style: italic; font-size: 28pt; font-weight: 400; line-height: 1.35; color: #1d1d1f; letter-spacing: -0.5px; max-width: 150mm; text-align: center;">
                Working with this clinic has been an exceptional experience.
                The professionalism, warmth, and attention to detail truly set them apart.
            </div>
            <div style="margin-top: 14mm; display: flex; align-items: center; gap: 6mm;">
                <span style="color: #c9a961; letter-spacing: 2px; font-size: 13pt;">★★★★★</span>
                <span style="font-size: 9pt; color: #86868b; letter-spacing: 3px; text-transform: uppercase; font-weight: 600;">Verified Patient · Trustpilot</span>
            </div>
        </div>

        {page_num(n, total)}
    </div>
    """


def proposal_detail_page(pkg, patient_name, proposal_id, proposal_date, expiry_date, n, total):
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
            price_html = '<span class="zero">Included</span>'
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

    subtotal = 0
    for it in pkg["items"]:
        subtotal += it["unit_price"] * it["qty"]
    discount = subtotal - pkg["price"]

    pkg_title = pkg['name'].split('—')[0].strip()
    pkg_qualifier = pkg['name'].split('—')[1].strip() if '—' in pkg['name'] else ''

    return f"""
    <div class="page">
        {page_mark()}

        <div class="eyebrow" style="margin-bottom: 4mm;">Your Treatment</div>
        <h1 class="headline smaller" style="font-size: 32pt; margin-bottom: 4mm;">{pkg_title}<br><em>{pkg_qualifier}</em></h1>

        <div style="display:flex; justify-content:space-between; padding:4mm 0; border-top:0.5pt solid #d2d2d7; border-bottom:0.5pt solid #d2d2d7; margin-bottom: 4mm; font-size: 8.5pt;">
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
                <span class="value">€{pkg['price']:,}</span>
            </div>
        </div>

        {page_num(n, total)}
    </div>
    """


def included_page(pkg, n, total):
    extras = []
    if pkg["includes_hotel"]:
        extras.append("3 Nights Hotel Accommodation")
    if "Stem Cell Therapy — Fibroblast" in pkg["free_addons"]:
        extras.append("Fibroblast Stem Cell Therapy")

    items_html = ""
    for s in FREE_SERVICES:
        items_html += f'<div class="inc">{s}</div>'
    for s in extras:
        items_html += f'<div class="inc featured">{s}</div>'

    after_care = "".join(f"<li>{x}</li>" for x in AFTER_CARE)
    hair_grow = "".join(f"<li>{x}</li>" for x in HAIR_GROW)

    return f"""
    <div class="page">
        {page_mark()}

        <div class="eyebrow">What's included</div>
        <h1 class="headline">Everything,<br><em>thought through.</em></h1>
        <p class="lede muted">
            Every service below is included in your €{pkg['price']:,} package — no
            hidden fees, no surprises, just the care you'd expect.
        </p>

        <div class="included-list">
            {items_html}
        </div>

        <div class="contents-pair">
            <div class="contents-col">
                <h3>After-Care Package</h3>
                <ul>{after_care}</ul>
            </div>
            <div class="contents-col">
                <h3>Hair Grow Set</h3>
                <ul>{hair_grow}</ul>
                <div class="note">Available as 1, 3, 6, or 12-month sets — see add-ons.</div>
            </div>
        </div>

        {page_num(n, total)}
    </div>
    """


def hotels_page(pkg, n, total):
    if not pkg["includes_hotel"]:
        return ""

    # Compute "from" price for each hotel = lowest room price
    hotel_rows = ""
    star_min = 5
    star_max = 4
    price_min = 999
    price_max = 0
    for h in HOTELS:
        prices = [p for _, p in h["rooms"] if p is not None]
        if not prices:
            continue
        from_price = min(prices)
        max_price = max(prices)
        # Determine star count
        star_count = 5 if h.get("stars", "").startswith("5") else 4
        star_min = min(star_min, star_count)
        star_max = max(star_max, star_count)
        price_min = min(price_min, from_price)
        price_max = max(price_max, max_price)
        stars = "★" * star_count
        hotel_rows += f"""
        <div class="hotel-summary-row">
            <span class="hs-name">{h['name']}</span>
            <span class="hs-stars">{stars}</span>
            <span class="hs-from">from €{from_price} <em>/ night</em></span>
        </div>
        """

    return f"""
    <div class="page">
        {page_mark()}

        <div class="eyebrow">Your stay</div>
        <h1 class="headline">Three nights,<br><em>your choice.</em></h1>
        <p class="lede muted">
            Your package covers 3 nights at the standard rate. Should you prefer a higher
            category — a sea view, a 5-star property, or our own private suites — the
            difference is simply added to your invoice.
        </p>

        <div class="hotel-rate-card">
            <div class="rc-block">
                <div class="rc-label">Included</div>
                <div class="rc-value"><em>€90</em> / night</div>
                <div class="rc-detail">3 nights, breakfast included</div>
            </div>
            <div class="rc-block">
                <div class="rc-label">Partner hotels</div>
                <div class="rc-value">{len(HOTELS)} options</div>
                <div class="rc-detail">From {star_min}★ comfort to {star_max}★ luxury</div>
            </div>
            <div class="rc-block">
                <div class="rc-label">Range</div>
                <div class="rc-value">€{price_min}–€{price_max}</div>
                <div class="rc-detail">Per night across all categories</div>
            </div>
        </div>

        <div style="font-size: 9pt; letter-spacing: 3px; text-transform: uppercase; color: #86868b; font-weight: 600; margin-bottom: 4mm;">
            A selection of our partners
        </div>
        <div class="hotel-summary-list">
            {hotel_rows}
        </div>

        <div class="note-strip" style="margin-top: 6mm;">
            <strong>How selection works.</strong> Your patient coordinator will share
            full room types, pricing, and availability for your travel dates, then confirm
            your selection before arrival. All hotels are within easy reach of the clinic
            with daily VIP transfers provided.
        </div>

        {page_num(n, total)}
    </div>
    """


def addons_page(pkg, n, total):
    intro = "Refine your experience with optional medical and aesthetic services. Selections are confirmed during your in-person consultation."
    if pkg["free_addons"]:
        intro = "Refine your experience with optional services. Fibroblast Stem Cell Therapy is already included — no extra charge."

    rows = ""
    for name, price in ADDONS:
        desc = ADDON_DESCRIPTIONS.get(name, "")
        desc_html = f'<div class="a-desc">{desc}</div>' if desc else ''

        if name in pkg["free_addons"]:
            rows += f"""<div class="addon-row included">
                <div class="a-name-col">
                    <div class="a-name">{name} <span class="badge">Included</span></div>
                    {desc_html}
                </div>
                <span class="a-price"><s>€{price:,}</s>€0</span>
            </div>"""
        else:
            rows += f"""<div class="addon-row">
                <div class="a-name-col">
                    <div class="a-name">{name}</div>
                    {desc_html}
                </div>
                <span class="a-price">€{price:,}</span>
            </div>"""

    return f"""
    <div class="page">
        {page_mark()}

        <div class="eyebrow">Optional</div>
        <h1 class="headline">A little more,<br><em>if you'd like.</em></h1>
        <p class="lede muted">{intro}</p>

        <div class="addon-list">
            {rows}
        </div>

        <div class="note-strip" style="margin-top: 5mm;">
            <strong>Note.</strong> Add-on services can be discussed during your consultation
            with the doctor on the day of your procedure. Final pricing for selected items
            is confirmed before your operation begins.
        </div>

        {page_num(n, total)}
    </div>
    """


def journey_page(n, total):
    stages = [
        ("01", "Arrival", "We meet you at the airport. A private transfer takes you to your hotel — quietly, comfortably, on your schedule."),
        ("02", "Settle in", "Your hotel sanctuary, just minutes from the clinic. Whether 4-star comfort or 5-star premium, designed for restful recovery."),
        ("03", "Consultation", "A thorough scalp analysis, hairline design, and a treatment plan tailored to your goals and donor profile."),
        ("04", "Procedure", "Performed under local anaesthesia by our specialist team. Gentle technique, meticulous detail, calm environment."),
        ("05", "Aftercare", "A post-op check-up and your full After-Care Package — every product and instruction you need to recover well."),
        ("06", "Follow-up", "A full year of post-operative consultations. We stay with you through every stage of your new hair growing in."),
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

        <div class="journey-list">
            {cards}
        </div>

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
            European technology. Turkish hospitality. The same standards you'd expect
            from a hospital anywhere in the world — documented and verifiable.
        </p>

        <div class="cert-block">
            <ul class="cert-list">{cert_li}</ul>
        </div>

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


def closing_page(pkg, patient_name, proposal_id, expiry_date, n, total):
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
                <div>
                    <div class="label">Email</div>
                    <div class="value">contact@natural.clinic</div>
                </div>
                <div>
                    <div class="label">Phone &amp; WhatsApp</div>
                    <div class="value">+90 XXX XXX XX XX</div>
                </div>
                <div>
                    <div class="label">Proposal Ref</div>
                    <div class="value">{proposal_id}</div>
                </div>
                <div>
                    <div class="label">Valid until</div>
                    <div class="value">{expiry_date}</div>
                </div>
            </div>
        </div>

        <div class="signature-area">
            <div><div class="sig">Patient name &amp; signature</div></div>
            <div><div class="sig">Date</div></div>
        </div>

        <div class="fineprint">
            This proposal is valid for 30 days from the date of issue. The quoted price
            covers all services listed in "What's included." Optional add-ons and hotel
            category upgrades are charged separately. A non-refundable deposit may be
            requested to confirm your booking date. All medical procedures are subject
            to a pre-operative health screening and final approval by the medical team.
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
# BUILD HTML
# ==============================================================
def build_html(pkg, patient_name="[Patient Name]"):
    today = datetime.now()
    proposal_date = today.strftime("%d %b %Y")
    expiry_date = (today + timedelta(days=30)).strftime("%d %b %Y")
    proposal_id = f"NC-{pkg['id']:02d}-{today.strftime('%Y%m%d')}"

    # build pages list to know total count
    pages = []
    pages.append(("hello", lambda n, t: hello_page(pkg, n, t)))
    pages.append(("stats", lambda n, t: stats_page(n, t)))
    pages.append(("testimonial", lambda n, t: testimonial_page(n, t)))
    pages.append(("proposal", lambda n, t: proposal_detail_page(pkg, patient_name, proposal_id, proposal_date, expiry_date, n, t)))
    pages.append(("included", lambda n, t: included_page(pkg, n, t)))
    if pkg["includes_hotel"]:
        pages.append(("hotels", lambda n, t: hotels_page(pkg, n, t)))
    pages.append(("addons", lambda n, t: addons_page(pkg, n, t)))
    pages.append(("journey", lambda n, t: journey_page(n, t)))
    pages.append(("quality", lambda n, t: quality_page(n, t)))
    pages.append(("closing", lambda n, t: closing_page(pkg, patient_name, proposal_id, expiry_date, n, t)))

    total = len(pages)
    inner = "".join(fn(i + 1, total) for i, (_, fn) in enumerate(pages))

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>natural.clinic — Treatment Proposal</title>
    </head>
    <body>
        {cover(pkg, patient_name)}
        {inner}
        {back_cover()}
    </body>
    </html>
    """


def generate_pdf(pkg, patient_name="[Patient Name]"):
    html = build_html(pkg, patient_name)
    out = OUTPUT_DIR / pkg["filename"]
    HTML(string=html).write_pdf(str(out), stylesheets=[CSS(string=CSS_STR)])
    print(f"✓ {out}")
    return out


def main(patient_name="[Patient Name]"):
    paths = []
    for pkg in PACKAGES:
        paths.append(generate_pdf(pkg, patient_name))
    print("\nDone.")
    return paths


if __name__ == "__main__":
    main(patient_name="[Patient Name]")
