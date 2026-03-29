"""
Detailed Supabase Connection Test
Tests DNS resolution, network connectivity, and database connection
"""
import os
import socket
import psycopg2
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("=" * 70)
print("SUPABASE CONNECTION DIAGNOSTIC TEST")
print("=" * 70)

# Get database URL from environment
database_url = os.environ.get('DATABASE_URL', '')
print(f"\n1. DATABASE_URL loaded: {bool(database_url)}")

if not database_url:
    print("   ❌ ERROR: DATABASE_URL not found in environment variables")
    print("   Check your .env file")
    exit(1)

# Parse the database URL to extract hostname
# Format: postgresql://user:password@hostname:port/database
try:
    if '@' in database_url and '/' in database_url:
        # Extract hostname from URL
        after_at = database_url.split('@')[1]
        hostname = after_at.split(':')[0]
        port = int(after_at.split(':')[1].split('/')[0])
        database = after_at.split('/')[-1]
        username = database_url.split('://')[1].split(':')[0]
        
        print(f"   ✓ Parsed connection details:")
        print(f"     - Hostname: {hostname}")
        print(f"     - Port: {port}")
        print(f"     - Database: {database}")
        print(f"     - Username: {username}")
    else:
        print("   ❌ ERROR: Invalid DATABASE_URL format")
        exit(1)
except Exception as e:
    print(f"   ❌ ERROR parsing DATABASE_URL: {e}")
    exit(1)

# Test 2: DNS Resolution
print(f"\n2. Testing DNS resolution for {hostname}...")
try:
    ip_address = socket.gethostbyname(hostname)
    print(f"   ✓ DNS Resolution Successful: {ip_address}")
except socket.gaierror as e:
    print(f"   ❌ DNS Resolution FAILED: {e}")
    print("\n   DIAGNOSIS:")
    print("   - Your DNS cannot resolve the Supabase hostname")
    print("   - Possible causes:")
    print("     • No internet connection")
    print("     • DNS server issues")
    print("     • Firewall blocking DNS queries")
    print("     • Invalid hostname in DATABASE_URL")
    print("\n   SOLUTIONS:")
    print("   - Check internet connection")
    print("   - Try changing DNS to 8.8.8.8 (Google DNS)")
    print("   - Verify DATABASE_URL in .env file is correct")
    exit(1)

# Test 3: Network Connectivity (TCP connection)
print(f"\n3. Testing TCP connection to {hostname}:{port}...")
try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(10)
    result = sock.connect_ex((hostname, port))
    sock.close()
    
    if result == 0:
        print(f"   ✓ TCP Connection Successful")
    else:
        print(f"   ❌ TCP Connection FAILED (Error code: {result})")
        print("\n   DIAGNOSIS:")
        print("   - Can resolve DNS but cannot connect to port")
        print("   - Possible causes:")
        print("     • Firewall blocking port 5432")
        print("     • VPN or proxy interference")
        print("     • Supabase service is down")
        exit(1)
except Exception as e:
    print(f"   ❌ TCP Connection ERROR: {e}")
    exit(1)

# Test 4: PostgreSQL Connection
print(f"\n4. Testing PostgreSQL database connection...")
try:
    conn = psycopg2.connect(database_url)
    print(f"   ✓ PostgreSQL Connection Successful!")
    
    # Test query
    cursor = conn.cursor()
    cursor.execute("SELECT version();")
    version = cursor.fetchone()[0]
    print(f"   ✓ Database Version: {version[:50]}...")
    
    cursor.close()
    conn.close()
    
except psycopg2.OperationalError as e:
    print(f"   ❌ PostgreSQL Connection FAILED: {e}")
    print("\n   DIAGNOSIS:")
    print("   - Network works but authentication/database access failed")
    print("   - Possible causes:")
    print("     • Wrong username/password in DATABASE_URL")
    print("     • Database doesn't exist")
    print("     • IP not whitelisted in Supabase")
    exit(1)
except Exception as e:
    print(f"   ❌ Unexpected ERROR: {e}")
    exit(1)

# Test 5: Django Connection
print(f"\n5. Testing Django ORM connection...")
try:
    os.environ['DEBUG'] = 'False'
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
    import django
    django.setup()
    from twitter.models import Tweet
    from news.models import NewsArticle
    
    tweet_count = Tweet.objects.count()
    news_count = NewsArticle.objects.count()
    
    print(f"   ✓ Django ORM Connection Successful!")
    print(f"   ✓ Total Tweets in database: {tweet_count}")
    print(f"   ✓ Total News Articles in database: {news_count}")
    
except Exception as e:
    print(f"   ❌ Django Connection FAILED: {e}")
    exit(1)

print("\n" + "=" * 70)
print("✅ ALL TESTS PASSED - Supabase connection is working correctly!")
print("=" * 70)
