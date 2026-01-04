@echo off
TITLE Mindwell Backend Server
COLOR 0A

cd /d "%~dp0"

ECHO Starting Mindwell Backend...
ECHO --------------------------------
ECHO Opening Browser...

:: This command opens the default browser to your local website
start "" "http://127.0.0.1:5000"

:: Now start the Python Server
IF EXIST "app.py" (
    python app.py
) ELSE (
    COLOR 0C
    ECHO ERROR: app.py not found!
)

pause