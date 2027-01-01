
from flask import Flask, render_template, request, redirect, url_for, flash
import pyodbc
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "campus-lost-found-secret")


def get_db_connection():
    connection_string = (
        "DRIVER={FreeTDS};"
        f"SERVER={os.getenv('DB_SERVER')};"
        f"PORT={os.getenv('DB_PORT')};"
        f"DATABASE={os.getenv('DB_NAME')};"
        f"UID={os.getenv('DB_USER')};"
        f"PWD={os.getenv('DB_PASSWORD')};"
        "TDS_Version=7.4;"
        "Encrypt=no;"
    )
    return pyodbc.connect(connection_string)


@app.route("/")
def index():
    search = request.args.get("search", "").strip()

    conn = get_db_connection()
    cursor = conn.cursor()

    if search:
        cursor.execute("""
            SELECT * FROM Items
            WHERE title LIKE ? OR category LIKE ?
            ORDER BY created_at DESC
        """, (f"%{search}%", f"%{search}%"))
    else:
        cursor.execute("""
            SELECT * FROM Items
            ORDER BY created_at DESC
        """)

    items = cursor.fetchall()
    conn.close()

    return render_template(
        "index.html",
        items=items,
        search=search
    )


@app.route("/report", methods=["GET", "POST"])
def report():
    if request.method == "POST":

        title = request.form.get("title", "").strip()
        category = request.form.get("category", "").strip()
        description = request.form.get("description", "").strip()
        item_type = request.form.get("item_type", "").strip()
        location = request.form.get("location", "").strip()
        contact = request.form.get("contact", "").strip()

        if not all([title, category, item_type, contact]):
            flash("Please fill all required fields.")
            return redirect(url_for("report"))

        if item_type not in ("Lost", "Found"):
            flash("Invalid item type.")
            return redirect(url_for("report"))

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO Items
            (title, category, description, item_type, location, contact)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            title,
            category,
            description,
            item_type,
            location,
            contact
        ))

        conn.commit()
        conn.close()

        flash("Item reported successfully!")
        return redirect(url_for("index"))

    return render_template("report.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

