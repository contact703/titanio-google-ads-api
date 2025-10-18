"""
Google Ads API client wrapper
"""
import os
from google.ads.googleads.client import GoogleAdsClient
from google.ads.googleads.errors import GoogleAdsException

class TitanioGoogleAdsClient:
    """Wrapper for Google Ads API client"""
    
    def __init__(self):
        self.developer_token = os.getenv('GOOGLE_ADS_DEVELOPER_TOKEN')
        self.client_id = os.getenv('GOOGLE_ADS_CLIENT_ID')
        self.client_secret = os.getenv('GOOGLE_ADS_CLIENT_SECRET')
        self.refresh_token = os.getenv('GOOGLE_ADS_REFRESH_TOKEN')
        self.login_customer_id = os.getenv('GOOGLE_ADS_LOGIN_CUSTOMER_ID')
        
        self.client = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize Google Ads API client"""
        try:
            credentials = {
                "developer_token": self.developer_token,
                "client_id": self.client_id,
                "client_secret": self.client_secret,
                "refresh_token": self.refresh_token,
                "login_customer_id": self.login_customer_id,
                "use_proto_plus": True
            }
            
            self.client = GoogleAdsClient.load_from_dict(credentials)
            
        except Exception as e:
            print(f"Error initializing Google Ads client: {e}")
            raise
    
    def get_customer_info(self, customer_id: str):
        """Get customer account information"""
        try:
            ga_service = self.client.get_service("GoogleAdsService")
            
            query = """
                SELECT
                    customer.id,
                    customer.descriptive_name,
                    customer.currency_code,
                    customer.time_zone,
                    customer.manager
                FROM customer
                WHERE customer.id = {customer_id}
            """.format(customer_id=customer_id.replace('-', ''))
            
            response = ga_service.search(customer_id=customer_id.replace('-', ''), query=query)
            
            results = []
            for row in response:
                results.append({
                    "id": row.customer.id,
                    "name": row.customer.descriptive_name,
                    "currency": row.customer.currency_code,
                    "timezone": row.customer.time_zone,
                    "is_manager": row.customer.manager
                })
            
            return results[0] if results else None
            
        except GoogleAdsException as ex:
            print(f"Google Ads API error: {ex}")
            raise
    
    def list_campaigns(self, customer_id: str, limit: int = 10):
        """List campaigns for a customer"""
        try:
            ga_service = self.client.get_service("GoogleAdsService")
            
            query = f"""
                SELECT
                    campaign.id,
                    campaign.name,
                    campaign.status,
                    campaign.advertising_channel_type,
                    campaign_budget.amount_micros,
                    metrics.impressions,
                    metrics.clicks,
                    metrics.cost_micros
                FROM campaign
                WHERE campaign.status != 'REMOVED'
                ORDER BY campaign.id DESC
                LIMIT {limit}
            """
            
            response = ga_service.search(customer_id=customer_id.replace('-', ''), query=query)
            
            campaigns = []
            for row in response:
                campaigns.append({
                    "id": row.campaign.id,
                    "name": row.campaign.name,
                    "status": row.campaign.status.name,
                    "type": row.campaign.advertising_channel_type.name,
                    "budget": row.campaign_budget.amount_micros / 1_000_000 if row.campaign_budget.amount_micros else 0,
                    "metrics": {
                        "impressions": row.metrics.impressions,
                        "clicks": row.metrics.clicks,
                        "cost": row.metrics.cost_micros / 1_000_000 if row.metrics.cost_micros else 0
                    }
                })
            
            return campaigns
            
        except GoogleAdsException as ex:
            print(f"Google Ads API error: {ex}")
            raise

