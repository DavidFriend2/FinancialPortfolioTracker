""" Statistical report endpoints using SQL aggregate functions """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import HistoricalStockPrice, Portfolio, SiteUsageLog, Stock, Transaction
from app.schemas import (
    PortfolioCashSummaryOut,
    SiteUsageSummaryOut,
    StockCountByExchangeOut,
    StockPriceSummaryOut,
    TransactionSummaryOut,
)

router = APIRouter(prefix="/reports", tags=["Reports"])


@router.get("/portfolio-cash-summary", response_model=PortfolioCashSummaryOut)
async def portfolio_cash_summary(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(
            func.count(Portfolio.portfolio_id).label("portfolio_count"),
            func.sum(Portfolio.cash_balance).label("total_cash_balance"),
            func.avg(Portfolio.cash_balance).label("average_cash_balance"),
            func.min(Portfolio.cash_balance).label("minimum_cash_balance"),
            func.max(Portfolio.cash_balance).label("maximum_cash_balance"),
        )
    )
    row = result.mappings().one()
    return PortfolioCashSummaryOut(**row)


@router.get("/transaction-summary", response_model=list[TransactionSummaryOut])
async def transaction_summary(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(
            Transaction.type.label("transaction_type"),
            func.count(Transaction.transaction_id).label("transaction_count"),
            func.sum(Transaction.cost).label("total_cost"),
            func.avg(Transaction.cost).label("average_cost"),
            func.min(Transaction.cost).label("minimum_cost"),
            func.max(Transaction.cost).label("maximum_cost"),
            func.sum(Transaction.shares_qty).label("total_shares"),
        )
        .group_by(Transaction.type)
        .order_by(Transaction.type)
    )
    return [TransactionSummaryOut(**row) for row in result.mappings().all()]


@router.get("/stock-price-summary/{ticker_symbol}", response_model=StockPriceSummaryOut)
async def stock_price_summary(ticker_symbol: str, db: AsyncSession = Depends(get_db)):
    normalized_ticker = ticker_symbol.upper()
    result = await db.execute(
        select(
            HistoricalStockPrice.ticker_symbol.label("ticker_symbol"),
            func.count(HistoricalStockPrice.stock_price_id).label("price_count"),
            func.avg(HistoricalStockPrice.price).label("average_price"),
            func.min(HistoricalStockPrice.price).label("minimum_price"),
            func.max(HistoricalStockPrice.price).label("maximum_price"),
        )
        .where(HistoricalStockPrice.ticker_symbol == normalized_ticker)
        .group_by(HistoricalStockPrice.ticker_symbol)
    )
    row = result.mappings().one_or_none()
    if row is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No historical prices found for stock",
        )
    return StockPriceSummaryOut(**row)


@router.get("/stock-count-by-exchange", response_model=list[StockCountByExchangeOut])
async def stock_count_by_exchange(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(
            Stock.exchange.label("exchange"),
            func.count(Stock.ticker_symbol).label("stock_count"),
        )
        .group_by(Stock.exchange)
        .order_by(Stock.exchange)
    )
    return [StockCountByExchangeOut(**row) for row in result.mappings().all()]


@router.get("/site-usage-summary", response_model=list[SiteUsageSummaryOut])
async def site_usage_summary(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(
            SiteUsageLog.log_type.label("log_type"),
            func.count(SiteUsageLog.log_id).label("log_count"),
        )
        .group_by(SiteUsageLog.log_type)
        .order_by(SiteUsageLog.log_type)
    )
    return [SiteUsageSummaryOut(**row) for row in result.mappings().all()]
