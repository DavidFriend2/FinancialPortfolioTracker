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
CREATE TYPE transaction_type AS ENUM ('BUY', 'SELL');