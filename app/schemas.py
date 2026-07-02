""" Pydantic schemas for request/response validation """

import re
from datetime import date, datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, EmailStr, field_validator

from app.models import LogType, PortfolioType, TransactionType, UserType


# ── Authentication ─────────────────────────────────────────────────────────────

class LoginIn(BaseModel):
    username: str
    password: str


class LoginOut(BaseModel):
    user_id: int
    username: str
    role: str
    token: str


# ── User ───────────────────────────────────────────────────────────────────────

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

    @field_validator("username")
    @classmethod
    def validate_username(cls, v: str) -> str:
        if not re.match(r'^[A-Za-z0-9_-]+$', v) or not re.search(r'[A-Za-z0-9]', v):
            raise ValueError("Username must contain only alphanumeric characters, underscores, or hyphens")
        return v


class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password_hash: Optional[str] = None


class UserOut(BaseModel):
    user_id: int
    username: str
    email: str
    is_admin: bool
    user_type: str

    model_config = {"from_attributes": True}


class UserPasswordResetIn(BaseModel):
    new_password: str


# ── Financial Advisor ──────────────────────────────────────────────────────────

class FinancialAdvisorCreate(UserCreate):
    license_no: int


class FinancialAdvisorOut(BaseModel):
    user_id: int
    license_no: int
    username: str
    email: str

    model_config = {"from_attributes": True}


# ── Investor ───────────────────────────────────────────────────────────────────


class InvestorUpdate(BaseModel):
    advisor_id: Optional[int] = None


class InvestorOut(BaseModel):
    user_id: int
    advisor_id: Optional[int] = None
    username: str
    email: str

    model_config = {"from_attributes": True}


class InvestorAssign(BaseModel):
    advisor_id: int


# ── Portfolio ──────────────────────────────────────────────────────────────────

class PortfolioCreate(BaseModel):
    name: str
    cash_balance: Decimal = Decimal("0.00")
    type: PortfolioType = PortfolioType.TAXABLE
    owner_id: int


class PortfolioUpdate(BaseModel):
    name: Optional[str] = None
    cash_balance: Optional[Decimal] = None
    type: Optional[PortfolioType] = None


class PortfolioOut(BaseModel):
    portfolio_id: int
    name: str
    cash_balance: Decimal
    type: PortfolioType
    owner_id: int
    owner_username: str

    model_config = {"from_attributes": True}


# ── Stock ──────────────────────────────────────────────────────────────────────

class StockCreate(BaseModel):
    ticker_symbol: str
    company_name: str
    exchange: str
    updated_by_id: int

    @field_validator("ticker_symbol")
    @classmethod
    def validate_ticker(cls, v: str) -> str:
        if not re.match(r'^[A-Z]{1,5}$', v):
            raise ValueError("Ticker symbol must be 1-5 uppercase letters")
        return v


class StockUpdate(BaseModel):
    company_name: Optional[str] = None
    exchange: Optional[str] = None
    updated_by_id: Optional[int] = None


class StockOut(BaseModel):
    ticker_symbol: str
    company_name: str
    exchange: str
    updated_by: str

    model_config = {"from_attributes": True}


# ── Transaction ────────────────────────────────────────────────────────────────

class TransactionCreate(BaseModel):
    cost: Decimal
    shares_qty: int
    type: TransactionType
    portfolio_id: int
    ticker_symbol: str

    @field_validator("cost")
    @classmethod
    def cost_positive(cls, v: Decimal) -> Decimal:
        if v <= 0:
            raise ValueError("Cost must be greater than 0")
        return v

    @field_validator("shares_qty")
    @classmethod
    def shares_positive(cls, v: int) -> int:
        if v <= 0:
            raise ValueError("Shares quantity must be greater than 0")
        return v


class TransactionOut(BaseModel):
    transaction_id: int
    cost: Decimal
    shares_qty: int
    date_time: datetime
    type: TransactionType
    portfolio_id: int
    ticker_symbol: str
    company_name: str

    model_config = {"from_attributes": True}


# ── Historical Stock Price ─────────────────────────────────────────────────────

class HistoricalStockPriceCreate(BaseModel):
    price: Decimal
    ticker_symbol: str

    @field_validator("price")
    @classmethod
    def price_positive(cls, v: Decimal) -> Decimal:
        if v <= 0:
            raise ValueError("Price must be greater than 0")
        return v


class HistoricalStockPriceOut(BaseModel):
    stock_price_id: int
    date_time: datetime
    price: Decimal
    ticker_symbol: str

    model_config = {"from_attributes": True}


# ── Watch List ─────────────────────────────────────────────────────────────────

class WatchListCreate(BaseModel):
    owner_id: int
    name: str


class WatchListUpdate(BaseModel):
    owner_id: Optional[int] = None
    name: Optional[str] = None


class WatchListOut(BaseModel):
    list_id: int
    owner_id: int
    name: str
    date_added: date

    model_config = {"from_attributes": True}


# ── Watches ────────────────────────────────────────────────────────────────────

class WatchesAdd(BaseModel):
    ticker_symbol: str


class WatchesOut(BaseModel):
    watch_list_id: int
    ticker_symbol: str
    company_name: str
    exchange: str

    model_config = {"from_attributes": True}


# ── Site Usage Log ─────────────────────────────────────────────────────────────

class SiteUsageLogCreate(BaseModel):
    log_type: LogType
    user_id: int


class SiteUsageLogOut(BaseModel):
    log_id: int
    date_time: datetime
    log_type: LogType
    user_id: int

    model_config = {"from_attributes": True}


# -- Reports ---------------------------------------------------------------

class PortfolioCashSummaryOut(BaseModel):
    portfolio_count: int
    total_cash_balance: Decimal
    average_cash_balance: Decimal
    minimum_cash_balance: Decimal
    maximum_cash_balance: Decimal


class WatchesStockSummaryOut(BaseModel):
    average_price: Decimal
    minimum_price: Decimal
    maximum_price: Decimal


class LatestHistoricalStockPriceOut(BaseModel):
    current_price: Decimal
    date_time: datetime
    ticker_symbol: str


class WatchListStockCountOut(BaseModel):
    stock_count: Decimal


class TransactionSummaryOut(BaseModel):
    transaction_type: TransactionType
    transaction_count: int
    total_cost: Decimal
    average_cost: Decimal
    minimum_cost: Decimal
    maximum_cost: Decimal
    total_shares: int


class StockPriceSummaryOut(BaseModel):
    ticker_symbol: str
    price_count: int
    average_price: Decimal
    minimum_price: Decimal
    maximum_price: Decimal


class StockCountByExchangeOut(BaseModel):
    exchange: str
    stock_count: int


class SiteUsageSummaryOut(BaseModel):
    start_date: date
    end_date: date
    login_daily_avg: float
    page_visit_daily_avg: float
    session_start_daily_avg: float


class AccountMetricsOut(BaseModel):
    admin_count: int
    investor_count: int
    advisor_count: int


class TotalClientCashBalancesOut(BaseModel):
    total_client_cash_balances: Decimal


class TransactionStatsOut(BaseModel):
    min_cost: Decimal
    max_cost: Decimal
    avg_cost: Decimal
    sum_cost: Decimal

    
class TransactionCountOut(BaseModel):
    transaction_count: int


class TransactionTotalsSummaryOut(BaseModel):
    start_date: date
    end_date: date
    buy_total: float
    sell_total: float


# -- Performance -----------------------------------------------------------

class StockPerformanceOut(BaseModel):
    ticker_symbol: str
    company_name: str
    first_price: Decimal
    first_price_date: datetime
    latest_price: Decimal
    latest_price_date: datetime
    price_change: Decimal
    percent_change: Decimal


class HoldingPerformanceOut(BaseModel):
    ticker_symbol: str
    company_name: str
    shares_owned: int
    cost_basis: Decimal
    latest_price: Decimal
    current_value: Decimal
    gain_loss: Decimal
    percent_return: Decimal


class PortfolioPerformanceOut(BaseModel):
    portfolio_id: int
    portfolio_name: str
    cash_balance: Decimal
    holdings_value: Decimal
    total_value: Decimal
    cost_basis: Decimal
    gain_loss: Decimal
    percent_return: Decimal
    holdings: list[HoldingPerformanceOut]


class CurrentStockPriceOut(BaseModel):
    ticker_symbol: str
    price: Decimal
    source: str
    fetched_at: datetime
