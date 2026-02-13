from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from werkzeug.security import check_password_hash

app = Flask(__name__)
app.secret_key = "dev_secret_key"


def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db_connection()
        user = conn.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        ).fetchone()
        conn.close()

        if user and check_password_hash(user["password_hash"], password):
            session["user_id"] = user["user_id"]
            session["role"] = user["role"]
            return redirect(url_for("dashboard"))
        else:
            error = "Invalid username or password"

    return render_template("login.html", error=error)


@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template("dashboard.html", role=session["role"])


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/assets")
def assets():
    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()
    assets = conn.execute(
        "SELECT a.*, f.facility_name FROM assets a JOIN facilities f ON a.facility_id = f.facility_id ORDER BY f.facility_name"
    ).fetchall()
    conn.close()

    return render_template("assets.html", assets=assets, role=session["role"])


@app.route("/add", methods=["GET", "POST"])
def add_asset():
    if session.get("role") != "admin":
        return redirect(url_for("assets"))

    conn = get_db_connection()
    facilities = conn.execute("SELECT * FROM facilities ORDER BY facility_name").fetchall()

    if request.method == "POST":
        conn.execute(
            "INSERT INTO assets (asset_name, category, facility_id, status) VALUES (?, ?, ?, ?)",
            (
                request.form["asset_name"],
                request.form["category"],
                request.form["facility_id"],
                request.form["status"]
            )
        )
        conn.commit()
        conn.close()
        return redirect(url_for("assets"))

    conn.close()
    return render_template("add_asset.html", facilities=facilities)


@app.route("/edit/<int:asset_id>", methods=["GET", "POST"])
def edit_asset(asset_id):
    if session.get("role") != "admin":
        return redirect(url_for("assets"))

    conn = get_db_connection()
    facilities = conn.execute("SELECT * FROM facilities ORDER BY facility_name").fetchall()

    if request.method == "POST":
        conn.execute(
            "UPDATE assets SET asset_name=?, category=?, facility_id=?, status=? WHERE asset_id=?",
            (
                request.form["asset_name"],
                request.form["category"],
                request.form["facility_id"],
                request.form["status"],
                asset_id
            )
        )
        conn.commit()
        conn.close()
        return redirect(url_for("assets"))

    asset = conn.execute(
        "SELECT * FROM assets WHERE asset_id=?",
        (asset_id,)
    ).fetchone()
    conn.close()

    return render_template("edit_asset.html", asset=asset, facilities=facilities)


@app.route("/delete/<int:asset_id>")
def delete_asset(asset_id):
    if session.get("role") != "admin":
        return redirect(url_for("assets"))

    conn = get_db_connection()
    conn.execute("DELETE FROM assets WHERE asset_id=?", (asset_id,))
    conn.commit()
    conn.close()

    return redirect(url_for("assets"))


@app.route("/reports")
def reports():
    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()
    assets = conn.execute("SELECT * FROM assets").fetchall()
    
    # Calculate basic statistics
    total_assets = len(assets) if assets else 0
    categories = {}
    statuses = {}
    
    for asset in assets:
        category = asset["category"]
        status = asset["status"]
        
        categories[category] = categories.get(category, 0) + 1
        statuses[status] = statuses.get(status, 0) + 1
    
    conn.close()

    return render_template("reports.html", role=session["role"], total_assets=total_assets, categories=categories, statuses=statuses)


@app.route("/search", methods=["GET", "POST"])
def search():
    if "user_id" not in session:
        return redirect(url_for("login"))

    results = []
    query = ""

    if request.method == "POST":
        query = request.form.get("query", "")
        
        if query:
            conn = get_db_connection()
            results = conn.execute(
                "SELECT a.*, f.facility_name FROM assets a JOIN facilities f ON a.facility_id = f.facility_id WHERE a.asset_name LIKE ? OR f.facility_name LIKE ? OR a.category LIKE ?",
                (f"%{query}%", f"%{query}%", f"%{query}%")
            ).fetchall()
            conn.close()

    return render_template("search.html", results=results, query=query, role=session["role"])


@app.route("/inventory")
def inventory():
    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()
    assets = conn.execute(
        "SELECT a.*, f.facility_name FROM assets a JOIN facilities f ON a.facility_id = f.facility_id ORDER BY f.facility_name, a.category"
    ).fetchall()
    conn.close()

    return render_template("inventory.html", assets=assets, role=session["role"])


@app.route("/facilities")
def facilities():
    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()
    facilities_list = conn.execute("SELECT * FROM facilities ORDER BY facility_name").fetchall()
    
    # Get asset count by facility
    facility_assets = {}
    for facility in facilities_list:
        count = conn.execute(
            "SELECT COUNT(*) as count FROM assets WHERE facility_id = ?",
            (facility["facility_id"],)
        ).fetchone()
        facility_assets[facility["facility_id"]] = count["count"]
    
    conn.close()

    return render_template("facilities.html", facilities_list=facilities_list, facility_assets=facility_assets, role=session["role"])


@app.route("/add-facility", methods=["GET", "POST"])
def add_facility():
    if session.get("role") != "admin":
        return redirect(url_for("facilities"))

    error = None
    if request.method == "POST":
        facility_name = request.form.get("facility_name", "").strip()
        
        if not facility_name:
            error = "Facility name cannot be empty"
        else:
            conn = get_db_connection()
            try:
                conn.execute(
                    "INSERT INTO facilities (facility_name) VALUES (?)",
                    (facility_name,)
                )
                conn.commit()
                conn.close()
                return redirect(url_for("facilities"))
            except sqlite3.IntegrityError:
                error = "Facility already exists"
                conn.close()

    return render_template("add_facility.html", error=error)


if __name__ == "__main__":
    app.run(debug=True)
