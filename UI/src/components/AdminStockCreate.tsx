// Admin stock creation form component

import * as React from "react";
import {apiFetch} from "../util/ApiFetch.tsx";
import {useState} from "react";
import {useNavigate} from "react-router-dom";
import {useAuth} from "../context/AuthContext.tsx";
import "./AdminStockCreate.css";

export default function AdminStockCreate() {
    const [tickerSymbol, setTickerSymbol] = useState("");
    const [companyName, setCompanyName] = useState("");
    const [exchange, setExchange] = useState("");
    const [error, setError] = useState("");

    const {userId} = useAuth();

    const navigate = useNavigate();

    // Submit handler
    const handleCreate = async (e: React.SubmitEvent<HTMLFormElement>) => {
        e.preventDefault();
        try {
            await apiFetch<void>("/stocks", {
                method: "POST",
                body: JSON.stringify({
                    ticker_symbol: tickerSymbol,
                    company_name: companyName,
                    exchange: exchange,
                    updated_by_id: userId
                })
            });
            navigate("/admin/stocks");
        } catch (e: unknown) {
            setError(e instanceof Error ? e.message : "Could not add stock");
        }
    }

    return (
        <div className="page-content">
            <h2>Create Stock</h2>
            <form onSubmit={(e) => handleCreate(e)}>
                <label htmlFor="ticker-symbol">Ticker Symbol</label>
                <input
                    id="ticker-symbol"
                    type="text"
                    value={tickerSymbol}
                    onChange={(e) => setTickerSymbol(e.target.value)}
                    placeholder="Enter Ticker Symbol"
                    required
                />
                <label htmlFor="company-name">Company Name</label>
                <input
                    id="company-name"
                    type="text"
                    value={companyName}
                    onChange={(e) => setCompanyName(e.target.value)}
                    placeholder="Enter Company Name"
                    required
                />
                <label htmlFor="exchange">Exchange</label>
                <input
                    id="exchange"
                    type="text"
                    value={exchange}
                    onChange={(e) => setExchange(e.target.value)}
                    placeholder="Enter Exchange"
                    required
                />
                {error && <span className="error">{error}</span>}
                <button
                    type="button"
                    id="cancel"
                    onClick={() => navigate("/admin/stocks")}
                >
                    Cancel
                </button>
                <button type="submit">Create</button>
            </form>
        </div>
    );
};