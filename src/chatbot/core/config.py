"""Unified configuration management"""

import os
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
from dotenv import load_dotenv

load_dotenv()

class Settings:
    """Application settings loaded from environment variables."""
    
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
    MAX_TOKENS: int = int(os.getenv("MAX_TOKENS", "150"))
    TEMPERATURE: float = float(os.getenv("TEMPERATURE", "0.7"))
    
    API_HOST: str = os.getenv("API_HOST", "0.0.0.0")
    API_PORT: int = int(os.getenv("API_PORT", "8081"))
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    
    CHATGPT_PROMPT_TYPE: Optional[str] = os.getenv("CHATGPT_PROMPT_TYPE")
    
    def validate(self) -> bool:
        """Validate that all required settings are present."""
        if not self.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is required")
        return True

class PromptConfig:
    """Prompt configuration management"""
    
    def __init__(self, config_path: Optional[str] = None):
        if config_path is None:
            # Find the config directory relative to this file
            # This file is in src/chatbot/core/, so go up 4 levels to get to project root
            current_file = Path(__file__)
            project_root = current_file.parent.parent.parent.parent
            config_path = project_root / "config" / "prompts.yaml"
        
        self.config_path = Path(config_path)
        self.config = self._load_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """Load the prompt configuration from YAML file."""
        try:
            if not self.config_path.exists():
                raise FileNotFoundError(f"Prompt configuration file not found: {self.config_path}")
            
            with open(self.config_path, 'r', encoding='utf-8') as file:
                config = yaml.safe_load(file)
            
            if not config:
                raise ValueError("Empty or invalid YAML configuration file")
            
            return config
            
        except yaml.YAMLError as e:
            raise ValueError(f"Error parsing YAML configuration: {e}")
        except Exception as e:
            raise Exception(f"Error loading prompt configuration: {e}")
    
    def get_system_prompt(self, prompt_type: Optional[str] = None) -> Dict[str, str]:
        """Get the system prompt based on type."""
        try:
            if prompt_type is None:
                if self.config.get('settings', {}).get('allow_dynamic_switching', False):
                    env_var = self.config.get('settings', {}).get('prompt_env_var', 'CHATGPT_PROMPT_TYPE')
                    prompt_type = os.getenv(env_var)
                
                if prompt_type is None:
                    prompt_type = self.config.get('settings', {}).get('active_prompt', 'default')
            
            if prompt_type == 'default':
                prompt = self.config.get('default', {})
            else:
                prompt = self.config.get('prompts', {}).get(prompt_type, {})
                
                if not prompt:
                    prompt = self.config.get('default', {})
            
            if not prompt or 'role' not in prompt or 'content' not in prompt:
                raise ValueError(f"Invalid prompt configuration for type: {prompt_type}")
            
            return {"role": prompt["role"], "content": prompt["content"]}
            
        except Exception:
            return {"role": "system", "content": "You are a helpful assistant."}
    
    def list_available_prompts(self) -> list:
        """Get a list of available prompt types."""
        prompts = ['default']
        if 'prompts' in self.config:
            prompts.extend(self.config['prompts'].keys())
        return prompts
    
    def get_prompt_description(self, prompt_type: str) -> str:
        """Get a description of what a specific prompt does."""
        try:
            if prompt_type == 'default':
                return self.config.get('default', {}).get('content', 'Default system prompt')
            
            prompt = self.config.get('prompts', {}).get(prompt_type, {})
            return prompt.get('content', f'Custom prompt: {prompt_type}')
            
        except Exception:
            return f"Description not available for: {prompt_type}"

# Global instances
settings = Settings()
prompt_config = PromptConfig()

# Validate settings on import
settings.validate()