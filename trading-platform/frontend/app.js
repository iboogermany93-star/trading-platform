// app.js - Connects Frontend to Backend API

const API_BASE = "http://localhost:8000";

async function loadPrices() {
    try {
        const res = await fetch(`${API_BASE}/prices`);
        const data = await res.json();
        let html = "";
        for (const [symbol, price] of Object.entries(data)) {
            html += `<span style="margin: 0 15px; font-weight:bold; color:#4ecca3">${symbol}: ${price}</span>`;
        }
        document.getElementById("price-display").innerHTML = html;
    } catch (e) { console.error("Error loading prices", e); }
}

async function loadSignals() {
    try {
        const res = await fetch(`${API_BASE}/signals`);
        const signals = await res.json();
        const tbody = document.querySelector("#signals-table tbody");
        tbody.innerHTML = "";
        signals.forEach(s => {
            const cls = s.side === "BUY" ? "buy" : "sell";
            tbody.innerHTML += `
                <tr>
                    <td>${s.symbol}</td>
                    <td class="${cls}">${s.side}</td>
                    <td>${s.entry}</td>
                    <td>${s.sl}</td>
                    <td>${s.tp1}</td>
                    <td>${s.tp2}</td>
                    <td>${s.school}</td>
                </tr>`;
        });
    } catch (e) { console.error("Error loading signals", e); }
}

async function loadTrades() {
    try {
        const res = await fetch(`${API_BASE}/active_trades`);
        const trades = await res.json();
        const tbody = document.querySelector("#trades-table tbody");
        tbody.innerHTML = "";
        trades.forEach(t => {
            const cls = t.side === "BUY" ? "buy" : "sell";
            tbody.innerHTML += `
                <tr>
                    <td>${t.symbol}</td>
                    <td class="${cls}">${t.side}</td>
                    <td>${t.entry}</td>
                    <td>-</td>
                    <td>OPEN</td>
                </tr>`;
        });
    } catch (e) { console.error("Error loading trades", e); }
}

// Refresh data every 2 seconds
setInterval(loadPrices, 2000);
setInterval(loadSignals, 2000);
setInterval(loadTrades, 2000);

// Initial load
loadPrices();
loadSignals();
loadTrades();