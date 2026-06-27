import React from 'react';
import type { FormEvent } from "react";
import { useState, useEffect } from "react";
import {useAuth} from "../context/AuthContext.tsx";
import {useNavigate} from "react-router-dom";
import {apiFetch} from "../util/ApiFetch.tsx";
import "./Portfolio.css";

// Create the Portfolio Type
export type Portfolio = {
    portfolio_id: number;
    name: string;
    cash_balance: number;
    type: string;
    owner_id: number;
}

export function Portfolio() {
    // Set user from authentication
    const { userId } = useAuth();

    // Allow for navigation
    const navigate = useNavigate();

    // Set Portfolio consts
    const [portfolios, setPortfolios] = useState<Portfolio[]>([]);
    const [error, setError] = useState("");

    // Load the list of Portfolios from the API
    useEffect(() => {
        async function loadPortfolios() {
            try {
                const portfolioResponse = await apiFetch<Portfolio[]>("/portfolios");
                // Ensure the user can only see their own portfolios
                const filtered = portfolioResponse.filter(p => p.owner_id === Number(userId));
                setPortfolios(filtered);
                if (filtered.length === 0) {
                    setError("No portfolios found");
                }
            } 
            catch (err: unknown) {
                setError(err instanceof Error ? err.message : "Could not load portfolios");
            }
        }

        loadPortfolios();
    }, [userId]);

    // Create function to delete the Portfolio
    const handleDelete = async (portfolio_id: number) => {
        const confirmed = window.confirm(`Delete portfolio ${portfolio_id}?`);
        if (confirmed) {
            await apiFetch<void>(`/portfolios/${portfolio_id}`, {method: "DELETE"});
                
            const portfolioResponse = await apiFetch<Portfolio[]>("/portfolios");
            const filtered = portfolioResponse.filter(p => p.owner_id === Number(userId));
            setPortfolios(filtered);
            if (filtered.length === 0) {
                setError("No portfolios found");
            }
        }
    };  

    return (
        <div className="page-content">
            <h2>Portfolios</h2>
            {error && <span className="error">{error}</span>}
            {
                <div id="portfolio-table">
                    <div className="portfolio-table-row">
                        <h3>Portfolio ID</h3>
                        <h3>Name</h3>
                        <h3>Cash Balance</h3>
                        <h3>Type</h3>
                        <h3>Owner ID</h3>
                        <div/>
                        <button
                            id="create-portfolio"
                            onClick={() => navigate("../CreatePortfolio")}
                        >
                            Add
                        </button>
                    </div>
                    <hr/>
                    {portfolios.map((portfolios, index) => (
                        <div className="portfolio-table-row" key={index}>
                            <div>{portfolios.portfolio_id}</div>
                            <div>{portfolios.name}</div>
                            <div>{portfolios.cash_balance}</div>
                            <div>{portfolios.type}</div>
                            <div>{portfolios.owner_id}</div>
                            <button className="portfolio-button" onClick={
                                () => navigate(`/portfolios/${portfolios.portfolio_id}`)
                            }>
                                Edit
                            </button>
                            <button className="portfolio-button" onClick={() => handleDelete(portfolios.portfolio_id)}>Delete</button>
                        </div>
                    ))}
                </div>
            }
        </div>
    );
};