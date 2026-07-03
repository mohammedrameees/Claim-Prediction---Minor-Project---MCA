/**
 * dashboard.js - Insurance Claim Prediction Dashboard Logic
 */

// Hospitals catalog (mirrors backend)
const HOSPITALS = {
    A: { name: "KIMSHEALTH", threshold: 500, specialty: "", location: "", rating: 0, color: "#6366f1", icon: "" },
    B: { name: "Aster Hospitals", threshold: 400, specialty: "", location: "", rating: 0, color: "#10b981", icon: "" },
    C: { name: "Badr Al Samaa", threshold: 100, specialty: "", location: "", rating: 0, color: "#f43f5e", icon: "" },
};

const ALL_HOSP_ORDER = ["A", "B", "C"];
let selectedCard = "";

document.addEventListener('DOMContentLoaded', () => {
    // Set user initials in navbar
    const navName = document.getElementById("navName");
    if (navName) {
        const name = navName.textContent;
        const initials = name.split(" ").map(w => w[0]).join("").substring(0, 2).toUpperCase();
        const navAvatar = document.getElementById("navAvatar");
        if (navAvatar) navAvatar.textContent = initials || "P";
    }

    // Initialize with first card if not set
    selectCard('A');
});

/**
 * Category tab + Hospital panel selection
 */
window.selectCard = function(type) {
    selectedCard = type;
    ALL_HOSP_ORDER.forEach(t => {
        const tab = document.getElementById("pill-" + t);
        const panel = document.getElementById("panel-" + t);
        if (tab) tab.classList.remove("tab-active-A", "tab-active-B", "tab-active-C", "active");
        if (panel) panel.classList.remove("show");
    });

    const activeTab = document.getElementById("pill-" + type);
    const activePanel = document.getElementById("panel-" + type);

    if (activeTab) activeTab.classList.add("active");
    if (activePanel) {
        activePanel.classList.add("show");
        activePanel.style.animation = "none";
        activePanel.getBoundingClientRect(); // trigger reflow
        activePanel.style.animation = "";
    }

    const cardTypeInput = document.getElementById("cardType");
    if (cardTypeInput) cardTypeInput.value = type;
};

/**
 * Prediction Logic
 */
window.runPrediction = async function() {
    const btn = document.getElementById("btnPredict");
    const spinner = document.getElementById("spinner");
    const btnText = document.getElementById("btnText");

    // Form inputs
    const age = document.getElementById("patientAge").value;
    const amount = 550; // default for simulation or link to hidden/actual field if added
    const policy = document.getElementById("policyType").value;
    const diagnosis = document.getElementById("diagnosis").value;
    const residentId = document.getElementById("residentId").value;
    const policyNum = document.getElementById("cardNumber").value;

    if (!selectedCard) {
        alert("Please select an insurance card category (A, B, or C).");
        return;
    }

    // UI Feedback
    btn.disabled = true;
    spinner.style.display = "inline-block";
    btnText.textContent = "Processing AI Analysis...";

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                card_type: selectedCard,
                claim_amount: amount,
                age: age || 30,
                policy_type: policy,
                diagnosis: diagnosis,
                resident_id: residentId,
                policy_num: policyNum
            })
        });

        const data = await response.json();

        if (data.error) {
            alert("Error: " + data.error);
            return;
        }

        showResult(data);
    } catch (err) {
        console.error("Prediction failed:", err);
        alert("Connection error. Is the Flask server running?");
    } finally {
        btn.disabled = false;
        spinner.style.display = "none";
        btnText.textContent = "🔍 Predict Claim Eligibility";
    }
};

function showResult(data) {
    const placeholder = document.getElementById("resultPlaceholder");
    const resultCard = document.getElementById("resultCard");

    placeholder.style.display = "none";
    resultCard.style.display = "block";

    // Update Probability Ring
    animateRing(data.approval_probability);

    // Update Status
    const statusBar = document.getElementById("statusBar");
    const statusIcon = document.getElementById("statusIcon");
    const statusMsg = document.getElementById("statusMsg");

    if (data.eligible) {
        statusBar.className = "status-bar eligible";
        statusIcon.textContent = "✅";
        resultCard.querySelector("#resultIcon").textContent = "✅";
    } else {
        statusBar.className = "status-bar ineligible";
        statusIcon.textContent = "⚠️";
        resultCard.querySelector("#resultIcon").textContent = "❌";
    }
    statusMsg.textContent = data.result_message;

    // Update Hospital List
    const hospList = document.getElementById("hospList");
    hospList.innerHTML = buildHospList(data.hospital ? data.card_type : null);

    // Scroll to results
    resultCard.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

function animateRing(pct) {
    const CIRC = 2 * Math.PI * 70;
    const offset = CIRC - (pct / 100) * CIRC;
    const ring = document.getElementById("ringProgress");
    
    ring.style.strokeDasharray = CIRC;
    ring.style.strokeDashoffset = CIRC;
    ring.getBoundingClientRect(); // force reflow
    ring.style.strokeDashoffset = offset;

    let current = 0;
    const step = pct / 60;
    const counter = setInterval(() => {
        current = Math.min(current + step, pct);
        document.getElementById("ringPct").textContent = Math.round(current) + "%";
        if (current >= pct) clearInterval(counter);
    }, 16);
}

function buildHospList(recommendedCard) {
    const orderedCards = [
        recommendedCard,
        ...ALL_HOSP_ORDER.filter(c => c !== recommendedCard)
    ].filter(Boolean);

    return orderedCards.map(c => {
        const h = HOSPITALS[c];
        const isRec = c === recommendedCard;
        return `
        <div class="hosp-card ${isRec ? "recommended" : ""}">
          <div class="hosp-icon" style="background:${h.color}22;color:${h.color}">${h.icon}</div>
          <div class="hosp-info">
            <div class="hosp-name">${h.name} ${isRec ? '<span class="hosp-badge badge-rec">AI Recommended</span>' : ''}</div>
          </div>
        </div>
      `;
    }).join("");
}

window.resetForm = function() {
    document.getElementById("resultCard").style.display = "none";
    document.getElementById("resultPlaceholder").style.display = "block";
    document.getElementById("predictionForm").reset();
    selectCard('A');
    window.scrollTo({ top: 0, behavior: 'smooth' });
};
