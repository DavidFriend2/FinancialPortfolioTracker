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
    CONSTRAINT FK_USER FOREIGN KEY (OWNER) REFERENCES portfolio_tracker_schema.USER (USER_ID)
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
    USERNAME      VARCHAR(50)  NOT NULL UNIQUE CHECK (username ~ '^[A-Za-z0-9_-]+$' AND username ~ '[A-Za-z0-9]'),
    EMAIL         VARCHAR(255) NOT NULL UNIQUE CHECK (email ~ '^[^@]+@[^@]+\.[^@]+$'),
    PASSWORD_HASH TEXT         NOT NULL
);

-- Create the ENUM Transaction_Type (T_TYPE)
-- as a transaction type must have value buy or sell.
CREATE TYPE portfolio_tracker_schema.TRANSACTION_TYPE AS ENUM ('BUY', 'SELL');