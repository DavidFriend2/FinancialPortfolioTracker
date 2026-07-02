// Admin dashboard component

import {useEffect, useState} from "react";
import {apiFetch} from "../util/ApiFetch.tsx";
import "./AdminDashboard.css";

type SiteUsageMetrics = {
    start_date: string,
    end_date: string,
    login_daily_avg: number,
    page_visit_daily_avg: number,
    session_start_daily_avg: number
};

type AccountMetrics = {
    admin_count: number,
    investor_count: number,
    advisor_count: number
};

type TransactionSummary = {
    start_date: string,
    end_date: string,
    buy_total: number,
    sell_total: number
};

export default function AdminDashboard() {
    const [siteUsageMetrics, setSiteUsageMetrics] = useState<SiteUsageMetrics | null>(null);
    const [accountMetrics, setAccountMetrics] = useState<AccountMetrics | null>(null);
    const [transactionSummary, setTransactionSummary] = useState<TransactionSummary | null>(null);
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
                const transactionSummaryResp = await apiFetch<TransactionSummary>("/reports/transaction-totals-summary");
                if (!transactionSummaryResp) {
                    setError("Could not load transaction summary");
                }
                setTransactionSummary(transactionSummaryResp);
            } catch (err: unknown) {
                setError(err instanceof Error ? err.message : "Could not load dashboard metrics");
            }
        }

        loadDashboardMetrics();
    }, []);

    return (
        <div className="page-content">
            {error && <span className="error">{error}</span>}
            {siteUsageMetrics && accountMetrics && transactionSummary &&
                <div id="dashboard-metrics">
                    <h2>Site Usage Metrics</h2>
                    <span>
                        {siteUsageMetrics.start_date.replace(/-/g, '/') + " "}
                        -
                        {" " + siteUsageMetrics.end_date.replace(/-/g, '/')}
                    </span>
                    <div>
                        <h3>Avg. Logins</h3>
                        <h3>Avg. Page Visits</h3>
                        <h3>Avg. Session Starts</h3>
                        <span>{siteUsageMetrics.login_daily_avg.toLocaleString() + "/day"}</span>
                        <span>{siteUsageMetrics.page_visit_daily_avg.toLocaleString() + "/day"}</span>
                        <span>{siteUsageMetrics.session_start_daily_avg.toLocaleString() + "/day"}</span>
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
                    <hr/>
                    <h2>Transaction Summary</h2>
                    <span>
                        {transactionSummary.start_date.replace(/-/g, '/') + " "}
                        -
                        {" " + transactionSummary.end_date.replace(/-/g, '/')}
                    </span>
                    <div id="transaction-summary">
                        <h3>Total Buys</h3>
                        <h3>Total Sells</h3>
                        <span>{"$" + transactionSummary.buy_total.toLocaleString()}</span>
                        <span>{"$" + transactionSummary.sell_total.toLocaleString()}</span>
                    </div>
                </div>
            }
        </div>
    );
};