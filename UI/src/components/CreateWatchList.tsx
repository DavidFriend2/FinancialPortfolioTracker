import React from 'react';
import type { FormEvent } from "react";
import { useState } from "react";
import {AuthProvider, useAuth} from "../context/AuthContext.tsx";

export function CreateWatchList() {
    // Set the consts to store and set Watch List data
    const [list_id, setList_Id] = useState(0);
    const [owner_id, setOwner_Id] = useState(0);
    const [name, setName] = useState("");
    const [date_Added, setDate_Added] = useState("");

    const { userId } = useAuth();
    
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

        const response = await fetch("http://localhost:8000/watchlists", {
            method: "POST",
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
        <div className="CreateWatchList">
            {/* Set values and call the handleSubmit function when clicked */}
            {/* list_Id, owner_id, and date_Added may not be set by the user */}
            <form onSubmit={handleSubmit}>
                <input value={name} placeholder="Watch List Name" onChange={(e) => setName(e.target.value)} />
                <button type="submit">Create Watch List</button>
            </form>
        </div>
    );
};