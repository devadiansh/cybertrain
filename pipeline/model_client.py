"""
LLM Model Client Module for Ollama on Windows
Windows par Ollama ke liye LLM Model Client Module
"""

import requests
import time
from typing import Dict, Any
from pipeline.prompts import get_prompt_for_model

class ModelClient:
    """
    Client for real LLM models via Ollama (Windows compatible)
    Ollama ke through real LLM models ke liye client (Windows compatible)
    """
    
    def __init__(self):
        """
        Initialize model client for Windows Ollama
        Windows Ollama ke liye model client initialize karein
        """
        # Ollama default port on Windows
        self.ollama_base_url = "http://localhost:11434"
        self.models = {
            "llama3": {
                "tone": "professional cybersecurity analyst",
                "ollama_model": "llama3"
            },
            "mistral": {
                "tone": "friendly conversational explainer", 
                "ollama_model": "mistral"
            },
            "phi3": {
                "tone": "deep academic researcher",
                "ollama_model": "phi3"
            }
        }
        
        # Check if Ollama is running
        self.ollama_available = self._check_ollama()
        
        if self.ollama_available:
            print("✅ Ollama detected! Using real LLM models.")
            print("✅ Ollama detected! Real LLM models use kar rahe hain.")
        else:
            print("⚠️  Ollama not detected. Using stub mode.")
            print("⚠️  Ollama nahi mila. Stub mode use kar rahe hain.")
            print("💡 Run 'ollama serve' in a new Command Prompt window")
            print("💡 Naye Command Prompt window mein 'ollama serve' run karein")
    
    def _check_ollama(self) -> bool:
        """
        Check if Ollama server is running on Windows
        Windows par Ollama server chal raha hai ya nahi check karein
        """
        try:
            # Try to connect to Ollama
            response = requests.get(f"{self.ollama_base_url}/api/tags", timeout=5)
            if response.status_code == 200:
                return True
        except requests.exceptions.ConnectionError:
            # Ollama not running
            return False
        except Exception:
            return False
        return False
    
    def process_paragraph(self, model_name: str, paragraph: str) -> Dict[str, str]:
        """
        Process a paragraph through Ollama models
        Paragraph ko Ollama models ke through process karein
        """
        if model_name not in self.models:
            raise ValueError(f"Unknown model: {model_name}")
        
        # Get prompt for the model
        prompt = get_prompt_for_model(model_name, paragraph)
        
        # If Ollama not available, use stub
        if not self.ollama_available:
            return self._generate_stub_response(model_name, paragraph, prompt)
        
        try:
            # Generate English version
            english_prompt = f"{prompt}\n\nPlease provide EXPANDED ENGLISH version:"
            english_response = self._call_ollama(model_name, english_prompt)
            
            # Generate Hinglish version  
            hinglish_prompt = f"{prompt}\n\nPlease provide EXPANDED HINGLISH version:"
            hinglish_response = self._call_ollama(model_name, hinglish_prompt)
            
            return {
                "english": english_response if english_response else self._get_fallback_english(model_name, paragraph),
                "hinglish": hinglish_response if hinglish_response else self._get_fallback_hinglish(model_name, paragraph),
                "original_prompt": prompt
            }
            
        except Exception as e:
            print(f"Error with {model_name}: {e}")
            return self._generate_stub_response(model_name, paragraph, prompt)
    
    def _call_ollama(self, model_name: str, prompt: str) -> str:
        """
        Call Ollama API (Windows compatible)
        Ollama API call karein (Windows compatible)
        """
        ollama_model = self.models[model_name]["ollama_model"]
        
        payload = {
            "model": ollama_model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.7,
                "num_predict": 300
            }
        }
        
        try:
            response = requests.post(
                f"{self.ollama_base_url}/api/generate",
                json=payload,
                timeout=120  # 2 minute timeout for Windows
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get("response", "").strip()
            else:
                print(f"Ollama API error {response.status_code} for {model_name}")
                return ""
                
        except requests.exceptions.Timeout:
            print(f"Timeout for {model_name} on Windows")
            return ""
        except Exception as e:
            print(f"Ollama call error for {model_name}: {e}")
            return ""
    
    def _get_fallback_english(self, model_name: str, paragraph: str) -> str:
        """Fallback English response"""
        tone = self.models[model_name]["tone"]
        return f"[{tone} EXPANSION] {paragraph} This cybersecurity concept has been expanded with additional technical details and real-world examples to enhance understanding."
    
    def _get_fallback_hinglish(self, model_name: str, paragraph: str) -> str:
        """Fallback Hinglish response"""
        tone = self.models[model_name]["tone"]
        return f"[{tone} HINGLISH EXPANSION] {paragraph} Yeh cybersecurity concept additional technical details aur real-world examples ke saath expand kiya gaya hai taki understanding enhance ho."
    
    def _generate_stub_response(self, model_name: str, paragraph: str, prompt: str) -> Dict[str, str]:
        """Generate stub responses"""
        tone = self.models[model_name]["tone"]
        
        english = f"[{tone} STUB] {paragraph} Expanded with technical cybersecurity analysis."
        hinglish = f"[{tone} HINGLISH STUB] {paragraph} Technical cybersecurity analysis ke saath expand kiya gaya."
        
        return {
            "english": english,
            "hinglish": hinglish,
            "original_prompt": prompt
        }
    
    def get_all_models(self) -> list:
        """Get all available models"""
        return list(self.models.keys())
    
    def get_model_tone(self, model_name: str) -> str:
        """Get tone for a model"""
        return self.models.get(model_name, {}).get("tone", "")

# Global instance
model_client = ModelClient()