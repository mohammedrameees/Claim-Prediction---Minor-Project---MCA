"""
app.py  -  Online Insurance Claim Prediction System
Flask backend: prediction endpoint + Google OAuth simulation
Muscat-Based Health Care Insurance, Oman
"""

import os
import json
import pickle
import numpy as np
from flask import (
    Flask, request, jsonify, render_template,
    redirect, url_for, session
)
from authlib.integrations.flask_client import OAuth

# ── App Setup ────────────────────────────────────────────────────────────────
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dhamani-secret-2026")

# ── Google OAuth Setup ───────────────────────────────────────────────────────
oauth = OAuth(app)
google = oauth.register(
    name='google',
    client_id=os.environ.get("GOOGLE_CLIENT_ID", "YOUR_GOOGLE_CLIENT_ID"),
    client_secret=os.environ.get("GOOGLE_CLIENT_SECRET", "YOUR_GOOGLE_CLIENT_SECRET"),
    access_token_url='https://accounts.google.com/o/oauth2/token',
    access_token_params=None,
    authorize_url='https://accounts.google.com/o/oauth2/auth',
    authorize_params=None,
    api_base_url='https://www.googleapis.com/oauth2/v1/',
    userinfo_endpoint='https://openidconnect.googleapis.com/v1/userinfo',
    client_kwargs={'scope': 'openid email profile'},
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration'
)

# ── Load ML Model ────────────────────────────────────────────────────────────
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")
try:
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
    print("[OK] ML model loaded successfully.")
except FileNotFoundError:
    model = None
    print("[WARN] model.pkl not found -- run train_model.py first.")


# ── Hospital Rule Engine ─────────────────────────────────────────────────────
HOSPITALS = {
    "A": {
        "name": "Kims Health Hospital",
        "threshold": 500,
        "color": "#6C63FF",
        "icon": "🏥",
    },
    "B": {
        "name": "Aster Hospital",
        "threshold": 300,
        "color": "#00C896",
        "icon": "🏥",
    },
    "C": {
        "name": "Badr Al Samaa Hospital",
        "threshold": 100,
        "color": "#FF6B6B",
        "icon": "🏥",
    },
}

DIAGNOSIS_MAP = {
    "diabetes": 1, "hypertension": 2, "cardiac": 3,
    "orthopedic": 4, "respiratory": 5, "gastrointestinal": 6,
    "neurological": 7, "oncology": 8, "renal": 9, "general": 10,
    "internal medicine": 11, "gynecology": 12,
}

POLICY_MAP = {"Basic": 0, "Standard": 1, "Premium": 2}


def get_hospital_recommendation(card_type: str, amount: float) -> dict | None:
    card = card_type.upper()
    if card in HOSPITALS:
        h = HOSPITALS[card]
        if amount > h["threshold"]:
            return h
    return None


def run_prediction(age, policy_type_str, claim_amount, diagnosis_str, previous_claims, resident_id, policy_num, card_type):
    """Run XGBoost multi-class prediction; returns (prob, hospital_code)."""
    if model is None:
        # Fallback
        return 75.0, 0 # Default to 75% and Hospital A

    diag_code = DIAGNOSIS_MAP.get(diagnosis_str.lower(), 10)
    policy_enc = POLICY_MAP.get(policy_type_str, 0)
    card_enc = {"A": 0, "B": 1, "C": 2}.get(card_type, 0)

    # Features: age, policy_type, claim_amount, diagnosis_code, previous_claims, resident_id, policy_num, card_category
    features = np.array([[age, policy_enc, claim_amount, diag_code, previous_claims, resident_id, policy_num, card_enc]])
    
    probs = model.predict_proba(features)[0]
    best_class = int(np.argmax(probs))
    confidence = float(probs[best_class]) * 100
    
    return round(confidence, 2), best_class


# ── Routes ───────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Login / landing page."""
    return render_template("login.html")


@app.route("/mock-login", methods=["POST"])
def mock_login():
    """Simulate Google OAuth sign-in (demo mode)."""
    name  = request.form.get("name", "Patient")
    email = request.form.get("email", "patient@gmail.com")
    session["user"] = {"name": name, "email": email}
    return redirect(url_for("dashboard"))


@app.route("/login")
def login():
    """Redirect to Google's OAuth2 login page or mock fallback."""
    if os.environ.get("GOOGLE_CLIENT_ID") == "YOUR_GOOGLE_CLIENT_ID" or not os.environ.get("GOOGLE_CLIENT_ID"):
        # Use our beautiful mock page to fix the 'invalid_client' error for demo
        return render_template("mock_google.html")
    
    redirect_uri = url_for('auth', _external=True)
    return google.authorize_redirect(redirect_uri)


@app.route("/auth")
def auth():
    """Handle OAuth2 callback."""
    if os.environ.get("GOOGLE_CLIENT_ID") == "YOUR_GOOGLE_CLIENT_ID" or not os.environ.get("GOOGLE_CLIENT_ID"):
        # Simulated success for demo
        session["user"] = {"name": "Ahmed Al Rashidi", "email": "ahmed.rashidi@gmail.com"}
        return redirect(url_for("dashboard"))
    
    token = google.authorize_access_token()
    user = google.get('userinfo').json()
    session["user"] = {"name": user["name"], "email": user["email"]}
    return redirect(url_for("dashboard"))


@app.route("/dashboard")
def dashboard():
    user = session.get("user")
    if not user:
        return redirect(url_for("index"))
    return render_template("dashboard.html", user=user)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


# ── Prediction API ───────────────────────────────────────────────────────────

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json(force=True)

        card_type       = str(data.get("card_type", "")).strip().upper()
        claim_amount    = float(data.get("claim_amount", 600)) # Default since user doesn't enter it
        age             = int(data.get("age", 30))
        policy_type     = str(data.get("policy_type", "Basic"))
        diagnosis       = str(data.get("diagnosis", "general"))
        previous_claims = int(data.get("previous_claims", 0))
        resident_id_str = str(data.get("resident_id", "0000000"))
        policy_num_str  = str(data.get("policy_num", "0000000"))

        # Extract numeric parts for the model
        resident_id = int(''.join(filter(str.isdigit, resident_id_str)) or 0)
        policy_num  = int(''.join(filter(str.isdigit, policy_num_str)) or 0)

        # ML prediction
        conf, hosp_idx = run_prediction(age, policy_type, claim_amount, diagnosis, previous_claims, resident_id, policy_num, card_type)

        # Map index to hospital
        h_code = ["A", "B", "C"][hosp_idx]
        h_type = ["Premium", "Standard", "Basic"][hosp_idx]
        hospital = HOSPITALS.get(h_code)

        if hospital:
            h_name = hospital['name']
            result_message = f"Your claim will be eligible in {h_name}. You can visit {h_name} for further treatment as requested."
            eligible = True
        else:
            result_message = "❌ Model could not determine a suitable hospital based on these IDs."
            eligible = False

        return jsonify({
            "approval_probability": conf,
            "result_message":       result_message,
            "eligible":             eligible,
            "hospital":             hospital,
            "card_type":            card_type,
            "claim_amount":         claim_amount,
        })

    except (ValueError, TypeError) as e:
        return jsonify({"error": f"Invalid input: {str(e)}"}), 400


# ── Health Check ─────────────────────────────────────────────────────────────

@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "model_loaded": model is not None,
        "platform": "Online Insurance Claim Prediction System",
    })


if __name__ == "__main__":
    app.run(debug=False, port=5000)
