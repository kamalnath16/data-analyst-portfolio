"""
=============================================================================
🚀 SIGNED-IN BROWSER LAUNCHER & AI ASSISTANT - KAMALNATH V
Author: Kamalnath V (Data Analyst)
Tech Stack: Python 3.10+, Microsoft Edge Native Integration
=============================================================================
"""

import sys
import os
import time
import datetime
import subprocess

# Candidate Profile
PORTFOLIO_URL = "https://kamalnath16.github.io/data-analyst-portfolio/"
RESUME_PATH = os.path.abspath("Kamalnath_V_Data_Analyst_Resume.html")
TRACKER_FILE = "job_application_tracker.md"

LINKEDIN_JOBS_URL = "https://www.linkedin.com/jobs/search/?keywords=Data%20Analyst&location=Bengaluru%2C%20Karnataka%2C%20India&f_AL=true"

def log_application(company, role):
    today = datetime.date.today().strftime("%Y-%m-%d")
    entry = f"| {today} | {company} | {role} | Bengaluru/Hosur | LinkedIn | Applied | Direct Signed-In Session |\n"
    try:
        with open(TRACKER_FILE, "a", encoding="utf-8") as f:
            f.write(entry)
        print(f"[✔] Application saved to '{TRACKER_FILE}'.")
    except Exception as e:
        print(f"[!] Log error: {e}")

def main():
    print("=" * 75)
    print(" 🚀 SIGNED-IN BROWSER AI LAUNCHER (DIRECT LINKEDIN ASSISTANT)")
    print("=" * 75)
    print(f"[+] Candidate Profile: Kamalnath V")
    print(f"[+] Live 3D Portfolio: {PORTFOLIO_URL}")
    print(f"[+] Resume HTML Path:  {RESUME_PATH}")
    print("-" * 75)
    
    print("\n[+] Opening LinkedIn directly inside your SIGNED-IN Microsoft Edge browser...")
    
    # Launch main Microsoft Edge browser directly (Where user is ALREADY signed in!)
    cmd = f'start msedge "{LINKEDIN_JOBS_URL}"'
    os.system(cmd)
    
    print("[✔] Launched! Look at your Microsoft Edge browser window.")
    print("    You are 100% signed in as 'Kamalnath v' with zero login popups!")
    print("    Click 'Easy Apply' on any job to apply in 1 second!\n")
    
    while True:
        choice = input("Log an applied job to tracker? (Type 'y' or 'exit'): ").strip().lower()
        if choice == 'y':
            company = input("Enter Company Name: ").strip()
            role = input("Enter Role Title (default: Data Analyst): ").strip() or "Data Analyst"
            log_application(company, role)
        elif choice in ['exit', 'n', 'q']:
            print("Exiting assistant. Good luck!")
            break

if __name__ == '__main__':
    main()
