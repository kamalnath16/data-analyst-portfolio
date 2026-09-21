"""
=============================================================================
AUTOMATED JOB APPLICATION ASSISTANT & TRACKER SCRIPT - KAMALNATH V
Author: Kamalnath V (Data Analyst)
Stack: Python 3.10+, Webbrowser, System Automation & Logger
=============================================================================
"""

import sys
import os
import time
import datetime
import webbrowser

# User Profile Configuration
APPLICANT_PROFILE = {
    "full_name": "Kamalnath V",
    "email": "kamalnaath93@gmail.com",
    "phone": "+91 9345995478",
    "location": "Hosur, Tamil Nadu, India",
    "portfolio_url": "https://kamalnath16.github.io/data-analyst-portfolio/",
    "github_url": "https://github.com/kamalnath16",
    "linkedin_url": "https://linkedin.com",
    "resume_path": r"C:\Users\kamal\.gemini\antigravity\scratch\kamalnath-3d-portfolio\Kamalnath_V_Data_Analyst_Resume.html"
}

# Pre-Filtered Job Search Links (Filtered for Data Analyst & BI Roles)
JOB_PORTALS = {
    "1": {
        "name": "LinkedIn - Data Analyst Easy Apply (Bengaluru / Remote)",
        "url": "https://www.linkedin.com/jobs/search/?keywords=Data%20Analyst&location=Bengaluru%2C%20Karnataka%2C%20India&f_AL=true"
    },
    "2": {
        "name": "Naukri.com - Data Analyst Roles (Tamil Nadu & Karnataka)",
        "url": "https://www.naukri.com/data-analyst-jobs-in-bengaluru-bangalore-chennai"
    },
    "3": {
        "name": "Indeed.in - Junior BI & Data Analyst Jobs",
        "url": "https://in.indeed.com/jobs?q=Data+Analyst&l=Bengaluru%2C+Karnataka"
    },
    "4": {
        "name": "LinkedIn - Hiring Managers Outreach Search",
        "url": "https://www.linkedin.com/search/results/people/?keywords=Data%20Analytics%20Hiring%20Manager"
    }
}

def log_application(company_name, role_title, platform):
    """Automatically appends applied job details into job_application_tracker.md."""
    tracker_file = r"C:\Users\kamal\.gemini\antigravity\scratch\kamalnath-3d-portfolio\job_application_tracker.md"
    today_str = datetime.date.today().strftime("%Y-%m-%d")
    
    log_entry = f"| {today_str} | {company_name} | {role_title} | Bengaluru/Hosur | {platform} | Applied | Auto-logged via Script |\n"
    
    if os.path.exists(tracker_file):
        with open(tracker_file, "a", encoding="utf-8") as f:
            f.write(log_entry)
        print(f"[✔] Successfully logged application to '{tracker_file}'.")
    else:
        print("[!] Tracker file not found.")

def main():
    print("=" * 70)
    print(" 🚀 KAMALNATH V - AUTOMATED JOB SEARCH & APPLICATION ASSISTANT")
    print("=" * 70)
    print(f"Profile Loaded: {APPLICANT_PROFILE['full_name']} ({APPLICANT_PROFILE['email']})")
    print(f"Portfolio URL:  {APPLICANT_PROFILE['portfolio_url']}")
    print(f"Resume Path:    {APPLICANT_PROFILE['resume_path']}")
    print("-" * 70)
    
    while True:
        print("\nSelect an action:")
        print("1. Launch LinkedIn Easy Apply Jobs (Data Analyst)")
        print("2. Launch Naukri.com Pre-Filtered Jobs")
        print("3. Launch Indeed.in Pre-Filtered Jobs")
        print("4. Launch LinkedIn Hiring Managers Search")
        print("5. Log a New Job Application into Tracker")
        print("6. Exit")
        
        choice = input("\nEnter choice (1-6): ").strip()
        
        if choice in JOB_PORTALS:
            portal = JOB_PORTALS[choice]
            print(f"\n[+] Opening {portal['name']} in your default browser...")
            webbrowser.open(portal["url"])
            
            # Prompt to log application
            log_choice = input("Would you like to log an application from this session? (y/n): ").strip().lower()
            if log_choice == 'y':
                company = input("Enter Company Name: ").strip()
                role = input("Enter Role Title (e.g. Data Analyst): ").strip()
                log_application(company, role, portal['name'].split()[0])
                
        elif choice == "5":
            company = input("Enter Company Name: ").strip()
            role = input("Enter Role Title: ").strip()
            platform = input("Enter Platform (LinkedIn/Naukri/Indeed): ").strip()
            log_application(company, role, platform)
            
        elif choice == "6":
            print("\n[+] Exiting Job Application Assistant. Good luck with your job search!")
            break
        else:
            print("[!] Invalid selection. Please choose 1-6.")

if __name__ == '__main__':
    main()
