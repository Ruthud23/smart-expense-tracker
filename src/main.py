from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# This defines what an expense looks like
class Expense(BaseModel):
    id: int
    title: str
    amount: float
    category: str
    date: str

# Temporary storage for expenses
expenses = []

@app.get("/")
def home():
    return {"message": "Smart Expense Tracker API is working"}

# Add an expense
@app.post("/expenses")
def add_expense(expense: Expense):
    expenses.append(expense)
    return expense
# View all expenses
@app.get("/expenses")
def get_expenses(category: str = None):
    if category:
        return [expense for expense in expenses if expense.category.lower() == category.lower()]
    return expenses
# Calculate total expenses
@app.get("/expenses/total")
def get_total():
    total = sum(expense.amount for expense in expenses)
    return {"total": total}
@app.get("/expenses/total/{category}")
def get_total_by_category(category: str):
    total = sum(
        expense.amount
        for expense in expenses
        if expense.category.lower() == category.lower()
    )
    return {"category": category, "total": total}
@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    for expense in expenses:
        if expense.id == expense_id:
            expenses.remove(expense)
            return {"message": "Expense deleted successfully"}

    return {"message": "Expense not found"}