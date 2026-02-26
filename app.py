from flask import Flask, render_template, request, session, redirect

app = Flask(__name__)
app.secret_key = "supersecretkey"

@app.route("/", methods=["GET", "POST"])
def index():

    # Initialize score
    if "score" not in session:
        session["score"] = 0

    prediction = None
    explanation = None
    confidence = None

    if request.method == "POST":

        study = float(request.form["study"])
        practice = float(request.form["practice"])
        focus = float(request.form["focus"])

        sleep = 24 - (study + practice)
        user_guess = request.form["guess"]

        # --- Realistic scoring system ---
        score_value = (
            (study * 2) +
            (practice * 2.5) +
            (focus * 1.5)
        )

        max_score = (24 * 2) + (24 * 2.5) + (10 * 1.5)
        probability = score_value / max_score

        result = 1 if probability >= 0.5 else 0
        confidence = round(probability * 100, 1)

        ai_result = "pass" if result == 1 else "fail"

        if ai_result == user_guess:
            session["score"] += 1

        if result == 1:
            prediction = "🎉 AI says: Likely to Pass!"
        else:
            prediction = "📚 AI says: Needs More Practice."

        explanation = "Study and practice hours strongly influence the result."

    return render_template(
        "index.html",
        prediction=prediction,
        explanation=explanation,
        score=session["score"],
        confidence=confidence
    )

@app.route("/reset")
def reset():
    session["score"] = 0
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)