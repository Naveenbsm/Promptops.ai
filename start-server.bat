@echo off
REM Simple batch file to start the local server for PromptOps AI

echo Starting PromptOps AI local server...
echo.

python serve.py

if %ERRORLEVEL% neq 0 (
    echo.
    echo ✗ Error: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
)
