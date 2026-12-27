# 🌾 KrishiConnect AI

KrishiConnect AI predicts likely crop diseases from the weather forecast and warns farmers in their own language. It was built for the Syngenta Hackathon.

## What it does

- **Predicts disease risk.** A random forest model uses the 7-day forecast, crop, season and region, with rules as a fallback.
- **Finds a treatment.** Each of the 26 diseases is mapped to a matching crop protection product.
- **Writes the message.** Gemini writes regional-language text, and Edge TTS turns it into voice.
- **Sends it.** Campaigns go out on WhatsApp through Twilio, with cooldowns so farmers are not messaged too often.
- **Shows it on a dashboard.** Campaigns, crops, retailer stock and a crop health (NDVI) map. The NDVI values are simulated.

## Tech stack

| Part | Tools |
|---|---|
| Backend | Python, Flask, SQLite |
| Frontend | Vue 3, Vite, Leaflet |
| Machine learning | scikit-learn, pandas |
| Content and voice | Gemini, Edge TTS |
| Messaging and media | Twilio WhatsApp Sandbox, Cloudinary |
| Weather | Open-Meteo |

## Run it locally

You need Python 3 and Node.js.

**1. Backend**

```bash
git clone https://github.com/23f3003655/KrishiConnect-AI.git
cd KrishiConnect-AI
pip install -r backend/requirements.txt
python backend/build_render.py
cd backend
python run_local_server.py
```

`build_render.py` creates the database, imports the data and trains the model. The API then runs at `http://localhost:5000`.

**2. Frontend**, in a second terminal

```bash
cd frontend
npm install
npm run dev
```

**3. Admin login**

Create `backend/.env` with your own admin details, then restart the backend:

```
ADMIN_EMAIL=you@example.com
ADMIN_PASSWORD=at_least_10_characters
AUTH_SECRET=any_long_random_text
```

Every API route needs a login, except the health check, login, registration and the Twilio webhook.

## API keys

To generate and send real messages, add these to `backend/.env`:

```
GEMINI_API_KEYS=your_key
TWILIO_ACCOUNTS=sid:token:sandbox_code
TWILIO_WHATSAPP_NUMBER=whatsapp:+your_sandbox_number
CLOUDINARY_CLOUD_NAME=your_cloud_name
CLOUDINARY_API_KEY=your_key
CLOUDINARY_API_SECRET=your_secret
```

Never commit this file. It is already in `.gitignore`.

## Folders

```
backend/     Flask API, services and model training
frontend/    Vue dashboard
syngenta/    Hackathon data
artifacts/   Design notes
```
