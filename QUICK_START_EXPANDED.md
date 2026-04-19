# 🎓 Quick Start: How to Use Your Expanded Job Aggregator

## **What Changed?**

```
BEFORE                          AFTER (NOW)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📝 Edit config.py          →   🖥️  Use CLI commands
3 hardcoded roles          →   ∞ Any roles
Fixed location "Remote"    →   🌍 Any location globally  
Fixed keywords             →   🎯 Any keywords
INR 30 LPA only            →   💱 5 currencies supported
1 API source               →   5 API sources ready
Not user-friendly          →   ✨ Anyone can use it
```

---

## **Ready-to-Copy Commands**

### 1. Basic Search (Simplest)
```bash
python3 job_search_cli.py --role "Python Developer"
```

### 2. With Location and Salary
```bash
python3 job_search_cli.py --role "Python Developer" --location Remote --min-salary 80000 --currency USD
```

### 3. Multiple Roles
```bash
python3 job_search_cli.py --role "DevOps Engineer" "Cloud Architect" "SRE" --location Remote --min-salary 100000
```

### 4. With Keywords Filter
```bash
python3 job_search_cli.py --role "Data Scientist" --keywords "Python" "TensorFlow" "Machine Learning" --min-salary 120000 --currency USD
```

### 5. India-specific Search
```bash
python3 job_search_cli.py --role "Full Stack Developer" --location Bangalore --currency INR --min-salary 3000000 --keywords "Python" "React"
```

### 6. Internship/Junior Positions
```bash
python3 job_search_cli.py --role "Junior Developer" --min-salary 30000 --level Junior --work-type Internship --location Remote
```

### 7. Senior/Management Roles
```bash
python3 job_search_cli.py --role "Engineering Manager" "Tech Lead" --min-salary 150000 --currency USD --experience 8 --level Senior
```

### 8. Remote Only, Full-Time, Specific Skills
```bash
python3 job_search_cli.py --role "Frontend Developer" --remote --full-time --min-salary 90000 --currency USD --keywords "React" "TypeScript" "AWS"
```

### 9. Save Results to Different Formats
```bash
# All formats (CSV, JSON, Database)
python3 job_search_cli.py --role "Backend Engineer" --format all

# Just CSV
python3 job_search_cli.py --role "Backend Engineer" --format csv

# Just JSON
python3 job_search_cli.py --role "Backend Engineer" --format json

# Just Database
python3 job_search_cli.py --role "Backend Engineer" --format database
```

### 10. Preview Configuration (Dry-run)
```bash
python3 job_search_cli.py --role "Python Developer" --location Remote --show-config
# Shows what will be searched without actually searching
```

### 11. Exclude Unwanted Keywords/Companies
```bash
python3 job_search_cli.py --role "Python Developer" \
  --keywords "Django" "FastAPI" \
  --exclude-keywords "PHP" "C++" \
  --exclude-companies "Company1" "Company2"
```

### 12. Verbose Output (Detailed Logging)
```bash
python3 job_search_cli.py --role "DevOps Engineer" --verbose
# Shows detailed progress and debugging info
```

---

## **Pre-built Profiles** (Copy-Paste Ready)

See `profiles.py` for full configurations:

```bash
# Data Science Jobs (Global, High Salary)
python3 job_search_cli.py --role "Data Scientist" "ML Engineer" \
  --min-salary 120000 --currency USD \
  --keywords "Python,TensorFlow,Machine Learning"

# DevOps/Cloud Jobs (Remote Focus)
python3 job_search_cli.py --role "DevOps Engineer" "Cloud Architect" \
  --remote --min-salary 100000 \
  --keywords "Kubernetes,Docker,AWS"

# India-based Developers (INR Salary)
python3 job_search_cli.py --role "Full Stack Developer" \
  --location Bangalore --currency INR --min-salary 3000000

# For Juniors/Interns (Lower Salary, Learning Focus)
python3 job_search_cli.py --role "Junior Developer" \
  --min-salary 40000 --level Junior \
  --keywords "JavaScript,React,Git"

# Senior/Leadership (High Salary, Experience)
python3 job_search_cli.py --role "Engineering Manager" \
  --min-salary 150000 --experience 8 --level Senior
```

---

## **Practical Use Cases**

### Use Case 1: Job Seeker Finding Their Next Role
```bash
# Run this daily to find new opportunities
python3 job_search_cli.py \
  --role "Full Stack Developer" \
  --location Remote \
  --min-salary 100000 \
  --currency USD \
  --keywords "Python,React,AWS" \
  --format all
```

### Use Case 2: Recruiter Finding Candidates
```bash
# Search for multiple positions
for role in "Python Developer" "DevOps Engineer" "Data Scientist"; do
  python3 job_search_cli.py --role "$role" --location "San Francisco" --format json
done
```

### Use Case 3: Salary Research
```bash
# See salary ranges for a role globally
python3 job_search_cli.py --role "Senior Developer" --location Anywhere --limit 100

# Same but in USD
python3 job_search_cli.py --role "Senior Developer" --location Anywhere --currency USD --limit 100
```

### Use Case 4: Market Analysis
```bash
# What skills are in demand?
python3 job_search_cli.py --role "Software Engineer" --keywords "Kubernetes,Docker,Python,Go,Rust" --limit 50
```

### Use Case 5: Location Comparison
```bash
# Compare opportunities in different countries
python3 job_search_cli.py --role "Developer" --location "Remote" --currency USD --min-salary 100000
python3 job_search_cli.py --role "Developer" --location "India" --currency INR --min-salary 2000000
python3 job_search_cli.py --role "Developer" --location "Europe" --currency EUR --min-salary 60000
```

---

## **All Available Options**

```bash
python3 job_search_cli.py \
  --role "Python Developer"                                    # Job title (required)
  --location Remote                                            # Any city/country
  --keywords "Django" "Python" "PostgreSQL"                   # Skills to filter
  --min-salary 80000                                           # Minimum pay
  --max-salary 150000                                          # Maximum pay
  --currency USD                                               # USD, INR, EUR, GBP, AUD
  --remote                                                     # Remote only
  --full-time                                                  # Full-time only
  --work-type "Full-time" "Contract"                          # Job types
  --experience 5                                               # Minimum years
  --level Senior                                               # Junior, Mid-level, Senior, Executive
  --format all                                                 # csv, json, database, all
  --limit 50                                                   # Max results to display
  --save-to my_search_results                                 # Custom output file
  --sources jsearch                                            # jsearch, github (when added)
  --exclude-keywords "PHP" "C++"                              # Don't include these
  --exclude-companies "BadCorp" "AwfulCo"                     # Don't include these companies
  --verbose                                                    # Detailed logging
  --show-config                                                # Dry-run (show what will be searched)
```

---

## **Comparison: CLI vs Editing Config**

### ❌ OLD WAY (Edit config.py)
```python
JOB_ROLES = ["Python Developer", "Data Scientist"]  # Edit file
LOCATION = "Remote"                                   # Edit file
KEYWORDS = ["Python", "Django"]                      # Edit file
MIN_SALARY = 80000                                    # Edit file
SALARY_CURRENCY = "USD"                              # Edit file
# ... edit 10 other settings
# ... run: python3 job_aggregator.py
```

### ✅ NEW WAY (Use CLI - One Command!)
```bash
python3 job_search_cli.py \
  --role "Python Developer" "Data Scientist" \
  --location Remote \
  --keywords "Python" "Django" \
  --min-salary 80000 \
  --currency USD
```

---

## **For Different User Types**

### 👤 Individual Job Seeker
```bash
python3 job_search_cli.py --role "My Target Role" --location "My City" --min-salary 100000
```

### 🤖 Automation/Scripting
```bash
#!/bin/bash
# daily_search.sh
python3 job_search_cli.py --role "Python Developer" --location Remote --min-salary 80000 --format json | jq '.[] | {title, company, salary_range}'
```

### 💼 Recruiter/HR
```bash
python3 job_search_cli.py --role "Senior Developer" "Tech Lead" --location "San Francisco" --min-salary 150000 --format all --limit 100
```

### 📊 Data Analysis
```bash
python3 job_search_cli.py --role "Developer" --limit 500 --format json --save-to all_developers
# Analyze all_developers.json in Excel or Python
```

### 🌐 International Hiring
```bash
for location in "Remote" "India" "Singapore" "Europe"; do
  python3 job_search_cli.py --role "Python Developer" --location "$location" --format json --save-to results_$location
done
```

---

## **Next Steps (Try These!)**

### Step 1: Test Basic Command (30 seconds)
```bash
python3 job_search_cli.py --role "Python Developer" --show-config
```
✅ Shows what will be searched (no actual search yet)

### Step 2: Make Your First Search (1 minute)
```bash
python3 job_search_cli.py --role "Software Engineer" --location Remote
```
✅ Finds real jobs and saves them

### Step 3: Customize Parameters (2 minutes)
```bash
python3 job_search_cli.py \
  --role "Data Scientist" \
  --location "New York" \
  --min-salary 120000 \
  --currency USD \
  --keywords "Python" "TensorFlow"
```
✅ Custom search for your needs

### Step 4: Try Different Output Formats (1 minute)
```bash
python3 job_search_cli.py --role "DevOps Engineer" --format csv
python3 job_search_cli.py --role "DevOps Engineer" --format json
python3 job_search_cli.py --role "DevOps Engineer" --format all
```
✅ See data in different formats

### Step 5: Read the Docs (10 minutes)
```bash
# Show all available options
python3 job_search_cli.py --help

# Read expansion guide
cat EXPANSION_GUIDE.md

# Read scope summary
cat SCOPE_EXPANSION_SUMMARY.md
```
✅ Understand full capabilities

---

## **File Structure Now**

```
Scripts/
├── job_aggregator.py              (Core engine - unchanged)
├── job_manager.py                 (Database management - unchanged)
├── config.py                       (Default config - unchanged)
├── scheduler.py                    (Automation - unchanged)
│
├── job_search_cli.py              🆕 NEW (CLI interface)
├── profiles.py                    🆕 NEW (Pre-built configs)
│
├── EXPANSION_GUIDE.md             🆕 NEW (User guide)
├── ADDING_JOB_SOURCES.md          🆕 NEW (Developer guide)
├── SCOPE_EXPANSION_SUMMARY.md     🆕 NEW (Complete summary)
│
├── jobs.db                        (Database - auto-generated)
├── jobs_database.csv              (CSV export - auto-generated)
├── jobs_database.json             (JSON export - auto-generated)
└── job_search.log                 (Logs - auto-generated)
```

---

## **Key Benefits**

✨ **For End Users:**
- No coding knowledge needed
- Any role, any location, any salary
- Multiple output formats
- Fast and free

🏗️ **For Developers:**
- Fully documented
- Easy to extend
- Modular architecture
- Ready to add new APIs

🌍 **For Organizations:**
- Scale to multiple teams
- Standardize job searches
- Integrate with other tools
- Analyze market data

---

## **Common Questions**

**Q: Can I search for multiple roles at once?**
✅ Yes! `--role "Role1" "Role2" "Role3"`

**Q: Can I exclude certain companies?**
✅ Yes! `--exclude-companies "BadCorp" "AwfulCo"`

**Q: What currencies are supported?**
✅ USD, INR, EUR, GBP, AUD (5 total)

**Q: Can I get results in JSON?**
✅ Yes! `--format json`

**Q: Can I save results with custom filename?**
✅ Yes! `--save-to my_results`

**Q: How do I add a new job source?**
📖 See `ADDING_JOB_SOURCES.md` (step-by-step guide)

**Q: Can I schedule automatic searches?**
✅ Yes! Combine with `scheduler.py` (already built)

---

## **🚀 You're Ready!**

The job aggregator is now:
- ✅ Generic (works for any user globally)
- ✅ User-friendly (no code editing)
- ✅ Extensible (easy to add new APIs)
- ✅ Flexible (any search parameter imaginable)
- ✅ Documented (complete guides included)

**Start with this command:**
```bash
python3 job_search_cli.py --role "Your Target Role" --location Remote --verbose
```

Enjoy! 🎉
