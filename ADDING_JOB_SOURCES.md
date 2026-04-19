# Adding New Job Sources to the Aggregator

## Overview
The job aggregator uses a modular architecture that makes it easy to add new job sources.

---

## Available Job Sources (Free APIs)

### ✅ ALREADY IMPLEMENTED
1. **JSearch** (via RapidAPI)
   - ✓ Working and tested
   - Requires: API key (free tier available)
   - Rate limit: 100 requests/month on free tier

### 🔄 READY TO IMPLEMENT
1. **GitHub Jobs**
   - Free, no authentication required
   - Endpoint: https://jobs.github.com/positions.json
   - JSON format
   - ~400 jobs per month

2. **Remotive**
   - Free remote jobs API
   - Endpoint: https://remotive.io/api/remote-jobs
   - Categories: software-dev, devops, sales, etc.
   - No auth needed

3. **Indeed**
   - Available via RapidAPI
   - Similar to JSearch
   - Good for US-focused searches

4. **Jooble**
   - Free API available
   - Multiple country support
   - No auth needed for basic queries

### 📋 POSSIBLE (Requires Setup)
1. **LinkedIn**
   - Anti-bot protection
   - Requires: Selenium + account
   - Not recommended (terms of service)

2. **Glassdoor**
   - Anti-scraping measures
   - Would need proxy rotation
   - High effort, low reliability

3. **ZipRecruiter**
   - Available via RapidAPI
   - Limited free tier
   - Good job quality

---

## How to Add a New Job Source

### Step 1: Create Fetch Function in `job_aggregator.py`

```python
def fetch_from_newsite(self, role=None, config=None) -> List[Dict]:
    """
    Fetch jobs from NewSite API
    
    Args:
        role: Job role to search for
        config: Search configuration dict with filters
    
    Returns:
        List of job dictionaries
    """
    if not role:
        return []
    
    try:
        # Make API request
        headers = {
            'User-Agent': 'Mozilla/5.0 (job aggregator)',
            # Add authentication if needed
        }
        
        params = {
            'q': role,
            'location': config.get('location', 'Remote') if config else 'Remote',
            # Add other parameters
        }
        
        response = requests.get(
            'https://api.newsite.com/jobs',
            headers=headers,
            params=params,
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        
        # Parse response and standardize job format
        jobs = []
        for item in data.get('results', []):
            job = {
                'title': item.get('title'),
                'company': item.get('company_name'),
                'location': item.get('location'),
                'salary_min': item.get('salary_min', 0),
                'salary_max': item.get('salary_max', 0),
                'salary_currency': item.get('currency', 'USD'),
                'employment_type': item.get('employment_type', 'Full-time'),
                'description': item.get('description', ''),
                'url': item.get('apply_url'),
                'posted_date': item.get('posted_date', ''),
                'source': 'NewSite',  # Important: set source
                'is_remote': item.get('is_remote', False),
                'salary_range': f"${item.get('salary_min', 0):,} - ${item.get('salary_max', 0):,}",
            }
            
            # Apply filters
            if self._matches_criteria(job, 'newsite'):
                jobs.append(job)
        
        logger.info(f"NewSite: Found {len(jobs)} jobs for {role}")
        return jobs
    
    except requests.exceptions.RequestException as e:
        logger.error(f"NewSite API error: {e}")
        return []
    except Exception as e:
        logger.error(f"NewSite parsing error: {e}")
        return []
```

### Step 2: Add to `fetch_all_jobs()` method

In `job_aggregator.py`, add to the `fetch_all_jobs()` method:

```python
def fetch_all_jobs(self) -> List[Dict]:
    """Fetch jobs from all enabled sources"""
    all_jobs = []
    
    for role in roles:
        logger.info(f"Searching for: {role}")
        
        # Add this line:
        all_jobs.extend(self.fetch_from_newsite(role))
        
        # Existing fetches...
        all_jobs.extend(self.fetch_from_jsearch(role))
        all_jobs.extend(self.fetch_from_github_jobs(role))
```

### Step 3: Update `config.py` (Optional)

Add authentication details if needed:

```python
# NewSite API
NEWSITE_API_KEY = "your-api-key"
USE_NEWSITE = True
```

### Step 4: Add Unit Test

Create test in your test file:

```python
def test_newsite_fetch():
    """Test NewSite job fetching"""
    aggregator = JobAggregator()
    jobs = aggregator.fetch_from_newsite("Python Developer")
    
    assert isinstance(jobs, list)
    if jobs:
        assert 'title' in jobs[0]
        assert 'company' in jobs[0]
        assert jobs[0]['source'] == 'NewSite'
    
    print(f"✅ NewSite test: Found {len(jobs)} jobs")
```

---

## Job Data Standard Format

Every job source must return jobs in this format:

```python
{
    'title': str,                    # Job title
    'company': str,                  # Company name
    'location': str,                 # City, Country
    'salary_min': int,               # Minimum salary (in USD or specified currency)
    'salary_max': int,               # Maximum salary
    'salary_currency': str,          # USD, INR, EUR, GBP, AUD
    'salary_range': str,             # "$100k - $150k" (formatted for display)
    'salary_display': str,           # Formatted salary for current currency
    'employment_type': str,          # Full-time, Part-time, Contract, etc.
    'description': str,              # Job description (full text)
    'url': str,                      # Apply link
    'posted_date': str,              # Date posted (YYYY-MM-DD or relative)
    'source': str,                   # Source name (JSearch, GitHub, etc.)
    'is_remote': bool,               # True if remote
}
```

---

## Quick API Reference

### Recommended Free APIs (Copy-Paste Ready)

#### 1. GitHub Jobs API
```python
# No authentication needed
response = requests.get('https://jobs.github.com/positions.json', params={
    'description': 'python',  # Search term
    'location': 'remote',      # Location
    'page': 1
})
```

#### 2. Remotive API
```python
# No authentication needed
response = requests.get('https://remotive.io/api/remote-jobs', params={
    'search': 'python developer',
    'category': 'software-dev'
})
```

#### 3. Jooble API
```python
# Free API - no key required for small queries
response = requests.post('https://api.jooble.org/api/search/vacancy', json={
    'keywords': 'python developer',
    'location': 'remote',
    'pageNum': 1
})
```

---

## Debugging New Sources

When adding a new source:

1. **Test API connectivity:**
   ```bash
   curl 'https://api.newsite.com/jobs?q=python&location=remote'
   ```

2. **Check response format:**
   - Save response to file and examine structure
   - Log raw response in debug mode

3. **Validate job fields:**
   - Ensure all required fields are present
   - Use `.get()` for optional fields with defaults

4. **Monitor rate limits:**
   - Add logging for API calls
   - Implement exponential backoff for retries

5. **Test with CLI:**
   ```bash
   python3 job_search_cli.py --role "Python Developer" --verbose
   ```

---

## Sources by Country

| Country | Best Sources | Currency |
|---------|------------|----------|
| **USA** | JSearch, Indeed, LinkedIn, ZipRecruiter | USD |
| **India** | Linked, Naukri, Indeed India | INR |
| **Europe** | JSearch, LinkedIn, Local boards | EUR, GBP |
| **Remote** | Remotive, We Work Remotely, FlexJobs | Any |

---

## Performance Tips

1. **Parallel requests:** Use `concurrent.futures` for multiple sources
2. **Caching:** Cache API responses for 1 hour to reduce quota usage
3. **Rate limiting:** Add delays between requests to same API
4. **Selective fetching:** Only fetch from enabled sources

---

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| 403 Forbidden | Check API key, verify URL, check headers |
| 429 Too Many Requests | Implement backoff, reduce request frequency |
| Empty results | Check API response format, verify parameters |
| Slow performance | Fetch in parallel, implement timeouts |
| Duplicate jobs | Use URL-based deduplication |

---

## Next Steps

1. ✅ Implement GitHub Jobs (easiest - no auth)
2. ✅ Implement Remotive (good coverage)
3. ✅ Add Indeed via RapidAPI
4. ✅ Create source selection in CLI
5. ✅ Test all sources together

See `job_search_cli.py` for how to use with `--sources github remotive indeed`
