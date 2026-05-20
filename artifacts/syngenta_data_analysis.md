# 🔬 Syngenta Data Analysis — KrishiConnect Enhancement Plan

## Data Overview

| # | File | Rows | Size | Kya Hai |
|---|------|------|------|---------|
| 1 | `growers.csv` | 6,000 | 2.0 MB | Kisan profiles — state, crop calendar, farm size, device type, product scans |
| 2 | `retailers.csv` | 4,000 | 0.2 MB | Retailer locations — territory, state, district, tehsil |
| 3 | `retailer_inventory_weekly.csv` | 310,544 | 15 MB | Weekly stock of 12 Syngenta products per retailer |
| 4 | `retailer_pos.csv` | 235,042 | 16.6 MB | Point-of-sale transactions — what sold, when, price |
| 5 | `reps_territory.csv` | 500 | 0.1 MB | Field reps with territory-to-tehsil mapping |
| 6 | `retailer_visit_log.csv` | 30,000 | 2.1 MB | Rep visits — type (meeting/campaign), product recommended |
| 7 | `digital_funnel_weekly.csv` | 104 | 0.006 MB | Digital marketing funnel — impressions → visits → leads |
| 8 | `whatsapp_campaign.csv` | 4,479 | 0.3 MB | WhatsApp message delivery + open + click rates |

---

## Key Stats from Data

### Growers (6,000 farmers)
- **10 states**, **33 districts**
- **9 crops**: wheat, mustard, chickpea, potato, barley, safflower, maize, lentil, cumin
- **Product scanned**: 1,157/6,000 (19%) — low engagement
- **Campaign attended**: 3,922/6,000 (65%) — good offline reach
- **Devices**: smartphone (75%), keypad (17%), unknown (8%)
- **Crop calendar** included: sowing dates, harvest dates, growth stages (tillering, flowering)

### WhatsApp Campaigns (4,479 messages)
- **Delivered**: 98% ✅
- **Opened**: 23% ⚠️ (low — industry avg is 40%)
- **Clicked**: 5% ❌ (very low)
- **Products**: Amistar 250 SC, Kavach 75 WP, Tilt 250 EC, Score 250 EC

### Retailer Inventory (12 Syngenta Products)
```
Amistar 250 SC   |  Kavach 75 WP    |  Tilt 250 EC
Score 250 EC      |  Actara 25 WG    |  Axial 50 EC
Topik 15 WP       |  Cruiser 350 FS  |  Alto 5 SC
Vertimec 1.8 EC   |  Vibrance Integral | Movondo
```

### Digital Funnel (4 campaigns)
| Campaign | Crop | Product | Impressions | Visits | Leads | Conv % |
|----------|------|---------|-------------|--------|-------|--------|
| CMP_RABI25_001 | Wheat | Topik 15 WP | 1.0M | 19K | 1,201 | 0.12% |
| CMP_RABI25_002 | Mustard | Score 250 EC | 981K | 18.5K | 1,235 | 0.13% |
| CMP_RABI25_003 | Chickpea | Actara 25 WG | 1.0M | 19.3K | 1,260 | 0.13% |
| CMP_RABI25_004 | Potato | Kavach 75 WP | 865K | 17K | 1,219 | 0.14% |

### Field Rep Visits (30,000)
- **Retailer meetings**: 12,233 (41%)
- **Campaigns conducted**: 10,183 (34%)
- **Grower meetings**: 7,584 (25%)
- **500 reps** covering territories across India

---

## 🎯 Enhancement Plan — Syngenta Data × KrishiConnect

### Enhancement 1: REAL Inventory Intelligence (Supply Chain)

> **Problem:** Abhi humara system disease detect karta hai aur product recommend karta hai, BUT kya wo product us area me AVAILABLE hai ye nahi pata. Farmer ko bolo "Amistar spray karo" — lekin nearest retailer ke paas Amistar stock me hai hi nahi.

**Syngenta Data se kya milega:**
- `retailer_inventory_weekly.csv` — har retailer ke paas kaunsa product kitna stock hai
- `retailers.csv` — retailer kis district/tehsil me hai

**Kya Kar Sakte:**
```
Pipeline → Disease: Blast → Product: Amistar 250 SC
    ↓
Check retailer_inventory: "Amistar Patna me 3 retailers ke paas hai"
    ↓
Campaign message me add karo:
  "Amistar spray karein. Nearest available at:
   - Patna_T012 (94 units in stock)
   - Patna_T004 (67 units in stock)"
```

**Impact:**
- Farmer ko exact location batao jahan se product mile
- "Stock out" areas automatically highlight ho
- Syngenta ko pata chale kahan restock karna hai

---

### Enhancement 2: Sales vs Disease Correlation Analytics

> **Problem:** Kya jahan disease predict ho rahi, wahan sales badh rahi? Ya farmers product kharid hi nahi rahe?

**Syngenta Data:**
- `retailer_pos.csv` — kya bikha, kab bikha, kitne ka bikha
- Cross-reference with pipeline predictions

**Dashboard pe naya section:**
```
District: Patna
  Disease Predicted: Blast (HIGH risk)
  Product Recommended: Amistar 250 SC
  Actual Sales Last Month: ₹45,000 (↑ 23%)
  Stock Remaining: 67 units
  STATUS: ✅ Farmers responding to advisory
```

```
District: Hisar  
  Disease Predicted: Aphid Attack (MODERATE)
  Product Recommended: Actara 25 WG
  Actual Sales Last Month: ₹2,000 (↓ 45%)
  Stock Remaining: 180 units
  STATUS: ⚠️ LOW ADOPTION — need follow-up campaign
```

**Impact:** Syngenta ko milega **closed-loop feedback** — predict kiya → recommend kiya → bika ya nahi

---

### Enhancement 3: WhatsApp Campaign Optimization (A/B Testing Data)

> **Problem:** Abhi open rate 23%, click rate 5% — ye BOHOT LOW hai. Kaise badhayein?

**Syngenta Data:**
- `whatsapp_campaign.csv` — delivered/opened/clicked per grower
- `growers.csv` — age, device, language, farm size, crop

**Kya analysis kar sakte:**
```
Analytics Dashboard:
  - Open rate by language: Hindi 28% vs Punjabi 15% → Punjabi campaigns improve needed
  - Open rate by age group: 30-40 (35%) vs 60+ (12%) → older farmers not engaging
  - Open rate by device: smartphone (30%) vs keypad (3%) → keypad farmers ko SMS/Voice focus
  - Click rate by farm size: >5 acres (8%) vs <1 acre (2%) → big farmers more responsive
```

**Impact:**
- Target specific segments with different channels
- Keypad farmers (17%) ko WhatsApp mat bhejo — SMS + Voice bhejo
- Old farmers ko simple language me bhejo

---

### Enhancement 4: Field Rep Intelligence Dashboard

> **Problem:** 500 field reps hain — kisko kahan bhejo? Kaunsa rep perform kar raha?

**Syngenta Data:**
- `reps_territory.csv` — rep → territory → district → tehsils mapping
- `retailer_visit_log.csv` — 30,000 visits with type and product recommended

**Dashboard pe:**
```
Rep Performance:
  REP_0001 (Patna North):
    Total visits: 47
    Retailer meetings: 22
    Campaigns conducted: 15
    Grower meetings: 10
    Products recommended: Tilt (12), Score (8), Amistar (5)
    
  → AI Suggestion: "Disease prediction shows Blast risk in Patna.
     Increase Amistar recommendations. Only 5/47 visits mentioned it."
```

**Impact:**
- Reps ko AI-backed suggestions: "Tumhare area me Blast ka risk hai, Amistar push karo"
- Low-performing reps identify karo
- Visit-to-sale conversion track karo

---

### Enhancement 5: Crop Calendar Based Smart Timing

> **Problem:** Kab campaign bhejein? Random timing se open rate low hogi.

**Syngenta Data:**
- `growers.csv` → `grower_crop_calendar` JSON:
```json
{
  "season": "Rabi_2025-26",
  "crop": "wheat",
  "sowing": {"start": "2025-11-01", "end": "2025-11-25"},
  "harvest": {"start": "2026-03-20", "end": "2026-04-15"},
  "stages": [
    {"stage": "tillering", "approx": "2026-01-15"},
    {"stage": "flowering", "approx": "2026-02-20"}
  ]
}
```

**Kya Kar Sakte:**
```
Farmer GRW_00001 → Wheat → Tillering stage (Jan 15)
    ↓
AI knows: "Tillering pe Rust disease ka risk highest hota hai"
    ↓
Auto-trigger: Campaign EXACTLY when crop reaches vulnerable stage
    ↓
Message: "Aapki wheat tillering stage pe hai. 
          Rust prevention ke liye Tilt 250 EC spray karein."
```

**Impact:**
- **Proactive** campaigns instead of reactive
- Right message at RIGHT time
- Farmers ko lagega "ye system meri fasal jaanta hai"

---

### Enhancement 6: Digital Funnel → Field Action Loop

> **Problem:** Digital campaigns (social media → landing page → lead) aur field campaigns (rep visits, WhatsApp) me koi connection nahi.

**Syngenta Data:**
- `digital_funnel_weekly.csv` — social impressions, page visits, leads
- `retailer_visit_log.csv` — field rep actions

**Dashboard pe:**
```
Campaign: CMP_RABI25_003 (Chickpea + Actara)
  Digital:  1M impressions → 19K visits → 1,260 leads (0.13%)
  Field:    Rep visits recommending Actara: 2,847
  Sales:    Actara units sold: 15,420
  
  FULL FUNNEL EFFICIENCY: 
    ₹1 spent on digital → ₹12.5 in product sales
```

---

### Enhancement 7: Grower Segmentation & Personalization

> **Problem:** Same message sabko — ye galat hai. 3-acre wale aur 15-acre wale ko alag message chahiye.

**Syngenta Data:** `growers.csv` → farm_size, age, device, language, product_scan

**Segments:**
```
Segment A: "Tech-Savvy Large Farmer"
  - Farm > 5 acres, smartphone, age 25-45
  → Send: WhatsApp with detailed advisory + images

Segment B: "Traditional Small Farmer"
  - Farm < 2 acres, keypad phone, age 50+
  → Send: Voice call in regional language + SMS

Segment C: "Engaged Farmer"
  - Product scanned = true, campaign attended = true
  → Send: Premium content, early alerts, product offers
  
Segment D: "Disengaged Farmer"
  - Never scanned, never attended
  → Send: Simple SMS, increase field rep visits to area
```

---

## Priority Matrix

| # | Enhancement | Difficulty | Impact | Hackathon Feasible? |
|---|------------|-----------|--------|---------------------|
| 1 | Inventory Intelligence | Medium | 🔥🔥🔥🔥🔥 | ✅ Yes — import CSV, join with predictions |
| 2 | Sales Correlation | Medium | 🔥🔥🔥🔥 | ✅ Yes — aggregate POS data |
| 3 | WhatsApp Analytics | Easy | 🔥🔥🔥 | ✅ Yes — just dashboards/charts |
| 4 | Field Rep Dashboard | Medium | 🔥🔥🔥🔥 | ⚠️ New module needed |
| 5 | Crop Calendar Timing | Hard | 🔥🔥🔥🔥🔥 | ⚠️ Calendar logic complex |
| 6 | Digital Funnel Loop | Easy | 🔥🔥🔥 | ✅ Yes — chart overlay |
| 7 | Grower Segmentation | Medium | 🔥🔥🔥🔥 | ✅ Yes — segment logic |

## Recommended for Hackathon (Top 3):

1. **Inventory Intelligence** (#1) — ye GAME CHANGER hai. "Ye product yahan available hai" = practical value
2. **WhatsApp Analytics** (#3) — easy to build, judges love data
3. **Crop Calendar Timing** (#5) — wow factor, "AI knows crop stage"

> [!IMPORTANT]
> Syngenta ne ye data SPECIFICALLY diya hai taaki tum use karo. Judges expect karenge ki tumne iss data ko integrate kiya hai. Sirf apna generated data mat dikhao — Syngenta ke real data se insights dikhao!
