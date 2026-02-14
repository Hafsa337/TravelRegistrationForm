from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# -----------------------
# Function to create DB and table
# -----------------------
def create_db():
    conn = sqlite3.connect("simple.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS test (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            f_name TEXT,
            class_name TEXT
        )
    """)

    conn.commit()
    conn.close()

# -----------------------
# Home route
# -----------------------
@app.route("/")
def home():
    return render_template("home.html")

# -----------------------
# Submit route - handles form submission
# -----------------------
@app.route("/submit", methods=["POST"])
def submit():
    # Use .get() to avoid crashing if form field missing
    name = request.form.get("name")
    f_name = request.form.get("f-name")
    clas = request.form.get("class")

    conn = sqlite3.connect("simple.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO test (name, f_name, class_name)
        VALUES (?, ?, ?)
    """, (name, f_name, clas))

    conn.commit()
    conn.close()

    return render_template("submit.html")

# -----------------------
# Data route - show all records
# -----------------------
@app.route("/data")
def show():
    conn = sqlite3.connect("simple.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM test")
    rows = cursor.fetchall()

    conn.close()

    return render_template("data.html", rows=rows)

# -----------------------
# Run app
# -----------------------
if __name__ == "__main__":
    create_db()          # ensures database and table exist
    app.run(debug=True)
