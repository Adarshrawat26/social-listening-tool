"""
Backup SQLite data before migration
Run this FIRST while DEBUG=True in .env
"""
import subprocess
import os

print("=" * 60)
print("💾 BACKING UP SQLITE DATABASE")
print("=" * 60)

# Make sure we're using SQLite
if os.environ.get('DEBUG', 'True') != 'True':
    print("\n⚠️  WARNING: DEBUG is set to False in .env")
    print("   This script needs DEBUG=True to backup SQLite")
    print("\n💡 Temporarily setting DEBUG=True for backup...")
    os.environ['DEBUG'] = 'True'

backup_file = "backup_sqlite.json"

print(f"\n📦 Creating backup: {backup_file}")

try:
    # Run dumpdata command
    result = subprocess.run(
        ["python", "manage.py", "dumpdata", 
         "--natural-foreign", "--natural-primary",
         "--exclude", "contenttypes", "--exclude", "auth.permission",
         "--exclude", "admin.logentry", "--exclude", "sessions.session",
         "-o", backup_file],
        capture_output=True,
        text=True
    )
    
    if result.returncode != 0:
        print(f"\n❌ Backup failed: {result.stderr}")
        exit(1)
    
    # Check file size
    size_mb = os.path.getsize(backup_file) / (1024 * 1024)
    print(f"✅ Backup created successfully!")
    print(f"   File: {backup_file}")
    print(f"   Size: {size_mb:.2f} MB")
    
    print("\n✅ SQLite backup complete!")
    print("\n📋 Next steps:")
    print("   1. Set DEBUG=False in .env file")
    print("   2. Run: conda run -n social_env python migrate_schema_only.py")
    
except Exception as e:
    print(f"\n❌ Error: {str(e)}")
    exit(1)
