
from flask import (
    Flask, render_template, request,
    redirect, url_for, session, render_template_string
)

from storage import load_decks, save_result, load_progress

app = Flask(__name__)
app.secret_key = "quizcraft-development-secret-key"


@app.route("/")
def home():
    decks = load_decks()
    deck_data = []

    for deck in decks.values():
        deck_data.append({
            "name": deck.name,
            "description": deck.description,
            "questions_count": len(deck.get_questions())
        })

    return render_template("home.html", decks=deck_data)


@app.route("/start/<path:deck_name>", methods=["GET", "POST"])
def start_quiz(deck_name):
    decks = load_decks()
    deck = decks.get(deck_name)

    if deck is None:
        return "Quiz deck not found.", 404

    if request.method == "POST":
        player_name = request.form.get("player_name", "").strip()

        if player_name:
            session["player_name"] = player_name
            session["deck_name"] = deck_name
            session["question_number"] = 0
            session["score"] = 0
            session["wrong_questions"] = []

            return redirect(url_for("play", deck_name=deck_name))

    return render_template("start_quiz.html", deck_name=deck.name)


@app.route("/play/<path:deck_name>", methods=["GET", "POST"])
def play(deck_name):
    decks = load_decks()
    deck = decks.get(deck_name)

    if deck is None:
        return "Quiz deck not found.", 404

    if session.get("deck_name") != deck_name:
        return redirect(url_for("start_quiz", deck_name=deck_name))

    questions = deck.get_questions()
    question_number = session.get("question_number", 0)

    if question_number >= len(questions):
        return redirect(url_for("results"))

    current_question = questions[question_number]

    if request.method == "POST":
        user_answer = request.form.get("answer", "").strip()

        if current_question.check(user_answer):
            session["score"] = session.get("score", 0) + 1
        else:
            wrong_questions = session.get("wrong_questions", [])
            wrong_questions.append(current_question.id)
            session["wrong_questions"] = wrong_questions

        question_number += 1
        session["question_number"] = question_number

        if question_number >= len(questions):
            result = {
                "deck": deck.name,
                "score": session["score"],
                "total": len(questions),
                "percentage": round(
                    session["score"] / len(questions) * 100, 2
                ) if questions else 0,
                "wrong_questions": session["wrong_questions"]
            }

            save_result(session["player_name"], result)
            session["last_result"] = result

            session.pop("deck_name", None)
            session.pop("question_number", None)
            session.pop("score", None)
            session.pop("wrong_questions", None)
            session.pop("player_name", None)

            return redirect(url_for("results"))

        return redirect(url_for("play", deck_name=deck_name))

    return render_template(
        "quiz.html",
        deck_name=deck.name,
        question=current_question,
        question_number=question_number + 1,
        total=len(questions)
    )


@app.route("/results")
def results():
    result = session.get("last_result")

    if not result:
        return redirect(url_for("home"))

    decks = load_decks()
    deck = decks.get(result["deck"])
    wrong_answers = []

    if deck:
        wrong_ids = result.get("wrong_questions", [])

        for question in deck.get_questions():
            if question.id in wrong_ids:
                wrong_answers.append({
                    "text": question.text,
                    "answer": question.answer
                })

    return render_template(
        "results.html",
        result=result,
        wrong_answers=wrong_answers
    )


@app.route("/stats")
def stats():
    progress = load_progress()
    players = progress.get("players", {})

    return render_template_string("""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>QuizCraft - Statistics</title>
        <link rel="stylesheet"
              href="{{ url_for('static', filename='style.css') }}">
    </head>
    <body>
        <header>
            <h1>QuizCraft Statistics</h1>
            <p>Player performance and quiz history</p>
        </header>

        <main>
            <section class="quiz-card">
                <h2>Player Statistics</h2>

                {% if players %}
                    <div style="overflow-x:auto;">
                    <table style="width:100%; border-collapse:collapse;">
                        <tr>
                            <th style="text-align:left; padding:12px;">Player</th>
                            <th style="text-align:left; padding:12px;">Quiz</th>
                            <th style="text-align:left; padding:12px;">Attempts</th>
                            <th style="text-align:left; padding:12px;">Best Score</th>
                        </tr>

                        {% for player_name, player_data in players.items() %}
                            {% for deck_name, deck_data in player_data.decks.items() %}
                                <tr>
                                    <td style="padding:12px;">{{ player_name }}</td>
                                    <td style="padding:12px;">{{ deck_name }}</td>
                                    <td style="padding:12px;">
                                        {{ deck_data.attempts|length }}
                                    </td>
                                    <td style="padding:12px;">
                                        {{ deck_data.best_score }}%
                                    </td>
                                </tr>
                            {% endfor %}
                        {% endfor %}
                    </table>
                    </div>
                {% else %}
                    <p>No quiz attempts recorded yet. Play a quiz to see your statistics!</p>
                {% endif %}

                <a href="{{ url_for('home') }}">Back to Home</a>
            </section>
        </main>

        <footer>
            <p>QuizCraft | Learn, Play and Improve!</p>
        </footer>
    </body>
    </html>
    """, players=players)


if __name__ == "__main__":
    app.run(debug=True)
