"""
Model loader for local LLM using Ollama
"""

import os
import requests
import json
from typing import Optional, Dict, Any
from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

class ModelLoader:
    """Handles loading and inference with local LLM via Ollama"""
    
    def __init__(self, model_name: str = "llama3.2:1b", base_url: str = "http://localhost:11434"):
        self.model_name = model_name
        self.base_url = base_url
        self.available = self._check_ollama()
        if self.available:
            self.llm = Ollama(model=model_name, base_url=base_url)
            print(f"✅ ModelLoader: {model_name} loaded")
    
    def _check_ollama(self) -> bool:
        """Check if Ollama is running"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=2)
            return response.status_code == 200
        except:
            return False
    
    def generate(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """Generate response from local LLM"""
        if not self.available:
            return "⚠️ Ollama is not running. Please start it with: ollama serve"
        
        try:
            # If system prompt provided, combine it
            if system_prompt:
                full_prompt = f"{system_prompt}\n\n{prompt}"
            else:
                full_prompt = prompt
            
            return self.llm.invoke(full_prompt)
        except Exception as e:
            return f"Error: {str(e)}"
    
    def get_embedding(self, text: str) -> list:
        """Get embedding for text using Ollama"""
        try:
            response = requests.post(
                f"{self.base_url}/api/embeddings",
                json={
                    "model": self.model_name,
                    "prompt": text
                }
            )
            return response.json()["embedding"]
        except:
            return None

# Singleton instance
model_loader = ModelLoader()