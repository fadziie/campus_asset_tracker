Campus Asset Tracker - Quick Reference Guide

QUICK START
Run the Application

bash
1. Install dependencies
pip install -r requirements.txt

2. Initialize database (if needed)
python init_db.py

3. Run Flask app
python app.py

4. Open browser
Visit: http://localhost:5000

 Default Login Credentials

Admin Account:
  Username: admin
  Password: admin123

Viewer Account:
  Username: viewer
  Password: viewer123

CRITICAL FILES

1.app.py - Main Flask application with all routes.
2.init_db.py - Database setup with 55 seed assets.
3.database.db - SQLite database (5 facilities, 55 assets).
4.templates/base.html- Base layout template for the other html pages.
5.static/css/base.css- Responsive stylesheet.
6.requirements.txt - Python dependencies,Flask 2.3.3 + Werkzeug 2.3.7 

-

PROJECT COMPONENTS

-Flask backend (218 lines)
-SQLite database (3 tables)
-11 HTML templates
-Responsive CSS (300+ lines)
-Authentication system
-Asset management
-Real-time search
-Reporting



SUBMISSION COMPONENTS

1. GitHub Repository

URL: `https://github.com/[your-username]/campus-asset-tracker`

Contents:

- All Python code
- All HTML templates
- CSS stylesheet
- Database schema (init_db.py)
- Documentation (6 files)
- .gitignore
- README.md



TROUBLESHOOTING

Issue: "ModuleNotFoundError: No module named 'flask'"

Solution:

bash
pip install -r requirements.txt


Issue: "database is locked"

Solution:

- Close all other terminal windows running the app
- Delete `database.db`
- Run `python init_db.py`

Issue: "Address already in use"

Solution:

bash
Change port in app.py
if __name__ == '__main__':
    app.run(debug=True, port=5001)  Use 5001 instead


Issue: CSS not loading

Solution:
- Check `static/css/base.css` exists
- Clear browser cache (Ctrl+Shift+Delete)
- Refresh page (Ctrl+R)

External Resources

- Flask Documentation: https://flask.palletsprojects.com/
- SQLite Documentation: https://www.sqlite.org/docs.html
- GitHub Guides: https://guides.github.com/






