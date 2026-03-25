#!/bin/bash

# FiiLTHY - Quick Start Script

echo "🚀 FiiLTHY - AI Business Platform"
echo "=================================="
echo ""

# Check Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed"
    exit 1
fi

echo "✅ Docker found"

# Check Docker Compose
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed"
    exit 1
fi

echo "✅ Docker Compose found"
echo ""

# Build
echo "📦 Building containers..."
docker-compose build

# Start
echo ""
echo "🏃 Starting services..."
docker-compose up -d

# Wait for services
echo ""
echo "⏳ Waiting for services to start..."
sleep 10

# Health check
echo ""
echo "🏥 Checking backend health..."
if curl -s http://localhost:8000/health > /dev/null; then
    echo "✅ Backend is running"
else
    echo "⚠️  Backend may still be starting"
fi

# Summary
echo ""
echo "=================================="
echo "✅ FiiLTHY is ready!"
echo "=================================="
echo ""
echo "📖 Access Points:"
echo "  • Frontend:     http://localhost:3000"
echo "  • Backend API:  http://localhost:8000"
echo "  • API Docs:     http://localhost:8000/docs"
echo ""
echo "🎯 Next Steps:"
echo "  1. Open http://localhost:3000 in your browser"
echo "  2. Enter a business idea"
echo "  3. Click 'Execute Idea'"
echo "  4. Review generated business package"
echo ""
echo "📋 Commands:"
echo "  • View logs:    docker-compose logs -f"
echo "  • Stop:         docker-compose down"
echo "  • Restart:      docker-compose restart"
echo ""
