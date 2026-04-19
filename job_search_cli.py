#!/usr/bin/env python3
"""
Advanced Job Search CLI Tool
Allows flexible job searching from command line without editing config
"""

import argparse
import sys
from job_aggregator import JobAggregator
import config
from datetime import datetime

def parse_arguments():
    """Parse command-line arguments"""
    parser = argparse.ArgumentParser(
        description='🔍 Job Search Aggregator - Find jobs across multiple sources',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Search for Python Developer in Remote
  python3 job_search_cli.py --role "Python Developer" --location Remote
  
  # Search Data Scientist with minimum salary in USD
  python3 job_search_cli.py --role "Data Scientist" --min-salary 120000 --currency USD
  
  # Multiple roles with keywords
  python3 job_search_cli.py --roles "DevOps Engineer" "Cloud Architect" --keywords "AWS,Kubernetes,Docker"
  
  # Advanced: Filter by location, salary, and work type
  python3 job_search_cli.py --role "Senior Developer" --location "New York" --min-salary 150000 --currency USD --work-type "Full-time" "Contract"
  
  # Search full-time remote only
  python3 job_search_cli.py --role "Frontend Developer" --remote --full-time --min-salary 80000
        """
    )
    
    # Job search criteria
    parser.add_argument(
        '--role', '--roles',
        type=str,
        nargs='+',
        help='Job role(s) to search for (e.g., "Python Developer" "Data Scientist")'
    )
    
    parser.add_argument(
        '--location', '-l',
        type=str,
        nargs='*',
        default=[config.LOCATION],
        help=f'Location(s) to search (default: {config.LOCATION}). Can search multiple cities: "Bangalore Mumbai Pune"'
    )
    
    parser.add_argument(
        '--keywords', '-k',
        type=str,
        nargs='+',
        help='Filter keywords (e.g., "Python" "Django" "REST API")'
    )
    
    # Salary preferences
    parser.add_argument(
        '--min-salary', '--min_salary',
        type=float,
        help=f'Minimum salary (default: {config.MIN_SALARY:,.0f} {config.SALARY_CURRENCY})'
    )
    
    parser.add_argument(
        '--max-salary', '--max_salary',
        type=float,
        help='Maximum salary (0 = no limit)'
    )
    
    parser.add_argument(
        '--currency', '-c',
        type=str,
        choices=['USD', 'INR', 'EUR', 'GBP', 'AUD'],
        default=config.SALARY_CURRENCY,
        help=f'Salary currency (default: {config.SALARY_CURRENCY})'
    )
    
    # Work preferences
    parser.add_argument(
        '--remote',
        action='store_true',
        help='Search remote jobs only'
    )
    
    parser.add_argument(
        '--full-time', '--full_time',
        action='store_true',
        help='Full-time positions only'
    )
    
    parser.add_argument(
        '--work-type', '--work_type',
        type=str,
        nargs='+',
        choices=['Full-time', 'Part-time', 'Contract', 'Temporary', 'Internship'],
        help='Job type(s) to include'
    )
    
    # Experience level
    parser.add_argument(
        '--experience', '-e',
        type=int,
        help='Minimum years of experience'
    )
    
    parser.add_argument(
        '--level',
        type=str,
        choices=['Junior', 'Mid-level', 'Senior', 'Executive'],
        help='Experience level'
    )
    
    # Output options
    parser.add_argument(
        '--format', '-f',
        choices=['csv', 'json', 'database', 'all'],
        default='all',
        help='Output format (default: all - saves CSV, JSON, and database)'
    )
    
    parser.add_argument(
        '--limit', '-n',
        type=int,
        default=50,
        help='Limit number of results displayed (default: 50)'
    )
    
    parser.add_argument(
        '--save-to',
        type=str,
        help='Custom output file path (without extension)'
    )
    
    # Source control
    parser.add_argument(
        '--sources', '-s',
        type=str,
        nargs='+',
        choices=['jsearch', 'github', 'linkedin', 'indeed', 'all'],
        default=['jsearch'],
        help='Job sources to search (default: jsearch)'
    )
    
    # Additional options
    parser.add_argument(
        '--exclude-keywords',
        type=str,
        nargs='+',
        help='Keywords to exclude from search'
    )
    
    parser.add_argument(
        '--exclude-companies',
        type=str,
        nargs='+',
        help='Companies to exclude from results'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Enable verbose output'
    )
    
    parser.add_argument(
        '--show-config',
        action='store_true',
        help='Display current configuration and exit'
    )
    
    return parser.parse_args()

def display_config(args):
    """Display active configuration"""
    print("\n" + "="*80)
    print("📋 ACTIVE SEARCH CONFIGURATION")
    print("="*80)
    
    roles = args.role if args.role else config.JOB_ROLES
    locations = args.location if args.location else [config.LOCATION]
    print(f"🔍 Roles: {', '.join(roles)}")
    print(f"📍 Locations: {', '.join(locations)}")
    print(f"🔑 Keywords: {', '.join(args.keywords) if args.keywords else 'Any (use config defaults)'}")
    print(f"💰 Salary: {args.min_salary or config.MIN_SALARY:,.0f} - {args.max_salary or 'Unlimited'} {args.currency}")
    print(f"🏠 Remote Only: {args.remote}")
    print(f"⏰ Full-Time Only: {args.full_time}")
    print(f"📚 Sources: {', '.join(args.sources).upper()}")
    print("="*80 + "\n")

def main():
    """Main execution"""
    args = parse_arguments()
    
    # Show configuration if requested
    if args.show_config:
        display_config(args)
        print("\n✅ Configuration display mode. Add search criteria to start searching.")
        print("   Example: python3 job_search_cli.py --role 'Python Developer' --location Remote")
        return
    
    # Validate input
    if not args.role:
        print("❌ Error: No job roles specified!")
        print("   Use: python3 job_search_cli.py --role 'Job Title'")
        print("   Or:  python3 job_search_cli.py --role 'Role1' 'Role2' 'Role3'")
        sys.exit(1)
    
    # Display active configuration
    if args.verbose:
        display_config(args)
    
    # Create temporary config overrides
    print(f"\n🚀 Starting job search...\n")
    
    # Handle locations - can be single or multiple
    locations = args.location if args.location else [config.LOCATION]
    
    # Override config with CLI arguments
    search_config = {
        'roles': args.role,
        'locations': locations,
        'keywords': args.keywords or config.KEYWORDS,
        'min_salary': args.min_salary or config.MIN_SALARY,
        'max_salary': args.max_salary or config.MAX_SALARY,
        'salary_currency': args.currency,
        'remote_only': args.remote,
        'full_time_only': args.full_time or config.FULL_TIME_ONLY,
        'work_types': args.work_type or config.WORK_TYPE,
        'experience': args.experience,
        'level': args.level,
        'sources': args.sources if args.sources != ['all'] else ['jsearch', 'github', 'linkedin', 'indeed'],
        'exclude_keywords': args.exclude_keywords,
        'exclude_companies': args.exclude_companies,
    }
    
    # Initialize aggregator
    aggregator = JobAggregator()
    
    # Fetch jobs with custom criteria
    try:
        all_jobs = []
        original_location = config.LOCATION
        
        # Search for each role in each location
        for location in search_config['locations']:
            # Temporarily override LOCATION in config
            config.LOCATION = location
            
            for role in search_config['roles']:
                print(f"🔍 Searching for: {role} in {location}")
                
                # Fetch from enabled sources
                if 'jsearch' in search_config['sources']:
                    try:
                        jsearch_jobs = aggregator.fetch_from_jsearch(role)
                        all_jobs.extend(jsearch_jobs)
                        print(f"   ✓ JSearch: {len(jsearch_jobs)} jobs")
                    except Exception as e:
                        print(f"   ✗ JSearch error: {e}")
                
                if 'github' in search_config['sources']:
                    try:
                        github_jobs = aggregator.fetch_from_github_jobs(role)
                        all_jobs.extend(github_jobs)
                        print(f"   ✓ GitHub: {len(github_jobs)} jobs")
                    except Exception as e:
                        print(f"   ✗ GitHub error: {e}")
                
                if 'indeed' in search_config['sources']:
                    try:
                        indeed_jobs = aggregator.fetch_from_indeed(role)
                        all_jobs.extend(indeed_jobs)
                        print(f"   ✓ Indeed: {len(indeed_jobs)} jobs")
                    except Exception as e:
                        print(f"   ✗ Indeed error: {e}")
                
                if 'linkedin' in search_config['sources']:
                    try:
                        linkedin_jobs = aggregator.fetch_from_linkedin_search()
                        all_jobs.extend(linkedin_jobs)
                        print(f"   ✓ LinkedIn: {len(linkedin_jobs)} jobs")
                    except Exception as e:
                        print(f"   ✗ LinkedIn error: {e}")
        
        # Restore original location
        config.LOCATION = original_location
        
        # Remove duplicates
        unique_jobs = []
        seen_urls = set()
        for job in all_jobs:
            if job.get('url') not in seen_urls:
                unique_jobs.append(job)
                seen_urls.add(job.get('url'))
        
        aggregator.all_jobs = unique_jobs
        
        # Save results based on format
        if args.format in ['csv', 'all']:
            if args.save_to:
                output_file = args.save_to.replace('.csv', '') + '.csv'
            else:
                output_file = config.OUTPUT_FILE
            aggregator.save_to_csv()
            print(f"\n✅ Saved to CSV: {output_file}")
        
        if args.format in ['json', 'all']:
            if args.save_to:
                output_file = args.save_to.replace('.json', '') + '.json'
            else:
                output_file = config.OUTPUT_FILE.replace('.csv', '.json')
            aggregator.save_to_json()
            print(f"✅ Saved to JSON: {output_file}")
        
        if args.format in ['database', 'all']:
            aggregator.save_to_database()
            print(f"✅ Saved to Database: {config.DATABASE_FILE}")
        
        # Display results
        print(f"\n📊 Found {len(aggregator.all_jobs)} total jobs")
        aggregator.display_results()
        
        print(f"\n📊 Found {len(aggregator.all_jobs)} total jobs")
        print(f"⏱️  Search completed at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
    except KeyboardInterrupt:
        print("\n\n❌ Search interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
