from flask import Flask, render_template, request, session, redirect
import random

app = Flask(__name__)
app.secret_key = "supersecretkey"

@app.route("/", methods=["GET", "POST"])
def home():
    if "secret" not in session:
        session["secret"] = random.randint(1, 100)
        session["attempts"] = 0

    message = ""
    msg_class = ""
    won = False
    attempts = session.get("attempts", 0)

    if request.method == "POST":
        guess = int(request.form["guess"])
        session["attempts"] += 1
        attempts = session["attempts"]

        if guess < session["secret"]:
            message = "Too low! Try higher 📈"
            msg_class = "low"
        elif guess > session["secret"]:
            message = "Too high! Try lower 📉"
            msg_class = "high"
        else:
            won = True
            session["won"] = True

    return render_template("index.html",
        message=message,
        msg_class=msg_class,
        attempts=attempts,
        won=won
    )

@app.route("/new")
def new_game():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
