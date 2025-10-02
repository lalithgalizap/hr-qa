#!/usr/bin/env python3
"""
Test script to validate Hugging Face API token
"""
import os
import requests
from dotenv import load_dotenv

def test_huggingface_token():
    # Load environment variables
    load_dotenv('src/.env')
    token = os.getenv('HUGGINGFACE_API_TOKEN')
    
    if not token:
        print("❌ No HUGGINGFACE_API_TOKEN found in src/.env file")
        return False
    
    print(f"🔑 Testing token: {token[:10]}...{token[-5:]}")
    
    # Test authentication
    headers = {'Authorization': f'Bearer {token}'}
    auth_response = requests.get('https://huggingface.co/api/whoami', headers=headers)
    
    if auth_response.status_code == 200:
        user_info = auth_response.json()
        print(f"✅ Token valid! User: {user_info.get('name', 'Unknown')}")
        
        # Test model inference
        print("🤖 Testing model inference...")
        model_response = requests.post(
            'https://api-inference.huggingface.co/models/microsoft/DialoGPT-small',
            headers=headers,
            json={
                'inputs': 'What is the company vacation policy?',
                'parameters': {'max_new_tokens': 50}
            },
            timeout=15
        )
        
        if model_response.status_code == 200:
            print("🎉 Model inference working! Ready to use HR Q&A system.")
            return True
        elif model_response.status_code == 503:
            print("⏳ Model is loading. Try again in a few minutes.")
            return True
        else:
            print(f"⚠️ Model response: {model_response.status_code} - {model_response.text}")
            return False
    else:
        print(f"❌ Invalid token: {auth_response.text}")
        return False

if __name__ == "__main__":
    test_huggingface_token()
