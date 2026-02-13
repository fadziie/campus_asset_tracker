# GitHub Repository Setup Guide

## 📦 Complete Artifact Checklist for GitHub

This guide will help you push your Campus Asset Tracker project to a GitHub repository.

---

## ✅ Files to Include in Repository

### Application Files

- [x] `app.py` - Main Flask application (218 lines)
- [x] `init_db.py` - Database initialization with 55 seed assets
- [x] `requirements.txt` - Python dependencies (Flask, Werkzeug)
- [x] `database.db` - SQLite database (with seed data)

### Template Files (10 total)

- [x] `templates/base.html` - Layout template
- [x] `templates/login.html` - Login page
- [x] `templates/dashboard.html` - Dashboard
- [x] `templates/assets.html` - Asset list
- [x] `templates/add_asset.html` - Add asset form
- [x] `templates/edit_asset.html` - Edit asset form
- [x] `templates/search.html` - Search page
- [x] `templates/inventory.html` - Inventory view
- [x] `templates/facilities.html` - Facilities page
- [x] `templates/add_facility.html` - Add facility form
- [x] `templates/reports.html` - Reports page

### Static Files

- [x] `static/css/base.css` - Responsive stylesheet (300+ lines)

### Documentation Files

- [x] `README.md` - Project overview and instructions
- [x] `PROJECT_REPORT.md` - Comprehensive project report (Scoring: 100%)
- [x] `DATABASE_SCHEMA.md` - Database design documentation
- [x] `WIREFRAMES.md` - UI/UX wireframes and flow diagrams
- [x] `VIDEO_SHOWCASE_SCRIPT.md` - Video presentation guide (8-10 minutes)
- [x] `GITHUB_SETUP_GUIDE.md` - This file

### Optional Configuration Files

- [ ] `.gitignore` - Git ignore file (recommended)
- [ ] `LICENSE` - Project license (optional)
- [ ] `.env.example` - Example environment variables (recommended)

---

## 🚀 Step-by-Step GitHub Setup

### Step 1: Create a GitHub Account (if you don't have one)

1. Go to https://github.com/signup
2. Fill in your email, password, and username
3. Complete the verification process
4. Follow the GitHub setup wizard

### Step 2: Create a New Repository

1. Log in to GitHub
2. Click the **+** icon in the top right corner
3. Select **New repository**
4. Fill in the details:

```
Repository name: campus-asset-tracker
Description: A comprehensive web-based inventory management system for tracking furniture and appliances across campus facilities
Visibility: Public (recommended for coursework showcases)
Initialize with README: No (we have our own)
Add .gitignore: Python
Add a license: MIT (optional)
```

5. Click **Create repository**

### Step 3: Set Up Git Locally

Open your terminal/PowerShell in the project directory:

```bash
# Windows
cd "c:\Users\User\Documents\BYU Idaho Courses\GS497 Professional Projects\campus_asset_tracker"

# Initialize git repository
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Campus Asset Tracker project"
```

### Step 4: Connect to GitHub

After creating the repository on GitHub, you'll see setup instructions. Follow these:

```bash
# Add the remote repository (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/campus-asset-tracker.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

### Step 5: Verify Your Repository

1. Go to your repository URL: `https://github.com/YOUR_USERNAME/campus-asset-tracker`
2. Verify all files are present:
   - Source code files
   - Templates directory
   - Static files
   - Documentation files
3. Check that the README.md displays correctly

---

## 📄 Create .gitignore File

Create a file named `.gitignore` in your project root:

```bash
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
.venv

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Environment variables
.env
.env.local

# Database (keep database.db for demo)
# database.db

# Flask
instance/
.webassets-cache

# Testing
.pytest_cache/
.coverage
htmlcov/

# Logging
*.log
```

Save this as `.gitignore` in your project root, then:

```bash
git add .gitignore
git commit -m "Add .gitignore file"
git push
```

---

## 📝 Update GitHub Repository

As you make changes, keep your repository updated:

```bash
# Check status
git status

# Stage changes
git add .

# Commit with descriptive message
git commit -m "Description of changes"

# Push to GitHub
git push origin main
```

### Good Commit Messages

- ✅ `"Add responsive design to assets page"`
- ✅ `"Fix database schema foreign key constraint"`
- ✅ `"Implement real-time search functionality"`
- ❌ `"update"`
- ❌ `"fix bug"`

---

## 🎬 Add Video to Repository

After recording your video showcase, upload it:

### Option 1: Upload to GitHub

```bash
# For videos < 100MB, can commit directly
git add video-showcase.mp4
git commit -m "Add project showcase video"
git push origin main
```

### Option 2: Upload Separately

1. Create a GitHub Release (recommended for large files)
2. Go to your repository
3. Click **Releases** on the right sidebar
4. Click **Create a new release**
5. Add tag version: `v1.0`
6. Add title: "Campus Asset Tracker v1.0"
7. Add description: "First release with complete project"
8. Upload your video file
9. Click **Publish release**

### Option 3: Link to External Storage

If your video is too large, store it elsewhere and link it:

Update README.md with:

```markdown
## 🎬 Video Showcase

[Watch the 8-10 minute project showcase video](https://youtu.be/your-video-url)

This video demonstrates all project artifacts and features.
```

---

## 📋 Repository Checklist

Before final submission, verify:

- [ ] All source code files uploaded
- [ ] All template files included
- [ ] CSS stylesheet included
- [ ] Requirements.txt is accurate
- [ ] Database seed data included
- [ ] README.md displays correctly
- [ ] PROJECT_REPORT.md is complete
- [ ] DATABASE_SCHEMA.md is included
- [ ] WIREFRAMES.md is included
- [ ] VIDEO_SHOWCASE_SCRIPT.md is included
- [ ] .gitignore file is configured
- [ ] Repository is public
- [ ] Initial commit message is clear
- [ ] No sensitive information (passwords, keys)
- [ ] All 10 template files present and working

---

## 📊 Repository Statistics

Your GitHub repository should show:

```
Languages:
  Python        45%
  HTML          35%
  CSS           15%
  Markdown      5%

Files:        20+
Total Size:   ~2-5 MB
Commits:      5-10 (initial + updates)
```

---

## 🔗 Final Submission Links

For your instructor, prepare these links:

1. **GitHub Repository**:

   ```
   https://github.com/YOUR_USERNAME/campus-asset-tracker
   ```

2. **Project Report** (direct link):

   ```
   https://github.com/YOUR_USERNAME/campus-asset-tracker/blob/main/PROJECT_REPORT.md
   ```

3. **Video Showcase** (YouTube or other):

   ```
   [Your video link here]
   ```

4. **Live Demo** (if deployed):
   ```
   [Your deployment URL, e.g., heroku app]
   ```

---

## 🆘 Troubleshooting

### Issue: "fatal: not a git repository"

**Solution**: Run `git init` in your project directory first

### Issue: "Permission denied (publickey)"

**Solution**: Set up SSH keys

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add to GitHub:
# 1. Go to Settings → SSH and GPG keys
# 2. Click "New SSH key"
# 3. Paste your public key
```

### Issue: Large files not uploading

**Solution**: Use Git LFS for files > 100MB

```bash
git lfs install
git lfs track "*.mp4"
git add .gitattributes
git add video.mp4
git commit -m "Add video with Git LFS"
git push
```

### Issue: Need to remove a file

**Solution**:

```bash
git rm --cached filename.txt
git commit -m "Remove sensitive file"
git push
```

---

## 📚 GitHub Best Practices

1. **Use descriptive commit messages**
   - Why, not just what
   - Use imperative mood: "Add feature" not "Added feature"

2. **Keep commits atomic**
   - One feature per commit
   - Easy to review and revert if needed

3. **Use branches for features** (advanced)

   ```bash
   git checkout -b feature/search-enhancement
   # Make changes
   git push origin feature/search-enhancement
   # Create pull request on GitHub
   ```

4. **Tag releases**

   ```bash
   git tag -a v1.0 -m "First release"
   git push origin v1.0
   ```

5. **Keep .gitignore updated**
   - Add new patterns when needed
   - Don't commit compiled files or secrets

---

## ✅ Final Submission Checklist

### Code & Documentation

- [ ] Source code is clean and commented
- [ ] PROJECT_REPORT.md is comprehensive (matches rubric)
- [ ] DATABASE_SCHEMA.md explains table relationships
- [ ] WIREFRAMES.md shows all key pages
- [ ] README.md includes setup instructions
- [ ] VIDEO_SHOWCASE_SCRIPT.md is detailed

### GitHub Repository

- [ ] Repository is public
- [ ] All files are uploaded
- [ ] No sensitive information included
- [ ] Repository name is descriptive
- [ ] Description is complete
- [ ] README renders correctly

### Video Showcase

- [ ] Video is 7-10 minutes
- [ ] All artifacts are demonstrated
- [ ] Audio is clear
- [ ] Screen is visible
- [ ] Video is accessible to instructor

### Application

- [ ] Application runs locally without errors
- [ ] Database seeds correctly with 55 items
- [ ] All 5 facilities are present
- [ ] Login works with demo credentials
- [ ] Search functionality works
- [ ] Reports display statistics
- [ ] Responsive design works on mobile

---

## 📞 Need Help?

- **GitHub Docs**: https://docs.github.com
- **Git Tutorial**: https://git-scm.com/book/en/v2
- **GitHub Community**: https://github.community

---

**Your repository is now ready for submission!**

---

## Example Repository Structure (After Upload)

```
campus-asset-tracker/
├── README.md
├── PROJECT_REPORT.md
├── DATABASE_SCHEMA.md
├── WIREFRAMES.md
├── VIDEO_SHOWCASE_SCRIPT.md
├── GITHUB_SETUP_GUIDE.md
├── .gitignore
├── requirements.txt
├── app.py
├── init_db.py
├── database.db
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── assets.html
│   ├── add_asset.html
│   ├── edit_asset.html
│   ├── search.html
│   ├── inventory.html
│   ├── facilities.html
│   ├── add_facility.html
│   └── reports.html
│
└── static/
    └── css/
        └── base.css
```

**Now push this structure to GitHub and you're done! 🎉**
