from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def homepage():
    return render_template("home.html")

@app.route("/add-expense")
def add_expense():
    return render_template("add_expense.html")

if __name__ == "__main__":
    app.run(debug=True)