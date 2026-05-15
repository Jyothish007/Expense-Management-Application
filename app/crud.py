from sqlalchemy.orm import Session
from sqlalchemy import extract
from datetime import datetime
import models
from schemas import ExpenseCreate

def create_expense(db: Session, expense: ExpenseCreate):
    db_expense = models.Expense(
        name=expense.name,
        amount=expense.amount,
        category=expense.category,
        created_at=datetime.utcnow()
    )
    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)
    return db_expense

def get_expenses(db: Session):
    return db.query(models.Expense).all()

def get_expenses_by_month(db: Session, year: int, month: int):
    return db.query(models.Expense).filter(
        extract("year", models.Expense.created_at) == year,
        extract("month", models.Expense.created_at) == month
    ).all()

def get_total(db: Session):
    expenses = db.query(models.Expense).all()
    total_expenses = sum(e.amount for e in expenses)
    total_salary = 100000
    return {
        "total_expenses": total_expenses,
        "total_salary": total_salary,
        "remaining_amount": total_salary - total_expenses
    }