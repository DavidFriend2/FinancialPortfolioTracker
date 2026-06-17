-- Creates the portfolio_tracker schema and tables

-- Create the schema
CREATE SCHEMA portfolio_tracker_schema AUTHORIZATION portfolio_tracker_db_user;

-- TODO: Add CREATE TABLE commands below. Make sure they are created in the schema above

-- Create the User table with proper attributes
CREATE TABLE portfolio_tracker_schema.USER
(
	USER_ID INT CONSTRAINT positive_id CHECK (USER_ID > 0),
	USERNAME VARCHAR(50) NOT NULL,
	EMAIL VARCHAR NOT NULL,
	PASSWORD_HASH VARCHAR NOT NULL,
	PRIMARY KEY(USER_ID)
);

-- Create the Administrator table with proper attributes
CREATE TABLE portfolio_tracker_schema.ADMINISTRATOR
(
	ADMIN_ID INT CONSTRAINT positive_id CHECK (ADMIN_ID > 0),
	USERNAME VARCHAR(50) NOT NULL,
	EMAIL VARCHAR NOT NULL,
	PASSWORD_HASH VARCHAR NOT NULL,
	PRIMARY KEY(ADMIN_ID)
);

-- Create the ENUM Transaction_Type (T_TYPE)
-- as a transaction type must have value buy or sell.
CREATE TYPE BUY_OR_SELL AS ENUM ('Buy', 'Sell');

-- Create the Transaction_Type table with proper attributes
CREATE TABLE portfolio_tracker_schema.TRANSACTION_TYPE
(
	TYPE_ID INT CONSTRAINT positive_id CHECK (TYPE_ID > 0),
	TYPE_NAME BUY_OR_SELL NOT NULL,
	PRIMARY KEY(TYPE_ID)
);