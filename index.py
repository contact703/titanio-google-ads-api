"""
Titanio Studio - Google Ads API
FastAPI server for automated Google Ads campaign management
"""
import os
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from typing import List, Optional
from dotenv import load_dotenv

from api.google_ads_client import TitanioGoogleAdsClient
from api.campaigns import CampaignManager
from api.ads import AdManager
from api.ai_generator import AIAdGenerator
from utils.auth import GoogleAdsAuth
from utils.response import success_response, error_response

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Titanio Studio - Google Ads API",
    description="API para gerenciamento automatizado de campanhas do Google Ads com IA",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables
oauth_flow = None

# Pydantic models
class CampaignCreate(BaseModel):
    customer_id: str
    campaign_name: str
    budget_amount: float
    start_date: Optional[str] = None
    end_date: Optional[str] = None

class AdGroupCreate(BaseModel):
    customer_id: str
    campaign_id: str
    ad_group_name: str
    cpc_bid_micros: Optional[int] = 1000000

class KeywordsAdd(BaseModel):
    customer_id: str
    ad_group_id: str
    keywords: List[str]

class ResponsiveSearchAdCreate(BaseModel):
    customer_id: str
    ad_group_id: str
    headlines: List[str]
    descriptions: List[str]
    final_url: str

class AIAdCopyRequest(BaseModel):
    product_name: str
    product_description: str
    target_audience: str
    keywords: List[str]
    num_headlines: Optional[int] = 10
    num_descriptions: Optional[int] = 4

class AIKeywordsRequest(BaseModel):
    product_name: str
    product_description: str
    num_keywords: Optional[int] = 20

class AutoCampaignCreate(BaseModel):
    customer_id: str
    product_name: str
    product_description: str
    target_audience: str
    budget_amount: float
    final_url: str
    start_date: Optional[str] = None
    end_date: Optional[str] = None

# Routes
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "Titanio Studio - Google Ads API",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs",
        "endpoints": {
            "auth": "/auth/start",
            "campaigns": "/api/campaigns",
            "ai": "/api/ai"
        }
    }

@app.get("/auth/start")
async def start_oauth():
    """Start OAuth 2.0 flow"""
    global oauth_flow
    try:
        auth = GoogleAdsAuth('client_secret.json')
        result = auth.get_credentials()
        
        if isinstance(result, dict) and 'auth_url' in result:
            oauth_flow = result['flow']
            return success_response({
                "auth_url": result['auth_url'],
                "message": "Please visit the auth_url to authorize the application"
            })
        else:
            return success_response({
                "message": "Already authenticated",
                "refresh_token": auth.get_refresh_token()
            })
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/oauth2callback")
async def oauth_callback(code: str = Query(...), scope: str = Query(...)):
    """Handle OAuth 2.0 callback"""
    global oauth_flow
    try:
        if not oauth_flow:
            raise HTTPException(status_code=400, detail="OAuth flow not initiated")
        
        auth = GoogleAdsAuth('client_secret.json')
        authorization_response = f"http://localhost:8080/oauth2callback?code={code}&scope={scope}"
        creds = auth.handle_oauth_callback(authorization_response, oauth_flow)
        
        return success_response({
            "message": "Authentication successful!",
            "refresh_token": auth.get_refresh_token(),
            "instructions": "Save the refresh_token in your .env file as GOOGLE_ADS_REFRESH_TOKEN"
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/customer/{customer_id}")
async def get_customer_info(customer_id: str):
    """Get customer account information"""
    try:
        client = TitanioGoogleAdsClient()
        info = client.get_customer_info(customer_id)
        return success_response(info)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/campaigns/{customer_id}")
async def list_campaigns(customer_id: str, limit: int = 10):
    """List campaigns for a customer"""
    try:
        client = TitanioGoogleAdsClient()
        campaigns = client.list_campaigns(customer_id, limit)
        return success_response(campaigns)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/campaigns/create")
async def create_campaign(data: CampaignCreate):
    """Create a new search campaign"""
    try:
        client = TitanioGoogleAdsClient()
        manager = CampaignManager(client.client)
        result = manager.create_search_campaign(
            data.customer_id,
            data.campaign_name,
            data.budget_amount,
            data.start_date,
            data.end_date
        )
        return success_response(result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/adgroups/create")
async def create_ad_group(data: AdGroupCreate):
    """Create an ad group"""
    try:
        client = TitanioGoogleAdsClient()
        manager = CampaignManager(client.client)
        result = manager.create_ad_group(
            data.customer_id,
            data.campaign_id,
            data.ad_group_name,
            data.cpc_bid_micros
        )
        return success_response(result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/keywords/add")
async def add_keywords(data: KeywordsAdd):
    """Add keywords to an ad group"""
    try:
        client = TitanioGoogleAdsClient()
        manager = CampaignManager(client.client)
        result = manager.add_keywords(
            data.customer_id,
            data.ad_group_id,
            data.keywords
        )
        return success_response(result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/ads/create/responsive")
async def create_responsive_ad(data: ResponsiveSearchAdCreate):
    """Create a responsive search ad"""
    try:
        client = TitanioGoogleAdsClient()
        ad_manager = AdManager(client.client)
        result = ad_manager.create_responsive_search_ad(
            data.customer_id,
            data.ad_group_id,
            data.headlines,
            data.descriptions,
            data.final_url
        )
        return success_response(result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/ai/generate-ad-copy")
async def generate_ad_copy(data: AIAdCopyRequest):
    """Generate ad copy using AI"""
    try:
        ai = AIAdGenerator()
        result = ai.generate_ad_copy(
            data.product_name,
            data.product_description,
            data.target_audience,
            data.keywords,
            data.num_headlines,
            data.num_descriptions
        )
        return success_response(result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/ai/generate-keywords")
async def generate_keywords(data: AIKeywordsRequest):
    """Generate keyword suggestions using AI"""
    try:
        ai = AIAdGenerator()
        result = ai.generate_keywords(
            data.product_name,
            data.product_description,
            data.num_keywords
        )
        return success_response(result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/campaigns/auto-create")
async def auto_create_campaign(data: AutoCampaignCreate):
    """Automatically create a complete campaign with AI-generated content"""
    try:
        # Initialize clients
        ads_client = TitanioGoogleAdsClient()
        campaign_manager = CampaignManager(ads_client.client)
        ad_manager = AdManager(ads_client.client)
        ai = AIAdGenerator()
        
        # Step 1: Generate keywords with AI
        keywords_result = ai.generate_keywords(
            data.product_name,
            data.product_description,
            num_keywords=15
        )
        keywords = keywords_result['keywords']
        
        # Step 2: Generate ad copy with AI
        ad_copy_result = ai.generate_ad_copy(
            data.product_name,
            data.product_description,
            data.target_audience,
            keywords[:5],  # Use top 5 keywords
            num_headlines=10,
            num_descriptions=4
        )
        
        # Step 3: Create campaign
        campaign_result = campaign_manager.create_search_campaign(
            data.customer_id,
            f"{data.product_name} - Campaign",
            data.budget_amount,
            data.start_date,
            data.end_date
        )
        
        # Step 4: Create ad group
        ad_group_result = campaign_manager.create_ad_group(
            data.customer_id,
            campaign_result['campaign_id'],
            f"{data.product_name} - Ad Group"
        )
        
        # Step 5: Add keywords
        keywords_add_result = campaign_manager.add_keywords(
            data.customer_id,
            ad_group_result['ad_group_id'],
            keywords
        )
        
        # Step 6: Create responsive search ad
        ad_result = ad_manager.create_responsive_search_ad(
            data.customer_id,
            ad_group_result['ad_group_id'],
            ad_copy_result['headlines'],
            ad_copy_result['descriptions'],
            data.final_url
        )
        
        return success_response({
            "campaign": campaign_result,
            "ad_group": ad_group_result,
            "keywords": keywords_add_result,
            "ad": ad_result,
            "ai_generated": {
                "keywords": keywords,
                "headlines": ad_copy_result['headlines'],
                "descriptions": ad_copy_result['descriptions']
            },
            "message": "Campaign created successfully with AI-generated content! Remember to review and enable the campaign."
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Run server
if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8080))
    host = os.getenv("HOST", "0.0.0.0")
    uvicorn.run(app, host=host, port=port)

