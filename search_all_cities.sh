#!/bin/bash
# Multi-city job search for Software Developer in India (20+ LPA)

echo "🔍 Searching for Software Developer jobs in Bangalore, Mumbai, Pune (20+ LPA)"
echo "════════════════════════════════════════════════════════════════════════════"

# Search each city
for city in Bangalore Mumbai Pune; do
  echo ""
  echo "🏢 Searching in: $city"
  echo "────────────────────────────────────────────"
  python3 job_search_cli.py --role "Software Developer" --location "$city" --currency INR --min-salary 2000000
done

echo ""
echo "════════════════════════════════════════════════════════════════════════════"
echo "✅ All cities searched! Check jobs_database.csv, jobs_database.json, or jobs.db"
