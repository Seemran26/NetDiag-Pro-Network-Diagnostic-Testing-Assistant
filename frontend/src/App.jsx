
import { useState, useEffect } from "react";
import "./App.css";

function App() {
  const [url, setUrl] = useState("");
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const API = "http://127.0.0.1:8002";

  // Load diagnostic history
  async function loadHistory() {
    try {
      const response = await fetch(`${API}/api/diagnostics/history`);

      if (!response.ok) {
        throw new Error("Could not load history.");
      }

      const data = await response.json();
      setHistory(data.history || []);
    } catch (err) {
      console.error("History error:", err);
    }
  }

  // Load history when dashboard opens
  useEffect(() => {
    loadHistory();
  }, []);

  // Run network diagnostics
  async function runDiagnostics() {
    if (!url.trim()) {
      setError("Please enter a website URL.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const response = await fetch(
        `${API}/api/diagnostics/combined?url=${encodeURIComponent(url.trim())}`
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Diagnostic request failed.");
      }

      setResult(data);
      await loadHistory();

    } catch (err) {
      setError(err.message || "Could not connect to the backend.");
    } finally {
      setLoading(false);
    }
  }

  // Download HTML diagnostic report
  function downloadReport() {
    if (!result?.url) return;

    const reportUrl =
      `${API}/api/diagnostics/report?url=${encodeURIComponent(result.url)}`;

    window.open(reportUrl, "_blank");
  }

  // Reusable diagnostic result card
  function ResultCard({ title, data }) {
    if (!data) return null;

    return (
      <div className="result-card">
        <h3>{title}</h3>

        <h2 className={data.status === "success" ? "success" : "failed"}>
          {data.status === "success" ? "● Connected" : "● Failed"}
        </h2>

        {data.response_time_ms !== undefined && (
          <p className="metric">
            Response time: {data.response_time_ms} ms
          </p>
        )}

        {data.http_status_code !== undefined && (
          <p className="metric">
            HTTP status code: {data.http_status_code}
          </p>
        )}

        {data.ip_addresses && (
          <p className="metric">
            IP addresses: {data.ip_addresses.join(", ")}
          </p>
        )}

        {data.message && (
          <p className="metric">{data.message}</p>
        )}
      </div>
    );
  }

  return (
    <div className="dashboard">

      {/* Sidebar */}
      <aside className="sidebar">
        <div className="brand">
          NetDiag <span>Pro</span>
        </div>

        <p className="nav-label">Workspace</p>
        <div className="nav-item active">◈ Dashboard</div>
        <div className="nav-item">⌁ Network Diagnostics</div>
        <div className="nav-item">✓ Test Reports</div>

        <p className="nav-label">System</p>
        <div className="nav-item">⚙ Settings</div>
      </aside>

      {/* Main Dashboard */}
      <main className="main-content">

        <header className="topbar">
          <div>
            <h1>Network Dashboard</h1>
            <p className="subtitle">
              Monitor and diagnose network connectivity.
            </p>
          </div>

          <span className="status-pill">
            ● System Online
          </span>
        </header>

        {/* Diagnostic Input */}
        <section className="panel">
          <h2>Run Network Diagnostics</h2>

          <p className="subtitle">
            Enter a website URL to check DNS, TCP and HTTP connectivity.
          </p>

          <div className="input-row">
            <input
              type="text"
              value={url}
              onChange={(event) => setUrl(event.target.value)}
              onKeyDown={(event) => {
                if (event.key === "Enter" && !loading) {
                  runDiagnostics();
                }
              }}
              placeholder="https://google.com"
            />

            <button
              className="primary-button"
              onClick={runDiagnostics}
              disabled={loading}
            >
              {loading ? "Checking..." : "Run Diagnostics →"}
            </button>
          </div>

          {error && (
            <p className="error-message">{error}</p>
          )}
        </section>

        {/* Diagnostic Results */}
        {result && (
          <>
            <section className="panel">
              <h2>Diagnostic Summary</h2>

              <h2 className={result.status === "success" ? "success" : "failed"}>
                {result.status === "success"
                  ? "All checks passed"
                  : "Some checks failed"}
              </h2>

              <p className="subtitle">
                Target: {result.url}
              </p>

              <button
                className="primary-button"
                onClick={downloadReport}
              >
                Download Diagnostic Report ↓
              </button>
            </section>

            <h2>Detailed Results</h2>

            <div className="result-grid">
              <ResultCard
                title="DNS Resolution"
                data={result.diagnostics?.dns}
              />

              <ResultCard
                title="TCP Connectivity"
                data={result.diagnostics?.tcp}
              />

              <ResultCard
                title="HTTP Availability"
                data={result.diagnostics?.http}
              />
            </div>
          </>
        )}

        {/* Diagnostic History */}
        <section className="panel history-panel">

          <div className="history-heading">
            <div>
              <h2>Diagnostic History</h2>
              <p className="subtitle">
                Previously completed network checks.
              </p>
            </div>

            <button
              className="primary-button"
              onClick={loadHistory}
            >
              Refresh History
            </button>
          </div>

          <p className="metric">
            Total diagnostic records: {history.length}
          </p>

          {history.length === 0 ? (
            <p className="subtitle">
              No diagnostic history available yet.
            </p>
          ) : (
            <div className="history-table-wrapper">
              <table className="history-table">

                <thead>
                  <tr>
                    <th>Website</th>
                    <th>Overall</th>
                    <th>DNS</th>
                    <th>TCP</th>
                    <th>HTTP</th>
                    <th>Response Time</th>
                    <th>Date</th>
                  </tr>
                </thead>

                <tbody>
                  {history.map((item) => (
                    <tr key={item.id}>
                      <td>{item.url}</td>
                      <td>{item.status}</td>
                      <td>{item.dns_status}</td>
                      <td>{item.tcp_status}</td>
                      <td>{item.http_status}</td>
                      <td>
                        {Number(item.response_time_ms).toFixed(2)} ms
                      </td>
                      <td>
                        {new Date(item.created_at).toLocaleString()}
                      </td>
                    </tr>
                  ))}
                </tbody>

              </table>
            </div>
          )}
        </section>

      </main>
    </div>
  );
}

export default App;
