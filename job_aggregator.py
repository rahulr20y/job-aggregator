"""
Job Search Automation Script
Aggregates job listings from multiple portals (LinkedIn, GitHub, JSearch, etc.)
Filters based on user preferences and sends notifications
"""

import requests
import json
import csv
import sqlite3
import logging
from datetime import datetime, timedelta
from typing import List, Dict, Set
import sys
import os

# Import configuration
from config import *

# ============ SETUP LOGGING ============
logging.basicConfig(
    level=logging.DEBUG if DEBUG_MODE else logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# ============ HELPER FUNCTIONS ============
def get_job_roles():
    """Get list of job roles from config"""
    try:
        if hasattr(sys.modules['config'], 'JOB_ROLES'):
            return sys.modules['config'].JOB_ROLES
        else:
            return [sys.modules['config'].JOB_ROLE]
    except:
        return ["Software Engineer"]

def convert_salary_to_inr(amount, currency):
    """Convert salary to INR for filtering"""
    if not amount or amount <= 0:
        return 0
    
    if currency.upper() == "INR":
        return amount
    
    rate = CURRENCY_RATES.get(currency.upper(), 1.0)
    if currency.upper() == "USD":
        return amount * CURRENCY_RATES.get("INR", 83.5)
    else:
        return amount * rate * CURRENCY_RATES.get("INR", 83.5)

def format_salary(amount, currency, role=""):
    """Format salary for display"""
    if not amount or amount <= 0:
        return "Not disclosed"
    
    if currency.upper() == "INR":
        lpa = amount / 100000  # Convert to LPA
        if lpa >= 100:
            return f"₹{lpa:,.0f} LPA"
        else:
            return f"₹{amount:,.0f}"
    elif currency.upper() == "USD":
        return f"${amount:,.0f}"
    elif currency.upper() == "EUR":
        return f"€{amount:,.0f}"
    elif currency.upper() == "GBP":
        return f"£{amount:,.0f}"
    else:
        return f"{currency} {amount:,.0f}"

class JobAggregator:
    """Main class to aggregate jobs from multiple sources"""
    
    def __init__(self):
        self.all_jobs = []
        self.seen_jobs = set()  # For duplicate detection
        self.load_existing_jobs()
        logger.info("JobAggregator initialized")
    
    def load_existing_jobs(self):
        """Load existing jobs from database to avoid duplicates"""
        if not DUPLICATE_CHECK or not os.path.exists(DATABASE_FILE):
            return
        
        try:
            conn = sqlite3.connect(DATABASE_FILE)
            cursor = conn.cursor()
            cursor.execute("SELECT job_url FROM jobs")
            rows = cursor.fetchall()
            self.seen_jobs = set(row[0] for row in rows)
            conn.close()
            logger.info(f"Loaded {len(self.seen_jobs)} existing jobs from database")
        except Exception as e:
            logger.warning(f"Could not load existing jobs: {e}")
    
    # ============ JSEARCH API ============
    def fetch_from_jsearch(self, role=None) -> List[Dict]:
        """Fetch jobs from JSearch API (RapidAPI)"""
        if not role:
            role = get_job_roles()[0]
        
        logger.info(f"Fetching from JSearch API for: {role}")
        
        if not JSEARCH_API_KEY or JSEARCH_API_KEY == "your-jsearch-api-key":
            logger.warning("JSearch API key not configured")
            return []
        
        url = "https://jsearch.p.rapidapi.com/search"
        
        headers = {
            "x-rapidapi-key": JSEARCH_API_KEY,
            "x-rapidapi-host": "jsearch.p.rapidapi.com",
            "Content-Type": "application/json"
        }
        
        # Build query - format: "job title keywords location"
        query_parts = [role]
        if KEYWORDS:
            query_parts.extend(KEYWORDS)
        if LOCATION and LOCATION.lower() != "remote":
            query_parts.append(f"in {LOCATION}")
        
        params = {
            "query": " ".join(query_parts),
            "page": 1,
            "num_pages": 2,
            "date_posted": "all"  # Use 'all' instead of 'last_7_days'
        }
        
        # Add country if USA location
        if LOCATION and "usa" in LOCATION.lower() or "us" in LOCATION.lower() or LOCATION.lower() in ["remote", "anywhere"]:
            params["country"] = "US"
        
        try:
            response = requests.get(url, headers=headers, params=params, timeout=15)
            response.raise_for_status()
            data = response.json()
            
            jobs = data.get('data', [])
            processed_jobs = self._process_jsearch_jobs(jobs)
            logger.info(f"JSearch: Found {len(processed_jobs)} jobs for {role}")
            return processed_jobs
            
        except Exception as e:
            logger.error(f"JSearch API error: {e}")
            return []
    
    def _process_jsearch_jobs(self, jobs: List[Dict]) -> List[Dict]:
        """Process and filter JSearch results"""
        processed = []
        
        for job in jobs:
            # Skip if already seen
            if DUPLICATE_CHECK and job.get('job_apply_link', '') in self.seen_jobs:
                continue
            
            # Apply filters
            if not self._matches_criteria(job, 'jsearch'):
                continue
            
            # Get salary info with currency
            salary_min = job.get('job_salary_min', 0)
            salary_max = job.get('job_salary_max', 0)
            salary_currency = job.get('job_salary_currency', 'USD')
            
            # Parse salary from salary_string if min/max not available
            if not salary_min and job.get('job_salary_string'):
                try:
                    salary_str = job.get('job_salary_string', '')
                    # Extract numbers from format like "166K–203K a year" or "80,001 - 120,000"
                    import re
                    numbers = re.findall(r'\d+[,.]?\d*', salary_str.replace(',', ''))
                    if numbers:
                        salary_min = int(float(numbers[0]))
                        if 'k' in salary_str.lower():
                            salary_min *= 1000
                        if len(numbers) > 1:
                            salary_max = int(float(numbers[1]))
                            if 'k' in salary_str.lower():
                                salary_max *= 1000
                except:
                    pass
            
            processed.append({
                'title': job.get('job_title', ''),
                'company': job.get('employer_name', ''),
                'location': job.get('job_location', ''),
                'salary_min': salary_min,
                'salary_max': salary_max,
                'salary_currency': salary_currency,
                'salary_display': format_salary(salary_min, salary_currency) if salary_min else 'Not specified',
                'salary_range': f"{format_salary(salary_min, salary_currency)} - {format_salary(salary_max, salary_currency)}" if salary_max else (format_salary(salary_min, salary_currency) if salary_min else 'Not specified'),
                'employment_type': job.get('job_employment_type', ''),
                'description': job.get('job_description', ''),
                'url': job.get('job_apply_link', ''),
                'posted_date': job.get('job_posted_date', ''),
                'source': 'JSearch',
                'is_remote': job.get('job_is_remote', False) or ('remote' in job.get('job_location', '').lower()),
            })
        
        return processed
    
    # ============ GITHUB JOBS API ============
    def fetch_from_github_jobs(self, role=None) -> List[Dict]:
        """Fetch jobs from GitHub Jobs API"""
        if not role:
            role = get_job_roles()[0]
        
        logger.info(f"Fetching from GitHub Jobs for: {role}")
        
        try:
            response = requests.get(GITHUB_JOBS_URL, timeout=10)
            response.raise_for_status()
            jobs = response.json()
            
            processed_jobs = self._process_github_jobs(jobs)
            logger.info(f"GitHub Jobs: Found {len(processed_jobs)} jobs for {role}")
            return processed_jobs
            
        except Exception as e:
            logger.error(f"GitHub Jobs API error: {e}")
            return []
    
    def _process_github_jobs(self, jobs: List[Dict]) -> List[Dict]:
        """Process and filter GitHub Jobs results"""
        processed = []
        
        for job in jobs:
            # Skip if already seen
            if DUPLICATE_CHECK and job.get('url', '') in self.seen_jobs:
                continue
            
            # Apply filters
            if not self._matches_criteria(job, 'github'):
                continue
            
            processed.append({
                'title': job.get('title', ''),
                'company': job.get('company', ''),
                'location': job.get('location', ''),
                'salary_min': 0,  # GitHub doesn't provide salary
                'salary_max': 0,
                'salary_currency': 'USD',
                'employment_type': 'Full-time',
                'description': job.get('description', ''),
                'url': job.get('url', ''),
                'posted_date': job.get('created_at', ''),
                'source': 'GitHub Jobs',
                'is_remote': job.get('type', '').lower() == 'full time',
            })
        
        return processed
    
    # ============ GENERIC LINKEDIN SCRAPING (ADVANCED) ============
    def fetch_from_linkedin_search(self) -> List[Dict]:
        """
        Fetch from LinkedIn using search query
        Note: LinkedIn blocks automated scrapers. This is a template for manual alternatives.
        """
        if not USE_LINKEDIN:
            return []
        
        logger.warning("LinkedIn scraping attempted - LinkedIn blocks bots. Consider alternatives.")
        logger.info("Alternatives: Use LinkedIn API (requires approval) or manual search")
        
        # This would require Selenium or authenticated API access
        # For now, returning empty to avoid getting blocked
        return []
    
    # ============ INDEED SCRAPING (USING FREE API) ============
    def fetch_from_indeed(self, role=None) -> List[Dict]:
        """
        Fetch from Indeed API alternative sources
        """
        if not role:
            role = get_job_roles()[0]
        
        logger.info(f"Fetching from Indeed alternatives for: {role}")
        
        # Indeed has restricted API access, but we can use aggregators
        # This is a template - actual implementation would use Indeed's public data
        
        try:
            # Using a generic job aggregator that includes Indeed listings
            url = "https://api.search.jobs/jobs"
            params = {
                "title": role,
                "location": LOCATION if LOCATION.lower() != "remote" else "Remote",
                "sort_by": "date",
                "limit": 50
            }
            
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 200:
                jobs = response.json().get('jobs', [])
                processed_jobs = self._process_generic_jobs(jobs, 'Indeed')
                logger.info(f"Indeed: Found {len(processed_jobs)} jobs for {role}")
                return processed_jobs
        
        except Exception as e:
            logger.warning(f"Indeed API error: {e}")
        
        return []
    
    # ============ GENERIC PROCESSING ============
    def _process_generic_jobs(self, jobs: List[Dict], source: str) -> List[Dict]:
        """Process generic job listings"""
        processed = []
        
        for job in jobs:
            if DUPLICATE_CHECK and job.get('url', '') in self.seen_jobs:
                continue
            
            if not self._matches_criteria(job, 'generic'):
                continue
            
            processed.append({
                'title': job.get('title', ''),
                'company': job.get('company', ''),
                'location': job.get('location', ''),
                'salary_min': job.get('salary_min', 0),
                'salary_max': job.get('salary_max', 0),
                'salary_currency': 'USD',
                'employment_type': job.get('employment_type', 'Full-time'),
                'description': job.get('description', ''),
                'url': job.get('url', ''),
                'posted_date': job.get('posted_date', ''),
                'source': source,
                'is_remote': job.get('is_remote', False),
            })
        
        return processed
    
    # ============ FILTERING LOGIC ============
    def _matches_criteria(self, job: Dict, source_type: str) -> bool:
        """Check if job matches user criteria"""
        
        # Remote preference - only enforce if explicitly True
        if REMOTE_PREFERENCE:
            is_remote = self._is_remote_job(job, source_type)
            if not is_remote:
                return False
        
        # Location filter - only if specific non-remote location is set
        if LOCATION and LOCATION.lower() != "remote" and LOCATION.lower() != "anywhere":
            location = job.get('job_location', job.get('location', '')).lower()
            if LOCATION.lower() not in location:
                return False
        
        # Salary filter with currency conversion
        if MIN_SALARY > 0:
            salary_min = job.get('job_salary_min', job.get('salary_min', 0))
            
            # Try to parse from salary_string if individual fields are 0
            if not salary_min and job.get('job_salary_string'):
                try:
                    import re
                    salary_str = job.get('job_salary_string', '')
                    numbers = re.findall(r'\\d+[,.]?\\d*', salary_str.replace(',', ''))
                    if numbers:
                        salary_min = int(float(numbers[0]))
                        if 'k' in salary_str.lower():
                            salary_min *= 1000
                except:
                    pass
            
            salary_currency = job.get('job_salary_currency', job.get('salary_currency', 'USD'))
            
            if salary_min and salary_min > 0:
                # Convert to INR for comparison
                salary_inr = convert_salary_to_inr(salary_min, salary_currency)
                if salary_inr < MIN_SALARY:
                    return False
        
        if MAX_SALARY > 0:
            salary_max = job.get('job_salary_max', job.get('salary_max', float('inf')))
            salary_currency = job.get('job_salary_currency', job.get('salary_currency', 'USD'))
            
            if salary_max and salary_max > 0:
                salary_inr = convert_salary_to_inr(salary_max, salary_currency)
                if salary_inr > MAX_SALARY:
                    return False
        
        # Employment type filter
        if FULL_TIME_ONLY:
            emp_type = job.get('job_employment_type', job.get('employment_type', '')).lower()
            if 'full' not in emp_type:
                return False
        
        # Keywords filter
        title = (job.get('job_title', job.get('title', ''))).lower()
        description = (job.get('job_description', job.get('description', ''))).lower()
        
        content = f"{title} {description}"
        
        # At least one keyword should match
        if KEYWORDS:
            if not any(kw.lower() in content for kw in KEYWORDS):
                return False
        
        return True
    
    def _is_remote_job(self, job: Dict, source_type: str) -> bool:
        """Check if job is remote"""
        location = job.get('job_location', job.get('location', '')).lower()
        job_type = job.get('job_type', job.get('type', '')).lower()
        
        remote_keywords = ['remote', 'work from home', 'wfh', 'hybrid']
        
        return any(kw in location or kw in job_type for kw in remote_keywords)
    
    def fetch_all_jobs(self) -> List[Dict]:
        """Fetch jobs from all configured sources"""
        logger.info("=" * 60)
        logger.info("Starting job search aggregation...")
        
        # Support multiple roles
        roles = get_job_roles()
        
        all_jobs = []
        for role in roles:
            logger.info(f"Searching for: {role} in {LOCATION}")
            logger.info("=" * 60)
            
            # Fetch from all sources
            all_jobs.extend(self.fetch_from_jsearch(role))
            all_jobs.extend(self.fetch_from_github_jobs(role))
            all_jobs.extend(self.fetch_from_indeed(role))
        
        # Remove duplicates by URL
        unique_jobs = []
        seen_urls = set()
        
        for job in all_jobs:
            url = job.get('url', '')
            if url not in seen_urls:
                unique_jobs.append(job)
                seen_urls.add(url)
        
        self.all_jobs = unique_jobs
        logger.info(f"Total unique jobs found: {len(self.all_jobs)}")
        return self.all_jobs
    
    # ============ DATA STORAGE ============
    def save_to_csv(self):
        """Save jobs to CSV file"""
        if not self.all_jobs:
            logger.warning("No jobs to save to CSV")
            return
        
        try:
            with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f:
                fieldnames = ['title', 'company', 'location', 'salary_min', 'salary_max',
                            'employment_type', 'source', 'is_remote', 'posted_date', 'url']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                
                for job in self.all_jobs:
                    writer.writerow({k: job.get(k, '') for k in fieldnames})
            
            logger.info(f"Saved {len(self.all_jobs)} jobs to {OUTPUT_FILE}")
        
        except Exception as e:
            logger.error(f"CSV save error: {e}")
    
    def save_to_database(self):
        """Save jobs to SQLite database"""
        if not self.all_jobs:
            logger.warning("No jobs to save to database")
            return
        
        try:
            conn = sqlite3.connect(DATABASE_FILE)
            cursor = conn.cursor()
            
            # Create table if it doesn't exist
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS jobs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT,
                    company TEXT,
                    location TEXT,
                    salary_min INTEGER,
                    salary_max INTEGER,
                    salary_currency TEXT,
                    employment_type TEXT,
                    description TEXT,
                    url TEXT UNIQUE,
                    posted_date TEXT,
                    source TEXT,
                    is_remote BOOLEAN,
                    added_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    applied BOOLEAN DEFAULT 0
                )
            ''')
            
            for job in self.all_jobs:
                try:
                    cursor.execute('''
                        INSERT INTO jobs (title, company, location, salary_min, salary_max,
                                        salary_currency, employment_type, description,
                                        url, posted_date, source, is_remote)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (
                        job.get('title'),
                        job.get('company'),
                        job.get('location'),
                        job.get('salary_min', 0),
                        job.get('salary_max', 0),
                        job.get('salary_currency'),
                        job.get('employment_type'),
                        job.get('description'),
                        job.get('url'),
                        job.get('posted_date'),
                        job.get('source'),
                        job.get('is_remote', False)
                    ))
                except sqlite3.IntegrityError:
                    # Job already exists, skip
                    pass
            
            conn.commit()
            conn.close()
            logger.info(f"Saved {len(self.all_jobs)} jobs to {DATABASE_FILE}")
        
        except Exception as e:
            logger.error(f"Database save error: {e}")
    
    def save_to_json(self):
        """Save jobs to JSON file"""
        if not self.all_jobs:
            logger.warning("No jobs to save to JSON")
            return
        
        try:
            json_file = OUTPUT_FILE.replace('.csv', '.json')
            with open(json_file, 'w', encoding='utf-8') as f:
                json.dump(self.all_jobs, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Saved {len(self.all_jobs)} jobs to {json_file}")
        
        except Exception as e:
            logger.error(f"JSON save error: {e}")
    
    # ============ EMAIL NOTIFICATION ============
    def send_email_digest(self):
        """Send email digest of new jobs"""
        if not SEND_EMAIL_DIGEST or not self.all_jobs:
            return
        
        try:
            import smtplib
            from email.mime.text import MIMEText
            from email.mime.multipart import MIMEMultipart
            
            # Create email
            msg = MIMEMultipart()
            msg['From'] = EMAIL_FROM
            msg['To'] = EMAIL_TO
            msg['Subject'] = f"{EMAIL_SUBJECT} - {len(self.all_jobs)} jobs found"
            
            # Build email body
            body = f"<html><body><h2>Job Search Results - {datetime.now().strftime('%Y-%m-%d')}</h2>"
            body += f"<p>Found <b>{len(self.all_jobs)}</b> new opportunities matching your criteria:</p>"
            body += "<ul>"
            
            for job in self.all_jobs[:20]:  # Limit to 20 jobs per email
                salary_str = ""
                if job.get('salary_min', 0) > 0:
                    salary_str = f"${job['salary_min']:,} - ${job.get('salary_max', job['salary_min']):,}"
                
                remote_tag = "🏠 Remote" if job.get('is_remote') else "📍 On-site"
                
                body += f"<li>"
                body += f"<b><a href='{job['url']}'>{job['title']}</a></b><br/>"
                body += f"Company: {job['company']} | {remote_tag}<br/>"
                body += f"Location: {job['location']}"
                if salary_str:
                    body += f" | Salary: {salary_str}"
                body += f"<br/>Source: {job['source']}<br/>"
                body += f"<hr/>"
                body += "</li>"
            
            body += "</ul></body></html>"
            
            msg.attach(MIMEText(body, 'html'))
            
            # Send email
            server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
            server.login(EMAIL_FROM, EMAIL_PASSWORD)
            server.send_message(msg)
            server.quit()
            
            logger.info(f"Email digest sent to {EMAIL_TO}")
        
        except Exception as e:
            logger.error(f"Email error: {e}")
            logger.info("To enable email: Set up Gmail app password and update config.py")
    
    # ============ DISPLAY RESULTS ============
    def display_results(self):
        """Display jobs in terminal"""
        if not self.all_jobs:
            print("\n❌ No jobs found matching your criteria")
            return
        
        print(f"\n✅ Found {len(self.all_jobs)} job opportunities!\n")
        print("=" * 120)
        
        roles = get_job_roles()
        print(f"Search Criteria:")
        print(f"  Roles: {', '.join(roles)}")
        print(f"  Location: {LOCATION}")
        print(f"  Min Salary: {format_salary(MIN_SALARY, SALARY_CURRENCY)}")
        print(f"  Remote: {'Yes' if REMOTE_PREFERENCE else 'No'}")
        print("=" * 120)
        
        for i, job in enumerate(self.all_jobs[:10], 1):  # Display top 10
            salary_range = job.get('salary_range', 'Not disclosed')
            
            print(f"\n{i}. {job['title']}")
            print(f"   Company: {job['company']}")
            print(f"   Location: {job['location']} {'🏠 (Remote)' if job['is_remote'] else ''}")
            print(f"   Salary: {salary_range}")
            print(f"   Type: {job['employment_type']}")
            print(f"   Source: {job['source']}")
            print(f"   Posted: {job['posted_date']}")
            print(f"   Apply: {job['url']}")
            print("-" * 120)
        
        if len(self.all_jobs) > 10:
            print(f"\n... and {len(self.all_jobs) - 10} more jobs (see {OUTPUT_FILE})")

# ============ MAIN EXECUTION ============
def main():
    """Main execution function"""
    try:
        # Initialize aggregator
        aggregator = JobAggregator()
        
        # Fetch jobs from all sources
        jobs = aggregator.fetch_all_jobs()
        
        # Save results in all formats
        aggregator.save_to_csv()      # Save to CSV
        aggregator.save_to_json()     # Save to JSON
        aggregator.save_to_database() # Save to SQLite database
        
        # Send email if configured
        aggregator.send_email_digest()
        
        # Display results
        aggregator.display_results()
        
        logger.info("Job search completed successfully!")
        
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
