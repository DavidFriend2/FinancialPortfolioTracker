import React from 'react';
import type { FormEvent } from "react";
import { useState, useEffect } from "react";
import {AuthProvider, useAuth} from "../context/AuthContext.tsx";

export function UpdatePortfolio() {
    // Set the consts to store and set Portfolio data
    const [portfolio_id, setPortfolio_id] = useState(1);
    const [name, setName] = useState("");
    const [cash_balance, setCash_balance] = useState(0);
    const [type, setType] = useState("");
    const [owner_id, setOwner_id] = useState(60);

    const { userId } = useAuth();

    // Create the Portfolio Type
    interface Portfolio {
        portfolio_id: number;
        name: string;
        cash_balance: number;
        type: string;
        owner_id: number;
    }

    // Set Portfolio consts
    const [portfolios, setPortfolios] = useState<Portfolio[]>([]);
    const [selected, setSelected] = useState<Portfolio | null>(null);

    // Allow users to only view their owned portfolios
    useEffect(() => {
        const fetchPortfolios = async () => {
            const response = await fetch(`http://localhost:8000/portfolios/investor/${userId}`);
            const data: Portfolio[] = await response.json();
            setPortfolios(data);
        };
        fetchPortfolios();
    }, [userId]);

    // Display current values to user
    if (!selected) {
        return (
        <div>
            <h2>Portfolios</h2>
            {portfolios.map((p) => (
            <button key={p.portfolio_id} onClick={() => { 
                setSelected(p); 
                setPortfolio_id(p.portfolio_id);
                setName(p.name); 
                setCash_balance(p.cash_balance); 
                setType(p.type); 
            }}>
                {p.name}
            </button>
            ))}
        </div>
        );
    }

    // Store data as a multivalued const
    const data = {
        portfolio_id: portfolio_id,
        name: name,
        cash_balance: cash_balance,
        type: type,
        owner_id: userId,
    };

    // Send data to the backend
    const handleSubmit = async (e: FormEvent) => {
        e.preventDefault();

        const response = await fetch(`http://localhost:8000/portfolios/${portfolio_id}`, {
            method: "PATCH",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data),
        });

        // Reset fields
        setPortfolio_id(1);
        setName("");
        setCash_balance(0);
        setType("");
        setOwner_id(60);
    };

    return (
        <div className="UpdatePortfolio">
            {/* Set values and call the handleSubmit function when clicked */}
            {/* portfolio_id and owner_id may not be set by the user */}
            <form onSubmit={handleSubmit}>
                <input value={name} placeholder={selected.name} onChange={(e) => setName(e.target.value)} />
                <input value={cash_balance} placeholder={selected.cash_balance.toString()} onChange={(e) => setCash_balance(parseFloat(e.target.value))} />
                <input value={type} placeholder={selected.type} onChange={(e) => setType(e.target.value.toUpperCase())} />
                <button type="submit">Update Portfolio</button>
            </form>
        </div>
    );
};