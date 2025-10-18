"""
Campaign management for Google Ads
"""
from google.ads.googleads.errors import GoogleAdsException
from datetime import datetime, timedelta

class CampaignManager:
    """Manage Google Ads campaigns"""
    
    def __init__(self, client):
        self.client = client
    
    def create_search_campaign(
        self,
        customer_id: str,
        campaign_name: str,
        budget_amount: float,
        start_date: str = None,
        end_date: str = None
    ):
        """Create a new Search campaign"""
        try:
            # Remove hyphens from customer ID
            customer_id = customer_id.replace('-', '')
            
            # Create campaign budget
            budget_resource_name = self._create_campaign_budget(
                customer_id, 
                f"{campaign_name} Budget",
                budget_amount
            )
            
            # Create campaign
            campaign_service = self.client.get_service("CampaignService")
            campaign_operation = self.client.get_type("CampaignOperation")
            campaign = campaign_operation.create
            
            campaign.name = campaign_name
            campaign.advertising_channel_type = self.client.enums.AdvertisingChannelTypeEnum.SEARCH
            campaign.status = self.client.enums.CampaignStatusEnum.PAUSED
            campaign.campaign_budget = budget_resource_name
            campaign.network_settings.target_google_search = True
            campaign.network_settings.target_search_network = True
            campaign.network_settings.target_content_network = False
            campaign.network_settings.target_partner_search_network = False
            
            # Set start and end dates
            if start_date:
                campaign.start_date = start_date
            else:
                campaign.start_date = (datetime.now() + timedelta(days=1)).strftime("%Y%m%d")
            
            if end_date:
                campaign.end_date = end_date
            
            # Create the campaign
            response = campaign_service.mutate_campaigns(
                customer_id=customer_id,
                operations=[campaign_operation]
            )
            
            campaign_resource_name = response.results[0].resource_name
            campaign_id = campaign_resource_name.split('/')[-1]
            
            return {
                "campaign_id": campaign_id,
                "campaign_resource_name": campaign_resource_name,
                "budget_resource_name": budget_resource_name,
                "status": "PAUSED",
                "message": "Campaign created successfully. Remember to add ad groups and ads before enabling."
            }
            
        except GoogleAdsException as ex:
            print(f"Google Ads API error creating campaign: {ex}")
            raise
    
    def _create_campaign_budget(self, customer_id: str, budget_name: str, amount: float):
        """Create a campaign budget"""
        try:
            budget_service = self.client.get_service("CampaignBudgetService")
            budget_operation = self.client.get_type("CampaignBudgetOperation")
            budget = budget_operation.create
            
            budget.name = budget_name
            budget.amount_micros = int(amount * 1_000_000)
            budget.delivery_method = self.client.enums.BudgetDeliveryMethodEnum.STANDARD
            
            response = budget_service.mutate_campaign_budgets(
                customer_id=customer_id,
                operations=[budget_operation]
            )
            
            return response.results[0].resource_name
            
        except GoogleAdsException as ex:
            print(f"Google Ads API error creating budget: {ex}")
            raise
    
    def create_ad_group(
        self,
        customer_id: str,
        campaign_id: str,
        ad_group_name: str,
        cpc_bid_micros: int = 1000000  # $1.00 default
    ):
        """Create an ad group within a campaign"""
        try:
            customer_id = customer_id.replace('-', '')
            
            ad_group_service = self.client.get_service("AdGroupService")
            ad_group_operation = self.client.get_type("AdGroupOperation")
            ad_group = ad_group_operation.create
            
            ad_group.name = ad_group_name
            ad_group.campaign = self.client.get_service("CampaignService").campaign_path(
                customer_id, campaign_id
            )
            ad_group.type_ = self.client.enums.AdGroupTypeEnum.SEARCH_STANDARD
            ad_group.cpc_bid_micros = cpc_bid_micros
            ad_group.status = self.client.enums.AdGroupStatusEnum.ENABLED
            
            response = ad_group_service.mutate_ad_groups(
                customer_id=customer_id,
                operations=[ad_group_operation]
            )
            
            ad_group_resource_name = response.results[0].resource_name
            ad_group_id = ad_group_resource_name.split('/')[-1]
            
            return {
                "ad_group_id": ad_group_id,
                "ad_group_resource_name": ad_group_resource_name,
                "status": "ENABLED"
            }
            
        except GoogleAdsException as ex:
            print(f"Google Ads API error creating ad group: {ex}")
            raise
    
    def add_keywords(
        self,
        customer_id: str,
        ad_group_id: str,
        keywords: list
    ):
        """Add keywords to an ad group"""
        try:
            customer_id = customer_id.replace('-', '')
            
            ad_group_criterion_service = self.client.get_service("AdGroupCriterionService")
            operations = []
            
            for keyword_text in keywords:
                operation = self.client.get_type("AdGroupCriterionOperation")
                criterion = operation.create
                
                criterion.ad_group = self.client.get_service("AdGroupService").ad_group_path(
                    customer_id, ad_group_id
                )
                criterion.status = self.client.enums.AdGroupCriterionStatusEnum.ENABLED
                criterion.keyword.text = keyword_text
                criterion.keyword.match_type = self.client.enums.KeywordMatchTypeEnum.BROAD
                
                operations.append(operation)
            
            response = ad_group_criterion_service.mutate_ad_group_criteria(
                customer_id=customer_id,
                operations=operations
            )
            
            return {
                "keywords_added": len(response.results),
                "keywords": keywords
            }
            
        except GoogleAdsException as ex:
            print(f"Google Ads API error adding keywords: {ex}")
            raise

