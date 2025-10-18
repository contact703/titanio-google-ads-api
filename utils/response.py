"""
Standardized API response utilities
"""
from datetime import datetime
from typing import Any, Optional

def success_response(data: Any, message: Optional[str] = None):
    """Return a standardized success response"""
    response = {
        "success": True,
        "data": data,
        "meta": {
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }
    }
    
    if message:
        response["message"] = message
    
    return response

def error_response(error_code: str, message: str, details: Optional[Any] = None):
    """Return a standardized error response"""
    response = {
        "success": False,
        "error": {
            "code": error_code,
            "message": message
        },
        "meta": {
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }
    }
    
    if details:
        response["error"]["details"] = details
    
    return response

