from flask import Flask, render_template, redirect, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///expenses.db"

db = SQLAlchemy(app)

class Expense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    expense_name = db.Column(db.String(100), nullable=False)
    amount = db.Column(db.Float, nullable=False)

@app.route("/")
def homepage():
    expenses = Expense.query.all()

    return render_template(
        "home.html",
        expenses = expenses
    )

@app.route("/add-expense", methods=["GET", "POST"])
def add_expense():

    if request.method == "POST":

        expense_name = request.form["expense_name"]
        amount = request.form["amount"]

        new_expense = Expense(
            expense_name=expense_name,
            amount=amount
        )

        db.session.add(new_expense)
        db.session.commit()

        return "Expense added successfully!"
    
    return render_template("add_expense.html")

@app.route("/delete-expense/<int:id>", methods=["POST"])
def delete_expense(id):

    expense = Expense.query.get_or_404(id)

    db.session.delete(expense)
    db.session.commit()

    return "Expense deleted successfully!"

@app.route("/edit-expense/<int:id>", methods=["GET", "POST"])
def edit_expense(id):

    expense = Expense.query.get_or_404(id)

    if request.method == "POST":

        expense.expense_name = request.form["expense_name"]
        expense.amount = request.form["amount"]

        db.session.commit()

        return redirect("/")

    return render_template(
        "edit_expense.html",
        expense=expense
    )

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)