// Admin stock edit form component

import * as React from "react";
import {apiFetch} from "../util/ApiFetch.tsx";
import {useEffect, useState} from "react";
import {useNavigate, useParams} from "react-router-dom";
import {useAuth} from "../context/AuthContext.tsx";
import "./AdminStockCreate.css";
import type {Stock} from "./AdminStocks.tsx";

export default function AdminStockEdit() {
    const {tickerSymbol} = useParams();
    const [companyName, setCompanyName] = useState("");
    const [exchange, setExchange] = useState("");
    const [error, setError] = useState("");

    const {userId} = useAuth();

    const navigate = useNavigate();

    // Load the current stock details into the form
    useEffect(() => {
        if (!tickerSymbol) {
            return;
        }

        async function loadStock() {
            try {
                const stock = await apiFetch<Stock>(`/stocks/${tickerSymbol}`);
                setCompanyName(stock.company_name)
                setExchange(stock.exchange)
            } catch (err: unknown) {
                setError(err instanceof Error ? err.message : "Could not edit stock");
            }
        }

        loadStock();
    }, [tickerSymbol]);

    // Submit handler
    const handleEdit = async (e: React.SubmitEvent<HTMLFormElement>) => {
        e.preventDefault();
        try {
            await apiFetch<void>(`/stocks/${tickerSymbol}`, {
                method: "PATCH",
                body: JSON.stringify({
                    company_name: companyName,
                    exchange: exchange,
                    updated_by_id: userId
                })
            });
            navigate("/admin/stocks");
        } catch (err: unknown) {
            setError(err instanceof Error ? err.message : "Could not edit stock");
        }
    }

    return (
        <div className="page-content">
            <h2>Edit Stock</h2>
            <form onSubmit={(e) => handleEdit(e)}>
                <div>Ticker Symbol</div>
                <div>{tickerSymbol}</div>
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
                <button type="submit">Save</button>
            </form>
        </div>
    );
};