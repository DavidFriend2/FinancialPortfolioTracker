// Utility function for API calls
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
    const responseJson = await response.json();
    if (response.ok) {
        return responseJson;
    } else {
        throw new Error(responseJson.detail ?? "An uknown error occurred");
    }
}