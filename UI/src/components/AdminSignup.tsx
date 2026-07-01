// Administrator sign up component

import {useState} from "react";
import {useNavigate} from "react-router-dom";
import * as React from "react";
import {apiFetch} from "../util/ApiFetch.tsx";
import "./AdminSignup.css";

export default function AdminSignup() {
    const [username, setUsername] = useState("");
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [confirmPassword, setConfirmPassword] = useState("");
    const [error, setError] = useState("");

    const navigate = useNavigate();

    const handleSignup = async (e: React.SubmitEvent<HTMLFormElement>) => {
        e.preventDefault();
        if (password !== confirmPassword) {
            setError("Passwords do not match");
            return;
        }
        try {
            await apiFetch<void>("/users/admins", {
                method: "POST",
                body: JSON.stringify({username, email, password})
            });
            navigate("/admin/users");
        } catch (err: unknown) {
            setError(err instanceof Error ? err.message : "Could not sign up");
        }
    };

    return (
        <div className="page-content">
            <h2>Administrator Sign Up</h2>
            <form id="admin-signup-form" onSubmit={(e) => handleSignup(e)}>
                <label htmlFor="username">Username</label>
                <input
                    id="username"
                    type="text"
                    placeholder="Enter Username"
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                    required
                />
                <label htmlFor="email">Email</label>
                <input
                    id="email"
                    type="email"
                    placeholder="Enter Email"
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    required
                />
                <label htmlFor="password">Password</label>
                <input
                    id="password"
                    type="password"
                    placeholder="Enter Password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    required
                />
                <label htmlFor="confirm-password">Confirm Password</label>
                <input
                    id="password"
                    type="password"
                    placeholder="Confirm Password"
                    value={confirmPassword}
                    onChange={(e) => setConfirmPassword(e.target.value)}
                    required
                />
                {error && <span className="error">{error}</span>}
                <div id="btn-container">
                    <button type="button" onClick={() => navigate("/admin/users")}>Cancel</button>
                    <button type="submit">Sign Up</button>
                </div>
            </form>
        </div>
    );
};