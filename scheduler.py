"""
Scheduler Script
Runs the job search automatically at specified intervals
"""

import schedule
import time
import subprocess
import sys
from datetime import datetime
from config import SCHEDULE_TIME, RUN_AUTOMATICALLY, LOG_FILE

def run_job_search():
    """Execute the job search script"""
    print(f"\n{'='*60}")
    print(f"Running job search at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}\n")
    
    try:
        result = subprocess.run(
            [sys.executable, 'job_aggregator.py'],
            capture_output=False,
            timeout=300  # 5 minute timeout
        )
        
        if result.returncode == 0:
            print(f"\n✅ Job search completed successfully")
        else:
            print(f"\n❌ Job search failed with return code {result.returncode}")
    
    except subprocess.TimeoutExpired:
        print(f"\n⏱️  Job search timed out after 5 minutes")
    except Exception as e:
        print(f"\n❌ Error running job search: {e}")

def schedule_job_search():
    """Schedule the job search to run at specified time"""
    if not RUN_AUTOMATICALLY:
        print("Automatic scheduling disabled. Run job_aggregator.py manually.")
        return
    
    print(f"Scheduling job search to run daily at {SCHEDULE_TIME}")
    schedule.every().day.at(SCHEDULE_TIME).do(run_job_search)
    
    print("Scheduler started. Press Ctrl+C to stop.\n")
    
    try:
        while True:
            schedule.run_pending()
            time.sleep(60)  # Check every minute
    except KeyboardInterrupt:
        print("\n\nScheduler stopped.")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--run-once":
        # Run once
        run_job_search()
    else:
        # Run scheduler
        schedule_job_search()
