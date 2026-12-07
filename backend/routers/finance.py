from datetime import datetime
from typing import List, Optional

import yfinance as yf
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session

from ..auth import get_current_user
from ..database import get_db
from ..models import Budget, Reminder, Transaction, User

router = APIRouter(prefix="/api", tags=["finance"])


class TransactionCreate(BaseModel):
    description: str
    amount: float
    category: str = "Other"
    tx_type: str = "expense"
    occurred_at: Optional[datetime] = None


class TransactionOut(TransactionCreate):
    id: int

    class Config:
        from_attributes = True


class BudgetCreate(BaseModel):
    category: str
    monthly_limit: float


class BudgetOut(BudgetCreate):
    id: int

    class Config:
        from_attributes = True


class ReminderCreate(BaseModel):
    title: str
    due_at: datetime
    amount: Optional[float] = None


class ReminderOut(ReminderCreate):
    id: int
    is_completed: bool

    class Config:
        from_attributes = True


@router.get("/transactions", response_model=List[TransactionOut])
def list_transactions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return (
        db.query(Transaction)
        .filter(Transaction.user_id == current_user.id)
        .order_by(Transaction.occurred_at.desc())
        .all()
    )


@router.post("/transactions", response_model=TransactionOut, status_code=status.HTTP_201_CREATED)
def create_transaction(
    payload: TransactionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    tx = Transaction(
        user_id=current_user.id,
        description=payload.description,
        amount=payload.amount,
        category=payload.category,
        tx_type=payload.tx_type,
        occurred_at=payload.occurred_at or datetime.utcnow(),
    )
    db.add(tx)
    db.commit()
    db.refresh(tx)
    return tx


@router.delete("/transactions/{tx_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_transaction(
    tx_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    tx = db.query(Transaction).filter(Transaction.id == tx_id, Transaction.user_id == current_user.id).first()
    if not tx:
        raise HTTPException(status_code=404, detail="Transaction not found")
    db.delete(tx)
    db.commit()


@router.get("/budgets", response_model=List[BudgetOut])
def list_budgets(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return db.query(Budget).filter(Budget.user_id == current_user.id).all()


@router.post("/budgets", response_model=BudgetOut, status_code=status.HTTP_201_CREATED)
def create_budget(
    payload: BudgetCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    budget = Budget(
        user_id=current_user.id,
        category=payload.category,
        monthly_limit=payload.monthly_limit,
    )
    db.add(budget)
    db.commit()
    db.refresh(budget)
    return budget


@router.get("/reminders", response_model=List[ReminderOut])
def list_reminders(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return (
        db.query(Reminder)
        .filter(Reminder.user_id == current_user.id)
        .order_by(Reminder.due_at.asc())
        .all()
    )


@router.post("/reminders", response_model=ReminderOut, status_code=status.HTTP_201_CREATED)
def create_reminder(
    payload: ReminderCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    reminder = Reminder(
        user_id=current_user.id,
        title=payload.title,
        due_at=payload.due_at,
        amount=payload.amount,
    )
    db.add(reminder)
    db.commit()
    db.refresh(reminder)
    return reminder


@router.patch("/reminders/{reminder_id}/toggle", response_model=ReminderOut)
def toggle_reminder(
    reminder_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    reminder = db.query(Reminder).filter(Reminder.id == reminder_id, Reminder.user_id == current_user.id).first()
    if not reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")
    reminder.is_completed = not reminder.is_completed
    db.commit()
    db.refresh(reminder)
    return reminder


@router.get("/market/quote/{symbol}")
def get_market_quote(symbol: str):
    ticker = yf.Ticker(symbol.upper())
    info = ticker.fast_info
    price = getattr(info, "last_price", None)
    if price is None:
        raise HTTPException(status_code=404, detail=f"Quote not available for {symbol}")
    return {
        "symbol": symbol.upper(),
        "price": float(price),
        "currency": getattr(info, "currency", "USD"),
    }
