""" SQLAlchemy ORM models """

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, MetaData, Numeric, String
from sqlalchemy.orm import DeclarativeBase, relationship


class Base(DeclarativeBase):
    metadata = MetaData(schema="portfolio_tracker_schema")


class User(Base):
    __tablename__ = "user"

    user_id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    is_admin = Column(Boolean, default=False, nullable=False)

    financial_advisor = relationship("FinancialAdvisor", back_populates="user", uselist=False)
    investor = relationship("Investor", back_populates="user", uselist=False)
    portfolios = relationship("Portfolio", back_populates="owner", foreign_keys="Portfolio.owner_id")
    watch_lists = relationship("WatchList", back_populates="owner")
    site_usage_logs = relationship("SiteUsageLog", back_populates="user")
    updated_stocks = relationship("Stock", back_populates="updated_by")


class FinancialAdvisor(Base):
    __tablename__ = "financial_advisor"

    user_id = Column(Integer, ForeignKey("user.user_id"), primary_key=True)
    license_no = Column(String, unique=True, nullable=False)

    user = relationship("User", back_populates="financial_advisor")
    advised_investors = relationship("Investor", back_populates="advisor")


class Investor(Base):
    __tablename__ = "investor"

    user_id = Column(Integer, ForeignKey("user.user_id"), primary_key=True)
    advisor_id = Column(Integer, ForeignKey("financial_advisor.user_id"), nullable=True)

    user = relationship("User", back_populates="investor")
    advisor = relationship("FinancialAdvisor", back_populates="advised_investors")


class SiteUsageLog(Base):
    __tablename__ = "site_usage_log"

    log_id = Column(Integer, primary_key=True, index=True)
    date_time = Column(DateTime, nullable=False)
    log_type = Column(String, nullable=False)
    user_id = Column(Integer, ForeignKey("user.user_id"), nullable=False)

    user = relationship("User", back_populates="site_usage_logs")


class Portfolio(Base):
    __tablename__ = "portfolio"

    portfolio_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    cash_balance = Column(Numeric(15, 2), nullable=False, default=0)
    type = Column(String, nullable=False)
    owner_id = Column(Integer, ForeignKey("user.user_id"), nullable=False)

    owner = relationship("User", back_populates="portfolios", foreign_keys=[owner_id])
    transactions = relationship("Transaction", back_populates="portfolio")


class WatchList(Base):
    __tablename__ = "watch_list"

    list_id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey("user.user_id"), nullable=False)
    name = Column(String, nullable=False)
    date_added = Column(DateTime, nullable=False)

    owner = relationship("User", back_populates="watch_lists")
    watches = relationship("Watches", back_populates="watch_list")


class Stock(Base):
    __tablename__ = "stock"

    ticker_symbol = Column(String, primary_key=True, index=True)
    company_name = Column(String, nullable=False)
    exchange = Column(String, nullable=False)
    updated_by_id = Column(Integer, ForeignKey("user.user_id"), nullable=True)

    updated_by = relationship("User", back_populates="updated_stocks")
    watches = relationship("Watches", back_populates="stock")
    transactions = relationship("Transaction", back_populates="stock")
    historical_prices = relationship("HistoricalStockPrice", back_populates="stock")


class Watches(Base):
    __tablename__ = "watches"

    watch_list_id = Column(Integer, ForeignKey("watch_list.list_id"), primary_key=True)
    ticker_symbol = Column(String, ForeignKey("stock.ticker_symbol"), primary_key=True)

    watch_list = relationship("WatchList", back_populates="watches")
    stock = relationship("Stock", back_populates="watches")


class Transaction(Base):
    __tablename__ = "transaction"

    transaction_id = Column(Integer, primary_key=True, index=True)
    cost = Column(Numeric(15, 2), nullable=False)
    shares_qty = Column(Numeric(15, 6), nullable=False)
    date_time = Column(DateTime, nullable=False)
    type = Column(String, nullable=False)
    portfolio_id = Column(Integer, ForeignKey("portfolio.portfolio_id"), nullable=False)
    ticker_symbol = Column(String, ForeignKey("stock.ticker_symbol"), nullable=False)

    portfolio = relationship("Portfolio", back_populates="transactions")
    stock = relationship("Stock", back_populates="transactions")


class HistoricalStockPrice(Base):
    __tablename__ = "historical_stock_price"

    stock_price_id = Column(Integer, primary_key=True, index=True)
    date_time = Column(DateTime, nullable=False)
    price = Column(Numeric(15, 2), nullable=False)
    ticker_symbol = Column(String, ForeignKey("stock.ticker_symbol"), nullable=False)

    stock = relationship("Stock", back_populates="historical_prices")
