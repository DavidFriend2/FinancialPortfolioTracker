// Route component that prevents unauthenticated access to other pages

import {Navigate, Outlet, useLocation} from "react-router-dom";
import {useAuth, type UserRole} from "../context/AuthContext.tsx";

// Define a type for the route's allow roles
type ProtectedRouteProps = {
    allowedRoles: UserRole[]
};

export default function ProtectedRoute({allowedRoles}: ProtectedRouteProps) {
    const {token, role} = useAuth();
    const location = useLocation();

    // Redirect to the login page if the user is not authenticated
    if (!token) {
        return <Navigate to="/login" replace state={{from: location}}/>;
    }

    // Redirect to the user's default home page if the requested route is not permitted
    if (allowedRoles && !allowedRoles.includes(role as UserRole)) {
        return <Navigate to="/" replace/>;
    }

    // Forward to the requested page if the user has access
    return <Outlet/>;
};