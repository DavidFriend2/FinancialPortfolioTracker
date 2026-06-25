""" Stock router """

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import Stock
from app.schemas import StockCreate, StockUpdate, StockResponse

router = APIRouter(prefix="/stocks", tags=["Stocks"])


@router.get("", response_model=list[StockResponse])
async def get_stocks(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Stock))
    return result.scalars().all()


@router.get("/{ticker_symbol}", response_model=StockResponse)
async def get_stock(ticker_symbol: str, db: AsyncSession = Depends(get_db)):
    stock = await db.get(Stock, ticker_symbol)
    if not stock:
        raise HTTPException(status_code=404, detail="Stock not found")
    return stock


@router.post("", response_model=StockResponse, status_code=201)
async def create_stock(payload: StockCreate, db: AsyncSession = Depends(get_db)):
    stock = Stock(**payload.model_dump())
    db.add(stock)
    await db.commit()
    await db.refresh(stock)
    return stock


@router.patch("/{ticker_symbol}", response_model=StockResponse)
async def update_stock(ticker_symbol: str, payload: StockUpdate, db: AsyncSession = Depends(get_db)):
    stock = await db.get(Stock, ticker_symbol)
    if not stock:
        raise HTTPException(status_code=404, detail="Stock not found")
    for field, value in payload.model_dump(exclude_none=True).items():
        setattr(stock, field, value)
    await db.commit()
    await db.refresh(stock)
    return stock


@router.delete("/{ticker_symbol}", status_code=204)
async def delete_stock(ticker_symbol: str, db: AsyncSession = Depends(get_db)):
    stock = await db.get(Stock, ticker_symbol)
    if not stock:
        raise HTTPException(status_code=404, detail="Stock not found")
    await db.delete(stock)
    await db.commit()
