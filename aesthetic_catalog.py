"""
natural.clinic — Aesthetic Treatment Catalog
Marketing-focused names + descriptions for surgical aesthetic procedures.

Pricing model:
- Single procedure: base price already includes (Turkey Stay nights × €90) accommodation
- Combination: highest-priced procedure at full price, others at 50%, plus 8 nights × €90 included
- J Plasma: always charged at full price, never discounted, never combined
"""

ACCOMMODATION_RATE = 90  # EUR per night
COMBINED_STAY_NIGHTS = 8
COMBINED_DISCOUNT_PCT = 50  # secondary procedures at 50%

# ============================================================
# 1. BREAST PROCEDURES
# ============================================================
BREAST = [
    {"id": "E2001", "name": "Breast Augmentation — Round Implant",
     "description": "Round silicone implants for fuller, balanced upper-pole projection. The most-requested breast aesthetic — refined surgical technique, natural dynamic movement.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 4000},
    {"id": "E2002", "name": "Breast Augmentation — Anatomical (Drop) Implant",
     "description": "Tear-drop shaped implants for a more naturally tapered silhouette. Recommended when subtlety and anatomical realism matter most.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 4500},
    {"id": "E2003", "name": "Breast Lift (Mastopexy)",
     "description": "Reshapes and elevates the breast tissue without implants. The right choice when volume is sufficient but lift and projection need restoring.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 3500},
    {"id": "E2004", "name": "Breast Reduction with Lift",
     "description": "Reduction mammoplasty combined with mastopexy. Relieves physical discomfort while restoring proportional, lifted shape — performed together as one procedure.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 3500},
    {"id": "E2005", "name": "Augmentation Mastopexy — Round Implant",
     "description": "Lift and augmentation in one operation, using round implants. The combined solution when both projection and elevation are needed.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 4500},
    {"id": "E2006", "name": "Augmentation Mastopexy — Drop Implant",
     "description": "Lift and augmentation combined, using anatomical drop implants for a discreet, naturally-tapered result.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 4900},
    {"id": "E2007", "name": "Nipple & Areola Aesthetics",
     "description": "Refinement of the nipple-areola complex under general anaesthesia — corrects asymmetry, projection, or size for refined finish.",
     "stay_nights": 5, "hospital": "1 Night", "base_price": 2500},
    {"id": "E2008", "name": "Breast Implant Removal",
     "description": "Safe removal of existing breast implants, with or without replacement. Capsule management and tissue restoration as required.",
     "stay_nights": 5, "hospital": "1 Night", "base_price": 4500},
    {"id": "E2009", "name": "Breast Implant Exchange — Round",
     "description": "Replacement of existing implants with new round implants — for size change, capsule issues, or refresh after years.",
     "stay_nights": 5, "hospital": "1 Night", "base_price": 4000},
    {"id": "E2010", "name": "Breast Fat Transfer",
     "description": "Natural enhancement using your own purified fat — harvested via liposuction and grafted to the breast. Implant-free augmentation.",
     "stay_nights": 5, "hospital": "1 Night", "base_price": 2500},
    {"id": "E2011", "name": "Gynecomastia (Liposuction)",
     "description": "Treatment of male breast tissue using classical liposuction. Restores a defined, masculine chest contour.",
     "stay_nights": 5, "hospital": "1 Night", "base_price": 3500},
    {"id": "E2012", "name": "Gynecomastia (Vaser Liposuction)",
     "description": "Vaser-assisted liposuction for refined definition and skin tightening. The technique of choice for athletic or sculpted results.",
     "stay_nights": 5, "hospital": "1 Night", "base_price": 3500},
    {"id": "E2013", "name": "Gynecomastia (Glandular Excision)",
     "description": "Direct surgical removal of dense glandular tissue when liposuction alone cannot achieve full correction.",
     "stay_nights": 5, "hospital": "1 Night", "base_price": 3500},
    {"id": "E2014", "name": "Gynecomastia (Slim Liposuction)",
     "description": "Refined slim-cannula technique for precise contouring with minimal trauma — for already-lean patients.",
     "stay_nights": 5, "hospital": "1 Night", "base_price": 3500},
    {"id": "E2015", "name": "Six-Pack Sculpting (Vaser HD)",
     "description": "High-definition Vaser sculpting that reveals the underlying abdominal anatomy. Athletic, photo-ready definition for committed patients.",
     "stay_nights": 5, "hospital": "1 Night", "base_price": 7000},
]

# ============================================================
# 2. RHINOPLASTY
# ============================================================
RHINOPLASTY = [
    {"id": "E2101", "name": "Rhinoplasty",
     "description": "Comprehensive nasal aesthetic surgery — reshaping the bridge, tip, and nostrils for facial harmony. Performed by our specialist surgical team.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 3000},
    {"id": "E2103", "name": "Complex Rhinoplasty",
     "description": "Advanced rhinoplasty for revision cases, ethnic refinement, or rib cartilage grafting. Addresses cases that require structural rebuilding.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 4000},
]

# ============================================================
# 3. FACE PROCEDURES
# ============================================================
FACE = [
    {"id": "E2201", "name": "Hollywood Cheek (Bichectomy)",
     "description": "Removal of buccal fat pads for refined cheekbone definition and sculpted lower-face contour. Subtle, permanent, transformative.",
     "stay_nights": 5, "hospital": "0.5 Night", "base_price": 2200},
    {"id": "E2202", "name": "Blepharoplasty — Upper or Lower Eyelid",
     "description": "Eyelid rejuvenation for one set of lids (upper or lower). Removes excess skin and fat for a brighter, more rested look.",
     "stay_nights": 5, "hospital": "0.5 Night", "base_price": 2400},
    {"id": "E2203", "name": "Blepharoplasty — Four-Lid",
     "description": "Comprehensive rejuvenation of all four eyelids in a single procedure — the complete refresh of the eye area.",
     "stay_nights": 5, "hospital": "0.5 Night", "base_price": 2900},
    {"id": "E2204", "name": "Almond Eye Surgery (Canthoplasty)",
     "description": "Lateral canthal repositioning and temporal lift to create the elongated, almond-shaped eye contour.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 3400},
    {"id": "E2205", "name": "Eyebrow Lift Surgery",
     "description": "Surgical elevation of the brow line — opens the upper face, restores youthful arch, refreshes expression.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 2300},
    {"id": "E2206", "name": "Facelift with Temporal Lift",
     "description": "Comprehensive lower-face and neck rejuvenation, combined with temporal lift for harmonized full-face refresh.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 5000},
    {"id": "E2207", "name": "Mid-Face Lift",
     "description": "Targeted elevation of the mid-face — restores cheek volume position and softens the nasolabial transition.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 3600},
    {"id": "E2208", "name": "Forehead Lift",
     "description": "Surgical smoothing of forehead lines and elevation of the brow position. Refreshes the upper third of the face.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 2800},
    {"id": "E2209", "name": "Neck Lift",
     "description": "Targeted neck rejuvenation — addresses laxity, banding, and submental fullness for a defined jaw-to-neck transition.",
     "stay_nights": 7, "hospital": "0.5 Night", "base_price": 4000},
    {"id": "E2210", "name": "Chin Aesthetics — Silicone Implant + Screws",
     "description": "Permanent chin augmentation using a silicone implant fixed with two screws. Restores facial proportion and profile balance.",
     "stay_nights": 5, "hospital": "0.5 Night", "base_price": 4200},
    {"id": "E2211", "name": "Lip Lift",
     "description": "Subtle surgical shortening of the philtrum to reveal more upper lip and create a more youthful, refined smile line.",
     "stay_nights": 0, "hospital": "—", "base_price": 2300},
    {"id": "E2212", "name": "Cheek Augmentation — Bone Implant",
     "description": "Permanent cheek augmentation with implants secured directly to the bone. The most stable, long-term enhancement option.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 5000},
    {"id": "E2213", "name": "Cheek Augmentation — Silicone",
     "description": "Cheek enhancement with shaped silicone implants — refined contouring, predictable result, refined finish.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 3000},
    {"id": "E2214", "name": "Otoplasty (General Anaesthesia)",
     "description": "Ear pinning surgery under general anaesthesia — corrects prominent or asymmetric ears, refined results that age well.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 2300},
    {"id": "E2215", "name": "Otoplasty (Local Anaesthesia)",
     "description": "Ear pinning under local anaesthesia — same refined surgical technique with shorter recovery and lower hospital stay.",
     "stay_nights": 7, "hospital": "0.5 Night", "base_price": 2200},
    {"id": "E2216", "name": "Dimple Creation (Gambing)",
     "description": "Surgical creation of natural-looking cheek dimples — a subtle, charming refinement that's permanent.",
     "stay_nights": 5, "hospital": "0.5 Night", "base_price": 2400},
    {"id": "E2217", "name": "Temple Lift",
     "description": "Targeted temporal lifting that elevates the outer brow and lateral eye — opens the upper face with minimal downtime.",
     "stay_nights": 5, "hospital": "0.5 Night", "base_price": 2300},
]

# ============================================================
# 4. LIPOSUCTION
# ============================================================
LIPOSUCTION_CLASSIC = [
    {"id": "E2301", "name": "Liposuction — 1 Area", "areas": 1,
     "description": "Targeted classical liposuction of one body zone for refined contouring.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 2500},
    {"id": "E2302", "name": "Liposuction — 2 Areas", "areas": 2,
     "description": "Two-zone classical liposuction for balanced, refined silhouette improvement.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 3100},
    {"id": "E2303", "name": "Liposuction — 3 Areas", "areas": 3,
     "description": "Three-zone classical liposuction for comprehensive trunk and limb sculpting.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 3700},
    {"id": "E2304", "name": "Liposuction — 4 Areas", "areas": 4,
     "description": "Four-zone classical liposuction — significant contouring across multiple body regions.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 4300},
    {"id": "E2305", "name": "Liposuction — 5 Areas", "areas": 5,
     "description": "Five-zone classical liposuction for extensive whole-body refinement.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 4900},
    {"id": "E2306", "name": "Liposuction — 6 Areas", "areas": 6,
     "description": "Six-zone classical liposuction for transformative full-body sculpting.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 5500},
    {"id": "E2307", "name": "Liposuction — 7 Areas", "areas": 7,
     "description": "Seven-zone classical liposuction — comprehensive, dramatic contour transformation.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 6100},
    {"id": "E2308", "name": "Liposuction — 8 Areas", "areas": 8,
     "description": "Eight-zone classical liposuction — our most extensive single-session contouring procedure.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 6800},
]

LIPOSUCTION_VASER = [
    {"id": "E2309", "name": "Vaser Liposuction — 1 Area", "areas": 1,
     "description": "Ultrasound-assisted Vaser liposuction for one zone — refined definition and skin retraction.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 2500},
    {"id": "E2310", "name": "Vaser Liposuction — 2 Areas", "areas": 2,
     "description": "Two-zone Vaser liposuction with skin tightening benefits.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 3100},
    {"id": "E2311", "name": "Vaser Liposuction — 3 Areas", "areas": 3,
     "description": "Three-zone Vaser liposuction for refined, defined silhouette work.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 3700},
    {"id": "E2312", "name": "Vaser Liposuction — 4 Areas", "areas": 4,
     "description": "Four-zone Vaser liposuction — refined contouring with skin retraction across multiple regions.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 4300},
    {"id": "E2313", "name": "Vaser Liposuction — 5 Areas", "areas": 5,
     "description": "Five-zone Vaser liposuction for extensive refined sculpting.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 4900},
    {"id": "E2314", "name": "Vaser Liposuction — 6 Areas", "areas": 6,
     "description": "Six-zone Vaser liposuction for transformative whole-body refinement.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 5500},
    {"id": "E2315", "name": "Vaser Liposuction — 7 Areas", "areas": 7,
     "description": "Seven-zone Vaser liposuction — the refined choice for athletic definition.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 6100},
    {"id": "E2316", "name": "Vaser Liposuction — 8 Areas", "areas": 8,
     "description": "Eight-zone Vaser liposuction — comprehensive, athletic-grade contour transformation.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 6700},
]

# ============================================================
# 5. OTHER BODY CONTOURING
# ============================================================
BODY_OTHER = [
    {"id": "E2325", "name": "Double Chin Laser Liposuction",
     "description": "Targeted laser liposuction of the submental area under general anaesthesia. Defines the jawline in a single short session.",
     "stay_nights": 3, "hospital": "5–6 Hours", "base_price": 2500},
    {"id": "E2326", "name": "Fat Grafting — Small Area",
     "description": "Fat grafting to lips, vagina, or hands. Includes the harvesting liposuction to obtain refined fat.",
     "stay_nights": 3, "hospital": "5–6 Hours", "base_price": 2000},
    {"id": "E2327", "name": "Fat Grafting — Large Area",
     "description": "Fat grafting to face, breast, or penis. Includes the harvesting liposuction needed for volume work.",
     "stay_nights": 3, "hospital": "5–6 Hours", "base_price": 2500},
]

# ============================================================
# 6. TUMMY & BBL
# ============================================================
TUMMY_BBL = [
    {"id": "E2401", "name": "Full Abdominoplasty",
     "description": "Complete abdominal stretch — removes excess skin, repairs muscle separation, and restores a flat, refined contour.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 4000},
    {"id": "E2403", "name": "Full Abdominoplasty + Vaser Liposuction (3 Zones)",
     "description": "Abdominoplasty combined with three-zone Vaser sculpting for defined, photo-ready trunk transformation.",
     "stay_nights": 7, "hospital": "2 Nights", "base_price": 5000},
    {"id": "E2405", "name": "Butt Lift with Gluteal Implant",
     "description": "Permanent buttock augmentation using shaped silicone implants. The most durable, definitive option for projection.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 8000},
    {"id": "E2406", "name": "Brazilian Butt Lift (BBL)",
     "description": "Three-zone liposuction harvest combined with fat injection to the buttocks. Natural enhancement using your own tissue.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 5000},
    {"id": "E2407", "name": "Buttock Lift Surgery",
     "description": "Surgical lift of the buttock tissue for elevation, firmness, and shape — addresses laxity from weight loss or aging.",
     "stay_nights": 7, "hospital": "1 Night", "base_price": 4000},
]

# ============================================================
# 7. BODY LIFT (LIMB & TRUNK)
# ============================================================
BODY_LIFT = [
    {"id": "E2501", "name": "Arm Lift (Brachioplasty)",
     "description": "Removes excess skin and tightens the upper arm contour — refined, lifted definition from shoulder to elbow.",
     "stay_nights": 0, "hospital": "1 Night", "base_price": 3200},
    {"id": "E2502", "name": "Hand Rejuvenation",
     "description": "Hand rejuvenation under general anaesthesia — addresses volume loss and skin quality on the back of the hands.",
     "stay_nights": 0, "hospital": "—", "base_price": 2000},
    {"id": "E2503", "name": "Leg Lift",
     "description": "Surgical lifting of the lower leg contour after weight loss or aging — restores a defined silhouette.",
     "stay_nights": 0, "hospital": "1 Night", "base_price": 3200},
    {"id": "E2504", "name": "Thigh Lift",
     "description": "Inner-thigh skin tightening and contouring — refines the upper-leg silhouette for a defined transition from hip to knee.",
     "stay_nights": 0, "hospital": "1 Night", "base_price": 3200},
    {"id": "E2505", "name": "Back Lift",
     "description": "Removal of upper-back skin laxity for a refined, smooth contour — particularly suited to post-weight-loss patients.",
     "stay_nights": 0, "hospital": "1 Night", "base_price": 3500},
    {"id": "E2506", "name": "Penis Enlargement",
     "description": "Surgical enhancement procedure for length and girth — performed by our specialist team under general anaesthesia.",
     "stay_nights": 4, "hospital": "—", "base_price": 3000},
    {"id": "E2507", "name": "Penis Prosthesis",
     "description": "Implantable penile prosthesis for erectile function restoration — discreet, durable, and life-changing for the right candidate.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 7000},
]

# ============================================================
# 8. INTIMATE & SPECIAL
# ============================================================
INTIMATE = [
    {"id": "E2601", "name": "Labiaplasty",
     "description": "Refined surgical reshaping of the labia minora for both aesthetic and functional comfort. Recovery is brief, results are subtle and permanent.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 3000},
    {"id": "E2602", "name": "Vaginoplasty (Vaginal Rejuvenation)",
     "description": "Surgical tightening and rejuvenation of the vaginal canal under general anaesthesia. Restores tone and addresses post-pregnancy changes.",
     "stay_nights": 4, "hospital": "1 Night", "base_price": 3200},
    {"id": "E2603", "name": "Circumcision",
     "description": "Adult circumcision performed by our specialist surgical team — discreet, quick recovery, refined technique.",
     "stay_nights": 4, "hospital": "—", "base_price": 1200},
]

SPECIAL = [
    {"id": "E11102", "name": "Egg Retrieval (OPU)",
     "description": "Ovum pick-up procedure for IVF or egg-freezing programs. Performed by our specialist reproductive team in fully-equipped facilities.",
     "stay_nights": 0, "hospital": "—", "base_price": 5500},
]

# ============================================================
# 9. J PLASMA — special pricing rule
# ============================================================
J_PLASMA = {
    "id": "E2317",
    "name": "J Plasma Treatment",
    "description": "Helium plasma skin tightening performed together with liposuction. Activates collagen production and dramatically retracts skin in a single session.",
    "stay_nights": 0,
    "hospital": "—",
    "base_price": 1500,
    "rule": "Always charged at full price. Never included in combination discounts.",
}


# ============================================================
# All-items lookup
# ============================================================
def all_aesthetic_items_flat():
    items = {}
    all_lists = (BREAST + RHINOPLASTY + FACE
                 + LIPOSUCTION_CLASSIC + LIPOSUCTION_VASER
                 + BODY_OTHER + TUMMY_BBL + BODY_LIFT
                 + INTIMATE + SPECIAL)
    for s in all_lists:
        items[s["id"]] = s
    items[J_PLASMA["id"]] = J_PLASMA
    return items


# ============================================================
# Pricing engine
# ============================================================
def price_combination(item_ids, with_j_plasma=False):
    """
    Compute the bundled price for a combination of aesthetic procedures.

    Rules:
    - Highest-priced procedure: 100% of base price
    - All other procedures: 50% of base price
    - J Plasma: always full price, never discounted, never affects combination math
    - Single procedure: base price already includes accommodation (Turkey Stay × 90)
    - Combination: 8 nights × 90 = 720 EUR accommodation included in the bundled total
    - The base prices in the catalog already include accommodation, so the
      "with combination" total replaces individual stay charges with the
      8-night combination charge.

    Returns dict with breakdown.
    """
    catalog = all_aesthetic_items_flat()
    items = []
    for iid in item_ids:
        it = catalog.get(iid)
        if not it:
            continue
        items.append(it)

    if not items:
        return None

    # Sort by base price descending — most expensive at full price
    items_sorted = sorted(items, key=lambda x: x["base_price"], reverse=True)

    is_combination = len(items) > 1

    breakdown = []
    if is_combination:
        # Highest at full
        primary = items_sorted[0]
        breakdown.append({
            "id": primary["id"],
            "name": primary["name"],
            "base": primary["base_price"],
            "applied": primary["base_price"],
            "rule": "Primary — full price",
        })
        for other in items_sorted[1:]:
            applied = other["base_price"] // 2
            breakdown.append({
                "id": other["id"],
                "name": other["name"],
                "base": other["base_price"],
                "applied": applied,
                "rule": "Secondary — 50%",
            })
    else:
        # Single procedure
        only = items_sorted[0]
        breakdown.append({
            "id": only["id"],
            "name": only["name"],
            "base": only["base_price"],
            "applied": only["base_price"],
            "rule": "Single procedure",
        })

    # J Plasma — always full, separate
    j_plasma_total = 0
    if with_j_plasma:
        j_plasma_total = J_PLASMA["base_price"]
        breakdown.append({
            "id": J_PLASMA["id"],
            "name": J_PLASMA["name"],
            "base": J_PLASMA["base_price"],
            "applied": J_PLASMA["base_price"],
            "rule": "J Plasma — always full price",
        })

    procedure_subtotal = sum(b["applied"] for b in breakdown)

    # Accommodation logic
    if is_combination:
        accommodation_nights = COMBINED_STAY_NIGHTS
        accommodation_label = f"{COMBINED_STAY_NIGHTS} nights (combination)"
    else:
        accommodation_nights = items_sorted[0]["stay_nights"]
        accommodation_label = f"{accommodation_nights} nights (single procedure)"

    accommodation_value = accommodation_nights * ACCOMMODATION_RATE

    return {
        "breakdown": breakdown,
        "is_combination": is_combination,
        "with_j_plasma": with_j_plasma,
        "procedure_total": procedure_subtotal,
        "accommodation_nights": accommodation_nights,
        "accommodation_value": accommodation_value,
        "accommodation_label": accommodation_label,
        "grand_total": procedure_subtotal,  # accommodation is already in base prices
        "items": items,
    }
