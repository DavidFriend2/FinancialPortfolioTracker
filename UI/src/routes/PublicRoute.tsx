// Route component that prevents authenticated users from accessing public pages (i.e. login)

import {useAuth} from "../context/AuthContext.tsx";
import {Navigate, Outlet} from "react-router-dom";

export default function PublicRoute() {
    const {token} = useAuth();
    return token ? <Navigate to="/" replace/> : <Outlet/>;
};