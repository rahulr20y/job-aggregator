#!/usr/bin/env python3
"""
Job Application Agent CLI
Intelligent job search and application assistant

Combines job search, resume parsing, and application preparation
"""

import argparse
import sys
import os
from resume_parser import ResumeParser
from application_agent import ApplicationAgent
from job_aggregator import JobAggregator
import config

def setup_resume(args):
    """Load and setup resume"""
    print("\n🔍 RESUME PARSER")
    print("="*80)
    
    resume_path = args.resume
    
    if not resume_path:
        # Ask user for resume path
        resume_path = input("📄 Enter path to your resume (PDF, TXT, or DOCX): ").strip()
    
    if not os.path.exists(resume_path):
        print(f"❌ Resume file not found: {resume_path}")
        sys.exit(1)
    
    print(f"📂 Loading resume from: {resume_path}")
    
    parser = ResumeParser(resume_path=resume_path)
    
    if not parser.parsed_data:
        print("❌ Failed to parse resume")
        sys.exit(1)
    
    parser.print_summary()
    return parser.parsed_data

def search_jobs(args, resume_data):
    """Search for jobs using job aggregator"""
    print("\n🔎 JOB SEARCH")
    print("="*80)
    
    # Get search parameters
    role = args.role or input("💼 Enter job role to search for: ").strip()
    location = args.location or input("📍 Enter location (or 'Remote'): ").strip()
    
    if not role:
        print("❌ Job role is required")
        sys.exit(1)
    
    print(f"\n🔍 Searching for {role} in {location}...")
    
    # Override config temporarily
    original_location = config.LOCATION
    config.LOCATION = location
    
    # Fetch jobs
    aggregator = JobAggregator()
    jobs = aggregator.fetch_from_jsearch(role)
    
    config.LOCATION = original_location
    
    print(f"✅ Found {len(jobs)} jobs")
    
    return jobs

def analyze_jobs(jobs, resume_data):
    """Analyze jobs and score them"""
    print("\n📊 JOB ANALYSIS")
    print("="*80)
    
    agent = ApplicationAgent(resume_data=resume_data)
    
    analyzed_jobs = []
    
    for i, job in enumerate(jobs[:20], 1):  # Analyze first 20
        analysis = agent.analyze_job_match(job)
        job['_analysis'] = analysis
        analyzed_jobs.append(job)
        
        print(f"\n{i}. {job.get('title', 'Unknown')}")
        print(f"   Company: {job.get('company', 'Unknown')}")
        print(f"   Location: {job.get('location', 'Unknown')}")
        print(f"   📊 Match Score: {analysis['match_score']}%")
        print(f"   ✅ Matched Skills: {', '.join(analysis['matched_skills'][:3])}")
        print(f"   💡 Recommendation: {analysis['recommendation']}")
    
    return analyzed_jobs

def prepare_applications(analyzed_jobs, resume_data, args):
    """Prepare applications for selected jobs"""
    print("\n📝 APPLICATION PREPARATION")
    print("="*80)
    
    agent = ApplicationAgent(resume_data=resume_data)
    
    # Sort by match score
    sorted_jobs = sorted(analyzed_jobs, key=lambda x: x.get('_analysis', {}).get('match_score', 0), reverse=True)
    
    for i, job in enumerate(sorted_jobs[:args.limit], 1):
        match_score = job.get('_analysis', {}).get('match_score', 0)
        
        if match_score < 40:
            continue
        
        print(f"\n{'='*80}")
        print(f"Application #{i}: {job.get('title', 'Unknown')}")
        print(f"Company: {job.get('company', 'Unknown')}")
        print(f"Match Score: {match_score}%")
        print(f"{'='*80}")
        
        # Generate application plan
        plan = agent.generate_application_plan(job)
        
        print("\n📋 APPLICATION PLAN:")
        for step in plan.get('application_steps', []):
            print(f"\nStep {step['step']}: {step['action']}")
            print(f"Details: {step['details']}")
        
        print("\n💬 TALKING POINTS:")
        for point in plan.get('talking_points', []):
            if point:
                print(f"  • {point}")
        
        # Generate cover letter outline
        if args.generate_cover_letter:
            print("\n✍️  COVER LETTER OUTLINE:")
            print(agent.prepare_cover_letter_outline(job))
        
        # Save application
        agent.save_application(job, match_score, status="prepared")
        print("\n✅ Application plan saved")

def show_dashboard(resume_data):
    """Show application dashboard"""
    agent = ApplicationAgent(resume_data=resume_data)
    
    print("\n📊 APPLICATION DASHBOARD")
    print("="*80)
    
    stats = agent.get_application_stats()
    print(f"Total Applications Prepared: {stats['total_prepared']}")
    print(f"Applied: {stats['applied']}")
    print(f"Pending: {stats['pending']}")
    print(f"Average Match Score: {stats['avg_match_score']}%")
    print(f"Best Match: {stats['best_match_score']}%")
    
    print("\n" + agent.generate_application_report(limit=5))

def main():
    """Main CLI interface"""
    parser = argparse.ArgumentParser(
        description='🤖 Intelligent Job Application Agent',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Full workflow: Load resume and search jobs
  python application_cli.py --resume resume.pdf --role "Software Engineer" --location Bangalore
  
  # Just analyze jobs for a role
  python application_cli.py --resume resume.pdf --role "Python Developer" --limit 10
  
  # Show dashboard of all applications
  python application_cli.py --resume resume.pdf --dashboard
  
  # Generate cover letters for top matches
  python application_cli.py --resume resume.pdf --role "DevOps Engineer" --generate-cover-letter
        """
    )
    
    parser.add_argument(
        '--resume', '-r',
        type=str,
        help='Path to your resume (PDF, TXT, or DOCX)'
    )
    
    parser.add_argument(
        '--role',
        type=str,
        help='Job role to search for'
    )
    
    parser.add_argument(
        '--location', '-l',
        type=str,
        help='Location to search in (or "Remote")'
    )
    
    parser.add_argument(
        '--limit',
        type=int,
        default=10,
        help='Number of jobs to analyze (default: 10)'
    )
    
    parser.add_argument(
        '--generate-cover-letter',
        action='store_true',
        help='Generate cover letter outlines for matched jobs'
    )
    
    parser.add_argument(
        '--dashboard',
        action='store_true',
        help='Show application dashboard'
    )
    
    parser.add_argument(
        '--skip-search',
        action='store_true',
        help='Skip job search (only show dashboard)'
    )
    
    args = parser.parse_args()
    
    print("\n🤖 JOB APPLICATION AGENT")
    print("="*80)
    print("Your intelligent job search and application assistant")
    print("="*80)
    
    # Step 1: Setup resume
    resume_data = setup_resume(args)
    
    # Step 2: Show dashboard if requested
    if args.dashboard or args.skip_search:
        show_dashboard(resume_data)
        return
    
    # Step 3: Search for jobs
    jobs = search_jobs(args, resume_data)
    
    if not jobs:
        print("❌ No jobs found")
        return
    
    # Step 4: Analyze jobs
    analyzed_jobs = analyze_jobs(jobs, resume_data)
    
    # Step 5: Prepare applications
    prepare_applications(analyzed_jobs, resume_data, args)
    
    # Step 6: Show final dashboard
    print("\n✨ APPLICATION WORKFLOW COMPLETE!")
    show_dashboard(resume_data)
    
    print("\n📌 NEXT STEPS:")
    print("1. Review the cover letter outlines generated")
    print("2. Personalize each cover letter with company-specific details")
    print("3. Apply on company websites (use application URL provided)")
    print("4. Update application status in dashboard")
    print("\n💡 Tip: Check the applications.db file for all prepared applications")

if __name__ == "__main__":
    main()
