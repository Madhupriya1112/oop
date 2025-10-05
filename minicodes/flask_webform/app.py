from flask import Flask, render_template, request

app = Flask("_name_")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name")
    email = request.form.get("email")
    return render_template("result.html", name=name, email=email)

if "_name_" == "_main_":
    app.run(debug=True)