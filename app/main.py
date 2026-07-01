""" Main entry point for the portfolio tracker API """

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import (
    db_connection,
    login,
    users,
    financial_advisors,
    investors,
    performance,
    portfolios,
    reports,
    stocks,
    transactions,
    watch_lists,
    historical_stock_prices,
    site_usage_logs,
)

app = FastAPI(title="Financial Portfolio Tracker API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(db_connection.router)
app.include_router(login.router)
app.include_router(users.router)
app.include_router(financial_advisors.router)
app.include_router(investors.router)
app.include_router(performance.router)
app.include_router(portfolios.router)
app.include_router(reports.router)
app.include_router(stocks.router)
app.include_router(transactions.router)
app.include_router(watch_lists.router)
app.include_router(historical_stock_prices.router)
app.include_router(site_usage_logs.router)
