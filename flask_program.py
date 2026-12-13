from flask import Flask         #imports Flask class from flask package

app = Flask(__name__)   #creates the web application

@app.route('/')         #@app.route will connect the URL to the function below it, when the URL is blank after / value is not provided
def main_page():
    return "Main page"  #should display Main page text


@app.route('/about')    #after the URL address / when the value is provided as about
def about():
    return "This is about page"  


@app.route('/contact')  
def contact():
    return "This is contact page"


@app.route('/student/<name>')   #here it will take the value dynamically Ex : /Student/John <> symbol tells URL can be changed.
def greet_person(name):
    return f"hello {name}"      #returns hello John


@app.route('/square/<int:number>')   #usually the values will be taken as string therefore int is used as datatype and same as previous line it will be dynamic
def square_number(number):
    num = number * number            
    return f"square of the number {number} is: {num}"   #it will print the square value


if __name__ == "__main__":    #it will start the server only when I run this file myself in terminal "python flask_program.py"
    app.run(debug=True)       #runs the program and can be debugged while running.
