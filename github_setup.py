#!/usr/bin/env python3
"""
Quick GitHub Setup Script for SG Job Market Dashboard

This script prepares the project for GitHub hosting:
1. Verifies all required files
2. Checks .gitignore is correct
3. Shows next steps for GitHub and Streamlit Cloud deployment
"""

import os
import sys
from pathlib import Path

def check_file_exists(filepath, description):
    """Check if a file exists and report status."""
    if os.path.exists(filepath):
        size_kb = os.path.getsize(filepath) / 1024
        print(f"✅ {description:40} ({size_kb:.1f} KB)")
        return True
    else:
        print(f"❌ {description:40} (MISSING)")
        return False

def main():
    print("\n" + "="*70)
    print("SG Job Market Dashboard - GitHub Deployment Checklist")
    print("="*70 + "\n")
    
    base_dir = Path.cwd()
    
    # Check required files
    print("📋 Checking Required Files:")
    print("-" * 70)
    
    required_files = [
        ("app_streamlit.py", "Main Streamlit Application"),
        ("data_prep.py", "Data Preparation Pipeline"),
        ("requirements.txt", "Python Dependencies"),
        ("report_generator.py", "PDF Report Generator"),
        (".gitignore", "Git Ignore Rules"),
        (".streamlit/config.toml", "Streamlit Configuration"),
        ("GITHUB_README.md", "GitHub-formatted README"),
        ("GITHUB_DEPLOYMENT.md", "Deployment Guide"),
        ("1_Labour_Market_Intelligence.pdf", "PDF Report 1"),
        ("2_Salary_Benchmarking_Hiring.pdf", "PDF Report 2"),
        ("3_Career_Intelligence_Matching.pdf", "PDF Report 3"),
    ]
    
    all_present = True
    for filepath, description in required_files:
        if not check_file_exists(filepath, description):
            all_present = False
    
    print("\n" + "="*70)
    
    # Check .gitignore content
    print("\n📝 Checking .gitignore Configuration:")
    print("-" * 70)
    
    if os.path.exists(".gitignore"):
        with open(".gitignore", "r") as f:
            content = f.read()
        
        critical_patterns = ["SGJobData.csv", ".venv/", "__pycache__/", "secrets.toml"]
        for pattern in critical_patterns:
            if pattern in content:
                print(f"✅ {pattern:30} is excluded")
            else:
                print(f"⚠️  {pattern:30} is NOT excluded")
    
    print("\n" + "="*70)
    
    # Requirements check
    print("\n📦 Checking Python Dependencies:")
    print("-" * 70)
    
    if os.path.exists("requirements.txt"):
        with open("requirements.txt", "r") as f:
            reqs = f.read().strip().split('\n')
        
        required_packages = ["streamlit", "pandas", "plotly", "reportlab"]
        print("Dependencies in requirements.txt:")
        for req in reqs:
            print(f"  • {req}")
        
        missing = [p for p in required_packages if not any(p in r for r in reqs)]
        if missing:
            print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        else:
            print("\n✅ All required packages present")
    
    print("\n" + "="*70)
    
    # Summary
    print("\n📋 Next Steps for GitHub & Streamlit Cloud Deployment:")
    print("-" * 70)
    
    steps = [
        "1. Initialize Git (if not done): git init",
        "2. Stage files: git add .",
        "3. First commit: git commit -m 'Initial commit: SG Job Market Dashboard'",
        "4. Create repository on GitHub.com",
        "5. Add remote: git remote add origin <GITHUB_URL>",
        "6. Push: git push -u origin main",
        "7. Sign up at Streamlit Cloud: https://streamlit.io/cloud",
        "8. Deploy: Connect GitHub repo and select app_streamlit.py",
        "9. Access live app at: https://sg-job-market-dashboard.streamlit.app/",
    ]
    
    for step in steps:
        print(f"  {step}")
    
    print("\n" + "="*70)
    
    # File Info
    print("\n📂 Project Structure:")
    print("-" * 70)
    print("""
    sg-job-market-dashboard/
    ├── app_streamlit.py              ✅ Main dashboard app
    ├── data_prep.py                  ✅ Data pipeline
    ├── report_generator.py           ✅ PDF generation
    ├── requirements.txt              ✅ Dependencies
    ├── .gitignore                    ✅ Git ignore rules
    ├── .streamlit/config.toml        ✅ Streamlit config
    ├── README.md                     ⚠️  (replace with GITHUB_README.md)
    ├── GITHUB_README.md              ✅ GitHub-formatted README
    ├── GITHUB_DEPLOYMENT.md          ✅ Deployment guide
    ├── 1_Labour_Market_Intelligence.pdf
    ├── 2_Salary_Benchmarking_Hiring.pdf
    └── 3_Career_Intelligence_Matching.pdf
    
    Note: SGJobData.csv should NOT be in git (covered by .gitignore)
    """)
    
    print("="*70)
    
    # Final status
    if all_present:
        print("\n✅ ALL CHECKS PASSED! Ready for GitHub hosting.\n")
        print("📖 For detailed deployment instructions, see: GITHUB_DEPLOYMENT.md\n")
        return 0
    else:
        print("\n⚠️  Some files are missing. Please create them first.\n")
        return 1

if __name__ == "__main__":
    sys.exit(main())
