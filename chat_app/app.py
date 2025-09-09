from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_session import Session

app = Flask(__name__)
app.secret_key = "secret"
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

messages = []

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        session["username"] = username
        return redirect(url_for("chat"))
    return render_template("name.html")

@app.route("/chat")
def chat():
    if "username" not in session:
        return redirect(url_for("login"))
    return render_template("chat.html", username=session["username"])

@app.route("/send", methods=["POST"])
def send():
    data = request.get_json()
    user = data.get("user")
    msg = data.get("message")
    messages.append({"user": user, "message": msg})
    return jsonify(success=True)

@app.route("/messages")
def get_messages():
    return jsonify(messages)

if __name__ == "__main__":
    app.run(debug=True)
