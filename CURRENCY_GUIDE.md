# 💰 DYNAMIC SALARY & CURRENCY FEATURES - QUICK GUIDE

## ✅ WHAT'S NEW

Your job search system now supports:

### 1. **Dynamic Salary with Currency**

```python
# In config.py:
SALARY_CURRENCY = "INR"          # Default currency
MIN_SALARY = 3000000             # 30 LPA (3 million rupees)
```

### 2. **Multiple Job Roles**

```python
# Option A: Single role
JOB_ROLE = "Python Developer"

# Option B: Multiple roles
JOB_ROLES = ["Python Developer", "Full Stack Developer", "Data Scientist"]
```

### 3. **Currency Conversion**

```
The system automatically converts salaries to INR for filtering:
- $120,000 USD → ₹83.5 LPA ✅ (Passes 30 LPA minimum)
- €75,000 EUR  → ₹57.6 LPA ✅ (Passes 30 LPA minimum)
- £100,000 GBP → ₹106 LPA ✅ (Passes 30 LPA minimum)
- ₹20 LPA INR  → ₹20 LPA ❌ (Fails 30 LPA minimum)
```

---

## 🎯 QUICK START EXAMPLES

### Example 1: Indian Salary (Default)

```python
# config.py
SALARY_CURRENCY = "INR"
MIN_SALARY = 3000000    # 30 LPA (₹3,000,000)
JOB_ROLE = "Python Developer"
LOCATION = "Remote"
KEYWORDS = ["Python", "Django"]
```

**Output**:

```
✅ Salary: ₹3,500,000 (35 LPA) ✅ PASS
❌ Salary: ₹2,000,000 (20 LPA) ❌ FAIL
```

### Example 2: USA Salary (Dollars)

```python
# config.py
SALARY_CURRENCY = "USD"
MIN_SALARY = 120000     # 120k USD
JOB_ROLE = "Software Engineer"
LOCATION = "Remote"
KEYWORDS = ["Python", "Java"]
```

**Output**:

```
✅ Salary: $150,000 ✅ PASS
❌ Salary: $80,000 ❌ FAIL
```

### Example 3: European Salary (EUR)

```python
# config.py
SALARY_CURRENCY = "EUR"
MIN_SALARY = 75000      # 75k EUR
JOB_ROLE = "Full Stack Developer"
LOCATION = "Berlin"
KEYWORDS = ["React", "Node.js"]
```

**Output**:

```
✅ Salary: €90,000 ✅ PASS
❌ Salary: €50,000 ❌ FAIL
```

### Example 4: Multiple Roles

```python
# config.py
SALARY_CURRENCY = "INR"
MIN_SALARY = 3000000    # 30 LPA
JOB_ROLES = [
    "Python Developer",
    "Full Stack Developer",
    "Data Scientist"
]
KEYWORDS = ["Python", "Django", "TensorFlow"]
```

**Output**:

```
Searching for: Python Developer in Remote
  ✅ Found 45 jobs
Searching for: Full Stack Developer in Remote
  ✅ Found 38 jobs
Searching for: Data Scientist in Remote
  ✅ Found 22 jobs
```

---

## 💱 SUPPORTED CURRENCIES

```
"INR"  - Indian Rupees (₹)          → 1 USD = 83.5 INR
"USD"  - US Dollars ($)             → Base currency
"EUR"  - Euro (€)                   → 1 EUR = 0.92 USD
"GBP"  - British Pounds (£)         → 1 GBP = 1.27 USD
"AUD"  - Australian Dollars (AUD)   → 1 AUD = 0.66 USD
```

### Update Currency Rates (if needed):

```python
CURRENCY_RATES = {
    "USD": 1.0,
    "INR": 83.5,        # Update this if exchange rate changes
    "EUR": 0.92,
    "GBP": 1.27,
    "AUD": 0.66,
}
```

---

## 📋 CONFIGURATION TEMPLATES

### India - Software Jobs (30 LPA)

```python
JOB_ROLES = [
    "Software Engineer",
    "Python Developer",
    "Full Stack Developer"
]
LOCATION = "Remote"
KEYWORDS = ["Python", "Django", "Java", "React"]
SALARY_CURRENCY = "INR"
MIN_SALARY = 3000000  # 30 LPA
```

### USA - Tech Jobs (120k)

```python
JOB_ROLE = "Software Engineer"
LOCATION = "Remote"
KEYWORDS = ["Python", "Go", "Rust"]
SALARY_CURRENCY = "USD"
MIN_SALARY = 120000   # $120,000
```

### Europe - Senior Roles (100k EUR)

```python
JOB_ROLE = "Senior Engineer"
LOCATION = "Remote"
KEYWORDS = ["Python", "Kubernetes", "AWS"]
SALARY_CURRENCY = "EUR"
MIN_SALARY = 100000   # €100,000
```

### Global - Multi-Currency Search

```python
JOB_ROLES = [
    "Senior Python Developer",
    "Solutions Architect"
]
LOCATION = "Remote"
KEYWORDS = ["Python", "DevOps", "Cloud"]
# Note: All salaries internally converted to INR
SALARY_CURRENCY = "INR"
MIN_SALARY = 3000000  # 30 LPA equivalent globally
```

---

## 🔧 API KEY TROUBLESHOOTING

### Issue 1: 403 Forbidden Error

```
Error: 403 Client Error: Forbidden
```

**Solutions:**

1. ✅ Check API key is correct (no extra spaces)
2. ✅ Verify RapidAPI account is active
3. ✅ Check subscription plan isn't exhausted
4. ✅ Regenerate key: https://rapidapi.com/dashboard

### Issue 2: 429 Too Many Requests

```
Error: 429 Client Error: Too Many Requests
```

**Solutions:**

1. ✅ Free tier limit: 1000 requests/month
2. ✅ Multiple roles = Multiple requests
3. ✅ Use single role to test first
4. ✅ Upgrade to paid plan for more requests

### Issue 3: Invalid API Key

```
Error: Invalid API Key or Plan doesn't exist
```

**Solutions:**

1. ✅ Go to: https://rapidapi.com/letscrape-6beMOnggqgzNg/api/jsearch
2. ✅ Check subscription status
3. ✅ Copy fresh API key
4. ✅ Paste in config.py exactly as shown

### How to Test API Key:

1. Go to: https://rapidapi.com/letscrape-6beMOnggqgzNg/api/jsearch
2. Scroll to "Test Endpoint"
3. Click "Test"
4. If it works, your key is valid
5. If 403, check account/subscription

---

## 📊 SALARY CONVERSION EXAMPLES

### 30 LPA Indian Salary Equals:

```
30 LPA INR     = ₹3,000,000
             = ~$35,928 USD
             = ~€33,053 EUR
             = ~€28,346 GBP
             = ~$54,434 AUD
```

### What 30 LPA Gets You Globally:

```
India:         ₹3,000,000 (Senior role)
USA:           $35,928 (Mid-level role)
Europe:        €33,000 (Mid-level role)
UK:            £28,350 (Mid-level role)
Australia:     $54,434 (Mid-level role)
```

---

## ✅ TEST YOUR CONFIGURATION

Run the test to verify:

```bash
python3 test_currency_features.py
```

Expected output:

```
✅ TEST 1: Configuration Loaded
✅ TEST 2: Salary Formatting
✅ TEST 3: Currency Conversion
✅ TEST 4: Salary Filtering Logic
✅ ALL TESTS PASSED - FEATURES WORKING!
```

---

## 🚀 NEXT STEPS

### Step 1: Fix API Key

1. Go to https://rapidapi.com/letscrape-6beMOnggqgzNg/api/jsearch
2. Login to your account
3. Check subscription status
4. Copy API key (with no spaces)
5. Update config.py

### Step 2: Configure for Your Location

1. Edit config.py
2. Set SALARY_CURRENCY to your currency
3. Set MIN_SALARY to your minimum
4. Set JOB_ROLE(S) to your target
5. Set LOCATION and KEYWORDS

### Step 3: Run Search

```bash
python3 job_aggregator.py
```

### Step 4: View Results

```bash
# View top 10 jobs
python3 job_manager.py view-unapplied --limit 10

# Filter by remote
python3 job_manager.py view-unapplied --remote-only

# Search for specific skill
python3 job_manager.py search "Python"
```

---

## 📝 NOTES

- **Currency Conversion**: Uses live rates in CURRENCY_RATES dict
- **Default**: INR with 30 LPA minimum
- **Multiple Roles**: Each role searches separately (uses more API calls)
- **Filtering**: Done on client-side after fetching results
- **Display**: Always shows in original job currency

---

## 🎯 COMMON ISSUES & FIXES

| Issue               | Cause                 | Fix                                |
| ------------------- | --------------------- | ---------------------------------- |
| No jobs found       | API key invalid       | Verify key, check account          |
| "Too Many Requests" | Free tier exhausted   | Upgrade plan or wait               |
| Wrong salary shown  | Wrong currency set    | Update SALARY_CURRENCY             |
| Missing jobs        | Keywords too specific | Broaden KEYWORDS                   |
| Slow search         | Multiple roles        | Use single role for faster results |

---

## ✨ YOU'RE ALL SET!

Your system now has:

- ✅ Dynamic salary with currency support
- ✅ Multiple role searching
- ✅ Smart salary filtering
- ✅ International support (5 currencies)
- ✅ Better display formatting

Just fix the API key and you're ready to go! 🚀
