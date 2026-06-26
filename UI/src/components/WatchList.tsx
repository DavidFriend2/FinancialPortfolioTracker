import React from 'react';
import type { FormEvent } from "react";
import { useState, useEffect } from "react";
import {useAuth} from "../context/AuthContext.tsx";
import {useNavigate} from "react-router-dom";
import {apiFetch} from "../util/ApiFetch.tsx";

// Create the WatchList Type
export type WatchList = {
    list_id: number,
    owner_id: number,
    name: string,
    date_Added: string,
}

export function WatchList() {
    // Set user from authentication
    const { userId } = useAuth();

    // Allow for navigation
    const navigate = useNavigate();

    // Set WatchList consts
    const [watchLists, setWatchLists] = useState<WatchList[]>([]);
    const [error, setError] = useState("");

    // Load the list of Watch Lists from the API
    useEffect(() => {
        async function loadWatchLists() {
            try {
                const watchListResponse = await apiFetch<WatchList[]>("/watchlists");
                // Ensure the user can only see their own watch lists
                const filtered = watchListResponse.filter(w => w.owner_id === Number(userId));
                setWatchLists(filtered);
                if (filtered.length === 0) {
                    setError("No watch lists found");
                }
            } 
            catch (err: unknown) {
                setError(err instanceof Error ? err.message : "Could not load watch lists");
            }
        }

        loadWatchLists();
    }, [userId]);

    // Create function to delete the Watch List
    const handleDelete = async (list_id: number) => {
        const confirmed = window.confirm(`Delete watch list ${list_id}?`);
        if (confirmed) {
            await apiFetch<void>(`/watchlists/${list_id}`, {method: "DELETE"});
                
            const watchListResponse = await apiFetch<WatchList[]>("/watchlists");
            const filtered = watchListResponse.filter(w => w.owner_id === Number(userId));
            setWatchLists(filtered);
            if (filtered.length === 0) {
                setError("No watch lists found");
            }
        }
    };  

    return (
        <div className="page-content">
            <h2>Watch Lists</h2>
            {error && <span className="error">{error}</span>}
            {
                <div id="watchLists-table">
                    <div className="table-row">
                        <h3>List ID</h3>
                        <h3>Owner ID</h3>
                        <h3>Name</h3>
                        <h3>Date Added</h3>
                        <button
                            id="create-watch-list"
                            onClick={() => navigate("../CreateWatchlist")}
                        >
                            Add
                        </button>
                    </div>
                    <hr/>
                    {watchLists.map((watchLists, index) => (
                        <div className="table-row" key={index}>
                            <div>{watchLists.list_id}</div>
                            <div>{watchLists.owner_id}</div>
                            <div>{watchLists.name}</div>
                            <div>{watchLists.date_added}</div>
                            <button onClick={
                                () => navigate(`/watchlists/${watchLists.list_id}`)
                            }>
                                Edit
                            </button>
                            <button onClick={() => handleDelete(watchLists.list_id)}>Delete</button>
                        </div>
                    ))}
                </div>
            }
        </div>
    );
};