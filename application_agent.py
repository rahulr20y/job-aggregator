"""
Intelligent Application Agent
Uses resume data to assist with job applications
"""

import json
from typing import Dict, List, Any
from datetime import datetime
from resume_parser import ResumeParser
import sqlite3

class ApplicationAgent:
    """Agent to manage and assist with job applications"""
    
    def __init__(self, resume_data: Dict = None, db_path: str = "applications.db"):
        """
        Initialize application agent
        
        Args:
            resume_data: Parsed resume data from ResumeParser
            db_path: Path to applications database
        """
        self.resume_data = resume_data or {}
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize applications tracking database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY,
                job_id TEXT UNIQUE,
                job_title TEXT,
                company TEXT,
                location TEXT,
                job_url TEXT,
                match_score REAL,
                matched_skills TEXT,
                cover_letter TEXT,
                application_date TEXT,
                status TEXT DEFAULT 'prepared',
                notes TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def analyze_job_match(self, job: Dict) -> Dict[str, Any]:
        """
        Analyze how well resume matches a job
        
        Args:
            job: Job data from job_aggregator
            
        Returns:
            Match analysis with score and matched skills
        """
        job_title = job.get('title', '').lower()
        job_description = job.get('description', '').lower()
        job_skills = job.get('skills', []) or self._extract_job_skills(job_description)
        
        resume_skills = self._get_all_resume_skills_lower()
        
        # Calculate skill match
        matched_skills = [s for s in job_skills if s.lower() in resume_skills]
        match_percentage = len(matched_skills) / max(len(job_skills), 1) * 100 if job_skills else 50
        
        # Check role relevance
        role_keywords = ['engineer', 'developer', 'architect', 'lead', 'senior', 'junior', 'manager']
        role_match = any(kw in job_title for kw in role_keywords)
        
        # Experience level check
        experience_level = self._estimate_experience_level()
        job_level = self._estimate_job_level(job_title)
        level_match = self._check_level_match(experience_level, job_level)
        
        # Calculate final score
        base_score = match_percentage * 0.5
        role_bonus = 15 if role_match else 0
        level_bonus = 20 if level_match else -10
        final_score = min(100, max(0, base_score + role_bonus + level_bonus))
        
        return {
            'job_id': job.get('id', job.get('url', '')),
            'match_score': round(final_score, 1),
            'matched_skills': matched_skills,
            'missing_skills': [s for s in job_skills if s.lower() not in resume_skills],
            'skill_match_percentage': round(match_percentage, 1),
            'role_match': role_match,
            'level_match': level_match,
            'recommendation': self._get_recommendation(final_score),
            'strengths': self._identify_strengths(job, resume_skills),
            'gaps': self._identify_gaps(job, resume_skills)
        }
    
    def _extract_job_skills(self, job_text: str) -> List[str]:
        """Extract skills mentioned in job description"""
        skill_keywords = {
            'programming': ['java', 'python', 'javascript', 'typescript', 'c++', 'go', 'rust', 'scala'],
            'frameworks': ['spring', 'react', 'angular', 'vue', 'django', 'fastapi', 'nodejs', 'nestjs'],
            'databases': ['sql', 'mysql', 'postgres', 'mongodb', 'redis', 'elasticsearch'],
            'devops': ['docker', 'kubernetes', 'aws', 'gcp', 'azure', 'jenkins', 'gitlab', 'ci/cd'],
            'testing': ['junit', 'pytest', 'selenium', 'cucumber', 'rest assured'],
            'tools': ['git', 'jira', 'linux', 'maven', 'gradle', 'npm']
        }
        
        found_skills = []
        for skill_list in skill_keywords.values():
            for skill in skill_list:
                if skill in job_text:
                    found_skills.append(skill)
        
        return list(set(found_skills))
    
    def _get_all_resume_skills_lower(self) -> List[str]:
        """Get all resume skills in lowercase"""
        skills = []
        for skill_category in self.resume_data.get('skills', {}).values():
            skills.extend([s.lower() for s in skill_category])
        return skills
    
    def _estimate_experience_level(self) -> str:
        """Estimate experience level from resume"""
        experience = self.resume_data.get('experience', [])
        
        if not experience:
            return 'entry'
        
        years_count = 0
        for exp in experience:
            if exp.get('start_date') and exp.get('end_date'):
                years_count += 2  # Rough estimate
        
        if years_count >= 10:
            return 'senior'
        elif years_count >= 5:
            return 'mid'
        else:
            return 'entry'
    
    def _estimate_job_level(self, job_title: str) -> str:
        """Estimate required experience level from job title"""
        title_lower = job_title.lower()
        
        if any(word in title_lower for word in ['senior', 'lead', 'principal', 'architect', 'manager']):
            return 'senior'
        elif any(word in title_lower for word in ['mid', 'intermediate']):
            return 'mid'
        elif any(word in title_lower for word in ['junior', 'entry', 'intern', 'graduate']):
            return 'entry'
        else:
            return 'mid'  # Default assumption
    
    def _check_level_match(self, resume_level: str, job_level: str) -> bool:
        """Check if resume level matches job level"""
        level_order = {'entry': 1, 'mid': 2, 'senior': 3}
        resume_score = level_order.get(resume_level, 2)
        job_score = level_order.get(job_level, 2)
        
        # Match if resume level >= job level, with some flexibility
        return resume_score >= job_score - 1
    
    def _get_recommendation(self, score: float) -> str:
        """Get recommendation based on match score"""
        if score >= 80:
            return "🎯 Excellent fit - Highly recommended to apply"
        elif score >= 60:
            return "✅ Good fit - Apply with tailored cover letter"
        elif score >= 40:
            return "⚠️  Fair fit - Apply if interested, highlight transferable skills"
        else:
            return "❌ Poor fit - Consider developing these skills first"
    
    def _identify_strengths(self, job: Dict, resume_skills: List[str]) -> List[str]:
        """Identify resume strengths relevant to job"""
        strengths = []
        job_text = (job.get('description', '') + ' ' + job.get('title', '')).lower()
        
        # Check recent experience
        experience = self.resume_data.get('experience', [])
        if experience:
            latest_role = experience[0]
            if latest_role.get('company'):
                strengths.append(f"Current/Recent experience at {latest_role['company']}")
        
        # Check for key frameworks
        frameworks = self.resume_data.get('skills', {}).get('frameworks', [])
        for fw in frameworks:
            if fw.lower() in job_text:
                strengths.append(f"Experience with {fw}")
        
        # Check for databases
        databases = self.resume_data.get('skills', {}).get('databases', [])
        for db in databases:
            if db.lower() in job_text:
                strengths.append(f"Database experience: {db}")
        
        return strengths[:3]  # Top 3 strengths
    
    def _identify_gaps(self, job: Dict, resume_skills: List[str]) -> List[str]:
        """Identify skill gaps"""
        gaps = []
        job_text = (job.get('description', '') + ' ' + job.get('title', '')).lower()
        
        # Find required skills not in resume
        required_keywords = ['required', 'must have', 'essential', 'needed']
        
        # Generic technical gaps
        if 'cloud' in job_text and 'aws' not in resume_skills:
            gaps.append("Cloud platform experience (AWS/GCP/Azure)")
        
        if 'react' in job_text and 'react' not in [s.lower() for s in resume_skills]:
            gaps.append("React/Frontend framework")
        
        if 'kubernetes' in job_text and 'kubernetes' not in [s.lower() for s in resume_skills]:
            gaps.append("Kubernetes/Container orchestration")
        
        return gaps[:3]  # Top 3 gaps
    
    def generate_application_plan(self, job: Dict) -> Dict[str, Any]:
        """Generate personalized application plan"""
        match_analysis = self.analyze_job_match(job)
        
        if match_analysis['match_score'] < 30:
            return {
                'status': 'skip',
                'reason': 'Poor match - Focus on jobs with better alignment'
            }
        
        plan = {
            'job_id': job.get('id', job.get('url', '')),
            'job_title': job.get('title', 'Unknown'),
            'company': job.get('company', 'Unknown'),
            'match_score': match_analysis['match_score'],
            'recommendation': match_analysis['recommendation'],
            'application_steps': [
                {
                    'step': 1,
                    'action': 'Review job description',
                    'details': f"Key requirements: {', '.join(match_analysis['matched_skills'][:3])}"
                },
                {
                    'step': 2,
                    'action': 'Highlight relevant experience',
                    'details': 'Emphasize: ' + ', '.join(match_analysis['strengths'])
                },
                {
                    'step': 3,
                    'action': 'Prepare cover letter',
                    'details': 'Include matched skills and address skill gaps'
                },
                {
                    'step': 4,
                    'action': 'Apply on platform',
                    'details': f"URL: {job.get('url', 'Check email')}"
                }
            ],
            'matched_skills': match_analysis['matched_skills'],
            'missing_skills': match_analysis['missing_skills'],
            'talking_points': [
                f"Experience with {match_analysis['matched_skills'][0]}" if match_analysis['matched_skills'] else None,
                f"Track record in {self.resume_data.get('experience', [{}])[0].get('company', 'tech')}" if self.resume_data.get('experience') else None,
                "Strong problem-solving and system design skills"
            ]
        }
        
        return plan
    
    def prepare_cover_letter_outline(self, job: Dict) -> str:
        """Generate cover letter outline"""
        personal_info = self.resume_data.get('personal_info', {})
        experience = self.resume_data.get('experience', [])
        
        outline = f"""
COVER LETTER OUTLINE
{'='*60}

Dear Hiring Manager,

[OPENING]
I am writing to express my strong interest in the {job.get('title', 'position')} role at {job.get('company', 'your company')}.
With my {self._years_of_experience()} years of experience in software development and proven expertise in {self._top_skills()}, 
I am confident in my ability to contribute significantly to your team.

[WHY THEM]
Your company's focus on {self._identify_company_focus(job)} aligns perfectly with my professional goals and values.

[YOUR EXPERIENCE]
In my current role at {experience[0].get('company', 'my previous company') if experience else 'my current company'}, 
I have successfully {experience[0].get('achievements', ['delivered quality solutions'])[0] if experience and experience[0].get('achievements') else 'delivered quality solutions'}.
This experience has equipped me with the skills required for this position.

[KEY ACHIEVEMENTS]
• {experience[0].get('achievements', ['Led technical initiatives'])[0] if experience and experience[0].get('achievements') else 'Led technical initiatives'}
• Strong background in system design and software architecture
• Proven track record of delivering high-impact solutions

[CLOSING]
I would welcome the opportunity to discuss how my skills and experience can contribute to your team's success.
Thank you for considering my application.

Sincerely,
{personal_info.get('name', 'Your Name')}

{'='*60}

✅ STEPS TO CUSTOMIZE:
1. Replace [OPENING] with 1-2 sentences specific to the job
2. Research company mission and update [WHY THEM]
3. Update [YOUR EXPERIENCE] with most relevant role
4. Update [KEY ACHIEVEMENTS] with specific metrics
5. Add personal touch and technical depth in [CLOSING]
"""
        
        return outline
    
    def _years_of_experience(self) -> str:
        """Calculate years of experience"""
        exp_count = len(self.resume_data.get('experience', []))
        if exp_count >= 5:
            return "5+"
        elif exp_count >= 3:
            return "3-5"
        else:
            return str(exp_count)
    
    def _top_skills(self) -> str:
        """Get top skills as string"""
        skills_dict = self.resume_data.get('skills', {})
        if not skills_dict:
            return "software development"
        
        top_skills = []
        for skill_list in list(skills_dict.values())[:2]:
            top_skills.extend(skill_list[:2])
        
        return ', '.join(top_skills[:3]) if top_skills else "software development"
    
    def _identify_company_focus(self, job: Dict) -> str:
        """Identify company focus from job description"""
        description = (job.get('description', '') + ' ' + job.get('title', '')).lower()
        
        if 'healthcare' in description:
            return "healthcare technology"
        elif 'fintech' in description or 'trading' in description or 'finance' in description:
            return "financial technology"
        elif 'saas' in description or 'cloud' in description:
            return "cloud/SaaS solutions"
        elif 'mobile' in description:
            return "mobile applications"
        else:
            return "innovative technology solutions"
    
    def save_application(self, job: Dict, match_score: float, cover_letter: str = "", status: str = "prepared"):
        """Save application to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT OR REPLACE INTO applications
                (job_id, job_title, company, location, job_url, match_score, 
                 cover_letter, application_date, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                job.get('id', job.get('url', '')),
                job.get('title', ''),
                job.get('company', ''),
                job.get('location', ''),
                job.get('url', ''),
                match_score,
                cover_letter,
                datetime.now().isoformat(),
                status
            ))
            
            conn.commit()
            return True
        except Exception as e:
            print(f"Error saving application: {e}")
            return False
        finally:
            conn.close()
    
    def get_application_stats(self) -> Dict[str, Any]:
        """Get application statistics"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM applications')
        total = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM applications WHERE status = "applied"')
        applied = cursor.fetchone()[0]
        
        cursor.execute('SELECT AVG(match_score) FROM applications')
        avg_score = cursor.fetchone()[0] or 0
        
        cursor.execute('SELECT MAX(match_score) FROM applications')
        best_match = cursor.fetchone()[0] or 0
        
        conn.close()
        
        return {
            'total_prepared': total,
            'applied': applied,
            'avg_match_score': round(avg_score, 1),
            'best_match_score': round(best_match, 1),
            'pending': total - applied
        }
    
    def generate_application_report(self, limit: int = 10) -> str:
        """Generate detailed application report"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT job_title, company, match_score, status
            FROM applications
            ORDER BY match_score DESC
            LIMIT ?
        ''', (limit,))
        
        rows = cursor.fetchall()
        conn.close()
        
        report = "\n📊 APPLICATION REPORT\n"
        report += "="*80 + "\n"
        
        for title, company, score, status in rows:
            status_emoji = "✅" if status == "applied" else "📝"
            report += f"{status_emoji} {title} @ {company} (Score: {score}%)\n"
        
        stats = self.get_application_stats()
        report += "\n" + "="*80 + "\n"
        report += f"Total Applications: {stats['total_prepared']}\n"
        report += f"Applied: {stats['applied']}\n"
        report += f"Average Match Score: {stats['avg_match_score']}%\n"
        report += f"Best Match: {stats['best_match_score']}%\n"
        
        return report
