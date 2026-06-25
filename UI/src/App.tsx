// Root React component

import DbConnectionStatus from './components/DbConnectionStatus'
import './App.css'
import {AuthProvider} from "./context/AuthContext.tsx";
import {BrowserRouter, Route, Routes} from "react-router-dom";
import ProtectedRoute from "./routes/ProtectedRoute.tsx";
import Login from "./components/Login.tsx";

export default function App() {
    return (
        <section id="center">
            <AuthProvider>
                <BrowserRouter>
                    <Routes>
                        {/* Public route */}
                        <Route path="/login" element={<Login/>}/>

                        {/* Protected routes */}
                        <Route element={<ProtectedRoute/>}>
                            <Route path="/" element={<DbConnectionStatus/>}/>
                        </Route>
                    </Routes>
                </BrowserRouter>
            </AuthProvider>
        </section>
    );
}
