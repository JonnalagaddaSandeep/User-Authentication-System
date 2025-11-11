from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)


mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="login"
)



@app.route("/")
def register_page():
    return render_template('register.html')

@app.route("/register", methods=['POST'])
def register():
    
    cursor = mydb.cursor()

    fname = request.form['fname']
    lname = request.form['lname']
    email = request.form['mail']
    uname = request.form['uname']
    pwrd = request.form['pwrd']
    cpwrd = request.form['cpwrd']

    if pwrd != cpwrd:
        return "❌ Passwords do not match."

    query = "INSERT INTO users (firstname, lastname, email, username, password) VALUES (%s,%s,%s,%s,%s)"
    try:
        cursor.execute(query, (fname, lname, email, uname, pwrd))
        mydb.commit()
        return "✅ Registration Successful! <br><a href='/login'>Go to Login</a>"
    except mysql.connector.IntegrityError:
        return "⚠️ Username or Email already exists. <a href='/'>Try again</a>"

@app.route('/login')
def login_page():
    return render_template("login.html")

@app.route('/logincheck', methods=['POST'])
def logincheck():
    
    cursor = mydb.cursor()

    uname = request.form['username']
    pwd = request.form['password']

    query = "SELECT firstname, lastname, email, username FROM users WHERE username=%s AND password=%s"
    cursor.execute(query, (uname, pwd))
    user = cursor.fetchone()

    if user:
        return render_template("profile.html", user=user)
    else:
        
        return "❌ Invalid Username or Password! <br><a href='/login'>Try Again</a>"


if __name__ == '__main__':
    app.run(debug=True)
