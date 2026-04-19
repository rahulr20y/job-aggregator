# Job Search Configuration Profiles
# Use different profiles for different search scenarios

# ============================================================
# PROFILE 1: DATA SCIENCE ROLES (US-based, High Salary)
# ============================================================
# Usage: Copy to config.py or use CLI:
# python3 job_search_cli.py --role "Data Scientist" "Machine Learning Engineer" \
#   --location "Anywhere" --min-salary 120000 --currency USD \
#   --keywords "Python,TensorFlow,PyTorch,Deep Learning"

DATA_SCIENCE_CONFIG = {
    'JOB_ROLES': ["Data Scientist", "Machine Learning Engineer", "AI Engineer"],
    'LOCATION': "Anywhere",
    'KEYWORDS': ["Python", "TensorFlow", "PyTorch", "Data Science", "Machine Learning"],
    'SALARY_CURRENCY': "USD",
    'MIN_SALARY': 120000,
    'REMOTE_PREFERENCE': True,
    'WORK_TYPE': ["Full-time"]
}

# ============================================================
# PROFILE 2: DEVOPS/CLOUD ROLES (Remote, Global)
# ============================================================
# Usage:
# python3 job_search_cli.py --role "DevOps Engineer" "Cloud Architect" \
#   --location "Remote" --currency USD --min-salary 100000 \
#   --keywords "Kubernetes,Docker,AWS,Terraform,CI/CD"

DEVOPS_CONFIG = {
    'JOB_ROLES': ["DevOps Engineer", "Cloud Architect", "SRE", "Infrastructure Engineer"],
    'LOCATION': "Remote",
    'KEYWORDS': ["Kubernetes", "Docker", "AWS", "Terraform", "CI/CD", "Jenkins"],
    'SALARY_CURRENCY': "USD",
    'MIN_SALARY': 100000,
    'REMOTE_PREFERENCE': True,
    'WORK_TYPE': ["Full-time"]
}

# ============================================================
# PROFILE 3: JUNIOR DEVELOPERS (Flexible Salary, Learning Focus)
# ============================================================
# Usage:
# python3 job_search_cli.py --role "Junior Developer" "Frontend Developer" \
#   --location "Remote" --currency USD --min-salary 50000 \
#   --level "Junior" --keywords "JavaScript,React,Vue,CSS,HTML"

JUNIOR_DEV_CONFIG = {
    'JOB_ROLES': ["Junior Developer", "Frontend Developer", "Web Developer"],
    'LOCATION': "Remote",
    'KEYWORDS': ["JavaScript", "React", "Vue", "CSS", "HTML", "Git"],
    'SALARY_CURRENCY': "USD",
    'MIN_SALARY': 50000,
    'MIN_EXPERIENCE': 0,
    'REMOTE_PREFERENCE': True,
    'WORK_TYPE': ["Full-time", "Internship"]
}

# ============================================================
# PROFILE 4: INDIA-BASED ROLES (INR Salary)
# ============================================================
# Usage:
# python3 job_search_cli.py --role "Full Stack Developer" \
#   --location "Remote" "Bangalore" "Hyderabad" \
#   --currency INR --min-salary 3000000 \
#   --keywords "Python,Django,React,PostgreSQL"

INDIA_CONFIG = {
    'JOB_ROLES': ["Full Stack Developer", "Python Developer", "MERN Developer"],
    'LOCATION': "Bangalore",  # Or Remote, Hyderabad, Pune, Delhi
    'KEYWORDS': ["Python", "Django", "React", "Node.js", "PostgreSQL"],
    'SALARY_CURRENCY': "INR",
    'MIN_SALARY': 3000000,  # 30 LPA
    'MAX_SALARY': 0,  # No limit
    'REMOTE_PREFERENCE': True,
    'WORK_TYPE': ["Full-time"]
}

# ============================================================
# PROFILE 5: SENIOR/LEADERSHIP ROLES (Executive Focus)
# ============================================================
# Usage:
# python3 job_search_cli.py --role "Engineering Manager" "Tech Lead" "CTO" \
#   --location "Anywhere" --currency USD --min-salary 150000 \
#   --level "Senior" --keywords "Leadership,Architecture,Mentoring"

SENIOR_CONFIG = {
    'JOB_ROLES': ["Engineering Manager", "Tech Lead", "Principal Engineer", "Architect"],
    'LOCATION': "Anywhere",
    'KEYWORDS': ["Leadership", "Architecture", "Mentoring", "Strategy"],
    'SALARY_CURRENCY': "USD",
    'MIN_SALARY': 150000,
    'MIN_EXPERIENCE': 8,
    'REMOTE_PREFERENCE': False,  # Willing to relocate
    'WORK_TYPE': ["Full-time"]
}

# ============================================================
# PROFILE 6: FLEXIBLE/STARTUP ROLES (Any Experience Level)
# ============================================================
# Usage:
# python3 job_search_cli.py --role "Software Engineer" \
#   --location "Remote" --currency USD --min-salary 60000 \
#   --keywords "startup,fast-paced,innovation"

STARTUP_CONFIG = {
    'JOB_ROLES': ["Software Engineer", "Full Stack Developer", "Product Engineer"],
    'LOCATION': "Remote",
    'KEYWORDS': ["startup", "fast-paced", "innovation", "equity"],
    'SALARY_CURRENCY': "USD",
    'MIN_SALARY': 60000,
    'MIN_EXPERIENCE': 0,
    'REMOTE_PREFERENCE': True,
    'WORK_TYPE': ["Full-time", "Contract"]
}

# ============================================================
# PROFILE 7: FRONTEND-FOCUSED ROLES (UI/UX Engineers)
# ============================================================
# Usage:
# python3 job_search_cli.py --role "Frontend Engineer" "UI Developer" \
#   --location "Remote" --currency USD --min-salary 80000 \
#   --keywords "React,Vue,Angular,TypeScript,CSS-in-JS"

FRONTEND_CONFIG = {
    'JOB_ROLES': ["Frontend Engineer", "React Developer", "Vue Developer", "UI Developer"],
    'LOCATION': "Remote",
    'KEYWORDS': ["React", "Vue", "Angular", "TypeScript", "CSS", "Web Performance"],
    'SALARY_CURRENCY': "USD",
    'MIN_SALARY': 80000,
    'REMOTE_PREFERENCE': True,
    'WORK_TYPE': ["Full-time"]
}

# ============================================================
# PROFILE 8: BACKEND/API FOCUSED ROLES
# ============================================================
# Usage:
# python3 job_search_cli.py --role "Backend Engineer" "API Developer" \
#   --location "Remote" --currency USD --min-salary 90000 \
#   --keywords "Python,Java,Node.js,REST,Microservices,PostgreSQL"

BACKEND_CONFIG = {
    'JOB_ROLES': ["Backend Engineer", "API Developer", "Server Engineer"],
    'LOCATION': "Remote",
    'KEYWORDS': ["Python", "Java", "Node.js", "REST", "Microservices", "Database"],
    'SALARY_CURRENCY': "USD",
    'MIN_SALARY': 90000,
    'REMOTE_PREFERENCE': True,
    'WORK_TYPE': ["Full-time"]
}

# ============================================================
# HOW TO USE PROFILES:
# ============================================================
# Option 1: Copy profile values to config.py
# Option 2: Use CLI for quick searches (RECOMMENDED)
#   python3 job_search_cli.py --role "Data Scientist" --min-salary 120000 --currency USD
# Option 3: Create custom environment-based configs
