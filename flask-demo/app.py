# app.py file
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def hello():
    return render_template("index.html")



@app.route('/greet', methods=["GET"])
def Greet():
    if "name" in request.args:
        name = request.args.get('name')
    else:
        name = "World"
    if "address" in request.args:
        address = request.args.get('address')
    else:
        address = " "
    return render_template("greet.html", name=name, address=address)


if __name__ == '__main__':
    app.run(debug=True)