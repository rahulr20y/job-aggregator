# 🔍 Job Search Aggregator

A comprehensive, automated job search tool that aggregates job listings from multiple sources (JSearch, GitHub Jobs, Indeed) with advanced filtering, multi-location support, and a local SQLite database.

## ✨ Key Features

- ✅ **Multi-Source Job Aggregation** - Searches across JSearch, GitHub Jobs, Indeed, and more
- ✅ **Multi-Location Support** - Search single or multiple cities in one command
- ✅ **Smart Filtering** - Filter by salary, location, remote preference, keywords, experience level, employment type
- ✅ **Currency Support** - INR, USD, EUR, GBP, AUD with automatic conversion
- ✅ **SQLite Database** - Local job tracking with applied/unapplied status
- ✅ **Multiple Output Formats** - CSV, JSON, and database storage
- ✅ **CLI Interface** - 45+ configurable command-line options
- ✅ **Scheduling** - Run searches automatically on schedule
- ✅ **Pre-built Profiles** - 8 ready-to-use role configurations
- ✅ **Zero Coding Required** - Just edit config.py or use CLI

---

## 📦 Installation

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### Quick Setup

```bash
# 1. Navigate to Scripts folder
cd /home/rahul/Desktop/repo/Scripts

# 2. Install dependencies
pip install -r requirements.txt

# 3. Get your JSearch API key
# Visit: https://rapidapi.com/letscrape-6beMOnggqgzNg/api/jsearch
# (Free tier: 1000 calls/month)

# 4. Add API key to config.py
# Open config.py and set: JSEARCH_API_KEY = "your-key-here"

# 5. Verify installation
python check_system.py
```

---

## 🚀 Quick Start

### Method 1: Interactive Setup (Easiest)

```bash
python setup.py
```

Walks you through configuration step-by-step.

### Method 2: Edit Config File

```bash
# Edit config.py with your preferences
nano config.py  # or use your editor

# Then run
python job_aggregator.py
```

### Method 3: Use CLI (Most Flexible)

```bash
# Single location
python3 job_search_cli.py --role "Software Developer" --location Bangalore --currency INR --min-salary 2000000

# Multiple locations
python3 job_search_cli.py --role "Software Developer" --location Bangalore Mumbai Pune --currency INR --min-salary 2000000

# With keyword filtering
python3 job_search_cli.py --role "Software Developer" --location Bangalore --keywords "Python" "Java" "React" --min-salary 2000000

# Show configuration without searching
python3 job_search_cli.py --role "Python Developer" --show-config

# Verbose logging
python3 job_search_cli.py --role "Data Scientist" --verbose
```

---

## 📋 Core Scripts

### 1. **job_aggregator.py** - Main Engine

Fetches jobs from multiple sources, applies filters, and stores results.

```bash
python job_aggregator.py
```

**What it does:**

- Queries JSearch API with your configured preferences
- Applies salary, location, and keyword filters
- Converts salaries to your preferred currency
- Saves results to CSV, JSON, and SQLite database
- Deduplicates jobs automatically

### 2. **job_search_cli.py** - Command-Line Interface

Search jobs with customizable parameters without editing config.

```bash
# Basic search
python3 job_search_cli.py --role "Python Developer"

# Advanced search
python3 job_search_cli.py \
  --role "DevOps Engineer" "Cloud Architect" \
  --location Remote Bangalore Mumbai \
  --min-salary 100000 \
  --currency INR \
  --keywords "AWS" "Kubernetes" "Docker" \
  --full-time \
  --level Senior

# All available options
python3 job_search_cli.py --help
```

**CLI Options:**

- `--role` - Job role(s) to search (multiple supported)
- `--location` - City/location (multiple supported)
- `--keywords` - Required skills/keywords
- `--min-salary`, `--max-salary` - Salary range
- `--currency` - Currency: USD, INR, EUR, GBP, AUD
- `--remote` - Remote jobs only
- `--full-time` - Full-time positions only
- `--work-type` - Full-time, Part-time, Contract, Temporary, Internship
- `--level` - Junior, Mid-level, Senior, Executive
- `--format` - Output format: csv, json, database, all
- `--limit` - Limit results (default: 50)
- `--verbose` - Show detailed logging
- `--show-config` - Display configuration (dry-run)

### 3. **job_manager.py** - Database Management

Query, track, and analyze jobs from your local database.

```bash
# View unapplied jobs
python job_manager.py view-unapplied --limit 20

# View applied jobs
python job_manager.py view-applied --limit 20

# Get full job details
python job_manager.py details 5

# Mark job as applied
python job_manager.py mark-applied 5

# Search locally
python job_manager.py search "Python"

# View statistics
python job_manager.py stats

# Remove a job
python job_manager.py remove 5
```

### 4. **config.py** - Configuration File

Central place for all user preferences. Edit these variables:

```python
# Job Search Preferences
JOB_ROLES = ["Software Engineer", "Python Developer", "Full Stack Developer"]
LOCATION = "Remote"
KEYWORDS = ["Python", "Django", "REST API"]
MIN_SALARY = 3000000  # 30 LPA
MAX_SALARY = 0  # 0 = unlimited

# Work Preferences
REMOTE_PREFERENCE = False
FULL_TIME_ONLY = True
WORK_TYPE = ["Full-time"]

# Currency Settings
SALARY_CURRENCY = "INR"  # USD, INR, EUR, GBP, AUD
CURRENCY_RATES = {
    "USD": 1.0,
    "INR": 83.5,
    "EUR": 0.92,
    "GBP": 0.79,
    "AUD": 1.53
}

# API Configuration
JSEARCH_API_KEY = "your-api-key-here"

# Output Settings
OUTPUT_FILE = "jobs_database.csv"
DATABASE_FILE = "jobs.db"
DEBUG_MODE = False
```

### 5. **scheduler.py** - Automated Searches

Run job searches automatically on a schedule.

```bash
python scheduler.py
```

Edit scheduler.py to set:

- `RUN_AUTOMATICALLY = True`
- `SCHEDULE_TIME = "09:00"` (runs daily at 9 AM)

### 6. **profiles.py** - Pre-built Configurations

8 ready-to-use role templates. Copy and paste into your config.py:

- `DATA_SCIENCE_CONFIG` - Data Scientist, ML Engineer
- `DEVOPS_CONFIG` - DevOps Engineer, SRE
- `JUNIOR_DEV_CONFIG` - Entry-level developer roles
- `INDIA_CONFIG` - Jobs in India, INR salary
- `SENIOR_CONFIG` - Senior/Lead positions
- `STARTUP_CONFIG` - Startup jobs, full-time focus
- `FRONTEND_CONFIG` - Frontend/React roles
- `BACKEND_CONFIG` - Backend/Python/Java roles

### 7. **check_system.py** - System Validation

Verify everything is installed correctly.

```bash
python check_system.py
```

### 8. **setup.py** - Interactive Setup Wizard

Step-by-step configuration assistant.

```bash
python setup.py
```

### 9. **search_all_cities.sh** - Multi-City Helper

Bash script to search multiple cities automatically.

```bash
./search_all_cities.sh
```

Edit the script to customize cities and search parameters.

---

## 📊 Output Files

After running a search, you'll get:

| File                 | Format | Purpose                               |
| -------------------- | ------ | ------------------------------------- |
| `jobs_database.csv`  | CSV    | Spreadsheet-compatible job list       |
| `jobs_database.json` | JSON   | Full job details with all fields      |
| `jobs.db`            | SQLite | Local database for tracking/searching |
| `job_search.log`     | Text   | Debug logs from searches              |

---

## 💰 Currency Support

The system supports multiple currencies and automatically converts to your preferred currency for filtering:

```bash
# Search in INR (Indian Rupees)
python3 job_search_cli.py --role "Developer" --currency INR --min-salary 2000000

# Search in USD
python3 job_search_cli.py --role "Developer" --currency USD --min-salary 100000

# Search in EUR
python3 job_search_cli.py --role "Developer" --currency EUR --min-salary 80000
```

**Supported Currencies:**

- **INR** (Indian Rupees) - Default for India
- **USD** (US Dollars) - Default for US
- **EUR** (Euros) - European jobs
- **GBP** (British Pounds) - UK jobs
- **AUD** (Australian Dollars) - Australia

**Salary Format Examples:**

- INR: `₹30 LPA` (Lakhs Per Annum)
- USD: `$120,000`
- EUR: `€70,000`
- GBP: `£65,000`

---

## 🔍 Example Workflows

### Workflow 1: Find Jobs in Your Preferred Roles

```bash
# Search for Python Developer across 3 cities with 20+ LPA
python3 job_search_cli.py \
  --role "Software Developer" \
  --location Bangalore Mumbai Pune \
  --currency INR \
  --min-salary 2000000 \
  --keywords "Python" "Django" "REST API"
```

### Workflow 2: Track Applications

```bash
# View unapplied jobs
python job_manager.py view-unapplied

# After applying to a job, mark it
python job_manager.py mark-applied 3  # Mark job ID 3 as applied

# View applications you've made
python job_manager.py view-applied
```

### Workflow 3: Daily Automated Searches

```bash
# Enable scheduler in scheduler.py:
# RUN_AUTOMATICALLY = True
# SCHEDULE_TIME = "09:00"

python scheduler.py
# Now searches run daily at 9 AM automatically
```

### Workflow 4: Search and Export to Spreadsheet

```bash
# Search and save to CSV
python3 job_search_cli.py \
  --role "Data Scientist" \
  --location Remote \
  --format csv

# Open jobs_database.csv in Excel/Sheets for review
```

---

## 🎯 Use Cases

### For Job Seekers

- **Find jobs matching your criteria** without visiting 10+ websites
- **Track applications** locally in SQLite database
- **Get daily email digests** of new opportunities
- **Export to spreadsheet** for organization

### For Recruiters

- **Aggregate job postings** from multiple sources for research
- **Filter candidates** by location, skills, salary
- **Build job database** for company analysis

### For Career Changers

- **Search multiple roles** simultaneously
- **Compare salaries** across different positions
- **Track industry trends** over time

---

## 🔧 Configuration Examples

### Example 1: Senior Python Developer in Remote (US)

Edit `config.py`:

```python
JOB_ROLES = ["Senior Python Developer"]
LOCATION = "Remote"
KEYWORDS = ["Python", "FastAPI", "PostgreSQL", "AWS"]
MIN_SALARY = 150000
SALARY_CURRENCY = "USD"
FULL_TIME_ONLY = True
```

Then run:

```bash
python job_aggregator.py
```

### Example 2: Junior DevOps in India

```bash
python3 job_search_cli.py \
  --role "DevOps Engineer" "SRE" \
  --location Bangalore Hyderabad \
  --currency INR \
  --min-salary 1500000 \
  --keywords "Docker" "Kubernetes" \
  --level Junior
```

### Example 3: Contract/Freelance Frontend Work

```bash
python3 job_search_cli.py \
  --role "Frontend Developer" \
  --work-type Contract Temporary \
  --keywords "React" "Vue" "Angular" \
  --currency USD \
  --min-salary 50000
```

---

## 📧 Email Notifications (Optional)

Get daily email digests of new jobs:

1. Get free Gmail app password: https://myaccount.google.com/apppasswords
2. Edit `config.py`:
   ```python
   SEND_EMAIL_DIGEST = True
   SMTP_EMAIL = "your-email@gmail.com"
   SMTP_PASSWORD = "your-app-password"
   RECIPIENT_EMAIL = "your-email@gmail.com"
   ```
3. Email digest sends automatically with scheduler

---

## 🆘 Troubleshooting

### Problem: API Error "Unrecognized arguments"

**Solution:** Make sure you're using the correct parameter format:

```bash
# ✅ Correct: spaces between multiple values
python3 job_search_cli.py --role "Developer" --location Bangalore Mumbai Pune

# ❌ Wrong: commas don't work with CLI
python3 job_search_cli.py --role "Developer" --location "Bangalore,Mumbai,Pune"
```

### Problem: No jobs found

**Check these:**

1. Verify API key is valid: `python check_system.py`
2. Try broader search: remove `--keywords` filter
3. Check salary range isn't too high: `--min-salary 1000000`
4. Try different location: `--location Remote`

### Problem: "No such table: jobs"

**Solution:** Database is empty. Run a search first:

```bash
python job_aggregator.py
```

### Problem: Import errors

**Solution:** Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 📚 Advanced Topics

### Adding New Job Sources

The system is designed to support multiple sources. To add a new source:

1. Create new fetch method in `job_aggregator.py`:

   ```python
   def fetch_from_custom_source(self, role):
       # Implementation here
       return []
   ```

2. Add to CLI in `job_search_cli.py`:

   ```python
   if 'custom' in search_config['sources']:
       custom_jobs = aggregator.fetch_from_custom_source(role)
   ```

3. Supported formats: LinkedIn, Indeed, GitHub Jobs, Remotive, Jooble

### Scheduling Advanced Searches

Create multiple scheduled searches in `scheduler.py`:

```python
schedule.every().day.at("09:00").do(search_devops)
schedule.every().day.at("14:00").do(search_frontend)
schedule.every().monday.at("08:00").do(search_senior_roles)
```

### Database Queries

Direct SQLite queries:

```bash
sqlite3 jobs.db "SELECT title, company, salary_min FROM jobs WHERE salary_min > 2000000 ORDER BY salary_min DESC;"
```

---

## 🤝 Contributing

To extend this project:

1. Fork the repository
2. Add your feature (new sources, filters, etc.)
3. Test thoroughly
4. Submit a pull request

---

## 📄 License

MIT License - Feel free to use and modify

---

## 🎉 Quick Reference

```bash
# Find jobs
python3 job_search_cli.py --role "Your Role" --location "Your City"

# View results
python job_manager.py view-unapplied

# Mark as applied
python job_manager.py mark-applied 1

# Statistics
python job_manager.py stats

# Search locally
python job_manager.py search "Python"

# Auto-run daily
python scheduler.py
```

**Need help?** Check the logs:

```bash
tail -f job_search.log
```

---

**Made with ❤️ for job seekers everywhere**
