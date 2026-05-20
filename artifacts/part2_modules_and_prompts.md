# 🚀 KrishiConnect AI — Part 2/4: Module Breakdown + Emergent Prompts

---

## 📦 Module Breakdown (Build Order)

> [!IMPORTANT]
> **Total 7 Modules.** Har module ek independent piece hai jo Emergent pe bana sakte ho.
> Each module = 1 Emergent account (100 credits). GitHub pe push karo, next account me reference do.

```
MODULE 1: Database + Data Layer (Foundation)
    ↓
MODULE 2: Weather Engine (API Integration)
    ↓
MODULE 3: Disease Prediction Engine (Rule Matching)
    ↓
MODULE 4: AI Content Generator (Gemini + ElevenLabs)
    ↓
MODULE 5: Campaign Manager + Delivery (Twilio)
    ↓
MODULE 6: NDVI Monitoring (NASA Satellite)
    ↓
MODULE 7: Dashboard UI (Vue.js Frontend)
```

---

## 📦 MODULE 1: Database + Data Layer

**What it does:** Project setup, database schema, Excel data import, API configuration

**Emergent Prompt:**

```
I'm building an AI-powered agricultural marketing platform for a hackathon. 
This is the foundation module - database and data layer.

Tech Stack: Python Flask backend, SQLite database, Vue.js frontend (later).

Please build the following:

1. Flask app with proper project structure:
   backend/
   ├── app.py (main Flask app with CORS)
   ├── config.py (API keys from environment variables)
   ├── requirements.txt
   ├── models/
   │   └── database.py (SQLite setup + all tables)
   ├── services/ (empty init files for now)
   ├── routes/ (empty init files for now)
   └── data/ (folder for Excel files)

2. SQLite Database with these tables:

   districts_crops: (imported from Excel)
   - id, state, district, crop_name, season (kharif/rabi/zaid), 
     language, district_lat, district_lon
   
   disease_rules: (imported from Excel)
   - id, crop, disease_name, min_temp, max_temp, min_humidity, 
     max_humidity, min_rainfall, max_rainfall, season, description
   
   disease_products: (imported from Excel)  
   - id, disease_name, crop, syngenta_product, dosage, 
     application_method, product_type
   
   campaigns:
   - id, district, state, crop, disease, product, language, season,
     weather_data (JSON text), risk_level (HIGH/MEDIUM/LOW),
     message_text, message_voice_url, poster_image_url,
     status (pending/approved/sent/cancelled/rejected),
     campaign_type (weather_alert/disease_product/manual),
     auto_mode (boolean), created_at, scheduled_at, sent_at,
     delivery_day (1/2/3), batch_id
   
   ndvi_alerts:
   - id, district, state, latitude, longitude, ndvi_value,
     stress_level (severe/moderate/healthy), predicted_disease,
     field_verified (0/1), actual_issue, manual_campaign_id,
     created_at, verified_at
   
   delivery_log:
   - id, campaign_id (FK), phone_number, channel 
     (whatsapp_text/whatsapp_voice/whatsapp_poster/sms/voice_call),
     status (queued/sent/delivered/failed), sent_at, error_message

   farmer_numbers:
   - id, phone_number, district, state, source (cropwise_app/retailer/manual),
     preferred_channel, created_at

3. Excel import utility:
   - A Python script (import_data.py) that reads 3 Excel files 
     and populates the first 3 tables
   - Use openpyxl library
   - Handle errors gracefully
   - Print summary after import

4. Sample Excel templates:
   - Create sample Excel files with 10-15 rows each showing the 
     expected format, covering at least 5 Indian states, 10 districts,
     5 crops (Rice, Cotton, Wheat, Sugarcane, Groundnut), 
     8 diseases, and 8 Syngenta products

5. Database utility functions:
   - get_districts_by_season(season) → list of districts
   - get_crops_for_district(district) → list of crops
   - get_disease_rules(crop, season) → list of rules
   - get_product_for_disease(disease, crop) → product info
   - create_campaign(data_dict) → campaign_id
   - get_pending_campaigns(state=None) → list
   - update_campaign_status(id, status) → bool
   - get_campaigns_by_batch(batch_id) → list

6. Config file with environment variable loading:
   - OPENWEATHER_API_KEY
   - GEMINI_API_KEY
   - ELEVENLABS_API_KEY
   - TWILIO_ACCOUNT_SID
   - TWILIO_AUTH_TOKEN
   - TWILIO_WHATSAPP_NUMBER

Requirements.txt should include:
flask, flask-cors, google-generativeai, requests, openpyxl, 
python-dotenv, twilio, Pillow, apscheduler

Don't start coding the other modules yet - just the data foundation.
Make sure all database functions have proper error handling and logging.
```

**After building:** Push to GitHub. ✅

---

## 📦 MODULE 2: Weather Engine

**Emergent Prompt (reference GitHub repo):**

```
I have an existing Flask project on GitHub: [YOUR_GITHUB_URL]

This project has a SQLite database with district data (state, district, 
crop, season, lat/lon). I need to build the Weather Engine module.

Please build:

1. services/weather_service.py:
   - Uses OpenWeatherMap One Call API 3.0
   - Function: fetch_weather_for_district(lat, lon) 
     → returns 7-day forecast with daily: temp_min, temp_max, 
       humidity, rainfall_mm, weather_description, wind_speed
   - Function: fetch_weather_batch(districts_list)
     → processes multiple districts using ThreadPoolExecutor (10 threads)
     → respects rate limit: max 50 calls per minute
     → returns dict of {district_name: weather_data}
   - Function: should_send_weather_alert(weather_7day)
     → Returns True + reason if:
       - Rain predicted (>20mm) in next 3 days
       - Temperature extreme (>42°C or <5°C)
       - Humidity sustained >85% for 3+ days
       - Severe weather warning
     → Returns False if nothing significant
   - Proper error handling, retry logic (3 retries with backoff)
   - Caching: store fetched weather in SQLite with timestamp, 
     don't re-fetch if data is <6 hours old

2. services/season_service.py:
   - Function: get_current_season() → 'kharif'/'rabi'/'zaid'
     based on current month
   - Function: get_relevant_districts(season)
     → queries database for districts with crops in this season
     → returns list with district info + lat/lon

3. routes/weather_routes.py:
   - GET /api/weather/district/<district_name> → weather for one district
   - GET /api/weather/batch → trigger batch weather fetch for all 
     relevant districts in current season
   - GET /api/weather/alerts → get all districts with weather alerts
   - All routes return JSON responses

4. Add a weather_cache table to the database:
   - district, lat, lon, weather_data (JSON), fetched_at

The OpenWeatherMap One Call 3.0 endpoint is:
https://api.openweathermap.org/data/3.0/onecall?lat={lat}&lon={lon}&exclude=minutely,hourly&units=metric&appid={API_KEY}

Make sure batch processing shows progress (logging) and handles 
individual district failures without stopping the whole batch.
Test with at least 3 Indian cities: Delhi (28.61, 77.23), 
Chennai (13.08, 80.27), Mumbai (19.07, 72.87).
```

---

## 📦 MODULE 3: Disease Prediction Engine

**Emergent Prompt:**

```
I have an existing Flask project on GitHub: [YOUR_GITHUB_URL]

The project has:
- SQLite database with disease_rules table (crop, disease, weather thresholds)
- disease_products table (disease → Syngenta product mapping)
- Weather service that fetches 7-day forecasts
- Season service that filters relevant districts

Please build the Disease Prediction Engine:

1. services/disease_service.py:

   Function: predict_diseases(district, crop, weather_7day, season)
   Logic:
   - Get all disease rules for this crop + season from database
   - Calculate weather averages from 7-day forecast:
     avg_temp = average of daily (temp_min + temp_max) / 2
     avg_humidity = average of daily humidity
     total_rainfall = sum of daily rainfall
   - For each disease rule, check:
     a) avg_temp between min_temp and max_temp? (score +1)
     b) avg_humidity between min_humidity and max_humidity? (score +1)
     c) total_rainfall matches threshold? (score +1)
     d) season matches? (score +1)
   - Risk level:
     4/4 conditions match → HIGH risk
     3/4 conditions match → MEDIUM risk  
     <3 match → LOW risk (ignore)
   - Return list of {disease, risk_level, matching_conditions, score}
     sorted by score descending
   
   Function: get_product_recommendation(disease, crop)
   - Lookup disease_products table
   - Return: product_name, dosage, application_method, product_type
   
   Function: check_duplicate_campaign(district, disease, days=10)
   - Check if campaign for same district+disease was created in last N days
   - Return True if duplicate exists
   
   Function: run_disease_prediction_pipeline(season=None)
   - This is the MAIN orchestrator function
   - Step 1: Get current season (or use provided)
   - Step 2: Get all relevant districts
   - Step 3: For each district, fetch weather (use cached if available)
   - Step 4: For each district+crop combo, predict diseases
   - Step 5: Filter only HIGH and MEDIUM risk
   - Step 6: Check for duplicates (skip if recently sent)
   - Step 7: Get product recommendation for each disease
   - Step 8: Create campaign entries in database (status='pending')
   - Step 9: Return summary: {total_districts, diseases_found, 
             campaigns_created, skipped_duplicates}
   - Use ThreadPoolExecutor for parallel processing
   - Log progress: "Processing district 45/300..."

2. routes/disease_routes.py:
   - GET /api/disease/predict/<district> → predict diseases for one district
   - POST /api/disease/run-pipeline → run full pipeline, return summary
   - GET /api/disease/campaigns/pending → list all pending disease campaigns
   - GET /api/disease/campaigns/by-state → grouped by state

3. Make sure the pipeline is efficient:
   - Don't re-fetch weather if already cached
   - Process districts in parallel (10 threads)
   - Total time for 300 districts should be under 5 minutes
   - Comprehensive logging at each step
```

---

## 📦 MODULE 4: AI Content Generator

**Emergent Prompt:**

```
I have an existing Flask project on GitHub: [YOUR_GITHUB_URL]

The project has disease predictions, product recommendations, weather data,
and district/language information in SQLite. Now I need the AI content 
generation module.

Please build:

1. services/content_service.py:

   Uses Google Gemini 2.5 Flash API (google-generativeai library)
   
   Function: generate_weather_alert(district, state, crop, weather_data, language)
   - Creates a farmer-friendly weather advisory
   - Must be in the specified regional language (Hindi, Tamil, Telugu, 
     Marathi, Punjabi, Kannada, Bengali, Gujarati, Odia)
   - Prompt should instruct Gemini to:
     a) Use simple farmer-friendly language
     b) Write in proper script (Devanagari for Hindi, Tamil script for Tamil, etc.)
     c) Include specific actionable advice based on weather
     d) Keep WhatsApp version under 150 words
     e) Keep SMS version under 50 words (also generate)
     f) Include relevant emoji for WhatsApp
     g) Mention specific dates (e.g., "14-16 May ko baarish ho sakti hai")
   - Return: {whatsapp_text, sms_text, voice_script}

   Function: generate_disease_campaign(district, state, crop, disease, 
             product, dosage, application_method, weather_summary, language)
   - Creates marketing + advisory message for disease + product
   - Must be PERSUASIVE but HONEST
   - Prompt should instruct Gemini to:
     a) Start with the problem (disease risk)
     b) Explain why the weather is causing this
     c) Recommend the specific Syngenta product with dosage
     d) Include urgency if HIGH risk
     e) Add call-to-action (contact nearest retailer)
     f) Keep WhatsApp version under 200 words
     g) Generate SMS version (under 60 words)
     h) Generate voice script (natural conversational tone, 100 words)
     i) Write entirely in specified regional language + script
   - Return: {whatsapp_text, sms_text, voice_script, poster_text_headline, 
              poster_text_body}

   Function: generate_content_batch(campaigns_list)
   - Takes list of pending campaigns from database
   - Groups by language to optimize (similar language = similar prompt style)
   - Calls Gemini for each campaign
   - Respects rate limit: max 14 calls per minute (free tier)
   - Updates each campaign's message_text field in database
   - Returns: {total, successful, failed}
   - Uses asyncio or threading for parallel calls

2. services/voice_service.py:
   
   Uses ElevenLabs API (requests library, REST API)
   
   Function: generate_voice(text, language='hi')
   - POST to ElevenLabs API
   - Endpoint: https://api.elevenlabs.io/v1/text-to-speech/{voice_id}
   - Voice selection based on language:
     Hindi → use "Rachel" or any Hindi-capable voice
   - Output format: OGG (for WhatsApp voice notes)
   - Save audio file locally to: backend/static/audio/{campaign_id}.ogg
   - Return: file path
   - Error handling: if ElevenLabs fails, mark as 'voice_failed' and continue
   
   Function: generate_voice_batch(campaigns_list)
   - Process multiple campaigns
   - Track quota usage (10000 chars/month limit)
   - Skip if quota near exhaustion
   - Return: {total, successful, failed, chars_used}

3. services/poster_service.py:
   
   Uses Pillow (PIL) library to generate poster images
   
   Function: generate_poster(campaign_data)
   - Create a 1080x1080 image (WhatsApp friendly)
   - Layout:
     Top: Warning banner (red for HIGH, orange for MEDIUM)
     Middle: Disease name + crop icon (use emoji or text)
     Body: Product name + dosage + application method
     Footer: Syngenta branding + "Contact your nearest retailer"
   - All text in regional language
   - Use a clean, readable font (Noto Sans for Indian languages)
   - Save to: backend/static/posters/{campaign_id}.png
   - Return: file path
   
   Note: Download Noto Sans fonts that support Indian scripts
   from Google Fonts (NotoSansDevanagari, NotoSansTamil, etc.)

4. routes/content_routes.py:
   - POST /api/content/generate-weather → generate for one campaign
   - POST /api/content/generate-disease → generate for one campaign  
   - POST /api/content/generate-batch → process all pending campaigns
   - GET /api/content/preview/<campaign_id> → preview generated content
   - POST /api/content/regenerate/<campaign_id> → regenerate with tweaks

Install additional dependency: Pillow
Download Noto Sans fonts for Indian scripts.
```

---

## 📦 MODULE 5: Campaign Manager + Delivery

**Emergent Prompt:**

```
I have an existing Flask project on GitHub: [YOUR_GITHUB_URL]

The project generates campaigns with text messages, voice audio, and 
poster images. Now I need the campaign management and message delivery system.

Please build:

1. services/campaign_service.py:

   Function: get_campaigns_tree()
   - Returns campaigns organized as: State → District → Campaign list
   - For dashboard display
   - Include counts: total, pending, approved, sent per state/district
   
   Function: approve_campaigns(campaign_ids=None, state=None, district=None)
   - If campaign_ids provided: approve those specific campaigns
   - If state provided: approve ALL campaigns in that state
   - If district provided: approve all in that district
   - Update status from 'pending' to 'approved'
   - Set scheduled_at based on scheduling logic (next available slot)
   - Return: count of approved campaigns
   
   Function: reject_campaigns(campaign_ids)
   - Set status to 'rejected'
   
   Function: delete_campaigns(campaign_ids)
   - Soft delete (set status to 'cancelled')
   
   Function: get_auto_mode() / set_auto_mode(enabled)
   - Toggle auto-mode: if True, new campaigns are auto-approved
   
   Function: schedule_campaign_delivery(campaign_id)
   - Implements the 3-day delivery cycle:
     Day 1 Morning (8-9 AM): WhatsApp text + SMS
     Day 2 Morning (9-10 AM): WhatsApp voice + poster
     Day 3 Evening (5-6 PM): Follow-up reminder
   - Creates entries in delivery_log with scheduled times
   - Assigns delivery_day (1, 2, or 3) to each entry
   
   Function: get_campaign_schedule()
   - Returns all scheduled deliveries for today/tomorrow
   - Grouped by time slot

2. services/delivery_service.py:

   Uses Twilio API for actual message sending
   
   Function: send_whatsapp_text(phone, message, campaign_id)
   - Uses Twilio WhatsApp sandbox
   - Logs result to delivery_log
   
   Function: send_whatsapp_voice(phone, audio_url, campaign_id)
   - Sends OGG audio as WhatsApp media message
   - Audio must be publicly accessible URL (use ngrok for demo)
   
   Function: send_whatsapp_poster(phone, image_url, caption, campaign_id)
   - Sends poster image with caption text
   
   Function: send_sms(phone, message, campaign_id)
   - Standard Twilio SMS
   
   Function: send_voice_call(phone, message_text, campaign_id)
   - Twilio voice call with TTS (using <Say> TwiML)
   - For feature phone users
   
   Function: process_delivery_queue()
   - Gets all deliveries scheduled for current time window
   - Sends each one via appropriate channel
   - Updates delivery_log status
   - Rate limiting: max 1 message per second (Twilio limits)
   - Error handling: mark failed, continue with next
   
   Function: get_delivery_stats(campaign_id=None)
   - Returns: total_sent, total_delivered, total_failed per channel

3. services/scheduler_service.py:
   
   Uses APScheduler for timed tasks
   
   - Schedule daily pipeline: 6 AM → run weather + disease pipeline
   - Schedule content generation: 6:30 AM → generate all pending content
   - Schedule delivery: 8 AM, 9 AM, 5 PM → process delivery queue
   - Schedule weekly NDVI check: Monday 7 AM
   - Configurable: can enable/disable individual schedules
   - Each job logs start/end time and results

4. routes/campaign_routes.py:
   - GET /api/campaigns → all campaigns with filters 
     (state, district, status, type)
   - GET /api/campaigns/tree → state→district tree structure
   - PUT /api/campaigns/approve → approve campaigns (body: ids or state)
   - PUT /api/campaigns/reject → reject campaigns
   - DELETE /api/campaigns → soft delete
   - GET /api/campaigns/schedule → today's delivery schedule
   - POST /api/campaigns/toggle-auto → toggle auto mode
   - POST /api/campaigns/run-pipeline → manually trigger full pipeline
   - GET /api/campaigns/stats → delivery statistics

5. routes/delivery_routes.py:
   - POST /api/delivery/send-now/<campaign_id> → send immediately
   - POST /api/delivery/process-queue → process current queue
   - GET /api/delivery/log/<campaign_id> → delivery log for a campaign
   - GET /api/delivery/stats → overall delivery statistics

For Twilio setup, use environment variables for credentials.
The Twilio WhatsApp sandbox number is: whatsapp:+14155238886
```

---

## 📦 MODULE 6: NDVI Monitoring

**Emergent Prompt:**

```
I have an existing Flask project on GitHub: [YOUR_GITHUB_URL]

I need to add NDVI (Normalized Difference Vegetation Index) monitoring
using NASA data to detect crop stress and alert field teams.

Please build:

1. services/ndvi_service.py:

   Function: fetch_ndvi_data(lat, lon, date_range=30)
   - Use NASA POWER API (free, no auth needed)
   - Endpoint: https://power.larc.nasa.gov/api/temporal/daily/point
   - Parameters: community=AG, parameters=ALLSKY_SFC_SW_DWN 
     (as proxy for vegetation health)
   - OR use the MODIS NDVI approach:
     Agromonitoring API: https://api.agromonitoring.com/agro/1.0/ndvi
   - Return: NDVI value for the location
   
   Function: get_india_grid_points()
   - Return a grid of lat/lon points covering India's agricultural areas
   - Spacing: ~0.5 degree (~55km) → about 200-300 points
   - Focus on major agricultural states
   - Each point has approximate district mapping
   
   Function: analyze_ndvi_batch()
   - Fetch NDVI for all grid points
   - Classify each:
     NDVI < 0.2 → SEVERE stress (red alert)
     NDVI 0.2-0.35 → MODERATE stress (orange alert)
     NDVI 0.35-0.5 → MILD stress (yellow, monitor)
     NDVI > 0.5 → HEALTHY (green, skip)
   - For stressed areas: reverse geocode to get district
   - Cross-reference with our disease predictions
   - Create ndvi_alerts entries in database
   - Return: {total_points, severe, moderate, healthy, alerts_created}
   
   Function: reverse_geocode_to_district(lat, lon)
   - Use Nominatim API (free)
   - Extract: district, state from response
   - Cache results (same coordinates = same district)
   - Rate limit: 1 request per second
   
   Function: get_ndvi_alerts(state=None, verified=None)
   - Return alerts with filters
   - Include cross-referenced disease predictions
   
   Function: verify_alert(alert_id, actual_issue, verified_by)
   - Mark alert as field-verified
   - Record actual issue found
   - If actual issue matches prediction → confirm
   - If different → record new finding
   
   Function: launch_manual_campaign(alert_id, disease, product, message)
   - Create a manual campaign from NDVI alert
   - Link back to alert via manual_campaign_id
   - Follow same content generation + delivery flow

2. routes/ndvi_routes.py:
   - POST /api/ndvi/scan → trigger NDVI scan for all India
   - GET /api/ndvi/alerts → get all alerts with filters
   - GET /api/ndvi/alerts/map-data → data formatted for map display
     (lat, lon, ndvi_value, stress_level, district)
   - PUT /api/ndvi/alerts/<id>/verify → mark as verified by field team
   - POST /api/ndvi/alerts/<id>/manual-campaign → launch manual campaign
   - GET /api/ndvi/stats → summary statistics

Note: For the hackathon demo, if live NDVI data is slow to fetch,
create a mock/simulation mode that generates realistic NDVI data
based on our disease predictions (stressed where we predict disease).
This way the demo always works even if NASA API is slow.
```

---

## 📦 MODULE 7: Vue.js Dashboard (Frontend)

**Emergent Prompt:**

```
I have a Flask backend on GitHub: [YOUR_GITHUB_URL]

The backend has these API endpoints:
- /api/weather/* (weather data and alerts)
- /api/disease/* (disease predictions, pipeline)
- /api/content/* (AI content generation)
- /api/campaigns/* (campaign management, approval, tree structure)
- /api/delivery/* (message delivery)
- /api/ndvi/* (satellite crop health)

Build a Vue.js 3 frontend (using Vite) with a premium, modern dark-theme 
dashboard. Use Vanilla CSS with gradients, glassmorphism, and micro-animations.

Pages needed:

1. DASHBOARD (Home page - /):
   - Top stats cards: Total Campaigns, Districts Covered, Messages Sent, 
     Conversion Rate (animated counters)
   - Weather alerts map (use a simple India SVG map or list view)
   - Active campaigns chart (Chart.js bar chart by state)
   - Recent activity feed

2. CAMPAIGN MANAGER (/campaigns):
   - Two tabs: "Auto Campaigns" and "Manual Campaigns"
   - LEFT SIDEBAR: State → District tree (expandable/collapsible)
     - Each state shows count badge
     - Click state → shows districts under it
     - Click district → filters campaigns
   - MAIN AREA: Campaign cards showing:
     - District, crop, disease, product, risk level (color coded)
     - Preview of generated message (truncated)
     - Status badge (pending/approved/sent)
     - Action buttons: Approve, Reject, Delete, Preview
   - TOP BAR:
     - Auto/Manual mode toggle switch
     - "Approve All" button for selected state
     - "Run Pipeline" button to trigger new predictions
     - Status filters (All/Pending/Approved/Sent)
   - When auto mode is ON: show indicator that campaigns auto-approve

3. CAMPAIGN PREVIEW MODAL:
   - Shows full generated content:
     - WhatsApp text preview (in a phone mockup frame)
     - SMS text preview
     - Voice audio player (play the generated OGG)
     - Poster image preview
   - "Regenerate" button
   - "Approve & Schedule" button
   - Shows delivery schedule (Day 1, Day 2, Day 3 breakdown)

4. NDVI MONITORING (/ndvi):
   - TOP: Summary cards (Severe, Moderate, Healthy counts)
   - MAIN: Grid/Table of NDVI alerts
     - Each alert shows: district, state, NDVI value, stress level,
       predicted disease, verification status
     - Color-coded rows by stress level
   - Actions per alert:
     - "Assign to Field Team" button
     - "Mark Verified" button with form:
       - Dropdown: Confirmed / Different Issue / False Alarm
       - Text field: actual issue description
     - "Launch Manual Campaign" button (opens campaign creator)
   - OPTIONAL: Simple India map with colored dots at alert locations

5. CONTENT GENERATOR (/generate):
   - Manual content generation form:
     - Select: State, District, Crop, Season
     - Auto-fills: Language, Weather data
     - Predicted diseases shown (auto from rules)
     - Select disease + product
     - "Generate Content" button
   - Preview generated content (same as campaign preview)
   - "Save as Campaign" button

6. DELIVERY LOG (/delivery):
   - Table of all sent messages
   - Columns: Campaign, District, Channel, Phone, Status, Time
   - Filters: by channel, status, date
   - Stats at top: Sent, Delivered, Failed counts

7. SETTINGS (/settings):
   - API key configuration (masked inputs)
   - Scheduler settings (enable/disable each scheduled job)
   - Auto-mode toggle
   - Phone numbers management (add/remove test numbers)

Design Requirements:
- Dark theme with deep blue/purple gradient background
- Glassmorphism cards with subtle backdrop-blur
- Green/amber/red color coding for risk levels
- Smooth hover animations on cards
- Font: Inter from Google Fonts
- Responsive (works on desktop, tablet)
- Sidebar navigation with icons
- Use Chart.js for all charts (vue-chartjs)
- Loading skeletons while data fetches
- Toast notifications for actions

npm dependencies: vue-router, axios, chart.js, vue-chartjs
```

---

## 🔄 Emergent Multi-Account Strategy

```
Account 1 (100 credits): MODULE 1 (Database)
  → Push to GitHub
  
Account 2 (100 credits): MODULE 2 (Weather) 
  → Open GitHub repo, say "I have this project, add weather engine"
  
Account 3 (100 credits): MODULE 3 (Disease)
  → Open GitHub repo, say "I have weather working, add disease prediction"
  
Account 4 (100 credits): MODULE 4 (Content)
  → Open GitHub repo, say "add AI content generation for campaigns"
  
Account 5 (100 credits): MODULE 5 (Campaigns)
  → Open GitHub repo, say "add campaign management and Twilio delivery"
  
Account 6 (100 credits): MODULE 6 (NDVI)
  → Open GitHub repo, say "add NDVI satellite monitoring"
  
Account 7 (100 credits): MODULE 7 (Frontend)
  → Open GitHub repo, say "build Vue.js dashboard for this backend"
```

> [!TIP]
> **After each module:** Test locally before pushing to GitHub.
> Run `python app.py` and test each endpoint with browser or Postman.
> Fix any bugs using remaining credits on that account.
> Only push WORKING code to GitHub.

> [!WARNING]
> **Don't waste credits on styling or minor fixes!** Use Emergent only for 
> core functionality. Use Antigravity/Cursor for:
> - CSS tweaks and styling
> - Bug fixes
> - Small API changes
> - Adding more data to Excel sheets
> - Documentation
