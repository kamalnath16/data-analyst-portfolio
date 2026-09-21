"""
=============================================================================
🤖 HIGH-END AI BROWSER AUTOMATION AGENT - LINKEDIN PERSISTENT SESSION AUTO-FILLER
Author: Kamalnath V (Data Analyst)
Tech Stack: Python 3.10+, Playwright Persistent Context (Edge/Chrome Profile)
=============================================================================
"""

import sys
import os
import time
import json
import datetime
import subprocess

# -----------------------------------------------------------------------------
# 1. APPLICANT AI KNOWLEDGE BASE & PROFILE DATA
# -----------------------------------------------------------------------------
AI_KNOWLEDGE_BASE = {
    "first_name": "Kamalnath",
    "last_name": "V",
    "full_name": "Kamalnath V",
    "email": "kamalnaath93@gmail.com",
    "phone": "9345995478",
    "phone_country_code": "+91",
    "location": "Hosur, Tamil Nadu, India",
    "city": "Hosur",
    "state": "Tamil Nadu",
    "country": "India",
    "postal_code": "635109",
    
    # Portfolio & Social Links
    "portfolio": "https://kamalnath16.github.io/data-analyst-portfolio/",
    "github": "https://github.com/kamalnath16",
    "linkedin": "https://www.linkedin.com/in/kamalnath-v-99a374286/",
    
    # Career Details
    "job_title": "Data Analyst",
    "years_experience": "1",
    "current_company": "Independent Data Science Projects",
    "education": "Bachelor of Science in Data Science (2023 - 2026)",
    "university": "Discover College of Arts and Science",
    "skills": "SQL, PostgreSQL, MySQL, Python, Pandas, NumPy, Scikit-learn, Power BI, DAX, Tableau, EDA, Window Functions, ETL",
    "notice_period": "Immediate / 0 Days",
    "expected_ctc": "Negotiable / Standard Market Rate",
    "work_authorization": "Yes / India",
    
    # Resume Attachment Path
    "resume_path": os.path.abspath("Kamalnath_V_Data_Analyst_Resume.html"),
    
    # Executive Bio Statement
    "cover_letter_short": (
        "Detail-oriented Data Analyst skilled in SQL (PostgreSQL), Python, and Power BI. "
        "Built 3 end-to-end analytics case studies, including a retail sales analysis uncovering "
        "$1.25L in avoidable losses and flagging $42.5K in duplicate vendor billing. "
        "View my 3D live portfolio at https://kamalnath16.github.io/data-analyst-portfolio/"
    )
}

FIELD_MAP = {
    "name": "full_name",
    "first_name": "first_name",
    "fname": "first_name",
    "last_name": "last_name",
    "lname": "last_name",
    "email": "email",
    "phone": "phone",
    "mobile": "phone",
    "location": "location",
    "city": "city",
    "portfolio": "portfolio",
    "website": "portfolio",
    "github": "github",
    "linkedin": "linkedin",
    "skills": "skills",
    "notice": "notice_period",
    "experience": "years_experience"
}

class AIJobApplicationAgent:
    def __init__(self):
        self.profile = AI_KNOWLEDGE_BASE
        self.tracker_file = "job_application_tracker.md"
        # User Data Directory for Microsoft Edge (Signed-in session)
        self.edge_user_data = os.path.expanduser(r"~\AppData\Local\Microsoft\Edge\User Data")
        
    def print_banner(self):
        print("=" * 75)
        print(" 🤖 HIGH-END AI JOB APPLICATION AUTOMATION AGENT")
        print("    Status: ACTIVE (CONNECTED TO YOUR SIGNED-IN EDGE PROFILE)")
        print("=" * 75)
        print(f"[AI Profile] Candidate: {self.profile['full_name']} | Email: {self.profile['email']}")
        print(f"[AI Profile] LinkedIn:  {self.profile['linkedin']}")
        print(f"[AI Profile] Portfolio: {self.profile['portfolio']}")
        print("-" * 75)

    def match_form_field(self, field_name_or_id):
        clean_name = field_name_or_id.lower().replace("-", "_").replace(" ", "_")
        for pattern, profile_key in FIELD_MAP.items():
            if pattern in clean_name:
                return self.profile.get(profile_key, "")
        return ""

    def run_persistent_edge_session(self, target_url=None):
        from playwright.sync_api import sync_playwright
        
        url = target_url or "https://www.linkedin.com/jobs/search/?keywords=Data%20Analyst&location=Bengaluru%2C%20Karnataka%2C%20India&f_AL=true"
        
        print(f"[+] Launching Browser with YOUR SIGNED-IN EDGE SESSION...")
        
        with sync_playwright() as p:
            try:
                # Launching persistent context attached to signed-in Edge Profile
                context = p.chromium.launch_persistent_context(
                    user_data_dir=self.edge_user_data,
                    channel="msedge",
                    headless=False,
                    args=["--start-maximized"]
                )
                page = context.pages[0] if context.pages else context.new_page()
                
                print(f"[+] Navigating AI Agent to: {url}")
                page.goto(url)
                
                print("[+] AI Agent scanning DOM for job application forms...")
                page.wait_for_timeout(4000)
                
                # Auto Fill Input Fields
                inputs = page.query_selector_all("input, textarea")
                filled_count = 0
                for inp in inputs:
                    name_attr = inp.get_attribute("name") or inp.get_attribute("id") or inp.get_attribute("placeholder") or ""
                    matched_val = self.match_form_field(name_attr)
                    if matched_val:
                        try:
                            inp.fill(matched_val)
                            filled_count += 1
                            print(f"    [✔] Auto-filled field '{name_attr}' -> '{matched_val[:25]}...'")
                        except Exception:
                            pass
                            
                print(f"[✔] AI Agent ready! Session active as '{self.profile['full_name']}'.")
                print("[+] Browser session will remain open for 5 minutes. Apply & submit jobs freely!")
                page.wait_for_timeout(300000) # Keep open for 5 mins
                context.close()
            except Exception as e:
                print(f"[!] Persistent launch notice: {e}")
                print("[+] Falling back to Smart Browser Mode...")
                import webbrowser
                webbrowser.open(url)

def main():
    agent = AIJobApplicationAgent()
    agent.print_banner()
    agent.run_persistent_edge_session()

if __name__ == '__main__':
    main()
