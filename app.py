from flask import Flask, render_template, send_from_directory
import os
import json
from datetime import datetime

app = Flask(__name__)

DATA_DIR = "data"
PDF_DIR = os.path.join(DATA_DIR, "pdfs")
TEAM_FILE = os.path.join(DATA_DIR, "team.json")

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def load_team():
    if os.path.exists(TEAM_FILE):
        return load_json(TEAM_FILE).get("team", [])
    return []

def parse_date(date_str):
    try:
        return datetime.strptime(date_str, "%Y-%m-%d")
    except Exception:
        return None

def load_weeks():
    weeks = []
    for fname in os.listdir(DATA_DIR):
        if fname.endswith(".json") and fname != "team.json":
            week_data = load_json(os.path.join(DATA_DIR, fname))
            week_data["__date_obj"] = parse_date(week_data.get("date", ""))
            weeks.append(week_data)
    weeks.sort(key=lambda w: (w["__date_obj"] or datetime.min), reverse=True)
    return weeks

@app.route("/")
def index():
    team = load_team()
    return render_template("index.html", team=team, title="Tím a úlohy")

@app.route("/progress")
def progress():
    weeks = load_weeks()
    return render_template("progress.html", weeks=weeks, title="Priebežný stav")

@app.route("/pdf/<filename>")
def get_pdf(filename):
    return send_from_directory(PDF_DIR, filename)

if __name__ == "__main__":
    app.run(debug=True)
