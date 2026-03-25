@echo off
REM FiiLTHY - Quick Start Script (Windows)
REM AI Business Platform - One-Click Product Generator

echo.
echo ==================================================
echo   FiiLTHY - AI Business Platform v2.0
echo ==================================================
echo.

REM Check Docker
echo [1/5] Checking Docker installation...
docker --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Docker is not installed
    echo Download from: https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)
echo OK - Docker found

REM Check Docker Compose
echo [2/5] Checking Docker Compose installation...
docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Docker Compose is not installed
    pause
    exit /b 1
)
echo OK - Docker Compose found
echo.

REM Build
echo [3/5] Building containers...
echo This may take 3-5 minutes on first run...
docker-compose build
if errorlevel 1 (
    echo ERROR: Build failed
    pause
    exit /b 1
)
echo OK - Build complete
echo.

REM Start
echo [4/5] Starting services...
docker-compose up -d
if errorlevel 1 (
    echo ERROR: Failed to start services
    pause
    exit /b 1
)
echo OK - Services starting
echo.

REM Health Check
echo [5/5] Waiting for services to start...
echo This may take 10-15 seconds...
timeout /t 10 /nobreak

REM Test health
echo.
echo Checking backend health...
:health_check
curl -s http://localhost:8000/health >nul 2>&1
if errorlevel 1 (
    echo Waiting...
    timeout /t 2 /nobreak
    goto health_check
)

echo.
echo ==================================================
echo   SUCCESS! FiiLTHY is running!
echo ==================================================
echo.
echo NEXT STEPS:
echo.
echo 1. Open your browser:
echo    http://localhost:3000
echo.
echo 2. Enter a business idea (e.g., "AI tools for small business")
echo.
echo 3. Click "Execute Idea"
echo.
echo 4. View your complete business package!
echo.
echo SUPPORT:
echo   Frontend:      http://localhost:3000
echo   Backend API:   http://localhost:8000
echo   API Docs:      http://localhost:8000/docs
echo.
echo COMMANDS:
echo   View logs:     docker-compose logs -f
echo   Stop:          docker-compose down
echo   Restart:       docker-compose restart
echo.
echo ==================================================
echo.
pause
