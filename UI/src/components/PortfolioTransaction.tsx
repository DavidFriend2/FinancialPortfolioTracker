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

// Aggregate stats for a portfolio's transactions
export type TransactionStats = {
    min_cost: number;
    max_cost: number;
    avg_cost: number;
    sum_cost: number;
}

// Number of total Transactions in a portfolio
export type TransactionCount = {
    transaction_count: number;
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
    const [buyStats, setBuyStats] = useState<TransactionStats | null>(null);
    const [sellStats, setSellStats] = useState<TransactionStats | null>(null);
    const [totalCount, setTotalCount] = useState<TransactionCount | null>(null);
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

        // Load aggregate stats for this portfolio's buys
        async function loadBuyStats() {
            try {
                const response = await apiFetch<TransactionStats>(`/reports/portfolio/${portfolio_id}/buy-stats`);
                setBuyStats(response);
            }
            catch (err: unknown) {
                setBuyStats(null);
            }
        }

        // Load aggregate stats for this portfolio's sells
        async function loadSellStats() {
            try {
                const response = await apiFetch<TransactionStats>(`/reports/portfolio/${portfolio_id}/sell-stats`);
                setSellStats(response);
            }
            catch (err: unknown) {
                setSellStats(null);
            }
        }

        // Load total transaction count for this portfolio
        async function loadTotalCount() {
            try {
                const response = await apiFetch<TransactionCount>(`/reports/portfolio/${portfolio_id}/transaction-count`);
                setTotalCount(response);
            }
            catch (err: unknown) {
                setTotalCount(null);
            }
        }

        loadTransactions();
        loadBuyStats();
        loadSellStats();
        loadTotalCount();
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

    // Fetch current price for whatever ticker is being typed
    useEffect(() => {
        async function loadPriceForTypedTicker() {
            if (!ticker) {
                return;
            }
            try {
                const response = await apiFetch<HistoricalStockPriceOut>(`/reports/historical-stock-price/${ticker.toUpperCase()}/latest`);
                setLatestPrices(prev => ({ ...prev, [ticker.toUpperCase()]: response }));
            }
            catch (err: unknown) {
                console.log(err);
            }
        }
        loadPriceForTypedTicker();
    }, [ticker]);

    // Add Transaction to portfolio
    const handleAdd = async () => {
        try {
            await apiFetch<void>(`/transactions`, {
                method: "POST",
                body: JSON.stringify({ 
                    cost: latestPrices[ticker.toUpperCase()] 
                        ? latestPrices[ticker.toUpperCase()].current_price * parseInt(shares_qty)
                        : undefined,
                    shares_qty: parseInt(shares_qty),
                    type: type,
                    portfolio_id: portfolio_id,
                    ticker_symbol: ticker.toUpperCase()
                }),
            });

            const response = await apiFetch<PortfolioTransaction[]>(`/transactions/portfolio/${portfolio_id}`);
            setTransactions(response);

            // Reload aggregate stats for this portfolio
            async function loadBuyStats() {
                try {
                    const response = await apiFetch<TransactionStats>(`/reports/portfolio/${portfolio_id}/buy-stats`);
                    setBuyStats(response);
                }
                catch (err: unknown) {
                    setBuyStats(null);
                }
            }

            async function loadSellStats() {
                try {
                    const response = await apiFetch<TransactionStats>(`/reports/portfolio/${portfolio_id}/sell-stats`);
                    setSellStats(response);
                }
                catch (err: unknown) {
                    setSellStats(null);
                }
            }

            // Load total transaction count for this portfolio
            async function loadTotalCount() {
                try {
                    const response = await apiFetch<TransactionCount>(`/reports/portfolio/${portfolio_id}/transaction-count`);
                    setTotalCount(response);
                }
                catch (err: unknown) {
                    setTotalCount(null);
                }
            }

            loadBuyStats();
            loadSellStats();
            loadTotalCount();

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
            try {
                await apiFetch<void>(`/transactions/${transaction_id}`, 
                    { method: "DELETE" });
                setTransactions(prev => prev.filter(s => s.transaction_id !== transaction_id));
            }
            catch (err: unknown) {
                setError(err instanceof Error ? err.message : "Could not delete transaction");
                return;
            }
        }

        // Reload aggregate stats for this portfolio
            async function loadBuyStats() {
                try {
                    const response = await apiFetch<TransactionStats>(`/reports/portfolio/${portfolio_id}/buy-stats`);
                    setBuyStats(response);
                }
                catch (err: unknown) {
                    setBuyStats(null);
                }
            }

            async function loadSellStats() {
                try {
                    const response = await apiFetch<TransactionStats>(`/reports/portfolio/${portfolio_id}/sell-stats`);
                    setSellStats(response);
                }
                catch (err: unknown) {
                    setSellStats(null);
                }
            }

            // Load total transaction count for this portfolio
            async function loadTotalCount() {
                try {
                    const response = await apiFetch<TransactionCount>(`/reports/portfolio/${portfolio_id}/transaction-count`);
                    setTotalCount(response);
                }
                catch (err: unknown) {
                    setTotalCount(null);
                }
            }

            loadBuyStats();
            loadSellStats();
            loadTotalCount();
    };

    return (
        <div className="page-content">
            {totalCount && <h2>Total Transactions: {totalCount.transaction_count}</h2>}
            <hr/>
            {error && <span className="error">{error}</span>}
            {buyStats && (
                <div className="portfolio-stats">
                    <h3>Buy Statistics</h3>
                    <hr/>
                    <div>Min Cost: ${Number(buyStats.min_cost).toFixed(2)}</div>
                    <div>Max Cost: ${Number(buyStats.max_cost).toFixed(2)}</div>
                    <div>Avg Cost: ${Number(buyStats.avg_cost).toFixed(2)}</div>
                    <div>Sum Cost: ${Number(buyStats.sum_cost).toFixed(2)}</div>
                </div>
            )}
            {sellStats && (
                <div className="portfolio-stats">
                    <h3>Sell Statistics</h3>
                    <hr/>
                    <div>Min Cost: ${Number(sellStats.min_cost).toFixed(2)}</div>
                    <div>Max Cost: ${Number(sellStats.max_cost).toFixed(2)}</div>
                    <div>Avg Cost: ${Number(sellStats.avg_cost).toFixed(2)}</div>
                    <div>Sum Cost: ${Number(sellStats.sum_cost).toFixed(2)}</div>
                </div>
            )}
            <hr/>
            {
                <div id="transaction-table">
                    <h3>Manage Transaction</h3>
                    <hr/>
                    <div className="transaction-row">
                        <label htmlFor="cost">Cost</label>
                        <input
                            id="cost"
                            type="text"
                            value={latestPrices[ticker.toUpperCase()] ? 
                                Number(latestPrices[ticker.toUpperCase()].current_price).toFixed(2) : ""}
                            readOnly
                            placeholder="Current Price (Automatic)"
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
                    <h3>Transactions</h3>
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
                                {latest && <div>Current Price: ${Number(latest.current_price * transaction.shares_qty).toFixed(2)}</div>}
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