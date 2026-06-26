import React from 'react';
import type { FormEvent } from "react";
import { useState, useEffect } from "react";
import {AuthProvider, useAuth} from "../context/AuthContext.tsx";

export function DeleteWatchList() {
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

    // Set WatchList consts
    const [watchLists, setWatchLists] = useState<WatchList[]>([]);
    const [selected, setSelected] = useState<WatchList | null>(null);

    // Allow users to only view their owned WatchLists
    useEffect(() => {
        const fetchWatchLists = async () => {
            const response = await fetch(`http://localhost:8000/watchlists/user/${userId}`);
            const data: WatchList[] = await response.json();
            setWatchLists(data);
        };
        fetchWatchLists();
    }, [userId]);

    // Allow user to select a Watch List to delete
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

    // Create function to delete the Watch List
    const handleDelete = async (e: FormEvent) => {
        e.preventDefault();

        const response = await fetch(`http://localhost:8000/watchlists/${selected.list_id}`, {
            method: "DELETE",
        });

        // Reset fields
        setSelected(null);
        setWatchLists(watchLists.filter((w) => w.list_id !== selected.list_id));
    };

    return (
        <div className="DeleteWatchLists">
            {/* Call handleDelete when button is clicked */}
            <form onSubmit={handleDelete}>
                <button type="submit">Delete Watch List</button>
            </form>
        </div>
    );
};