// Admin user list component

import {useEffect, useState} from "react";
import {apiFetch} from "../util/ApiFetch.tsx";
import {useNavigate} from "react-router-dom";
import {useAuth, type UserRole} from "../context/AuthContext.tsx";
import "./AdminUserList.css";

export type User = {
    user_id: number,
    username: string,
    email: string,
    user_type: UserRole
};

export default function AdminUserList() {
    const [users, setUsers] = useState<User[]>([]);
    const [error, setError] = useState("");

    const navigate = useNavigate();
    const {userId} = useAuth();

    // Load the list of users from the API
    useEffect(() => {
        async function loadUsers() {
            try {
                const usersResp = await apiFetch<User[]>("/users");
                setUsers(usersResp);
                if (usersResp.length == 0) {
                    setError("No users found");
                }
            } catch (err: unknown) {
                setError(err instanceof Error ? err.message : "Could not load users");
            }
        }

        loadUsers();
    }, []);

    // Delete handler
    const handleDelete = async (user: User) => {
        const is_current_user = user.user_id === parseInt(userId ?? "0");
        const confirm_message = is_current_user ? "Cannot delete current user" : `Delete user ${user.username}?`;
        const confirmed = window.confirm(confirm_message);
        if (confirmed && !is_current_user) {
            await apiFetch<void>(`/users/${user.user_id}`, {method: "DELETE"});
            setUsers(prev => prev.filter(s => s.user_id !== user.user_id));
        }
    };

    return (
        <div className="page-content">
            <h2>Users</h2>
            {error && <span className="error">{error}</span>}
            {users.length > 0 &&
                <div id="user-table">
                    <div className="table-row">
                        <h3>Username</h3>
                        <h3>Email</h3>
                        <h3>Role</h3>
                        <button
                            id="register-admin"
                            onClick={() => navigate("/admin/signup")}
                        >
                            Register Administrator
                        </button>
                    </div>
                    <hr/>
                    {users.map((user, index) => (
                        <div className="table-row" key={index}>
                            <div>{user.username}</div>
                            <div>{user.email}</div>
                            <div>{getRoleDisplay(user.user_type)}</div>
                            <button onClick={
                                () => navigate(`/admin/users/${user.user_id}/reset-password`)
                            }>
                                Reset Password
                            </button>
                            <button onClick={() => handleDelete(user)}>Delete</button>
                        </div>
                    ))}
                </div>
            }
        </div>
    );
};

function getRoleDisplay(role: UserRole) {
    switch (role) {
        case "ADMIN":
            return "Administrator";
        case "INVESTOR":
            return "Investor";
        default:
            return "Financial Advisor";
    }
}