-- Initializes the database and application user

-- Create the database
CREATE DATABASE portfolio_tracker;

-- Create the application user
CREATE USER portfolio_tracker_db_user WITH PASSWORD 'cs4604';

-- Grant all privileges to the application user
GRANT ALL PRIVILEGES ON DATABASE portfolio_tracker TO portfolio_tracker_db_user;