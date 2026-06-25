""" Pydantic schemas for request/response validation """

from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, EmailStr


# --- User ---

class UserBase(BaseModel):
    username: str
    email: EmailStr
    is_admin: bool = False

class UserCreate(UserBase):
    password_hash: str

class UserResponse(UserBase):
    user_id: int
    class Config:
        from_attributes = True


# --- Financial Advisor ---

class FinancialAdvisorBase(BaseModel):
    license_no: str

class FinancialAdvisorCreate(FinancialAdvisorBase):
    user_id: int

class FinancialAdvisorResponse(FinancialAdvisorBase):
    user_id: int
    class Config:
        from_attributes = True


# --- Investor ---

class InvestorBase(BaseModel):
    advisor_id: Optional[int] = None

class InvestorCreate(InvestorBase):
    user_id: int

class InvestorResponse(InvestorBase):
    user_id: int
    class Config:
        from_attributes = True


# --- Site Usage Log ---

class SiteUsageLogBase(BaseModel):
    date_time: datetime
    log_type: str
    user_id: int

class SiteUsageLogCreate(SiteUsageLogBase):
    pass

class SiteUsageLogResponse(SiteUsageLogBase):
    log_id: int
    class Config:
        from_attributes = True


# --- Portfolio ---

class PortfolioBase(BaseModel):
    name: str
    cash_balance: Decimal = Decimal("0.00")
    type: str
    owner_id: int

class PortfolioCreate(PortfolioBase):
    pass

class PortfolioUpdate(BaseModel):
    name: Optional[str] = None
    cash_balance: Optional[Decimal] = None
    type: Optional[str] = None

class PortfolioResponse(PortfolioBase):
    portfolio_id: int
    class Config:
        from_attributes = True


# --- Watch List ---

class WatchListBase(BaseModel):
    owner_id: int
    name: str
    date_added: datetime

class WatchListCreate(WatchListBase):
    pass

class WatchListUpdate(BaseModel):
    name: Optional[str] = None

class WatchListResponse(WatchListBase):
    list_id: int
    class Config:
        from_attributes = True


# --- Stock ---

class StockBase(BaseModel):
    ticker_symbol: str
    company_name: str
    exchange: str
    updated_by_id: Optional[int] = None

class StockCreate(StockBase):
    pass

class StockUpdate(BaseModel):
    company_name: Optional[str] = None
    exchange: Optional[str] = None
    updated_by_id: Optional[int] = None

class StockResponse(StockBase):
    class Config:
        from_attributes = True


# --- Watches ---

class WatchesBase(BaseModel):
    watch_list_id: int
    ticker_symbol: str

class WatchesCreate(WatchesBase):
    pass

class WatchesResponse(WatchesBase):
    class Config:
        from_attributes = True


# --- Transaction ---

class TransactionBase(BaseModel):
    cost: Decimal
    shares_qty: Decimal
    date_time: datetime
    type: str
    portfolio_id: int
    ticker_symbol: str

class TransactionCreate(TransactionBase):
    pass

class TransactionResponse(TransactionBase):
    transaction_id: int
    class Config:
        from_attributes = True


# --- Historical Stock Price ---

class HistoricalStockPriceBase(BaseModel):
    date_time: datetime
    price: Decimal
    ticker_symbol: str

class HistoricalStockPriceCreate(HistoricalStockPriceBase):
    pass

class HistoricalStockPriceResponse(HistoricalStockPriceBase):
    stock_price_id: int
    class Config:
        from_attributes = True
