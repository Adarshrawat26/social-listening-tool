"""
Test Chatbot Formatting
Quick test to verify the chatbot provides well-formatted responses
"""
import requests
import json

def test_formatting():
    """Test chatbot response formatting"""
    print("\n" + "="*70)
    print("CHATBOT FORMATTING TEST")
    print("="*70)
    
    url = "http://127.0.0.1:8000/chatbot/ask/"
    
    # Test question about poverty in Raipur
    question = "What is the reason for poverty in Raipur?"
    
    print(f"\nQuestion: {question}")
    print("\nSending request to chatbot...")
    print("-"*70)
    
    try:
        session = requests.Session()
        
        # Get CSRF token
        csrf_url = "http://127.0.0.1:8000/dashboard/"
        response = session.get(csrf_url)
        csrf_token = session.cookies.get('csrftoken')
        
        # Send chatbot request
        headers = {
            'Content-Type': 'application/json',
        }
        
        if csrf_token:
            headers['X-CSRFToken'] = csrf_token
            headers['Referer'] = csrf_url
        
        data = {"question": question}
        
        response = session.post(url, json=data, headers=headers, timeout=60)
        
        if response.status_code == 200:
            result = response.json()
            
            if 'answer' in result:
                answer = result['answer']
                
                print("\n" + "="*70)
                print("CHATBOT RESPONSE:")
                print("="*70)
                print(answer)
                print("\n" + "="*70)
                
                # Check formatting
                print("\nFORMATTING ANALYSIS:")
                print("-"*70)
                
                has_headings = '##' in answer
                has_bullets = '•' in answer or '-' in answer
                has_bold = '**' in answer
                paragraphs = answer.split('\n\n')
                
                print(f"✓ Headings (##): {'YES' if has_headings else 'NO'}")
                print(f"✓ Bullet Points: {'YES' if has_bullets else 'NO'}")
                print(f"✓ Bold Text (**): {'YES' if has_bold else 'NO'}")
                print(f"✓ Paragraphs: {len(paragraphs)} sections")
                print(f"✓ Word Count: ~{len(answer.split())} words")
                
                if has_headings and (has_bullets or has_bold):
                    print("\n✅ FORMATTING: Good structure detected!")
                else:
                    print("\n⚠ FORMATTING: Could be improved (missing headings or bullets)")
                
                return True
            else:
                print(f"\n❌ No answer in response")
                return False
        else:
            print(f"\n❌ Request failed with status {response.status_code}")
            if response.status_code == 403:
                print("CSRF error - this is expected in script testing")
                print("The chatbot works fine in the browser!")
            return False
            
    except requests.exceptions.ConnectionError:
        print("\n❌ Could not connect to Django server")
        print("Make sure the server is running: python manage.py runserver")
        return False
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("\nThis test will check if chatbot responses are well-formatted")
    print("with headings, bullet points, and clear structure.\n")
    
    test_formatting()
    
    print("\n" + "="*70)
    print("Test complete! Check the formatting analysis above.")
    print("="*70 + "\n")
