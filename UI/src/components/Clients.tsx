import React from 'react';
import type { FormEvent } from "react";
import { useState, useEffect } from "react";
import {useAuth} from "../context/AuthContext.tsx";
import {apiFetch} from "../util/ApiFetch.tsx";
import "./Clients.css";

// Create the Investor to be advised
export type Client = {
    user_id: number,
    advisor_id: number,
    username: string,
}

// Get total cash balance of Clients
type TotalClientCashBalances = {
    total_client_cash_balances: number,
}

export function Clients() {
    // Set user from authentication
    const { userId } = useAuth();

    // Set client consts
    const [clients, setClients] = useState<Client[]>([]);
    const [totalCashBalance, setTotalCashBalance] = useState<number | null>(null);
    const [username, setUsername] = useState("");
    const [error, setError] = useState("");

    // Load the list of Advised Investors from the API
    useEffect(() => {
        async function loadClients() {
            try {
                // Ensure the advisor can only see their clients
                const clientResponse = await apiFetch<Client[]>(`/financial-advisors/${userId}/clients`);
                setClients(clientResponse);
            } 
            catch (err: unknown) {
                setError(err instanceof Error ? err.message : "Could not load advisor's clients");
            }
        }

        async function loadTotalCashBalance() {
            try {
                const balanceResponse = await apiFetch<TotalClientCashBalances>(
                    `/reports/${userId}/total_client_cash_balances`
                );
                setTotalCashBalance(balanceResponse.total_client_cash_balances);
            }
            catch (err: unknown) {
                setTotalCashBalance(0);
            }
        }

        loadClients();
        loadTotalCashBalance();
    }, [userId]);

    // Assign a client to an investor
    const handleAssign = async () => {
        try {
            // Find investor by username
            const investor = await apiFetch<Client>(`/investors/username/${username}`);
            
            if (!investor) {
                setError("Investor not found");
                return;
            }

            // Assign advisor to investor
            await apiFetch<void>(`/investors/${investor.user_id}/advisor`, {
                method: "PATCH",
                body: JSON.stringify({ advisor_id: Number(userId) })
            });

            // Refetch clients
            const clientResponse = await apiFetch<Client[]>(`/financial-advisors/${userId}/clients`);
            setClients(clientResponse);
            setUsername("");

            // Refresh total client amount
            try {
                const balanceResponse = await apiFetch<TotalClientCashBalances>(
                    `/reports/${userId}/total_client_cash_balances`
                );
                setTotalCashBalance(balanceResponse.total_client_cash_balances);
            }
            catch (err: unknown) {
                setTotalCashBalance(0);
            }
        } 
        catch (err: unknown) {
            setError(err instanceof Error ? err.message : "Could not assign client");
        }
    };

    // Create function to unassign client
    const handleUnassign = async (investor_id: number) => {
        const confirmed = window.confirm(`Unassign client ${investor_id}?`);
        if (confirmed) {
            try {
                await apiFetch<void>(`/investors/${investor_id}/advisor`, { method: "DELETE" });
                setClients(prev => prev.filter(c => c.user_id !== investor_id));
            }
            catch (err: unknown) {
                setError(err instanceof Error ? err.message : "Could not unassign client");
                return;
            }
        }

        // Refresh total client amount
        try {
            const balanceResponse = await apiFetch<TotalClientCashBalances>(
                `/reports/${userId}/total_client_cash_balances`
            );
            setTotalCashBalance(balanceResponse.total_client_cash_balances);
        }
        catch (err: unknown) {
            setTotalCashBalance(0);
        }
    };

    return (
        <div className="page-content">
            <h2>Clients</h2>
            <hr/>
            {error && <span className="error">{error}</span>}
            <div id="clients-summary">
                <h3>Total Client Cash Balance:{" "}
                    {totalCashBalance !== null
                        ? totalCashBalance.toLocaleString(undefined, { style: "currency", currency: "USD" })
                        : "Loading..."}
                </h3>
            </div>
            <hr/>
            <div id="clients-table">
                <div>
                    <input
                        type="text"
                        value={username}
                        onChange={(e) => setUsername(e.target.value)}
                        placeholder="Enter Investor Username"
                    />
                    <button onClick={handleAssign}>Add</button>
                </div>
                <hr/>
                <div className="clients-table-row">
                    <h3>Username</h3>
                    <h3>User ID</h3>
                    <h3>Advisor ID</h3>
                </div>
                <hr/>
                {clients.map((client, index) => (
                    <div className="clients-table-row" key={index}>
                        <div>{client.username}</div>
                        <div>{client.user_id}</div>
                        <div>{client.advisor_id}</div>
                        <button onClick={() => handleUnassign(client.user_id)}>Unassign</button>
                    </div>
                ))}
            </div>
        </div>
    );
};