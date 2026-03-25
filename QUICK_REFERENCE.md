# FiiLTHY Quick Reference Guide

## 🚀 One-Click Launch

### Windows (PowerShell)
```powershell
docker-compose build
docker-compose up -d
```

### macOS/Linux (Terminal)
```bash
chmod +x start.sh
./start.sh
```

---

## 📊 API Reference

### Execute Idea Endpoint

**Request:**
```bash
POST /api/agents/execute
Content-Type: application/json

{
  "idea": "Your business idea here"
}
```

**Response (200):**
```json
{
  "idea": "...",
  "product": {
    "name": "...",
    "description": "...",
    "price": "...",
    "features": [...]
  },
  "payment": {
    "link": "https://buy.stripe.com/...",
    "status": "ready_for_approval"
  },
  "content": [...],
  "landing_page": {...},
  "generated_at": "2024-01-15T10:30:45.123456"
}
```

**Status Codes:**
- 200: Success
- 400: Invalid idea (too short)
- 500: Server error (with fallback response)

---

## 🎯 What Gets Generated

For each idea, you receive:

| Component | Details |
|-----------|---------|
| **Product Name** | AI-generated, keyword-aware |
| **Description** | Full product pitch |
| **Price** | $19-$199/month options |
| **Features** | 5 feature list items with emojis |
| **Stripe Link** | Ready-to-use payment page |
| **Social Content** | 3 Twitter/LinkedIn posts |
| **Landing Page** | Headline, subheadline, body, CTA |

---

## 🔧 Container Management

```bash
# View running containers
docker-compose ps

# View logs
docker-compose logs backend
docker-compose logs frontend

# Execute command in container
docker-compose exec backend bash

# Rebuild specific service
docker-compose build backend

# Restart service
docker-compose restart backend

# Full reset
docker-compose down -v
docker-compose build --no-cache
docker-compose up -d
```

---

## 📁 Key Files

| File | Purpose |
|------|---------|
| `backend/main.py` | FastAPI app + ExecutionAgent |
| `frontend/src/App.js` | React main component |
| `frontend/src/components/ExecuteButton.js` | Input form |
| `frontend/src/components/ResultsDisplay.js` | Results UI |
| `docker-compose.yml` | Service orchestration |
| `.env` | Environment variables |

---

## ⚡ Performance

- Generate time: < 500ms
- No API calls required (fallback mode)
- Lightweight containers
- Minimal memory footprint

---

## 🔒 Security Features

✅ Manual approval workflow  
✅ Content validation  
✅ Fallback data prevents failures  
✅ Environment variable protection  
✅ CORS enabled properly  
✅ No hardcoded secrets  

---

## 🎬 Example Workflows

### Workflow 1: Generate Single Product
```bash
# 1. Enter idea: "Meditation app for developers"
# 2. Click Execute
# 3. Get complete package
# 4. Copy landing page
# 5. Post content on social media
```

### Workflow 2: Bulk Generation
```bash
# Use API to generate multiple ideas
for idea in "AI" "SaaS" "Blockchain" "Analytics"; do
  curl -X POST http://localhost:8000/api/agents/execute \
    -H "Content-Type: application/json" \
    -d "{\"idea\": \"$idea\"}"
done
```

### Workflow 3: Stripe Integration
```bash
# 1. Generate product
# 2. Copy Stripe link from response
# 3. Share with customers
# 4. Monitor payments
# 5. Deploy product
```

---

## 🐛 Troubleshooting Quick Fixes

| Issue | Solution |
|-------|----------|
| Port in use | Kill process: `lsof -i :8000` |
| Container won't start | Check logs: `docker-compose logs` |
| Frontend blank | Hard refresh: Ctrl+Shift+R |
| API not responding | Verify: `curl http://localhost:8000/health` |
| Build fails | Clean: `docker-compose build --no-cache` |

---

## 🌐 Environment Variables

| Variable | Default | Purpose |
|----------|---------|---------|
| `STRIPE_API_KEY` | sk_test_mock_key | Stripe payments |
| `OPENAI_API_KEY` | (empty) | AI enhancements |
| `REACT_APP_API_URL` | http://localhost:8000 | Backend URL |

---

## 📈 Scaling Checklist

- [ ] Add database (PostgreSQL)
- [ ] Add authentication (JWT)
- [ ] Integrate real Stripe API
- [ ] Connect real AI models
- [ ] Add user accounts
- [ ] Add payment processing
- [ ] Add analytics
- [ ] Add content moderation

---

## 🎓 Learning Path

1. **Basic**: Run docker-compose, generate one idea
2. **Intermediate**: Modify templates in ExecutionAgent
3. **Advanced**: Add database, authentication, real APIs
4. **Expert**: Multi-tenant SaaS, custom workflows

---

## 💬 Support Resources

- **API Docs**: http://localhost:8000/docs (Swagger)
- **Example Response**: See `EXAMPLE_RESPONSE.json`
- **Full Setup**: See `SETUP.md`
- **Code**: `backend/main.py`, `frontend/src/`

---

Generated: 2024 | FiiLTHY v2.0
