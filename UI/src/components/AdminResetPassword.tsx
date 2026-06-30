import {useState} from "react";
import * as React from "react";
import {useNavigate, useParams} from "react-router-dom";
import {apiFetch} from "../util/ApiFetch.tsx";

export default function AdminResetPassword() {
    const {userId} = useParams();
    const [newPassword, setNewPassword] = useState("");
    const [confirmPassword, setConfirmPassword] = useState("");
    const [error, setError] = useState("");
    const navigate = useNavigate();

    const handleResetPassword = async (e: React.SubmitEvent<HTMLFormElement>) => {
        e.preventDefault();

        if (newPassword !== confirmPassword) {
            setError("Passwords do not match");
            return;
        }

        try {
            await apiFetch<void>(`/users/${userId}/reset-password`, {
                method: "POST",
                body: JSON.stringify({new_password: newPassword})
            });
            navigate("/admin/users");
        } catch (err: unknown) {
            setError(err instanceof Error ? err.message : "Could not reset password");
        }
    };

    return (
        <div className="page-content">
            <h2>Reset Password</h2>
            <form onSubmit={(e) => handleResetPassword(e)}>
                <label htmlFor="new-password">New Password</label>
                <input
                    id="new-password"
                    type="password"
                    onChange={(e) => setNewPassword(e.target.value)}
                    placeholder="Enter Password"
                    required
                />
                <label htmlFor="confirm-password">Confirm Password</label>
                <input
                    id="confirm-password"
                    type="password"
                    onChange={(e) => setConfirmPassword(e.target.value)}
                    placeholder="Enter Password"
                    required
                />
                {error && <span className="error">{error}</span>}
                <button type="button" id="cancel" onClick={() => navigate("/admin/users")}>Cancel</button>
                <button type="submit">Save</button>
            </form>
        </div>
    );
};