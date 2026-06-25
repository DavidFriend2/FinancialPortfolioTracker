""" Main entry point for the portfolio tracker API """

from fastapi import FastAPI
from app.routers import (
    db_connection,
    users,
    financial_advisors,
    investors,
    site_usage_logs,
    portfolios,
    watch_lists,
    watches,
    stocks,
    transactions,
    historical_stock_prices,
)

app = FastAPI()

app.include_router(db_connection.router)
app.include_router(users.router)
app.include_router(financial_advisors.router)
app.include_router(investors.router)
app.include_router(site_usage_logs.router)
app.include_router(portfolios.router)
app.include_router(watch_lists.router)
app.include_router(watches.router)
app.include_router(stocks.router)
app.include_router(transactions.router)
app.include_router(historical_stock_prices.router)
