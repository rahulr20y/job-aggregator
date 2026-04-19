#!/usr/bin/env python3
"""
Quick Start Guide with Examples
Shows common workflows and commands
"""

def print_section(title):
    """Print formatted section"""
    print(f"\n{'='*70}")
    print(f"  {title}")
    print(f"{'='*70}\n")

def show_quick_start():
    """Show quick start guide"""
    print_section("⚡ QUICK START (5 minutes)")
    
    print("""
1. INSTALL DEPENDENCIES:
   $ pip install -r requirements.txt

2. CONFIGURE YOUR SEARCH:
   Edit config.py and set:
   - JOB_ROLE = "Your Job Title"
   - LOCATION = "Your Location"
   - MIN_SALARY = your minimum salary
   - KEYWORDS = ["skill1", "skill2", "skill3"]

3. RUN A SEARCH:
   $ python job_aggregator.py

4. VIEW RESULTS:
   $ python job_manager.py view-unapplied --limit 10

5. SCHEDULE (OPTIONAL):
   Enable in config.py: RUN_AUTOMATICALLY = True
   $ python scheduler.py
    """)

def show_examples():
    """Show example configurations"""
    print_section("💼 EXAMPLE CONFIGURATIONS")
    
    examples = {
        "Python Developer": """
# In config.py:
JOB_ROLE = "Python Developer"
KEYWORDS = ["Python", "Django", "REST API", "PostgreSQL"]
LOCATION = "Remote"
MIN_SALARY = 90000
REMOTE_PREFERENCE = True
        """,
        
        "Data Scientist": """
# In config.py:
JOB_ROLE = "Data Scientist"
KEYWORDS = ["Python", "Machine Learning", "TensorFlow", "SQL"]
LOCATION = "San Francisco"
MIN_SALARY = 120000
REMOTE_PREFERENCE = False
        """,
        
        "Full Stack Developer": """
# In config.py:
JOB_ROLE = "Full Stack Developer"
KEYWORDS = ["React", "Node.js", "MongoDB", "AWS"]
LOCATION = "Remote"
MIN_SALARY = 100000
REMOTE_PREFERENCE = True
        """,
        
        "DevOps Engineer": """
# In config.py:
JOB_ROLE = "DevOps Engineer"
KEYWORDS = ["Kubernetes", "Docker", "AWS", "Terraform"]
LOCATION = "Remote"
MIN_SALARY = 110000
REMOTE_PREFERENCE = True
        """
    }
    
    for role, config in examples.items():
        print(f"\n📋 {role}:")
        print(config)

def show_common_workflows():
    """Show common workflows"""
    print_section("🔄 COMMON WORKFLOWS")
    
    workflows = {
        "Find new remote jobs": """
$ python job_aggregator.py
$ python job_manager.py view-unapplied --remote-only --limit 20
        """,
        
        "Find high-paying jobs": """
# In config.py: MIN_SALARY = 150000
$ python job_aggregator.py
$ python job_manager.py view-unapplied --min-salary 150000
        """,
        
        "Search for specific skills": """
# In config.py: KEYWORDS = ["React", "TypeScript"]
$ python job_aggregator.py
$ python job_manager.py search "React" --in title
        """,
        
        "Track your applications": """
# After applying to job ID 5:
$ python job_manager.py mark-applied 5

# See all your applications:
$ python job_manager.py view-applied

# See remaining opportunities:
$ python job_manager.py view-unapplied
        """,
        
        "Monitor market trends": """
# Get database statistics:
$ python job_manager.py stats

# Shows salary ranges, job sources, remote %, etc.
        """,
        
        "Run searches daily": """
# In config.py:
RUN_AUTOMATICALLY = True
SCHEDULE_TIME = "09:00"

# Run scheduler:
$ python scheduler.py

# Scheduler will run daily at 9 AM automatically
        """
    }
    
    for workflow, commands in workflows.items():
        print(f"\n{workflow}:")
        print(commands)

def show_database_commands():
    """Show database management commands"""
    print_section("📊 DATABASE MANAGEMENT COMMANDS")
    
    print("""
# View unapplied jobs (top 20):
$ python job_manager.py view-unapplied

# View unapplied remote jobs only:
$ python job_manager.py view-unapplied --remote-only

# View high-paying jobs (min $120k):
$ python job_manager.py view-unapplied --min-salary 120000

# View full job details:
$ python job_manager.py details 5

# Mark job as applied:
$ python job_manager.py mark-applied 5

# View your applications:
$ python job_manager.py view-applied

# Search for jobs by keyword:
$ python job_manager.py search "Python"

# Search only in job titles:
$ python job_manager.py search "Senior" --in title

# Search only in companies:
$ python job_manager.py search "Google" --in company

# View statistics:
$ python job_manager.py stats

# See all commands:
$ python job_manager.py help
    """)

def show_email_setup():
    """Show email setup instructions"""
    print_section("📧 EMAIL NOTIFICATIONS SETUP")
    
    print("""
STEP 1: Enable 2-Factor Authentication on Gmail
   1. Go to https://myaccount.google.com/security
   2. Enable 2-Step Verification if not already done

STEP 2: Create Gmail App Password
   1. Go to https://myaccount.google.com/apppasswords
   2. Select 'Mail' and 'Windows Computer'
   3. Google generates a 16-character password
   4. Copy the password

STEP 3: Update config.py
   SEND_EMAIL_DIGEST = True
   EMAIL_FROM = "your-email@gmail.com"
   EMAIL_PASSWORD = "xxxx xxxx xxxx xxxx"  # 16-char password
   EMAIL_TO = "your-email@gmail.com"
   SEND_FREQUENCY = "daily"  # or "weekly"

STEP 4: Run the script
   $ python job_aggregator.py
   
   If jobs are found, you'll receive an email!

TROUBLESHOOTING:
   ❌ "Email authentication failed"
      → Use app password, not your Gmail password
      → Make sure 2FA is enabled
   
   ❌ "Email sent but not received"
      → Check spam/promotions folder
      → Verify EMAIL_TO address is correct
    """)

def show_api_setup():
    """Show API setup instructions"""
    print_section("🔑 API SETUP INSTRUCTIONS")
    
    print("""
JSEARCH API (Recommended)
   ✅ Supports: Indeed, LinkedIn, 1000+ job sites
   ✅ Free tier: 1000 requests/month
   
   Setup:
   1. Go to https://rapidapi.com/letscrape-6beMOnggqgzNg/api/jsearch
   2. Click "Sign Up" (free)
   3. Go to your dashboard
   4. Copy your API Key
   5. Paste in config.py:
      JSEARCH_API_KEY = "your-api-key"
   
   Usage:
   $ python job_aggregator.py
   
   Limits:
   - Free: 1000 requests/month
   - Paid plans available for more

GITHUB JOBS API
   ✅ No API key needed!
   ✅ Good for tech jobs
   ✅ Updated daily
   
   Already configured, just use it!
   $ python job_aggregator.py

MULTIPLE APIs
   The script automatically searches:
   1. JSearch (if key configured)
   2. GitHub Jobs (always)
   3. Other job boards (if configured)
   
   More APIs = More jobs found!
    """)

def show_scheduling():
    """Show scheduling instructions"""
    print_section("⏰ SCHEDULING AUTOMATED SEARCHES")
    
    print("""
OPTION 1: Built-in Scheduler (All Platforms)
   1. Edit config.py:
      RUN_AUTOMATICALLY = True
      SCHEDULE_TIME = "09:00"  # 9 AM daily
   
   2. Run scheduler:
      $ python scheduler.py
   
   3. Keeps running in background
   4. Press Ctrl+C to stop

OPTION 2: Linux/Mac Cron
   1. Open crontab:
      $ crontab -e
   
   2. Add this line:
      0 9 * * * cd /path/to/Scripts && python job_aggregator.py
   
   3. Runs daily at 9 AM automatically
   
   4. To disable:
      $ crontab -r

OPTION 3: Windows Task Scheduler
   1. Open Task Scheduler
   2. Create Basic Task
   3. Name: "Daily Job Search"
   4. Trigger: Daily at 9:00 AM
   5. Action: Start a program
      - Program: python.exe
      - Arguments: job_aggregator.py
      - Start in: C:\\path\\to\\Scripts
   6. Click OK

CHECKING SCHEDULED RUNS:
   $ tail -f job_search.log  # View live logs
   
   Logs show:
   - When searches ran
   - How many jobs found
   - Any errors
    """)

def show_performance_tips():
    """Show performance optimization tips"""
    print_section("⚡ PERFORMANCE TIPS")
    
    print("""
OPTIMIZE API USAGE:
   • Disable unused APIs in config.py
   • Set realistic MIN_SALARY (skips low matches)
   • Use specific KEYWORDS (fewer false matches)
   • Limit SCHEDULE frequency (daily is good)

OPTIMIZE DATABASE:
   • Keep DUPLICATE_CHECK = True (avoids duplicates)
   • Archive old jobs periodically
   • Mark applied jobs regularly
   • Use --limit with view commands

OPTIMIZE EMAIL:
   • Don't send too frequently (once daily recommended)
   • Set realistic job criteria (fewer emails)
   • Keep EMAIL_TO list small

ESTIMATED PERFORMANCE:
   • Script runtime: 15-30 seconds
   • Jobs per search: 20-100 (depends on keywords)
   • Database size: ~50 KB per 1000 jobs
   • Monthly API calls: 100-500 (depends on frequency)

API USAGE ESTIMATES:
   • Daily searches: ~30 calls/month
   • Weekly searches: ~8 calls/month
   • Free tier: 1000 calls/month ✅
    """)

def show_troubleshooting():
    """Show troubleshooting tips"""
    print_section("🔧 TROUBLESHOOTING")
    
    print("""
PROBLEM: Script won't run
   ❌ "Python not found"
       → Install Python 3.7+
       → Run: python --version
   
   ❌ "No module named 'requests'"
       → Run: pip install -r requirements.txt
       → Check Python path

PROBLEM: No jobs found
   ✅ Check config.py:
      - JOB_ROLE matches your target
      - LOCATION is valid
      - KEYWORDS are relevant
      - MIN_SALARY isn't too high
   
   ✅ Check API keys:
      - JSEARCH_API_KEY is valid
      - GitHub Jobs API is free (no key needed)
   
   ✅ Check logs:
      - Run with DEBUG_MODE = True
      - Check job_search.log

PROBLEM: Jobs not saving
   ✅ Check permissions:
      - OUTPUT_FILE is writable
      - DATABASE_FILE directory exists
   
   ✅ Check disk space:
      - Ensure disk isn't full
      - Try different OUTPUT_FORMAT

PROBLEM: Email not sending
   ✅ Check Gmail setup:
      - 2FA enabled: https://myaccount.google.com/security
      - App password created (not regular password)
   
   ✅ Verify config.py:
      - SEND_EMAIL_DIGEST = True
      - EMAIL_FROM and EMAIL_PASSWORD correct
   
   ✅ Check firewall:
      - Allow Python outbound SMTP (port 465)

PROBLEM: Duplicate jobs in database
   ✅ Enable duplicate detection:
      DUPLICATE_CHECK = True
   
   ✅ Or clean old data:
      rm jobs.db  # Restart fresh

GETTING HELP:
   1. Check job_search.log for error details
   2. Enable DEBUG_MODE = True for more info
   3. Read README.md for detailed docs
   4. Check individual script --help:
      python job_aggregator.py --help
      python job_manager.py help
    """)

def show_advanced_usage():
    """Show advanced usage"""
    print_section("🚀 ADVANCED USAGE")
    
    print("""
MULTIPLE JOB SEARCHES (Different Roles):
   1. Create separate config files:
      - config_python.py
      - config_data_science.py
   
   2. Run each with custom config:
      export CONFIG_FILE=config_python.py
      python job_aggregator.py
   
   3. Keep separate databases:
      In each config: DATABASE_FILE = "jobs_python.db"

COMBINING RESULTS:
   # Run multiple searches:
   $ python job_aggregator.py  # Python jobs
   $ cp jobs.db jobs_python.db
   
   # Switch config and run again:
   # Edit config.py for Data Science
   $ python job_aggregator.py  # Data Science jobs
   $ cp jobs.db jobs_data.db
   
   # View combined:
   $ python job_manager.py view-unapplied

CUSTOM FILTERS:
   Edit job_aggregator.py _matches_criteria() to add:
   - Experience level filtering
   - Company name filtering
   - Industry filtering
   - Benefits/perks filtering

EXPORT DATA:
   # Export to CSV:
   OUTPUT_FORMAT = "csv"
   python job_aggregator.py
   # Check jobs_database.csv
   
   # Export to JSON:
   OUTPUT_FORMAT = "json"
   python job_aggregator.py
   # Check jobs_database.json

INTEGRATE WITH RESUME:
   # Potential future enhancement:
   # - Parse your resume
   # - Auto-match with job requirements
   # - Filter only matched jobs

INTEGRATE WITH LINKEDIN:
   # Not yet available (LinkedIn blocks scrapers)
   # Alternatives:
   # - Use LinkedIn's search alerts
   # - Export LinkedIn jobs to CSV
   # - Import into this system
    """)

def main():
    """Main menu"""
    options = {
        "1": ("⚡ Quick Start", show_quick_start),
        "2": ("💼 Example Configurations", show_examples),
        "3": ("🔄 Common Workflows", show_common_workflows),
        "4": ("📊 Database Commands", show_database_commands),
        "5": ("📧 Email Setup", show_email_setup),
        "6": ("🔑 API Setup", show_api_setup),
        "7": ("⏰ Scheduling", show_scheduling),
        "8": ("⚡ Performance Tips", show_performance_tips),
        "9": ("🔧 Troubleshooting", show_troubleshooting),
        "10": ("🚀 Advanced Usage", show_advanced_usage),
        "0": ("📖 Show All", None),
    }
    
    print_section("📚 JOB SEARCH AUTOMATION - EXAMPLES & GUIDE")
    
    print("Choose a topic:\n")
    for key, (title, _) in options.items():
        print(f"  {key}. {title}")
    
    print("\n  q. Exit\n")
    
    choice = input("Enter your choice: ").strip().lower()
    
    if choice == "q":
        return
    elif choice == "0":
        # Show all
        for key, (title, func) in list(options.items())[:-1]:
            if func:
                func()
    elif choice in options:
        func = options[choice][1]
        if func:
            func()
    else:
        print("❌ Invalid choice")
    
    input("\nPress Enter to continue...")
    main()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nGoodbye! 👋")
    except Exception as e:
        print(f"\n❌ Error: {e}")
