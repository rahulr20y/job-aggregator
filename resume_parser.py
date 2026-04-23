"""
Dynamic Resume Parser
Parses any resume (PDF, TXT, DOC) and extracts structured information
"""

import re
import json
from typing import Dict, List, Any
import os

class ResumeParser:
    """Parse any resume and extract structured information"""
    
    def __init__(self, resume_path: str = None, resume_text: str = None):
        """
        Initialize parser with resume file or text
        
        Args:
            resume_path: Path to resume file (PDF, TXT, DOCX)
            resume_text: Raw resume text (if file not available)
        """
        self.resume_path = resume_path
        self.resume_text = resume_text
        self.parsed_data = {}
        
        if resume_path and os.path.exists(resume_path):
            self.resume_text = self._extract_text_from_file(resume_path)
        
        if self.resume_text:
            self.parse()
    
    def _extract_text_from_file(self, file_path: str) -> str:
        """Extract text from resume file"""
        if file_path.endswith('.txt'):
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        elif file_path.endswith('.pdf'):
            try:
                import PyPDF2
                with open(file_path, 'rb') as f:
                    reader = PyPDF2.PdfReader(f)
                    text = ""
                    for page in reader.pages:
                        text += page.extract_text()
                    return text
            except ImportError:
                print("Install PyPDF2: pip install PyPDF2")
                return ""
        elif file_path.endswith(('.docx', '.doc')):
            try:
                from docx import Document
                doc = Document(file_path)
                return '\n'.join([para.text for para in doc.paragraphs])
            except ImportError:
                print("Install python-docx: pip install python-docx")
                return ""
        return ""
    
    def parse(self) -> Dict[str, Any]:
        """Parse resume and extract all information"""
        if not self.resume_text:
            return {}
        
        self.parsed_data = {
            'personal_info': self._extract_personal_info(),
            'summary': self._extract_summary(),
            'experience': self._extract_experience(),
            'education': self._extract_education(),
            'skills': self._extract_skills(),
            'certifications': self._extract_certifications(),
            'projects': self._extract_projects(),
            'achievements': self._extract_achievements(),
            'raw_text': self.resume_text
        }
        
        return self.parsed_data
    
    def _extract_personal_info(self) -> Dict[str, str]:
        """Extract name, email, phone, location"""
        info = {}
        
        # Extract name (usually first meaningful line)
        lines = self.resume_text.split('\n')
        for line in lines[:5]:
            if line.strip() and len(line.strip()) < 50:
                info['name'] = line.strip()
                break
        
        # Extract email
        email_pattern = r'[\w\.-]+@[\w\.-]+\.\w+'
        email_match = re.search(email_pattern, self.resume_text)
        if email_match:
            info['email'] = email_match.group(0)
        
        # Extract phone
        phone_pattern = r'\+?\d{1,3}[\s\-]?\d{3,4}[\s\-]?\d{3,4}[\s\-]?\d{4}'
        phone_match = re.search(phone_pattern, self.resume_text)
        if phone_match:
            info['phone'] = phone_match.group(0).strip()
        
        # Extract location
        location_keywords = ['bangalore', 'mumbai', 'delhi', 'hyderabad', 'pune', 
                           'bengaluru', 'india', 'usa', 'london', 'remote']
        for keyword in location_keywords:
            if keyword.lower() in self.resume_text.lower():
                for line in self.resume_text.split('\n'):
                    if keyword.lower() in line.lower() and len(line) < 100:
                        info['location'] = line.strip()
                        break
        
        return info
    
    def _extract_summary(self) -> str:
        """Extract professional summary if present"""
        summary_keywords = ['summary', 'objective', 'about', 'profile']
        
        for keyword in summary_keywords:
            pattern = f'{keyword}:?\\s*(.{{1,300}})'
            match = re.search(pattern, self.resume_text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        return ""
    
    def _extract_experience(self) -> List[Dict[str, str]]:
        """Extract work experience"""
        experiences = []
        
        # Look for experience section
        exp_section = re.search(
            r'(experience|work\s+history|professional\s+experience)[\s\S]*?(?=education|skills|certification|$)',
            self.resume_text,
            re.IGNORECASE
        )
        
        if not exp_section:
            return experiences
        
        exp_text = exp_section.group(0)
        
        # Split by company/role patterns
        job_blocks = re.split(r'\n(?=[A-Z][A-Z\s]+\||\d{4}|\w+\s+\d{4})', exp_text)
        
        for block in job_blocks:
            if len(block.strip()) < 20:
                continue
            
            job = {}
            
            # Extract company name
            company_match = re.search(r'^([A-Z][A-Za-z\s&\.,-]+)\s*\|', block, re.MULTILINE)
            if company_match:
                job['company'] = company_match.group(1).strip()
            
            # Extract job title
            title_match = re.search(r'(senior|junior|lead|principal|\w+)?\s*(engineer|developer|architect|manager|analyst|consultant)', 
                                   block, re.IGNORECASE)
            if title_match:
                job['title'] = title_match.group(0).strip()
            
            # Extract dates
            date_match = re.search(r'(\w+\s+\d{4})\s*[-–]\s*(\w+\s+\d{4}|present)', block)
            if date_match:
                job['start_date'] = date_match.group(1)
                job['end_date'] = date_match.group(2)
            
            # Extract location
            location_match = re.search(r'\|\s*([A-Za-z\s,]+(?:Karnataka|Maharashtra|Uttar Pradesh|Delhi|India|USA|UK))', 
                                      block)
            if location_match:
                job['location'] = location_match.group(1).strip()
            
            # Extract achievements (bullet points)
            achievements = re.findall(r'[•\-\*]\s*(.{20,200}?)(?=[•\-\*]|$)', block)
            if achievements:
                job['achievements'] = [a.strip() for a in achievements if len(a.strip()) > 10]
            
            if job.get('title') or job.get('company'):
                experiences.append(job)
        
        return experiences
    
    def _extract_education(self) -> List[Dict[str, str]]:
        """Extract education"""
        education = []
        
        # Look for education section
        edu_section = re.search(
            r'(education|academics?)[\s\S]*?(?=skills|experience|certification|$)',
            self.resume_text,
            re.IGNORECASE
        )
        
        if not edu_section:
            return education
        
        edu_text = edu_section.group(0)
        
        # Extract degree and institution
        degree_pattern = r'(bachelor|master|b\.?tech|m\.?tech|b\.?sc|m\.?sc|phd|diploma).*?in\s+([A-Za-z\s&]+)'
        degree_matches = re.finditer(degree_pattern, edu_text, re.IGNORECASE)
        
        for match in degree_matches:
            edu = {
                'degree': match.group(1).strip(),
                'field': match.group(2).strip()
            }
            
            # Find institution
            lines = edu_text.split('\n')
            for i, line in enumerate(lines):
                if match.group(0) in line and i > 0:
                    inst_line = lines[i-1].strip()
                    if inst_line and len(inst_line) < 100:
                        edu['institution'] = inst_line
                    break
            
            # Extract GPA/marks
            gpa_match = re.search(r'(gpa|cgpa|cpi)[\s:]*([\d\.]+)', edu_text, re.IGNORECASE)
            if gpa_match:
                edu['gpa'] = gpa_match.group(2)
            
            education.append(edu)
        
        return education
    
    def _extract_skills(self) -> Dict[str, List[str]]:
        """Extract skills grouped by category"""
        skills = {}
        
        # Look for skills section
        skills_section = re.search(
            r'skills[\s\S]*?(?=experience|education|project|certification|$)',
            self.resume_text,
            re.IGNORECASE
        )
        
        if not skills_section:
            return skills
        
        skills_text = skills_section.group(0)
        
        # Common skill categories
        categories = {
            'programming': ['java', 'python', 'javascript', 'c\+\+', 'c#', 'go', 'rust', 'ruby', 'php', 'scala'],
            'frameworks': ['spring', 'react', 'angular', 'vue', 'django', 'flask', 'fastapi', 'node', 'express', 'nestjs'],
            'databases': ['sql', 'mysql', 'postgres', 'mongodb', 'redis', 'elasticsearch', 'dynamodb', 'cassandra'],
            'devops': ['docker', 'kubernetes', 'aws', 'gcp', 'azure', 'jenkins', 'gitlab', 'github', 'terraform'],
            'testing': ['junit', 'pytest', 'selenium', 'cucumber', 'jmeter', 'postman', 'rest assured'],
            'tools': ['git', 'jira', 'confluence', 'maven', 'gradle', 'npm', 'yarn', 'linux']
        }
        
        for category, keywords in categories.items():
            found_skills = []
            for keyword in keywords:
                if re.search(rf'\b{keyword}\b', skills_text, re.IGNORECASE):
                    found_skills.append(keyword.replace('\\', ''))
            
            if found_skills:
                skills[category] = list(set(found_skills))
        
        return skills
    
    def _extract_certifications(self) -> List[str]:
        """Extract certifications"""
        certifications = []
        
        cert_section = re.search(
            r'(certification|certified)[\s\S]*?(?=skills|experience|education|$)',
            self.resume_text,
            re.IGNORECASE
        )
        
        if not cert_section:
            return certifications
        
        cert_text = cert_section.group(0)
        
        # Extract certification names
        cert_pattern = r'[•\-\*]\s*([A-Z][A-Za-z0-9\s\-&\.]+)(?:\(|\||$)'
        matches = re.findall(cert_pattern, cert_text)
        
        certifications = [m.strip() for m in matches if len(m.strip()) > 5]
        
        return certifications
    
    def _extract_projects(self) -> List[Dict[str, str]]:
        """Extract projects"""
        projects = []
        
        proj_section = re.search(
            r'(project|side\s+hustle)[\s\S]*?(?=education|certification|skills|$)',
            self.resume_text,
            re.IGNORECASE
        )
        
        if not proj_section:
            return projects
        
        proj_text = proj_section.group(0)
        
        # Split by project titles (usually capitalized)
        proj_blocks = re.split(r'\n(?=[A-Z][A-Za-z\s\|]+)', proj_text)
        
        for block in proj_blocks[1:]:  # Skip the "PROJECTS" header
            if len(block.strip()) < 20:
                continue
            
            project = {}
            
            # Extract project name
            title_match = re.search(r'^([A-Z][A-Za-z0-9\s&\-]+)', block)
            if title_match:
                project['name'] = title_match.group(1).strip()
            
            # Extract description
            desc = block[len(title_match.group(0)):].strip() if title_match else block.strip()
            desc = desc.replace('|', '\n').replace('•', '\n').strip()
            if desc:
                project['description'] = desc[:300]  # First 300 chars
            
            if project.get('name'):
                projects.append(project)
        
        return projects
    
    def _extract_achievements(self) -> List[str]:
        """Extract key achievements"""
        achievements = []
        
        # Look for achievement section
        achieve_section = re.search(
            r'(achievement|award|recognition)[\s\S]*?(?=experience|education|skills|$)',
            self.resume_text,
            re.IGNORECASE
        )
        
        if achieve_section:
            achieve_text = achieve_section.group(0)
            achievement_items = re.findall(r'[•\-\*]\s*(.{15,200}?)(?=[•\-\*]|$)', achieve_text)
            achievements = [a.strip() for a in achievement_items if len(a.strip()) > 10]
        
        return achievements
    
    def get_all_skills_flat(self) -> List[str]:
        """Get all skills as flat list"""
        all_skills = []
        skills_dict = self.parsed_data.get('skills', {})
        for skill_list in skills_dict.values():
            all_skills.extend(skill_list)
        return list(set(all_skills))
    
    def to_json(self) -> str:
        """Export parsed data as JSON"""
        exportable = {
            'personal_info': self.parsed_data.get('personal_info', {}),
            'summary': self.parsed_data.get('summary', ''),
            'experience': self.parsed_data.get('experience', []),
            'education': self.parsed_data.get('education', []),
            'skills': self.parsed_data.get('skills', {}),
            'certifications': self.parsed_data.get('certifications', []),
            'projects': self.parsed_data.get('projects', []),
            'achievements': self.parsed_data.get('achievements', [])
        }
        return json.dumps(exportable, indent=2)
    
    def print_summary(self):
        """Print parsed resume summary"""
        print("\n" + "="*80)
        print("📄 RESUME PARSED SUCCESSFULLY")
        print("="*80)
        
        # Personal info
        info = self.parsed_data.get('personal_info', {})
        print(f"\n👤 {info.get('name', 'Unknown')}")
        if info.get('email'):
            print(f"   📧 {info['email']}")
        if info.get('phone'):
            print(f"   📱 {info['phone']}")
        if info.get('location'):
            print(f"   📍 {info['location']}")
        
        # Experience
        exp = self.parsed_data.get('experience', [])
        print(f"\n💼 Experience: {len(exp)} roles")
        for e in exp[:3]:
            print(f"   • {e.get('title', 'Unknown')} @ {e.get('company', 'Unknown')}")
        
        # Education
        edu = self.parsed_data.get('education', [])
        print(f"\n🎓 Education: {len(edu)} degree(s)")
        for e in edu:
            print(f"   • {e.get('degree', 'Unknown')} in {e.get('field', 'Unknown')}")
        
        # Skills
        skills = self.parsed_data.get('skills', {})
        print(f"\n🛠️  Skills: {len(self.get_all_skills_flat())} total")
        for category, skill_list in list(skills.items())[:3]:
            print(f"   • {category}: {', '.join(skill_list[:5])}")
        
        print("\n" + "="*80)
