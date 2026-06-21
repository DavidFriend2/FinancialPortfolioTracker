""" Pydantic schemas for request/response validation """

from datetime import date, datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, EmailStr, field_validator
import re

from app.models.models import LogType, UserType, PortfolioType, TransactionType


# ── User ───────────────────────────────────────────────────────────────────────

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password_hash: str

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

    model_config = {"from_attributes": True}


# ── Financial Advisor ──────────────────────────────────────────────────────────

class FinancialAdvisorCreate(BaseModel):
    license_no: int
    user_id: int


class FinancialAdvisorOut(BaseModel):
    license_no: int
    user_id: int

    model_config = {"from_attributes": True}


# ── Investor ───────────────────────────────────────────────────────────────────

class InvestorCreate(BaseModel):
    user_id: int
    advised_by: Optional[int] = None


class InvestorUpdate(BaseModel):
    advised_by: Optional[int] = None


class InvestorOut(BaseModel):
    user_id: int
    advised_by: Optional[int]

    model_config = {"from_attributes": True}


# ── Administrator ──────────────────────────────────────────────────────────────

class AdminCreate(BaseModel):
    username: str
    email: EmailStr
    password_hash: str

    @field_validator("username")
    @classmethod
    def validate_username(cls, v: str) -> str:
        if not re.match(r'^[A-Za-z0-9_-]+$', v) or not re.search(r'[A-Za-z0-9]', v):
            raise ValueError("Username must contain only alphanumeric characters, underscores, or hyphens")
        return v


class AdminUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password_hash: Optional[str] = None


class AdminOut(BaseModel):
    admin_id: int
    username: str
    email: str

    model_config = {"from_attributes": True}


# ── Portfolio ──────────────────────────────────────────────────────────────────

class PortfolioCreate(BaseModel):
    name: str
    cash_balance: Decimal = Decimal("0.00")
    type: PortfolioType = PortfolioType.TAXABLE
    owner: int


class PortfolioUpdate(BaseModel):
    name: Optional[str] = None
    cash_balance: Optional[Decimal] = None
    type: Optional[PortfolioType] = None


class PortfolioOut(BaseModel):
    portfolio_id: int
    name: str
    cash_balance: Decimal
    type: PortfolioType
    owner: int

    model_config = {"from_attributes": True}


# ── Stock ──────────────────────────────────────────────────────────────────────

class StockCreate(BaseModel):
    ticker_symbol: str
    company_name: str
    exchange: str
    updated_by: int

    @field_validator("ticker_symbol")
    @classmethod
    def validate_ticker(cls, v: str) -> str:
        if not re.match(r'^[A-Z]{1,5}$', v):
            raise ValueError("Ticker symbol must be 1-5 uppercase letters")
        return v


class StockUpdate(BaseModel):
    company_name: Optional[str] = None
    exchange: Optional[str] = None
    updated_by: Optional[int] = None


class StockOut(BaseModel):
    ticker_symbol: str
    company_name: str
    exchange: str
    updated_by: int

    model_config = {"from_attributes": True}


# ── Transaction ────────────────────────────────────────────────────────────────

class TransactionCreate(BaseModel):
    cost: Decimal
    shares_qty: int
    type: TransactionType
    portfolio_id: int
    stock: str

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
    stock: str

    model_config = {"from_attributes": True}


# ── Historical Stock Price ─────────────────────────────────────────────────────

class HistoricalStockPriceCreate(BaseModel):
    price: Decimal
    stock: str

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
    stock: str

    model_config = {"from_attributes": True}


# ── Watch List ─────────────────────────────────────────────────────────────────

class WatchListCreate(BaseModel):
    owner_id: int


class WatchListOut(BaseModel):
    list_id: int
    owner_id: int
    date_added: date

    model_config = {"from_attributes": True}


# ── Watches ────────────────────────────────────────────────────────────────────

class WatchesCreate(BaseModel):
    wlist_id: int
    stock: str


class WatchesOut(BaseModel):
    wlist_id: int
    stock: str

    model_config = {"from_attributes": True}


# ── Site Usage Log ─────────────────────────────────────────────────────────────

class SiteUsageLogCreate(BaseModel):
    log_type: LogType
    user_id: int
    user_type: UserType


class SiteUsageLogOut(BaseModel):
    log_id: int
    date_time: datetime
    log_type: LogType
    user_id: int
    user_type: UserType

    model_config = {"from_attributes": True}
