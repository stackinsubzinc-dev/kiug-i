# 🚀 FiiLTHY Deployment & Installation Guide

**FiiLTHY v2.0** - AI Business Platform  
Generate complete, sellable business packages in one click.

---

## 📋 System Requirements

| Requirement | Specification |
|-------------|---------------|
| OS | Windows, macOS, or Linux |
| Docker | 20.10+ |
| Docker Compose | 1.29+ |
| RAM | 2GB minimum, 4GB recommended |
| Disk Space | 3GB free |
| Ports | 8000 (backend), 3000 (frontend) |

---

## ✅ Pre-Installation Checklist

```bash
# 1. Verify Docker installation
docker --version
# Output: Docker version 20.10+

# 2. Verify Docker Compose
docker-compose --version
# Output: Docker Compose version 1.29+

# 3. Check available ports
# Windows (PowerShell):
netstat -ano | findstr :8000
netstat -ano | findstr :3000

# macOS/Linux:
lsof -i :8000
lsof -i :3000
```

If ports are in use, see **Troubleshooting** section.

---

## 🚀 Installation Steps

### Step 1: Prepare Project Directory

**Windows (PowerShell):**
```powershell
# Create project directory
mkdir FiiLTHY
cd FiiLTHY

# Initialize git (optional)
git init
```

**macOS/Linux:**
```bash
mkdir FiiLTHY
cd FiiLTHY
git init
```

### Step 2: Copy Project Files

Ensure you have the following structure:
```
FiiLTHY/
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .dockerignore
├── frontend/
│   ├── package.json
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── public/
│   │   └── index.html
│   └── src/
│       ├── App.js
│       ├── App.css
│       ├── index.js
│       ├── index.css
│       └── components/
│           ├── ExecuteButton.js
│           └── ResultsDisplay.js
├── docker-compose.yml
└── .env.example
```

### Step 3: Configure Environment

**Windows (PowerShell):**
```powershell
# Copy environment template
Copy-Item .env.example .env

# Edit .env (optional - defaults work fine)
notepad .env
```

**macOS/Linux:**
```bash
cp .env.example .env

# Edit .env (optional)
nano .env
```

### Step 4: Build Containers

**All Platforms:**
```bash
# Navigate to project root
cd FiiLTHY

# Build images
docker-compose build

# Expected output:
# Building backend... [✓]
# Building frontend... [✓]
```

⏱️ **Build Time**: 3-5 minutes (first time)

### Step 5: Start Services

```bash
# Start all services in background
docker-compose up -d

# Expected output:
# Creating filthy-backend...  [✓]
# Creating filthy-frontend... [✓]
```

### Step 6: Verify Services

```bash
# Check container status
docker-compose ps

# Expected output:
# NAME                  STATUS
# filthy-backend        Up X seconds
# filthy-frontend       Up X seconds

# Test backend health
curl http://localhost:8000/health

# Expected output:
# {"status":"ok","service":"FiiLTHY Platform"}
```

Wait 10-15 seconds if frontend shows "starting".

---

## 🌐 Access Application

Once running, access FiiLTHY at:

| Component | URL | Purpose |
|-----------|-----|---------|
| Frontend | http://localhost:3000 | Web interface |
| Backend API | http://localhost:8000 | API endpoints |
| API Documentation | http://localhost:8000/docs | Swagger UI |
| API ReDoc | http://localhost:8000/redoc | Alternative docs |

---

## 🎯 First Test Run

### Web Interface (Recommended)

1. **Open Browser**
   - Go to http://localhost:3000
   - You should see the FiiLTHY landing page

2. **Enter Business Idea**
   - Example: "AI tools for small business owners"
   - Click field, type idea
   
3. **Execute**
   - Click "🚀 Execute Idea" button
   - Wait 1-2 seconds for generation
   
4. **Review Results**
   - Product info
   - Stripe payment link
   - Social media content (3 posts)
   - Landing page preview
   - Full JSON export

### API Test (Alternative)

```bash
# Execute via API
curl -X POST http://localhost:8000/api/agents/execute \
  -H "Content-Type: application/json" \
  -d '{"idea": "blockchain for logistics"}'
```

Expected response: See `EXAMPLE_RESPONSE.json`

---

## 📊 Expected Output Structure

```json
{
  "idea": "Your business idea",
  "product": {
    "name": "ProductName Pro",
    "description": "Full description...",
    "price": "$29/month",
    "features": [
      "Feature 1",
      "Feature 2",
      ...
    ]
  },
  "payment": {
    "link": "https://buy.stripe.com/test_...",
    "status": "ready_for_approval"
  },
  "content": [
    "Social post 1",
    "Social post 2",
    "Social post 3"
  ],
  "landing_page": {
    "headline": "...",
    "subheadline": "...",
    "body": "...",
    "cta": "..."
  },
  "generated_at": "2024-01-15T10:30:45.123456"
}
```

---

## 🔧 Daily Operations

### View Logs

```bash
# Backend logs
docker-compose logs backend

# Frontend logs
docker-compose logs frontend

# All logs (real-time)
docker-compose logs -f

# Last 50 lines
docker-compose logs --tail 50
```

### Restart Services

```bash
# Restart single service
docker-compose restart backend
docker-compose restart frontend

# Restart all services
docker-compose restart

# Full stop/start
docker-compose down
docker-compose up -d
```

### Access Container Shell

```bash
# Backend Python shell
docker-compose exec backend bash

# Frontend Node shell
docker-compose exec frontend sh
```

### Monitor Resources

```bash
# Real-time container stats
docker stats

# Container inspection
docker inspect filthy-backend
docker inspect filthy-frontend

# Resource usage
docker-compose ps
docker system df
```

---

## 🧹 Cleanup & Reset

### Stop Services

```bash
# Stop (containers persist)
docker-compose stop

# Stop and remove containers
docker-compose down

# Full reset (removes volumes)
docker-compose down -v
```

### Clean Images & Dangling Resources

```bash
# Remove dangling images
docker image prune -f

# Remove dangling volumes
docker volume prune -f

# Full system cleanup
docker system prune -a -f --volumes
```

### Rebuild from Scratch

```bash
docker-compose down -v
docker-compose build --no-cache
docker-compose up -d
```

---

## 🐛 Troubleshooting Guide

### Issue: Port 8000 or 3000 Already in Use

**Error Message:**
```
ERROR: for filthy-backend  Cannot start service backend: 
Ports are not available: exposing port TCP 0.0.0.0:8000 -> 0.0.0.0:0: 
error listen tcp 0.0.0.0:8000: bind: address already in use
```

**Solution:**

**Windows (PowerShell):**
```powershell
# Find process using port 8000
netstat -ano | findstr :8000
# Output: TCP 0.0.0.0:8000 LISTENING 12345

# Kill process (replace 12345 with your PID)
taskkill /PID 12345 /F

# Or use alternate port - modify docker-compose.yml:
# ports:
#   - "8001:8000"  <- Change to 8001
```

**macOS/Linux:**
```bash
# Find process using port 8000
lsof -i :8000
# Output: COMMAND   PID   USER   FD   TYPE DEVICE SIZE/OFF NODE NAME
#         python    123   user    4u   TCP  *:8000 ...

# Kill process
kill -9 123

# Or use alternate port
```

### Issue: Backend Container Won't Start

**Error Message:**
```
filthy-backend exited with code 1
```

**Solution:**
```bash
# Check detailed logs
docker-compose logs backend

# If dependency issue:
docker-compose build --no-cache backend

# Restart
docker-compose up -d

# Verify health
curl http://localhost:8000/health
```

### Issue: Frontend Blank or Not Loading

**Solution:**
```bash
# Hard refresh browser
Ctrl+Shift+R (Windows/Linux)
Cmd+Shift+R (macOS)

# Check frontend logs
docker-compose logs frontend

# Verify backend connectivity
curl http://localhost:8000/health

# If still issues, restart frontend
docker-compose restart frontend
```

### Issue: API Connection Failed

**Solution:**
```bash
# Verify both services running
docker-compose ps

# Test backend directly
curl http://localhost:8000/health

# Check frontend environment
docker-compose exec frontend env | grep REACT_APP_API_URL

# Verify CORS (should see access-control headers)
curl -i http://localhost:8000/health
```

### Issue: Build Fails Due to Dependency

**Solution:**
```bash
# Clean build
docker-compose build --no-cache

# If npm fails on frontend:
rm -rf frontend/node_modules
docker-compose build --no-cache frontend

# If pip fails on backend:
rm -rf backend/__pycache__
docker-compose build --no-cache backend
```

---

## 🔐 Security Checklist

- [ ] Remove test Stripe keys before production
- [ ] Change default passwords if added later
- [ ] Use HTTPS in production
- [ ] Enable authentication layer
- [ ] Validate all inputs
- [ ] Enable request rate limiting
- [ ] Set up logging/monitoring
- [ ] Regular security updates

---

## 📈 Performance Optimization

### Frontend
- Assets cached in browser
- CSS minified and bundled
- React optimized in production build

### Backend
- FastAPI async operations
- Lightweight response payloads
- Connection pooling ready

### Container
- Multi-stage builds
- Minimal base images (Python 3.11-slim, Node alpine)
- Proper layer caching

---

## 🌍 Production Deployment

### Modifications for Production:

1. **Environment Variables**
   ```bash
   # Set real Stripe API key
   STRIPE_API_KEY=sk_live_your_real_key
   
   # Set real OpenAI key
   OPENAI_API_KEY=sk-your-real-key
   
   # Update frontend URL
   REACT_APP_API_URL=https://api.yourdomian.com
   ```

2. **Docker Compose Override**
   ```yaml
   # docker-compose.prod.yml
   services:
     backend:
       environment:
         - STRIPE_API_KEY=${STRIPE_API_KEY}
   ```

3. **Launch Production**
   ```bash
   docker-compose -f docker-compose.yml \
     -f docker-compose.prod.yml up -d
   ```

### Deploy with Docker Swarm:

```bash
# Initialize swarm
docker swarm init

# Deploy stack
docker stack deploy -c docker-compose.yml filthy

# Check status
docker stack services filthy
```

### Deploy with Kubernetes:

Requires additional manifests (kubectl YAML files). See separate k8s documentation.

---

## 📞 Support & Debugging

### Get System Information

```bash
# Docker version
docker --version
docker-compose --version

# Container logs
docker-compose logs > logs.txt

# System resources
docker stats --no-stream

# Network info
docker network inspect filthy_filthy-network
```

### Common Log Messages

| Message | Meaning | Action |
|---------|---------|--------|
| "Waiting for dependencies" | Services initializing | Wait 10-15s |
| "Connection refused" | Backend down | Check logs, restart |
| "404 Not Found" | Endpoint issue | Verify API route |
| "CORS error" | Frontend-backend mismatch | Check URLs |

---

## 🎓 Next Steps

1. **Test thoroughly** - Try multiple business ideas
2. **Customize** - Modify templates in `backend/main.py`
3. **Integrate** - Add real Stripe/OpenAI keys
4. **Deploy** - Use production checklist
5. **Monitor** - Set up logging/alerts
6. **Scale** - Add database, caching, queue system

---

## 📚 Additional Resources

- **Quick Reference**: See `QUICK_REFERENCE.md`
- **Full Setup Guide**: See `SETUP.md`
- **Example Response**: See `EXAMPLE_RESPONSE.json`
- **API Docs**: Visit http://localhost:8000/docs
- **Docker Docs**: https://docs.docker.com

---

## 🎉 You're Ready!

FiiLTHY is now fully deployed and ready to generate sellable business packages.

**Questions?** Check logs, verify setup, or review the guides above.

---

*FiiLTHY v2.0 - Turning Ideas Into Revenue | 2024*
