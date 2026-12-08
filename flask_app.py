from flask import Flask, request
import pickle

app = Flask(__name__)

@app.route('/')
def name():
    return "student1 and student2 are absent today"

@app.route('/present')
def presentees():
    return "21 students were present today"

@app.route('/link/<int:a>/<int:b>')
def sum(a,b):
    return f"{a+b} is the total strength of PGA44 and PGA45"

app.run()