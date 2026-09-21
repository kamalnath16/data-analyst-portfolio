"""
=============================================================================
MASTER AUTONOMOUS JOB HUNTER ENGINE - ONE-CLICK AUTO-APPLY & TRACKER
Author: Kamalnath V (Data Analyst)
Tech Stack: Python 3.10+, Playwright CDP / Dynamic DOM Re-Query Fix
=============================================================================
"""

import sys
import os
import time
import json
import datetime
import subprocess
import webbrowser

if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

CANDIDATE_BRAIN = {
    "first_name": "Kamalnath",
    "last_name": "V",
    "full_name": "Kamalnath V",
    "email": "kamalnaath93@gmail.com",
    "phone": "9345995478",
    "location": "Hosur, Tamil Nadu, India",
    "portfolio": "https://kamalnath16.github.io/data-analyst-portfolio/",
    "github": "https://github.com/kamalnath16",
    "linkedin": "https://www.linkedin.com/in/kamalnath-v-99a374286/",
    "years_experience": "1",
    "notice_period": "0",
    "education": "Bachelor of Science in Data Science (2023 - 2026)",
    "resume_path": os.path.abspath("Kamalnath_V_Data_Analyst_Resume.html"),
    "tracker_file": "job_application_tracker.md",
    
    "answers": {
        "sql": "Advanced hands-on experience in SQL (PostgreSQL, MySQL), CTEs, window functions (RANK, LAG, PARTITION BY), and EDA.",
        "python": "Proficient in Python (Pandas, NumPy, Scikit-learn). Built RFM customer segmentation and churn risk pipelines.",
        "power_bi": "Skilled in Power BI, DAX, and executive dashboard design. Modeled $2.29M sales across regional categories.",
        "relocate": "Yes, fully willing to relocate to Bengaluru, Chennai, or work in remote/hybrid setups.",
        "notice": "Immediate joiner (0 days notice period)."
    }
}

class MasterJobHunter:
    def __init__(self):
        self.profile = CANDIDATE_BRAIN
        self.tracker_file = CANDIDATE_BRAIN["tracker_file"]
        self.remote_dir = os.path.abspath(".remote_edge_profile")
        self.stats = {"scanned": 0, "applied": 0, "failed": 0}

    def print_banner(self):
        print("=" * 80)
        print(" [AI] MASTER AUTONOMOUS JOB HUNTER ENGINE - ONE-CLICK AUTO-APPLY")
        print("      Target: Recent / Fresher Data Analyst Vacancies (Easy Apply)")
        print("=" * 80)
        print(f"[Brain] Candidate: {self.profile['full_name']} | Degree: {self.profile['education']}")
        print(f"[Brain] Portfolio: {self.profile['portfolio']}")
        print(f"[Brain] Tracker:   {self.tracker_file}")
        print("-" * 80)

    def log_application(self, company, role, status="Applied"):
        today = datetime.date.today().strftime("%Y-%m-%d")
        now_time = datetime.datetime.now().strftime("%H:%M")
        entry = f"| {today} {now_time} | {company} | {role} | Bengaluru/Remote | LinkedIn (Easy Apply) | {status} | Auto-Applied & Logged |\n"
        try:
            with open(self.tracker_file, "a", encoding="utf-8") as f:
                f.write(entry)
            print(f"[OK Tracker] Logged '{company} - {role}' as {status} in '{self.tracker_file}'.")
        except Exception as e:
            print(f"[!] Tracker write error: {e}")

    def answer_question(self, label_text):
        lbl = label_text.lower()
        if "sql" in lbl:
            return self.profile["answers"]["sql"]
        elif "python" in lbl or "pandas" in lbl:
            return self.profile["answers"]["python"]
        elif "power bi" in lbl or "dax" in lbl:
            return self.profile["answers"]["power_bi"]
        elif "relocate" in lbl or "location" in lbl:
            return self.profile["answers"]["relocate"]
        elif "notice" in lbl or "join" in lbl:
            return "0"
        elif "experience" in lbl or "years" in lbl:
            return "1"
        else:
            return self.profile["portfolio"]

    def auto_process_application(self, page, company_name, job_title):
        print(f"\n[➔ Auto-Apply] Processing '{job_title}' at '{company_name}'...")
        
        easy_apply_btn = page.query_selector("button:has-text('Easy Apply')")
        if not easy_apply_btn:
            print("    [!] Easy Apply button not found or already applied.")
            return False
            
        easy_apply_btn.click()
        page.wait_for_timeout(2000)
        
        step = 1
        while step <= 6:
            page.wait_for_timeout(1500)
            
            inputs = page.query_selector_all(".jobs-easy-apply-modal input, .jobs-easy-apply-modal textarea")
            for inp in inputs:
                label = inp.get_attribute("name") or inp.get_attribute("id") or inp.get_attribute("aria-label") or ""
                if label and not inp.input_value():
                    ans = self.answer_question(label)
                    try:
                        inp.fill(ans)
                        print(f"    [OK Step {step}] Filled '{label[:25]}...' -> '{ans[:25]}...'")
                    except Exception:
                        pass
                        
            radios = page.query_selector_all(".jobs-easy-apply-modal input[type='radio']")
            for rad in radios:
                lbl = rad.get_attribute("aria-label") or rad.get_attribute("value") or ""
                if "yes" in lbl.lower() or "immediate" in lbl.lower():
                    try:
                        rad.click()
                    except Exception:
                        pass
                        
            submit_btn = page.query_selector("button:has-text('Submit application')")
            next_btn = (
                page.query_selector("button:has-text('Next')") or
                page.query_selector("button:has-text('Continue')") or
                page.query_selector("button:has-text('Review')")
            )
            
            if submit_btn:
                print("    [TARGET SUBMIT] Submitting application automatically...")
                try:
                    submit_btn.click()
                    page.wait_for_timeout(2000)
                    self.log_application(company_name, job_title, status="Applied")
                    self.stats["applied"] += 1
                    
                    close_btn = page.query_selector("button[aria-label='Dismiss']")
                    if close_btn:
                        close_btn.click()
                    return True
                except Exception as e:
                    print(f"    [!] Submission error: {e}")
                    return False
            elif next_btn:
                try:
                    next_btn.click()
                    step += 1
                except Exception:
                    break
            else:
                break
        return False

    def run_master_pipeline(self):
        target_url = "https://www.linkedin.com/jobs/search/?keywords=Data%20Analyst&location=Bengaluru%2C%20Karnataka%2C%20India&f_AL=true&f_E=1%2C2&f_TPR=r604800"
        
        print("[+] Step 1: Launching Microsoft Edge with Remote Debugging & Dedicated Profile...")
        
        edge_cmd = f'start msedge --remote-debugging-port=9222 --user-data-dir="{self.remote_dir}" --remote-allow-origins=* "{target_url}"'
        os.system(edge_cmd)
        time.sleep(4)
        
        print("[+] Step 2: Connecting AI Engine over CDP (127.0.0.1:9222)...")
        from playwright.sync_api import sync_playwright
        
        with sync_playwright() as p:
            try:
                browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")
                context = browser.contexts[0]
                page = context.pages[0] if context.pages else context.new_page()
                
                print("[OK CDP Connected] Linked to Edge Remote Automation Session!")
                print(f"[+] Scanning recent vacancy listings from: {target_url}")
                page.wait_for_timeout(4000)
                
                # Query initial card count
                initial_cards = page.query_selector_all(".job-card-container, .jobs-search-results__list-item, .job-card-list")
                self.stats["scanned"] = len(initial_cards)
                print(f"[OK] Found {self.stats['scanned']} recent vacancy listings!")
                
                # Dynamic re-query loop to prevent DOM element detachment errors!
                max_to_process = min(self.stats["scanned"], 10)
                for idx in range(max_to_process):
                    try:
                        # Re-query DOM on every iteration so card handles stay fresh!
                        cards = page.query_selector_all(".job-card-container, .jobs-search-results__list-item, .job-card-list")
                        if idx < len(cards):
                            card = cards[idx]
                            try:
                                card.scroll_into_view_if_needed()
                            except Exception:
                                pass
                                
                            card.click()
                            page.wait_for_timeout(2500)
                            
                            title_elem = page.query_selector(".job-details-jobs-unified-top-card__job-title, .jobs-unified-top-card__job-title, h1.t-24")
                            company_elem = page.query_selector(".job-details-jobs-unified-top-card__company-name, .jobs-unified-top-card__company-name")
                            
                            job_title = title_elem.inner_text().strip() if title_elem else f"Data Analyst Role #{idx+1}"
                            company_name = company_elem.inner_text().strip() if company_elem else "Tech Employer"
                            
                            self.auto_process_application(page, company_name, job_title)
                    except Exception as ex:
                        print(f"    [!] Card #{idx+1} processing note: {ex}")
                        continue
                        
                print("\n" + "=" * 80)
                print(" SUMMARY TELEMETRY")
                print(f"    • Total Vacancies Scanned:   {self.stats['scanned']}")
                print(f"    • Jobs Successfully Applied: {self.stats['applied']}")
                print(f"    • Tracker Log Location:      {self.tracker_file}")
                print("=" * 80)
                
            except Exception as e:
                print(f"[!] CDP Notice: {e}")
                print("[+] Opening direct browser session...")
                webbrowser.open(target_url)

def main():
    hunter = MasterJobHunter()
    hunter.print_banner()
    hunter.run_master_pipeline()

if __name__ == '__main__':
    main()
