""" CRUD endpoints for HistoricalStockPrice """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import HistoricalStockPrice
from app.schemas import HistoricalStockPriceCreate, HistoricalStockPriceOut

router = APIRouter(prefix="/historical-stock-prices", tags=["Historical Stock Prices"])


@router.get("", response_model=list[HistoricalStockPriceOut])
async def list_historical_prices(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(HistoricalStockPrice))
    return result.scalars().all()


@router.get("/stock/{ticker_symbol}", response_model=list[HistoricalStockPriceOut])
async def list_historical_prices_by_stock(ticker_symbol: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(HistoricalStockPrice)
        .where(HistoricalStockPrice.ticker_symbol == ticker_symbol.upper())
        .order_by(HistoricalStockPrice.date_time)
    )
    return result.scalars().all()


@router.get("/{stock_price_id}", response_model=HistoricalStockPriceOut)
async def get_historical_price(stock_price_id: int, db: AsyncSession = Depends(get_db)):
    price = await db.get(HistoricalStockPrice, stock_price_id)
    if not price:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Price record not found")
    return price


@router.post("", response_model=HistoricalStockPriceOut, status_code=status.HTTP_201_CREATED)
async def create_historical_price(payload: HistoricalStockPriceCreate, db: AsyncSession = Depends(get_db)):
    price = HistoricalStockPrice(**payload.model_dump())
    db.add(price)
    await db.commit()
    await db.refresh(price)
    return price


@router.delete("/{stock_price_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_historical_price(stock_price_id: int, db: AsyncSession = Depends(get_db)):
    price = await db.get(HistoricalStockPrice, stock_price_id)
    if not price:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Price record not found")
    await db.delete(price)
    await db.commit()
