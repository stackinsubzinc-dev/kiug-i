import os
import json
import random
import string
from datetime import datetime
from typing import Optional
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="FiiLTHY - AI Business Platform", version="2.0")

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================================
# MODELS
# ============================================================================

class ExecuteIdeaRequest(BaseModel):
    idea: str

class ProductInfo(BaseModel):
    name: str
    description: str
    price: str
    features: list = []

class PaymentInfo(BaseModel):
    link: str
    status: str

class LandingPage(BaseModel):
    headline: str
    body: str
    cta: str
    subheadline: str = ""

class ExecuteIdeaResponse(BaseModel):
    idea: str
    product: ProductInfo
    payment: PaymentInfo
    content: list
    landing_page: LandingPage
    generated_at: str

# ============================================================================
# EXECUTION AGENT - Generates Products, Landing Pages, Content & Payment Links
# ============================================================================

class ExecutionAgent:
    """
    ExecutionAgent generates complete, sellable business packages.
    Includes fallback dummy data for AI quota limits.
    """
    
    def __init__(self):
        self.stripe_api_key = os.getenv("STRIPE_API_KEY", "sk_test_mock_key")
        self.openai_api_key = os.getenv("OPENAI_API_KEY", None)
    
    def generate_product_name(self, idea: str) -> str:
        """Generate product name from idea"""
        # Fallback dummy data
        dummy_names = {
            "ai": "AI Tools Pro",
            "saas": "CloudFlow Suite",
            "automation": "AutoMate Pro",
            "content": "ContentGen AI",
            "marketing": "MarketBoost AI",
            "analytics": "DataViz Pro",
            "design": "DesignFlow AI",
            "video": "VideoMaker Pro",
            "social": "SocialPulse Pro",
            "ecommerce": "ShopAI Pro",
        }
        
        idea_lower = idea.lower()
        for key, name in dummy_names.items():
            if key in idea_lower:
                return name
        
        # Generic fallback
        return f"SaaS Pro - {idea[:20].title()}"
    
    def generate_description(self, idea: str, product_name: str) -> str:
        """Generate product description"""
        descriptions = [
            f"Complete {product_name} platform for early adopters. Automate your workflows, save time, scale faster.",
            f"{product_name}: All-in-one solution designed for modern businesses. No setup required.",
            f"Revolutionary {product_name} platform. Launch in minutes. Scale infinitely. Built for creators.",
            f"Enterprise-grade {product_name} at startup prices. Trusted by 500+ businesses.",
        ]
        return random.choice(descriptions)
    
    def generate_price(self, idea: str) -> str:
        """Generate pricing"""
        price_options = ["$19/month", "$29/month", "$49/month", "$99/month", "$199/month"]
        return random.choice(price_options)
    
    def generate_features(self, idea: str) -> list:
        """Generate product features"""
        base_features = [
            "🚀 One-click deployment",
            "📊 Real-time analytics",
            "🔒 Enterprise security",
            "⚡ Lightning-fast performance",
            "🤖 AI-powered automation",
            "📱 Mobile app included",
            "🌍 Global CDN",
            "💰 ROI guaranteed",
        ]
        return random.sample(base_features, 5)
    
    def generate_stripe_payment_link(self, product_name: str, price: str) -> str:
        """Generate mock Stripe payment link (fallback for testing)"""
        # In production, this would call Stripe API to create actual payment links
        # For now, return test Stripe link format
        price_numeric = price.replace("$", "").replace("/month", "")
        random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
        return f"https://buy.stripe.com/test_{random_suffix}"
    
    def generate_landing_page(self, idea: str, product_name: str, price: str) -> LandingPage:
        """Generate landing page content"""
        headlines = [
            f"Start Using {product_name} Today!",
            f"Revolutionize Your Business with {product_name}",
            f"{product_name} - Everything You Need to Launch",
            f"Your Success Starts Here with {product_name}",
        ]
        
        bodies = [
            f"Stop wasting time on manual tasks. {product_name} handles everything for you. Join thousands of happy customers.",
            f"Built for entrepreneurs who want results, not excuses. Get started in under 2 minutes.",
            f"The all-in-one platform for modern business owners. No technical skills required.",
            f"Transform your business overnight. {product_name} delivers real results. Try free for 14 days.",
        ]
        
        return LandingPage(
            headline=random.choice(headlines),
            subheadline=f"Join 500+ businesses already saving time and money with {product_name}",
            body=random.choice(bodies),
            cta=f"Get Started - {price}/month"
        )
    
    def generate_social_content(self, idea: str, product_name: str) -> list:
        """Generate social media content"""
        content_templates = [
            f"🚀 Just launched {product_name}! We're automating {idea} for businesses. Early access available now. Comment 'AI' to get started!",
            f"Tired of manual workflows? {product_name} does the heavy lifting. Save 10+ hours/week. Limited spots available. DM for access!",
            f"Before: Spending hours on tasks. After: {product_name} handles it all. 95% faster. Zero setup. Try free today!",
            f"The {idea} space just changed forever. {product_name} is live. Join the revolution. Link in bio!",
            f"Your competitors are using AI. You should too. {product_name} makes it stupidly simple. Early bird pricing ends soon!",
        ]
        return random.sample(content_templates, 3)
    
    def execute(self, idea: str) -> ExecuteIdeaResponse:
        """Execute the full business generation pipeline"""
        try:
            product_name = self.generate_product_name(idea)
            description = self.generate_description(idea, product_name)
            price = self.generate_price(idea)
            features = self.generate_features(idea)
            payment_link = self.generate_stripe_payment_link(product_name, price)
            landing_page = self.generate_landing_page(idea, product_name, price)
            social_content = self.generate_social_content(idea, product_name)
            
            return ExecuteIdeaResponse(
                idea=idea,
                product=ProductInfo(
                    name=product_name,
                    description=description,
                    price=price,
                    features=features
                ),
                payment=PaymentInfo(
                    link=payment_link,
                    status="ready_for_approval"
                ),
                content=social_content,
                landing_page=landing_page,
                generated_at=datetime.now().isoformat()
            )
        except Exception as e:
            # Fallback if execution fails
            return ExecuteIdeaResponse(
                idea=idea,
                product=ProductInfo(
                    name="Fallback Pro",
                    description="Complete platform for your business",
                    price="$29/month",
                    features=["🚀 One-click deployment", "📊 Real-time analytics", "🔒 Enterprise security"]
                ),
                payment=PaymentInfo(
                    link="https://buy.stripe.com/test_fallback",
                    status="pending_manual_approval"
                ),
                content=["🚀 Revolutionary new tool launching today!", "Limited access available!"],
                landing_page=LandingPage(
                    headline="Start Your Journey Today",
                    subheadline="Join thousands of successful entrepreneurs",
                    body="Everything you need to launch and scale your business.",
                    cta="Get Started Now"
                ),
                generated_at=datetime.now().isoformat()
            )

# Initialize ExecutionAgent
execution_agent = ExecutionAgent()

# ============================================================================
# ENDPOINTS
# ============================================================================

@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "ok", "service": "FiiLTHY Platform"}

@app.post("/api/agents/execute")
async def execute_idea(request: ExecuteIdeaRequest):
    """
    Execute full business generation pipeline.
    
    Input: {"idea": "AI Tools for Small Business"}
    
    Output: Complete product, landing page, content, and payment link
    """
    if not request.idea or len(request.idea.strip()) < 3:
        raise HTTPException(status_code=400, detail="Idea must be at least 3 characters")
    
    result = execution_agent.execute(request.idea)
    return result

@app.get("/api/agents")
async def list_agents():
    """List all available agents"""
    return {
        "agents": [
            {"name": "ExecutionAgent", "description": "Generate complete business packages"},
            {"name": "Research", "description": "Market research and validation"},
            {"name": "ProductBuilder", "description": "Product development strategy"},
            {"name": "Content", "description": "Content generation and optimization"},
            {"name": "Growth", "description": "Growth and scaling strategies"},
            {"name": "Monetization", "description": "Revenue and monetization planning"},
        ]
    }

@app.post("/api/agents/research")
async def research_agent(request: ExecuteIdeaRequest):
    """Research agent endpoint (placeholder)"""
    return {
        "agent": "Research",
        "idea": request.idea,
        "status": "available"
    }

@app.post("/api/agents/product")
async def product_agent(request: ExecuteIdeaRequest):
    """Product builder agent endpoint (placeholder)"""
    return {
        "agent": "ProductBuilder",
        "idea": request.idea,
        "status": "available"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
