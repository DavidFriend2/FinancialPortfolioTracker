""" SQLAlchemy ORM models matching portfolio_tracker_schema """

import enum
from sqlalchemy import (
    BigInteger, CheckConstraint, Column, Date, DateTime, Enum,
    ForeignKey, Numeric, String, Text, Boolean
)
from sqlalchemy.orm import DeclarativeBase, relationship
from sqlalchemy.sql import func

SCHEMA = "portfolio_tracker_schema"


class Base(DeclarativeBase):
    pass


# ── Enums ──────────────────────────────────────────────────────────────────────

class LogType(str, enum.Enum):
    LOGIN = "LOGIN"
    PAGE_VISIT = "PAGE_VISIT"
    SESSION_START = "SESSION_START"


class UserType(str, enum.Enum):
    INVESTOR = "INVESTOR"
    ADVISOR = "ADVISOR"
    ADMIN = "ADMIN"


class PortfolioType(str, enum.Enum):
    TAXABLE = "TAXABLE"
    RETIREMENT = "RETIREMENT"
    EDUCATION = "EDUCATION"
    OTHER = "OTHER"


class TransactionType(str, enum.Enum):
    BUY = "BUY"
    SELL = "SELL"


# ── Models ─────────────────────────────────────────────────────────────────────

class User(Base):
    __tablename__ = "user"
    __table_args__ = (
        CheckConstraint(r"username ~ '^[A-Za-z0-9_-]+$' AND username ~ '[A-Za-z0-9]'", name="ck_user_username"),
        CheckConstraint(r"email ~ '^[^@]+@[^@]+\.[^@]+$'", name="ck_user_email"),
        {"schema": SCHEMA},
    )

    user_id = Column("user_id", BigInteger, primary_key=True, autoincrement=True)
    username = Column("username", String(50), nullable=False, unique=True)
    email = Column("email", String(255), nullable=False, unique=True)
    password_hash = Column("password_hash", Text, nullable=False)
    is_admin = Column("is_admin", Boolean)

    investor = relationship("Investor", back_populates="user", uselist=False)
    advisor = relationship("FinancialAdvisor", back_populates="user", uselist=False)
    watch_lists = relationship("WatchList", back_populates="owner")
    site_logs = relationship("SiteUsageLog", back_populates="user")


class FinancialAdvisor(Base):
    __tablename__ = "financial_advisor"
    __table_args__ = {"schema": SCHEMA}

    license_no = Column("license_no", BigInteger, primary_key=True)
    user_id = Column("user_id", BigInteger, ForeignKey(f"{SCHEMA}.user.user_id"), nullable=False, unique=True)

    user = relationship("User", back_populates="advisor")
    investors = relationship("Investor", back_populates="advisor")


class Investor(Base):
    __tablename__ = "investor"
    __table_args__ = {"schema": SCHEMA}

    user_id = Column("user_id", BigInteger, ForeignKey(f"{SCHEMA}.user.user_id"), primary_key=True)
    advised_by = Column("advised_by", BigInteger, ForeignKey(f"{SCHEMA}.financial_advisor.license_no"), nullable=True)

    user = relationship("User", back_populates="investor")
    advisor = relationship("FinancialAdvisor", back_populates="investors")
    portfolios = relationship("Portfolio", back_populates="owner_investor")


class Administrator(Base):
    __tablename__ = "administrator"
    __table_args__ = (
        CheckConstraint(r"username ~ '^[A-Za-z0-9_-]+$' AND username ~ '[A-Za-z0-9]'", name="ck_admin_username"),
        CheckConstraint(r"email ~ '^[^@]+@[^@]+\.[^@]+$'", name="ck_admin_email"),
        {"schema": SCHEMA},
    )

    admin_id = Column("admin_id", BigInteger, primary_key=True, autoincrement=True)
    username = Column("username", String(50), nullable=False, unique=True)
    email = Column("email", String(255), nullable=False, unique=True)
    password_hash = Column("password_hash", Text, nullable=False)

    stocks = relationship("Stock", back_populates="updated_by_admin")


class Portfolio(Base):
    __tablename__ = "portfolio"
    __table_args__ = (
        CheckConstraint("cash_balance >= 0", name="ck_portfolio_cash_balance"),
        {"schema": SCHEMA},
    )

    portfolio_id = Column("portfolio_id", BigInteger, primary_key=True, autoincrement=True)
    name = Column("name", String(250), nullable=False)
    cash_balance = Column("cash_balance", Numeric(12, 2), nullable=False, default=0)
    type = Column("type", Enum(PortfolioType, schema=SCHEMA, name="portfolio_type"), nullable=False,
                  default=PortfolioType.TAXABLE)
    owner = Column("owner", BigInteger, ForeignKey(f"{SCHEMA}.investor.user_id"), nullable=False)

    owner_investor = relationship("Investor", back_populates="portfolios")
    transactions = relationship("Transaction", back_populates="portfolio")


class Stock(Base):
    __tablename__ = "stock"
    __table_args__ = (
        CheckConstraint(r"ticker_symbol ~ '^[A-Z]{1,5}$'", name="ck_stock_ticker"),
        {"schema": SCHEMA},
    )

    ticker_symbol = Column("ticker_symbol", String(5), primary_key=True)
    company_name = Column("company_name", String(250), nullable=False)
    exchange = Column("exchange", String(250), nullable=False)
    updated_by = Column("updated_by", BigInteger, ForeignKey(f"{SCHEMA}.administrator.admin_id"), nullable=False)

    updated_by_admin = relationship("Administrator", back_populates="stocks")
    transactions = relationship("Transaction", back_populates="stock_ref")
    price_history = relationship("HistoricalStockPrice", back_populates="stock_ref")
    watches = relationship("Watches", back_populates="stock_ref")


class Transaction(Base):
    __tablename__ = "transaction"
    __table_args__ = (
        CheckConstraint("cost > 0", name="ck_transaction_cost"),
        CheckConstraint("shares_qty > 0", name="ck_transaction_shares"),
        {"schema": SCHEMA},
    )

    transaction_id = Column("transaction_id", BigInteger, primary_key=True, autoincrement=True)
    cost = Column("cost", Numeric(12, 2), nullable=False)
    shares_qty = Column("shares_qty", BigInteger, nullable=False)
    date_time = Column("date_time", DateTime, nullable=False, server_default=func.now())
    type = Column("type", Enum(TransactionType, schema=SCHEMA, name="transaction_type"))
    portfolio_id = Column("portfolio_id", BigInteger, ForeignKey(f"{SCHEMA}.portfolio.portfolio_id"), nullable=False)
    stock = Column("stock", String(5), ForeignKey(f"{SCHEMA}.stock.ticker_symbol"), nullable=False)

    portfolio = relationship("Portfolio", back_populates="transactions")
    stock_ref = relationship("Stock", back_populates="transactions")


class HistoricalStockPrice(Base):
    __tablename__ = "historical_stock_price"
    __table_args__ = (
        CheckConstraint("price > 0", name="ck_hsp_price"),
        {"schema": SCHEMA},
    )

    stock_price_id = Column("stock_price_id", BigInteger, primary_key=True, autoincrement=True)
    date_time = Column("date_time", DateTime, nullable=False, server_default=func.now())
    price = Column("price", Numeric(12, 2), nullable=False)
    stock = Column("stock", String(5), ForeignKey(f"{SCHEMA}.stock.ticker_symbol"), nullable=False)

    stock_ref = relationship("Stock", back_populates="price_history")


class WatchList(Base):
    __tablename__ = "watch_list"
    __table_args__ = {"schema": SCHEMA}

    list_id = Column("list_id", BigInteger, primary_key=True, autoincrement=True)
    owner_id = Column("owner_id", BigInteger, ForeignKey(f"{SCHEMA}.user.user_id"), nullable=False)
    date_added = Column("date_added", Date, nullable=False, server_default=func.current_date())

    owner = relationship("User", back_populates="watch_lists")
    watches = relationship("Watches", back_populates="watch_list")


class Watches(Base):
    __tablename__ = "watches"
    __table_args__ = {"schema": SCHEMA}

    wlist_id = Column("wlist_id", BigInteger, ForeignKey(f"{SCHEMA}.watch_list.list_id"), primary_key=True)
    stock = Column("stock", String(5), ForeignKey(f"{SCHEMA}.stock.ticker_symbol"), primary_key=True)

    watch_list = relationship("WatchList", back_populates="watches")
    stock_ref = relationship("Stock", back_populates="watches")


class SiteUsageLog(Base):
    __tablename__ = "site_usage_log"
    __table_args__ = {"schema": SCHEMA}

    log_id = Column("log_id", BigInteger, primary_key=True, autoincrement=True)
    date_time = Column("date_time", DateTime, nullable=False, server_default=func.now())
    log_type = Column("log_type", Enum(LogType, schema=SCHEMA, name="log_type"), nullable=False)
    user_id = Column("user_id", BigInteger, ForeignKey(f"{SCHEMA}.user.user_id"), nullable=False)
    user_type = Column("user_type", Enum(UserType, schema=SCHEMA, name="user_type"), nullable=False)

    user = relationship("User", back_populates="site_logs")
