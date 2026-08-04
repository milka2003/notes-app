from flask import Flask, request, redirect, render_template
import json
import os

app = Flask(__name__)
NOTES_FILE = "notes.json"

def load_notes():
    if not os.path.exists(NOTES_FILE):
        return[]
    with open(NOTES_FILE, "r") as f:
        return json.load(f)

def save_note(note):
    notes = load_notes()
    notes.append(note)
    with open(NOTES_FILE, "w") as f:
        json.dump(notes, f)

@app.route("/")
def index():
    notes = load_notes()
    return render_template("index.html", notes=notes)

@app.route("/add", methods=["POST"])
def add():
    note = request.form.get("note")
    if note:
        save_note(note)
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
    