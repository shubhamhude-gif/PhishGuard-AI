#!/usr/bin/env python3
"""
PhishGuard AI - Application Entry Point

This script starts the Flask web application.

Usage:
    python run.py

Author: PhishGuard AI Team
Date: December 2024
"""

import os
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Ensure Unicode output works on Windows consoles (cp1252)
for stream in (sys.stdout, sys.stderr):
    try:
        if stream.encoding and stream.encoding.lower() not in ("utf-8", "utf8"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

# Import Flask app (will be created in Phase 3)
try:
    from app import create_app
except ImportError:
    print("=" * 70)
    print("ERROR: Flask application not yet initialized.")
    print("=" * 70)
    print("\nThis is expected during Phase 1 (Project Setup).")
    print("\nThe Flask application will be created in Phase 3.")
    print("\nFor now, the project structure and dependencies are ready.")
    print("\nNext steps:")
    print("  1. Review the project structure")
    print("  2. Install dependencies: pip install -r requirements.txt")
    print("  3. Wait for Phase 2 (Data Preparation) and Phase 3 (Backend Development)")
    print("=" * 70)
    sys.exit(0)


def main():
    """
    Main entry point for the application.
    
    This function:
    1. Creates the Flask application instance
    2. Loads configuration from config.yaml
    3. Starts the development server
    """
    
    # Create Flask app
    app = create_app()
    
    # Get configuration
    config = app.config
    host = config.get('HOST', '127.0.0.1')
    port = config.get('PORT', 5000)
    debug = config.get('DEBUG', False)
    
    print("=" * 70)
    print(f"🛡️  {config.get('APP_NAME', 'PhishGuard AI')} v{config.get('VERSION', '1.0.0')}")
    print("=" * 70)
    print(f"\n📍 Starting server at http://{host}:{port}/")
    print(f"🐛 Debug mode: {'ON' if debug else 'OFF'}")
    print(f"🗄️  Database: {config.get('DATABASE_PATH', 'phishguard.db')}")
    
    if debug:
        print("\n⚠️  WARNING: Debug mode is enabled. Do not use in production!")
    
    print("\n✅ Press CTRL+C to stop the server\n")
    print("=" * 70)
    
    # Start the Flask development server
    try:
        app.run(
            host=host,
            port=port,
            debug=debug,
            threaded=True  # Enable multi-threading
        )
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down gracefully...")
    except Exception as e:
        print(f"\n❌ Error starting application: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
