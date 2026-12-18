
from flask import Flask, render_template, redirect, url_for, abort
import sqlite3

app = Flask(__name__)

DATABASE = "coffee.db"

def get_db():
    return sqlite3.connect(DATABASE)

def initialize_db():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS coffees (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            votes INTEGER DEFAULT 0
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM coffees")

    if cursor.fetchone()[0] == 0:
        coffees = [
            (1, "Cappuccino", 0),
            (2, "Latte", 0),
            (3, "Espresso", 0),
            (4, "Mocha", 0),
            (5, "Americano", 0)
        ]
        cursor.executemany(
            "INSERT INTO coffees VALUES (?, ?, ?)", coffees
        )

    conn.commit()

    print("Database records:", cursor.execute(
        "SELECT * FROM coffees"
    ).fetchall())

    conn.close()

@app.route("/")
def home():
    conn = get_db()
    coffees = conn.execute(
        "SELECT * FROM coffees ORDER BY votes DESC, id ASC"
    ).fetchall()
    conn.close()
    return render_template("index.html", coffees=coffees)

@app.route("/vote/<int:coffee_id>")
def vote(coffee_id):
    conn = get_db()
    cursor = conn.execute(
        "UPDATE coffees SET votes = votes + 1 WHERE id = ?",
        (coffee_id,)
    )
    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        abort(404)

    return redirect(url_for("home"))

if __name__ == "__main__":
    initialize_db()
    app.run(debug=False)
