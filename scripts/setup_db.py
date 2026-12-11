#!/usr/bin/env python3
"""
PhishGuard AI - Database Setup Script

This script initializes the SQLite database and creates all required tables.

Usage:
    python scripts/setup_db.py

Author: PhishGuard AI Team
Date: December 2024
"""

import sqlite3
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


def initialize_database(db_path='phishguard.db', schema_path='scripts/schema.sql'):
    """
    Initialize the database with the schema.
    
    Args:
        db_path (str): Path to the database file
        schema_path (str): Path to the SQL schema file
    
    Returns:
        bool: True if successful, False otherwise
    """
    
    print("=" * 70)
    print("PhishGuard AI - Database Initialization")
    print("=" * 70)
    
    # Check if schema file exists
    schema_file = Path(schema_path)
    if not schema_file.exists():
        print(f"\n❌ Error: Schema file not found at {schema_path}")
        return False
    
    # Check if database already exists
    db_file = Path(db_path)
    if db_file.exists():
        response = input(f"\n⚠️  Database already exists at {db_path}. Overwrite? (y/N): ")
        if response.lower() != 'y':
            print("\n✅ Keeping existing database. Exiting.")
            return True
        else:
            db_file.unlink()
            print(f"\n🗑️  Deleted existing database: {db_path}")
    
    try:
        # Connect to database (creates file if doesn't exist)
        print(f"\n📁 Creating database: {db_path}")
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Read schema file
        print(f"📜 Reading schema: {schema_path}")
        with open(schema_file, 'r', encoding='utf-8') as f:
            schema_sql = f.read()
        
        # Execute schema
        print("⚙️  Executing schema...")
        cursor.executescript(schema_sql)
        
        # Commit changes
        conn.commit()
        
        # Verify tables were created
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        print("\n✅ Database initialized successfully!")
        print(f"\n📊 Created {len(tables)} tables:")
        for table in tables:
            print(f"   - {table[0]}")
        
        # Check views
        cursor.execute("SELECT name FROM sqlite_master WHERE type='view';")
        views = cursor.fetchall()
        
        if views:
            print(f"\n📋 Created {len(views)} views:")
            for view in views:
                print(f"   - {view[0]}")
        
        # Close connection
        conn.close()
        
        print("\n" + "=" * 70)
        print("✅ Database setup complete!")
        print("=" * 70)
        
        return True
    
    except sqlite3.Error as e:
        print(f"\n❌ Database error: {e}")
        return False
    
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        return False


def verify_database(db_path='phishguard.db'):
    """
    Verify the database was created correctly.
    
    Args:
        db_path (str): Path to the database file
    
    Returns:
        bool: True if valid, False otherwise
    """
    
    print("\n" + "=" * 70)
    print("Verifying Database")
    print("=" * 70)
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Check required tables
        required_tables = [
            'scan_history',
            'url_scan_results',
            'image_scan_results',
            'video_scan_results',
            'detection_indicators',
            'threat_reports',
            'schema_version'
        ]
        
        for table in required_tables:
            cursor.execute(f"SELECT count(*) FROM sqlite_master WHERE type='table' AND name=?;", (table,))
            count = cursor.fetchone()[0]
            
            if count == 0:
                print(f"❌ Table '{table}' not found!")
                return False
            else:
                print(f"✅ Table '{table}' exists")
        
        # Check schema version
        cursor.execute("SELECT version, description FROM schema_version;")
        version_info = cursor.fetchone()
        
        if version_info:
            print(f"\n📌 Schema Version: {version_info[0]}")
            print(f"   Description: {version_info[1]}")
        
        conn.close()
        
        print("\n✅ Database verification passed!")
        return True
    
    except sqlite3.Error as e:
        print(f"\n❌ Verification failed: {e}")
        return False


def main():
    """
    Main entry point for the script.
    """
    
    # Initialize database
    success = initialize_database()
    
    if not success:
        print("\n❌ Database initialization failed!")
        sys.exit(1)
    
    # Verify database
    verify_success = verify_database()
    
    if not verify_success:
        print("\n❌ Database verification failed!")
        sys.exit(1)
    
    print("\n✅ All checks passed! Database is ready to use.")
    print("\nNext steps:")
    print("  1. Configure your application in config.yaml")
    print("  2. Install AI models (Phase 3)")
    print("  3. Run the application: python run.py")
    print()


if __name__ == '__main__':
    main()
