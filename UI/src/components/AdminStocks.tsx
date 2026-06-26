import {useEffect, useState} from "react";
import {apiFetch} from "../util/ApiFetch.tsx";

type Stock = {
    ticker_symbol: string,
    company_name: string,
    exchange: string,
    updated_by: string
}

export default function AdminStocks() {
    const [stocks, setStocks] = useState<Stock[]>([]);
    const [error, setError] = useState("");

    useEffect(() => {
        async function loadStocks() {
            try {
                const stocksResp = await apiFetch<Stock[]>("/stocks");
                setStocks(stocksResp);
                if (stocksResp.length == 0) {
                    setError("Could not load stocks")
                }
            } catch {
                setError("Could not load stocks")
            }
        }
        loadStocks();
    }, []);

    // TODO: populate stocks and add management functionality

    console.log(stocks);
    console.log(error);

    return (
        <div className="page-content">
            <h2>Stocks</h2>
        </div>
    );
};