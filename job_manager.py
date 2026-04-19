"""
Job Database Manager
View, filter, and manage your job database
"""

import sqlite3
import sys
from tabulate import tabulate
from config import DATABASE_FILE
from datetime import datetime, timedelta

class JobManager:
    """Manage job database"""
    
    def __init__(self):
        self.db = DATABASE_FILE
    
    def get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db)
    
    def view_unapplied_jobs(self, limit=20, remote_only=False, min_salary=0):
        """View unapplied jobs"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            query = "SELECT id, title, company, location, salary_min, source, is_remote, posted_date FROM jobs WHERE applied = 0"
            params = []
            
            if remote_only:
                query += " AND is_remote = 1"
            
            if min_salary > 0:
                query += " AND salary_min >= ?"
                params.append(min_salary)
            
            query += " ORDER BY posted_date DESC LIMIT ?"
            params.append(limit)
            
            cursor.execute(query, params)
            rows = cursor.fetchall()
            conn.close()
            
            if not rows:
                print("❌ No unapplied jobs found")
                return
            
            headers = ["ID", "Title", "Company", "Location", "Salary", "Source", "Remote", "Posted"]
            print(f"\n📋 Unapplied Jobs ({len(rows)} found)\n")
            print(tabulate(rows, headers=headers, tablefmt="grid"))
        
        except Exception as e:
            print(f"Error: {e}")
    
    def view_applied_jobs(self, limit=50):
        """View applied jobs"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            query = """
                SELECT id, title, company, location, source, posted_date 
                FROM jobs 
                WHERE applied = 1 
                ORDER BY posted_date DESC 
                LIMIT ?
            """
            
            cursor.execute(query, (limit,))
            rows = cursor.fetchall()
            conn.close()
            
            if not rows:
                print("❌ No applied jobs found")
                return
            
            headers = ["ID", "Title", "Company", "Location", "Source", "Posted"]
            print(f"\n✅ Applied Jobs ({len(rows)} found)\n")
            print(tabulate(rows, headers=headers, tablefmt="grid"))
        
        except Exception as e:
            print(f"Error: {e}")
    
    def mark_as_applied(self, job_id):
        """Mark job as applied"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute("UPDATE jobs SET applied = 1 WHERE id = ?", (job_id,))
            conn.commit()
            
            if cursor.rowcount > 0:
                print(f"✅ Job #{job_id} marked as applied")
            else:
                print(f"❌ Job #{job_id} not found")
            
            conn.close()
        
        except Exception as e:
            print(f"Error: {e}")
    
    def view_job_details(self, job_id):
        """View full details of a job"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT title, company, location, salary_min, salary_max, 
                       employment_type, description, url, source, posted_date, is_remote
                FROM jobs 
                WHERE id = ?
            """, (job_id,))
            
            row = cursor.fetchone()
            conn.close()
            
            if not row:
                print(f"❌ Job #{job_id} not found")
                return
            
            print(f"\n{'='*80}")
            print(f"📄 Job Details (ID: {job_id})")
            print(f"{'='*80}\n")
            
            title, company, location, sal_min, sal_max, emp_type, desc, url, source, posted, is_remote = row
            
            print(f"Title: {title}")
            print(f"Company: {company}")
            print(f"Location: {location} {'🏠 (Remote)' if is_remote else ''}")
            print(f"Employment Type: {emp_type}")
            
            if sal_min and sal_min > 0:
                print(f"Salary: ${sal_min:,} - ${sal_max:,}" if sal_max and sal_max > 0 else f"Salary: ${sal_min:,}+")
            
            print(f"Source: {source}")
            print(f"Posted: {posted}")
            print(f"\nDescription:\n{desc[:500]}...")
            print(f"\nApply: {url}")
            print(f"\n{'='*80}\n")
        
        except Exception as e:
            print(f"Error: {e}")
    
    def get_statistics(self):
        """Get database statistics"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Total jobs
            cursor.execute("SELECT COUNT(*) FROM jobs")
            total = cursor.fetchone()[0]
            
            # Applied
            cursor.execute("SELECT COUNT(*) FROM jobs WHERE applied = 1")
            applied = cursor.fetchone()[0]
            
            # Remote
            cursor.execute("SELECT COUNT(*) FROM jobs WHERE is_remote = 1")
            remote = cursor.fetchone()[0]
            
            # By source
            cursor.execute("SELECT source, COUNT(*) FROM jobs GROUP BY source ORDER BY COUNT(*) DESC")
            by_source = cursor.fetchall()
            
            # Salary stats
            cursor.execute("""
                SELECT 
                    MIN(salary_min) as min_salary,
                    MAX(salary_max) as max_salary,
                    AVG(salary_min) as avg_salary
                FROM jobs 
                WHERE salary_min > 0 AND salary_max > 0
            """)
            salary_stats = cursor.fetchone()
            
            conn.close()
            
            print(f"\n{'='*60}")
            print(f"📊 Job Database Statistics")
            print(f"{'='*60}\n")
            
            print(f"Total Jobs: {total}")
            print(f"Applied: {applied}")
            print(f"Remaining: {total - applied}")
            print(f"Remote Jobs: {remote} ({remote/total*100:.1f}% if total > 0 else 0)")
            
            print(f"\n📍 Jobs by Source:")
            for source, count in by_source:
                print(f"   - {source}: {count}")
            
            if salary_stats[0]:
                print(f"\n💰 Salary Range:")
                print(f"   - Minimum: ${salary_stats[0]:,.0f}")
                print(f"   - Maximum: ${salary_stats[1]:,.0f}")
                print(f"   - Average: ${salary_stats[2]:,.0f}")
            
            print(f"\n{'='*60}\n")
        
        except Exception as e:
            print(f"Error: {e}")
    
    def search_jobs(self, keyword, search_in="all"):
        """Search jobs by keyword"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            if search_in == "title":
                query = "SELECT id, title, company, location, salary_min, source FROM jobs WHERE title LIKE ? AND applied = 0"
            elif search_in == "company":
                query = "SELECT id, title, company, location, salary_min, source FROM jobs WHERE company LIKE ? AND applied = 0"
            else:  # all
                query = """
                    SELECT id, title, company, location, salary_min, source 
                    FROM jobs 
                    WHERE (title LIKE ? OR company LIKE ? OR description LIKE ?) AND applied = 0
                """
                keyword = f"%{keyword}%"
                cursor.execute(query, (keyword, keyword, keyword))
                rows = cursor.fetchall()
            
            if search_in in ["title", "company"]:
                cursor.execute(query, (f"%{keyword}%",))
                rows = cursor.fetchall()
            
            conn.close()
            
            if not rows:
                print(f"❌ No jobs found for '{keyword}'")
                return
            
            headers = ["ID", "Title", "Company", "Location", "Salary", "Source"]
            print(f"\n🔍 Search Results for '{keyword}' ({len(rows)} found)\n")
            print(tabulate(rows, headers=headers, tablefmt="grid"))
        
        except Exception as e:
            print(f"Error: {e}")

def print_help():
    """Print help message"""
    help_text = """
    📋 Job Database Manager

    Usage: python job_manager.py [COMMAND] [OPTIONS]

    Commands:
        view-unapplied      View unapplied jobs
            --limit N       Show N jobs (default: 20)
            --remote-only   Show only remote jobs
            --min-salary N  Show jobs with min salary >= N
        
        view-applied        View applied jobs
            --limit N       Show N jobs (default: 50)
        
        details ID          Show full details of job ID
        
        mark-applied ID     Mark job as applied
        
        stats               Show database statistics
        
        search KEYWORD      Search jobs by keyword
            --in title      Search in title only
            --in company    Search in company only
        
        help                Show this help message

    Examples:
        python job_manager.py view-unapplied --limit 10 --remote-only
        python job_manager.py details 5
        python job_manager.py mark-applied 5
        python job_manager.py stats
        python job_manager.py search "Python" --in title
    """
    print(help_text)

def main():
    """Main execution"""
    manager = JobManager()
    
    if len(sys.argv) < 2:
        print_help()
        return
    
    command = sys.argv[1].lower()
    
    if command == "view-unapplied":
        limit = 20
        remote_only = False
        min_salary = 0
        
        for i, arg in enumerate(sys.argv[2:]):
            if arg == "--limit" and i + 1 < len(sys.argv[2:]):
                limit = int(sys.argv[i + 3])
            elif arg == "--remote-only":
                remote_only = True
            elif arg == "--min-salary" and i + 1 < len(sys.argv[2:]):
                min_salary = int(sys.argv[i + 3])
        
        manager.view_unapplied_jobs(limit=limit, remote_only=remote_only, min_salary=min_salary)
    
    elif command == "view-applied":
        limit = 50
        if len(sys.argv) > 3 and sys.argv[2] == "--limit":
            limit = int(sys.argv[3])
        manager.view_applied_jobs(limit=limit)
    
    elif command == "details" and len(sys.argv) > 2:
        manager.view_job_details(int(sys.argv[2]))
    
    elif command == "mark-applied" and len(sys.argv) > 2:
        manager.mark_as_applied(int(sys.argv[2]))
    
    elif command == "stats":
        manager.get_statistics()
    
    elif command == "search" and len(sys.argv) > 2:
        keyword = sys.argv[2]
        search_in = "all"
        if "--in" in sys.argv:
            idx = sys.argv.index("--in")
            if idx + 1 < len(sys.argv):
                search_in = sys.argv[idx + 1]
        manager.search_jobs(keyword, search_in)
    
    elif command == "help":
        print_help()
    
    else:
        print("❌ Unknown command")
        print_help()

if __name__ == "__main__":
    main()
