from flask import Flask, render_template, request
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

## GET request is by default: to get the webpages
@app.route("/index", methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

## POST and GET requests
@app.route('/form', methods = ['GET', 'POST'])
def form():
    ## Capture information using POST request
    ## Get information using GET request
    if request.method == 'POST':
        name = request.form['name']
        return f'Hello {name}!'
    return render_template('form.html')

## After clicking submit button, it will POST information
@app.route('/submit', methods = ['GET','POST'])
def submit():
    if request.method == 'POST':
        name = request.form['name']
        return f'Hello {name}!'
    return render_template('form.html')

if __name__ == "__main__":
    app.run(debug = True)