"""
OAuth 2.0 authentication utilities for Google Ads API
"""
import os
import json
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
from google.auth.transport.requests import Request

class GoogleAdsAuth:
    """Handle Google Ads API authentication"""
    
    def __init__(self, client_secrets_file='client_secret.json'):
        self.client_secrets_file = client_secrets_file
        self.scopes = ['https://www.googleapis.com/auth/adwords']
        self.token_file = 'token.json'
        
    def get_credentials(self):
        """Get valid credentials for Google Ads API"""
        creds = None
        
        # Load existing token if available
        if os.path.exists(self.token_file):
            creds = Credentials.from_authorized_user_file(self.token_file, self.scopes)
        
        # If no valid credentials, initiate OAuth flow
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = Flow.from_client_secrets_file(
                    self.client_secrets_file,
                    scopes=self.scopes,
                    redirect_uri='http://localhost:8080/oauth2callback'
                )
                
                # Get authorization URL
                auth_url, _ = flow.authorization_url(
                    access_type='offline',
                    include_granted_scopes='true',
                    prompt='consent'
                )
                
                return {'auth_url': auth_url, 'flow': flow}
            
            # Save credentials for future use
            with open(self.token_file, 'w') as token:
                token.write(creds.to_json())
        
        return creds
    
    def handle_oauth_callback(self, authorization_response, flow):
        """Handle OAuth callback and save credentials"""
        flow.fetch_token(authorization_response=authorization_response)
        creds = flow.credentials
        
        # Save credentials
        with open(self.token_file, 'w') as token:
            token.write(creds.to_json())
        
        return creds
    
    def get_refresh_token(self):
        """Get refresh token from saved credentials"""
        if os.path.exists(self.token_file):
            with open(self.token_file, 'r') as token:
                creds_data = json.load(token)
                return creds_data.get('refresh_token')
        return None

