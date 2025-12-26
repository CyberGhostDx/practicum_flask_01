from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def hello_world():
    return render_template("index.html")


@app.route("/hello/")
def hello_world1():
    return "Hi my name is someone"
