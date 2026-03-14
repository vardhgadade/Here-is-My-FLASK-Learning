from flask import Flask, request, redirect, url_for, session, Response
from flask import render_template

app = Flask(__name__)

@app.route("/")
def Login():
    return render_template("Home.html")

@app.route("/submit",methods=["POST"])
def submit():
    username = request.form.get("Username")
    password = request.form.get("password")

    valid_users={
        "admin":"Admin@1234",
        "user1":"User1@1234",
        "user2":"User2@1234"
    }

    if username in valid_users and password==valid_users[username]:
        return render_template("welcome.html", name=username)
    else:
        return "Invalid credentials. Please try again."

if __name__ == "__main__":
    app.run(debug=True)
