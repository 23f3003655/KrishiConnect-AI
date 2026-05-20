# KrishiConnect AI — Project Context
# ====================================
# READ THIS FILE FIRST if continuing from a previous session.
# Last updated: 2026-05-14

## What Is This Project?
AI-powered agricultural marketing platform for Syngenta Hackathon (deadline: 19 May 2026).
Predicts crop diseases using weather + ML, generates regional language campaigns,
delivers via WhatsApp/SMS/Voice to smallholder farmers.

## Tech Stack
- Backend: Python Flask + SQLite
- Frontend: Vue.js 3 (Options API) + Vite
- Weather: Open-Meteo API (FREE, no key)
- Voice: Edge TTS (FREE, no key)
- AI Content: Google Gemini 2.5 Flash
- Messaging: Twilio WhatsApp Sandbox
- ML: scikit-learn RandomForest

## Data Files (in hackathon/ root)
1. Book1_final.xlsx — 5788 rows, State/District/Crop/Season/Language/Lat/Lon (690 districts)
2. ml_training_data_clean.xlsx — 3600 ML training samples, 14 crops, 26 diseases
3. disease_product_mapping.xlsx — 26 diseases mapped to Syngenta products
4. geocode_cache.json — 690 district coordinates cached

## Module Build Order
1. Database + Data Import (SQLite schema, Excel→DB import)
2. Weather Service (Open-Meteo, 7-day forecast, batch fetch)
3. Disease Prediction (ML model + rule-based fallback)
4. Content Generation (Gemini multilingual + Edge TTS voice + posters)
5. Campaign Manager (Scheduler, Twilio delivery, approval workflow)
6. NDVI Monitoring (NASA data + simulation + nearest district matching)
7. Frontend Dashboard (Vue.js, maps, campaign management)

## Key Features
- ML disease prediction (RandomForest, batch predict)
- Chemical cross-reference (disease→chemical→Syngenta product)
- 3-day staggered delivery (Day1:text, Day2:voice+poster, Day3:followup)
- Farmer feedback loop (Reply 1/2/3)
- A/B testing for message variants
- Channel cooldowns (SMS:24hr, WhatsApp:48hr, Voice:7day)
- Auto/Manual campaign approval mode
- NDVI nearest-district matching (Haversine)
- Unmapped disease dashboard alert
- Emergency alert bypass

## Current Build Status
- [x] Data preparation complete
- [x] All Excel files cleaned
- [x] 690 districts geocoded (100%)
- [x] 26/26 diseases mapped to Syngenta products
- [x] Module 1: Database -- DONE (11 tables, 690 districts, 5788 crops, 26 diseases)
- [x] Module 2: Weather -- DONE (Open-Meteo, batch fetch, caching, alerts)
- [x] Module 3: Disease Prediction -- DONE (ML 99% accuracy + rule fallback)
- [x] Module 4: Content Generation -- DONE (Gemini + template fallback + Edge TTS)
- [x] Module 5: Campaign Manager -- DONE (full pipeline, cooldowns, demo mode)
- [x] Module 6: NDVI -- DONE (Haversine matching, simulation, heatmap)
- [x] Module 7: Frontend Dashboard -- DONE (Vue + Leaflet, 3 views, dark mode)

## Project Structure
```
hackathon/
├── backend/
│   ├── app.py                    # Flask main app
│   ├── config.py                 # Configuration
│   ├── database.py               # DB initialization
│   ├── import_data.py            # Excel → SQLite importer
│   ├── models/
│   │   └── disease_model.pkl     # Trained ML model
│   ├── services/
│   │   ├── weather_service.py
│   │   ├── disease_service.py
│   │   ├── ml_disease_service.py
│   │   ├── content_service.py
│   │   ├── voice_service.py
│   │   ├── poster_service.py
│   │   ├── campaign_service.py
│   │   ├── ndvi_service.py
│   │   └── delivery_service.py
│   ├── routes/
│   │   ├── weather_routes.py
│   │   ├── disease_routes.py
│   │   ├── campaign_routes.py
│   │   ├── ndvi_routes.py
│   │   └── dashboard_routes.py
│   ├── static/
│   │   ├── audio/               # Generated voice files
│   │   ├── posters/             # Generated poster images
│   │   └── fonts/               # Noto Sans Indian fonts
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.vue
│   │   ├── main.js
│   │   ├── router/index.js
│   │   ├── views/
│   │   └── components/
│   └── package.json
├── Book1_final.xlsx
├── ml_training_data_clean.xlsx
├── disease_product_mapping.xlsx
├── geocode_cache.json
├── .env                          # API keys (don't commit)
├── .gitignore
└── README.md
```
