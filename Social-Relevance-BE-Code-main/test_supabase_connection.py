"""
Quick test script to check Supabase connection
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
os.environ['DEBUG'] = 'False'  # Force PostgreSQL mode

django.setup()

from django.db import connection

print("🔌 Testing Supabase PostgreSQL Connection...")
print("=" * 60)

try:
    with connection.cursor() as cursor:
        cursor.execute("SELECT version();")
        version = cursor.fetchone()[0]
        
        print("✅ CONNECTION SUCCESSFUL!")
        print(f"\nPostgreSQL Version:")
        print(f"   {version.split(',')[0]}")
        
        print(f"\nConnection Details:")
        print(f"   Host: db.lpaxjsrhrkukwyjfdtdq.supabase.co")
        print(f"   Database: postgres")
        print(f"   Port: 5432")
        
        print("\n✅ Ready to migrate data!")
        print("\nNext step: Run migration script:")
        print("   conda run -n social_env python migrate_to_supabase.py")
        
except Exception as e:
    print("❌ CONNECTION FAILED!")
    print(f"\nError: {str(e)}")
    print("\n💡 Troubleshooting:")
    print("   1. Check if you replaced [YOUR-PASSWORD] in .env file")
    print("   2. Make sure your Supabase password is correct")
    print("   3. Check network connection")
    print("   4. Verify DEBUG=False in .env file")
