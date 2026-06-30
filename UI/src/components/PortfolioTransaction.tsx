import React from "react"
import { useState, useEffect } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { apiFetch } from "../util/ApiFetch.tsx";
import "./PortfolioTransaction.css";

// Transaction type
export type PortfolioTransaction = {
    transaction_id: number;
    cost: number;
    shares_qty: number;
    date_time: string;
    type: "BUY" | "SELL";
    portfolio_id: number;
    ticker_symbol: string;
}

// The current price of the stocks in the list
export type HistoricalStockPriceOut = {
    current_price: number;
}

export function PortfolioTransaction() {
    // Transaction consts
    const [cost, setCost] = useState("");
    const [shares_qty, setShares_qty] = useState("");
    const [type, setType] = useState("");
    const { portfolio_id } = useParams();
    const [ticker, setTicker] = useState("");

    // Transaction state and error consts
    const [transactions, setTransactions] = useState<PortfolioTransaction[]>([]);
    const [latestPrices, setLatestPrices] = useState<Record<string, HistoricalStockPriceOut>>({});
    const [error, setError] = useState("");

    // Allow navigation
    const navigate = useNavigate();

    // Load transactions from portfolio
    useEffect(() => {
        async function loadTransactions() {
            try {
                const response = await apiFetch<PortfolioTransaction[]>(`/transactions/portfolio/${portfolio_id}`);
                setTransactions(response);
                if (response.length === 0) {
                    setError("No transactions in this portfolio");
                }
            } 
            catch (err: unknown) {
                setError(err instanceof Error ? err.message : "Could not load transactions");
            }
        }
        loadTransactions();
    }, [portfolio_id]);

    
    // Load current stock prices
    useEffect(() => {
        async function loadLatestPrices() {
            const result: Record<string, HistoricalStockPriceOut> = {};
            for (const transaction of transactions) {
                try {
                    const response = await apiFetch<HistoricalStockPriceOut>(`/reports/historical-stock-price/${transaction.ticker_symbol}/latest`);
                    result[transaction.ticker_symbol] = response;
                } catch (err) {
                    console.log(err);
                }
            }
            setLatestPrices(result);
        }
        if (transactions.length > 0) {
            loadLatestPrices();
        }
    }, [transactions]);

    // Add Transaction to portfolio
    const handleAdd = async () => {
        try {
            await apiFetch<void>(`/transactions`, {
                method: "POST",
                body: JSON.stringify({ 
                    cost: parseFloat(cost),
                    shares_qty: parseInt(shares_qty),
                    type: type,
                    portfolio_id: portfolio_id,
                    ticker_symbol: ticker.toUpperCase()
                }),
            });
            const response = await apiFetch<PortfolioTransaction[]>(`/transactions/portfolio/${portfolio_id}`);
            setTransactions(response);

            // reset values
            setTicker("");
            setCost("");
            setShares_qty("");
            setType("");
        } 
        catch (err: unknown) {
            setError(err instanceof Error ? err.message : "Could not add transaction");
        }
    };

    // Delete a transaction from portfolio.
    const handleDelete = async (transaction_id: number) => {
        const confirmed = window.confirm(`Remove ${transaction_id} from portfolio?`);
        if (confirmed) {
            await apiFetch<void>(`/transactions/${transaction_id}`, 
                { method: "DELETE" });
            setTransactions(prev => prev.filter(s => s.transaction_id !== transaction_id));
        }
    };

    return (
        <div className="page-content">
            <h2>Transactions</h2>
            <hr/>
            {error && <span className="error">{error}</span>}
            {
                <div id="transaction-table">
                    <div className="transaction-row">
                        <label htmlFor="cost">Cost</label>
                        <input
                            id="cost"
                            type="text"
                            value={cost}
                            onChange={(e) => setCost(e.target.value)}
                            placeholder="Enter Cost"
                            required
                        />
                        <label htmlFor="type">Type</label>
                        <select value={type} onChange={(e) => setType(e.target.value)}>
                            <option value="">Select Type</option>
                            <option value="BUY">BUY</option>
                            <option value="SELL">SELL</option>
                        </select>
                        <label htmlFor="shares_quantity">Shares Quantity</label>
                        <input
                            id="shares_quantity"
                            type="text"
                            value={shares_qty}
                            onChange={(e) => setShares_qty(e.target.value)}
                            placeholder="Enter Shares Quantity"
                            required
                        />
                        <label htmlFor="ticker">Ticker Symbol</label>
                        <input
                            id="ticker"
                            type="text"
                            value={ticker}
                            onChange={(e) => setTicker(e.target.value)}
                            placeholder="Enter Ticker Symbol"
                            required
                        />
                    </div>
                    <button onClick={handleAdd}>Add Transaction</button>
                    <hr/>
                    <div className="transaction-display">
                        <h3>Transaction ID</h3>
                        <h3>Cost</h3>
                        <h3>Type</h3>
                        <h3>Date/Time</h3>
                        <h3>Shares Qty</h3>
                        <h3>Portfolio ID</h3>
                        <h3>Ticker</h3>
                        <div/>
                    </div>
                    <hr/>
                    {transactions.map((transaction, index) => {
                        const latest = latestPrices[transaction.ticker_symbol];
                        return(
                            <div className="transaction-display" key={index}>
                                <div>{transaction.transaction_id}</div>
                                {latest && <div>Current Price: ${Number(latest.current_price).toFixed(2)}</div>}
                                <div>{transaction.type}</div>
                                <div>{transaction.date_time}</div>
                                <div>{transaction.shares_qty}</div>
                                <div>{transaction.portfolio_id}</div>
                                <div>{transaction.ticker_symbol}</div>
                                <button onClick={() => handleDelete(transaction.transaction_id)}>Remove</button>
                            </div>
                        );
                    })}
                    <hr/>
                    <button onClick={() => navigate("/portfolio")}>Back</button>
                </div>
            }
        </div>
    );
}