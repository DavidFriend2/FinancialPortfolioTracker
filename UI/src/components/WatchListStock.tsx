import React from "react"
import { useState, useEffect } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { apiFetch } from "../util/ApiFetch.tsx";
import "./WatchListStock.css";

// The Stock being watched by watches in the watchlist
export type WatchListStock = {
    list_id: number;
    ticker_symbol: string;
}

// The aggregate data on the stocks in the list
export type WatchesStockSummary = {
    average_price: number;
    minimum_price: number;
    maximum_price: number;
}

// The current price of the stocks in the list
export type HistoricalStockPriceOut = {
    current_price: number;
}

// The total number of stocks watched in this list
export type WatchListStockCountOut = {
    stock_count: number;
}

export function WatchListStock() {
    // Stock consts
    const { list_id } = useParams();
    const [ticker, setTicker] = useState("");

    // Stock state and error consts
    const [stocks, setStocks] = useState<WatchListStock[]>([]);
    const [summaries, setSummaries] = useState<Record<string, WatchesStockSummary>>({});
    const [latestPrices, setLatestPrices] = useState<Record<string, HistoricalStockPriceOut>>({});
    const [stockCount, setStockCount] = useState<number | null>(null);
    const [error, setError] = useState("");

    // Allow navigation
    const navigate = useNavigate();

    // Load stocks from watch list
    useEffect(() => {
        async function loadStocks() {
            try {
                const response = await apiFetch<WatchListStock[]>(`/watchlists/${list_id}/stocks`);
                setStocks(response);
                if (response.length === 0) {
                    setError("No stocks in this watch list");
                }
            } 
            catch (err: unknown) {
                setError(err instanceof Error ? err.message : "Could not load stocks");
            }
        }
        loadStocks();
    }, [list_id]);

    // Load aggregate function summary
    useEffect(() => {
        async function loadSummaries() {
            const result: Record<string, WatchesStockSummary> = {};
            for (const stock of stocks) {
                try {
                    const response = await apiFetch<WatchesStockSummary>(`/reports/watches-stock-summary/${stock.ticker_symbol}`);
                    result[stock.ticker_symbol] = response;
                } catch (err) {
                    console.log(err);
                }
            }
            setSummaries(result);
        }
        if (stocks.length > 0) {
            loadSummaries();
        }
    }, [stocks]);

    // Load current stock prices
    useEffect(() => {
        async function loadLatestPrices() {
            const result: Record<string, HistoricalStockPriceOut> = {};
            for (const stock of stocks) {
                try {
                    const response = await apiFetch<HistoricalStockPriceOut>(`/reports/historical-stock-price/${stock.ticker_symbol}/latest`);
                    result[stock.ticker_symbol] = response;
                } catch (err) {
                    console.log(err);
                }
            }
            setLatestPrices(result);
        }
        if (stocks.length > 0) {
            loadLatestPrices();
        }
    }, [stocks]);

    // Load stock count
    useEffect(() => {
        async function loadStockCount() {
            try {
                const response = await apiFetch<{ stock_count: number }>(`/reports/watchlists/${list_id}/stock-count`);
                setStockCount(response.stock_count);
            } catch (err: unknown) {
                console.log(err);
            }
        }
        if (list_id) {
            loadStockCount();
        }
    }, [list_id]);

    // Add Stock to watch list
    const handleAdd = async () => {
        try {
            await apiFetch<void>(`/watchlists/${list_id}/stocks`, {
                method: "POST",
                body: JSON.stringify({ 
                    ticker_symbol: ticker.toUpperCase()
                }),
            });
            setStocks(prev => [...prev, 
                { 
                    list_id: Number(list_id), 
                    ticker_symbol: ticker.toUpperCase()
                }
            ]);

            // reset value
            setTicker("");

            // refresh stock count
            const countResponse = await apiFetch<{ stock_count: number }>(`/reports/watchlists/${list_id}/stock-count`);
            setStockCount(countResponse.stock_count);
        } 
        catch (err: unknown) {
            setError(err instanceof Error ? err.message : "Could not add stock");
        }
    };

    // Delete a stock from watch list.
    const handleDelete = async (ticker_symbol: string) => {
        const confirmed = window.confirm(`Remove ${ticker_symbol} from watch list?`);
        if (confirmed) {
            await apiFetch<void>(`/watchlists/${list_id}/stocks/${ticker_symbol}`, 
                { method: "DELETE" });
            setStocks(prev => prev.filter(s => s.ticker_symbol !== ticker_symbol));
        }
        
        // refresh stock count
        const countResponse = await apiFetch<{ stock_count: number }>(`/reports/watchlists/${list_id}/stock-count`);
        setStockCount(countResponse.stock_count);
    };

    return (
        <div className="watchlist-detail">
            <h2>Watch List Stocks</h2>
            <hr/>
            {error && <span className="error">{error}</span>}
            <div className="watchlist-stock-row">
                <h3>Ticker Symbol</h3>
                <input
                    type="text"
                    value={ticker}
                    onChange={(e) => setTicker(e.target.value)}
                    placeholder="Enter Ticker Symbol"
                />
                <button onClick={handleAdd}>Add Stock</button>
            </div>
            <hr/>
                <h3>Stocks Watched: {stockCount}</h3>
            <hr/>
            {stocks.map((stock, index) => {
                const summary = summaries[stock.ticker_symbol];
                const latest = latestPrices[stock.ticker_symbol];
                return(
                    <div className="watchlist-stock-row" key={index}>
                        <div>{stock.ticker_symbol}</div>
                        {summary && (
                            <div className="watchlist-summary">
                                {latest && <div>Current Price: ${Number(latest.current_price).toFixed(2)}</div>}
                                <div>Average Price: ${Number(summary.average_price).toFixed(2)}</div>
                                <div>Minimum Price: ${Number(summary.minimum_price)}</div>
                                <div>Maximum Price: ${Number(summary.maximum_price)}</div>
                            </div>
                        )}
                        <button onClick={() => handleDelete(stock.ticker_symbol)}>Remove</button>
                    </div>
                );
            })}
            <button onClick={() => navigate("/watchlists")}>Back</button>
        </div>
    );
}