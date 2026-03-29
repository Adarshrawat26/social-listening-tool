"""
Supabase PostgreSQL Migration Script
This script will:
1. Test connection to Supabase PostgreSQL
2. Backup SQLite data to JSON
3. Migrate data to Supabase
"""

import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from django.conf import settings
from django.db import connection
from django.core.management import call_command

def test_connection():
    """Test database connection"""
    print("\n" + "="*60)
    print("🔌 TESTING DATABASE CONNECTION")
    print("="*60)
    
    try:
        # Get database settings
        db_config = settings.DATABASES['default']
        print(f"\n📊 Database Configuration:")
        print(f"   Engine: {db_config.get('ENGINE')}")
        print(f"   Name: {db_config.get('NAME')}")
        print(f"   Host: {db_config.get('HOST', 'N/A')}")
        print(f"   Port: {db_config.get('PORT', 'N/A')}")
        print(f"   User: {db_config.get('USER', 'N/A')}")
        
        # Test connection
        with connection.cursor() as cursor:
            cursor.execute("SELECT version();")
            version = cursor.fetchone()
            print(f"\n✅ CONNECTION SUCCESSFUL!")
            print(f"   PostgreSQL Version: {version[0].split(',')[0]}")
        
        return True
    except Exception as e:
        print(f"\n❌ CONNECTION FAILED!")
        print(f"   Error: {str(e)}")
        print(f"\n💡 Make sure you replaced [YOUR-PASSWORD] in .env file")
        return False

def backup_sqlite_data():
    """Backup SQLite data to JSON"""
    print("\n" + "="*60)
    print("💾 BACKING UP SQLITE DATA")
    print("="*60)
    
    try:
        backup_file = 'backup_sqlite.json'
        print(f"\n📦 Creating backup: {backup_file}")
        
        # Run dumpdata command
        call_command('dumpdata', 
                     '--natural-foreign', 
                     '--natural-primary',
                     '--indent', '2',
                     '--output', backup_file,
                     'twitter', 'news', 'chatbot')
        
        # Check file size
        import os
        size_mb = os.path.getsize(backup_file) / (1024 * 1024)
        print(f"✅ Backup created: {backup_file}")
        print(f"   Size: {size_mb:.2f} MB")
        
        return True
    except Exception as e:
        print(f"❌ Backup failed: {str(e)}")
        return False

def migrate_to_supabase():
    """Migrate database schema to Supabase"""
    print("\n" + "="*60)
    print("🚀 MIGRATING TO SUPABASE")
    print("="*60)
    
    try:
        print("\n📋 Running migrations...")
        call_command('migrate', '--noinput')
        print("✅ Schema migrated successfully!")
        
        return True
    except Exception as e:
        print(f"❌ Migration failed: {str(e)}")
        return False

def load_data_to_supabase():
    """Load backed up data into Supabase"""
    print("\n" + "="*60)
    print("📥 LOADING DATA INTO SUPABASE")
    print("="*60)
    
    try:
        backup_file = 'backup_sqlite.json'
        print(f"\n📦 Loading data from: {backup_file}")
        
        call_command('loaddata', backup_file)
        
        print("✅ Data loaded successfully!")
        
        # Verify data
        from twitter.models import Tweet
        from news.models import NewsArticle
        
        print(f"\n📊 Data Verification:")
        print(f"   Tweets in Supabase: {Tweet.objects.count()}")
        print(f"   News in Supabase: {NewsArticle.objects.count()}")
        
        return True
    except Exception as e:
        print(f"❌ Data loading failed: {str(e)}")
        return False

def main():
    """Main migration process"""
    print("\n" + "="*60)
    print("🔄 SQLITE → SUPABASE MIGRATION")
    print("="*60)
    
    # Check if we're in PostgreSQL mode
    if os.environ.get('DEBUG', 'True') == 'True':
        print("\n⚠️  WARNING: DEBUG=True in .env file")
        print("   This means you're still using SQLite!")
        print("   Set DEBUG=False to use Supabase PostgreSQL")
        return
    
    print("\n📝 Steps:")
    print("   1. Test Supabase connection")
    print("   2. Backup SQLite data")
    print("   3. Migrate schema to Supabase")
    print("   4. Load data into Supabase")
    
    print("\n🚀 Starting migration...")
    
    # Step 1: Test connection
    if not test_connection():
        print("\n❌ Migration aborted due to connection failure")
        print("   Please check your .env file and replace [YOUR-PASSWORD]")
        return
    
    # Step 2: Backup SQLite data (switch to SQLite temporarily)
    print("\n📝 Switching to SQLite to backup data...")
    os.environ['DEBUG'] = 'True'
    
    # Reload Django settings
    from importlib import reload
    import socialrelevance.settings as settings_module
    reload(settings_module)
    
    if not backup_sqlite_data():
        print("\n❌ Migration aborted due to backup failure")
        return
    
    # Step 3: Switch back to PostgreSQL and migrate
    os.environ['DEBUG'] = 'False'
    reload(settings_module)
    
    if not migrate_to_supabase():
        print("\n❌ Migration aborted due to migration failure")
        return
    
    # Step 4: Load data
    if not load_data_to_supabase():
        print("\n❌ Data loading failed, but schema is migrated")
        return
    
    print("\n" + "="*60)
    print("✅ MIGRATION COMPLETED SUCCESSFULLY!")
    print("="*60)
    print("\n📊 Your data is now in Supabase PostgreSQL!")
    print("   - Host: db.lpaxjsrhrkukwyjfdtdq.supabase.co")
    print("   - Database: postgres")
    print("\n🚀 Next steps:")
    print("   1. Run: python manage.py runserver")
    print("   2. Test your dashboard")
    print("   3. All KPIs should work with Supabase data!")

if __name__ == '__main__':
    main()
