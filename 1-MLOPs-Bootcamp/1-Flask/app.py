from flask import Flask
'''
 It creates an instance of the Flask class, 
 which will be your WSGI (Web Server Gateway Interface) application.
'''
## WSGI application
app = Flask(__name__)

## Routing the application
## Route of the home page. Adding / will output this.
@app.route("/")
def welcome():
    return "Welcome to this best Flask course. This should be an amazing course"

## Route of the index page
@app.route("/index")
def index():
    return "Welcome to the index page."

## Entry point for any python file
if __name__ == "__main__":

    ## debug = True prevents restarting the server again and again
    app.run(debug = True)