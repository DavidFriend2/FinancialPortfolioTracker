import React from 'react';
import type { FormEvent } from "react";
import {apiFetch} from "../util/ApiFetch.tsx";
import { useState } from "react";
import {useNavigate} from "react-router-dom";
import {useAuth} from "../context/AuthContext.tsx";

export function CreateWatchList() {
    // Set the consts to store and set Watch List data
    const [list_id, setList_Id] = useState(0);
    const [owner_id, setOwner_Id] = useState(0);
    const [name, setName] = useState("");
    const [date_Added, setDate_Added] = useState("");
    const [error, setError] = useState("");

    const { userId } = useAuth();

    const navigate = useNavigate();
    
    // Submit handler
    const handleCreate = async (e: React.SubmitEvent<HTMLFormElement>) => {
        e.preventDefault();
        try {
            await apiFetch<void>("/watchlists", {
                method: "POST",
                body: JSON.stringify({
                    owner_id: Number(userId),
                    name: name,
                })
            });
            navigate("/watchlists");
        } 
        catch (e: unknown) {
            setError(e instanceof Error ? e.message : "Could not add watch list");
        }
    }

    return (
        <div className="page-content">
            <h2>Create Watch List</h2>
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
                {error && <span className="error">{error}</span>}
                <button
                    type="button"
                    id="cancel"
                    onClick={() => navigate("/watchlists")}
                >
                    Cancel
                </button>
                <button type="submit">Create</button>
            </form>
        </div>
    );
};