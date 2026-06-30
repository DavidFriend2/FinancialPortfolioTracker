""" Endpoints for Stock management """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import require_user_type
from app.database import get_db
from app.models import UserType
from app.schemas import StockCreate, StockUpdate, StockOut

router = APIRouter(prefix="/stocks", tags=["Stocks"])

_STOCK_SELECT = """
                SELECT s.ticker_symbol,
                       s.company_name,
                       s.exchange,
                       u.username AS updated_by
                FROM portfolio_tracker_schema.stock s
                         INNER JOIN portfolio_tracker_schema."user" u ON s.updated_by_id = u.user_id \
                """


@router.get("", response_model=list[StockOut])
async def list_stocks(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(_STOCK_SELECT + "ORDER BY ticker_symbol"))
    return result.mappings().all()


@router.get("/{ticker_symbol}", response_model=StockOut)
async def get_stock(ticker_symbol: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text(_STOCK_SELECT + " WHERE s.ticker_symbol = :ticker"),
        {"ticker": ticker_symbol.upper()},
    )
    stock = result.mappings().one_or_none()
    if not stock:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Stock not found")
    return stock


@router.post("", response_model=StockOut, status_code=status.HTTP_201_CREATED)
async def create_stock(
        payload: StockCreate,
        db: AsyncSession = Depends(get_db),
        _admin=Depends(require_user_type(UserType.ADMIN)),
):
    await db.execute(
        text("""
             INSERT INTO portfolio_tracker_schema.stock (ticker_symbol, company_name, exchange, updated_by_id)
             VALUES (:ticker, :company_name, :exchange, :updated_by_id)
             """),
        {
            "ticker": payload.ticker_symbol.upper(),
            "company_name": payload.company_name,
            "exchange": payload.exchange,
            "updated_by_id": payload.updated_by_id,
        },
    )
    await db.commit()
    result = await db.execute(
        text(_STOCK_SELECT + " WHERE s.ticker_symbol = :ticker"),
        {"ticker": payload.ticker_symbol.upper()},
    )
    return result.mappings().one()


@router.patch("/{ticker_symbol}", response_model=StockOut)
async def update_stock(
        ticker_symbol: str,
        payload: StockUpdate,
        db: AsyncSession = Depends(get_db),
        _admin=Depends(require_user_type(UserType.ADMIN)),
):
    ticker = ticker_symbol.upper()
    check = await db.execute(
        text("SELECT 1 FROM portfolio_tracker_schema.stock WHERE ticker_symbol = :ticker"),
        {"ticker": ticker},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Stock not found")

    await db.execute(
        text("""
             UPDATE portfolio_tracker_schema.stock
             SET company_name  = COALESCE(:company_name, company_name),
                 exchange      = COALESCE(:exchange, exchange),
                 updated_by_id = COALESCE(:updated_by_id, updated_by_id)
             WHERE ticker_symbol = :ticker
             """),
        {
            "ticker": ticker,
            "company_name": payload.company_name,
            "exchange": payload.exchange,
            "updated_by_id": payload.updated_by_id,
        },
    )
    await db.commit()
    result = await db.execute(
        text(_STOCK_SELECT + " WHERE s.ticker_symbol = :ticker"),
        {"ticker": ticker},
    )
    return result.mappings().one()


@router.delete("/{ticker_symbol}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_stock(
        ticker_symbol: str,
        db: AsyncSession = Depends(get_db),
        _admin=Depends(require_user_type(UserType.ADMIN)),
):
    ticker = ticker_symbol.upper()

    check = await db.execute(
        text("SELECT 1 FROM portfolio_tracker_schema.stock WHERE ticker_symbol = :ticker"),
        {"ticker": ticker},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Stock not found")

    txn_count = await db.execute(
        text("SELECT COUNT(*) FROM portfolio_tracker_schema.transaction WHERE ticker_symbol = :ticker"),
        {"ticker": ticker},
    )
    if txn_count.scalar() > 0:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Cannot delete stock with existing transactions - financial records must be preserved",
        )

    await db.execute(
        text("DELETE FROM portfolio_tracker_schema.watches WHERE ticker_symbol = :ticker"),
        {"ticker": ticker},
    )
    await db.execute(
        text("DELETE FROM portfolio_tracker_schema.historical_stock_price WHERE ticker_symbol = :ticker"),
        {"ticker": ticker},
    )
    await db.execute(
        text("DELETE FROM portfolio_tracker_schema.stock WHERE ticker_symbol = :ticker"),
        {"ticker": ticker},
    )
    await db.commit()
