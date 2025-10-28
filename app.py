from flask import Flask, render_template
from datetime import datetime, timedelta

app = Flask(__name__)

# ---- MODEL LAYER ----
# Each planet has name, type, is_featured, and created_at
planets = [
    {"name": "Mercury", "type": "Terrestrial", "is_featured": False, "created_at": datetime.now() - timedelta(minutes=10)},
    {"name": "Venus", "type": "Terrestrial", "is_featured": True, "created_at": datetime.now() - timedelta(hours=2)},
    {"name": "Earth", "type": "Terrestrial", "is_featured": True, "created_at": datetime.now() - timedelta(days=1)},
    {"name": "Mars", "type": "Terrestrial", "is_featured": False, "created_at": datetime.now() - timedelta(minutes=30)},
    {"name": "Jupiter", "type": "Gas Giant", "is_featured": True, "created_at": datetime.now() - timedelta(days=3)},
    {"name": "Saturn", "type": "Gas Giant", "is_featured": False, "created_at": datetime.now() - timedelta(hours=5)},
    {"name": "Uranus", "type": "Ice Giant", "is_featured": False, "created_at": datetime.now() - timedelta(minutes=45)},
    {"name": "Neptune", "type": "Ice Giant", "is_featured": True, "created_at": datetime.now() - timedelta(days=2)},
]

# Helper function to show “X minutes/hours/days ago”
def time_since(dt):
    diff = datetime.now() - dt
    seconds = diff.total_seconds()
    if seconds < 60:
        return f"{int(seconds)} seconds ago"
    elif seconds < 3600:
        return f"{int(seconds // 60)} minutes ago"
    elif seconds < 86400:
        return f"{int(seconds // 3600)} hours ago"
    else:
        return f"{int(seconds // 86400)} days ago"

@app.template_filter('time_since')
def time_since_filter(dt):
    return time_since(dt)

# ---- ROUTES ----

@app.route("/")
def home():
    now = datetime.now()
    return render_template("index.html", year=now.year, month=now.strftime("%B"))

@app.route("/solar-system")
def solar_system():
    return render_template("solar_system.html", planet_count=len(planets))

@app.route("/planets")
def all_planets():
    return render_template("planets.html", planets=planets, title="All Planets")

@app.route("/featured")
def featured_planets():
    featured = [p for p in planets if p["is_featured"]]
    return render_template("planets.html", planets=featured, title="Featured Planets")


































