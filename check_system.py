#!/usr/bin/env python3
"""
System Check & Validation Script
Verifies all components are working correctly
"""

import sys
import os
import importlib
from pathlib import Path

def check_mark(passed):
    """Return check or cross mark"""
    return "✅" if passed else "❌"

def print_section(title):
    """Print formatted section"""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")

def check_python_version():
    """Check Python version"""
    print_section("🐍 Python Version Check")
    
    version = sys.version_info
    passed = version.major >= 3 and version.minor >= 7
    
    print(f"{check_mark(passed)} Python {version.major}.{version.minor}.{version.micro}")
    
    if not passed:
        print("   ⚠️  Need Python 3.7 or higher")
    
    return passed

def check_dependencies():
    """Check if all dependencies are installed"""
    print_section("📦 Dependency Check")
    
    dependencies = {
        'requests': 'HTTP requests',
        'schedule': 'Job scheduling',
        'tabulate': 'Table formatting',
        'dotenv': 'Environment variables',
        'sqlite3': 'Database (built-in)',
    }
    
    all_ok = True
    
    for package, description in dependencies.items():
        try:
            if package == 'sqlite3':
                __import__(package)
            else:
                importlib.import_module(package)
            print(f"{check_mark(True)} {package:15} - {description}")
        except ImportError:
            print(f"{check_mark(False)} {package:15} - {description} (MISSING)")
            all_ok = False
    
    if not all_ok:
        print("\n💡 Tip: Install missing packages with:")
        print("   pip install -r requirements.txt")
    
    return all_ok

def check_files():
    """Check if all required files exist"""
    print_section("📁 File Check")
    
    required_files = {
        'config.py': 'Configuration',
        'job_aggregator.py': 'Job fetcher',
        'job_manager.py': 'Database manager',
        'scheduler.py': 'Scheduler',
        'requirements.txt': 'Dependencies',
        'README.md': 'Documentation',
    }
    
    all_ok = True
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    for filename, description in required_files.items():
        filepath = os.path.join(script_dir, filename)
        exists = os.path.isfile(filepath)
        print(f"{check_mark(exists)} {filename:20} - {description}")
        if not exists:
            all_ok = False
    
    return all_ok

def check_config():
    """Check if config is set up"""
    print_section("⚙️  Configuration Check")
    
    try:
        import config
        
        print(f"{check_mark(True)} config.py loaded successfully")
        print(f"\nCurrent Configuration:")
        print(f"  Job Role: {config.JOB_ROLE}")
        print(f"  Location: {config.LOCATION}")
        print(f"  Keywords: {', '.join(config.KEYWORDS)}")
        print(f"  Min Salary: ${config.MIN_SALARY:,}" if config.MIN_SALARY > 0 else "  Min Salary: Not set")
        print(f"  Remote Only: {config.REMOTE_PREFERENCE}")
        print(f"  Full-time Only: {config.FULL_TIME_ONLY}")
        print(f"  Email Notifications: {config.SEND_EMAIL_DIGEST}")
        
        if config.JSEARCH_API_KEY == "your-jsearch-api-key":
            print(f"\n  ⚠️  JSearch API Key: Not configured")
            print(f"     → Get key at: https://rapidapi.com/letscrape-6beMOnggqgzNg/api/jsearch")
            print(f"     → Update in config.py: JSEARCH_API_KEY = '...'")
        else:
            print(f"\n  ✅ JSearch API Key: Configured")
        
        return True
    
    except Exception as e:
        print(f"{check_mark(False)} Error loading config.py: {e}")
        return False

def check_database():
    """Check database status"""
    print_section("💾 Database Check")
    
    try:
        import config
        import sqlite3
        
        db_file = config.DATABASE_FILE
        
        if os.path.isfile(db_file):
            conn = sqlite3.connect(db_file)
            cursor = conn.cursor()
            
            # Check if jobs table exists
            cursor.execute("""
                SELECT name FROM sqlite_master 
                WHERE type='table' AND name='jobs'
            """)
            
            if cursor.fetchone():
                cursor.execute("SELECT COUNT(*) FROM jobs")
                count = cursor.fetchone()[0]
                print(f"{check_mark(True)} Database exists")
                print(f"   Jobs in database: {count}")
                
                cursor.execute("SELECT COUNT(*) FROM jobs WHERE applied = 1")
                applied = cursor.fetchone()[0]
                print(f"   Jobs applied to: {applied}")
                print(f"   Jobs remaining: {count - applied}")
                
                conn.close()
                return True
        else:
            print(f"{check_mark(True)} Database: Not created yet (will be created on first run)")
            return True
    
    except Exception as e:
        print(f"{check_mark(False)} Database error: {e}")
        return False

def check_permissions():
    """Check file permissions"""
    print_section("🔐 Permission Check")
    
    try:
        import config
        
        # Check if can write to output directory
        output_dir = os.path.dirname(config.OUTPUT_FILE)
        if not output_dir:
            output_dir = '.'
        
        test_file = os.path.join(output_dir, '.test_write')
        
        try:
            with open(test_file, 'w') as f:
                f.write('test')
            os.remove(test_file)
            print(f"{check_mark(True)} Can write to output directory")
        except:
            print(f"{check_mark(False)} Cannot write to output directory: {output_dir}")
            return False
        
        # Check log file
        log_dir = os.path.dirname(config.LOG_FILE)
        if log_dir and not os.path.isdir(log_dir):
            os.makedirs(log_dir, exist_ok=True)
            print(f"{check_mark(True)} Created log directory")
        
        return True
    
    except Exception as e:
        print(f"{check_mark(False)} Permission error: {e}")
        return False

def check_internet():
    """Check internet connectivity"""
    print_section("🌐 Internet Check")
    
    try:
        import requests
        
        response = requests.get('https://api.github.com', timeout=5)
        if response.status_code == 200:
            print(f"{check_mark(True)} Internet connection: OK")
            return True
    except:
        print(f"{check_mark(False)} Internet connection: Failed")
        print("   ⚠️  You need internet to fetch jobs")
        return False

def suggest_next_steps(checks):
    """Suggest next steps based on checks"""
    print_section("📋 Recommended Next Steps")
    
    if all(checks.values()):
        print("""
✅ All checks passed! You're ready to go!

Next steps:
  1. Run your first job search:
     $ python job_aggregator.py
  
  2. View the results:
     $ python job_manager.py view-unapplied --limit 10
  
  3. Or run the interactive setup:
     $ python setup.py
        """)
    else:
        print("""
⚠️  Some checks failed. Here's what to do:

If dependencies are missing:
  $ pip install -r requirements.txt

If config is missing:
  1. Edit config.py with your preferences
  2. Save and run: python job_aggregator.py

If API key is missing:
  1. Get JSearch API key (free):
     https://rapidapi.com/letscrape-6beMOnggqgzNg/api/jsearch
  2. Update config.py: JSEARCH_API_KEY = "..."

If no internet:
  1. Check your connection
  2. Try again

For more help:
  $ python examples.py
  cat README.md
        """)

def main():
    """Run all checks"""
    print("\n" + "="*60)
    print("  🔍 JOB SEARCH SYSTEM - HEALTH CHECK")
    print("="*60 + "\n")
    
    checks = {}
    
    # Run checks
    checks['Python Version'] = check_python_version()
    checks['Dependencies'] = check_dependencies()
    checks['Files'] = check_files()
    checks['Configuration'] = check_config()
    checks['Database'] = check_database()
    checks['Permissions'] = check_permissions()
    checks['Internet'] = check_internet()
    
    # Summary
    print_section("📊 Summary")
    
    passed = sum(checks.values())
    total = len(checks)
    
    print(f"Checks passed: {passed}/{total}\n")
    
    for check_name, result in checks.items():
        print(f"  {check_mark(result)} {check_name}")
    
    # Suggest next steps
    suggest_next_steps(checks)
    
    return all(checks.values())

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
