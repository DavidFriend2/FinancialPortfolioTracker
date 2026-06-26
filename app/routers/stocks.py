""" CRUD endpoints for Stock """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import require_admin_user
from app.database import get_db
from app.models import Stock
from app.schemas import StockCreate, StockUpdate, StockOut

router = APIRouter(prefix="/stocks", tags=["Stocks"])


@router.get("", response_model=list[StockOut])
async def list_stocks(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(
        """
        SELECT s.ticker_symbol AS ticker_symbol,
               s.company_name  AS company_name,
               s.exchange      AS exchange,
               u.username      AS updated_by
        FROM portfolio_tracker_schema.stock s
                 INNER JOIN portfolio_tracker_schema."user" u
                            ON s.updated_by_id = u.user_id
        """
    ))
    return result.mappings().all()


@router.get("/{ticker_symbol}", response_model=StockOut)
async def get_stock(ticker_symbol: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(
        """
        SELECT s.ticker_symbol AS ticker_symbol,
               s.company_name  AS company_name,
               s.exchange      AS exchange,
               u.username      AS updated_by
        FROM portfolio_tracker_schema.stock s
                 INNER JOIN portfolio_tracker_schema."user" u
                            ON s.updated_by_id = u.user_id
        WHERE s.ticker_symbol = :ticker_symbol
        """
    ), {'ticker_symbol': ticker_symbol.upper()})

    stock = result.mappings().one_or_none()
    if not stock:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Stock not found")
    return stock


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_stock(
    payload: StockCreate,
    db: AsyncSession = Depends(get_db),
    _admin = Depends(require_admin_user),
):
    stock = Stock(**payload.model_dump())
    db.add(stock)
    await db.commit()
    await db.refresh(stock)


@router.patch("/{ticker_symbol}")
async def update_stock(
    ticker_symbol: str,
    payload: StockUpdate,
    db: AsyncSession = Depends(get_db),
    _admin = Depends(require_admin_user),
):
    stock = await db.get(Stock, ticker_symbol.upper())
    if not stock:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Stock not found")
    for field, value in payload.model_dump(exclude_none=True).items():
        setattr(stock, field, value)
    await db.commit()
    await db.refresh(stock)


@router.delete("/{ticker_symbol}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_stock(
    ticker_symbol: str,
    db: AsyncSession = Depends(get_db),
    _admin = Depends(require_admin_user),
):
    stock = await db.get(Stock, ticker_symbol.upper())
    if not stock:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Stock not found")
    await db.delete(stock)
    await db.commit()
