# 🆕 5 Adopted Features — Detail Guide

---

## Feature 1: Open-Meteo API (Replace OpenWeatherMap)

### Kyun Better?
| | OpenWeatherMap | Open-Meteo |
|---|---|---|
| API Key | Required ✗ | **Not needed** ✓ |
| Free Limit | 1000 calls/day | **Unlimited** |
| Forecast | 8 days | **16 days** |
| Hourly humidity | Paid | **Free** |
| Cost | Free → Paid after limit | **Forever free** |

### API Call Example:
```python
import requests

def fetch_weather(lat, lon):
    """Open-Meteo — NO API KEY needed!"""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": [
            "temperature_2m_max", "temperature_2m_min",
            "precipitation_sum", "rain_sum",
            "relative_humidity_2m_mean"  # humidity bhi free!
        ],
        "timezone": "Asia/Kolkata",
        "forecast_days": 7  # 7 days use karenge (accuracy best)
    }
    resp = requests.get(url, params=params, timeout=15)
    data = resp.json()
    
    forecast = []
    for i in range(len(data['daily']['time'])):
        forecast.append({
            'date': data['daily']['time'][i],
            'temp_max': data['daily']['temperature_2m_max'][i],
            'temp_min': data['daily']['temperature_2m_min'][i],
            'rainfall': data['daily']['precipitation_sum'][i],
            'humidity': data['daily']['relative_humidity_2m_mean'][i]
        })
    return forecast
```

### Impact on Pipeline:
- `.env` se `OPENWEATHER_API_KEY` hatao — ek key kam
- Rate limiting ki tension nahi — unlimited calls
- Batch me 690 districts bhi fetch kar sakte ho bina worry ke

---

## Feature 2: Edge TTS (Replace ElevenLabs)

### Kyun Better?
| | ElevenLabs | Edge TTS |
|---|---|---|
| Free Limit | 10,000 chars/month | **Unlimited** |
| API Key | Required | **Not needed** |
| Hindi Quality | Good | **Equally good** (Microsoft Azure engine) |
| Tamil/Telugu | Weak | **Strong** (Indian languages supported) |
| Install | API calls | `pip install edge-tts` (offline capable) |

### Supported Indian Voices:
```
Hindi:    hi-IN-SwaraNeural (Female), hi-IN-MadhurNeural (Male)
Tamil:    ta-IN-PallaviNeural (Female), ta-IN-ValluvarNeural (Male)
Telugu:   te-IN-ShrutiNeural (Female), te-IN-MohanNeural (Male)
Kannada:  kn-IN-SapnaNeural (Female), kn-IN-GaganNeural (Male)
Marathi:  mr-IN-AarohiNeural (Female)
Bengali:  bn-IN-TanishaaNeural (Female), bn-IN-BashkarNeural (Male)
Gujarati: gu-IN-DhwaniNeural (Female), gu-IN-NiranjanNeural (Male)
Malayalam:ml-IN-SobhanaNeural (Female)
Punjabi:  pa-IN-OjasNeural (Male)
Odia:     or-IN-SubhasiniNeural (Female)
```

### Code:
```python
import edge_tts
import asyncio

# Language to voice mapping
VOICE_MAP = {
    'Hindi': 'hi-IN-SwaraNeural',
    'Tamil': 'ta-IN-PallaviNeural',
    'Telugu': 'te-IN-ShrutiNeural',
    'Marathi': 'mr-IN-AarohiNeural',
    'Bengali': 'bn-IN-TanishaaNeural',
    'Kannada': 'kn-IN-SapnaNeural',
    'Gujarati': 'gu-IN-DhwaniNeural',
    'Malayalam': 'ml-IN-SobhanaNeural',
    'Punjabi': 'pa-IN-OjasNeural',
    'Odia': 'or-IN-SubhasiniNeural',
    'Assamese': 'as-IN-PriyomNeural',
    'Urdu': 'ur-IN-GulNeural',
}

async def generate_voice(text, language, output_path):
    """Generate voice message in regional language"""
    voice = VOICE_MAP.get(language, 'hi-IN-SwaraNeural')
    
    communicate = edge_tts.Communicate(text, voice, rate="-10%")
    await communicate.save(output_path)  # Saves as MP3
    return output_path

# Usage:
# asyncio.run(generate_voice("Kisan bhai, aapki fasal me...", "Hindi", "msg.mp3"))
```

### WhatsApp Voice Note Conversion:
```python
import subprocess

def mp3_to_ogg(mp3_path, ogg_path):
    """WhatsApp voice note = OGG Opus format"""
    subprocess.run([
        'ffmpeg', '-i', mp3_path,
        '-c:a', 'libopus', '-b:a', '32k',
        ogg_path
    ], check=True)
    return ogg_path
```

---

## Feature 3: Farmer Feedback Loop (2-Way Communication)

### Concept:
```
CURRENT (1-way):  System → Farmer  (message bheja, khatam)
NEW (2-way):      System → Farmer → System → Improve

Example:
  System sends: "Aapki Cotton me Bollworm ka khatra. Ampligo spray karein."
  
  Auto-reply prompt:
  "Jawab dein:
   1 → Product use kiya ✅
   2 → Product available nahi mila ❌  
   3 → Madad chahiye, call karein 📞"
  
  Farmer replies: "1"
  
  System logs: {district: Nagpur, disease: Bollworm, product: Ampligo, 
                feedback: "used", timestamp: "2026-05-15 10:30"}
```

### Database Table:
```sql
CREATE TABLE farmer_feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    campaign_id INTEGER,
    district TEXT,
    farmer_phone TEXT,       -- hashed for privacy
    feedback_code INTEGER,   -- 1=used, 2=not_available, 3=need_help
    feedback_text TEXT,       -- if they type something custom
    received_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(campaign_id) REFERENCES campaigns(id)
);
```

### How It Works (Twilio Webhook):
```python
# When farmer replies to WhatsApp, Twilio calls our webhook
@app.route('/api/webhook/twilio', methods=['POST'])
def handle_farmer_reply():
    from_number = request.form.get('From')
    body = request.form.get('Body', '').strip()
    
    # Find which campaign this reply belongs to
    campaign = db.get_last_campaign_for_number(from_number)
    
    if body in ['1', '2', '3']:
        feedback_map = {
            '1': 'product_used',
            '2': 'product_not_available', 
            '3': 'need_help'
        }
        db.save_feedback(campaign['id'], from_number, 
                         feedback_code=int(body),
                         feedback_text=feedback_map[body])
        
        # Auto-respond based on feedback
        if body == '1':
            reply = "Dhanyavaad! Aapki fasal ki suraksha humari zimmedari hai."
        elif body == '2':
            reply = "Hum aapke nazdeeki retailer ko inform kar rahe hain. Jaldi available hoga."
            # TRIGGER: Notify nearest retailer about demand!
            notify_retailer(campaign['district'], campaign['product'])
        elif body == '3':
            reply = "Humara expert jaldi aapko call karega. Dhanyavaad."
            # TRIGGER: Create support ticket
            create_support_ticket(from_number, campaign)
        
        send_whatsapp_reply(from_number, reply)
    
    return "OK", 200
```

### Dashboard Analytics from Feedback:
```
Campaign: Bollworm Alert — Nagpur (May 14)
├── Sent: 150 farmers
├── Delivered: 142 (94.7%)
├── Read: 118 (83.1%)
├── Replied: 67 (47.2%)
│   ├── "1" Product Used: 45 (67.2%)     ← SUCCESS METRIC
│   ├── "2" Not Available: 15 (22.4%)    ← SUPPLY CHAIN GAP
│   └── "3" Need Help: 7 (10.4%)         ← SUPPORT NEEDED
└── Conversion Rate: 30% (45/150)
```

> [!IMPORTANT]
> **Judges ke liye ye GOLD hai** — ye dikhata hai ki system sirf messages nahi bhejta, 
> farmer engagement TRACK karta hai aur real-time supply chain insights deta hai.

---

## Feature 4: A/B Testing for Campaign Messages

### Concept:
```
Same disease alert, 2 different message styles:

VARIANT A (Informational):
"Nagpur mein Cotton pe Bollworm ka khatra hai. Ampligo 80ml/acre spray karein. 
Nazdeeki dukan se lein."

VARIANT B (Urgency + Emotional):
"⚠️ Kisan bhai! Aapki Cotton fasal khatre mein hai! Bollworm 3 din mein 
fasal barbad kar sakta hai. Aaj hi Ampligo spray karein — fasal bachayein! 🌿"

System: 50% farmers ko A bhejo, 50% ko B
Track: Kaunsa zyada feedback/engagement laata hai
Result: Winner variant future campaigns me default ban jaaye
```

### Implementation:
```python
import random

def create_ab_test_campaign(campaign_id, district, variants):
    """Split farmers into 2 groups for A/B testing"""
    farmers = db.get_farmer_numbers(district)
    random.shuffle(farmers)
    
    mid = len(farmers) // 2
    group_a = farmers[:mid]
    group_b = farmers[mid:]
    
    # Create test record
    test_id = db.create_ab_test({
        'campaign_id': campaign_id,
        'variant_a_message': variants['a'],
        'variant_b_message': variants['b'],
        'group_a_count': len(group_a),
        'group_b_count': len(group_b),
        'status': 'running',
        'created_at': datetime.now()
    })
    
    # Send variant A
    for phone in group_a:
        send_message(phone, variants['a'])
        db.log_ab_delivery(test_id, phone, variant='A')
    
    # Send variant B
    for phone in group_b:
        send_message(phone, variants['b'])
        db.log_ab_delivery(test_id, phone, variant='B')
    
    return test_id

def evaluate_ab_test(test_id):
    """After 48 hours, check which variant won"""
    results = db.get_ab_test_results(test_id)
    
    a_feedback = results['variant_a']['feedback_count']
    b_feedback = results['variant_b']['feedback_count']
    a_total = results['variant_a']['sent_count']
    b_total = results['variant_b']['sent_count']
    
    a_rate = a_feedback / a_total if a_total > 0 else 0
    b_rate = b_feedback / b_total if b_total > 0 else 0
    
    winner = 'A' if a_rate > b_rate else 'B'
    
    return {
        'winner': winner,
        'variant_a_rate': f"{a_rate*100:.1f}%",
        'variant_b_rate': f"{b_rate*100:.1f}%",
        'recommendation': f"Variant {winner} performed better. Use for future campaigns."
    }
```

### Gemini Prompt for Generating Variants:
```python
AB_TEST_PROMPT = """
Generate 2 different message variants for A/B testing.

Context: {disease} risk in {district} for {crop}. Product: {product}.
Language: {language}

VARIANT A - Informational tone:
- Facts-based, calm, professional
- Focus on what to do

VARIANT B - Urgency + Emotional tone:  
- Create urgency (but don't panic)
- Emotional connection to crop/family
- Call-to-action with exclamation

Both should include product name and dosage.
Write in {language} with proper script.
"""
```

### Dashboard Display:
```
A/B Test Results — Bollworm Campaign (Nagpur)
┌─────────────────────────────────────┐
│ Variant A (Informational)           │
│ Sent: 75 | Replies: 23 | Rate: 30% │
│ ████████████░░░░░░░░                │
├─────────────────────────────────────┤
│ Variant B (Urgency) ⭐ WINNER      │
│ Sent: 75 | Replies: 38 | Rate: 51% │
│ ████████████████████░░              │
└─────────────────────────────────────┘
→ Variant B wins! Auto-applied to future Bollworm campaigns.
```

---

## Feature 5: Channel-Specific Cooldowns

### Concept:
Ek hi farmer ko baar baar message nahi bhejenge. Har channel ka alag cooldown:

```
Channel     │ Cooldown │ Why
────────────┼──────────┼────────────────────────────
SMS         │ 24 hours │ SMS costly + annoying if frequent
WhatsApp    │ 48 hours │ Rich content, needs time to read/act
Voice       │ 7 days   │ Most intrusive, weekly max
Poster      │ 48 hours │ Same as WhatsApp (sent together)
────────────┼──────────┼────────────────────────────
EXCEPTION   │ 0 hours  │ Emergency (severe weather/pest outbreak)
```

### Implementation:
```python
from datetime import datetime, timedelta

COOLDOWNS = {
    'sms': timedelta(hours=24),
    'whatsapp_text': timedelta(hours=48),
    'whatsapp_voice': timedelta(days=7),
    'whatsapp_poster': timedelta(hours=48),
}

def can_send_message(district, channel, disease=None):
    """Check if cooldown has passed for this district+channel"""
    
    last_delivery = db.get_last_delivery(
        district=district, 
        channel=channel
    )
    
    if last_delivery is None:
        return True  # Never sent before
    
    elapsed = datetime.now() - last_delivery['sent_at']
    cooldown = COOLDOWNS.get(channel, timedelta(hours=48))
    
    if elapsed < cooldown:
        return False  # Still in cooldown
    
    # Also check: Don't send SAME disease within 10 days
    if disease:
        same_disease = db.get_last_delivery(
            district=district,
            disease=disease
        )
        if same_disease and (datetime.now() - same_disease['sent_at']) < timedelta(days=10):
            return False
    
    return True

def send_with_cooldown(campaign):
    """Smart sending with cooldown checks"""
    district = campaign['district']
    channels = campaign['channels']  # ['sms', 'whatsapp_text', ...]
    
    sent_channels = []
    skipped_channels = []
    
    for channel in channels:
        if can_send_message(district, channel, campaign.get('disease')):
            # Send it
            deliver_message(campaign, channel)
            sent_channels.append(channel)
        else:
            remaining = get_cooldown_remaining(district, channel)
            skipped_channels.append({
                'channel': channel,
                'reason': f"Cooldown active. Next send in {remaining}"
            })
    
    return {
        'sent': sent_channels,
        'skipped': skipped_channels
    }
```

### Emergency Override:
```python
def send_emergency_alert(district, alert_type, message):
    """
    Emergencies bypass ALL cooldowns:
    - Severe weather (cyclone, flood, hailstorm)
    - Pest outbreak (locust swarm, etc.)
    """
    # Force send on ALL channels immediately
    for channel in ['sms', 'whatsapp_text']:
        deliver_message({
            'district': district,
            'message': f"🚨 EMERGENCY: {message}",
            'channel': channel,
            'is_emergency': True  # Logged separately
        }, channel)
```

### Dashboard Config UI:
```
Channel Settings (Admin can customize):
┌──────────────┬────────────┬─────────────┐
│ Channel      │ Cooldown   │ Active Hours │
├──────────────┼────────────┼─────────────┤
│ SMS          │ [24] hours │ 7AM - 9PM    │
│ WhatsApp     │ [48] hours │ 6AM - 10PM   │
│ Voice Note   │ [7] days   │ 8AM - 6PM    │
│ Emergency    │ [0] bypass │ 24/7         │
└──────────────┴────────────┴─────────────┘
[Save Settings]
```

---

## 📊 Updated Tech Stack (After Adoption)

```
BEFORE (3 API keys needed):
  OpenWeatherMap  → API key required
  ElevenLabs      → API key required  
  Gemini          → API key required
  Twilio          → API key required
  Total: 4 API keys

AFTER (only 2 API keys needed):
  Open-Meteo      → NO key needed ✅
  Edge TTS        → NO key needed ✅ (pip install)
  Gemini          → API key required
  Twilio          → API key required
  Total: 2 API keys  ← HALF the setup!
```

> [!TIP]
> **Setup time 30 min se 10 min ho gaya!** Sirf Gemini + Twilio ke keys banane hain. Baki sab free + keyless.
