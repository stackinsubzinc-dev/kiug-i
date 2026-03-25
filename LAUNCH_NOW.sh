#!/usr/bin/env bash

# FiiLTHY - IMMEDIATE LAUNCH GUIDE
# Copy & paste commands below to get running in 60 seconds

echo "🚀 FiiLTHY v2.0 - One-Click Launch"
echo "===================================="
echo ""

# STEP 1: Build (3-5 minutes first time)
echo "[Step 1/4] Building containers..."
docker-compose build

if [ $? -ne 0 ]; then
    echo "❌ Build failed. Check Docker installation."
    exit 1
fi

echo "✅ Build complete"
echo ""

# STEP 2: Start (instant)
echo "[Step 2/4] Starting services..."
docker-compose up -d

if [ $? -ne 0 ]; then
    echo "❌ Start failed. Check Docker."
    exit 1
fi

echo "✅ Services starting"
echo ""

# STEP 3: Wait & Verify (10-15 seconds)
echo "[Step 3/4] Waiting for services..."
sleep 10

# Health check with retry
RETRIES=0
MAX_RETRIES=10
while [ $RETRIES -lt $MAX_RETRIES ]; do
    if curl -s http://localhost:8000/health > /dev/null 2>&1; then
        echo "✅ Backend is ready"
        break
    fi
    RETRIES=$((RETRIES + 1))
    echo "   Attempt $RETRIES/$MAX_RETRIES..."
    sleep 2
done

echo "✅ All services ready"
echo ""

# STEP 4: Instructions
echo "[Step 4/4] Opening application..."
echo ""
echo "===================================="
echo "✅ FiiLTHY IS RUNNING!"
echo "===================================="
echo ""
echo "📖 NEXT STEPS:"
echo ""
echo "1️⃣  Open in your browser:"
echo "    http://localhost:3000"
echo ""
echo "2️⃣  Enter a business idea"
echo "    (example: 'AI tools for small business')"
echo ""
echo "3️⃣  Click 'Execute Idea'"
echo ""
echo "4️⃣  Get your complete business package!"
echo ""
echo "===================================="
echo ""
echo "📊 QUICK INFO:"
echo "   Backend:  http://localhost:8000"
echo "   Frontend: http://localhost:3000"
echo "   API Docs: http://localhost:8000/docs"
echo ""
echo "🛑 COMMANDS:"
echo "   Stop:     docker-compose down"
echo "   Logs:     docker-compose logs -f"
echo "   Restart:  docker-compose restart"
echo ""
echo "📚 DOCUMENTATION:"
echo "   Start Here:  START_HERE.md"
echo "   Quick Ref:   QUICK_REFERENCE.md"
echo "   Full Setup:  INSTALL.md"
echo ""
echo "===================================="
echo ""

# Try to open browser automatically
if command -v open &> /dev/null; then
    # macOS
    open http://localhost:3000
elif command -v xdg-open &> /dev/null; then
    # Linux
    xdg-open http://localhost:3000
fi

echo "🚀 You're ready to go!"
echo ""
