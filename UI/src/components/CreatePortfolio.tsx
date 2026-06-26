import React from 'react';
import type { FormEvent } from "react";
import { useState } from "react";
import {useAuth} from "../context/AuthContext.tsx";
import {apiFetch} from "../util/ApiFetch.tsx";
import {useNavigate} from "react-router-dom";

export function CreatePortfolio() {
    // Set the consts to store and set Portfolio data
    const [portfolio_id, setPortfolio_id] = useState(0);
    const [name, setName] = useState("");
    const [cash_balance, setCash_balance] = useState(0);
    const [type, setType] = useState("");
    const [owner_id, setOwner_id] = useState(0);
    const [error, setError] = useState("");

    const { userId } = useAuth();

    const navigate = useNavigate();
    
    // Submit handler
    const handleCreate = async (e: React.SubmitEvent<HTMLFormElement>) => {
        e.preventDefault();
        try {
            await apiFetch<void>("/portfolios", {
                method: "POST",
                body: JSON.stringify({
                    owner_id: Number(userId),
                    name: name,
                    cash_balance: cash_balance,
                    type: type.toUpperCase(),
                })
            });
            navigate("/portfolios");
        } 
        catch (e: unknown) {
            setError(e instanceof Error ? e.message : "Could not add portfolio");
        }
    }

    return (
        <div className="page-content">
            <h2>Create Portfolio</h2>
            <form onSubmit={(e) => handleCreate(e)}>
                <label htmlFor="name">Name</label>
                <input
                    id="name"
                    type="text"
                    value={name}
                    onChange={(e) => setName(e.target.value)}
                    placeholder="Enter Name"
                    required
                />
                <label htmlFor="balance">Cash Balance</label>
                <input
                    id="balance"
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
                {error && <span className="error">{error}</span>}
                <button
                    type="button"
                    id="cancel"
                    onClick={() => navigate("/portfolio")}
                >
                    Cancel
                </button>
                <button type="submit">Create</button>
            </form>
        </div>
    );
};