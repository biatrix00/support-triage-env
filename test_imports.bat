@echo off
echo Testing client import...
python test_client_import.py
if %ERRORLEVEL% NEQ 0 (
    echo Failed!
    exit /b 1
)
echo.
echo Success! Client imports are working.
