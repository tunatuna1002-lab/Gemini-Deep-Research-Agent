@echo off
echo [1/2] Installing dependencies...
pip install -r requirements.txt
echo.
echo [2/2] Running Deep Research Agent...
echo Make sure GEMINI_API_KEY is set in your environment!
python research.py
pause
