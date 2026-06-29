import React from "react"
import { useState, useEffect } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { apiFetch } from "../util/ApiFetch.tsx";
import "./WatchListStock.css";

export type WatchListStock = {
    list_id: number;
    ticker_symbol: string;
}

export function WatchListStock() {
    // Stock consts
    const { list_id } = useParams();
    const [ticker, setTicker] = useState("");

    // Stock state and error consts
    const [stocks, setStocks] = useState<WatchListStock[]>([]);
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
            {stocks.map((stock, index) => (
                <div className="watchlist-stock-row" key={index}>
                    <div>{stock.ticker_symbol}</div>
                    <button onClick={() => handleDelete(stock.ticker_symbol)}>Remove</button>
                </div>
            ))}
            <button onClick={() => navigate("/watchlists")}>Back</button>
        </div>
    );
}