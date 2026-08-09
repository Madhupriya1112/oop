#
# file : app.py
#
# This is the main application logic for the great to app we are buliding.
#
# To run this file.
# uv run app.py
# once flask server starts go to http://127.0.0.1:5000

import os
from flask import Flask, render_template, request, redirect, url_for
from todo_api import add_todo, toggle_todo, delete_todo
 
# Get the directory of the current script.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Define the path to the JSON file.
JSON__FILE = os.path.join(BASE_DIR, "package.json")

# create the flask application instance.
app = Flask(__name__)

# -- Routes --

@app.route('/')
def index():
    """Renders the main page showing all todos."""
    try:
        todos = add_todo(JSON__FILE)
    except Exception as e:
        return f"An error occured: {e}", 500
        
# router for home page of tofo app.
@app.route("/")
def todo():
    '''Return index.html home for base route'''
    try:
        return render_template("index.html")
    except Exception as e:
        return f"An error occured: {e}", 500

# Method to create a new todo in our database
@app.route("/add", methods=["post"])
def add():
    '''Take the body of the post and create a new TODO item in the database '''
    try:
        task = request.form.get("task")
        add_todo(JSON__FILE, task)
        return redirect(url_for("index"))
    except Exception as e:
        return f"An error occurred while updating the task: {e}", 500
    
@app.route("/delete/<int:todo_id>", method=["POST"])
def delete(todo_id):
    """handles deleting a to-do."""
    try:
        delete_todo(JSON__FILE, todo_id)
        return redirect(url_for("index"))
    except Exception as e:
        return f"An error occurred while deleting the task: {e}", 500
    # Make sure this is not a duplicate of existing.
    return "TODO"




if __name__ == "__main__":
    app.run(debug=True)