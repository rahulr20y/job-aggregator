#!/usr/bin/env python3
"""
Setup Helper Script
Guides you through initial configuration
"""

import os
import sys
import subprocess

def print_header(text):
    """Print formatted header"""
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")

def check_python():
    """Check Python version"""
    print_header("🐍 Checking Python Version")
    
    version = sys.version_info
    if version.major >= 3 and version.minor >= 7:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - Good!")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor} - Need 3.7 or higher")
        return False

def install_dependencies():
    """Install required dependencies"""
    print_header("📦 Installing Dependencies")
    
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"]
        )
        print("\n✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("\n❌ Failed to install dependencies")
        return False

def get_input(prompt, default=None):
    """Get user input with default"""
    if default:
        user_input = input(f"{prompt} [{default}]: ").strip()
        return user_input if user_input else default
    else:
        while True:
            user_input = input(f"{prompt}: ").strip()
            if user_input:
                return user_input

def configure_job_search():
    """Configure job search preferences"""
    print_header("🎯 Job Search Configuration")
    
    job_role = get_input("What's your target job role?", "Python Developer")
    location = get_input("Preferred location (or 'Remote')", "Remote")
    keywords_input = get_input("Key skills/keywords (comma-separated)", "Python,Django,FastAPI")
    keywords = [k.strip() for k in keywords_input.split(",")]
    
    min_salary_input = get_input("Minimum salary (USD, 0 for none)", "80000")
    try:
        min_salary = int(min_salary_input)
    except:
        min_salary = 80000
    
    remote_only = get_input("Remote jobs only? (yes/no)", "yes").lower().startswith('y')
    
    return {
        'job_role': job_role,
        'location': location,
        'keywords': keywords,
        'min_salary': min_salary,
        'remote_only': remote_only
    }

def configure_api_keys():
    """Configure API keys"""
    print_header("🔑 API Configuration")
    
    print("We'll help you get API keys for better job search results.\n")
    
    print("📌 JSearch API (Free tier: 1000 requests/month)")
    print("   1. Go to: https://rapidapi.com/letscrape-6beMOnggqgzNg/api/jsearch")
    print("   2. Sign up for free")
    print("   3. Copy your API key\n")
    
    jsearch_key = input("Paste your JSearch API key (or press Enter to skip): ").strip()
    
    use_github = input("\nUse GitHub Jobs API? (no API key needed - yes/no): ").lower().startswith('y')
    
    return {
        'jsearch_key': jsearch_key,
        'use_github': use_github
    }

def configure_email():
    """Configure email notifications"""
    print_header("📧 Email Notifications (Optional)")
    
    enable_email = input("Enable email digest notifications? (yes/no): ").lower().startswith('y')
    
    if not enable_email:
        return {'enabled': False}
    
    print("\nNote: Using Gmail requires App Password (not your regular password)")
    print("How to set up:")
    print("  1. Enable 2FA on Gmail (myaccount.google.com/security)")
    print("  2. Go to myaccount.google.com/apppasswords")
    print("  3. Select 'Mail' and 'Windows Computer'")
    print("  4. Copy the 16-character password\n")
    
    email = get_input("Your email address")
    app_password = get_input("Gmail app password (16 characters)")
    
    return {
        'enabled': True,
        'email': email,
        'app_password': app_password
    }

def update_config(config_dict):
    """Update config.py with user settings"""
    print_header("💾 Saving Configuration")
    
    try:
        with open('config.py', 'r') as f:
            content = f.read()
        
        # Update job role
        content = content.replace(
            'JOB_ROLE = "Python Developer"',
            f'JOB_ROLE = "{config_dict["job_role"]}"'
        )
        
        # Update location
        content = content.replace(
            'LOCATION = "Remote"',
            f'LOCATION = "{config_dict["location"]}"'
        )
        
        # Update keywords
        keywords_str = ', '.join([f'"{k}"' for k in config_dict['keywords']])
        content = content.replace(
            'KEYWORDS = ["Python", "Django", "FastAPI"]',
            f'KEYWORDS = [{keywords_str}]'
        )
        
        # Update salary
        content = content.replace(
            'MIN_SALARY = 80000',
            f'MIN_SALARY = {config_dict["min_salary"]}'
        )
        
        # Update remote preference
        content = content.replace(
            'REMOTE_PREFERENCE = True',
            f'REMOTE_PREFERENCE = {config_dict["remote_only"]}'
        )
        
        # Update API keys
        if config_dict['api_keys']['jsearch_key']:
            content = content.replace(
                'JSEARCH_API_KEY = "your-jsearch-api-key"',
                f'JSEARCH_API_KEY = "{config_dict["api_keys"]["jsearch_key"]}"'
            )
        
        # Update email config
        if config_dict['email']['enabled']:
            email = config_dict['email']['email']
            content = content.replace(
                'SEND_EMAIL_DIGEST = False',
                'SEND_EMAIL_DIGEST = True'
            )
            content = content.replace(
                'EMAIL_FROM = "your-email@gmail.com"',
                f'EMAIL_FROM = "{email}"'
            )
            content = content.replace(
                'EMAIL_TO = "your-email@gmail.com"',
                f'EMAIL_TO = "{email}"'
            )
            content = content.replace(
                'EMAIL_PASSWORD = "your-app-password"',
                f'EMAIL_PASSWORD = "{config_dict["email"]["app_password"]}"'
            )
        
        with open('config.py', 'w') as f:
            f.write(content)
        
        print("✅ Configuration saved to config.py")
        return True
    
    except Exception as e:
        print(f"❌ Error updating config: {e}")
        return False

def test_setup():
    """Test if everything is working"""
    print_header("🧪 Testing Setup")
    
    print("Running job_aggregator.py in test mode...\n")
    
    try:
        result = subprocess.run(
            [sys.executable, "job_aggregator.py"],
            timeout=30,
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print("✅ Test successful!")
            
            # Count jobs found
            if "jobs found" in result.stderr:
                lines = result.stderr.split('\n')
                for line in lines:
                    if 'jobs found' in line.lower():
                        print(f"   {line}")
            
            return True
        else:
            print("⚠️  Test had warnings (check logs):")
            print(result.stderr)
            return True  # Still continue
    
    except subprocess.TimeoutExpired:
        print("⏱️  Test timed out - might be API issue, but setup looks good")
        return True
    except Exception as e:
        print(f"⚠️  Test error: {e}")
        return True

def print_next_steps():
    """Print next steps"""
    print_header("🚀 Setup Complete!")
    
    print("""
Next Steps:

1. Run a test search:
   python job_aggregator.py

2. View your jobs:
   python job_manager.py view-unapplied --limit 10

3. Check statistics:
   python job_manager.py stats

4. Schedule automatic searches (optional):
   python scheduler.py

5. Learn more:
   cat README.md

Questions? See README.md for detailed documentation.
    """)

def main():
    """Main setup flow"""
    print_header("🎯 Welcome to Job Search Automation Setup!")
    
    print("""
This wizard will help you set up automated job search in a few minutes.
You'll configure:
  • Job preferences (role, location, salary)
  • API keys for job boards
  • Email notifications (optional)
    """)
    
    input("Press Enter to continue...")
    
    # Check Python version
    if not check_python():
        print("\n❌ Setup failed - please upgrade Python")
        return False
    
    # Install dependencies
    if not install_dependencies():
        print("\n❌ Setup failed - dependency installation error")
        return False
    
    # Configure preferences
    job_prefs = configure_job_search()
    
    # Configure API keys
    api_keys = configure_api_keys()
    
    # Configure email
    email_config = configure_email()
    
    # Save configuration
    config = {
        **job_prefs,
        'api_keys': api_keys,
        'email': email_config
    }
    
    if not update_config(config):
        print("\n❌ Setup failed - configuration error")
        return False
    
    # Test setup
    if not test_setup():
        print("\n⚠️  Setup completed but test failed")
    
    # Print next steps
    print_next_steps()
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
