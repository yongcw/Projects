# GitHub Hosting & Deployment Guide

This guide explains how to host the SG Job Market Dashboard on GitHub and deploy it to Streamlit Cloud.

## 📍 Hosting Architecture

| Component | Hosting | Platform |
|-----------|---------|----------|
| **Streamlit Web App** | Server-based | [Streamlit Cloud](https://streamlit.io/cloud) (Recommended) |
| **PDF Reports** | Static files | GitHub (included in repo) |
| **Documentation** | Static HTML | GitHub Pages (optional) |
| **Source Code** | Version control | GitHub Repository |
| **Data** | Not tracked | SGJobData.csv added to `.gitignore` |

---

## Step 1: Prepare for GitHub

### 1.1 Initialize Git Repository (if not already done)

```bash
cd sg-job-market-dashboard
git init
git add .
git commit -m "Initial commit: SG Job Market Dashboard"
```

### 1.2 Verify `.gitignore` is Correct

The `.gitignore` file should exclude:
- `.venv/` — Virtual environment
- `__pycache__/` — Python cache
- `SGJobData.csv` — Large data file (users add their own)
- `.streamlit/secrets.toml` — API keys and secrets

**Current `.gitignore`:**
```
.venv/
__pycache__/
*.pyc
.DS_Store
*.egg-info/
dist/
build/
.streamlit/secrets.toml
SGJobData.csv
.env
*.log
```

### 1.3 Verify Key Files Exist

✅ Check these files are present:
- `app_streamlit.py` — Main app
- `data_prep.py` — Data pipeline
- `requirements.txt` — Dependencies
- `GITHUB_README.md` — GitHub-formatted README
- `.streamlit/config.toml` — Streamlit config
- `.gitignore` — Git ignore rules
- `1_*.pdf`, `2_*.pdf`, `3_*.pdf` — PDF reports

---

## Step 2: Push to GitHub

### 2.1 Create GitHub Repository

1. Go to [GitHub.com](https://github.com/new)
2. Create new repository: `sg-job-market-dashboard`
3. Choose "Public" (for free Streamlit Cloud hosting)
4. Click "Create repository"

### 2.2 Add Remote & Push

```bash
git remote add origin https://github.com/YOUR_USERNAME/sg-job-market-dashboard.git
git branch -M main
git push -u origin main
```

### 2.3 Verify Upload

Visit `https://github.com/YOUR_USERNAME/sg-job-market-dashboard` and confirm:
- ✅ Files visible: `app_streamlit.py`, `data_prep.py`, PDFs
- ✅ `SGJobData.csv` NOT visible (should be in `.gitignore`)
- ✅ README displays with quick start instructions

---

## Step 3: Deploy to Streamlit Cloud

### 3.1 Sign Up for Streamlit Cloud

1. Go to [Streamlit Cloud](https://streamlit.io/cloud)
2. Click "Get started for free"
3. Sign in with GitHub account (authorize Streamlit)

### 3.2 Deploy Your App

1. In Streamlit Cloud, click "New app"
2. Select:
   - **Repository:** `YOUR_USERNAME/sg-job-market-dashboard`
   - **Branch:** `main`
   - **Main file path:** `app_streamlit.py`
3. Click "Deploy"

### 3.3 Wait for Deployment

Streamlit will:
- Install dependencies from `requirements.txt`
- Build the app
- Launch live dashboard (takes 2-3 minutes)

**Your app will be live at:**
```
https://sg-job-market-dashboard.streamlit.app/
```

---

## Step 4: Add SGJobData.csv to Your Deployment

**Important:** The CSV file is not tracked in git (via `.gitignore`). Users need to add it.

### Option A: Users Upload Locally

1. Clone your repository
2. Place `SGJobData.csv` in the root directory
3. Run locally: `streamlit run app_streamlit.py`

### Option B: Host CSV on Cloud Storage (Advanced)

If you want the Streamlit Cloud app to auto-load the CSV:

1. Upload `SGJobData.csv` to cloud storage (AWS S3, Google Cloud Storage, etc.)
2. Add code to `data_prep.py` to download from URL:

```python
import pandas as pd
from urllib.request import urlretrieve

def load_data_from_cloud(url, local_path='SGJobData.csv'):
    """Download CSV from cloud storage if not present."""
    if not os.path.exists(local_path):
        print(f"Downloading data from {url}...")
        urlretrieve(url, local_path)
    return pd.read_csv(local_path)

# Use: df = load_data_from_cloud('https://your-cloud-url/SGJobData.csv')
```

---

## Step 5: Optional - GitHub Pages for Static Content

If you want to host PDF reports and documentation as a static website:

### 5.1 Create `docs` Folder

```bash
mkdir docs
cp 1_Labour_Market_Intelligence.pdf docs/
cp 2_Salary_Benchmarking_Hiring.pdf docs/
cp 3_Career_Intelligence_Matching.pdf docs/
```

### 5.2 Enable GitHub Pages

1. Go to repository **Settings** → **Pages**
2. Source: Choose `main` branch, `/docs` folder
3. Save

Your docs will be live at:
```
https://YOUR_USERNAME.github.io/sg-job-market-dashboard/
```

---

## Step 6: Update README for GitHub

Replace the local `README.md` with `GITHUB_README.md`:

```bash
cp GITHUB_README.md README.md
git add README.md
git commit -m "Update README for GitHub"
git push
```

Update these placeholders in README:
- `YOUR_USERNAME` → your actual GitHub username
- Add deployment URL once live

---

## 🚀 Live Dashboard URL

After deployment, your app will be available at:
```
https://sg-job-market-dashboard.streamlit.app/
```

Share this link with users!

---

## 📝 Maintenance & Updates

### Updating the App

```bash
# Make changes locally
# Edit app_streamlit.py, data_prep.py, etc.

# Test locally
streamlit run app_streamlit.py

# Commit and push
git add .
git commit -m "Update dashboard features"
git push origin main
```

**Streamlit Cloud will auto-redeploy** when you push to main branch.

### Updating PDFs

```bash
python report_generator.py  # Regenerate PDFs
git add *.pdf
git commit -m "Update PDF reports"
git push
```

### Updating Data

Users must add their own `SGJobData.csv` when running locally.

---

## 🔐 Environment Variables (if needed)

If you add API keys or secrets:

1. In Streamlit Cloud dashboard, go to your app settings
2. Click "Secrets" tab
3. Add key-value pairs (not tracked in git)
4. Access in code via `st.secrets`

Example:
```python
# In app_streamlit.py
my_secret = st.secrets["MY_API_KEY"]
```

---

## ✅ Deployment Checklist

- [ ] Repository created on GitHub
- [ ] `.gitignore` prevents CSV and cache files from uploading
- [ ] All Python files committed and pushed
- [ ] PDF reports included in repository
- [ ] `requirements.txt` has all dependencies
- [ ] `.streamlit/config.toml` configured
- [ ] Streamlit Cloud account created
- [ ] App deployed to Streamlit Cloud
- [ ] Live URL tested and working
- [ ] README updated with deployment info
- [ ] GitHub Pages enabled (optional)

---

## 🆘 Troubleshooting

### App won't deploy
- Check `requirements.txt` syntax
- Verify `app_streamlit.py` has no syntax errors
- Check Streamlit Cloud logs for error messages

### Missing data file
- Add `SGJobData.csv` to repository root (if deploying with data)
- Or implement cloud storage download (see Option B above)
- Or document that users must add file locally

### App runs slow
- Reduce sample size in sidebar
- Streamlit Cloud has limited resources; upgrade for production

### Streamlit version issues
- Pin specific versions in `requirements.txt`
- Example: `streamlit==1.28.0`

---

## 📚 Additional Resources

- [Streamlit Cloud Documentation](https://docs.streamlit.io/deploy/streamlit-community-cloud)
- [GitHub Pages Guide](https://pages.github.com/)
- [Streamlit Deployment Best Practices](https://docs.streamlit.io/deploy/tutorials)

---

**Next Steps:**
1. Follow Step 1-6 above
2. Push to GitHub
3. Deploy to Streamlit Cloud
4. Share live URL with team/users
5. Celebrate! 🎉

---

**Version:** 1.0  
**Last Updated:** February 2026
