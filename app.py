from flask import Flask, render_template, request, session
import random

app = Flask(__name__)
app.secret_key = "supersecretkey"

@app.route("/", methods=["GET", "POST"])
def home():
    if "secret" not in session:
        session["secret"] = random.randint(1, 100)
        session["attempts"] = 0

    message = ""

    if request.method == "POST":
        guess = int(request.form["guess"])
        session["attempts"] += 1

        if guess < session["secret"]:
            message = "Too low! Try higher 📈"
        elif guess > session["secret"]:
            message = "Too high! Try lower 📉"
        else:
            message = f"Correct! You got it in {session['attempts']} attempts! 🎉"
            session.clear()

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)
