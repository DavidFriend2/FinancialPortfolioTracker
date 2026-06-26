import React from 'react';
import type { FormEvent } from "react";
import { useState } from "react";
import {AuthProvider, useAuth} from "../context/AuthContext.tsx";

export function CreatePortfolio() {
    // Set the consts to store and set Portfolio data
    const [portfolio_id, setPortfolio_id] = useState(1);
    const [name, setName] = useState("");
    const [cash_balance, setCash_balance] = useState(0);
    const [type, setType] = useState("");
    const [owner_id, setOwner_id] = useState(60);

    const { userId } = useAuth();
    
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

        const response = await fetch("http://localhost:8000/portfolios", {
            method: "POST",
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
        <div className="CreatePortfolio">
            {/* Set values and call the handleSubmit function when clicked */}
            {/* portfolio_id and owner_id may not be set by the user */}
            <form onSubmit={handleSubmit}>
                <input value={name} placeholder="Portfolio Name" onChange={(e) => setName(e.target.value)} />
                <input value={cash_balance} type="number" placeholder="Balance" onChange={(e) => setCash_balance(parseFloat(e.target.value))} />
                <input value={type} placeholder="Type" onChange={(e) => setType(e.target.value.toUpperCase())} />
                <button type="submit">Create Portfolio</button>
            </form>
        </div>
    );
};