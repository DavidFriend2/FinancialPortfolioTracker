""" Main entry point for the portfolio tracker API """

from fastapi import FastAPI
from app.routers import (
    db_connection,
    users,
    investors,
    advisors,
    admins,
    portfolios,
    stocks,
    transactions,
    watch_lists,
    historical_prices,
    site_logs,
)

app = FastAPI(title="Financial Portfolio Tracker API")

app.include_router(db_connection.router)
app.include_router(users.router)
app.include_router(investors.router)
app.include_router(advisors.router)
app.include_router(admins.router)
app.include_router(portfolios.router)
app.include_router(stocks.router)
app.include_router(transactions.router)
app.include_router(watch_lists.router)
app.include_router(historical_prices.router)
app.include_router(site_logs.router)
