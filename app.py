from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return "Hello, Flaskbook12!"

@app.route("/about")
def about():
    return "こんにちは, みなさん!"