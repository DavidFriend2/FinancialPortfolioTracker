""" Endpoints for Historical Stock Price management """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas import HistoricalStockPriceCreate, HistoricalStockPriceOut

router = APIRouter(prefix="/historical-stock-prices", tags=["Historical Stock Prices"])

_HSP_SELECT = """
    SELECT stock_price_id, date_time, price, ticker_symbol
    FROM portfolio_tracker_schema.historical_stock_price
"""


@router.get("", response_model=list[HistoricalStockPriceOut])
async def list_historical_prices(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(_HSP_SELECT))
    return result.mappings().all()


@router.get("/stock/{ticker_symbol}", response_model=list[HistoricalStockPriceOut])
async def list_historical_prices_by_stock(ticker_symbol: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text(_HSP_SELECT + " WHERE ticker_symbol = :ticker ORDER BY date_time"),
        {"ticker": ticker_symbol.upper()},
    )
    return result.mappings().all()


@router.get("/{stock_price_id}", response_model=HistoricalStockPriceOut)
async def get_historical_price(stock_price_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text(_HSP_SELECT + " WHERE stock_price_id = :id"),
        {"id": stock_price_id},
    )
    price = result.mappings().one_or_none()
    if not price:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Price record not found")
    return price


@router.post("", response_model=HistoricalStockPriceOut, status_code=status.HTTP_201_CREATED)
async def create_historical_price(payload: HistoricalStockPriceCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text("""
            INSERT INTO portfolio_tracker_schema.historical_stock_price (price, ticker_symbol)
            VALUES (:price, :ticker)
            RETURNING stock_price_id, date_time, price, ticker_symbol
        """),
        {"price": payload.price, "ticker": payload.ticker_symbol.upper()},
    )
    row = result.mappings().one()
    await db.commit()
    return row


@router.delete("/{stock_price_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_historical_price(stock_price_id: int, db: AsyncSession = Depends(get_db)):
    check = await db.execute(
        text("SELECT 1 FROM portfolio_tracker_schema.historical_stock_price WHERE stock_price_id = :id"),
        {"id": stock_price_id},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Price record not found")
    await db.execute(
        text("DELETE FROM portfolio_tracker_schema.historical_stock_price WHERE stock_price_id = :id"),
        {"id": stock_price_id},
    )
    await db.commit()
