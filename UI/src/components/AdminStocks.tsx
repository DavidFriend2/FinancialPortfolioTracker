// Admin stock list component

import {useEffect, useState} from "react";
import {apiFetch} from "../util/ApiFetch.tsx";
import "./AdminStocks.css";
import {useNavigate} from "react-router-dom";

export type Stock = {
    ticker_symbol: string,
    company_name: string,
    exchange: string,
    updated_by: string
}

export default function AdminStocks() {
    const [stocks, setStocks] = useState<Stock[]>([]);
    const [error, setError] = useState("");

    const navigate = useNavigate();

    // Load the list of stocks from the API
    useEffect(() => {
        async function loadStocks() {
            try {
                const stocksResp = await apiFetch<Stock[]>("/stocks");
                setStocks(stocksResp);
                if (stocksResp.length == 0) {
                    setError("No stocks found");
                }
            } catch (err: unknown) {
                setError(err instanceof Error ? err.message : "Could not load stocks");
            }
        }

        loadStocks();
    }, [stocks]);

    // Delete handler
    const handleDelete = async (tickerSymbol: string) => {
        const confirmed = window.confirm(`Delete stock ${tickerSymbol}?`);
        if (confirmed) {
            await apiFetch<void>(`/stocks/${tickerSymbol}`, {method: "DELETE"});
            setStocks(prev => prev.filter(s => s.ticker_symbol !== tickerSymbol));
        }
    };

    return (
        <div className="page-content">
            <h2>Stocks</h2>
            {error && <span className="error">{error}</span>}
            {stocks.length > 0 &&
                <div id="stock-table">
                    <div className="table-row">
                        <h3>Ticker symbol</h3>
                        <h3>Company Name</h3>
                        <h3>Exchange</h3>
                        <h3>Last Updated By</h3>
                        <button
                            id="create-stock"
                            onClick={() => navigate("/admin/stocks/create")}
                        >
                            Add
                        </button>
                    </div>
                    <hr/>
                    {stocks.map((stock, index) => (
                        <div className="table-row" key={index}>
                            <div>{stock.ticker_symbol}</div>
                            <div>{stock.company_name}</div>
                            <div>{stock.exchange}</div>
                            <div>{stock.updated_by}</div>
                            <button onClick={
                                () => navigate(`/admin/stocks/${stock.ticker_symbol}`)
                            }>
                                Edit
                            </button>
                            <button onClick={() => handleDelete(stock.ticker_symbol)}>Delete</button>
                        </div>
                    ))}
                </div>
            }
        </div>
    );
};