from flask import Flask, request
from function import add, sub, mul, div

app = Flask(__name__)

@app.route('/trial', methods=['POST'])
def trails():
    num1 = float(request.form['num1'])
    num2 = float(request.form['num2'])
    op = request.form['op']

    if op == 'sum':
        response = add(num1,num2)
    elif op == 'sub':
        response = sub(num1,num2)
    elif op == 'mul':
        response = mul(num1,num2)
    elif op == 'div':
        response = div(num1,num2)
    else:
        response = "Invalid operator"

    return str(response)

app.run()