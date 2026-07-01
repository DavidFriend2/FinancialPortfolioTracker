# Testing Guide

---

## 1. Database Setup

### 1.1 Start PostgreSQL

Make sure the PostgreSQL service is running before any of the steps below.

### 1.2 Initialize the database (first time only)

Run these three files in order from the project root. Each must succeed before running the next.

```bash
# Create the database and application user
psql -U postgres -f db/init.sql

# Create the schema, tables, and enum types
psql -U postgres -d portfolio_tracker -f db/schema.sql

# Populate all tables with sample data
psql -U postgres -d portfolio_tracker -f db/seed.sql
```

> On Windows, `psql` is typically at `C:\Program Files\PostgreSQL\<version>\bin\psql.exe`.
> Add it to your PATH or use the full path.

### 1.3 Verify the database setup with psql

Connect to the database:

```bash
psql -U portfolio_tracker_db_user -d portfolio_tracker
```

Then run these queries to confirm each table was seeded:

```sql
-- Confirm schema exists
SELECT schema_name FROM information_schema.schemata
WHERE schema_name = 'portfolio_tracker_schema';

-- Row counts for every table
SELECT 'user'                 AS tbl, COUNT(*) FROM portfolio_tracker_schema.user
UNION ALL
SELECT 'financial_advisor',           COUNT(*) FROM portfolio_tracker_schema.financial_advisor
UNION ALL
SELECT 'investor',                    COUNT(*) FROM portfolio_tracker_schema.investor
UNION ALL
SELECT 'portfolio',                   COUNT(*) FROM portfolio_tracker_schema.portfolio
UNION ALL
SELECT 'stock',                       COUNT(*) FROM portfolio_tracker_schema.stock
UNION ALL
SELECT 'watch_list',                  COUNT(*) FROM portfolio_tracker_schema.watch_list
UNION ALL
SELECT 'watches',                     COUNT(*) FROM portfolio_tracker_schema.watches
UNION ALL
SELECT 'transaction',                 COUNT(*) FROM portfolio_tracker_schema.transaction
UNION ALL
SELECT 'historical_stock_price',      COUNT(*) FROM portfolio_tracker_schema.historical_stock_price
UNION ALL
SELECT 'site_usage_log',              COUNT(*) FROM portfolio_tracker_schema.site_usage_log;
```

Spot-check a few rows:

```sql
-- First 5 users
SELECT user_id, username, email FROM portfolio_tracker_schema.user LIMIT 5;

-- Advisors with their linked user
SELECT fa.license_no, u.username
FROM portfolio_tracker_schema.financial_advisor fa
JOIN portfolio_tracker_schema.user u ON u.user_id = fa.user_id
LIMIT 5;

-- Recent historical prices for AAPL
SELECT date_time, price
FROM portfolio_tracker_schema.historical_stock_price
WHERE ticker_symbol = 'AAPL'
ORDER BY date_time DESC
LIMIT 5;
```

### 1.4 Reset the database (if you need a clean slate)

```bash
psql -U postgres -c "DROP DATABASE IF EXISTS portfolio_tracker;"
psql -U postgres -f db/init.sql
psql -U postgres -d portfolio_tracker -f db/schema.sql
psql -U postgres -d portfolio_tracker -f db/seed.sql
```

---

## 2. Start the API Server

**Activate the virtual environment:**

```bash
# Windows
.venv\Scripts\activate
```

**Run the server:**

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.

---

## 3. Option A — Swagger UI (Recommended)

Open your browser to:

```
http://localhost:8000/docs
```

FastAPI generates interactive documentation automatically. Expand any endpoint, click **Try it out**, fill in values, and click **Execute**. No extra tools needed.

A read-only ReDoc view is also available at `http://localhost:8000/redoc`.

---

## 4. Option B — curl Commands

Run these from Git Bash, PowerShell 7+, or WSL. The server must be running.

### Login

Three test accounts are pre-seeded (passwords match the username):

```bash
# Investor account
curl -X POST http://localhost:8000/login \
  -H "Content-Type: application/json" \
  -d "{\"username\": \"investor\", \"password\": \"investor\"}"

# Advisor account
curl -X POST http://localhost:8000/login \
  -H "Content-Type: application/json" \
  -d "{\"username\": \"advisor\", \"password\": \"advisor\"}"

# Admin account
curl -X POST http://localhost:8000/login \
  -H "Content-Type: application/json" \
  -d "{\"username\": \"admin\", \"password\": \"admin\"}"
```

Returns `{"user_id": ..., "username": ..., "role": "INVESTOR"|"ADVISOR"|"ADMIN", "token": "..."}`.

---

### DB Connection

```bash
curl http://localhost:8000/db-connection
# Expected: {"db_connected": true}
```

---

### Users

```bash
# List all (60 seeded users)
curl http://localhost:8000/users

# Get one
curl http://localhost:8000/users/1

# Create
curl -X POST http://localhost:8000/users \
  -H "Content-Type: application/json" \
  -d "{\"username\": \"TestUser\", \"email\": \"test@example.com\", \"password_hash\": \"ABC123\"}"

# Partial update
curl -X PATCH http://localhost:8000/users/1 \
  -H "Content-Type: application/json" \
  -d "{\"email\": \"newemail@example.com\"}"

# Delete
curl -X DELETE http://localhost:8000/users/1
```

---

### Financial Advisors

```bash
# List all (30 seeded advisors)
curl http://localhost:8000/financial-advisors

# Get one by user_id
curl http://localhost:8000/financial-advisors/1

# Create (user_id must already exist)
curl -X POST http://localhost:8000/financial-advisors \
  -H "Content-Type: application/json" \
  -d "{\"user_id\": 61, \"license_no\": 9999999999}"

# Delete
curl -X DELETE http://localhost:8000/financial-advisors/61
```

---

### Investors

```bash
# List all (30 seeded investors)
curl http://localhost:8000/investors

# Get one by user_id (investors are user IDs 31-60)
curl http://localhost:8000/investors/31

# Create
curl -X POST http://localhost:8000/investors \
  -H "Content-Type: application/json" \
  -d "{\"user_id\": 62, \"advisor_id\": 1}"

# Update advisor assignment
curl -X PATCH http://localhost:8000/investors/31 \
  -H "Content-Type: application/json" \
  -d "{\"advisor_id\": 2}"
```

---

### Portfolios

```bash
# List all
curl http://localhost:8000/portfolios

# Get by investor (owner_id is an investor user_id)
curl http://localhost:8000/portfolios/investor/31

# Get one
curl http://localhost:8000/portfolios/1

# Create (owner_id must be an investor user_id)
curl -X POST http://localhost:8000/portfolios \
  -H "Content-Type: application/json" \
  -d "{\"name\": \"My Retirement Fund\", \"cash_balance\": \"5000.00\", \"type\": \"RETIREMENT\", \"owner_id\": 31}"

# Update balance
curl -X PATCH http://localhost:8000/portfolios/1 \
  -H "Content-Type: application/json" \
  -d "{\"cash_balance\": \"7500.00\"}"

# Delete
curl -X DELETE http://localhost:8000/portfolios/1
```

Valid `type` values: `TAXABLE`, `RETIREMENT`, `EDUCATION`, `OTHER`

---

### Stocks

```bash
# List all (30 seeded stocks)
curl http://localhost:8000/stocks

# Get one (ticker is case-insensitive)
curl http://localhost:8000/stocks/AAPL

# Create
curl -X POST http://localhost:8000/stocks \
  -H "Authorization: Bearer <ADMIN_TOKEN>" \
  -H "Content-Type: application/json" \
  -d "{\"ticker_symbol\": \"PLTR\", \"company_name\": \"Palantir Technologies Inc\", \"exchange\": \"NYSE\", \"updated_by_id\": 1}"

# Update
curl -X PATCH http://localhost:8000/stocks/PLTR \
  -H "Authorization: Bearer <ADMIN_TOKEN>" \
  -H "Content-Type: application/json" \
  -d "{\"exchange\": \"NASDAQ\"}"

# Delete
curl -X DELETE http://localhost:8000/stocks/PLTR \
  -H "Authorization: Bearer <ADMIN_TOKEN>"
```

Stock create, update, and delete require an administrator token.

---

### Transactions

```bash
# List all
curl http://localhost:8000/transactions

# Get transactions for a portfolio
curl http://localhost:8000/transactions/portfolio/1

# Get one
curl http://localhost:8000/transactions/1

# Record a BUY (date_time is set automatically by the DB if omitted)
curl -X POST http://localhost:8000/transactions \
  -H "Content-Type: application/json" \
  -d "{\"cost\": \"297.22\", \"shares_qty\": 10, \"type\": \"BUY\", \"portfolio_id\": 1, \"ticker_symbol\": \"AAPL\"}"

# Record a SELL
curl -X POST http://localhost:8000/transactions \
  -H "Content-Type: application/json" \
  -d "{\"cost\": \"310.00\", \"shares_qty\": 5, \"type\": \"SELL\", \"portfolio_id\": 1, \"ticker_symbol\": \"AAPL\"}"

# Delete
curl -X DELETE http://localhost:8000/transactions/1
```

Valid `type` values: `BUY`, `SELL`

---

### Watch Lists

```bash
# List all watch lists
curl http://localhost:8000/watchlists

# Get watch lists for a user
curl http://localhost:8000/watchlists/user/1

# Get one
curl http://localhost:8000/watchlists/1

# Create (date_added is set automatically by the DB)
curl -X POST http://localhost:8000/watchlists \
  -H "Content-Type: application/json" \
  -d "{\"owner_id\": 1, \"name\": \"Tech Stocks\"}"

# Delete
curl -X DELETE http://localhost:8000/watchlists/1
```

### Watches (stocks inside a watch list)

```bash
# List stocks in watch list 1
curl http://localhost:8000/watchlists/1/stocks

# Add a stock
curl -X POST http://localhost:8000/watchlists/1/stocks \
  -H "Content-Type: application/json" \
  -d "{\"ticker_symbol\": \"AAPL\"}"

# Remove a stock
curl -X DELETE http://localhost:8000/watchlists/1/stocks/AAPL
```

---

### Historical Stock Prices

```bash
# List all price records
curl http://localhost:8000/historical-stock-prices

# Full price history for AAPL (ordered by date)
curl http://localhost:8000/historical-stock-prices/stock/AAPL

# Get one record
curl http://localhost:8000/historical-stock-prices/1

# Add a price record (date_time is set automatically by the DB)
curl -X POST http://localhost:8000/historical-stock-prices \
  -H "Content-Type: application/json" \
  -d "{\"price\": \"299.50\", \"ticker_symbol\": \"AAPL\"}"

# Delete
curl -X DELETE http://localhost:8000/historical-stock-prices/1
```

---

### Site Usage Logs

```bash
# List all logs (newest first)
curl http://localhost:8000/site-usage-logs

# Get logs for a specific user
curl http://localhost:8000/site-usage-logs/user/1

# Get one
curl http://localhost:8000/site-usage-logs/1

# Create a log entry
curl -X POST http://localhost:8000/site-usage-logs \
  -H "Content-Type: application/json" \
  -d "{\"log_type\": \"LOGIN\", \"user_id\": 1}"

# Delete
curl -X DELETE http://localhost:8000/site-usage-logs/1
```

Valid `log_type` values: `LOGIN`, `PAGE_VISIT`, `SESSION_START`

---

### Reports

```bash
# Portfolio cash summary
curl http://localhost:8000/reports/portfolio-cash-summary

# Transaction summary grouped by BUY/SELL
curl http://localhost:8000/reports/transaction-summary

# Historical price summary for one stock
curl http://localhost:8000/reports/stock-price-summary/AAPL

# Number of stocks listed on each exchange
curl http://localhost:8000/reports/stock-count-by-exchange

# Site usage logs grouped by log type
curl http://localhost:8000/reports/site-usage-summary
```

---

### Performance

```bash
# Stock performance from first historical price to latest historical price
curl http://localhost:8000/performance/stocks/AAPL

# Portfolio performance using transactions, latest historical prices, and cash balance.
# If portfolio 1 has no holdings in your seed, use any portfolio_id from /transactions.
curl http://localhost:8000/performance/portfolios/1
```


#### External current stock prices

The live current-price endpoint uses Alpha Vantage. To test it, create a free Alpha Vantage API key, then put it in a local `.env` file in the project root.

Create or edit this file:

```text
FinancialPortfolioTracker/.env
```

Add this line and replace the placeholder with your real API key:

```env
ALPHA_VANTAGE_API_KEY=your_api_key_here
```

The `.env` file is listed in `.gitignore`, so your API key should stay local and should not be committed.

After editing `.env`, restart the API server so the backend can read the new key:

```bash
uvicorn app.main:app --reload
```

Then test the live price endpoint:

```bash
curl http://localhost:8000/performance/stocks/AAPL/current-price
```

---

## 5. Troubleshooting

| Symptom | Likely cause |
|---|---|
| `psql: connection refused` | PostgreSQL service is not running |
| `role "postgres" does not exist` | Use your actual superuser name: `psql -U <your_user>` |
| `relation does not exist` | `schema.sql` was not applied, or wrong DB — verify with `\dn` in psql |
| `server not started` on uvicorn | Virtual environment not activated, or `uvicorn` not installed |
| `connection refused` from API | Server not running, or wrong port |
| `422 Unprocessable Entity` | Request body has wrong field names or types — check the valid values listed above |
| `404 Not Found` | That ID does not exist — use the list endpoints to find valid IDs |
| `409 Conflict` on watches | That stock is already in the watch list |
| `500 Internal Server Error` | Check the uvicorn terminal for the Python traceback |
