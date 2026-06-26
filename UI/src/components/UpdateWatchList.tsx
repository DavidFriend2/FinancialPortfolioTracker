import React from 'react';
import type { FormEvent } from "react";
import { useState, useEffect } from "react";
import {AuthProvider, useAuth} from "../context/AuthContext.tsx";

export function UpdateWatchList() {
    // Set the consts to store and set Watch List data
    const [list_id, setList_Id] = useState(0);
    const [owner_id, setOwner_Id] = useState(0);
    const [name, setName] = useState("");
    const [date_Added, setDate_Added] = useState("");

    const { userId } = useAuth();

    // Create the WatchList Type
    interface WatchList {
        list_id: number,
        owner_id: number,
        name: string,
        date_Added: string,
    }

    // Set watchList consts
    const [watchLists, setWatchLists] = useState<WatchList[]>([]);
    const [selected, setSelected] = useState<WatchList | null>(null);

    // Allow users to only view their owned Watch Lists
    useEffect(() => {
        const fetchWatchLists = async () => {
            const response = await fetch(`http://localhost:8000/watchlists/user/${userId}`);
            const data: WatchList[] = await response.json();
            setWatchLists(data.filter((w) => w.owner_id == Number(userId)));
        };
        fetchWatchLists();
    }, [userId]);

    // Display current values to user
    if (!selected) {
        return (
        <div>
            <h2>Watch Lists</h2>
            {watchLists.map((w) => (
            <button key={w.list_id} onClick={() => { 
                setSelected(w); 
                setList_Id(w.list_id);
                setOwner_Id(w.owner_id); 
                setName(w.name); 
                setDate_Added(w.date_Added); 
            }}>
                {w.name}
            </button>
            ))}
        </div>
        );
    }

    // Store data as a multivalued const
    const data = {
        list_id: list_id,
        owner_id: userId,
        name: name,
        date_Added: date_Added,
    };

    // Send data to the backend
    const handleSubmit = async (e: FormEvent) => {
        e.preventDefault();

        const response = await fetch(`http://localhost:8000/watchlists/${list_id}`, {
            method: "PATCH",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data),
        });

        // Reset fields
        setList_Id(0);
        setOwner_Id(0);
        setName("");
        setDate_Added("");
    };

    return (
        <div className="UpdateWatchList">
            {/* Set values and call the handleSubmit function when clicked */}
            {/* list_id, owner_id, and date_Added may not be set by the user */}
            <form onSubmit={handleSubmit}>
                <input value={name} placeholder={selected.name} onChange={(e) => setName(e.target.value)} />
                <button type="submit">Update Watch List</button>
            </form>
        </div>
    );
};