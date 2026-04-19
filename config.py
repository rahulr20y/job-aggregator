# Job Search Configuration
# Customize these variables for your job search

# ============ PRIMARY SEARCH CRITERIA ============
# Single role or multiple roles
JOB_ROLES = ["Software Engineer", "Python Developer", "Full Stack Developer"]  # List of roles to search
# JOB_ROLE = "Software Engineer"  # OR use single role (comment out JOB_ROLES to use this)

LOCATION = "Remote"             # e.g., "Remote", "New York", "San Francisco", "Anywhere", "India"
KEYWORDS = ["Python", "Django", "Java"]  # Additional keywords to filter

# ============ SALARY PREFERENCES ============
# Currency: "USD", "INR", "EUR", "GBP", "AUD"
SALARY_CURRENCY = "INR"         # Default currency for salary
MIN_SALARY = 3000000            # Minimum salary (INR: 30 LPA = 3,000,000 | USD: 80,000)
MAX_SALARY = 0                  # Maximum salary (0 = no limit)

# Salary Conversion Rates (multiply USD salary by these to get other currencies)
# Format: "multiply USD by X to get this currency"
CURRENCY_RATES = {
    "USD": 1.0,                 # Base currency
    "INR": 83.5,                # 1 USD = 83.5 INR (₹)
    "EUR": 0.92,                # 1 USD = 0.92 EUR (€)
    "GBP": 0.79,                # 1 USD = 0.79 GBP (£)
    "AUD": 1.53,                # 1 USD = 1.53 AUD (A$)
}

# LPA Conversion Helper (Indian Rupees)
# 1 LPA = 1 Lakh Per Annum = 100,000 INR
# 30 LPA = 3,000,000 INR (3 million)

# ============ WORK PREFERENCES ============
REMOTE_PREFERENCE = False       # True for remote jobs only, False for all locations
FULL_TIME_ONLY = True           # True to include only full-time positions
WORK_TYPE = ["Full-time", "Contract"]  # Job types to include

# ============ EXPERIENCE LEVEL ============
MIN_EXPERIENCE = 0              # Years of experience (0+ Junior, 3+ Mid, 5+ Senior)
EXPERIENCE_LEVELS = ["Junior", "Mid-level", "Senior"]  # Filter by level

# ============ EMAIL NOTIFICATIONS ============
SEND_EMAIL_DIGEST = True
EMAIL_FROM = "your-email@gmail.com"
EMAIL_PASSWORD = "your-app-password"  # Use app-specific password for Gmail
EMAIL_TO = "your-email@gmail.com"
EMAIL_SUBJECT = "Daily Job Opportunities"
SEND_FREQUENCY = "daily"  # "daily", "weekly"

# ============ API KEYS (Free APIs) ============
# Get free API keys from:
# - JSearch: https://rapidapi.com/letscrape-6beMOnggqgzNg/api/jsearch
JSEARCH_API_KEY = "e37ab60a0amsh5b1d94ef64cff8ep101d03jsnab2e30fa5cae"

# GitHub doesn't require API key for job search
GITHUB_JOBS_URL = "https://jobs.github.com/positions.json"

# LinkedIn requires web scraping (we'll use Selenium approach)
USE_LINKEDIN = True             # Warning: LinkedIn blocks scrapers, use with caution

# ============ OUTPUT SETTINGS ============
OUTPUT_FORMAT = "csv"           # "csv", "json", "database"
OUTPUT_FILE = "/home/rahul/Desktop/repo/Scripts/jobs_database.csv"
DATABASE_FILE = "/home/rahul/Desktop/repo/Scripts/jobs.db"
KEEP_HISTORICAL_DATA = True     # Keep old jobs in database
DUPLICATE_CHECK = True          # Don't add duplicate job listings

# ============ SCHEDULING ============
RUN_AUTOMATICALLY = False       # Set True to run on schedule
SCHEDULE_TIME = "09:00"         # Time to run daily (24-hour format, e.g., "09:00")
TIMEZONE = "UTC"                # Your timezone for scheduling

# ============ LOGGING ============
DEBUG_MODE = True               # Set True for detailed logging
LOG_FILE = "/home/rahul/Desktop/repo/Scripts/job_search.log"
