// Utility function for API calls
import {handleLogout} from "./LogoutHandler.tsx";

export async function apiFetch<T>(endpoint: string, options: RequestInit = {}): Promise<T> {
    const API_BASE_URL = "http://localhost:8000"
    const token = localStorage.getItem("token")
    const response = await fetch(`${API_BASE_URL}${endpoint}`, {
        ...options,
        method: options.method ?? "GET",
        headers: {
            "Content-Type": "application/json",
            ...(token ? {Authorization: `Bearer ${token}`} : {}),
            ...(options.headers ?? {}),
        }
    });

    const responseText = await response.text();
    const responseJson = responseText ? JSON.parse(responseText) : null;

    if (response.ok) {
        return responseJson as T;
    }
    if (response.status === 401) {
        handleLogout();
    }
    throw new Error(responseJson?.detail ?? "An unknown error occurred");
}