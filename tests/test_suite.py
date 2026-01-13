#!/usr/bin/env python3
"""
Comprehensive test suite for ChatGPT Bot API
Consolidates all testing functionality into a single test runner.
"""

import sys
import os
import json
import time
import asyncio
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

class TestSuite:
    """Comprehensive test suite for the ChatGPT Bot API."""
    
    def __init__(self):
        self.results = []
        self.success_count = 0
        self.fail_count = 0
        
    def log_result(self, test_name: str, success: bool, message: str = ""):
        """Log test result and update counters."""
        self.results.append((test_name, success, message))
        if success:
            self.success_count += 1
            print(f"✓ {test_name}")
            if message:
                print(f"  {message}")
        else:
            self.fail_count += 1
            print(f"✗ {test_name}")
            if message:
                print(f"  {message}")
    
    def test_imports(self):
        """Test that all modules can be imported successfully."""
        print("\n=== Module Import Tests ===")
        
        try:
            from chatbot.core.config import settings, prompt_config
            self.log_result("Configuration import", True, "Settings and prompt config loaded")
        except Exception as e:
            self.log_result("Configuration import", False, f"Error: {e}")
            return False
        
        try:
            from chatbot.core.service import chatgpt_service
            self.log_result("Service import", True, "ChatGPT service loaded")
        except Exception as e:
            self.log_result("Service import", False, f"Error: {e}")
            return False
        
        try:
            from chatbot.api.routes import router
            self.log_result("API routes import", True, "FastAPI routes loaded")
        except Exception as e:
            self.log_result("API routes import", False, f"Error: {e}")
            return False
        
        try:
            from chatbot.app import app
            self.log_result("FastAPI app import", True, "Application instance created")
        except Exception as e:
            self.log_result("FastAPI app import", False, f"Error: {e}")
            return False
        
        return True
    
    def test_configuration(self):
        """Test configuration loading and validation."""
        print("\n=== Configuration Tests ===")
        
        try:
            from chatbot.core.config import settings, prompt_config
            
            # Test settings validation
            if settings.validate():
                self.log_result("Settings validation", True, "Environment variables configured correctly")
            else:
                self.log_result("Settings validation", False, "Settings validation failed")
                return False
            
            # Test prompt loading
            available_prompts = prompt_config.list_available_prompts()
            self.log_result("Prompt loading", True, f"Loaded {len(available_prompts)} prompt types: {', '.join(available_prompts)}")
            
            # Test specific prompt retrieval
            professional_prompt = prompt_config.get_system_prompt("professional")
            if professional_prompt and 'role' in professional_prompt:
                self.log_result("Prompt retrieval", True, "Professional prompt loaded successfully")
            else:
                self.log_result("Prompt retrieval", False, "Failed to load professional prompt")
                return False
            
            return True
        except Exception as e:
            self.log_result("Configuration test", False, f"Error: {e}")
            return False
    
    def test_api_models(self):
        """Test API models with custom prompt functionality."""
        print("\n=== API Model Tests ===")
        
        try:
            from chatbot.api.models import ChatRequest
            
            # Test standard request
            request1 = ChatRequest(message="Hello")
            self.log_result("Standard request model", True, f"Created: {request1.model_dump()}")
            
            # Test with prompt_type
            request2 = ChatRequest(message="Hello", prompt_type="professional")
            self.log_result("Request with prompt_type", True, f"Created: {request2.model_dump()}")
            
            # Test with custom_prompt
            request3 = ChatRequest(message="Hello", custom_prompt="You are a helpful assistant.")
            self.log_result("Request with custom_prompt", True, f"Created: {request3.model_dump()}")
            
            # Test with both (custom_prompt should take precedence)
            request4 = ChatRequest(
                message="Hello", 
                prompt_type="casual",
                custom_prompt="You are a formal assistant."
            )
            self.log_result("Request with both prompts", True, f"Created: {request4.model_dump()}")
            
            return True
        except Exception as e:
            self.log_result("API model test", False, f"Error: {e}")
            return False
    
    async def test_service_functionality(self):
        """Test ChatGPT service functionality."""
        print("\n=== Service Functionality Tests ===")
        
        try:
            from chatbot.core.service import chatgpt_service
            
            test_message = "What is Python?"
            
            # Test default prompt
            try:
                response = await chatgpt_service.generate_response(test_message)
                self.log_result("Default prompt response", True, f"Response length: {len(response)} chars")
            except Exception as e:
                self.log_result("Default prompt response", False, f"Error: {e}")
                return False
            
            # Test predefined prompt type
            try:
                response = await chatgpt_service.generate_response(test_message, prompt_type="technical")
                self.log_result("Technical prompt response", True, f"Response length: {len(response)} chars")
            except Exception as e:
                self.log_result("Technical prompt response", False, f"Error: {e}")
                return False
            
            # Test custom prompt
            custom_prompt = "You are a helpful coding mentor who explains things simply."
            try:
                response = await chatgpt_service.generate_response(
                    test_message, 
                    custom_prompt=custom_prompt
                )
                self.log_result("Custom prompt response", True, f"Response length: {len(response)} chars")
            except Exception as e:
                self.log_result("Custom prompt response", False, f"Error: {e}")
                return False
            
            # Test custom prompt override
            try:
                response = await chatgpt_service.generate_response(
                    test_message, 
                    prompt_type="professional",  # Should be ignored
                    custom_prompt=custom_prompt
                )
                self.log_result("Custom prompt override", True, f"Response length: {len(response)} chars")
            except Exception as e:
                self.log_result("Custom prompt override", False, f"Error: {e}")
                return False
            
            return True
        except Exception as e:
            self.log_result("Service functionality test", False, f"Error: {e}")
            return False
    
    def test_api_endpoints(self):
        """Test API endpoints if server is running."""
        print("\n=== API Endpoint Tests (Optional) ===")
        
        try:
            import requests
            base_url = "http://localhost:8000"
            
            # Check if server is running
            try:
                response = requests.get(f"{base_url}/health", timeout=2)
                if response.status_code == 200:
                    self.log_result("Server connectivity", True, "Server is running and accessible")
                    
                    # Test prompts endpoint
                    response = requests.get(f"{base_url}/prompts")
                    if response.status_code == 200:
                        data = response.json()
                        self.log_result("Prompts endpoint", True, f"Usage: {data.get('usage', 'N/A')}")
                    else:
                        self.log_result("Prompts endpoint", False, f"Status: {response.status_code}")
                    
                    # Test chat endpoint with custom prompt
                    payload = {
                        "message": "Hello",
                        "custom_prompt": "You are a friendly assistant."
                    }
                    response = requests.post(f"{base_url}/chat", json=payload)
                    if response.status_code == 200:
                        self.log_result("Chat with custom prompt", True, "API accepts custom prompts")
                    else:
                        self.log_result("Chat with custom prompt", False, f"Status: {response.status_code}")
                    
                    return True
                else:
                    self.log_result("Server connectivity", False, f"Server returned status {response.status_code}")
                    return False
            except requests.exceptions.RequestException:
                print("• Server not running - API endpoint tests skipped")
                print("  Note: Start server with './run.sh' to test API endpoints")
                return True  # Return True since this is expected behavior when server isn't running
        except ImportError:
            print("• requests library not available - API endpoint tests skipped")
            return True
        except Exception as e:
            self.log_result("API endpoint test", False, f"Error: {e}")
            return False
    
    def print_summary(self):
        """Print test summary."""
        total_tests = self.success_count + self.fail_count
        success_rate = (self.success_count / total_tests * 100) if total_tests > 0 else 0
        
        print("\n" + "=" * 60)
        print("TEST SUMMARY")
        print("=" * 60)
        print(f"Total Tests: {total_tests}")
        print(f"Passed: {self.success_count}")
        print(f"Failed: {self.fail_count}")
        print(f"Success Rate: {success_rate:.1f}%")
        
        if self.fail_count == 0:
            print("\nAll tests passed! The application is ready for use.")
            print("\nTo start the server: ./run.sh")
            print("To view API docs: http://localhost:8000/docs")
        else:
            print(f"\n{self.fail_count} test(s) failed. Check the output above for details.")
        
        print("=" * 60)
    
    async def run_all_tests(self):
        """Run all tests in sequence."""
        print("ChatGPT Bot API - Comprehensive Test Suite")
        print("=" * 60)
        
        # Run synchronous tests
        self.test_imports()
        self.test_configuration()
        self.test_api_models()
        
        # Run asynchronous tests
        await self.test_service_functionality()
        
        # Run API tests (optional if server is running)
        self.test_api_endpoints()
        
        # Print summary
        self.print_summary()
        
        return self.fail_count == 0

def main():
    """Main test runner."""
    suite = TestSuite()
    success = asyncio.run(suite.run_all_tests())
    return 0 if success else 1

if __name__ == "__main__":
    exit(main())