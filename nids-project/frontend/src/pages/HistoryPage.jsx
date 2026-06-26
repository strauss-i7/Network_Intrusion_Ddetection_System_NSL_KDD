// src/pages/HistoryPage.jsx
import { useState, useEffect } from "react";
import { fetchHistory } from "../services/api";
import { useNavigate } from "react-router-dom";

function formatDate(iso) {
  return new Date(iso).toLocaleString("en-US", {
    month: "short", day: "numeric", year: "numeric",
    hour: "2-digit", minute: "2-digit",
  });
}

export default function HistoryPage() {
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError]     = useState("");
  const navigate = useNavigate();

  useEffect(() => {
    fetchHistory()
      .then((res) => setHistory(res.data))
      .catch(() => setError("Failed to load history. Is the backend running?"))
      .finally(() => setLoading(false));
  }, []);

  const threatColor = (pct) =>
    pct > 50 ? "text-cyber-red"   :
    pct > 25 ? "text-orange-400"  :
    pct > 10 ? "text-yellow-400"  : "text-cyber-neon";

  return (
    <main className="max-w-7xl mx-auto px-4 sm:px-6 py-10 space-y-6 animate-fade-in">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-cyber-text">Upload History</h1>
          <p className="text-cyber-muted text-sm mt-1">
            All past NIDS analysis runs stored in MongoDB
          </p>
        </div>
        <button
          onClick={() => navigate("/")}
          className="cyber-btn-primary text-sm"
          id="new-upload-btn"
        >
          ＋ New Analysis
        </button>
      </div>

      {/* Content */}
      {loading ? (
        <div className="cyber-card text-center py-16">
          <div className="w-10 h-10 border-2 border-cyber-neon/40 border-t-cyber-neon rounded-full animate-spin mx-auto mb-4" />
          <p className="text-cyber-muted font-mono text-sm">Loading history…</p>
        </div>
      ) : error ? (
        <div className="cyber-card text-center py-16">
          <div className="text-4xl mb-4">⚠️</div>
          <p className="text-cyber-red text-sm">{error}</p>
        </div>
      ) : history.length === 0 ? (
        <div className="cyber-card text-center py-20">
          <div className="text-6xl mb-4">📭</div>
          <p className="text-cyber-muted">No analysis history found.</p>
          <button
            onClick={() => navigate("/")}
            className="cyber-btn-primary mt-6"
            id="start-analysis-btn"
          >
            Start Your First Analysis
          </button>
        </div>
      ) : (
        <div className="cyber-card overflow-hidden">
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b border-cyber-border">
                  {["#", "Filename", "Date", "Total", "Normal", "Anomalies", "Attack Rate"].map(
                    (h) => (
                      <th
                        key={h}
                        className="text-left text-cyber-muted font-mono text-xs uppercase tracking-wider py-3 px-4 whitespace-nowrap"
                      >
                        {h}
                      </th>
                    )
                  )}
                </tr>
              </thead>
              <tbody>
                {history.map((item, i) => (
                  <tr
                    key={item._id}
                    className="border-b border-cyber-border/40 hover:bg-cyber-darker/50 transition-colors"
                  >
                    <td className="py-3 px-4 text-cyber-muted font-mono text-xs">
                      {i + 1}
                    </td>
                    <td className="py-3 px-4">
                      <span className="flex items-center gap-2">
                        <span className="text-base">📄</span>
                        <span className="text-cyber-text font-medium truncate max-w-[200px]">
                          {item.filename}
                        </span>
                      </span>
                    </td>
                    <td className="py-3 px-4 text-cyber-muted text-xs font-mono whitespace-nowrap">
                      {formatDate(item.uploadDate || item.createdAt)}
                    </td>
                    <td className="py-3 px-4 text-cyber-blue font-mono font-semibold">
                      {item.totalRecords?.toLocaleString()}
                    </td>
                    <td className="py-3 px-4 text-cyber-neon font-mono">
                      {item.normal?.toLocaleString()}
                    </td>
                    <td className="py-3 px-4 text-cyber-red font-mono">
                      {item.anomalies?.toLocaleString()}
                    </td>
                    <td className="py-3 px-4">
                      <span
                        className={`font-mono font-bold text-sm ${threatColor(item.attackPercent)}`}
                      >
                        {item.attackPercent?.toFixed(1)}%
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* Stats summary */}
      {history.length > 0 && (
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
          {[
            {
              label: "Total Analyses",
              value: history.length,
              color: "text-cyber-blue",
            },
            {
              label: "Records Processed",
              value: history.reduce((s, h) => s + (h.totalRecords || 0), 0).toLocaleString(),
              color: "text-cyber-text",
            },
            {
              label: "Anomalies Found",
              value: history.reduce((s, h) => s + (h.anomalies || 0), 0).toLocaleString(),
              color: "text-cyber-red",
            },
            {
              label: "Avg Attack Rate",
              value:
                (
                  history.reduce((s, h) => s + (h.attackPercent || 0), 0) /
                  history.length
                ).toFixed(1) + "%",
              color: "text-orange-400",
            },
          ].map(({ label, value, color }) => (
            <div key={label} className="cyber-card text-center">
              <p className="text-cyber-muted text-xs font-mono uppercase tracking-wider mb-2">
                {label}
              </p>
              <p className={`text-2xl font-bold font-mono ${color}`}>{value}</p>
            </div>
          ))}
        </div>
      )}
    </main>
  );
}
