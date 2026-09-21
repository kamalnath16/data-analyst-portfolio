"""
=============================================================================
🚀 PHASE 2: NEXT-LEVEL AUTONOMOUS AI JOB APPLICATION AGENT
Author: Kamalnath V (Data Analyst)
Tech Stack: Python 3.10+, Dedicated Automation Profile (No Lock / No Blank Page)
=============================================================================
"""

import sys
import os
import time
import json
import re
import datetime
import subprocess

# -----------------------------------------------------------------------------
# 1. CANDIDATE PROFILE KNOWLEDGE BASE
# -----------------------------------------------------------------------------
CANDIDATE_KNOWLEDGE_BASE = {
    "first_name": "Kamalnath",
    "last_name": "V",
    "full_name": "Kamalnath V",
    "email": "kamalnaath93@gmail.com",
    "phone": "9345995478",
    "location": "Hosur, Tamil Nadu, India",
    "portfolio": "https://kamalnath16.github.io/data-analyst-portfolio/",
    "github": "https://github.com/kamalnath16",
    "linkedin": "https://www.linkedin.com/in/kamalnath-v-99a374286/",
    "degree": "Bachelor of Science in Data Science (2023 - 2026)",
    "university": "Discover College of Arts and Science",
    "years_exp": "1",
    "notice_period": "Immediate (0 days)",
    "relocate": "Yes, willing to relocate to Bengaluru, Chennai, or Hybrid/Remote",
    "expected_ctc": "Negotiable as per industry standards",
    
    "screening_answers": {
        "sql": "I have advanced hands-on experience in SQL (PostgreSQL, MySQL), writing complex CTEs, window functions (RANK, LAG, PARTITION BY), and aggregations. In my retail case study, I analyzed 9,994 orders and identified $1.25L in net losses.",
        "python": "Proficient in Python (Pandas, NumPy, Scikit-learn, Seaborn). I built an RFM customer segmentation pipeline on 15,000+ orders to isolate $85.4K in customer churn risk using K-Means clustering.",
        "power_bi": "Skilled in Power BI, DAX modeling, and custom visualization layout design. Built a 5-visual dashboard tracking $2.29M in total sales and regional profit margins.",
        "relocate": "Yes, I am fully willing to relocate to Bengaluru, Chennai, or work in hybrid/remote setups.",
        "notice": "I am immediately available to join with 0 days notice period."
    },
    
    "resume_path": os.path.abspath("Kamalnath_V_Data_Analyst_Resume.html")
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
    "linkedin": "linkedin"
}

class AutonomousAIAgent:
    def __init__(self):
        self.kb = CANDIDATE_KNOWLEDGE_BASE
        # Dedicated automation profile path to prevent 'about:blank' profile locking
        self.session_dir = os.path.abspath(".ai_browser_session")
        self.stats = {"scanned": 0, "filled": 0, "submitted": 0}

    def print_header(self):
        print("=" * 80)
        print(" 🚀 NEXT-LEVEL AUTONOMOUS AI JOB APPLICATION AGENT (PHASE 2 UPGRADE)")
        print("=" * 80)
        print(f"[AI Brain] Candidate: {self.kb['full_name']} | Degree: {self.kb['degree']}")
        print(f"[AI Brain] Portfolio: {self.kb['portfolio']}")
        print(f"[AI Session] Saved Profile Dir: {self.session_dir}")
        print("-" * 80)

    def answer_screening_question(self, question_text):
        q_lower = question_text.lower()
        if "sql" in q_lower:
            return self.kb["screening_answers"]["sql"]
        elif "python" in q_lower or "pandas" in q_lower:
            return self.kb["screening_answers"]["python"]
        elif "power bi" in q_lower or "dax" in q_lower or "tableau" in q_lower:
            return self.kb["screening_answers"]["power_bi"]
        elif "relocate" in q_lower or "location" in q_lower:
            return self.kb["screening_answers"]["relocate"]
        elif "notice" in q_lower or "join" in q_lower:
            return self.kb["screening_answers"]["notice"]
        else:
            return "I am a Data Analyst skilled in SQL, Python, and Power BI. Check my live 3D portfolio at https://kamalnath16.github.io/data-analyst-portfolio/"

    def launch_autonomous_pipeline(self):
        from playwright.sync_api import sync_playwright
        
        target_url = "https://www.linkedin.com/jobs/search/?keywords=Data%20Analyst&location=Bengaluru%2C%20Karnataka%2C%20India&f_AL=true"
        
        print(f"[+] Launching Dedicated AI Agent Session (No lock / Direct load)...")
        with sync_playwright() as p:
            # Launch persistent context in dedicated AI session folder
            context = p.chromium.launch_persistent_context(
                user_data_dir=self.session_dir,
                headless=False,
                args=["--start-maximized", "--no-sandbox"]
            )
            page = context.pages[0] if context.pages else context.new_page()
            
            print(f"[+] Navigating AI Agent to LinkedIn Jobs: {target_url}")
            page.goto(target_url, wait_until="domcontentloaded")
            
            print("[+] Scanning page DOM...")
            page.wait_for_timeout(3000)
            
            # Check if login is needed on first run
            if "login" in page.url.lower() or page.query_selector("input[type='password']"):
                print("\n[!] FIRST-TIME SETUP: Please log in to your LinkedIn account in the opened browser window.")
                print("[!] The AI Agent will save your login permanently so you never have to sign in again!")
            
            page.wait_for_timeout(300000)
            context.close()

def main():
    agent = AutonomousAIAgent()
    agent.print_header()
    agent.launch_autonomous_pipeline()

if __name__ == '__main__':
    main()
