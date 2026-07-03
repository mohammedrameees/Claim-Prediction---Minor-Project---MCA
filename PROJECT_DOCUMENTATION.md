# Project Documentation: AI-Powered Insurance Claim Prediction System

## 1. Executive Proposal
### Overview
The **Dhamani-Inspired Insurance Claim Prediction Platform** is a state-of-the-art web application designed for the healthcare landscape in Muscat, Oman. It leverages Artificial Intelligence (XGBoost) to provide real-time claim eligibility insights and personalized hospital recommendations.

### Problem Statement
Traditional insurance claim processes are often opaque, leaving patients uncertain about which hospitals will approve their claims based on their specific policy and resident data.

### Solution
This platform automates the decision-making process. By analyzing features such as Resident ID, Policy Number, Age, and Speciality, the system's AI model predicts the most suitable hospital (KIMSHEALTH, Aster, or Badr Al Samaa) where the user’s claim is most likely to be approved.

---

## 2. System Workflow
The following diagram illustrates the digital journey from user input to AI-driven recommendation:

```mermaid
graph TD
    A[User Login via Google OAuth] --> B[Dashboard Interface]
    B --> C{User Inputs Details}
    C --> C1[First/Last Name]
    C --> C2[Resident ID - 7 Digits]
    C --> C3[Policy Number]
    C --> C4[Selected Speciality]
    
    C1 & C2 & C3 & C4 --> D[Frontend JavaScript Validation]
    D --> E[AJAX POST Request to /predict]
    
    E --> F[Flask Backend Process]
    F --> G[Extract Numeric Features]
    G --> H[XGBoost Multi-class Model]
    
    H --> I{AI Prediction}
    I -->|Class 0| J[KIMSHEALTH Recommendation]
    I -->|Class 1| K[Aster Hospital Recommendation]
    I -->|Class 2| L[Badr Al Samaa Recommendation]
    
    J & K & L --> M[JSON Response to UI]
    M --> N[Display Probability Ring & Hospital Card]
```

---

## 3. Technical Architecture

### Core Technologies
*   **Backend**: Python 3.x with **Flask** web framework.
*   **AI/ML Engine**: **XGBoost** (Extreme Gradient Boosting) for multi-class classification.
*   **Frontend**: HTML5, Vanilla CSS3 (Modern Glassmorphism Design), and Asynchronous JavaScript.
*   **Data Processing**: NumPy and Pandas for feature engineering and extraction.

### Feature Engineering
The model is trained on a synthetic dataset of 10,000 records, focusing on:
1.  **Resident ID Number**: Validated as a 7-digit identifier.
2.  **Policy Number**: Alphanumeric policy tracking.
3.  **Speciality**: Targeted medical fields (Internal Medicine, Orthopedic, Gynecology, etc.).
4.  **Age & Policy Type**: Demographic and coverage tier (Basic vs. Premium).

---

## 4. Implementation Details

### Model Training (`train_model.py`)
The model is a multi-class classifier trained to categorize inputs into one of the three partner hospitals. It uses `multi:softprob` to provide a confidence level for each recommendation.

### Flask API (`app.py`)
*   **`/predict`**: Receives user data, cleans the Resident ID and Policy numbers into numeric formats, and queries the XGBoost model.
*   **Rule Engine**: Although the AI drives the choice, the backend ensures the recommendation maps to the correct hospital metadata (Location, Rating, etc.).

---

## 5. How to Run the Project

### Prerequisites
*   Python 3.10+
*   Virtual Environment (venv)

### Installation & Execution
1.  **Clone/Copy the Project Directory**.
2.  **Run the Automator**:
    Double-click `start.bat`. This script will:
    *   Create a virtual environment.
    *   Install all requirements (`flask`, `xgboost`, `scikit-learn`).
    *   **Train the AI Model** (generates `model.pkl`).
    *   Start the Flask development server on `http://localhost:5000`.

---

## 6. Conclusion
This system represents a major step toward digitized, AI-integrated healthcare in Oman. By removing the guesswork from insurance claims, it enhances the patient experience and streamlines hospital operations.
