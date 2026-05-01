"""
Dental treatment catalog with marketing-focused names and descriptions.
Single source of truth for the Excel and the dental proposal generator.
"""

# ============================================================
# 1. SIGNATURE TREATMENT PACKAGES — pre-bundled offerings
# ============================================================
DENTAL_PACKAGES = [
    {
        "id": "DP-ESS",
        "name": "Hollywood Smile",
        "subtitle": "Veneers — Two Jaws (16–20 Veneers)",
        "description": (
            "A full smile transformation using ultra-thin E-Max or Zirconia veneers across "
            "your visible upper and lower teeth. Includes initial digital smile design, "
            "preparation, temporary teeth, and final placement. The most-requested aesthetic "
            "treatment we offer — designed for symmetry, brightness, and natural translucency."
        ),
        "category": "Dental",
        "price_eur": 3200,  # 16 × E-Max (€200) at packaged rate
        "stay": "5 Nights",
        "treatment_type": "veneers",
    },
    {
        "id": "DP-AO4",
        "name": "All-on-4 Restoration",
        "subtitle": "Full-Arch Implant Bridge — Single Jaw",
        "description": (
            "Replace a full arch of missing or failing teeth with just four strategically-"
            "placed implants supporting a fixed prosthesis. Two visits to Istanbul: surgery "
            "and immediate temporary teeth on visit one, permanent zirconia bridge on visit two. "
            "A life-changing option for patients facing extensive tooth loss."
        ),
        "category": "Dental",
        "price_eur": 3250,  # Swiss All-on-4 base price
        "stay": "4 + 6–7 Nights",
        "treatment_type": "all-on-4",
    },
    {
        "id": "DP-AO6",
        "name": "All-on-6 Restoration",
        "subtitle": "Full-Arch Implant Bridge — Single Jaw",
        "description": (
            "Six implants for maximum stability and bite force, particularly suited to patients "
            "with adequate bone or who want the strongest possible foundation. Same two-visit "
            "structure as All-on-4, with a more robust load distribution across the arch."
        ),
        "category": "Dental",
        "price_eur": 3700,  # Swiss All-on-6 base
        "stay": "4 + 6–7 Nights",
        "treatment_type": "all-on-6",
    },
    {
        "id": "DP-FULL",
        "name": "Full-Mouth Reconstruction",
        "subtitle": "All-on-4 Both Jaws",
        "description": (
            "Complete oral rehabilitation: All-on-4 implant bridges in both upper and lower "
            "jaws. The definitive solution for full-mouth tooth loss — restoring function, "
            "aesthetics, and confidence in a single treatment journey."
        ),
        "category": "Dental",
        "price_eur": 6200,  # Swiss × 2
        "stay": "4 + 6–7 Nights",
        "treatment_type": "all-on-4-both",
    },
]

# ============================================================
# 2. SINGLE IMPLANTS — by brand
# ============================================================
SINGLE_IMPLANTS = [
    {"id": "E1002", "name": "Swiss Implant",
     "origin": "Switzerland", "tier": "Standard",
     "description": "Reliable Swiss-engineered titanium implant. Strong osseointegration, predictable outcomes, an excellent value choice for single-tooth restoration.",
     "price_eur": 230},
    {"id": "E1003", "name": "Osstem Implant",
     "origin": "Korea", "tier": "Premium",
     "description": "One of Asia's most-trusted implant systems. Refined surface technology, broad clinical track record, and a confident step up in long-term stability.",
     "price_eur": 400},
    {"id": "E1004", "name": "Hiossen Implant",
     "origin": "USA", "tier": "Premium",
     "description": "American-engineered titanium implant from the Osstem family. Optimized for fast osseointegration and reliable long-term performance.",
     "price_eur": 450},
    {"id": "E1005", "name": "Straumann Group Medentika",
     "origin": "Germany", "tier": "Premium+",
     "description": "German precision under the Straumann umbrella. Engineered tolerances, robust documentation, and a refined choice for patients who value provenance.",
     "price_eur": 600},
    {"id": "E1007", "name": "Nobel Biocare",
     "origin": "Switzerland", "tier": "Luxury",
     "description": "One of the world's most-respected implant brands. Decades of clinical evidence, advanced surface science, and the gold standard for complex cases.",
     "price_eur": 800},
    {"id": "E1006", "name": "Straumann SLActive",
     "origin": "Switzerland", "tier": "Luxury",
     "description": "The premium choice — Straumann's hydrophilic SLActive surface accelerates healing and is preferred for compromised bone, smokers, and demanding cases.",
     "price_eur": 900},
    {"id": "E1008", "name": "Zygoma Implant — Nobel",
     "origin": "Switzerland", "tier": "Specialist",
     "description": "Long-format implants anchored in the zygomatic (cheek) bone. The specialist solution when severe upper-jaw bone loss rules out conventional implants.",
     "price_eur": 2250},
    {"id": "E1009", "name": "Zygoma Implant — Straumann",
     "origin": "Switzerland", "tier": "Specialist",
     "description": "Straumann's zygomatic system. Engineered for severe maxillary atrophy, allowing patients to receive fixed teeth where bone grafting alone would not suffice.",
     "price_eur": 2250},
]

# ============================================================
# 3. IMPLANT PROSTHESIS — All-on-4 / All-on-6 / Zygoma
# ============================================================
IMPLANT_PROSTHESIS = [
    {"id": "E1012", "name": "Swiss · All-on-4 · Single Jaw", "price_eur": 3250,
     "description": "Four Swiss implants supporting a fixed prosthesis across one jaw."},
    {"id": "E1013", "name": "Osstem · All-on-4 · Single Jaw", "price_eur": 3400,
     "description": "Four Osstem implants supporting a fixed prosthesis across one jaw."},
    {"id": "E1014", "name": "Hiossen · All-on-4 · Single Jaw", "price_eur": 3600,
     "description": "Four Hiossen implants supporting a fixed prosthesis across one jaw."},
    {"id": "E1015", "name": "Medentika · All-on-4 · Single Jaw", "price_eur": 4200,
     "description": "Four Straumann Medentika implants — German precision in a full-arch setting."},
    {"id": "E1016", "name": "Nobel · All-on-4 · Single Jaw", "price_eur": 5000,
     "description": "Four Nobel Biocare implants — premium foundation for a permanent fixed bridge."},
    {"id": "E1017", "name": "Straumann · All-on-4 · Single Jaw", "price_eur": 5400,
     "description": "Four Straumann implants — the luxury benchmark for full-arch restoration."},
    {"id": "E1018", "name": "Swiss · All-on-6 · Single Jaw", "price_eur": 3700,
     "description": "Six Swiss implants — maximum stability and bite distribution across one jaw."},
    {"id": "E1019", "name": "Osstem · All-on-6 · Single Jaw", "price_eur": 4200,
     "description": "Six Osstem implants for a robust, premium full-arch restoration."},
    {"id": "E1020", "name": "Hiossen · All-on-6 · Single Jaw", "price_eur": 4500,
     "description": "Six Hiossen implants engineered for a powerful, long-lasting bite."},
    {"id": "E1021", "name": "Medentika · All-on-6 · Single Jaw", "price_eur": 5400,
     "description": "Six Straumann Medentika implants — German engineering across the entire arch."},
    {"id": "E1022", "name": "Nobel · All-on-6 · Single Jaw", "price_eur": 6600,
     "description": "Six Nobel Biocare implants for the most demanding full-arch cases."},
    {"id": "E1023", "name": "Straumann · All-on-6 · Single Jaw", "price_eur": 7200,
     "description": "Six Straumann implants — our flagship full-arch solution."},
    {"id": "E1010", "name": "Zygoma Strauman · 4 Implants + 12 Zirconium Crowns", "price_eur": 10800,
     "description": "Four Straumann zygomatic implants supporting twelve zirconium crowns — for severe upper-jaw bone loss."},
    {"id": "E1011", "name": "Zygoma Nobel · 4 Implants + 12 Zirconium Crowns", "price_eur": 10800,
     "description": "Four Nobel zygomatic implants supporting twelve zirconium crowns — the specialist full-arch solution."},
]

# ============================================================
# 4. CROWNS & VENEERS
# ============================================================
CROWNS_VENEERS = [
    {"id": "E1101", "name": "Composite Veneers",
     "description": "Hand-sculpted composite resin bonded directly to the tooth surface. The most accessible aesthetic upgrade, completed in a single visit.",
     "price_eur": 130},
    {"id": "E1102", "name": "Monolithic Pure Zirconia Crown",
     "description": "Advanced zirconia with natural aesthetics and extreme strength. The work-horse of modern restorative dentistry — durable, translucent, and metal-free.",
     "price_eur": 150},
    {"id": "E1104", "name": "E-Max Crown",
     "description": "Premium lithium disilicate ceramic with exceptional translucency. The aesthetic gold standard for front teeth where light behaviour matters most.",
     "price_eur": 200},
    {"id": "E1105", "name": "Lumineer / Lamina Veneer",
     "description": "Ultra-thin no-prep veneer requiring minimal tooth reduction. A reversible, conservative approach to a brighter, more uniform smile.",
     "price_eur": 200},
]

# ============================================================
# 5. SURGICAL & TREATMENT PROCEDURES
# ============================================================
PROCEDURES = [
    {"id": "E1201", "name": "Odontogenic Cyst Operation (Large)",
     "description": "Surgical removal of a sizeable jaw-bone cyst, performed under local anaesthesia.",
     "price_eur": 550},
    {"id": "E1202", "name": "Odontogenic Cyst Operation (Small)",
     "description": "Conservative surgical removal of a small jaw-bone cyst.",
     "price_eur": 160},
    {"id": "E1203", "name": "Autogenous Graft Augmentation (1 Area)",
     "description": "Bone augmentation using the patient's own graft material — best long-term integration and biological compatibility.",
     "price_eur": 2000},
    {"id": "E1204", "name": "Graft Augmentation — Ready Graft (1 Area)",
     "description": "Bone augmentation using premium synthetic or processed graft material — convenient and clinically reliable.",
     "price_eur": 2000},
    {"id": "E1205", "name": "Bone Graft",
     "description": "Localized bone grafting to support implant placement in areas with insufficient bone volume.",
     "price_eur": 200},
    {"id": "E1206", "name": "Open Sinus Lift",
     "description": "Advanced procedure to raise the sinus floor and create space for implant placement in the upper jaw.",
     "price_eur": 850},
    {"id": "E1207", "name": "Closed Sinus Lift",
     "description": "Minimally-invasive sinus lift performed through the implant socket — faster recovery, less invasive technique.",
     "price_eur": 170},
    {"id": "E1208", "name": "Implant Extraction",
     "description": "Careful removal of a failed or compromised implant, preserving as much surrounding bone as possible.",
     "price_eur": 550},
    {"id": "E1209", "name": "Wisdom Tooth Extraction",
     "description": "Surgical removal of a third molar (wisdom tooth), including impacted cases.",
     "price_eur": 70},
    {"id": "E1210", "name": "Surgical Tooth Extraction",
     "description": "Surgical removal of a complex or fractured tooth requiring sectioning or bone access.",
     "price_eur": 60},
    {"id": "E1211", "name": "Standard Tooth Extraction",
     "description": "Routine extraction of a tooth that can be removed without surgical intervention.",
     "price_eur": 50},
    {"id": "E1212", "name": "Nighttime Retainer",
     "description": "Custom-made retainer worn at night to maintain alignment after orthodontic treatment.",
     "price_eur": 120},
    {"id": "E1213", "name": "Professional Whitening",
     "description": "In-clinic whitening session for a noticeably brighter smile in a single visit.",
     "price_eur": 160},
    {"id": "E1214", "name": "Scaling & Polishing",
     "description": "Professional removal of plaque, tartar, and surface stains — the foundation of long-term oral health.",
     "price_eur": 100},
    {"id": "E1215", "name": "Root Canal Retreatment",
     "description": "Re-treatment of a previously root-canal-treated tooth showing signs of failure or reinfection.",
     "price_eur": 90},
    {"id": "E1216", "name": "Root Canal Treatment",
     "description": "Removal of infected pulp and sealing of the root canal — saves the tooth and relieves pain.",
     "price_eur": 100},
    {"id": "E1217", "name": "Aesthetic Composite Filling",
     "description": "Tooth-coloured composite restoration matched precisely to your natural shade.",
     "price_eur": 100},
    {"id": "E1218", "name": "Standard Dental Filling",
     "description": "Routine composite restoration to repair decay or minor damage.",
     "price_eur": 65},
    {"id": "E1219", "name": "Teeth Grinding Treatment (Botox)",
     "description": "Botulinum toxin injections to relax the masseter muscles — relieves bruxism, jaw pain, and protects existing dental work.",
     "price_eur": 500},
    {"id": "E1220", "name": "Invisalign — Two-Jaw Full Package",
     "description": "Clear aligner orthodontics for both upper and lower arches. Discreet, removable, and customized through digital scanning.",
     "price_eur": 3500},
    {"id": "E1221", "name": "Invisible Braces",
     "description": "Tooth-coloured ceramic brackets — the discreet alternative to traditional metal braces.",
     "price_eur": 2500},
    {"id": "E1222", "name": "Metal Braces",
     "description": "Reliable, time-tested orthodontic treatment for comprehensive alignment correction.",
     "price_eur": 2100},
    {"id": "E1223", "name": "Braces Removal",
     "description": "Professional removal and finishing after orthodontic treatment is complete.",
     "price_eur": 350},
    {"id": "E1224", "name": "Dental Panoramic X-Ray",
     "description": "Comprehensive 2D imaging of your full upper and lower jaws — essential diagnostic for treatment planning.",
     "price_eur": 150},
    {"id": "E1225", "name": "Gingivectomy (Single Tooth)",
     "description": "Surgical reshaping of the gum line around a single tooth — improves aesthetics and oral hygiene.",
     "price_eur": 50},
    {"id": "E1226", "name": "Alveoloplasty (Bone Reduction)",
     "description": "Surgical reshaping of the alveolar bone to prepare for prosthetic restoration.",
     "price_eur": 200},
    {"id": "E1227", "name": "Curettage",
     "description": "Deep cleaning beneath the gum line to remove infected tissue and treat periodontal disease.",
     "price_eur": 30},
    {"id": "E1228", "name": "Fiber Post",
     "description": "Reinforcing post placed in a root-canal-treated tooth to support the final crown restoration.",
     "price_eur": 60},
    {"id": "E1229", "name": "Sinus Cleaning",
     "description": "Specialised procedure to clear and prepare the maxillary sinus for advanced implant work.",
     "price_eur": 1700},
    {"id": "E1235", "name": "Apical Reduction",
     "description": "Surgical procedure to address infection at the root tip of a tooth that cannot be resolved through standard root canal treatment.",
     "price_eur": 300},
    {"id": "E1236", "name": "Block Graft (External Donor)",
     "description": "Substantial bone augmentation using a block graft for cases of significant bone loss.",
     "price_eur": 1500},
]

# ============================================================
# 6. ABUTMENTS & ACCESSORIES
# ============================================================
ABUTMENTS = [
    {"id": "E1024", "name": "Titanium Bar", "price_eur": 650,
     "description": "Custom titanium bar splinting multiple implants for maximum prosthesis stability."},
    {"id": "E1025", "name": "Multi-Unit Abutment — Straumann", "price_eur": 75,
     "description": "Multi-unit abutment for full-arch Straumann prostheses."},
    {"id": "E1026", "name": "Multi-Unit Abutment — Medentika", "price_eur": 60,
     "description": "Multi-unit abutment for Straumann Group Medentika prostheses."},
    {"id": "E1027", "name": "Multi-Unit Abutment — Nobel", "price_eur": 75,
     "description": "Multi-unit abutment for Nobel Biocare prostheses."},
    {"id": "E1028", "name": "Multi-Unit Abutment — Hiossen", "price_eur": 55,
     "description": "Multi-unit abutment for Hiossen prostheses."},
    {"id": "E1029", "name": "Multi-Unit Abutment — Osstem", "price_eur": 50,
     "description": "Multi-unit abutment for Osstem prostheses."},
    {"id": "E1030", "name": "Multi-Unit Abutment — Swiss", "price_eur": 40,
     "description": "Multi-unit abutment for Swiss implant prostheses."},
    {"id": "E1106", "name": "Temporary Crown — Single Jaw", "price_eur": 120,
     "description": "Immediate temporary crown placement during the healing phase before final prosthesis."},
    {"id": "E1107", "name": "PMMA Temporary — Single Jaw", "price_eur": 120,
     "description": "Immediate PMMA prosthesis worn during osseointegration before the permanent bridge."},
    {"id": "E1109", "name": "Dental Night Guard", "price_eur": 100,
     "description": "Custom occlusal guard worn at night to protect teeth from grinding and clenching."},
    {"id": "E1110", "name": "Acrylic Denture — Single Jaw", "price_eur": 2000,
     "description": "Traditional removable denture for one jaw — comfortable, well-fitting, custom-made."},
    {"id": "E1111", "name": "Acrylic Denture — Both Jaws", "price_eur": 4000,
     "description": "Full set of upper and lower acrylic dentures, custom-fitted for comfort and function."},
    {"id": "E1112", "name": "Tooth Diamond", "price_eur": 350,
     "description": "Decorative diamond bonded to the tooth surface — a discreet aesthetic detail."},
    {"id": "E1231", "name": "Surgical Set", "price_eur": 70,
     "description": "Standard sterile surgical set used during implant procedures."},
    {"id": "E1035", "name": "Custom Implant — Single Jaw", "price_eur": 2500,
     "description": "Bespoke implant solution custom-engineered for complex anatomical cases — single jaw."},
    {"id": "E1036", "name": "Custom Implant — Both Jaws", "price_eur": 3500,
     "description": "Bespoke implant solution custom-engineered for complex anatomical cases — both jaws."},
]

# ============================================================
# 7. FREE / INCLUDED SERVICES
# ============================================================
DENTAL_FREE_SERVICES = [
    {"id": "E9017", "name": "Online Consultation", "price_eur": 100,
     "description": "A private consultation with our dental coordinator to review your photos, X-rays, and goals."},
    {"id": "E9001", "name": "Airport Pick-Up", "price_eur": 100,
     "description": "Driver waits for you at the airport and takes you directly to your hotel."},
    {"id": "E9002", "name": "VIP Transfer", "price_eur": 150,
     "description": "Private transfers between your hotel and the clinic on every appointment day."},
    {"id": "E9003", "name": "Local Anesthesia", "price_eur": 250,
     "description": "All dental procedures performed under modern, gentle local anaesthesia for full comfort."},
    {"id": "E9006", "name": "Doctor Examination", "price_eur": 100,
     "description": "Comprehensive in-person dental examination on your first visit."},
    {"id": "E1224", "name": "Panoramic X-Ray", "price_eur": 150,
     "description": "Full-mouth panoramic imaging — included with all major treatment plans."},
    {"id": "E9005", "name": "1 Year Post-Op Follow-Up", "price_eur": 0,
     "description": "Structured follow-up consultations across the first year after your treatment."},
    {"id": "E9007", "name": "Warranty Certificate", "price_eur": 0,
     "description": "Written warranty on all implants, crowns, and prosthetics."},
    {"id": "E9008", "name": "Translation Service", "price_eur": 0,
     "description": "Translation support in your language across consultations and treatment."},
]


# ============================================================
# Lookup helper
# ============================================================
def all_dental_items_flat():
    items = {}
    for p in DENTAL_PACKAGES:
        items[p["id"]] = p
    for s in (SINGLE_IMPLANTS + IMPLANT_PROSTHESIS + CROWNS_VENEERS
              + PROCEDURES + ABUTMENTS + DENTAL_FREE_SERVICES):
        items[s["id"]] = s
    return items
