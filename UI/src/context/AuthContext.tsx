// Authentication context component

import {createContext, type ReactNode, useContext, useEffect, useState} from "react";
import {setLogoutHandler} from "../util/LogoutHandler.tsx";

export type UserRole = "ADMIN" | "INVESTOR" | "ADVISOR";

// Define the authentication context
type AuthContextType = {
    userId: string | null,
    username: string | null,
    role: UserRole | null,
    token: string | null,
    login: (userId: string, username: string, role: UserRole, token: string) => void,
    logout: () => void
};
const AuthContext = createContext<AuthContextType | undefined>(undefined);

// Define the context provider props
type AuthProviderProps = {
    children: ReactNode
};

export function AuthProvider({children}: AuthProviderProps) {
    // Add hooks for the authenticated user details
    const [userId, setUserId] = useState<string | null>(() => localStorage.getItem("userId"));
    const [username, setUsername] = useState<string | null>(() => localStorage.getItem("username"));
    const [role, setRole] = useState<UserRole | null>(() => localStorage.getItem("role") as UserRole);
    const [token, setToken] = useState<string | null>(() => localStorage.getItem("token"));

    // Define login and logout functions
    const login = (
        userId: string, username: string, role: UserRole, token: string
    ) => {
        localStorage.setItem("userId", userId);
        setUserId(userId);
        localStorage.setItem("username", username);
        setUsername(username);
        localStorage.setItem("role", role);
        setRole(role);
        localStorage.setItem("token", token);
        setToken(token);
    };

    const logout = () => {
        localStorage.removeItem("userId");
        setUserId(null);
        localStorage.removeItem("username");
        setUsername(null);
        localStorage.removeItem("role");
        setRole(null);
        localStorage.removeItem("token");
        setToken(null);
    }

    useEffect(() => {
        setLogoutHandler(logout);
    }, [logout]);

    return (
        <AuthContext.Provider value={{userId, username, role, token, login, logout}}>{children}</AuthContext.Provider>
    );
}

// Define a custom hook for the authentication context
export function useAuth() {
    const context = useContext(AuthContext);
    if (!context) {
        throw new Error('AuthContext not found');
    }
    return context;
}