// Route component that prevents unauthenticated access to other pages

import {Navigate, Outlet, useLocation} from "react-router-dom";
import {useAuth} from "../context/AuthContext.tsx";

export default function ProtectedRoute() {
    const {token} = useAuth();
    const location = useLocation();
    if (token) {
        return <Outlet/>;
    }
    return <Navigate to="/login" replace state={{from: location}}/>;
}