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
import {DeletePortfolio} from "./components/DeletePortfolio.tsx";
import {CreateWatchList} from "./components/CreateWatchList.tsx";
import {UpdateWatchList} from "./components/UpdateWatchList.tsx";
import {DeleteWatchList} from "./components/DeleteWatchList.tsx";
import AdminStockCreate from "./components/AdminStockCreate.tsx";
import AdminStockEdit from "./components/AdminStockEdit.tsx";

export default function App() {
    return (
        <AuthProvider>
            <BrowserRouter>
                <HeaderNav/>
                <section id="center">
                    <Routes>
                        {/* Public routes */}
                        <Route element={<PublicRoute/>}>
                            <Route path="/login" element={<Login/>}/>
                        </Route>

                        {/* Protected routes for any role */}
                        <Route element={<ProtectedRoute allowedRoles={["ADMIN", "INVESTOR", "ADVISOR"]}/>}>
                            <Route path="/" element={<Home/>}/>
                            <Route path="/CreateWatchList" element={<CreateWatchList />} />
                            <Route path="/UpdateWatchList" element={<UpdateWatchList />} />
                            <Route path="/DeleteWatchList" element={<DeleteWatchList/>}/>
                        </Route>

                        {/* Protected administrator routes */}
                        <Route element={<ProtectedRoute allowedRoles={["ADMIN"]}/>}>
                            <Route path="/admin/stocks" element={<AdminStocks/>}/>
                            <Route path="/admin/stocks/create" element={<AdminStockCreate/>}/>
                            <Route path="/admin/stocks/:tickerSymbol" element={<AdminStockEdit/>}/>
                        </Route>

                        {/* Protected advisor/investor routes */}
                        <Route element={<ProtectedRoute allowedRoles={["ADVISOR", "INVESTOR"]}/>}>
                            <Route path="/db-connection" element={<DbConnectionStatus/>}/>
                        </Route>

                        {/* Protected investor routes */}
                        <Route element={<ProtectedRoute allowedRoles={["INVESTOR"]}/>}>
                            <Route path="/CreatePortfolio" element={<CreatePortfolio />} />
                            <Route path="/UpdatePortfolio" element={<UpdatePortfolio />} />
                            <Route path="/DeletePortfolio" element={<DeletePortfolio />} />
                        </Route>
                    </Routes>
                </section>
            </BrowserRouter>
        </AuthProvider>
    );
}
