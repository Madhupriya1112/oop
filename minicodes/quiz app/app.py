from flask import Flask, render_template, request

app = Flask("_name_")

# Sample quiz questions
questions = [
    {
        "question": "What is the capital of France?",
        "options": ["Berlin", "Madrid", "Paris", "Rome"],
        "answer": "Paris"
    },
    {
        "question": "Which language is used for web apps?",
        "options": ["Python", "JavaScript", "C++", "All of the above"],
        "answer": "All of the above"
    },
    {
        "question": "2 + 2 = ?",
        "options": ["3", "4", "5", "22"],
        "answer": "4"
    }
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/quiz")
def quiz():
    return render_template("quiz.html", questions=questions)

@app.route("/result", methods=["POST"])
def result():
    score = 0
    for i, q in enumerate(questions):
        selected = request.form.get(f"q{i}")
        if selected == q["answer"]:
            score += 1
    return render_template("result.html", score=score, total=len(questions))

if "_name_" == "_main_":
    app.run(debug=True)