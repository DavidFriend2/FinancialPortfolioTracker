// Authentication context component

import {createContext, type ReactNode, useContext, useEffect, useState} from "react";

export type UserRole = "ADMIN" | "INVESTOR" | "ADVISOR"

// Define the authentication context
type AuthContextType = {
    userId: string | null,
    username: string | null,
    role: UserRole | null,
    token: string | null,
    login: (userId: string, username: string, role: UserRole, token: string) => void,
    logout: () => void
}
const AuthContext = createContext<AuthContextType | undefined>(undefined);

// Define the context provider
type AuthProviderProps = {
    children: ReactNode
};

export function AuthProvider({children}: AuthProviderProps) {
    // Add hooks for the authenticated user details
    const [userId, setUserId] = useState<string | null>(null);
    const [username, setUsername] = useState<string | null>(null);
    const [role, setRole] = useState<UserRole | null>(null);
    const [token, setToken] = useState<string | null>(null);

    // Syncs authenticated user details with local storage
    useEffect(() => {
        const savedUserId: string | null = localStorage.getItem("userId");
        if (savedUserId) {
            setUserId(savedUserId);
        }
        const savedUsername: string | null = localStorage.getItem("username");
        if (savedUsername) {
            setUsername(savedUsername);
        }
        const savedRole: UserRole | null = localStorage.getItem("role") as UserRole;
        if (savedRole) {
            setRole(savedRole);
        }
        const savedToken: string | null = localStorage.getItem("token");
        if (savedToken) {
            setToken(savedToken);
        }
    }, []);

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

    return (
        <AuthContext.Provider value={{userId, username, role, token, login, logout}}>{children}</AuthContext.Provider>
    );
}

// Define a custom hook for the authentication context
export function useAuth() {
    const context = useContext(AuthContext);
    if (!context) {
        throw new Error('AuthContext not found')
    }
    return context;
}