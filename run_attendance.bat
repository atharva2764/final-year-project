@echo off
echo Face Recognition Attendance System - Enhanced Version
echo ===================================================
echo.
echo This version allows you to input names when recording attendance
echo.
echo Starting the system...
echo.

REM Set Python path
set PYTHON_PATH=C:\Users\sakun\AppData\Local\Programs\Python\Python313\python.exe

REM Check if Python exists
if not exist "%PYTHON_PATH%" (
    echo Error: Python not found at %PYTHON_PATH%
    echo Please update the PYTHON_PATH in this batch file
    pause
    exit /b 1
)

REM Check if know_faces folder has photos
if not exist "know_faces\*.jpg" if not exist "know_faces\*.jpeg" if not exist "know_faces\*.png" (
    echo Warning: No photos found in know_faces folder
    echo Please add student photos before running the system
    echo.
    echo Supported formats: .jpg, .jpeg, .png
    echo.
    pause
)

echo Starting enhanced attendance system...
echo Features:
echo - Face recognition with camera
echo - Name input/selection menu
echo - Excel attendance tracking
echo - Duplicate prevention
echo.
echo Press SPACE to capture image, ESC to cancel
echo.
"%PYTHON_PATH%" main.py

echo.
echo System finished. Press any key to exit...
pause >nul 