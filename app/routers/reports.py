""" Statistical report endpoints using SQL aggregate functions """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import date

from app.database import get_db
from app.schemas import (
    PortfolioCashSummaryOut,
    WatchesStockSummaryOut,
    LatestHistoricalStockPriceOut,
    WatchListStockCountOut,
    SiteUsageSummaryOut,
    StockCountByExchangeOut,
    StockPriceSummaryOut,
    TransactionSummaryOut,
    AccountMetricsOut,
    TotalClientCashBalancesOut,
    TransactionStatsOut,
    TransactionCountOut,
    TransactionTotalsSummaryOut
)

router = APIRouter(prefix="/reports", tags=["Reports"])


@router.get("/portfolio-cash-summary", response_model=PortfolioCashSummaryOut)
async def portfolio_cash_summary(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(
        """
        SELECT COUNT(portfolio_id) AS portfolio_count,
               SUM(cash_balance)   AS total_cash_balance,
               AVG(cash_balance)   AS average_cash_balance,
               MIN(cash_balance)   AS minimum_cash_balance,
               MAX(cash_balance)   AS maximum_cash_balance
        FROM portfolio_tracker_schema.portfolio
        """
    ))
    row = result.mappings().one()
    return PortfolioCashSummaryOut(**row)


@router.get("/watches-stock-summary/{ticker_symbol}", response_model=WatchesStockSummaryOut)
async def watches_stock_summary(ticker_symbol: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(
        """
        SELECT AVG(price) AS average_price,
               MIN(price) AS minimum_price,
               MAX(price) AS maximum_price
        FROM portfolio_tracker_schema.historical_stock_price
        WHERE ticker_symbol = :ticker_symbol
        """
    ), {"ticker_symbol": ticker_symbol.upper()})
    row = result.mappings().one()
    return WatchesStockSummaryOut(**row)


@router.get("/historical-stock-price/{ticker_symbol}/latest", response_model=LatestHistoricalStockPriceOut)
async def latest_price(ticker_symbol: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(
        """
        SELECT price AS current_price, date_time, ticker_symbol
        FROM portfolio_tracker_schema.historical_stock_price
        WHERE ticker_symbol = :ticker_symbol
        ORDER BY date_time DESC
        LIMIT 1
        """
    ), {"ticker_symbol": ticker_symbol.upper()})
    row = result.mappings().one()
    return LatestHistoricalStockPriceOut(**row)


@router.get("/watchlists/{list_id}/stock-count", response_model=WatchListStockCountOut)
async def watchlist_stock_count(list_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(
        """
        SELECT COUNT(*) AS stock_count
        FROM portfolio_tracker_schema.watches
        WHERE watch_list_id = :list_id
        """
    ), {"list_id": list_id})
    row = result.mappings().one()
    return row


@router.get("/transaction-summary", response_model=list[TransactionSummaryOut])
async def transaction_summary(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(
        """
        SELECT type                    AS transaction_type,
               COUNT(transaction_id)   AS transaction_count,
               SUM(cost)               AS total_cost,
               AVG(cost)               AS average_cost,
               MIN(cost)               AS minimum_cost,
               MAX(cost)               AS maximum_cost,
               SUM(shares_qty)::BIGINT AS total_shares
        FROM portfolio_tracker_schema.transaction
        GROUP BY type
        ORDER BY type
        """
    ))
    return [TransactionSummaryOut(**row) for row in result.mappings().all()]


@router.get("/stock-price-summary/{ticker_symbol}", response_model=StockPriceSummaryOut)
async def stock_price_summary(ticker_symbol: str, db: AsyncSession = Depends(get_db)):
    normalized_ticker = ticker_symbol.upper()
    result = await db.execute(text(
        """
        SELECT ticker_symbol,
               COUNT(stock_price_id) AS price_count,
               AVG(price)            AS average_price,
               MIN(price)            AS minimum_price,
               MAX(price)            AS maximum_price
        FROM portfolio_tracker_schema.historical_stock_price
        WHERE ticker_symbol = :ticker_symbol
        GROUP BY ticker_symbol
        """
    ), {"ticker_symbol": normalized_ticker})
    row = result.mappings().one_or_none()
    if row is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No historical prices found for stock",
        )
    return StockPriceSummaryOut(**row)


@router.get("/stock-count-by-exchange", response_model=list[StockCountByExchangeOut])
async def stock_count_by_exchange(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(
        """
        SELECT exchange,
               COUNT(ticker_symbol) AS stock_count
        FROM portfolio_tracker_schema.stock
        GROUP BY exchange
        ORDER BY exchange
        """
    ))
    return [StockCountByExchangeOut(**row) for row in result.mappings().all()]


@router.get("/site-usage-summary", response_model=SiteUsageSummaryOut)
async def site_usage_summary(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(
        """
        SELECT MIN(date)                                                  AS start_date,
               MAX(date)                                                  AS end_date,
               AVG(daily_count) FILTER (WHERE log_type = 'LOGIN')         AS login_daily_avg,
               AVG(daily_count) FILTER (WHERE log_type = 'PAGE_VISIT')    AS page_visit_daily_avg,
               AVG(daily_count) FILTER (WHERE log_type = 'SESSION_START') AS session_start_daily_avg
        FROM (SELECT DATE(date_time) AS date,
                     log_type,
                     COUNT(*)        AS daily_count
              FROM portfolio_tracker_schema.site_usage_log
              GROUP BY date, log_type) log_daily_counts
        """
    ))
    summary = result.mappings().one_or_none()
    if summary is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No site usage logs found"
        )

    return SiteUsageSummaryOut(
        start_date=summary.get('start_date') or date.today(),
        end_date=summary.get('end_date') or date.today(),
        login_daily_avg=summary.get('login_daily_avg') or 0,
        page_visit_daily_avg=summary.get('page_visit_daily_avg') or 0,
        session_start_daily_avg=summary.get('session_start_daily_avg') or 0
    )


@router.get("/account-metrics", response_model=AccountMetricsOut)
async def account_metrics(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(
        """
        SELECT COUNT(u.*) FILTER (WHERE u.is_admin = TRUE) AS admin_count,
               COUNT(i.*)                                  AS investor_count,
               COUNT(fa.*)                                 AS advisor_count
        FROM portfolio_tracker_schema."user" u
                 LEFT JOIN portfolio_tracker_schema.investor i
                           ON u.user_id = i.user_id
                 LEFT JOIN portfolio_tracker_schema.financial_advisor fa
                           ON u.user_id = fa.user_id;
        """
    ))

    metrics = result.mappings().one_or_none()
    if metrics is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No account metrics found"
        )

    return AccountMetricsOut(
        admin_count=metrics.get('admin_count') or 0,
        investor_count=metrics.get('investor_count') or 0,
        advisor_count=metrics.get('advisor_count') or 0
    )


@router.get("/{advisor_id}/total_client_cash_balances", response_model=TotalClientCashBalancesOut)
async def total_client_cash_balances(
        advisor_id: int,
        db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        text(
            """
            SELECT SUM(p.cash_balance) AS total_client_cash_balances
            FROM portfolio_tracker_schema.portfolio p
                     JOIN portfolio_tracker_schema.investor i ON p.owner_id = i.user_id
            WHERE i.advisor_id = :advisor_id
            """
        ),
        {"advisor_id": advisor_id},
    )

    metrics = result.mappings().one_or_none()
    if metrics is None or metrics["total_client_cash_balances"] is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No clients found"
        )

    return TotalClientCashBalancesOut(**metrics)


@router.get("/portfolio/{portfolio_id}/buy-stats", response_model=TransactionStatsOut)
async def portfolio_buy_stats(
        portfolio_id: int,
        db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        text(
            """
            SELECT MIN(t.cost) AS min_cost,
                   MAX(t.cost) AS max_cost,
                   AVG(t.cost) AS avg_cost,
                   SUM(t.cost) AS sum_cost
            FROM portfolio_tracker_schema.transaction t
            WHERE t.portfolio_id = :portfolio_id
              AND t.type = 'BUY'
            """
        ),
        {"portfolio_id": portfolio_id},
    )

    metrics = result.mappings().one_or_none()
    if metrics is None or metrics["sum_cost"] is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No buy transactions found"
        )

    return TransactionStatsOut(**metrics)


@router.get("/portfolio/{portfolio_id}/sell-stats", response_model=TransactionStatsOut)
async def portfolio_sell_stats(
        portfolio_id: int,
        db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        text(
            """
            SELECT MIN(t.cost) AS min_cost,
                   MAX(t.cost) AS max_cost,
                   AVG(t.cost) AS avg_cost,
                   SUM(t.cost) AS sum_cost
            FROM portfolio_tracker_schema.transaction t
            WHERE t.portfolio_id = :portfolio_id
              AND t.type = 'SELL'
            """
        ),
        {"portfolio_id": portfolio_id},
    )

    metrics = result.mappings().one_or_none()
    if metrics is None or metrics["sum_cost"] is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No sell transactions found"
        )

    return TransactionStatsOut(**metrics)


@router.get("/portfolio/{portfolio_id}/transaction-count", response_model=TransactionCountOut)
async def portfolio_transaction_count(
    portfolio_id: int,
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        text(
            """
            SELECT COUNT(*) AS transaction_count
            FROM portfolio_tracker_schema.transaction t
            WHERE t.portfolio_id = :portfolio_id
            """
        ),
        {"portfolio_id": portfolio_id},
    )

    metrics = result.mappings().one()
    return TransactionCountOut(**metrics)


@router.get("/transaction-totals-summary", response_model=TransactionTotalsSummaryOut)
async def account_metrics(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(
        """
        SELECT DATE(MIN(date_time))                   AS start_date,
               DATE(MAX(date_time))                   AS end_date,
               SUM(cost) FILTER (WHERE type = 'BUY')  AS buy_total,
               SUM(cost) FILTER (WHERE type = 'SELL') AS sell_total
        FROM portfolio_tracker_schema.transaction
        """
    ))

    metrics = result.mappings().one_or_none()
    if metrics is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No transaction metrics found"
        )

    return TransactionTotalsSummaryOut(
        start_date=metrics.get('start_date') or date.today(),
        end_date=metrics.get('end_date') or date.today(),
        buy_total=metrics.get('buy_total') or 0,
        sell_total=metrics.get('sell_total') or 0
    )
