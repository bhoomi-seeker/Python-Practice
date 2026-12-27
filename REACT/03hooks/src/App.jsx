
import { useState } from "react";
import "./App.css";
import useCurrencyInfo from "./hooks/useCurrencyConvertor.js";

function App() {
    const [amount, setAmount] = useState(1);
    const [from, setFrom] = useState("inr");
    const [to, setTo] = useState("usd");

    const { data: currencyInfo, loading, error } =
        useCurrencyInfo(from);

    const options = Object.keys(currencyInfo ?? {});
    const options = Object.keys(currencyInfo ?? {});

console.log("Currency info:", currencyInfo);
console.log("Currency options:", options);

    const convertedAmount = (
        Number(amount) * (currencyInfo[to] ?? 0)
    ).toFixed(2);

    function swapCurrencies() {
        setFrom(to);
        setTo(from);
    }

    return (
        <div className="converter">
            <h1>Currency Converter</h1>

            <div className="field">
                <label>Amount</label>
                <input
                    type="number"
                    min="0"
                    value={amount}
                    onChange={(e) => setAmount(e.target.value)}
                />
            </div>

            <div className="field">
                <label>From</label>
                <select
                    value={from}
                    onChange={(e) => setFrom(e.target.value)}
                >
                    {options.map((currency) => (
                        <option key={currency} value={currency}>
                            {currency.toUpperCase()}
                        </option>
                    ))}
                </select>
            </div>

            <button type="button" onClick={swapCurrencies}>
                Swap currencies ⇅
            </button>

            <div className="field">
                <label>To</label>
                <select
                    value={to}
                    onChange={(e) => setTo(e.target.value)}
                >
                    {options.map((currency) => (
                        <option key={currency} value={currency}>
                            {currency.toUpperCase()}
                        </option>
                    ))}
                </select>
            </div>

            <div className="result">
                {loading ? (
                    <p>Loading exchange rates...</p>
                ) : error ? (
                    <p>{error}</p>
                ) : options.includes(to) ? (
                    <h2>
                        {Number(amount || 0).toLocaleString()}{" "}
                        {from.toUpperCase()} = {convertedAmount}{" "}
                        {to.toUpperCase()}
                    </h2>
                ) : (
                    <p>Select a target currency.</p>
                )}
            </div>
        </div>
    );
}

export default App;
