""" Endpoints for Transaction management """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas import TransactionCreate, TransactionOut

router = APIRouter(prefix="/transactions", tags=["Transactions"])

_TXN_SELECT = """
    SELECT t.transaction_id,
           t.cost,
           t.shares_qty,
           t.date_time,
           t.type,
           t.portfolio_id,
           t.ticker_symbol,
           s.company_name
    FROM portfolio_tracker_schema.transaction t
    JOIN portfolio_tracker_schema.stock s ON t.ticker_symbol = s.ticker_symbol
"""


@router.get("", response_model=list[TransactionOut])
async def list_transactions(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(_TXN_SELECT + " ORDER BY t.date_time DESC"))
    return result.mappings().all()


@router.get("/portfolio/{portfolio_id}", response_model=list[TransactionOut])
async def list_transactions_by_portfolio(portfolio_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text(_TXN_SELECT + " WHERE t.portfolio_id = :id ORDER BY t.date_time DESC"),
        {"id": portfolio_id},
    )
    return result.mappings().all()


@router.get("/{transaction_id}", response_model=TransactionOut)
async def get_transaction(transaction_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text(_TXN_SELECT + " WHERE t.transaction_id = :id"),
        {"id": transaction_id},
    )
    txn = result.mappings().one_or_none()
    if not txn:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transaction not found")
    return txn


@router.post("", response_model=TransactionOut, status_code=status.HTTP_201_CREATED)
async def create_transaction(payload: TransactionCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text("""
            INSERT INTO portfolio_tracker_schema.transaction
                (cost, shares_qty, type, portfolio_id, ticker_symbol)
            VALUES (
                :cost,
                :shares_qty,
                CAST(:type AS portfolio_tracker_schema.transaction_type),
                :portfolio_id,
                :ticker_symbol
            )
            RETURNING transaction_id
        """),
        {
            "cost": payload.cost,
            "shares_qty": payload.shares_qty,
            "type": payload.type.value,
            "portfolio_id": payload.portfolio_id,
            "ticker_symbol": payload.ticker_symbol.upper(),
        },
    )
    new_id = result.scalar_one()
    await db.commit()
    result = await db.execute(
        text(_TXN_SELECT + " WHERE t.transaction_id = :id"),
        {"id": new_id},
    )
    return result.mappings().one()


@router.delete("/{transaction_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_transaction(transaction_id: int, db: AsyncSession = Depends(get_db)):
    check = await db.execute(
        text("SELECT 1 FROM portfolio_tracker_schema.transaction WHERE transaction_id = :id"),
        {"id": transaction_id},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transaction not found")
    await db.execute(
        text("DELETE FROM portfolio_tracker_schema.transaction WHERE transaction_id = :id"),
        {"id": transaction_id},
    )
    await db.commit()
