"""
Master product/service catalog with marketing-focused names and descriptions.
Single source of truth for both the Excel file and the proposal generator.
"""

# ============================================================
# CATALOG STRUCTURE
# Each item: (id, name, description, category, price_eur, price_try)
# ============================================================

# ---- 1. PACKAGES ----------------------------------------------
PACKAGES = [
    {
        "id": "E4001",
        "name": "MaxDensity Essential",
        "subtitle": "Hair Restoration",
        "description": (
            "Our foundational hair restoration experience. Up to 7,000 grafts in a single session, "
            "performed by our specialist team using the most suitable Sapphire FUE or DHI technique "
            "for your individual case. Engineered for natural-looking density that grows with you."
        ),
        "category": "Hair",
        "price_eur": 1600,
        "price_try": 75000,
        "stay": "—",
    },
    {
        "id": "E4002",
        "name": "MaxDensity Complete",
        "subtitle": "Hair Restoration with Stay",
        "description": (
            "Everything in Essential — up to 7,000 grafts via Sapphire FUE or DHI — plus 3 nights "
            "of curated accommodation in Istanbul. From the airport pickup to your post-op morning, "
            "we handle every detail so you can focus entirely on resting and recovering."
        ),
        "category": "Hair",
        "price_eur": 1800,
        "price_try": 85000,
        "stay": "3 Nights",
    },
    {
        "id": "E4003",
        "name": "MaxDensity Signature",
        "subtitle": "Hair Restoration, Stay & Skin Renewal",
        "description": (
            "Our flagship package. The complete MaxDensity experience combined with Fibroblast Stem "
            "Cell Therapy — a non-surgical regenerative treatment that activates your own collagen "
            "production for firmer skin and a refreshed appearance. The result you came for, refined further."
        ),
        "category": "Hair",
        "price_eur": 2100,
        "price_try": 100000,
        "stay": "3 Nights",
    },
]

# ---- 2. STANDALONE PROCEDURES ---------------------------------
STANDALONE = [
    {
        "id": "E4004",
        "name": "Beard Restoration",
        "description": (
            "Sculpt a fuller, more defined beard. FUE-harvested follicles are transplanted into "
            "patchy or thinning areas at the precise angle of natural growth, for results that "
            "age beautifully alongside you."
        ),
        "category": "Hair",
        "price_eur": None,  # quoted on consultation
        "price_try": None,
    },
    {
        "id": "E4005",
        "name": "Eyebrow Restoration",
        "description": (
            "Reframe your face with hand-placed grafts. Each follicle is positioned at the natural "
            "angle of brow growth for a soft, dense, and architecturally balanced result."
        ),
        "category": "Hair",
        "price_eur": None,
        "price_try": None,
    },
]

# ---- 3. FREE SERVICES (included in every transplant) ----------
FREE_SERVICES = [
    {
        "id": "E9017",
        "name": "Online Consultation",
        "description": (
            "A private 30-minute consultation with our medical coordinator to review your photos, "
            "assess your case, discuss your goals, and outline the right approach for you. "
            "Provided complimentary, before any commitment."
        ),
        "category": "General Services",
        "price_eur": 100,
    },
    {
        "id": "E9001",
        "name": "Airport Pick-Up",
        "description": (
            "A driver waits for you the moment you land. We greet you, handle your bags, and take "
            "you directly to your hotel — no queues, no taxis, no navigating a new city after a flight."
        ),
        "category": "General Services",
        "price_eur": 100,
    },
    {
        "id": "E9002",
        "name": "VIP Transfer",
        "description": (
            "Private vehicle transfers between your hotel, the clinic, and your departure point. "
            "On your schedule, every day of your stay — comfort and discretion as standard."
        ),
        "category": "General Services",
        "price_eur": 150,
    },
    {
        "id": "E9003",
        "name": "Local Anesthesia",
        "description": (
            "Your procedure is performed under local anaesthesia using gentle, modern techniques "
            "to keep you comfortable, alert, and free of pain throughout. No general anaesthesia required."
        ),
        "category": "General Services",
        "price_eur": 250,
    },
    {
        "id": "E9006",
        "name": "Doctor Examination",
        "description": (
            "A thorough in-person examination on the day of your procedure: scalp analysis, hairline "
            "design, donor area assessment, and a final treatment plan tailored to your specific case."
        ),
        "category": "General Services",
        "price_eur": 100,
    },
    {
        "id": "E9005",
        "name": "1 Year Post-Operative Follow-Up",
        "description": (
            "A full year of structured follow-up consultations — at month 1, 3, 6, and 12 — so we "
            "can monitor your growth, adjust your routine, and answer every question that arises along the way."
        ),
        "category": "General Services",
        "price_eur": 0,
    },
    {
        "id": "E9007",
        "name": "Warranty Certificate",
        "description": (
            "A written guarantee on the longevity of your transplanted grafts. We stand behind our "
            "work — and this paper, signed by our medical director, says so."
        ),
        "category": "General Services",
        "price_eur": 0,
    },
    {
        "id": "E9008",
        "name": "Translation Service",
        "description": (
            "Translation support in your language across consultations, the procedure, and aftercare. "
            "Nothing gets lost between you and our team."
        ),
        "category": "General Services",
        "price_eur": 0,
    },
    {
        "id": "E4104",
        "name": "After-Care Package",
        "description": (
            "Everything you need to recover well, packed and ready: prescribed medication, specialist "
            "shampoo and lotion, a protective hat, supportive travel pillow, hair bandage, and detailed "
            "written care instructions in your language."
        ),
        "category": "Hair",
        "price_eur": 0,
    },
]

# ---- 4. PROCEDURE ENHANCEMENT ADD-ONS -------------------------
PROCEDURE_ADDONS = [
    {
        "id": "E4006",
        "name": "Chest Hair Follicle Extraction",
        "description": (
            "Expand your donor area. When scalp donor capacity isn't sufficient for your goals, "
            "healthy follicles harvested from the chest can fill in heavy-density requirements "
            "without compromising your back-of-head reserves."
        ),
        "category": "Hair",
        "price_eur": 650,
    },
    {
        "id": "E4007",
        "name": "Beard Hair Follicle Extraction",
        "description": (
            "Beard-area follicles produce thicker, coarser hairs — particularly useful for crown "
            "reconstruction and adding visual density in mature hairlines where coverage matters most."
        ),
        "category": "Hair",
        "price_eur": 650,
    },
    {
        "id": "E9004",
        "name": "Sedation",
        "description": (
            "For patients who prefer to relax through the procedure — a controlled, IV-administered "
            "sedation supervised by an anaesthesiologist. You stay calm and comfortable throughout, "
            "with quick recovery afterwards."
        ),
        "category": "General Services",
        "price_eur": 500,
    },
]

# ---- 5. MEDICAL AESTHETIC ADD-ONS -----------------------------
MEDICAL_AESTHETIC = [
    {
        "id": "E3601",
        "name": "Ozone Therapy",
        "description": (
            "An IV ozone session that supports oxygenation, immune response, and circulation — "
            "promoting faster recovery and stronger graft uptake in the critical early days post-op."
        ),
        "category": "Medical Aesthetic",
        "price_eur": 250,
    },
    {
        "id": "E3602",
        "name": "Glutathione and Vitamin C",
        "description": (
            "An IV cocktail combining the body's master antioxidant with high-dose vitamin C. "
            "Brightens skin tone, supports detoxification, and accelerates tissue repair after surgery."
        ),
        "category": "Medical Aesthetic",
        "price_eur": 300,
    },
    {
        "id": "E3603",
        "name": "Redox Vitamin C",
        "description": (
            "A targeted IV vitamin C therapy for collagen synthesis, immune support, and luminous "
            "skin — a refined boost to your overall recovery and a glow you'll feel before you see."
        ),
        "category": "Medical Aesthetic",
        "price_eur": 200,
    },
    {
        "id": "E3604",
        "name": "Stem Cell Therapy — Alloblast",
        "description": (
            "Advanced regenerative therapy using ethically-sourced allogeneic stem cells. Stimulates "
            "tissue regeneration, activates dormant follicles, and may enhance overall graft outcome "
            "and density. Our most premium regenerative option."
        ),
        "category": "Medical Aesthetic",
        "price_eur": 2300,
    },
    {
        "id": "E3605",
        "name": "Stem Cell Therapy — Fibroblast",
        "description": (
            "A regenerative micro-injection therapy that activates your own fibroblasts to produce "
            "collagen and elastin. Firmer skin, improved scalp health, and a more youthful appearance "
            "— often paired with hair restoration for compounded benefits."
        ),
        "category": "Medical Aesthetic",
        "price_eur": 700,
    },
    {
        "id": "E3001",
        "name": "Hair PRP Treatment",
        "description": (
            "Platelet-Rich Plasma drawn from your own blood, concentrated, and injected into the scalp. "
            "Strengthens existing follicles and creates the optimal biochemical environment for "
            "transplanted grafts to thrive."
        ),
        "category": "Medical Aesthetic",
        "price_eur": 100,
    },
]

# ---- 6. HAIR GROW SETS ----------------------------------------
HAIR_GROW_SETS = [
    {
        "id": "E6001",
        "name": "Hair Grow Set — 1 Month",
        "description": (
            "A one-month aftercare kit: clinical multivitamins, specialist shampoo, hair serum, "
            "and one mesotherapy + PRP session. The starter pack for nurturing new growth."
        ),
        "category": "Products",
        "price_eur": 185,
    },
    {
        "id": "E6007",
        "name": "Hair Grow Set — 3 Months",
        "description": (
            "Three months of consistent support — extended supply of multivitamins, shampoo and "
            "serum, plus three mesotherapy + PRP sessions to actively guide the early growth phase."
        ),
        "category": "Products",
        "price_eur": 500,
    },
    {
        "id": "E6008",
        "name": "Hair Grow Set — 6 Months",
        "description": (
            "Half a year of clinical-grade support through the most active growth window. Six months "
            "of products plus six mesotherapy + PRP sessions — at the period your follicles benefit most."
        ),
        "category": "Products",
        "price_eur": 900,
    },
    {
        "id": "E6009",
        "name": "Hair Grow Set — 12 Months",
        "description": (
            "A full year of structured aftercare — every product, every session, every checkpoint "
            "to maximize density and longevity. Our most committed support program for the patients "
            "who want every advantage."
        ),
        "category": "Products",
        "price_eur": 1350,
    },
]

# ---- 7. HOTELS ------------------------------------------------
# Each entry: hotel_name, stars, description, list of (sku_id, room_type, price_eur)
HOTELS = [
    {
        "name": "Park Inn by Radisson Istanbul Atatürk Airport",
        "stars": 4,
        "description": (
            "Modern 4-star comfort just minutes from the airport. Soundproofed rooms, a generous "
            "breakfast spread, and a no-fuss base for travellers who value efficiency and rest."
        ),
        "rooms": [
            ("E8153", "Single Room (Breakfast Included)", 90),
            ("E8154", "Double Room (Breakfast Included)", 90),
            ("E8155", "Triple Room (Breakfast Included)", 110),
        ],
    },
    {
        "name": "Mayi Hotel",
        "stars": 4,
        "description": (
            "A quietly elegant 4-star boutique hotel near the clinic. Modern interiors, a thoughtful "
            "breakfast, and the kind of warm Turkish hospitality that makes Istanbul feel familiar."
        ),
        "rooms": [
            ("E8150", "Single Room (Breakfast Included)", 90),
            ("E8151", "Double Room (Breakfast Included)", 90),
            ("E8152", "Triple Room (Breakfast Included)", 110),
        ],
    },
    {
        "name": "Serenity Comfort Hotel",
        "stars": 4,
        "description": (
            "A 4-star sanctuary built around restful recovery. Calm interiors, a healthy breakfast "
            "selection, and proximity to the clinic for stress-free check-ins."
        ),
        "rooms": [
            ("E8147", "Single Room (Breakfast Included)", 90),
            ("E8148", "Double Room (Breakfast Included)", 90),
            ("E8149", "Triple Room (Breakfast Included)", 110),
        ],
    },
    {
        "name": "TRYP by Wyndham Topkapı",
        "stars": 4,
        "description": (
            "Contemporary 4-star Wyndham property in the historic Topkapı district. Polished interiors, "
            "full breakfast, and easy walking access to old-city Istanbul on your rest days."
        ),
        "rooms": [
            ("E8156", "Single Room (Breakfast Included)", 100),
            ("E8157", "Double Room (Breakfast Included)", 100),
            ("E8158", "Triple Room (Breakfast Included)", 125),
        ],
    },
    {
        "name": "Grand Harilton Hotel",
        "stars": 4,
        "description": (
            "Refined 4-star lodging steps from major attractions. Spacious rooms, a generous breakfast, "
            "and the right balance of comfort and culture for patients who want to explore."
        ),
        "rooms": [
            ("E8135", "Single Room (Breakfast Included)", 110),
            ("E8136", "Double Room (Breakfast Included)", 110),
            ("E8137", "Triple Room (Breakfast Included)", 135),
        ],
    },
    {
        "name": "Holiday Inn City Hotel Topkapı",
        "stars": 4,
        "description": (
            "Reliable 4-star international standard at a central Topkapı address. Breakfast included, "
            "dependable comfort, and walking-distance city access for an easy stay."
        ),
        "rooms": [
            ("E8132", "Single Room (Breakfast Included)", 110),
            ("E8133", "Double Room (Breakfast Included)", 110),
            ("E8134", "Triple Room (Breakfast Included)", 120),
        ],
    },
    {
        "name": "Hilton Bakırköy Sea View",
        "stars": 5,
        "description": (
            "Five-star Hilton overlooking the Marmara Sea. Marble lobbies, executive lounges, "
            "sea-view rooms — the elevated end of your stay options, for patients who want their "
            "recovery in considered luxury."
        ),
        "rooms": [
            ("E8116", "Single Room (Breakfast Included)", 160),
            ("E8117", "Double Room (Breakfast Included)", 180),
            ("E8118", "Triple Room (Breakfast Included)", 200),
        ],
    },
    {
        "name": "Natural Exclusive Suites",
        "stars": 5,
        "description": (
            "Our own 5-star private suites, two minutes from the clinic. Designed by us, for our "
            "patients — every detail tuned for recovery, privacy, and quiet luxury. Our most personal "
            "accommodation option."
        ),
        "rooms": [
            ("E8001", "Standard Suite (Breakfast Included)", 150),
            ("E8002", "Triple Suite (Breakfast Included)", 200),
        ],
    },
]


# ============================================================
# COMPOSITE LISTS for proposal building
# ============================================================
def all_items_flat():
    """Returns flat list of all sellable items for lookup."""
    items = {}
    for p in PACKAGES:
        items[p["id"]] = p
    for s in STANDALONE + FREE_SERVICES + PROCEDURE_ADDONS + MEDICAL_AESTHETIC + HAIR_GROW_SETS:
        items[s["id"]] = s
    for h in HOTELS:
        for sku_id, room_name, price in h["rooms"]:
            items[sku_id] = {
                "id": sku_id,
                "name": f"{h['name']} — {room_name}",
                "description": h["description"],
                "category": "Accommodation",
                "price_eur": price,
                "stars": h["stars"],
            }
    return items
