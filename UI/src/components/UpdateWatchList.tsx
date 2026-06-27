import React from 'react';
import type { FormEvent } from "react";
import {apiFetch} from "../util/ApiFetch.tsx";
import { useState, useEffect } from "react";
import {useNavigate, useParams} from "react-router-dom";
import {useAuth} from "../context/AuthContext.tsx";
import type {WatchList} from "./WatchList.tsx";

export function UpdateWatchList() {
    // Set the consts to store and set Watch List data
    const {list_id} = useParams();
    const [owner_id, setOwner_Id] = useState(0);
    const [name, setName] = useState("");
    const [date_Added, setDate_Added] = useState("");

    const { userId } = useAuth();
    const navigate = useNavigate();

    // Set error const
    const [error, setError] = useState("");

    // Load the current watch list details into the form
    useEffect(() => {
        if (!list_id) {
            return;
        }

        async function loadWatchList() {
            try {
                const watchList = await apiFetch<WatchList>(`/watchlists/${list_id}`);
                setName(watchList.name)
                setOwner_Id(watchList.owner_id);
                setDate_Added(watchList.date_added);
            } 
            catch (err: unknown) {
                setError(err instanceof Error ? err.message : "Could not edit watch list");
            }
        }

        loadWatchList();
    }, [list_id]);

    // Submit handler
    const handleEdit = async (e: React.SubmitEvent<HTMLFormElement>) => {
        e.preventDefault();
        try {
            await apiFetch<void>(`/watchlists/${list_id}`, {
                method: "PATCH",
                body: JSON.stringify({
                    name: name,
                })
            });
            navigate("/watchlist");
        } catch (err: unknown) {
            setError(err instanceof Error ? err.message : "Could not edit watch list");
        }
    }

    return (
        <div className="page-content">
            <h2>Edit Watch List</h2>
            <form onSubmit={(e) => handleEdit(e)}>
                <div>List ID</div>
                <div>{list_id}</div>
                <div>Owner ID</div>
                <div>{owner_id}</div>
                <label htmlFor="name">Name</label>
                <input
                    id="name"
                    type="text"
                    value={name}
                    onChange={(e) => setName(e.target.value)}
                    placeholder="Enter Name"
                    required
                />
                <div>Date Added</div>
                <div>{date_Added}</div>
                <button type="submit">Save</button>
                <button type="button" onClick={() => navigate(`/watchlists/${list_id}/stocks`)}>View Stocks</button>
                {error && <span className="error">{error}</span>}
                <button
                    type="button"
                    id="cancel"
                    onClick={() => navigate("/watchlist")}
                >
                    Cancel
                </button>
            </form>
        </div>
    );
};