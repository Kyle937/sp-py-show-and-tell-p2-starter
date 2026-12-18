from flask import Flask, render_template, request
#args is a dictionary

app = Flask(__name__)
@app.route("/")
def index():
    return render_template("index.html")
@app.route("/mspaulino")
def mspaulino():
    return render_template("mspaulino.html")
@app.route("/Kyle")
def Kyle():
    return render_template("Kyle.html")