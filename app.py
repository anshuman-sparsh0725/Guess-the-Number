import os
from flask import Flask, render_template, request, session, redirect, url_for
import random

app = Flask(__name__)


app.secret_key = os.getenv('SECRET_KEY', 'a-default-secret-key-for-local-use')

@app.route("/")
def index():
    if 'secret_number' not in session:
        session['secret_number'] = random.randint(1, 100)
    return render_template("index.html")

@app.route("/guess", methods=["POST"])
def guess():
    message = ""
    try:
        user_guess = int(request.form['guess'])
        secret_number = session.get('secret_number')
        
        if user_guess < secret_number:
            message = "Too low! Try again."
        elif user_guess > secret_number:
            message = "Too high! Try again."
        else:
            message = f"Correct! The number was {secret_number}. Great job!"
            session.pop('secret_number', None)
            
    except (ValueError, KeyError):
        message = "Please enter a valid number."
        
    return render_template("index.html", message=message)

@app.route("/reset")
def reset():
    session.clear()
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)