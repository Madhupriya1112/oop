from flask import Flask, render_template, request

app = Flask(__name__)

SUBJECTS = [
    "Operating Sysytems",
    "Introduction to Programming",
    "Data Structures",
    "Web Development"
]

REGISTRANTS = {}

@app.route("/", methods=["Get"])
def home():
    return render_template("index.html", subjects=SUBJECTS)

@app.route("/register", methods=["POST"])
def register():
    name = request.form.get("name")
    subject =request.form.get("name")
    if not name or not subject:
        return render_template("failure.html")
    REGISTRANTS[name] = subject
    return render_template("Success.html")

@app.route("/registrants", methods=["GET"])
def registrants():
    return render_template("registrants.html", registrants=REGISTRANTS)

if __name__ == '__main__':
    app.run(debug=True)
