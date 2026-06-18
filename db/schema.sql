-- Creates the portfolio_tracker schema and tables

-- Create the schema
CREATE SCHEMA portfolio_tracker_schema AUTHORIZATION portfolio_tracker_db_user;

-- Create the User table with proper attributes
CREATE TABLE portfolio_tracker_schema.USER
(
    USER_ID       BIGSERIAL PRIMARY KEY,
    USERNAME      VARCHAR(50)  NOT NULL UNIQUE CHECK (username ~ '^[A-Za-z0-9_-]+$' AND username ~ '[A-Za-z0-9]'),
    EMAIL         VARCHAR(255) NOT NULL UNIQUE CHECK (email ~ '^[^@]+@[^@]+\.[^@]+$'),
    PASSWORD_HASH TEXT         NOT NULL
);

-- Create the FINANCIAL_ADVISOR table
CREATE TABLE portfolio_tracker_schema.FINANCIAL_ADVISOR
(
    LICENSE_NO BIGINT PRIMARY KEY,
    USER_ID    BIGINT NOT NULL UNIQUE,
    CONSTRAINT FK_USER FOREIGN KEY (USER_ID) REFERENCES portfolio_tracker_schema.USER (USER_ID)
);

-- Create the INVESTOR table
CREATE TABLE portfolio_tracker_schema.INVESTOR
(
    INVESTOR_ID BIGSERIAL PRIMARY KEY,
    USER_ID     BIGINT NOT NULL UNIQUE,
    CONSTRAINT FK_USER FOREIGN KEY (USER_ID) REFERENCES portfolio_tracker_schema.USER (USER_ID),
    ADVISED_BY  BIGINT,
    CONSTRAINT FK_ADVISOR FOREIGN KEY (ADVISED_BY) REFERENCES portfolio_tracker_schema.FINANCIAL_ADVISOR (LICENSE_NO)
);

-- Create the SITE_USAGE_LOG table and associated types
CREATE TYPE portfolio_tracker_schema.LOG_TYPE AS ENUM ('LOGIN', 'PAGE_VISIT', 'SESSION_START');
CREATE TYPE portfolio_tracker_schema.USER_TYPE AS ENUM ('INVESTOR', 'ADVISOR');
CREATE TABLE portfolio_tracker_schema.SITE_USAGE_LOG
(
    LOG_ID    BIGSERIAL PRIMARY KEY,
    DATE_TIME TIMESTAMP                          NOT NULL DEFAULT NOW(),
    LOG_TYPE  portfolio_tracker_schema.LOG_TYPE  NOT NULL,
    USER_ID   BIGINT                             NOT NULL,
    CONSTRAINT FK_USER FOREIGN KEY (USER_ID) REFERENCES portfolio_tracker_schema.USER (USER_ID),
    USER_TYPE portfolio_tracker_schema.USER_TYPE NOT NULL
);

-- Create the PORTFOLIO table
CREATE TYPE portfolio_tracker_schema.PORTFOLIO_TYPE AS ENUM ('TAXABLE', 'RETIREMENT', 'EDUCATION', 'OTHER');
CREATE TABLE portfolio_tracker_schema.PORTFOLIO
(
    PORTFOLIO_ID BIGSERIAL PRIMARY KEY,
    NAME         VARCHAR(250)                            NOT NULL,
    CASH_BALANCE NUMERIC(12, 2)                          NOT NULL DEFAULT 0 CHECK (CASH_BALANCE >= 0),
    TYPE         portfolio_tracker_schema.PORTFOLIO_TYPE NOT NULL DEFAULT 'TAXABLE',
    OWNER        BIGINT                                  NOT NULL,
    CONSTRAINT FK_INVESTOR FOREIGN KEY (OWNER) REFERENCES portfolio_tracker_schema.INVESTOR (INVESTOR_ID)
);

-- Create the WATCH_LIST table
CREATE TABLE portfolio_tracker_schema.WATCH_LIST
(
    LIST_ID    BIGSERIAL PRIMARY KEY,
    OWNER_ID   BIGINT NOT NULL,
    CONSTRAINT FK_USER FOREIGN KEY (OWNER_ID) REFERENCES portfolio_tracker_schema.USER (USER_ID),
    DATE_ADDED DATE   NOT NULL DEFAULT NOW()
);

-- Create the Administrator table with proper attributes
CREATE TABLE portfolio_tracker_schema.ADMINISTRATOR
(
    ADMIN_ID      BIGSERIAL PRIMARY KEY,
    USERNAME      VARCHAR(50)  NOT NULL UNIQUE CHECK (USERNAME ~ '^[A-Za-z0-9_-]+$' AND USERNAME ~ '[A-Za-z0-9]'),
    EMAIL         VARCHAR(255) NOT NULL UNIQUE CHECK (EMAIL ~ '^[^@]+@[^@]+\.[^@]+$'),
    PASSWORD_HASH TEXT         NOT NULL
);

-- Create the STOCK table
CREATE TABLE portfolio_tracker_schema.STOCK
(
    TICKER_SYMBOL VARCHAR(5) PRIMARY KEY CHECK (TICKER_SYMBOL ~ '^[A-Z]{1,5}$'),
    COMPANY_NAME  VARCHAR(250) NOT NULL,
    EXCHANGE      VARCHAR(250) NOT NULL,
    UPDATED_BY    BIGINT       NOT NULL,
    CONSTRAINT FK_ADMIN FOREIGN KEY (UPDATED_BY) REFERENCES portfolio_tracker_schema.ADMINISTRATOR (ADMIN_ID)
);

-- Create the WATCHES associative table
CREATE TABLE portfolio_tracker_schema.WATCHES
(
    WLIST_ID BIGINT     NOT NULL,
    CONSTRAINT FK_WATCH_LIST FOREIGN KEY (WLIST_ID) REFERENCES portfolio_tracker_schema.WATCH_LIST (LIST_ID),
    STOCK    VARCHAR(5) NOT NULL,
    CONSTRAINT FK_STOCK FOREIGN KEY (STOCK) REFERENCES portfolio_tracker_schema.STOCK (TICKER_SYMBOL),
    PRIMARY KEY (WLIST_ID, STOCK)
);

-- Create the TRANSACTION table
CREATE TYPE portfolio_tracker_schema.TRANSACTION_TYPE AS ENUM ('BUY', 'SELL');
CREATE TABLE portfolio_tracker_schema.TRANSACTION
(
    TRANSACTION_ID BIGSERIAL PRIMARY KEY,
    COST           NUMERIC(12, 2) NOT NULL CHECK (COST > 0),
    SHARES_QTY     BIGINT         NOT NULL CHECK (SHARES_QTY > 0),
    DATE_TIME      TIMESTAMP      NOT NULL DEFAULT NOW(),
    TYPE           portfolio_tracker_schema.TRANSACTION_TYPE,
    PORTFOLIO_ID   BIGINT         NOT NULL,
    CONSTRAINT FK_PORTFOLIO FOREIGN KEY (PORTFOLIO_ID) REFERENCES portfolio_tracker_schema.PORTFOLIO (PORTFOLIO_ID),
    STOCK          VARCHAR(5)     NOT NULL,
    CONSTRAINT FK_STOCK FOREIGN KEY (STOCK) REFERENCES portfolio_tracker_schema.STOCK (TICKER_SYMBOL)
);

-- Create the HISTORICAL_STOCK_PRICE table
CREATE TABLE portfolio_tracker_schema.HISTORICAL_STOCK_PRICE
(
    STOCK_PRICE_ID BIGSERIAL PRIMARY KEY,
    DATE_TIME      TIMESTAMP      NOT NULL DEFAULT NOW(),
    PRICE          NUMERIC(12, 2) NOT NULL CHECK (PRICE > 0),
    STOCK          VARCHAR(5)     NOT NULL,
    CONSTRAINT FK_STOCK FOREIGN KEY (STOCK) REFERENCES portfolio_tracker_schema.STOCK (TICKER_SYMBOL)
);