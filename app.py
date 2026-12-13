from flask import Flask, render_template

app = Flask(__name__)

projects = [
    {
        "title": "Pocket rooster",
        "stage": "Robot concept",
        "description": "I’m designing a small robot that can show emotions on a screen. I chose a rooster because its comb makes it easy to recognize even when the face is just two eyes.",
        "decision": "I wanted a smaller head without shrinking the display. My next step is to test how much room the screen and wires need inside a printed shell.",
        "tools": "Planned build · Raspberry Pi Zero 2 W, Python, 3D printing",
        "image": "rooster.svg",
        "alt": "A small white robot with a red comb, glowing eyes and orange feet.",
    },
    {
        "title": "Space Mission",
        "stage": "Cooperative game concept",
        "description": "I planned a 2D game where friends design a spacecraft together. A bigger camera gives the science team better images, but it also uses more power and produces more data.",
        "decision": "I split those decisions between players so they have a reason to talk. I chose one mission with two challenges for the first prototype.",
        "tools": "Design tools · NASA Space Apps brief, mission planning notes",
        "image": "space.svg",
        "alt": "A satellite with two solar panels orbiting a striped planet.",
    },
]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/projects")
def work():
    return render_template("projects.html", projects=projects)


@app.route("/contact")
def contact():
    return render_template("contact.html")
