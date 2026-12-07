from flask import Flask, render_template
## render_template redirects to the HTML page
'''
 It creates an instance of the Flask class, 
 which will be your WSGI (Web Server Gateway Interface) application.
'''
## WSGI application
app = Flask(__name__)

## Routing the application
@app.route("/")
def welcome():
    return "<html><H1>Welcome to the flask course</H1></html>"

## Routing the application with index
@app.route("/index")
def index():
    return render_template('index.html')

## Routing the application with about
@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == "__main__":
    app.run(debug = True)