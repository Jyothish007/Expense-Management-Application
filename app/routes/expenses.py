from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from schemas import ExpenseCreate, ExpenseResponse 
from database import get_db
import crud

router = APIRouter()

@router.post("/expenses/")
async def create_expense(expense: ExpenseCreate, db: Session = Depends(get_db)):
    return crud.create_expense(db, expense)

@router.get("/expenses/")
async def get_expenses(db: Session = Depends(get_db)):
    return crud.get_expenses(db)

@router.get("/expenses/month/{year}/{month}/", response_model=list[ExpenseResponse])
async def get_expenses_by_month(year: int, month: int, db: Session = Depends(get_db)):
    return crud.get_expenses_by_month(db, year, month)

@router.get("/totals/")
async def get_total(db: Session = Depends(get_db)):
    return crud.get_total(db)