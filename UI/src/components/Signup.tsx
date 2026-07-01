// Sign up form component

import {useState} from "react";
import * as React from "react";
import {useNavigate} from "react-router-dom";
import "./Signup.css";
import {apiFetch} from "../util/ApiFetch.tsx";
import type {UserRole} from "../context/AuthContext.tsx";

export default function Signup() {
    const [role, setRole] = useState<UserRole>("INVESTOR");
    const [username, setUsername] = useState("");
    const [email, setEmail] = useState("");
    const [licenseNo, setLicenseNo] = useState<number | null>(null);
    const [password, setPassword] = useState("");
    const [confirmPassword, setConfirmPassword] = useState("");
    const [error, setError] = useState("");

    const navigate = useNavigate();

    const handleLicenseNoChange = (e: React.ChangeEvent<HTMLInputElement, HTMLInputElement>) => {
        const licenseNoVal = parseInt(
            e.target.value.replace(/\D/g, "").slice(0, 10)
        );
        if (Number.isInteger(licenseNoVal)) {
            setLicenseNo(licenseNoVal);
        }
    }

    const handleSignup = async (e: React.SubmitEvent<HTMLFormElement>) => {
        e.preventDefault();
        if (password !== confirmPassword) {
            setError("Passwords do not match");
            return;
        }
        try {
            let endpoint;
            let requestBody;
            if (role === "INVESTOR") {
                endpoint = "/investors";
                requestBody = {username, email, password};
            } else {
                endpoint = "/financial-advisors";
                requestBody = {username, email, password, license_no: licenseNo};
            }
            await apiFetch<void>(endpoint, {method: "POST", body: JSON.stringify(requestBody)});
            alert("Signup complete. Please login to continue");
            navigate("/login");
        } catch (err: unknown) {
            setError(err instanceof Error ? err.message : "Could not sign up");
        }
    };

    return (
        <div>
            <h1>Financial Portfolio Tracker</h1>
            <h2>Sign Up</h2>
            <form id="signup-form" onSubmit={(e) => handleSignup(e)}>
                <div id="investor-container">
                    <input
                        id="investor"
                        type="radio"
                        name="role"
                        value="INVESTOR"
                        onChange={(e) => setRole(e.target.value as UserRole)}
                        checked={role == "INVESTOR"}
                    />
                    <label htmlFor="investor">Investor</label>
                </div>
                <div id="advisor-container">
                    <input
                        id="advisor"
                        type="radio"
                        name="role"
                        value="ADVISOR"
                        onChange={(e) => setRole(e.target.value as UserRole)}
                        checked={role == "ADVISOR"}
                    />
                    <label htmlFor="advisor">Financial Advisor</label>
                </div>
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
                {role === "ADVISOR" &&
                    <>
                        <label htmlFor="license-no">License #</label>
                        <input
                            id="license-no"
                            type="text"
                            minLength={10}
                            maxLength={10}
                            pattern="[0-9]*"
                            value={licenseNo ?? ""}
                            placeholder="Enter License #"
                            onChange={(e) => handleLicenseNoChange(e)}
                            required
                        />
                    </>
                }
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
                    <button type="button" onClick={() => navigate("/login")}>Cancel</button>
                    <button type="submit">Sign Up</button>
                </div>
            </form>
        </div>
    );
};