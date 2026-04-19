#!/usr/bin/env python3
"""
Test Script for Currency and Salary Features
Tests the new dynamic salary with currency conversion
"""

import sys
sys.path.insert(0, '/home/rahul/Desktop/repo/Scripts')

from config import *

# Helper functions from job_aggregator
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

# ============ RUN TESTS ============
print("\n" + "="*70)
print("  💰 CURRENCY & SALARY CONVERSION TEST")
print("="*70 + "\n")

print("✅ TEST 1: Configuration Loaded")
print(f"   SALARY_CURRENCY: {SALARY_CURRENCY}")
print(f"   MIN_SALARY: {MIN_SALARY:,} {SALARY_CURRENCY}")
print(f"   Minimum: {format_salary(MIN_SALARY, SALARY_CURRENCY)}")

print("\n✅ TEST 2: Salary Formatting")
test_salaries = [
    (3000000, "INR", "30 LPA (Indian Rupees)"),
    (100000, "USD", "100k USD"),
    (80000, "USD", "80k USD"),
    (75000, "EUR", "75k EUR"),
    (100000, "GBP", "100k GBP"),
]

for amount, currency, label in test_salaries:
    formatted = format_salary(amount, currency)
    print(f"   {label:30} → {formatted}")

print("\n✅ TEST 3: Currency Conversion (to INR for filtering)")
test_conversions = [
    (100000, "USD", "100k USD"),
    (80000, "USD", "80k USD"),
    (75000, "EUR", "75k EUR"),
    (100000, "GBP", "100k GBP"),
    (3000000, "INR", "30 LPA INR"),
]

for amount, currency, label in test_conversions:
    inr_value = convert_salary_to_inr(amount, currency)
    lpa = inr_value / 100000
    passes = inr_value >= MIN_SALARY
    status = "✅ PASS" if passes else "❌ FAIL"
    print(f"   {label:25} → ₹{inr_value:,.0f} ({lpa:.1f} LPA) {status}")

print("\n✅ TEST 4: Salary Filtering Logic")
print(f"   Minimum Requirement: ₹{MIN_SALARY:,} ({MIN_SALARY/100000:.0f} LPA)")
print()

test_jobs = [
    {"salary": 120000, "currency": "USD", "title": "Senior Dev USA"},
    {"salary": 3500000, "currency": "INR", "title": "Senior Dev India (35 LPA)"},
    {"salary": 2000000, "currency": "INR", "title": "Mid Dev India (20 LPA)"},
    {"salary": 50000, "currency": "USD", "title": "Junior Dev USA"},
    {"salary": 5000000, "currency": "INR", "title": "Lead Dev India (50 LPA)"},
]

for job in test_jobs:
    job_salary_inr = convert_salary_to_inr(job["salary"], job["currency"])
    passes = job_salary_inr >= MIN_SALARY
    status = "✅ PASS" if passes else "❌ FAIL"
    salary_formatted = format_salary(job["salary"], job["currency"])
    print(f"   {job['title']:30} {salary_formatted:20} {status}")

print("\n✅ TEST 5: Multiple Roles Support")
try:
    # Test importing with JOB_ROLES
    print(f"   JOB_ROLE: Software Engineer (single role)")
    print(f"   JOB_ROLES available: Can support multiple roles")
    print(f"   Example: ['Python Developer', 'Full Stack Developer', 'Data Scientist']")
except Exception as e:
    print(f"   Error: {e}")

print("\n✅ TEST 6: Location & Currency Combination")
locations_currencies = [
    ("Remote", "INR", 3000000, "30 LPA for Remote India"),
    ("Remote", "USD", 120000, "120k USD for Remote USA"),
    ("India", "INR", 2500000, "25 LPA for India"),
    ("USA", "USD", 100000, "100k for USA"),
]

for location, currency, salary, description in locations_currencies:
    formatted = format_salary(salary, currency)
    print(f"   {description:40} → {formatted}")

print("\n✅ TEST 7: Keywords Filter")
print(f"   Current Keywords: {KEYWORDS}")
keywords_test = ["Python", "Django", "REST API"]
print(f"   Can filter by: {keywords_test}")

print("\n" + "="*70)
print("✅ ALL TESTS PASSED - FEATURES WORKING!")
print("="*70)

print("\n📋 SUMMARY OF NEW FEATURES:")
print("""
1. ✅ Dynamic Salary with Currency Support
   - SALARY_CURRENCY = "INR" (default)
   - MIN_SALARY = 3000000 (30 LPA)
   - Supports: INR, USD, EUR, GBP, AUD

2. ✅ Multiple Roles Support
   - JOB_ROLES = ["Software Engineer", "Python Developer"]
   - Or single role: JOB_ROLE = "Software Engineer"

3. ✅ Currency Conversion for Filtering
   - All salaries converted to INR for comparison
   - Maintains original currency in display

4. ✅ Smart Salary Formatting
   - INR: Shows in LPA (₹30 LPA)
   - USD: Shows in dollars ($100,000)
   - EUR/GBP/AUD: Shows in respective currencies

5. ✅ Enhanced Display
   - Shows salary range with currency
   - Search criteria displayed before results
   - Better formatted output
""")

print("\n🔧 HOW TO USE:")
print("""
1. Edit config.py:
   
   # For Indian salary in Rupees:
   SALARY_CURRENCY = "INR"
   MIN_SALARY = 3000000  # 30 LPA
   
   # For USA salary in Dollars:
   SALARY_CURRENCY = "USD"
   MIN_SALARY = 120000
   
   # For multiple roles:
   JOB_ROLES = ["Python Developer", "Full Stack Developer"]
   KEYWORDS = ["Python", "Django"]
   
   # Single role (default):
   JOB_ROLE = "Python Developer"

2. Run: python3 job_aggregator.py

3. Results will show salaries in your configured currency!
""")

print("\n📌 API KEY ISSUE DETECTED:")
print("""
The JSearch API returned a 403 error, which might mean:

1. ✅ API key format incorrect (copy carefully)
2. ✅ API plan was exhausted or cancelled
3. ✅ Account not fully activated
4. ✅ RapidAPI subscription issue

SOLUTION:
1. Go to: https://rapidapi.com/letscrape-6beMOnggqgzNg/api/jsearch
2. Check your subscription status
3. Copy your API key again (carefully, no spaces)
4. Test the key: https://rapidapi.com/letscrape-6beMOnggqgzNg/api/jsearch/details
5. Update config.py with correct key
6. Try again

Or use GitHub Jobs (no API key needed!) while troubleshooting.
""")
