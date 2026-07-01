import { createContext, useContext, useState, useEffect } from "react";
import { apiFetch } from "../util/ApiFetch.tsx";

type StockPriceContextType = {
    getPrice: (ticker: string) => number | null;
    fetchPrice: (ticker: string) => Promise<void>;
}

const StockPriceContext = createContext<StockPriceContextType | null>(null);

export function StockPriceProvider({ children }: { children: React.ReactNode }) {
    const [prices, setPrices] = useState<Record<string, number>>({});

    const fetchPrice = async (ticker: string) => {
        // Already fetched
        if (prices[ticker]) 
            return;
        try {
            const response = await apiFetch<{price: string}>(`/performance/stocks/${ticker}/current-price`);
            setPrices(prev => ({ ...prev, [ticker]: parseFloat(response.price) }));
        } catch (err) {
            console.log(err);
        }
    };

    const getPrice = (ticker: string) => prices[ticker] ?? null;

    return (
        <StockPriceContext.Provider value={{ getPrice, fetchPrice }}>
            {children}
        </StockPriceContext.Provider>
    );
}

export function useStockPrice() {
    const ctx = useContext(StockPriceContext);
    if (!ctx) throw new Error("useStockPrice must be used within StockPriceProvider");
    return ctx;
}