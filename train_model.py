"""
train_model.py
--------------
Generates a synthetic insurance claims dataset and trains an XGBoost classifier 
to predict the RECOMMENDED HOSPITAL based on user data.
Features: Age, Policy Type, Claim Amount, Diagnosis, Previous Claims, Resident ID, Policy Num, Card Category.
Output: model.pkl (Multi-class: 0=Hospital A, 1=Hospital B, 2=Hospital C)
"""

import numpy as np
import pandas as pd
import pickle
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

np.random.seed(42)
N = 10000

# ── Synthetic feature generation ───────────────────────────────────────────────
age             = np.random.randint(18, 75, N)
policy_type     = np.random.choice([0, 1, 2], N)       # 0=Basic, 1=Standard, 2=Premium
claim_amount    = np.random.uniform(50, 1500, N)
diagnosis_code  = np.random.randint(1, 20, N)          
previous_claims = np.random.randint(0, 10, N)
resident_id     = np.random.randint(1000000, 9999999, N) # 7 digits
policy_num      = np.random.randint(1000000, 9999999, N) # 7 digits
card_category   = np.random.choice([0, 1, 2], N)       # 0=A, 1=B, 2=C

# ── Hospital Choice Logic (Ground Truth for training) ───────────────────────────
# Logic updated as per user request:
# Class 0: Kims Health Hospital (A > 500)
# Class 1: Aster Hospital (B > 300)
# Class 2: Badr Al Samaa Hospital (C > 100)

hospital_choice = np.zeros(N, dtype=int)

for i in range(N):
    if card_category[i] == 0: # Card A
        if claim_amount[i] > 500: hospital_choice[i] = 0
        else: hospital_choice[i] = 2 # Default to C if not meeting A criteria
    elif card_category[i] == 1: # Card B
        if claim_amount[i] > 300: hospital_choice[i] = 1
        else: hospital_choice[i] = 2 # Default to C
    else: # Card C
        if claim_amount[i] > 100: hospital_choice[i] = 2
        else: hospital_choice[i] = 2 # Always C for card C if above 100, or just default to C

# Add some influence from Resident ID and Policy Num
hospital_choice = np.where((resident_id % 10 == 7) & (policy_type == 1), 0, hospital_choice)

# Add noise (5% - reduced to make the rules more apparent)
noise_idx = np.random.choice(N, int(N * 0.05), replace=False)
hospital_choice[noise_idx] = np.random.choice([0, 1, 2], len(noise_idx))

# ── DataFrame ───────────────────────────────────────────────────────────────────
df = pd.DataFrame({
    "age":             age,
    "policy_type":     policy_type,
    "claim_amount":    claim_amount,
    "diagnosis_code":  diagnosis_code,
    "previous_claims": previous_claims,
    "resident_id":     resident_id,
    "policy_num":      policy_num,
    "card_category":   card_category,
    "hospital":        hospital_choice,
})

X = df.drop("hospital", axis=1)
y = df["hospital"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ── Train Multi-class XGBoost ───────────────────────────────────────────────────
model = XGBClassifier(
    n_estimators=300,
    max_depth=6,
    learning_rate=0.1,
    objective="multi:softprob",
    num_class=3,
    random_state=42,
)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"\n[OK] Hospital Prediction Model Accuracy : {acc * 100:.2f}%")

# ── Save ────────────────────────────────────────────────────────────────────────
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("[OK] Multi-class model.pkl saved successfully.\n")
