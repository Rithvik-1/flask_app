from flask import Flask
from flask import request
app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello World!'

@app.route('/one')
def one():
    return 'Hello World! 1'

@app.route('/two')
def two():
    return 'Hello World! 2'

@app.route("/test")
def test():
    a = 5+6
    return "this is my first fun in flask {}".format(a)

@app.route('/input_url')
def request_input():
    data = request.args.get('x')
    return "this is my input from url {}".format(data)

if __name__ == '__main__':
    app.run()