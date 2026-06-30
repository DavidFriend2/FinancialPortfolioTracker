// Admin dashboard component

import {useEffect, useState} from "react";
import {apiFetch} from "../util/ApiFetch.tsx";
import "./AdminDashboard.css";

type SiteUsageMetrics = {
    start_date: string,
    end_date: string,
    login_count: number,
    page_visit_count: number,
    session_start_count: number
};

type AccountMetrics = {
    admin_count: number,
    investor_count: number,
    advisor_count: number
};

export default function AdminDashboard() {
    const [siteUsageMetrics, setSiteUsageMetrics] = useState<SiteUsageMetrics | null>(null);
    const [accountMetrics, setAccountMetrics] = useState<AccountMetrics | null>(null);
    const [error, setError] = useState("");

    // Load the dashboard metrics from the API
    useEffect(() => {
        async function loadDashboardMetrics() {
            try {
                const siteUsageResp = await apiFetch<SiteUsageMetrics>("/reports/site-usage-summary");
                if (!siteUsageResp) {
                    setError("Could not load site usage metrics");
                }
                setSiteUsageMetrics(siteUsageResp);
                const accountMetricsResp = await apiFetch<AccountMetrics>("/reports/account-metrics");
                if (!accountMetricsResp) {
                    setError("Could not load account metrics");
                }
                setAccountMetrics(accountMetricsResp);
            } catch (err: unknown) {
                setError(err instanceof Error ? err.message : "Could not load dashboard metrics");
            }
        }

        loadDashboardMetrics();
    }, []);

    console.log(accountMetrics);

    return (
        <div className="page-content">
            {error && <span className="error">{error}</span>}
            {siteUsageMetrics && accountMetrics &&
                <div id="dashboard-metrics">
                    <h2>Site Usage Metrics</h2>
                    <span>
                        {siteUsageMetrics.start_date.replace(/-/g, '/') + " "}
                        -
                        {" " + siteUsageMetrics.end_date.replace(/-/g, '/') }
                    </span>
                    <div>
                        <h3>Logins</h3>
                        <h3>Page Visits</h3>
                        <h3>Session Starts</h3>
                        <span>{siteUsageMetrics.login_count}</span>
                        <span>{siteUsageMetrics.page_visit_count}</span>
                        <span>{siteUsageMetrics.session_start_count}</span>
                    </div>
                    <hr/>
                    <h2>Account Metrics</h2>
                    <div>
                        <h3>Investors</h3>
                        <h3>Financial Advisors</h3>
                        <h3>Administrators</h3>
                        <span>{accountMetrics.investor_count}</span>
                        <span>{accountMetrics.advisor_count}</span>
                        <span>{accountMetrics.admin_count}</span>
                    </div>
                </div>
            }
        </div>
    );
};