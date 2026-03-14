from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/")
def Login():
    return render_template("Home.html")

@app.route("/submit", methods=["POST"])
def submit():
    username = request.form.get("Username")
    password = request.form.get("password")
    
    if username == "admin" and password == "Admin@1234":
        return render_template("welcome.html", name=username)
    else:
        return "Invalid credentials. Please try again."

if __name__ == "__main__":
    app.run(debug=True)