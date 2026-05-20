# 🚀 KrishiConnect AI — Complete Implementation Plan (Part 1/4)
# System Overview, Architecture & Flow

> **Deadline: 19 May 2026** | **Aaj: 13 May 2026** | **Time left: ~6 din**

---

## 🎯 Ek Line Me Kya Bana Rahe Hai

**AI-powered agricultural marketing platform** jo:
1. Weather data + crop data + disease rules se **automatically predict** karta hai ki konse district me konsi bimari aa sakti hai
2. Syngenta ka sahi product recommend karta hai
3. **Regional language me personalized messages** (text + voice + poster) generate karta hai
4. **WhatsApp/SMS/Voice** se farmers tak deliver karta hai
5. **NDVI satellite data** se crop health monitor karta hai aur field team ko alert bhejta hai
6. Ek **Campaign Dashboard** se sab manage hota hai (auto/manual mode)

---

## 🏗️ Complete System Architecture

```
┌──────────────────────────────────────────────────────────────────────────┐
│                        KrishiConnect AI Platform                          │
├──────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌─────────────────┐                                                     │
│  │  📊 DATA LAYER   │                                                     │
│  │                  │                                                     │
│  │ Excel Datasets:  │                                                     │
│  │ ├─ District-State│                                                     │
│  │ │  -Crop-Language │                                                     │
│  │ ├─ Weather-Crop   │                                                     │
│  │ │  -Disease Rules │                                                     │
│  │ └─ Disease-Product│                                                     │
│  │    Mapping        │                                                     │
│  │                  │                                                     │
│  │ APIs:            │                                                     │
│  │ ├─ OpenWeatherMap │──┐                                                 │
│  │ │  (8-day forecast)│  │                                                 │
│  │ ├─ NASA NDVI      │  │                                                 │
│  │ │  (crop health)  │  │                                                 │
│  │ └─ Nominatim      │  │                                                 │
│  │    (geocoding)    │  │                                                 │
│  └─────────────────┘  │                                                 │
│                        ▼                                                 │
│  ┌─────────────────────────────────┐                                     │
│  │  🧠 PROCESSING ENGINE            │                                     │
│  │                                  │                                     │
│  │  Step 1: Season Filter           │                                     │
│  │  ├─ Current season (Kharif/Rabi) │                                     │
│  │  └─ Filter districts with        │                                     │
│  │     active crops this season     │                                     │
│  │                                  │                                     │
│  │  Step 2: Weather Fetch           │                                     │
│  │  ├─ 7-day forecast per district  │                                     │
│  │  └─ Extract: temp, humidity,     │                                     │
│  │     rainfall, wind               │                                     │
│  │                                  │                                     │
│  │  Step 3: Disease Prediction      │                                     │
│  │  ├─ Match weather conditions     │                                     │
│  │  │  against disease rule table   │                                     │
│  │  └─ Output: disease risk per     │                                     │
│  │     district per crop            │                                     │
│  │                                  │                                     │
│  │  Step 4: Product Mapping         │                                     │
│  │  ├─ Disease → Syngenta Product   │                                     │
│  │  └─ Dosage, application method   │                                     │
│  │                                  │                                     │
│  │  Step 5: NDVI Analysis           │                                     │
│  │  ├─ Fetch vegetation index       │                                     │
│  │  ├─ Identify stressed districts  │                                     │
│  │  └─ Cross-reference with         │                                     │
│  │     predicted diseases           │                                     │
│  └─────────────────────────────────┘                                     │
│                        │                                                 │
│                        ▼                                                 │
│  ┌─────────────────────────────────┐                                     │
│  │  📝 CONTENT GENERATION            │                                     │
│  │                                  │                                     │
│  │  Gemini 2.5 Flash API:           │                                     │
│  │  ├─ Generic Weather Alert Msg    │                                     │
│  │  ├─ Disease Warning + Product    │                                     │
│  │  │  Recommendation Msg           │                                     │
│  │  └─ All in regional language     │                                     │
│  │                                  │                                     │
│  │  ElevenLabs API:                 │                                     │
│  │  ├─ Text → Voice conversion      │                                     │
│  │  └─ OGG format for WhatsApp      │                                     │
│  │                                  │                                     │
│  │  Poster Generation:              │                                     │
│  │  ├─ HTML/Canvas → Image          │                                     │
│  │  └─ Product + disease + weather  │                                     │
│  └─────────────────────────────────┘                                     │
│                        │                                                 │
│                        ▼                                                 │
│  ┌─────────────────────────────────┐    ┌────────────────────────────┐  │
│  │  📱 DELIVERY ENGINE               │    │  📊 CAMPAIGN DASHBOARD      │  │
│  │                                  │    │                             │  │
│  │  Twilio Integration:            │    │  Two Sections:              │  │
│  │  ├─ WhatsApp (text + voice +    │    │                             │  │
│  │  │  poster/image)               │    │  1. Auto Campaigns          │  │
│  │  ├─ SMS (text only)             │    │  ├─ Weather alerts           │  │
│  │  └─ Voice Call (TTS playback)   │    │  ├─ Disease predictions      │  │
│  │                                  │    │  ├─ State→District tree     │  │
│  │  Campaign Scheduler:            │    │  ├─ Approve/Reject/Delete   │  │
│  │  ├─ Staggered delivery          │    │  └─ Auto/Manual mode toggle │  │
│  │  ├─ Time-of-day optimization    │    │                             │  │
│  │  └─ Channel rotation            │    │  2. NDVI Alert Dashboard    │  │
│  └─────────────────────────────────┘    │  ├─ Stressed districts map  │  │
│                                          │  ├─ Field team assignments  │  │
│                                          │  ├─ Verification status     │  │
│                                          │  └─ Manual campaign launch  │  │
│                                          └────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────┘
```

---

## 🔑 Key Decisions (Tere Doubts Ka Solution)

### 1. Weather Forecast: Kitne Din Ka Le?

**Answer: 7 din ka le (actually 8 din milega free me)**

| Option | Verdict | Reason |
|--------|---------|--------|
| 1 day | ❌ Too short | Farmer ko plan karne ka time nahi milta |
| 7 day | ✅ BEST | OpenWeatherMap free me 8-day deta hai, accuracy bhi 7 din tak theek hai |
| 15 day | ❌ Not free | 16-day forecast paid hai, aur accuracy bahut gir jaati hai |
| 1 month | ❌ Impossible | Free me available nahi, aur data unreliable hoga |

**API Choice: OpenWeatherMap One Call API 3.0**
- ✅ FREE: 1000 calls/day (humhe ~700 districts ke liye kaafi)
- ✅ 8-day daily forecast (temperature, humidity, rainfall, wind)
- ✅ Latitude/Longitude based (district coordinates se kaam chalega)

### 2. Message Repeat Logic: Kitni Baar Bheje?

**Answer: Smart Scheduling with these rules:**

```
GENERIC WEATHER ALERT:
├─ Ek baar 7-day forecast bheja → Next 7 din tak NAHI bhejenge
├─ EXCEPTION: Agar beech me extreme weather change ho 
│  (jaise sudden heavy rain predicted) → Emergency alert bhejo
└─ Matlab: Har week Monday/Tuesday ko new forecast generate hoga

DISEASE + PRODUCT CAMPAIGN:
├─ Jab disease risk HIGH detect ho → Turant campaign trigger
├─ 3-day campaign cycle chalega (explained below)
├─ Same disease ke liye 10 din tak repeat nahi
└─ Agar nayi disease detect ho → Naya campaign start

NDVI ALERTS (Field Team):
├─ Weekly check hoga (satellite data 8-16 din me update hota hai)
└─ Alert tab tak active rahega jab tak field team verify na kare
```

### 3. Campaign Delivery Schedule (3-Day Cycle)

```
DAY 1 (Morning 8-9 AM):
├─ WhatsApp Text Message (disease warning + product info)
└─ SMS Text Message (short version for feature phones)

DAY 2 (Morning 9-10 AM):
├─ WhatsApp Voice Note (same info in voice, regional language)
└─ WhatsApp Poster/Image (visual with product + dosage)

DAY 3 (Evening 5-6 PM):
├─ Follow-up WhatsApp text (reminder + retailer contact)
└─ Voice Call (for feature phone users only - optional)
```

**Kyun ye timing?**
- Morning 8-10 AM: Farmer subah khet jaane se pehle phone dekhta hai
- Evening 5-6 PM: Khet se wapas aake phone dekhta hai
- 3 din me sab channels cover ho jaate hain bina spam kiye

### 4. Hundreds of Districts Ko Kaise Handle Kare?

**Answer: Batch Processing + Async Queue**

```
APPROACH: Parallel Batch Processing

Step 1: Season filter → 700 districts → ~300 relevant districts
Step 2: Batch these 300 into groups of 50
Step 3: Process each batch:
  ├─ Weather API calls (50 districts × 1 call = 50 calls, under 60/min limit)
  ├─ Disease prediction (instant, rule-based matching - no API needed)
  ├─ Product mapping (instant, database lookup)
  └─ Content generation (Gemini API - batch 50 prompts)

Step 4: Store all results in SQLite database
Step 5: Campaign scheduler picks up from DB and sends messages

SPEED: ~300 districts × 3 crops average = ~900 combinations
├─ Weather: 300 API calls ÷ 50/min = 6 minutes
├─ Disease rules: Instant (local computation)
├─ Gemini content: 900 calls ÷ 15/min = 60 minutes
│  BUT: We can batch similar prompts → 150 unique combos → 10 minutes
├─ ElevenLabs voice: Do this async, not blocking
└─ TOTAL: ~20-30 minutes for all India (acceptable for daily batch)

TECHNOLOGY: Python's concurrent.futures (ThreadPoolExecutor)
├─ Simple, no extra dependencies
├─ 10 parallel threads for API calls  
└─ Much faster than 1-by-1
```

### 5. Free APIs Summary

| Service | API | Free Limit | Enough? |
|---------|-----|-----------|---------|
| Weather | OpenWeatherMap One Call 3.0 | 1000 calls/day | ✅ 300 districts daily |
| AI Content | Google Gemini 2.5 Flash | ~1500 calls/day | ✅ 900 messages/day |
| Voice TTS | ElevenLabs | 10,000 chars/month | ⚠️ Limited - use for demo only |
| WhatsApp/SMS | Twilio Sandbox | Free sandbox (testing) | ✅ Demo testing |
| NDVI Satellite | NASA AppEEARS / POWER | Unlimited (free) | ✅ Weekly checks |
| Geocoding | Nominatim (OSM) | 1 req/sec | ✅ One-time district mapping |
| Reverse Geocoding | Nominatim | 1 req/sec | ✅ NDVI coordinate to district |

> [!WARNING]
> **ElevenLabs free tier bahut limited hai (10,000 chars/month = ~10 min audio)**
> Demo ke liye kaafi hai but production ke liye nahi. Hackathon me demo dikhana hai, production me nahi deploy karna, so this is FINE.
> 
> **Alternative for more voice:** Google Cloud TTS (1M chars/month free) — but setup thoda complex hai. Agar ElevenLabs ka quota khatam ho jaye to isse try karna.

### 6. WhatsApp/SMS Kaise Bhejenge? (Practical Reality)

**Hackathon Demo ke liye: Twilio Sandbox**

```
WHAT WE CAN DO (FREE):
├─ WhatsApp Sandbox: Test with your own number
│  ├─ Send text messages ✅
│  ├─ Send images/posters ✅
│  ├─ Send voice notes (OGG format) ✅
│  └─ Max 3-4 test numbers can join sandbox
│
├─ SMS: Twilio trial credits (~$15 free)
│  ├─ Send SMS to verified numbers ✅
│  └─ "Sent from Twilio trial" prefix lagega
│
└─ Voice Call: Twilio trial credits
   ├─ Call and play TTS audio ✅
   └─ "Trial account" announcement lagega

WHAT TO TELL JUDGES:
"Production me Syngenta ka official WhatsApp Business API use hoga
 (Cropwise app ke 10 lakh users ke numbers available hain).
 Hum demo me Twilio sandbox use kar rahe hain but architecture 
 production-ready hai — bas API keys swap karni hongi."
```

---

## 📊 Database Design (3 Excel Sheets + SQLite)

### Your Excel Sheets (Input Data):

**Sheet 1: `district_crop_data.xlsx`**
| state | district | crop_name | season | language |
|-------|----------|-----------|--------|----------|
| Maharashtra | Nagpur | Cotton | Kharif | Marathi |
| Tamil Nadu | Thanjavur | Rice | Kharif | Tamil |
| Punjab | Ludhiana | Wheat | Rabi | Punjabi |

**Sheet 2: `disease_weather_rules.xlsx`**
| crop | disease_name | min_temp | max_temp | min_humidity | max_humidity | rainfall_mm | season | description |
|------|-------------|----------|----------|-------------|-------------|-------------|--------|-------------|
| Rice | Blast | 20 | 30 | 80 | 100 | >50 | Kharif | Fungal disease in humid conditions |
| Cotton | Bollworm | 25 | 35 | 60 | 80 | <30 | Kharif | Pest in warm dry conditions |
| Wheat | Rust | 15 | 25 | 70 | 95 | >30 | Rabi | Fungal disease in cool humid conditions |

**Sheet 3: `disease_product_mapping.xlsx`**
| disease_name | crop | syngenta_product | dosage | application_method | product_type |
|-------------|------|-------------------|--------|-------------------|--------------|
| Blast | Rice | Amistar Top | 200ml/acre | Foliar spray | Fungicide |
| Bollworm | Cotton | Ampligo | 100ml/acre | Spray at flowering | Insecticide |
| Rust | Wheat | Tilt 25 EC | 200ml/acre | Foliar spray | Fungicide |

### SQLite Database (Generated/Computed Data):

```sql
-- Campaigns table - stores all generated campaigns
CREATE TABLE campaigns (
    id INTEGER PRIMARY KEY,
    district TEXT,
    state TEXT,
    crop TEXT,
    disease TEXT,
    product TEXT,
    language TEXT,
    season TEXT,
    weather_summary TEXT,      -- JSON: temp, humidity, rainfall
    risk_level TEXT,           -- HIGH, MEDIUM, LOW
    message_text TEXT,         -- Generated by Gemini
    message_voice_url TEXT,    -- ElevenLabs audio file path
    poster_image_url TEXT,     -- Generated poster path
    status TEXT DEFAULT 'pending',  -- pending, approved, sent, cancelled
    campaign_type TEXT,        -- 'weather_alert' or 'disease_product'
    created_at TIMESTAMP,
    scheduled_at TIMESTAMP,
    sent_at TIMESTAMP
);

-- NDVI alerts table
CREATE TABLE ndvi_alerts (
    id INTEGER PRIMARY KEY,
    district TEXT,
    state TEXT,
    latitude REAL,
    longitude REAL,
    ndvi_value REAL,
    stress_level TEXT,         -- severe, moderate, healthy
    predicted_disease TEXT,    -- from our rules
    field_verified INTEGER DEFAULT 0,  -- 0=pending, 1=verified
    actual_issue TEXT,         -- what field team found
    manual_campaign_id INTEGER, -- if manual campaign launched
    created_at TIMESTAMP,
    verified_at TIMESTAMP
);

-- Message delivery log
CREATE TABLE delivery_log (
    id INTEGER PRIMARY KEY,
    campaign_id INTEGER,
    phone_number TEXT,
    channel TEXT,              -- whatsapp_text, whatsapp_voice, sms, voice_call
    status TEXT,               -- queued, sent, delivered, failed
    sent_at TIMESTAMP,
    FOREIGN KEY (campaign_id) REFERENCES campaigns(id)
);
```

---

## 🔄 Complete Flow (Step-by-Step)

### Flow A: Generic Weather Alert Campaign

```
1. TRIGGER: Daily cron job (or manual button) at 6 AM
       │
2. GET CURRENT SEASON
   ├─ June-October → Kharif
   ├─ November-March → Rabi  
   └─ April-May → Zaid (summer)
       │
3. FILTER DISTRICTS from Excel Sheet 1
   └─ Only districts where current season crops are grown
   └─ Result: ~200-400 districts
       │
4. FETCH WEATHER (OpenWeatherMap One Call 3.0)
   ├─ For each district: lat/lon → 7-day forecast
   ├─ Extract: daily temp, humidity, rainfall probability
   ├─ Batch: 50 districts at a time, 10 parallel threads
   └─ Store in memory/DB
       │
5. CHECK: Should we send alert?
   ├─ IF rain predicted in next 3 days → YES, alert about rain
   ├─ IF temperature extreme (>40°C or <5°C) → YES, alert
   ├─ IF humidity >85% sustained → YES, disease risk alert
   └─ IF nothing significant → SKIP this district
       │
6. GENERATE MESSAGE (Gemini 2.5 Flash)
   ├─ Input: district, weather data, crop, language
   ├─ Prompt: "Generate a farmer advisory in {language}..."
   └─ Output: text message in regional language
       │
7. GENERATE VOICE (ElevenLabs)
   ├─ Input: text message
   ├─ Output: OGG audio file
   └─ Store locally
       │
8. STORE AS CAMPAIGN in SQLite
   └─ status = 'pending' (waiting for approval if manual mode)
       │
9. DASHBOARD shows campaign → Team approves/rejects
       │
10. DELIVERY via Twilio
    ├─ Day 1: WhatsApp text + SMS
    ├─ Day 2: WhatsApp voice note + poster
    └─ Day 3: Follow-up reminder
```

### Flow B: Disease Prediction + Product Campaign

```
1. TRIGGER: Same daily cron, runs AFTER Flow A
       │
2. FOR EACH DISTRICT (already have weather data from Flow A):
   ├─ Get district's crops from Sheet 1
   ├─ Get weather: avg temp, avg humidity, total rainfall (7 days)
   └─ For each crop in this district:
         │
3. MATCH AGAINST DISEASE RULES (Sheet 2)
   ├─ Check: Is temp between min_temp and max_temp?
   ├─ Check: Is humidity between min_humidity and max_humidity?
   ├─ Check: Is rainfall above/below threshold?
   ├─ Check: Is it the right season?
   └─ IF ALL conditions match → Disease RISK = HIGH
   └─ IF 3 out of 4 match → Disease RISK = MEDIUM
   └─ IF <3 match → Disease RISK = LOW (skip)
         │
4. GET SYNGENTA PRODUCT (Sheet 3)
   ├─ Disease name → Product name, dosage, application
   └─ If no match found → skip (don't recommend random product)
         │
5. CHECK DUPLICATE: Already sent for this district+disease in last 10 days?
   ├─ YES → Skip
   └─ NO → Continue
         │
6. GENERATE MARKETING MESSAGE (Gemini 2.5 Flash)
   ├─ Input: crop, disease, product, dosage, weather, language
   ├─ Different from generic alert — this is PRODUCT MARKETING
   └─ Output: persuasive message in regional language
         │
7. GENERATE POSTER (HTML → Image)
   ├─ Template with: crop image, disease warning, product image
   ├─ Text in regional language
   └─ Syngenta branding
         │
8. GENERATE VOICE (ElevenLabs)
         │
9. STORE AS CAMPAIGN → Dashboard → Approve → Deliver
```

### Flow C: NDVI Crop Health Monitoring

```
1. TRIGGER: Weekly (every Monday)
       │
2. FETCH NDVI DATA (NASA AppEEARS or MODIS API)
   ├─ For India: Grid of points covering agricultural regions
   ├─ Get NDVI values (0 to 1 scale)
   └─ Filter: Only points where NDVI < 0.3 (stressed)
       │
3. REVERSE GEOCODE stressed points (Nominatim)
   ├─ lat/lon → district, state
   └─ Map to our district database
       │
4. CROSS-REFERENCE with our disease predictions
   ├─ IF we predicted disease here AND NDVI is low
   │  → Confirms our prediction, note this
   ├─ IF we did NOT predict disease but NDVI is low
   │  → Something else is wrong, needs field verification
   └─ Either way → Create NDVI alert
       │
5. NDVI DASHBOARD shows:
   ├─ Map of India with stressed areas highlighted
   ├─ List of affected districts
   ├─ Our predicted cause vs "needs verification"
   └─ Assign to field team button
       │
6. FIELD TEAM gets alert → Goes to verify
   ├─ IF confirmed our prediction → Push products to retailers
   ├─ IF different issue found → Team updates the system
   │  └─ Manual campaign can be launched for that specific issue
   └─ Status updates on dashboard
```

---

## 🛠️ Tech Stack (Final)

| Component | Technology | Why |
|-----------|-----------|-----|
| **Backend** | Python Flask | Tu jaanta hai, simple, fast |
| **Frontend** | Vue.js 3 + Vite | Tu jaanta hai, modern |
| **Database** | SQLite | Simple, no setup, portable |
| **AI Content** | Google Gemini 2.5 Flash | Free, multilingual, powerful |
| **Voice TTS** | ElevenLabs API | Hindi/Tamil support, easy API |
| **Weather** | OpenWeatherMap One Call 3.0 | Free 1000/day, 8-day forecast |
| **Satellite** | NASA MODIS/AppEEARS | Free, NDVI data |
| **Messaging** | Twilio (WhatsApp sandbox + SMS) | Free sandbox for demo |
| **Geocoding** | Nominatim (OpenStreetMap) | Free, no key needed |
| **Charts** | Chart.js + vue-chartjs | Free, beautiful charts |
| **Task Queue** | Python threading / APScheduler | Simple scheduling |
| **Poster Gen** | HTML templates → Pillow/imgkit | No extra service needed |

---

> [!IMPORTANT]
> **Next Parts:**
> - Part 2: Module breakdown + Emergent prompts
> - Part 3: Database schemas + API integration code details
> - Part 4: Dashboard UI + Campaign scheduling logic
