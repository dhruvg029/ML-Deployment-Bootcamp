## flask app for simple app: hello world
from flask import Flask

## Create the flask application
app = Flask(__name__)

## app run with the text
@app.route('/', methods=['GET'])
def home():
    return "Hello World"

## Give the host and port numbers
if __name__ == "__main__":
    app.run(debug = True, host = "0.0.0.0", port = 5000)