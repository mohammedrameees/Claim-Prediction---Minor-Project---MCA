@echo off
title Dhamani Insurance Prediction System

:: Suppress pip version check
set PIP_DISABLE_PIP_VERSION_CHECK=1

:: Step 1: Initialize environment
if not exist venv (
    python -m venv venv >nul 2>&1
)

:: Step 2: Install dependencies
call venv\Scripts\activate.bat
pip install -q --disable-pip-version-check -r requirements.txt >nul 2>&1

:: Step 3: Check model
if not exist model.pkl (
    echo [INFO] Training initial AI model...
    python train_model.py >nul 2>&1
)

:: Step 4: Clear and Start
cls
echo.
echo  =====================================================
echo    Dhamani Health Insurance Prediction Platform
echo    Muscat, Oman  ^|  AI-Powered Claim Eligibility
echo  =====================================================
echo.
echo  Server is running...
echo  Open your browser at:  http://localhost:5000
echo.
echo  Press CTRL+C to stop.
echo.

python app.py
pause
