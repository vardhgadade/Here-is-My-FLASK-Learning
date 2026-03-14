from flask import Flask, request, redirect, url_for, session, Response

app = Flask(__name__)

app.secret_key = "Supersecret"

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "Admin@1234":
            session["username"] = username
            return redirect(url_for("Welcome"))
        else:
            return Response("Invalid Credentials. Try Again!", mimetype="text/plain")

    return '''
         <h2>Login Page</h2>
         <form method="POST">
             <input type="text" name="username" placeholder="Username" required><br>
             <input type="password" name="password" placeholder="Password" required><br>
             <input type="submit" value="Login">
         </form>
    '''


@app.route("/Welcome")
def Welcome():
    if "username" in session:
        return f'''
        <h2>Welcome {session["username"]}</h2>
        <a href="{url_for('logout')}">Logout</a>
        '''
    else:
        return redirect(url_for("login"))


@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
