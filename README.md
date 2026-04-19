# 🎯 Automated Job Search Aggregator

A powerful Python automation tool to search and track job opportunities across multiple job boards and portals. Stay ahead in your job search with automated daily searches, email notifications, and a comprehensive database of opportunities.

## ✨ Features

- **Multi-Source Job Aggregation**: Fetch jobs from multiple platforms
  - JSearch API (Indeed, LinkedIn, and 1000+ job sites)
  - GitHub Jobs
  - Generic job portals
- **Smart Filtering**: Filter by:
  - Job Role & Keywords
  - Salary Range
  - Location & Remote Preference
  - Employment Type
  - Experience Level
- **Duplicate Detection**: Automatically removes duplicate listings

- **Email Notifications**: Get daily/weekly email digests with new opportunities

- **Local Database**: SQLite database to track and manage all jobs
  - Mark jobs as "Applied"
  - Search and filter locally
  - View statistics

- **Scheduled Automation**: Run searches automatically at specified times

- **Multiple Output Formats**: CSV, JSON, or SQLite database

## 📋 Prerequisites

- Python 3.7+
- Internet connection
- Gmail account (optional, for email notifications)

## 🚀 Installation

### 1. Install Dependencies

```bash
cd /home/rahul/Desktop/repo/Scripts
pip install -r requirements.txt
```

### 2. Configure Your Job Search

Edit `config.py` and customize:

```python
# Primary Search Criteria
JOB_ROLE = "Python Developer"
LOCATION = "Remote"
KEYWORDS = ["Python", "Django", "FastAPI"]

# Salary Preferences
MIN_SALARY = 80000
MAX_SALARY = 0  # Set to 0 for no limit

# Work Preferences
REMOTE_PREFERENCE = True
FULL_TIME_ONLY = True

# Email Notifications
SEND_EMAIL_DIGEST = False  # Enable when ready
EMAIL_FROM = "your-email@gmail.com"
EMAIL_PASSWORD = "your-app-password"
EMAIL_TO = "your-email@gmail.com"
```

### 3. Get API Keys (Free Tier Available)

#### Option A: JSearch API (Recommended)

- Go to: https://rapidapi.com/letscrape-6beMOnggqgzNg/api/jsearch
- Sign up for free (1000 requests/month)
- Copy your API key
- Paste in `config.py`:
  ```python
  JSEARCH_API_KEY = "your-api-key-here"
  ```

#### Option B: GitHub Jobs (No API key needed)

- Already configured! Just run the script.

## 💻 Usage

### Quick Start - Run Once

```bash
python job_aggregator.py
```

Output:

```
✅ Found 45 job opportunities!

1. Senior Python Developer
   Company: Tech Company ABC
   Location: Remote 🏠
   Salary: $120,000 - $150,000
   Type: Full-time
   Source: JSearch
   Posted: 2026-04-19
   Apply: https://...
```

### View Results in Database

```bash
python job_manager.py view-unapplied --limit 20 --remote-only
python job_manager.py stats
python job_manager.py search "Django" --in title
python job_manager.py details 5
python job_manager.py mark-applied 5
```

### Schedule Automatic Searches

1. Enable in `config.py`:

   ```python
   RUN_AUTOMATICALLY = True
   SCHEDULE_TIME = "09:00"  # Run daily at 9 AM
   ```

2. Run scheduler:
   ```bash
   python scheduler.py
   ```

## 📧 Enable Email Notifications (Gmail)

1. **Enable 2-Factor Authentication** on your Gmail account
2. **Generate App Password**:
   - Go to https://myaccount.google.com/apppasswords
   - Select "Mail" and "Windows Computer"
   - Copy the 16-character password

3. **Update config.py**:

   ```python
   SEND_EMAIL_DIGEST = True
   EMAIL_FROM = "your-email@gmail.com"
   EMAIL_PASSWORD = "xxxx xxxx xxxx xxxx"  # 16-char app password
   EMAIL_TO = "your-email@gmail.com"
   ```

4. Emails are sent when jobs are found!

## 🛠️ Advanced Configuration

### Filter by Keywords

```python
KEYWORDS = ["Python", "Django", "API"]  # Jobs must contain these
```

### Remote Only

```python
REMOTE_PREFERENCE = True
LOCATION = "Remote"
```

### Salary Range

```python
MIN_SALARY = 100000
MAX_SALARY = 200000
```

### Output Formats

```python
OUTPUT_FORMAT = "csv"       # "csv", "json", or "database"
KEEP_HISTORICAL_DATA = True # Keep old jobs
DUPLICATE_CHECK = True      # Don't add duplicates
```

## 📊 Database Management

### View Statistics

```bash
python job_manager.py stats
```

Output:

```
📊 Job Database Statistics

Total Jobs: 245
Applied: 12
Remaining: 233
Remote Jobs: 180 (73.5%)

📍 Jobs by Source:
   - JSearch: 180
   - GitHub Jobs: 45
   - Indeed: 20

💰 Salary Range:
   - Minimum: $80,000
   - Maximum: $250,000
   - Average: $125,000
```

### Track Applications

```bash
# View unapplied jobs
python job_manager.py view-unapplied --limit 10

# Mark job as applied
python job_manager.py mark-applied 5

# View your applications
python job_manager.py view-applied
```

### Search Locally

```bash
# Search in all fields
python job_manager.py search "Python Developer"

# Search in title only
python job_manager.py search "Django" --in title

# Search by company
python job_manager.py search "Google" --in company
```

## 🔄 Automation on Different Platforms

### Linux/Mac (Cron)

```bash
# Open crontab
crontab -e

# Add this line to run daily at 9 AM
0 9 * * * cd /home/rahul/Desktop/repo/Scripts && python scheduler.py --run-once

# Or use the scheduler in background
@reboot /usr/bin/python3 /home/rahul/Desktop/repo/Scripts/scheduler.py
```

### Windows (Task Scheduler)

1. Open Task Scheduler
2. Create Basic Task
3. Name: "Job Search Automation"
4. Trigger: Daily at 9 AM
5. Action: Start program
   - Program: `C:\Python\python.exe`
   - Arguments: `C:\path\to\job_aggregator.py`
   - Start in: `C:\path\to\Scripts`

## 📁 File Structure

```
Scripts/
├── config.py                 # Configuration (customize this!)
├── job_aggregator.py        # Main script to fetch jobs
├── job_manager.py           # Database management utility
├── scheduler.py             # Scheduled automation
├── requirements.txt         # Python dependencies
├── jobs_database.csv        # Output (auto-generated)
├── jobs.db                  # SQLite database (auto-generated)
├── job_search.log          # Logs (auto-generated)
└── README.md               # This file
```

## 🎯 Typical Workflow

1. **Setup** (One-time)

   ```bash
   pip install -r requirements.txt
   # Edit config.py with your preferences
   # Get JSearch API key
   ```

2. **Test**

   ```bash
   python job_aggregator.py
   ```

3. **Enable Email** (Optional)

   ```bash
   # Follow email setup steps above
   # Set SEND_EMAIL_DIGEST = True in config.py
   ```

4. **Schedule** (Recommended)

   ```bash
   python scheduler.py  # Runs in background, searches daily
   ```

5. **Manage**
   ```bash
   python job_manager.py view-unapplied
   python job_manager.py details 5
   python job_manager.py mark-applied 5
   ```

## 💡 Tips & Best Practices

1. **Start Broad**: Test with generic keywords first

   ```python
   KEYWORDS = ["Developer"]
   ```

2. **Refine Gradually**: Add specific skills

   ```python
   KEYWORDS = ["Python", "Django", "REST API"]
   ```

3. **Check Regularly**: View new jobs

   ```bash
   python job_manager.py view-unapplied --limit 5
   ```

4. **Track Applications**: Mark when you apply

   ```bash
   python job_manager.py mark-applied 10
   ```

5. **Review Statistics**: Monitor trends
   ```bash
   python job_manager.py stats
   ```

## 🚨 Troubleshooting

### Script Fails to Run

```bash
# Check Python version
python --version  # Should be 3.7+

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check logs
tail -f job_search.log
```

### No Jobs Found

- Check your keywords are relevant
- Lower MIN_SALARY requirement
- Expand LOCATION
- Check DEBUG_MODE = True in config to see what's happening

### Email Not Sending

- Verify email credentials
- Check app password (not regular password)
- Enable 2FA on Gmail
- Check firewall/antivirus isn't blocking SMTP

### API Rate Limited

- Free tier has limits (1000 requests/month for JSearch)
- Reduce RUN_AUTOMATICALLY frequency
- Use GitHub Jobs (no limit) instead

## 📝 Sample Configuration Templates

### For Data Scientists

```python
JOB_ROLE = "Data Scientist"
KEYWORDS = ["Python", "Machine Learning", "TensorFlow", "Pandas"]
MIN_SALARY = 100000
REMOTE_PREFERENCE = True
```

### For Full-Stack Developers

```python
JOB_ROLE = "Full Stack Developer"
KEYWORDS = ["React", "Node.js", "Python", "PostgreSQL"]
MIN_SALARY = 90000
LOCATION = "Remote"
```

### For Cloud Engineers

```python
JOB_ROLE = "Cloud Engineer"
KEYWORDS = ["AWS", "Kubernetes", "Docker", "Terraform"]
MIN_SALARY = 110000
REMOTE_PREFERENCE = True
```

## 📞 Support & Issues

### Enable Debug Mode

```python
# In config.py
DEBUG_MODE = True
```

Then run and check `job_search.log`:

```bash
tail -f job_search.log
```

### Common Errors

**Error: "No module named 'requests'"**

```bash
pip install requests
```

**Error: "API key not valid"**

- Double-check your JSearch API key
- Make sure it's pasted correctly in config.py

**Error: "Email authentication failed"**

- Use app-specific password, not regular password
- Enable 2FA on Gmail first

## 🎉 Success Tips

1. **Set realistic expectations**: Not all jobs will be perfect matches
2. **Customize keywords**: Be specific but not too narrow
3. **Check regularly**: New jobs posted daily
4. **Apply quickly**: Respond within 24 hours when possible
5. **Track applications**: Use mark-applied to stay organized

## 📊 Expected Performance

- **Script Runtime**: 15-30 seconds per run
- **Jobs Found**: 20-100 per day (depends on keywords)
- **Database Size**: ~50 KB for 1000 jobs
- **Storage**: CSV (~100 KB), JSON (~150 KB), DB (~100 KB)

## 🔐 Privacy & Security

- All data stored locally (no cloud sync)
- API keys stored in config.py (never commit to Git!)
- Email passwords use app-specific passwords (recommended by Google)
- Jobs database contains no sensitive personal data

## 🌟 Future Enhancements

Potential improvements:

- [ ] Web dashboard to view jobs
- [ ] Resume parsing to auto-match jobs
- [ ] Cover letter generation
- [ ] LinkedIn integration (when API available)
- [ ] Slack/Discord notifications
- [ ] Job comparison tool
- [ ] Salary negotiation calculator

## 📄 License

Free to use and modify for personal job search

## 🤝 Contributing

Found a bug? Have a suggestion?

- Improve the filtering logic
- Add more job sources
- Create new features
- Share your success stories!

---

**Happy Job Hunting! 🚀**

_Last Updated: April 2026_
