# 🩺 Online Insurance Claim Prediction
**Muscat-Based Health Care Insurance — Oman**

AI-powered web system that checks insurance eligibility, predicts claim approval probability, and recommends hospitals in Muscat — all in real-time with no data storage.

---

## 🚀 Quick Start

### Option 1: One-click (Windows)
Double-click **`start.bat`** — it auto-creates the virtual environment, installs packages, trains the model, and starts the server.

### Option 2: Manual
```bash
# 1. Create venv and install
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt

# 2. Train the XGBoost model (only once)
python train_model.py

# 3. Start Flask
python app.py
```

Then open **http://localhost:5000** in your browser.

---

## 🖥️ System Overview

```
User → Login (Gmail) → Select Hospital / Enter Card Details
     → AI Prediction (XGBoost) → Approval % + Hospital Recommendation
```

**No database. No data storage. Real-time prediction only.**

---

## 🏥 Hospital & Card Rules

| Card | Hospital | Min. Claim (OMR) |
|------|----------|-----------------|
| A | KIMSHEALTH | > 500 OMR |
| B | Aster Hospitals | > 400 OMR |
| C | Badr Al Samaa | > 100 OMR |

---

## 📁 Project Structure

```
insurance-claim-prediction/
├── app.py              ← Flask backend + rule engine
├── train_model.py      ← Generates synthetic data + trains XGBoost
├── model.pkl           ← Saved ML model (created by train_model.py)
├── requirements.txt
├── start.bat           ← One-click Windows launcher
└── templates/
    ├── login.html      ← Login page (Google OAuth simulation)
    └── dashboard.html  ← Prediction form + result panel
```

---

## 🤖 Machine Learning

- **Algorithm:** XGBoost Classifier
- **Accuracy:** ~88%
- **Features:** Age, Policy Type, Claim Amount, Diagnosis Code, Previous Claims
- **Output:** Claim approval probability (0–100%)

---

## 🔐 Authentication

Google OAuth is simulated (demo mode). Enter your name + Gmail to sign in.  
No passwords or health data are stored anywhere.

---

## 📡 API Endpoint

**POST** `/predict`

```json
{
  "card_type": "B",
  "claim_amount": 650,
  "age": 35,
  "policy_type": "Premium",
  "diagnosis": "cardiac",
  "previous_claims": 2
}
```

**Response:**
```json
{
  "approval_probability": 78.4,
  "result_message": "You can visit Aster Hospitals; your claim will be approved from there.",
  "eligible": true,
  "hospital": { "name": "Aster Hospitals", ... },
  "card_type": "B",
  "claim_amount": 650
}
```

---

## ✅ System Status

- Flask server: `http://127.0.0.1:5000`
- Health check: `http://127.0.0.1:5000/health`

---

*Built for Muscat, Oman. Reference: Dhamani Platform — Real-time Insurance Eligibility concept.*
