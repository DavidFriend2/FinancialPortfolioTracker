// Header navigation bar for authenticated users

import {useAuth} from "../context/AuthContext.tsx";
import {Link} from "react-router-dom";
import "./HeaderNav.css";

export default function HeaderNav() {
    const {role, logout} = useAuth();

    let navItems: { display: string, path: string }[];
    switch (role) {
        case "ADMIN":
            navItems = [
                {display: "Dashboard", path: "/admin/dashboard"},
                {display: "Stocks", path: "/admin/stocks"},
                {display: "Users", path: "/admin/users"}
            ];
            break;
        case "INVESTOR":
            navItems = [
                {display: "Portfolio", path: "/Portfolio"},
                {display: "Watch List", path: "/WatchList"}
            ];
            break;
        case "ADVISOR":
            navItems = [
                {display: "Watch List", path: "/WatchList"},
                {display: "Clients", path: "/Clients"}
            ];
            break;
        default:
            return (<></>);
    }

    return (
        <header>
            <h1>Financial Portfolio Tracker</h1>
            <div>
                {navItems.map(({display, path}, index) => (
                    <Link key={index} to={path}>{display}</Link>
                ))}
                <Link id="logout" to="/login" onClick={logout}>Log Out</Link>
            </div>
        </header>
    );
};