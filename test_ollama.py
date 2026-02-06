"""
Test if Ollama is working on Windows
Windows par Ollama kaam kar raha hai ya nahi test karein
"""

import requests
import time

def test_ollama():
    """
    Test Ollama installation and models
    Ollama installation aur models test karein
    """
    print("🧪 Testing Ollama on Windows...")
    print("🧪 Windows par Ollama test kar rahe hain...")
    
    # Test 1: Check if Ollama server is running
    print("\n1️⃣ Checking Ollama server...")
    print("1️⃣ Ollama server check kar rahe hain...")
    
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=10)
        if response.status_code == 200:
            print("✅ Ollama server is running!")
            print("✅ Ollama server chal raha hai!")
            models = response.json().get("models", [])
            print(f"📦 Found {len(models)} models:")
            for model in models:
                print(f"   - {model.get('name', 'Unknown')}")
        else:
            print(f"❌ Ollama server error: {response.status_code}")
            print(f"❌ Ollama server error: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("❌ Ollama server not running")
        print("❌ Ollama server nahi chal raha")
        print("💡 Please run in a new Command Prompt: ollama serve")
        print("💡 Ek naye Command Prompt mein run karein: ollama serve")
        return False
    
    # Test 2: Test a simple model call
    print("\n2️⃣ Testing model llama3...")
    print("2️⃣ Model llama3 test kar rahe hain...")
    
    try:
        test_payload = {
            "model": "llama3",
            "prompt": "Hello, how are you?",
            "stream": False
        }
        
        response = requests.post(
            "http://localhost:11434/api/generate",
            json=test_payload,
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ llama3 is working!")
            print("✅ llama3 kaam kar raha hai!")
            print(f"📝 Response: {result.get('response', '')[:50]}...")
        else:
            print(f"❌ Model error: {response.status_code}")
            print(f"❌ Model error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Test failed: {e}")
        print(f"❌ Test fail ho gaya: {e}")
    
    return True

if __name__ == "__main__":
    test_ollama()