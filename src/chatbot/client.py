"""Client utilities for testing and interacting with the API"""

import requests
import json
from typing import Dict, Any, Optional, Tuple

class APIClient:
    """Client for interacting with the ChatGPT Bot API."""
    
    def __init__(self, base_url: str = "http://0.0.0.0:8000"):
        self.base_url = base_url.rstrip('/')
    
    def _make_request(self, method: str, endpoint: str, **kwargs) -> Tuple[bool, Dict[str, Any]]:
        """Make a request to the API."""
        try:
            response = requests.request(method, f"{self.base_url}{endpoint}", **kwargs)
            return response.status_code == 200, {
                "status_code": response.status_code,
                "data": response.json() if response.status_code in [200, 400, 500] else response.text
            }
        except requests.exceptions.ConnectionError:
            return False, {"error": "Connection refused. Is the server running?"}
        except requests.exceptions.Timeout:
            return False, {"error": "Request timed out"}
        except Exception as e:
            return False, {"error": str(e)}
    
    def get_health(self, timeout: int = 10) -> Tuple[bool, Dict[str, Any]]:
        """Check API health."""
        return self._make_request("GET", "/health", timeout=timeout)
    
    def get_prompts(self, timeout: int = 10) -> Tuple[bool, Dict[str, Any]]:
        """Get available prompt types."""
        return self._make_request("GET", "/prompts", timeout=timeout)
    
    def post_chat(self, message: str, prompt_type: Optional[str] = None, timeout: int = 30) -> Tuple[bool, Dict[str, Any]]:
        """Send a chat message to the bot."""
        payload = {"message": message}
        if prompt_type:
            payload["prompt_type"] = prompt_type
            
        return self._make_request(
            "POST", 
            "/chat", 
            json=payload, 
            headers={"Content-Type": "application/json"}, 
            timeout=timeout
        )

def print_separator(char: str = "=", length: int = 60):
    """Print a separator line."""
    print(char * length)

def format_response(success: bool, data: Dict[str, Any]) -> str:
    """Format API response for display."""
    if success:
        return f"Status: {data['status_code']}\nResponse: {json.dumps(data['data'], indent=2)}"
    else:
        return f"Error: {data.get('error', 'Unknown error')}"