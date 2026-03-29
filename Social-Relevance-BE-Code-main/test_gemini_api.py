"""
Test Gemini API Configuration
Run this to verify your Gemini API key is working correctly
"""
import os
import sys
import requests
from pathlib import Path

# Add project root to path
project_root = Path(__file__).resolve().parent
sys.path.insert(0, str(project_root))

# Load environment variables
try:
    from dotenv import load_dotenv
    env_path = project_root / '.env'
    load_dotenv(env_path)
    print(f"✓ Loaded .env file from: {env_path}")
except ImportError:
    print("⚠ python-dotenv not installed. Install with: pip install python-dotenv")
    sys.exit(1)

# Test configuration
def test_env_variables():
    """Test if environment variables are loaded"""
    print("\n" + "="*60)
    print("STEP 1: Testing Environment Variables")
    print("="*60)
    
    provider = os.getenv('LLM_PROVIDER')
    api_key = os.getenv('GEMINI_API_KEY')
    model = os.getenv('GEMINI_MODEL')
    
    print(f"LLM_PROVIDER: {provider}")
    print(f"GEMINI_MODEL: {model}")
    
    if not api_key:
        print("❌ GEMINI_API_KEY not found in .env file!")
        print("   Please add your API key to the .env file")
        return False
    
    # Mask API key for security
    masked_key = api_key[:10] + "..." + api_key[-4:] if len(api_key) > 14 else "***"
    print(f"GEMINI_API_KEY: {masked_key} ✓")
    
    if provider != 'gemini':
        print(f"⚠ LLM_PROVIDER is set to '{provider}', expected 'gemini'")
        return False
    
    print("\n✅ Environment variables are correctly configured!")
    return True

def test_gemini_api_connection():
    """Test Gemini API connection"""
    print("\n" + "="*60)
    print("STEP 2: Testing Gemini API Connection")
    print("="*60)
    
    api_key = os.getenv('GEMINI_API_KEY')
    
    # Remove quotes if present  
    api_key = api_key.strip('"').strip("'")
    
    # First, list available models
    print("\nQuerying available models...")
    try:
        list_url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
        response = requests.get(list_url, timeout=10)
        
        if response.status_code == 200:
            models_data = response.json()
            available_models = [m['name'].replace('models/', '') for m in models_data.get('models', [])]
            
            # Filter for generateContent capable models
            generate_models = [m for m in available_models if 'gemini' in m.lower()]
            
            if generate_models:
                print(f"✓ Found {len(generate_models)} available Gemini models")
                print(f"  Models: {', '.join(generate_models[:5])}")
            else:
                print("⚠ No Gemini models found")
                return False
        else:
            print(f"⚠ Could not list models (status {response.status_code})")
            # Continue anyway with default models
            generate_models = ['gemini-pro']
    except Exception as e:
        print(f"⚠ Error listing models: {e}")
        generate_models = ['gemini-pro']
    
    # Try models in order of preference
    model_priority = ['gemini-1.5-flash-latest', 'gemini-1.5-flash', 'gemini-pro', 'gemini-1.5-pro']
    
    # Use available models if we got them
    if generate_models:
        # Prioritize flash models, then pro
        flash_models = [m for m in generate_models if 'flash' in m.lower()]
        pro_models = [m for m in generate_models if 'pro' in m.lower() and 'flash' not in m.lower()]
        models_to_try = flash_models + pro_models + generate_models
    else:
        models_to_try = model_priority
    
    # Remove duplicates while preserving order
    seen = set()
    models_to_try = [x for x in models_to_try if not (x in seen or seen.add(x))]
    
    print(f"\nTrying models in order: {', '.join(models_to_try[:3])}...")
    
    for test_model in models_to_try[:5]:  # Try first 5
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{test_model}:generateContent?key={api_key}"
            
            print(f"\n→ Testing: {test_model}")
            
            headers = {
                "Content-Type": "application/json"
            }
            
            data = {
                "contents": [{
                    "parts": [{
                        "text": "Say 'API test successful' if you can read this."
                    }]
                }],
                "generationConfig": {
                    "temperature": 0.7,
                    "maxOutputTokens": 100
                }
            }
            
            response = requests.post(url, headers=headers, json=data, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                answer = result['candidates'][0]['content']['parts'][0]['text']
                print(f"  ✅ SUCCESS!")
                print(f"\n  Gemini Response: {answer}")
                print(f"\n✅ API CONNECTION SUCCESSFUL with {test_model}!")
                
                # Save working model
                os.environ['WORKING_MODEL'] = test_model
                
                return True
            else:
                error_msg = response.json().get('error', {}).get('message', 'Unknown error')
                print(f"  ✗ Failed: {error_msg[:80]}")
                
        except requests.exceptions.RequestException as e:
            print(f"  ✗ Connection error")
            continue
        except Exception as e:
            print(f"  ✗ Error: {str(e)[:80]}")
            continue
    
    # All models failed
    print(f"\n❌ Could not connect with any model")
    return False

def test_chhattisgarh_query():
    """Test Chhattisgarh-specific query"""
    print("\n" + "="*60)
    print("STEP 3: Testing Chhattisgarh Query")
    print("="*60)
    
    api_key = os.getenv('GEMINI_API_KEY')
    # Use the working model from previous test
    working_model = os.environ.get('WORKING_MODEL', 'gemini-pro')
    
    # Remove quotes if present
    api_key = api_key.strip('"').strip("'")
    
    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{working_model}:generateContent?key={api_key}"
        
        test_question = "What is the capital of Chhattisgarh? Answer in one sentence."
        
        print(f"Using model: {working_model}")
        print(f"Test Question: {test_question}")
        
        headers = {
            "Content-Type": "application/json"
        }
        
        data = {
            "contents": [{
                "parts": [{
                    "text": test_question
                }]
            }],
            "generationConfig": {
                "temperature": 0.7,
                "maxOutputTokens": 150
            }
        }
        
        print("\nSending Chhattisgarh query...")
        response = requests.post(url, headers=headers, json=data, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            answer = result['candidates'][0]['content']['parts'][0]['text']
            print(f"\n✅ CHHATTISGARH QUERY SUCCESSFUL!")
            print(f"\nGemini Answer: {answer.strip()}")
            
            # Update model recommendation
            current_model = os.getenv('GEMINI_MODEL', '')
            if working_model != current_model:
                print(f"\n💡 Recommendation: Update GEMINI_MODEL in .env to: {working_model}")
            
            return True
        else:
            print(f"\n❌ Query failed with status code: {response.status_code}")
            print(f"Response: {response.text[:200]}")
            return False
            
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return False

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("GEMINI API CONFIGURATION TEST")
    print("="*60)
    print("This script will test your Gemini API setup\n")
    
    # Run tests
    test1 = test_env_variables()
    if not test1:
        print("\n❌ FAILED: Environment variables not configured correctly")
        sys.exit(1)
    
    test2 = test_gemini_api_connection()
    if not test2:
        print("\n❌ FAILED: Cannot connect to Gemini API")
        print("\nPossible issues:")
        print("1. Invalid API key - Get a new one at: https://makersuite.google.com/app/apikey")
        print("2. API key not activated - Wait a few minutes after creating")
        print("3. Network/firewall blocking the connection")
        sys.exit(1)
    
    test3 = test_chhattisgarh_query()
    if not test3:
        print("\n❌ FAILED: Query test failed")
        sys.exit(1)
    
    # All tests passed
    print("\n" + "="*60)
    print("✅ ALL TESTS PASSED!")
    print("="*60)
    print("\nYour Gemini API is correctly configured and working!")
    print("\nNext steps:")
    print("1. Start Django server: python manage.py runserver")
    print("2. Visit: http://127.0.0.1:8000/")
    print("3. Use the chatbot to ask questions about Chhattisgarh!")
    print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()
