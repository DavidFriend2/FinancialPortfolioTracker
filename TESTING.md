# API Testing Guide

## Prerequisites

1. PostgreSQL is running locally on port 5432.
2. The database has been initialized. If starting fresh, run these in order:
   ```
   psql -U postgres -f db/init.sql
   psql -U postgres -d portfolio_tracker -f db/schema.sql
   psql -U postgres -d portfolio_tracker -f db/seed.sql
   ```

---

## Start the Dev Server

**Activate the virtual environment (Windows):**
```
.venv\Scripts\activate
```

**Run the server:**
```
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.

---

## Option 1: Swagger UI (Recommended)

Open your browser to:
```
http://localhost:8000/docs
```

FastAPI generates interactive documentation automatically. You can expand any endpoint, click **Try it out**, fill in values, and execute the request directly in the browser. No extra tools needed.

There is also a ReDoc view at `http://localhost:8000/redoc`.

---

## Option 2: curl Commands

Run these from any terminal with `curl` available (Git Bash, PowerShell 7+, or WSL).

### DB Connection
```bash
curl http://localhost:8000/db-connection
```

---

### Users

**List all users:**
```bash
curl http://localhost:8000/users
```

**Get a single user:**
```bash
curl http://localhost:8000/users/1
```

**Create a user:**
```bash
curl -X POST http://localhost:8000/users \
  -H "Content-Type: application/json" \
  -d "{\"username\": \"TestUser\", \"email\": \"test@example.com\", \"password_hash\": \"ABC123\", \"is_admin\": false}"
```

**Update a user:**
```bash
curl -X PUT http://localhost:8000/users/1 \
  -H "Content-Type: application/json" \
  -d "{\"username\": \"JohnDoe\", \"email\": \"johndoe@gmail.com\", \"password_hash\": \"AD56445DF\", \"is_admin\": false}"
```

**Delete a user:**
```bash
curl -X DELETE http://localhost:8000/users/1
```

---

### Financial Advisors

**List all advisors:**
```bash
curl http://localhost:8000/financial-advisors
```

**Get a single advisor (by user_id):**
```bash
curl http://localhost:8000/financial-advisors/1
```

**Create an advisor:**
```bash
curl -X POST http://localhost:8000/financial-advisors \
  -H "Content-Type: application/json" \
  -d "{\"user_id\": 1, \"license_no\": \"7335770355\"}"
```

---

### Investors

**List all investors:**
```bash
curl http://localhost:8000/investors
```

**Get a single investor (by user_id):**
```bash
curl http://localhost:8000/investors/31
```

**Create an investor:**
```bash
curl -X POST http://localhost:8000/investors \
  -H "Content-Type: application/json" \
  -d "{\"user_id\": 31, \"advisor_id\": 1}"
```

---

### Site Usage Logs

**List all logs:**
```bash
curl http://localhost:8000/site-usage-logs
```

**Get a single log:**
```bash
curl http://localhost:8000/site-usage-logs/1
```

**Create a log entry:**
```bash
curl -X POST http://localhost:8000/site-usage-logs \
  -H "Content-Type: application/json" \
  -d "{\"date_time\": \"2026-06-24T10:00:00\", \"log_type\": \"LOGIN\", \"user_id\": 1}"
```

---

### Portfolios

**List all portfolios:**
```bash
curl http://localhost:8000/portfolios
```

**Get a single portfolio:**
```bash
curl http://localhost:8000/portfolios/1
```

**Create a portfolio:**
```bash
curl -X POST http://localhost:8000/portfolios \
  -H "Content-Type: application/json" \
  -d "{\"name\": \"My Retirement Fund\", \"cash_balance\": \"5000.00\", \"type\": \"RETIREMENT\", \"owner_id\": 31}"
```

**Partially update a portfolio (name or balance):**
```bash
curl -X PATCH http://localhost:8000/portfolios/1 \
  -H "Content-Type: application/json" \
  -d "{\"cash_balance\": \"7500.00\"}"
```

---

### Watch Lists

**List all watch lists:**
```bash
curl http://localhost:8000/watch-lists
```

**Get a single watch list:**
```bash
curl http://localhost:8000/watch-lists/1
```

**Create a watch list:**
```bash
curl -X POST http://localhost:8000/watch-lists \
  -H "Content-Type: application/json" \
  -d "{\"owner_id\": 1, \"name\": \"Tech Stocks\", \"date_added\": \"2026-06-24T00:00:00\"}"
```

---

### Watches (stocks inside a watch list)

**List all watch entries:**
```bash
curl http://localhost:8000/watches
```

**List all stocks in a specific watch list:**
```bash
curl http://localhost:8000/watches/1
```

**Add a stock to a watch list:**
```bash
curl -X POST http://localhost:8000/watches \
  -H "Content-Type: application/json" \
  -d "{\"watch_list_id\": 1, \"ticker_symbol\": \"AAPL\"}"
```

**Remove a stock from a watch list:**
```bash
curl -X DELETE http://localhost:8000/watches/1/AAPL
```

---

### Stocks

**List all stocks:**
```bash
curl http://localhost:8000/stocks
```

**Get a single stock:**
```bash
curl http://localhost:8000/stocks/AAPL
```

**Create a stock:**
```bash
curl -X POST http://localhost:8000/stocks \
  -H "Content-Type: application/json" \
  -d "{\"ticker_symbol\": \"PLTR\", \"company_name\": \"Palantir Technologies Inc\", \"exchange\": \"NYSE\", \"updated_by_id\": 1}"
```

**Update a stock:**
```bash
curl -X PATCH http://localhost:8000/stocks/PLTR \
  -H "Content-Type: application/json" \
  -d "{\"exchange\": \"NASDAQ\"}"
```

---

### Transactions

**List all transactions:**
```bash
curl http://localhost:8000/transactions
```

**Get a single transaction:**
```bash
curl http://localhost:8000/transactions/1
```

**Get all transactions for a portfolio:**
```bash
curl http://localhost:8000/transactions/portfolio/1
```

**Record a buy transaction:**
```bash
curl -X POST http://localhost:8000/transactions \
  -H "Content-Type: application/json" \
  -d "{\"cost\": \"297.22\", \"shares_qty\": \"10\", \"date_time\": \"2026-06-24T09:30:00\", \"type\": \"BUY\", \"portfolio_id\": 1, \"ticker_symbol\": \"AAPL\"}"
```

---

### Historical Stock Prices

**List all price records:**
```bash
curl http://localhost:8000/historical-stock-prices
```

**Get a single price record:**
```bash
curl http://localhost:8000/historical-stock-prices/1
```

**Get full price history for a stock (ordered by date):**
```bash
curl http://localhost:8000/historical-stock-prices/stock/AAPL
```

**Add a price record:**
```bash
curl -X POST http://localhost:8000/historical-stock-prices \
  -H "Content-Type: application/json" \
  -d "{\"date_time\": \"2026-06-24T00:00:00\", \"price\": \"299.50\", \"ticker_symbol\": \"AAPL\"}"
```

---

## Troubleshooting

| Problem | Likely cause |
|---|---|
| `connection refused` on startup | PostgreSQL is not running |
| `relation does not exist` | `schema.sql` wasn't applied, or the search path is wrong |
| `422 Unprocessable Entity` | Request body doesn't match the expected schema — check field names and types |
| `404 Not Found` | The record with that ID doesn't exist in the database |
| `409 Conflict` on `/watches` | That stock is already in the watch list |
