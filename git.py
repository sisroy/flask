from flask import Flask
from flask import request   # use to request something from url 

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "hello,world 1! "

@app.route("/hello1")
def hello_world2():
    return "hello,world 2! "

@app.route("/hello2")
def hello_world3():
    return "hello,world3 ! "

@app.route("/hello4")
def hello_world1():
    return "hello,world 4! "

@app.route("/test_func")
def test():
    a=5+6
    return "this is my first the function in flask {}".format(a)

@app.route("/input_url")
def request_input():
    data = request.args.get('x')
    return "this is input from url {}".format(data)


if __name__=="__main__":
    app.run(host="0.0.0.0")