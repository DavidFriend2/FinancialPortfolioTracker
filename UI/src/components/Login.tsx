// Login component

import {useLocation, useNavigate} from "react-router-dom";
import {useAuth, type UserRole} from "../context/AuthContext.tsx";
import {useState} from "react";
import {apiFetch} from "../util/ApiFetch.tsx";
import "./Login.css";
import * as React from "react";
import {createUsageLog} from "./SiteUsageLogger.tsx";

// Define a location state type for redirecting after login
type LocationState = {
    from?: {
        pathname: string
    }
};

// Define a type for a successful login response
type LoginResponse = {
    user_id: string,
    username: string,
    role: UserRole,
    token: string,
};

export default function Login() {
    // Add username, password, and login error hooks
    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");
    const [error, setError] = useState("");

    // Add login, navigate, and location hooks
    const {login} = useAuth();
    const navigate = useNavigate();
    const location = useLocation();

    // Get the redirect path after successful login
    const state = location.state as LocationState;
    const from = state?.from?.pathname || "/";

    // Login handler
    const handleLogin = async (e: React.SubmitEvent<HTMLFormElement>) => {
        e.preventDefault();
        try {
            const response = await apiFetch<LoginResponse>("/login", {
                method: "POST",
                body: JSON.stringify({username, password})
            });
            login(response.user_id, response.username, response.role, response.token);
            await createUsageLog("LOGIN", response.user_id);
            await createUsageLog("SESSION_START", response.user_id)
            navigate(from, {replace: true});
        } catch (err: unknown) {
            setError(err instanceof Error ? err.message : "Invalid username or password");
        }
    }

    return (
        <div>
            <h1>Financial Portfolio Tracker</h1>
            <h2>Log In</h2>
            <form id="login-form" onSubmit={(e) => handleLogin(e)}>
                <label htmlFor="username">Username</label>
                <input
                    id="username"
                    type="text"
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                    placeholder="Enter Username"
                    required
                />
                <label htmlFor="password">Password</label>
                <input
                    id="password"
                    type="password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    placeholder="Enter Password"
                    required
                />
                {error && <span className="error">{error}</span>}
                <div>
                    <button type="button" onClick={() => navigate("/signup")}>Sign Up</button>
                    <button type="submit">Log In</button>
                </div>
            </form>
        </div>
    );
};