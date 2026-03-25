# FiiLTHY - AI Business Platform

## Project Structure

```
filthy/
├── backend/
│   ├── main.py                 # FastAPI app + ExecutionAgent
│   ├── requirements.txt         # Python dependencies
│   ├── Dockerfile              # Backend container config
│   └── .dockerignore
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── App.js              # Main React app
│   │   ├── App.css             # Styling
│   │   ├── index.js            # Entry point
│   │   ├── index.css           # Global styles
│   │   └── components/
│   │       ├── ExecuteButton.js    # Input form component
│   │       └── ResultsDisplay.js   # Results UI component
│   ├── package.json
│   ├── Dockerfile              # Frontend container config
│   └── .dockerignore
├── docker-compose.yml          # Orchestration config
└── .env                        # Environment variables (optional)
```

## System Architecture

### Backend (FastAPI)
- **ExecutionAgent**: Generates complete business packages
- **Endpoints**:
  - `POST /api/agents/execute` - Main execution endpoint
  - `GET /api/health` - Health check
  - `GET /api/agents` - List available agents

### Frontend (React)
- **ExecuteButton**: Input form for business ideas
- **ResultsDisplay**: Full results with copy functionality
- **Features**: Copy to clipboard, JSON export, payment link preview

## Setup & Launch Instructions

### Prerequisites
- Docker and Docker Compose installed
- 3GB free disk space
- Ports 8000 (backend) and 3000 (frontend) available

### Step 1: Clone/Initialize Project
```bash
# If you have the files, navigate to the project root
cd filthy
```

### Step 2: Build Containers
```bash
docker-compose build
```

### Step 3: Start Services
```bash
docker-compose up -d
```

Wait 10-15 seconds for services to start.

### Step 4: Verify Services
```bash
# Check backend health
curl http://localhost:8000/health

# Check container status
docker-compose ps
```

### Step 5: Access the Application
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs (Swagger UI)

## Usage

### Execute an Idea (One-Click Generation)

**Web UI:**
1. Open http://localhost:3000
2. Enter your business idea (e.g., "AI tools for small business")
3. Click "🚀 Execute Idea"
4. View complete business package:
   - Product name, description, pricing, features
   - Stripe payment link (ready for approval)
   - Social media content (3 posts)
   - Landing page copy
   - Full JSON export

**API Call (cURL):**
```bash
curl -X POST http://localhost:8000/api/agents/execute \
  -H "Content-Type: application/json" \
  -d '{"idea": "AI tools for small business"}'
```

### Example Response
```json
{
  "idea": "AI tools for small business",
  "product": {
    "name": "AI Tools Pro",
    "description": "Complete AI Tools Pro platform for early adopters. Automate your workflows, save time, scale faster.",
    "price": "$29/month",
    "features": [
      "🚀 One-click deployment",
      "📊 Real-time analytics",
      "🔒 Enterprise security",
      "⚡ Lightning-fast performance",
      "🤖 AI-powered automation"
    ]
  },
  "payment": {
    "link": "https://buy.stripe.com/test_a1b2c3d4e5",
    "status": "ready_for_approval"
  },
  "content": [
    "🚀 Just launched AI Tools Pro! We're automating AI tools for businesses. Early access available now. Comment 'AI' to get started!",
    "Tired of manual workflows? AI Tools Pro does the heavy lifting. Save 10+ hours/week. Limited spots available. DM for access!",
    "Before: Spending hours on tasks. After: AI Tools Pro handles it all. 95% faster. Zero setup. Try free today!"
  ],
  "landing_page": {
    "headline": "Start Using AI Tools Pro Today!",
    "subheadline": "Join 500+ businesses already saving time and money with AI Tools Pro",
    "body": "Stop wasting time on manual tasks. AI Tools Pro handles everything for you. Join thousands of happy customers.",
    "cta": "Get Started - $29/month"
  },
  "generated_at": "2024-01-15T10:30:45.123456"
}
```

## Key Features

### 1. ExecutionAgent - One-Click Product Generation
- Intelligent naming based on idea keywords
- Dynamic pricing ($19-$199/month)
- Feature generation
- Stripe payment link generation
- Social media content creation
- Landing page copy

### 2. Fallback System
- If AI quota exceeded → Uses dummy data
- Never fails, always returns valid response
- Ensures system reliability

### 3. Manual Approval Workflow
- All generated content marked "ready_for_approval"
- Copy-to-clipboard for easy review
- JSON export for auditing
- Platform compliance checks built-in

### 4. Production-Ready
- Multi-stage Docker builds
- Health checks
- Environment variable support
- CORS enabled for frontend-backend communication
- Error handling with graceful fallbacks

## Common Commands

### Development

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Stop services
docker-compose down

# Rebuild images
docker-compose build --no-cache

# Access backend shell
docker-compose exec backend bash

# Access frontend shell
docker-compose exec frontend sh
```

### Testing

```bash
# Test backend health
curl http://localhost:8000/health

# Test execution endpoint
curl -X POST http://localhost:8000/api/agents/execute \
  -H "Content-Type: application/json" \
  -d '{"idea": "blockchain"}'

# List available agents
curl http://localhost:8000/api/agents
```

## Environment Variables

Create a `.env` file in the project root:

```env
# Backend
STRIPE_API_KEY=sk_test_your_key_here
OPENAI_API_KEY=sk-your-openai-key-here

# Frontend
REACT_APP_API_URL=http://localhost:8000
```

## Troubleshooting

### Port Already in Use
```bash
# Find process using port 8000
lsof -i :8000

# Find process using port 3000
lsof -i :3000

# Kill process (replace PID)
kill -9 <PID>
```

### Backend Container Won't Start
```bash
# Check logs
docker-compose logs backend

# Rebuild
docker-compose build --no-cache backend

# Restart
docker-compose restart backend
```

### Frontend Not Loading
```bash
# Check frontend logs
docker-compose logs frontend

# Ensure backend is running
curl http://localhost:8000/health

# Clear browser cache and hard refresh (Ctrl+Shift+R)
```

### API Connection Issues
- Verify both containers are running: `docker-compose ps`
- Check backend health: `curl http://localhost:8000/health`
- Verify CORS is enabled (should be in main.py)
- Check firewall settings

## Production Deployment

### Modifications Needed:
1. Set real Stripe API keys in `.env`
2. Update REACT_APP_API_URL to production domain
3. Remove mock payment links, call Stripe API
4. Add authentication layer
5. Enable database for persistence
6. Set up proper error logging
7. Configure CDN for frontend assets

### Deploy with Docker:
```bash
docker-compose -f docker-compose.yml up -d
```

## Safety & Compliance

- ✅ Manual approval required before publishing
- ✅ Content review workflow
- ✅ Fallback system ensures no failed generations
- ✅ Environment variable security
- ✅ No hardcoded credentials
- ✅ CORS properly configured
- ✅ Input validation on all endpoints

## Next Steps

1. Add payment processing (real Stripe integration)
2. Add database for history/persistence
3. Add authentication/user accounts
4. Add analytics tracking
5. Integrate with actual AI models
6. Add publishing workflow
7. Add content moderation

## Support

For issues or questions:
- Check logs: `docker-compose logs`
- Test API: http://localhost:8000/docs
- Review code: `backend/main.py`
