// src/pages/ResultsPage.jsx
import { useLocation, useNavigate } from "react-router-dom";
import StatCard       from "../components/StatCard";
import NidsPieChart   from "../components/NidsPieChart";
import NidsBarChart   from "../components/NidsBarChart";

// ── CSV download helper ────────────────────────────────────────────────────────
function downloadCSV(predictions, filename) {
  const header = "Row,Label,Confidence(%)\n";
  const rows   = predictions
    .map((p) => `${p.row},${p.label},${p.confidence}`)
    .join("\n");
  const blob = new Blob([header + rows], { type: "text/csv" });
  const url  = URL.createObjectURL(blob);
  const a    = document.createElement("a");
  a.href     = url;
  a.download = `nids_predictions_${filename.replace(".csv", "")}.csv`;
  a.click();
  URL.revokeObjectURL(url);
}

export default function ResultsPage() {
  const { state }  = useLocation();
  const navigate   = useNavigate();

  if (!state?.data) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] gap-6">
        <div className="text-6xl">🚫</div>
        <p className="text-cyber-muted text-center">
          No results found. Please upload a CSV file first.
        </p>
        <button
          onClick={() => navigate("/")}
          className="cyber-btn-primary"
          id="go-upload-btn"
        >
          ← Go to Upload
        </button>
      </div>
    );
  }

  const { data, filename } = state;
  const { total_records, normal, anomalies, attack_percent, predictions } = data;

  const threatLevel =
    attack_percent > 50 ? "CRITICAL" :
    attack_percent > 25 ? "HIGH" :
    attack_percent > 10 ? "MEDIUM" : "LOW";

  const threatColors = {
    CRITICAL: "text-cyber-red border-cyber-red/40 bg-cyber-red/10",
    HIGH:     "text-orange-400 border-orange-400/40 bg-orange-400/10",
    MEDIUM:   "text-yellow-400 border-yellow-400/40 bg-yellow-400/10",
    LOW:      "text-cyber-neon border-cyber-neon/40 bg-cyber-neon/10",
  };

  return (
    <main className="max-w-7xl mx-auto px-4 sm:px-6 py-10 space-y-8 animate-fade-in">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <div className="flex items-center gap-3 mb-2">
            <h1 className="text-2xl font-bold text-cyber-text">
              Analysis Results
            </h1>
            <span
              className={`neon-badge border text-xs font-mono px-3 py-1 rounded-full ${threatColors[threatLevel]}`}
            >
              ● {threatLevel} THREAT
            </span>
          </div>
          <p className="text-cyber-muted text-sm font-mono">
            📄 {filename}
          </p>
        </div>

        <div className="flex gap-3">
          <button
            onClick={() => downloadCSV(predictions || [], filename)}
            className="cyber-btn-secondary text-sm"
            id="download-csv-btn"
          >
            ⬇ Download CSV
          </button>
          <button
            onClick={() => navigate("/")}
            className="cyber-btn-primary text-sm"
            id="new-analysis-btn"
          >
            ＋ New Analysis
          </button>
        </div>
      </div>

      {/* Stat cards */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4 animate-slide-up">
        <StatCard
          title="Total Records"
          value={total_records?.toLocaleString()}
          subtitle="Network connections analyzed"
          icon="📊"
          variant="blue"
        />
        <StatCard
          title="Normal Traffic"
          value={normal?.toLocaleString()}
          subtitle="Benign connections"
          icon="✅"
          variant="neon"
        />
        <StatCard
          title="Anomalies"
          value={anomalies?.toLocaleString()}
          subtitle="Suspicious connections"
          icon="⚠️"
          variant="danger"
        />
        <StatCard
          title="Attack Rate"
          value={`${attack_percent}%`}
          subtitle="Percentage of malicious traffic"
          icon="🎯"
          variant={attack_percent > 25 ? "danger" : "blue"}
        />
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <NidsPieChart normal={normal} anomalies={anomalies} />
        <NidsBarChart
          normal={normal}
          anomalies={anomalies}
          totalRecords={total_records}
        />
      </div>

      {/* Predictions table */}
      {predictions && predictions.length > 0 && (
        <div className="cyber-card animate-slide-up">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-cyber-text font-semibold flex items-center gap-2">
              <span className="text-cyber-blue">▤</span>
              Prediction Details
              <span className="text-xs text-cyber-muted font-mono ml-2">
                (first 200 rows shown)
              </span>
            </h3>
            <span className="text-cyber-muted text-xs font-mono">
              {predictions.length} records
            </span>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b border-cyber-border">
                  {["Row", "Label", "Confidence"].map((h) => (
                    <th
                      key={h}
                      className="text-left text-cyber-muted font-mono text-xs uppercase tracking-wider py-3 px-4"
                    >
                      {h}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {predictions.slice(0, 200).map((p) => (
                  <tr
                    key={p.row}
                    className="border-b border-cyber-border/40 hover:bg-cyber-darker/50 transition-colors"
                  >
                    <td className="py-2.5 px-4 font-mono text-cyber-muted text-xs">
                      #{p.row}
                    </td>
                    <td className="py-2.5 px-4">
                      <span
                        className={
                          p.label === "Normal" ? "badge-normal" : "badge-anomaly"
                        }
                      >
                        {p.label === "Normal" ? "● " : "⚠ "}
                        {p.label}
                      </span>
                    </td>
                    <td className="py-2.5 px-4">
                      <div className="flex items-center gap-3">
                        <div className="flex-1 h-1.5 bg-cyber-border rounded-full overflow-hidden max-w-[100px]">
                          <div
                            className={`h-full rounded-full transition-all ${
                              p.label === "Normal"
                                ? "bg-cyber-neon"
                                : "bg-cyber-red"
                            }`}
                            style={{ width: `${p.confidence}%` }}
                          />
                        </div>
                        <span className="text-cyber-muted text-xs font-mono">
                          {p.confidence}%
                        </span>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </main>
  );
}
