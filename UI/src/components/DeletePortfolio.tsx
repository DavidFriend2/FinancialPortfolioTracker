import React from 'react';
import type { FormEvent } from "react";
import { useState, useEffect } from "react";
import {AuthProvider, useAuth} from "../context/AuthContext.tsx";

export function DeletePortfolio() {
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

    // Allow user to select a Portfolio to delete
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

    // Create function to delete the Portfolio
    const handleDelete = async (e: FormEvent) => {
        e.preventDefault();

        const response = await fetch(`http://localhost:8000/portfolios/${selected.portfolio_id}`, {
            method: "DELETE",
        });

        // Reset fields
        setSelected(null);
        setPortfolios(portfolios.filter((p) => p.portfolio_id !== selected.portfolio_id));
    };

    return (
        <div className="DeletePortfolio">
            {/* Call handleDelete when button is clicked */}
            <form onSubmit={handleDelete}>
                <button type="submit">Delete Portfolio</button>
            </form>
        </div>
    );
};