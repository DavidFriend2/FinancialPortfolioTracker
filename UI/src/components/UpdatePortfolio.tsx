import React from 'react';
import type { FormEvent } from "react";
import {apiFetch} from "../util/ApiFetch.tsx";
import { useState, useEffect } from "react";
import {useNavigate, useParams} from "react-router-dom";
import {useAuth} from "../context/AuthContext.tsx";
import type { Portfolio } from './Portfolio.tsx';

export function UpdatePortfolio() {
    // Set the consts to store and set Portfolio data
    const {portfolio_id} = useParams();
    const [name, setName] = useState("");
    const [cash_balance, setCash_balance] = useState("");
    const [type, setType] = useState("");
    const [owner_id, setOwner_id] = useState(0);

    const { userId } = useAuth();
    const navigate = useNavigate();

    // Set error const
    const [error, setError] = useState("");

    // Load the current portfolio details into the form
    useEffect(() => {
        if (!portfolio_id) {
            return;
        }

        async function loadPortfolio() {
            try {
                const portfolio = await apiFetch<Portfolio>(`/portfolios/${portfolio_id}`);
                setName(portfolio.name)
                setCash_balance(portfolio.cash_balance);
                setType(portfolio.type);
                setOwner_id(portfolio.owner_id);
            } 
            catch (err: unknown) {
                setError(err instanceof Error ? err.message : "Could not edit portfolio");
            }
        }

        loadPortfolio();
    }, [portfolio_id]);

    // Submit handler
    const handleEdit = async (e: React.SubmitEvent<HTMLFormElement>) => {
        e.preventDefault();
        try {
            await apiFetch<void>(`/portfolios/${portfolio_id}`, {
                method: "PATCH",
                body: JSON.stringify({
                    owner_id: Number(userId),
                    name: name,
                    cash_balance: parseFloat(cash_balance),
                    type: type.toUpperCase(),
                })
            });
            navigate("/portfolios");
        } 
        catch (err: unknown) {
            setError(err instanceof Error ? err.message : "Could not edit portfolio");
        }
    }

    return (
        <div className="page-content">
            <h2>Edit Portfolio</h2>
            <form onSubmit={(e) => handleEdit(e)}>
                <div>Portfolio ID</div>
                <div>{portfolio_id}</div>
                <label htmlFor="name">Name</label>
                <input
                    id="name"
                    type="text"
                    value={name}
                    onChange={(e) => setName(e.target.value)}
                    placeholder="Enter Name"
                    required
                />
                <label htmlFor="cash_balance">Cash Balance</label>
                <input
                    id="cash_balance"
                    type="text"
                    value={cash_balance}
                    onChange={(e) => setCash_balance(e.target.value)}
                    placeholder="Enter Cash Balance"
                    required
                />
                <label htmlFor="type">Type</label>
                <input
                    id="type"
                    type="text"
                    value={type}
                    onChange={(e) => setType(e.target.value)}
                    placeholder="Enter Type"
                    required
                />
                <div>Owner ID</div>
                <div>{owner_id}</div>
                <button type="submit">Save</button>
                <button type="button" onClick={() => navigate(`/transactions/portfolio/${portfolio_id}`)}>View Transactions</button>
                {error && <span className="error">{error}</span>}
                <button
                    type="button"
                    id="cancel"
                    onClick={() => navigate("/portfolios")}
                >
                    Cancel
                </button>
            </form>
        </div>
    );
};