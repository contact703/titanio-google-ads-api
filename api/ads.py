"""
Ad management for Google Ads
"""
from google.ads.googleads.errors import GoogleAdsException

class AdManager:
    """Manage Google Ads advertisements"""
    
    def __init__(self, client):
        self.client = client
    
    def create_responsive_search_ad(
        self,
        customer_id: str,
        ad_group_id: str,
        headlines: list,
        descriptions: list,
        final_url: str
    ):
        """Create a Responsive Search Ad"""
        try:
            customer_id = customer_id.replace('-', '')
            
            ad_group_ad_service = self.client.get_service("AdGroupAdService")
            ad_group_ad_operation = self.client.get_type("AdGroupAdOperation")
            ad_group_ad = ad_group_ad_operation.create
            
            ad_group_ad.ad_group = self.client.get_service("AdGroupService").ad_group_path(
                customer_id, ad_group_id
            )
            ad_group_ad.status = self.client.enums.AdGroupAdStatusEnum.PAUSED
            
            # Create Responsive Search Ad
            ad = ad_group_ad.ad
            ad.final_urls.append(final_url)
            
            # Add headlines (minimum 3, maximum 15)
            for headline_text in headlines[:15]:
                headline = self.client.get_type("AdTextAsset")
                headline.text = headline_text[:30]  # Max 30 characters
                ad.responsive_search_ad.headlines.append(headline)
            
            # Add descriptions (minimum 2, maximum 4)
            for description_text in descriptions[:4]:
                description = self.client.get_type("AdTextAsset")
                description.text = description_text[:90]  # Max 90 characters
                ad.responsive_search_ad.descriptions.append(description)
            
            response = ad_group_ad_service.mutate_ad_group_ads(
                customer_id=customer_id,
                operations=[ad_group_ad_operation]
            )
            
            ad_resource_name = response.results[0].resource_name
            ad_id = ad_resource_name.split('~')[-1]
            
            return {
                "ad_id": ad_id,
                "ad_resource_name": ad_resource_name,
                "status": "PAUSED",
                "headlines_count": len(headlines[:15]),
                "descriptions_count": len(descriptions[:4]),
                "message": "Responsive Search Ad created successfully"
            }
            
        except GoogleAdsException as ex:
            print(f"Google Ads API error creating ad: {ex}")
            raise
    
    def create_text_ad(
        self,
        customer_id: str,
        ad_group_id: str,
        headline1: str,
        headline2: str,
        description: str,
        final_url: str
    ):
        """Create an Expanded Text Ad (deprecated but still supported)"""
        try:
            customer_id = customer_id.replace('-', '')
            
            ad_group_ad_service = self.client.get_service("AdGroupAdService")
            ad_group_ad_operation = self.client.get_type("AdGroupAdOperation")
            ad_group_ad = ad_group_ad_operation.create
            
            ad_group_ad.ad_group = self.client.get_service("AdGroupService").ad_group_path(
                customer_id, ad_group_id
            )
            ad_group_ad.status = self.client.enums.AdGroupAdStatusEnum.PAUSED
            
            # Create Expanded Text Ad
            ad = ad_group_ad.ad
            ad.final_urls.append(final_url)
            ad.expanded_text_ad.headline_part1 = headline1[:30]
            ad.expanded_text_ad.headline_part2 = headline2[:30]
            ad.expanded_text_ad.description = description[:90]
            
            response = ad_group_ad_service.mutate_ad_group_ads(
                customer_id=customer_id,
                operations=[ad_group_ad_operation]
            )
            
            ad_resource_name = response.results[0].resource_name
            ad_id = ad_resource_name.split('~')[-1]
            
            return {
                "ad_id": ad_id,
                "ad_resource_name": ad_resource_name,
                "status": "PAUSED",
                "message": "Expanded Text Ad created successfully"
            }
            
        except GoogleAdsException as ex:
            print(f"Google Ads API error creating text ad: {ex}")
            raise

