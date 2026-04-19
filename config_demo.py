# Demo Configuration for Testing
# Use single role for basic testing

# ============ PRIMARY SEARCH CRITERIA ============
JOB_ROLE = "Python Developer"  # Single role test
# JOB_ROLES = ["Python Developer", "Full Stack Developer"]  # Multiple roles

LOCATION = "Remote"
KEYWORDS = ["Python", "Django"]

# ============ SALARY PREFERENCES ============
SALARY_CURRENCY = "INR"         # Default currency: Indian Rupees
MIN_SALARY = 3000000            # 30 LPA = 3,000,000 INR
MAX_SALARY = 0                  # No limit

# Salary Conversion Rates
CURRENCY_RATES = {
    "USD": 1.0,
    "INR": 83.5,                # 1 USD = 83.5 INR
    "EUR": 0.92,
    "GBP": 1.27,
    "AUD": 0.66,
}

# ============ WORK PREFERENCES ============
REMOTE_PREFERENCE = True
FULL_TIME_ONLY = True
WORK_TYPE = ["Full-time"]

# ============ EXPERIENCE LEVEL ============
MIN_EXPERIENCE = 0
EXPERIENCE_LEVELS = ["Junior", "Mid-level", "Senior"]

# ============ EMAIL NOTIFICATIONS ============
SEND_EMAIL_DIGEST = False
EMAIL_FROM = "your-email@gmail.com"
EMAIL_PASSWORD = "your-app-password"
EMAIL_TO = "your-email@gmail.com"
EMAIL_SUBJECT = "Daily Job Opportunities"
SEND_FREQUENCY = "daily"

# ============ API KEYS ============
# WARNING: The API key provided returned 403 error
# This might be due to:
# 1. API key not activated yet
# 2. Plan exhausted
# 3. Plan canceled
# 4. Account suspended
JSEARCH_API_KEY = "e37ab60a0amsh5b1d94ef64cff8ep101d03jsnab2e30fa5cae"

GITHUB_JOBS_URL = "https://jobs.github.com/positions.json"

USE_LINKEDIN = False

# ============ OUTPUT SETTINGS ============
OUTPUT_FORMAT = "csv"
OUTPUT_FILE = "/home/rahul/Desktop/repo/Scripts/jobs_database.csv"
DATABASE_FILE = "/home/rahul/Desktop/repo/Scripts/jobs.db"
KEEP_HISTORICAL_DATA = True
DUPLICATE_CHECK = True

# ============ SCHEDULING ============
RUN_AUTOMATICALLY = False
SCHEDULE_TIME = "09:00"
TIMEZONE = "UTC"

# ============ LOGGING ============
DEBUG_MODE = True
LOG_FILE = "/home/rahul/Desktop/repo/Scripts/job_search.log"
