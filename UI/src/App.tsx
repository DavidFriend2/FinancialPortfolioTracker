// Root React component

import DbConnectionStatus from './components/DbConnectionStatus'
import './App.css'
import {AuthProvider} from "./context/AuthContext.tsx";
import {BrowserRouter, Route, Routes} from "react-router-dom";
import ProtectedRoute from "./routes/ProtectedRoute.tsx";
import Login from "./components/Login.tsx";
import AdminStocks from "./components/AdminStocks.tsx";
import Home from "./components/Home.tsx";
import HeaderNav from "./components/HeaderNav.tsx";
import PublicRoute from "./routes/PublicRoute.tsx";
import {CreatePortfolio} from "./components/CreatePortfolio.tsx";
import {UpdatePortfolio} from "./components/UpdatePortfolio.tsx";
import {Portfolio} from "./components/Portfolio.tsx";
import {PortfolioTransaction} from './components/PortfolioTransaction.tsx';
import {CreateWatchList} from "./components/CreateWatchList.tsx";
import {UpdateWatchList} from "./components/UpdateWatchList.tsx";
import {WatchList} from "./components/WatchList.tsx";
import {WatchListStock} from "./components/WatchListStock.tsx";
import AdminStockCreate from "./components/AdminStockCreate.tsx";
import AdminStockEdit from "./components/AdminStockEdit.tsx";
import SiteUsageLogger from "./components/SiteUsageLogger.tsx";
import AdminDashboard from "./components/AdminDashboard.tsx";
import AdminUserList from "./components/AdminUserList.tsx";
import AdminResetPassword from "./components/AdminResetPassword.tsx";
import Signup from "./components/Signup.tsx";
import AdminSignup from "./components/AdminSignup.tsx";
import {Clients} from "./components/Clients.tsx";

export default function App() {
    return (
        <AuthProvider>
            <BrowserRouter>
                <SiteUsageLogger/>
                <HeaderNav/>
                <section id="center">
                    <Routes>
                        {/* Public routes */}
                        <Route element={<PublicRoute/>}>
                            <Route path="/login" element={<Login/>}/>
                            <Route path="/db-connection" element={<DbConnectionStatus/>}/>
                            <Route path="/signup" element={<Signup/>}/>
                        </Route>

                        {/* Protected routes for any role */}
                        <Route element={<ProtectedRoute allowedRoles={["ADMIN", "INVESTOR", "ADVISOR"]}/>}>
                            <Route path="/" element={<Home/>}/>
                        </Route>

                        {/* Protected administrator routes */}
                        <Route element={<ProtectedRoute allowedRoles={["ADMIN"]}/>}>
                            <Route path="/admin/stocks" element={<AdminStocks/>}/>
                            <Route path="/admin/stocks/create" element={<AdminStockCreate/>}/>
                            <Route path="/admin/stocks/:tickerSymbol" element={<AdminStockEdit/>}/>
                            <Route path="/admin/dashboard" element={<AdminDashboard/>}/>
                            <Route path="/admin/users" element={<AdminUserList/>}/>
                            <Route path="/admin/users/:userId/reset-password" element={<AdminResetPassword/>}/>
                            <Route path="/admin/signup" element={<AdminSignup/>}/>
                        </Route>

                        {/* Protected investor and advisor routes */}
                        <Route element={<ProtectedRoute allowedRoles={["INVESTOR", "ADVISOR"]}/>}>
                            <Route path="/CreateWatchList" element={<CreateWatchList/>}/>
                            <Route path="/UpdateWatchList" element={<UpdateWatchList/>}/>
                            <Route path="/WatchList" element={<WatchList/>}/>
                            <Route path="/watchlists" element={<WatchList/>}/>
                            <Route path="/watchlists/user/:owner_id" element={<WatchList/>}/>
                            <Route path="/watchlists/:list_id" element={<UpdateWatchList/>}/>
                            <Route path="/watchlists/:list_id/stocks" element={<WatchListStock/>}/>
                            <Route path="/reports/watches-stock-summary/:ticker_symbol" element={<WatchListStock/>}/>
                            <Route path="/reports/historical-stock-price/:ticker_symbol/latest"
                                   element={<WatchListStock/>}/>
                            <Route path="/reports/watchlists/:list_id/stock-count" element={<WatchListStock/>}/>
                        </Route>

                        {/* Protected advisor routes */}
                        <Route element={<ProtectedRoute allowedRoles={["ADVISOR"]}/>}>
                            <Route path="/Clients" element={<Clients/>}/>
                        </Route>

                        {/* Protected investor routes */}
                        <Route element={<ProtectedRoute allowedRoles={["INVESTOR"]}/>}>
                            <Route path="/CreatePortfolio" element={<CreatePortfolio/>}/>
                            <Route path="/UpdatePortfolio" element={<UpdatePortfolio/>}/>
                            <Route path="/Portfolio" element={<Portfolio/>}/>
                            <Route path="/portfolios" element={<Portfolio/>}/>
                            <Route path="/portfolios/investor/:owner_id" element={<Portfolio/>}/>
                            <Route path="/portfolios/:portfolio_id" element={<UpdatePortfolio/>}/>
                            <Route path="/transactions/portfolio/:portfolio_id" element={<PortfolioTransaction/>}/>
                            <Route path="/reports/historical-stock-price/:ticker_symbol/latest"
                                   element={<PortfolioTransaction/>}/>
                        </Route>
                    </Routes>
                </section>
            </BrowserRouter>
        </AuthProvider>
    );
}
