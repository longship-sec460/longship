"""Longship Trading Co. — cargo manifest system.

A small Flask app used in SEC 460 DevSecOps (Bellevue College).
Training software: run it only on your own machine or in Codespaces.
"""
import base64
import hashlib
import pickle
import sqlite3
import subprocess

from flask import Flask, g, redirect, render_template, request, session, url_for
from markupsafe import Markup

from config import Config

app = Flask(__name__)
app.config.from_object(Config)

DATABASE = "longship.db"


def get_db():
    db = getattr(g, "_db", None)
    if db is None:
        db = g._db = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db


@app.teardown_appcontext
def close_db(exc):
    db = getattr(g, "_db", None)
    if db is not None:
        db.close()


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


@app.route("/")
def index():
    return render_template("index.html", user=session.get("user"))


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        row = get_db().execute(
            "SELECT id, username, role FROM crew WHERE username = ? AND password = ?",
            (username, hash_password(password)),
        ).fetchone()
        if row:
            session["user"] = row["username"]
            session["user_id"] = row["id"]
            session["role"] = row["role"]
            return redirect(url_for("index"))
        error = "The sea does not know you, stranger."
    return render_template("login.html", error=error)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))


@app.route("/search")
def search():
    term = request.args.get("q", "")
    query = f"SELECT name, origin, weight FROM cargo WHERE name LIKE '%{term}%'"
    rows = get_db().execute(query).fetchall()
    heading = Markup(f"Results for: {term}")
    return render_template("search.html", rows=rows, heading=heading)


@app.route("/crew/<int:crew_id>")
def crew_profile(crew_id):
    if "user" not in session:
        return redirect(url_for("login"))
    row = get_db().execute(
        "SELECT id, username, role, email, notes FROM crew WHERE id = ?", (crew_id,)
    ).fetchone()
    if row is None:
        return "No such crew member", 404
    return render_template("crew.html", member=row)


@app.route("/harbor")
def harbor():
    host = request.args.get("host", "")
    output = ""
    if host:
        output = subprocess.run(
            f"ping -c 1 {host}", shell=True, capture_output=True, text=True
        ).stdout
    return render_template("harbor.html", output=output, host=host)


@app.route("/manifest/import", methods=["GET", "POST"])
def manifest_import():
    items = None
    if request.method == "POST":
        data = request.form.get("manifest", "")
        items = pickle.loads(base64.b64decode(data))
    return render_template("import.html", items=items)


@app.route("/api/weather")
def api_weather():
    return {"port": "Hedeby", "forecast": "fair winds", "provider_key_id": Config.WEATHER_API_KEY[:7]}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
