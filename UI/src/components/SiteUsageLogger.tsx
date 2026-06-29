// Component for logging site usage actions in the database

import {useLocation} from "react-router-dom";
import {useEffect} from "react";
import {apiFetch} from "../util/ApiFetch.tsx";
import {useAuth} from "../context/AuthContext.tsx";

export type SiteUsageLogType = "LOGIN" | "PAGE_VISIT" | "SESSION_START";

export default function SiteUsageLogger() {
    const location = useLocation();
    const {userId} = useAuth();

    useEffect(() => {
        createUsageLog("PAGE_VISIT", userId);
    }, [location.pathname]);

    return null;
};

export async function createUsageLog(type: SiteUsageLogType, userId: string | null) {
    if (userId) {
        await apiFetch<void>("/site-usage-logs", {
            method: "POST",
            body: JSON.stringify({
                log_type: type,
                user_id: userId
            })
        });
    }
}