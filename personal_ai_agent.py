"""
=============================================================================
🤖 KAMALNATH V - PERSONAL AI EXECUTIVE AGENT SYSTEM
Author: Kamalnath V (Data Analyst)
Tech Stack: Python 3.10+, System Automation, Browser Controller, Task Assistant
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

class PersonalAIAgent:
    def __init__(self):
        self.owner = "Kamalnath V"
        self.role = "Personal AI Assistant & Data Analytics Engineer"
        self.workspace = os.path.abspath(".")
        self.log_file = "personal_ai_activity.log"

    def print_banner(self):
        print("=" * 80)
        print(f" 🤖 PERSONAL AI EXECUTIVE AGENT - ACTIVE & ONLINE")
        print(f"    Owner: {self.owner} | Workspace: {self.workspace}")
        print("=" * 80)
        print(" Available Skills & Capabilities:")
        print("  1. 💼 Job Hunter Agent      - Auto-search & apply to Data Analyst roles")
        print("  2. 📁 System & File Manager - Create, read, organize, or search files")
        print("  3. 🌐 Web & Browser Agent   - Open sites, search web, fetch links")
        print("  4. 📊 Data Analyst Module   - Run Python data scripts & SQL queries")
        print("  5. 📝 AI Activity Logger    - View assistant log history")
        print("-" * 80)

    def log_activity(self, action_name, details):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"[{timestamp}] [{action_name}] {details}\n"
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(entry)
        print(f"[AI Log] {entry.strip()}")

    def execute_job_hunter(self):
        print("\n[+] Triggering Autonomous Master Job Hunter Engine...")
        script_path = os.path.join(self.workspace, "master_job_hunter.py")
        if os.path.exists(script_path):
            subprocess.run([sys.executable, script_path])
            self.log_activity("JOB_HUNTER", "Executed master_job_hunter.py pipeline")
        else:
            print("[!] Job hunter script not found.")

    def execute_data_script(self):
        print("\n[+] Running Project 2 RFM Customer Segmentation Analysis...")
        rfm_script = os.path.join(self.workspace, "projects", "customer-segmentation-rfm", "rfm_segmentation.py")
        if os.path.exists(rfm_script):
            subprocess.run([sys.executable, rfm_script])
            self.log_activity("DATA_ANALYST", "Executed RFM customer segmentation script")
        else:
            print("[!] RFM script not found.")

    def search_web(self, query):
        print(f"\n[+] Searching Google for: '{query}'...")
        url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        webbrowser.open(url)
        self.log_activity("WEB_SEARCH", f"Query: {query}")

    def list_files(self):
        print(f"\n[+] Listing Workspace Files in '{self.workspace}':")
        for root, dirs, files in os.walk(self.workspace):
            level = root.replace(self.workspace, '').count(os.sep)
            indent = ' ' * 4 * (level)
            print(f"{indent}{os.path.basename(root)}/")
            subindent = ' ' * 4 * (level + 1)
            for f in files[:10]: # Limit preview
                print(f"{subindent}{f}")
            if len(files) > 10:
                print(f"{subindent}... ({len(files)-10} more files)")

    def interactive_loop(self):
        self.print_banner()
        while True:
            print("\nWhat would you like your Personal AI Agent to do?")
            print("  1. Run Master Job Auto-Apply Agent")
            print("  2. Run Data Analytics Script (RFM Segmentation)")
            print("  3. Search Web / Google")
            print("  4. View Workspace Files")
            print("  5. View AI Agent Activity Log")
            print("  6. Exit")
            
            choice = input("\nEnter choice (1-6): ").strip()
            
            if choice == "1":
                self.execute_job_hunter()
            elif choice == "2":
                self.execute_data_script()
            elif choice == "3":
                q = input("Enter search query: ").strip()
                if q: self.search_web(q)
            elif choice == "4":
                self.list_files()
            elif choice == "5":
                if os.path.exists(self.log_file):
                    with open(self.log_file, "r", encoding="utf-8") as f:
                        print("\n--- AI AGENT ACTIVITY LOG ---")
                        print(f.read())
                else:
                    print("[!] No log entries yet.")
            elif choice == "6":
                print("\n[+] Personal AI Agent shutting down. Have a great day, Kamalnath!")
                break
            else:
                print("[!] Invalid choice. Select 1-6.")

def main():
    agent = PersonalAIAgent()
    agent.interactive_loop()

if __name__ == '__main__':
    main()
