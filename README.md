# natural.clinic — Proposal Generation System

Tıbbi turizm teklifi üretim sistemi. Apple-level minimalist tasarım dilinde 4 vertical:
**hair · dental · aesthetic · combined multi-discipline**.

---

## Dosya Yapısı

### Catalog dosyaları (veri kaynağı — single source of truth)

| Dosya | Ne içerir | Kaç kayıt |
|-------|-----------|-----------|
| `catalog.py` | Saç ekimi paketleri, add-on'lar, ücretsiz servisler, oteller | 3 paket + 13 add-on + 8 otel + 9 free service |
| `dental_catalog.py` | Diş tedavileri — implant, prosthesis, crown, cerrahi, abutment | 85 ürün, 7 kategori |
| `aesthetic_catalog.py` | Estetik ameliyatlar + pricing engine `price_combination()` | 70 prosedür, 9 kategori + J Plasma |

### Generator dosyaları (PDF üretimi)

| Dosya | Üretir | Bağımlılık |
|-------|--------|-----------|
| `generate_apple.py` | Saç ekimi PDF teklifleri (Essential / Complete / Signature) | `catalog.py` |
| `generate_dental.py` | Diş tedavi PDF'leri + `custom_plan()` helper'ı | `dental_catalog.py` |
| `generate_aesthetic.py` | Estetik PDF'leri (single + combination + J Plasma kuralı) | `aesthetic_catalog.py` |
| `generate_combined.py` | Multi-discipline kombine PDF'leri (`CombinedPlan` sınıfı) | Hepsi |

### Excel builder dosyaları (ürün katalog Excel'i)

| Dosya | Üretir |
|-------|--------|
| `build_excel.py` | `Hair_Products_Services.xlsx` |
| `build_dental_excel.py` | `Dental_Treatments_Pricing.xlsx` |
| `build_aesthetic_excel.py` | `Aesthetic_Treatments_Pricing.xlsx` |

---

## Kurulum

### Sistem gereksinimleri

PDF render için WeasyPrint kullanılıyor — Linux sistem kütüphaneleri gerekiyor:

**Ubuntu/Debian:**
```bash
sudo apt-get install -y \
    libpango-1.0-0 libpangoft2-1.0-0 libharfbuzz0b \
    libcairo2 libgdk-pixbuf2.0-0 libffi-dev \
    fonts-dejavu fonts-liberation fonts-noto
```

**macOS:**
```bash
brew install pango cairo gdk-pixbuf libffi
```

### Python paketleri

```bash
pip install weasyprint==62.3 openpyxl==3.1.5 pillow==10.4.0
```

Ya da eğer `requirements.txt` kullanırsanız:
```bash
pip install -r requirements.txt
```

---

## Kullanım

### 1. Tüm örnek PDF'leri üret (default kullanım)

```bash
# Saç ekimi: 3 paket
python3 generate_apple.py

# Diş: 7 paket (Hollywood Smile, All-on-4/6, Full Mouth, Zygoma, Single Implant, Custom)
python3 generate_dental.py

# Estetik: 5 örnek (single + combinations + J Plasma)
python3 generate_aesthetic.py

# Multi-discipline: 4 kombine
python3 generate_combined.py
```

PDF'ler `/mnt/user-data/outputs/` (sandbox'ta) veya kendi dizininize yazılır — kod içindeki `OUTPUT_DIR` değişkenini değiştirebilirsiniz.

### 2. Excel kataloglarını üret

```bash
python3 build_excel.py            # Hair_Products_Services.xlsx
python3 build_dental_excel.py     # Dental_Treatments_Pricing.xlsx
python3 build_aesthetic_excel.py  # Aesthetic_Treatments_Pricing.xlsx
```

### 3. Hasta-özel teklif üret

#### Saç ekimi (sabit paket):

```python
from generate_apple import generate_pdf, PACKAGES

# 2. paket = MaxDensity Complete
pkg = next(p for p in PACKAGES if p["catalog_id"] == "E4002")
generate_pdf(pkg, patient_name="Ahmet Yılmaz")
```

#### Diş (sabit paket veya custom):

```python
from generate_dental import generate_pdf, PLANS, custom_plan

# Hazır paket
plan = next(p for p in PLANS if p["id"] == "DENT-AO4")  # All-on-4
generate_pdf(plan, patient_name="Ahmet Yılmaz")

# Custom plan
plan = custom_plan(
    plan_id="P-001",
    filename="patient_001_proposal.pdf",
    title="Personalized Treatment Plan",
    subtitle="Extractions, Implants & Crowns",
    item_specs=[
        {"section": "Surgical Phase"},
        ("E1210", 3),    # 3 surgical extractions
        ("E1003", 4),    # 4 Osstem implants
        ("E1205", 2),    # 2 bone grafts
        {"section": "Restorative Phase"},
        ("E1102", 12),   # 12 zirconia crowns
    ],
    discount_pct=15,     # otomatik %15 bundle indirimi
    two_visit=True,
)
generate_pdf(plan, patient_name="Ahmet Yılmaz")
```

#### Estetik (single / combination / J Plasma):

```python
from generate_aesthetic import generate_pdf, aesthetic_plan

# Tek prosedür
plan = aesthetic_plan(
    plan_id="A-001",
    filename="patient_a001.pdf",
    item_ids=["E2101"],     # Rhinoplasty
    title="Rhinoplasty",
)

# Kombine + J Plasma
plan = aesthetic_plan(
    plan_id="A-002",
    filename="patient_a002.pdf",
    item_ids=["E2401", "E2304"],   # Tummy + Lipo 4 areas
    with_j_plasma=True,
    title="Body Contour Plus",
)

generate_pdf(plan, patient_name="Ahmet Yılmaz")
```

#### Multi-discipline (combined):

```python
from generate_combined import CombinedPlan, generate_pdf

plan = CombinedPlan(
    plan_id="COMBO-001",
    filename="patient_full_transformation.pdf",
    title="Complete Transformation",
    subtitle="Hair, Smile & Aesthetic — one journey",
)

# Saç paketi
plan.set_hair_package("E4003",
    summary="MaxDensity Signature — Sapphire FUE/DHI + Fibroblast")

# Diş itemları
plan.add_dental_items(
    [("E1104", 16, "E-Max Crown / Veneer"),
     ("E1213", 1)],  # Whitening
    summary="Hollywood Smile — sixteen E-Max veneers"
)

# Estetik (kombine + J Plasma)
plan.set_aesthetic(
    ["E2401", "E2304"],
    with_j_plasma=True,
    summary="Tummy tuck + Lipo + J Plasma"
)

# Multi-discipline bundle indirimi (%8)
plan.set_bundle_discount(8)

generate_pdf(plan, patient_name="Ahmet Yılmaz")
```

---

## Tasarım Sistemi

### Renkler (CSS variables)
```
#1d1d1f  near-black (ana metin)
#86868b  Apple gri (secondary metin, açıklamalar)
#d2d2d7  açık gri (border, line)
#0a3a3a  derin teal (italic vurgu, totals)
#c9a961  altın (eyebrow, accent, INCLUDED rozeti)
#f5f5f7  off-white (background card'lar)
```

### Tipografi
- **Sans-serif:** Helvetica Neue (default sistem fontu)
- **Italic accent:** Georgia (italic teal vurgular için)
- **Wordmark:** italic Georgia "natural" + 8px tracking ".clinic" altın

### Sayfa formatı
- A4 (210×297mm), padding 18-22mm
- Sayfa numarası "04 — 10" formatında (alt orta)
- Üst sağda mini wordmark her sayfada

### Item satırları
- 10pt name + 7.5pt grey description altta
- Qty kolon (sağa hizalı) + unit price kolon (sağa hizalı)
- INCLUDED rozetleri altın çerçeveli, üstü çizili base price

---

## Pricing Logic Özeti

### Hair (sabit)
3 paket: Essential €1,600 · Complete €1,800 · Signature €2,100

### Dental (toplama)
- Tüm itemların `unit_price × qty` toplamı
- `custom_plan()` ile opsiyonel `discount_pct` parametresi otomatik bundle indirimi uygular

### Aesthetic (kombine kuralı) ⭐
- **Tek prosedür:** base price'a Turkey Stay × €90/gece konaklama dahil
- **Kombine:** en yüksek %100, diğerleri %50 + 8 gece × €90 konaklama dahil
- **J Plasma:** her zaman tam fiyat, kombine indirimine dahil değil

`price_combination()` fonksiyonu bu mantığı tamamen otomatize eder.

### Combined (multi-discipline)
- Her disiplin kendi kuralıyla hesaplanır (hair sabit, dental toplama, aesthetic kombine kuralı)
- Üstüne opsiyonel `bundle_discount_pct` çarpılır
- Toplam: `(hair_total + dental_total + aesthetic_total) × (1 - bundle_pct/100)`

---

## SKU Şeması

```
E40xx  Saç paketleri (E4001/E4002/E4003)
E60xx  Saç add-on'ları
E36xx  Saç skin therapy
E10xx  Diş — implants
E11xx  Diş — crowns/veneers/abutments
E12xx  Diş — surgical/treatment procedures
E20xx-E26xx  Estetik (kategorilere göre)
E2317  J Plasma (özel — kombine indirimine dahil değil)
E11102 OPU/IVF
```

---

## Üretilen Dosyalar Özeti

Şimdiye kadar üretilen 19 örnek PDF (sandbox'tan):

**Hair (3):** essential €1,600 · complete €1,800 · signature €2,100  
**Dental (7):** hollywood_smile €3,200 · all_on_4 €3,250 · all_on_6 €3,700 · full_mouth €6,200 · zygoma €10,800 · single_implant €900 · custom_example €4,564  
**Aesthetic (5):** rhinoplasty €3,000 · breast_aug €4,000 · mommy_makeover €9,000 · contour_jplasma €7,800 · face_combination €7,550  
**Combined (4):** hair_rhinoplasty €4,560 · full_transformation €12,199 · smile_face €7,800 · hair_smile €3,572  

---

## Zoho CRM Entegrasyonu

Ayrıca paylaşılan `zoho_integration/` klasörü içeriği:

- `webhook_server.py` — Flask webhook server (Zoho'dan gelen istekleri PDF'e çevirir)
- `zoho_deluge_function.txt` — Zoho içine konacak Deluge custom function
- `Dockerfile` — production deployment için
- `requirements.txt` — Python bağımlılıkları
- `.env.example` — environment variable şablonu
- `SETUP_GUIDE.md` — uçtan uca kurulum rehberi (7 fazda)

Detaylar için: `zoho_integration/SETUP_GUIDE.md`
