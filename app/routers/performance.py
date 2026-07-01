"""Endpoints for stock and portfolio performance calculations."""

from datetime import UTC, datetime
from decimal import Decimal
import json
import os
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import urlopen

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas import (
    CurrentStockPriceOut,
    HoldingPerformanceOut,
    PortfolioPerformanceOut,
    StockPerformanceOut,
)

router = APIRouter(prefix="/performance", tags=["Performance"])


def _get_alpha_vantage_api_key():
    api_key = os.getenv("ALPHA_VANTAGE_API_KEY")
    if api_key:
        return api_key

    env_path = os.path.join(os.getcwd(), ".env")
    if not os.path.exists(env_path):
        return None

    with open(env_path, encoding="utf-8") as env_file:
        for line in env_file:
            key, separator, value = line.strip().partition("=")
            if separator and key == "ALPHA_VANTAGE_API_KEY":
                return value.strip().strip('"').strip("'")
    return None


@router.get("/stocks/{ticker_symbol}", response_model=StockPerformanceOut)
async def stock_performance(ticker_symbol: str, db: AsyncSession = Depends(get_db)):
    normalized_ticker = ticker_symbol.upper()
    result = await db.execute(
        text("""
            WITH first_price AS (
                SELECT price, date_time
                FROM portfolio_tracker_schema.historical_stock_price
                WHERE ticker_symbol = :ticker_symbol
                ORDER BY date_time ASC
                LIMIT 1
            ),
            latest_price AS (
                SELECT price, date_time
                FROM portfolio_tracker_schema.historical_stock_price
                WHERE ticker_symbol = :ticker_symbol
                ORDER BY date_time DESC
                LIMIT 1
            )
            SELECT s.ticker_symbol,
                   s.company_name,
                   fp.price AS first_price,
                   fp.date_time AS first_price_date,
                   lp.price AS latest_price,
                   lp.date_time AS latest_price_date,
                   lp.price - fp.price AS price_change,
                   CASE
                       WHEN fp.price = 0 THEN 0
                       ELSE ROUND(((lp.price - fp.price) / fp.price) * 100, 2)
                   END AS percent_change
            FROM portfolio_tracker_schema.stock s
            CROSS JOIN first_price fp
            CROSS JOIN latest_price lp
            WHERE s.ticker_symbol = :ticker_symbol
        """),
        {"ticker_symbol": normalized_ticker},
    )
    row = result.mappings().one_or_none()
    if row is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Stock not found or no historical prices available",
        )
    return StockPerformanceOut(**row)


@router.get("/portfolios/{portfolio_id}", response_model=PortfolioPerformanceOut)
async def portfolio_performance(portfolio_id: int, db: AsyncSession = Depends(get_db)):
    portfolio_result = await db.execute(
        text("""
            SELECT portfolio_id,
                   name AS portfolio_name,
                   cash_balance
            FROM portfolio_tracker_schema.portfolio
            WHERE portfolio_id = :portfolio_id
        """),
        {"portfolio_id": portfolio_id},
    )
    portfolio = portfolio_result.mappings().one_or_none()
    if portfolio is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Portfolio not found")

    holdings_result = await db.execute(
        text("""
            WITH latest_prices AS (
                SELECT DISTINCT ON (ticker_symbol)
                       ticker_symbol,
                       price
                FROM portfolio_tracker_schema.historical_stock_price
                ORDER BY ticker_symbol, date_time DESC
            ),
            holdings AS (
                SELECT t.ticker_symbol,
                       s.company_name,
                       SUM(
                           CASE
                               WHEN t.type = 'BUY' THEN t.shares_qty
                               ELSE -t.shares_qty
                           END
                       )::BIGINT AS shares_owned,
                       SUM(
                           CASE
                               WHEN t.type = 'BUY' THEN t.cost
                               ELSE -t.cost
                           END
                       ) AS cost_basis
                FROM portfolio_tracker_schema.transaction t
                JOIN portfolio_tracker_schema.stock s
                     ON s.ticker_symbol = t.ticker_symbol
                WHERE t.portfolio_id = :portfolio_id
                GROUP BY t.ticker_symbol, s.company_name
            )
            SELECT h.ticker_symbol,
                   h.company_name,
                   h.shares_owned,
                   h.cost_basis,
                   lp.price AS latest_price,
                   h.shares_owned * lp.price AS current_value,
                   (h.shares_owned * lp.price) - h.cost_basis AS gain_loss,
                   CASE
                       WHEN h.cost_basis = 0 THEN 0
                       ELSE ROUND((((h.shares_owned * lp.price) - h.cost_basis) / h.cost_basis) * 100, 2)
                   END AS percent_return
            FROM holdings h
            JOIN latest_prices lp
                 ON lp.ticker_symbol = h.ticker_symbol
            WHERE h.shares_owned <> 0
            ORDER BY h.ticker_symbol
        """),
        {"portfolio_id": portfolio_id},
    )
    holdings = [HoldingPerformanceOut(**row) for row in holdings_result.mappings().all()]

    cash_balance = portfolio["cash_balance"]
    holdings_value = sum((holding.current_value for holding in holdings), Decimal("0"))
    cost_basis = sum((holding.cost_basis for holding in holdings), Decimal("0"))
    gain_loss = holdings_value - cost_basis
    percent_return = Decimal("0") if cost_basis == 0 else (gain_loss / cost_basis * Decimal("100")).quantize(Decimal("0.01"))

    return PortfolioPerformanceOut(
        portfolio_id=portfolio["portfolio_id"],
        portfolio_name=portfolio["portfolio_name"],
        cash_balance=cash_balance,
        holdings_value=holdings_value,
        total_value=cash_balance + holdings_value,
        cost_basis=cost_basis,
        gain_loss=gain_loss,
        percent_return=percent_return,
        holdings=holdings,
    )


@router.get("/stocks/{ticker_symbol}/current-price", response_model=CurrentStockPriceOut)
async def current_stock_price(ticker_symbol: str):
    api_key = _get_alpha_vantage_api_key()
    if not api_key:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="ALPHA_VANTAGE_API_KEY is not configured",
        )

    normalized_ticker = ticker_symbol.upper()
    query = urlencode({
        "function": "GLOBAL_QUOTE",
        "symbol": normalized_ticker,
        "apikey": api_key,
    })
    url = f"https://www.alphavantage.co/query?{query}"

    try:
        with urlopen(url, timeout=10) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except (HTTPError, URLError, TimeoutError) as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Could not fetch stock price from Alpha Vantage",
        ) from exc

    quote = payload.get("Global Quote", {})
    price = quote.get("05. price")
    if not price:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Alpha Vantage did not return a current price for that ticker",
        )

    return CurrentStockPriceOut(
        ticker_symbol=normalized_ticker,
        price=Decimal(price),
        source="Alpha Vantage",
        fetched_at=datetime.now(UTC),
    )
