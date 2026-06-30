// Generic component for an authenticated user's home page

import {useAuth} from "../context/AuthContext.tsx";
import {Navigate} from "react-router-dom";

export default function Home() {
    // Redirect to the user home page based on the authenticated user role
    const {role} = useAuth();
    if (role === "ADMIN") {
        return <Navigate to="/admin/dashboard" replace/>;
    } else {
        return <Navigate to="/CreateWatchlist" replace/>;
    }
};