from flask import Flask, render_template, request
#args is a dictionary

app = Flask(__name__)
@app.route("/")
def index():
    return render_template("index.html")
def mspaulino():
    return render_template("mspaulino.html")
def Kyle():
    return render_template("Kyle.html")
#Chokokutai