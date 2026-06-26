// Header navigation bar for authenticated users

import {useAuth} from "../context/AuthContext.tsx";
import {Link} from "react-router-dom";
import "./HeaderNav.css";

export default function HeaderNav() {
    const {role, logout} = useAuth();

    let navItems: { display: string, path: string }[];
    if (role === "ADMIN") {
        navItems = [
            {display: "Stocks", path: "/admin/stocks"},
            { display: "Create Watch List", path: "/CreateWatchList" },
            { display: "Edit Watch List", path: "/UpdateWatchList" },
            { display: "Delete Watch List", path: "/DeleteWatchList" },
        ];
    } 
    else if (role == "ADVISOR") {
        navItems = [
            { display: "Create Watch List", path: "/CreateWatchList" },
            { display: "Edit Watch List", path: "/UpdateWatchList" },
            { display: "Delete Watch List", path: "/DeleteWatchList" },
        ];
    }
    else if (role == "INVESTOR") {
        navItems = [
            { display: "Create Portfolio", path: "/CreatePortfolio" },
            { display: "Edit Portfolio", path: "/UpdatePortfolio" },
            { display: "Delete Portfolio", path: "/DeletePortfolio" },
            { display: "Create Watch List", path: "/CreateWatchList" },
            { display: "Edit Watch List", path: "/UpdateWatchList" },
            { display: "Delete Watch List", path: "/DeleteWatchList" },
        ];
    }
    else {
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