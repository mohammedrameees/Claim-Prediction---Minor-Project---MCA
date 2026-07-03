/**
 * login.js - Simulation for Google Login and Email Login
 */

window.simulateGoogle = function() {
    const names = [
        "Ahmed Al Rashidi", 
        "Fatima Al Balushi", 
        "Mohammed Al Habsi", 
        "Sara Al Hinai",
        "Zaid Al Maamari",
        "Laila Al Zadjali"
    ];
    const random = names[Math.floor(Math.random() * names.length)];
    const email = random.toLowerCase().replace(/ /g, ".") + "@gmail.com";
    
    // UI Feedback
    const btn = document.getElementById("btnGoogleLogin");
    btn.innerHTML = '<span class="spinner-sm"></span> Signing in...';
    btn.disabled = true;

    setTimeout(() => {
        document.getElementById("gName").value = random;
        document.getElementById("gEmail").value = email;
        document.getElementById("googleLoginForm").submit();
    }, 800);
};

window.emailLogin = function(e) {
    e.preventDefault();
    const nameInput = document.getElementById("loginName");
    const emailInput = document.getElementById("loginEmail");
    const name = nameInput.value.trim();
    const email = emailInput.value.trim();

    if (!name || !email) {
        alert("Please enter both your name and email to proceed.");
        return;
    }

    if (!email.includes("@")) {
        alert("Please enter a valid email address.");
        return;
    }

    // UI Feedback
    const btn = document.getElementById("btnEmailLogin");
    btn.innerHTML = 'Verifying Identity...';
    btn.disabled = true;

    setTimeout(() => {
        document.getElementById("gName").value = name;
        document.getElementById("gEmail").value = email;
        document.getElementById("googleLoginForm").submit();
    }, 600);
};
