// src/pages/UploadPage.jsx
import { useState, useRef } from "react";
import { useNavigate } from "react-router-dom";
import { uploadCSV } from "../services/api";
import LoadingSpinner from "../components/LoadingSpinner";

export default function UploadPage() {
  const [file, setFile]         = useState(null);
  const [dragOver, setDragOver] = useState(false);
  const [loading, setLoading]   = useState(false);
  const [error, setError]       = useState("");
  const [progress, setProgress] = useState(0);

  const inputRef = useRef(null);
  const navigate = useNavigate();

  // ── file validation ──────────────────────────────────────────────────────────
  const validateFile = (f) => {
    if (!f) return "No file selected.";
    if (!f.name.toLowerCase().endsWith(".csv"))
      return "Only CSV files are accepted.";
    if (f.size > 50 * 1024 * 1024)
      return "File size must be under 50 MB.";
    return null;
  };

  const handleFileChange = (f) => {
    setError("");
    const err = validateFile(f);
    if (err) { setError(err); setFile(null); return; }
    setFile(f);
  };

  // ── drag & drop ──────────────────────────────────────────────────────────────
  const onDrop = (e) => {
    e.preventDefault();
    setDragOver(false);
    const f = e.dataTransfer.files[0];
    handleFileChange(f);
  };

  // ── submit ───────────────────────────────────────────────────────────────────
  const handleSubmit = async (e) => {
    e.preventDefault();
    const err = validateFile(file);
    if (err) { setError(err); return; }

    setLoading(true);
    setError("");
    setProgress(0);

    try {
      const res = await uploadCSV(file, (evt) => {
        if (evt.total) setProgress(Math.round((evt.loaded / evt.total) * 100));
      });
      navigate("/results", { state: { data: res.data, filename: file.name } });
    } catch (err) {
      const msg =
        err.response?.data?.error ||
        "Failed to connect to the backend. Make sure all servers are running.";
      setError(msg);
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="min-h-[calc(100vh-4rem)] flex flex-col items-center justify-center px-4 py-16">
      {/* Hero */}
      <div className="text-center mb-12 animate-fade-in">
        <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-cyber-neon/10 border border-cyber-neon/20 text-cyber-neon text-xs font-mono mb-6">
          <span className="w-1.5 h-1.5 bg-cyber-neon rounded-full animate-pulse" />
          ML-Powered Detection Active
        </div>
        <h1 className="text-4xl sm:text-5xl font-bold text-white mb-4 leading-tight">
          Network{" "}
          <span className="text-cyber-neon text-neon-shadow">Intrusion</span>
          <br />
          Detection System
        </h1>
        <p className="text-cyber-muted max-w-lg mx-auto text-base">
          Upload your network traffic CSV and let our{" "}
          <span className="text-cyber-blue">Random Forest</span> ML model detect
          anomalies in seconds.
        </p>
      </div>

      {/* Upload card */}
      <div className="w-full max-w-xl animate-slide-up">
        {loading ? (
          <div className="cyber-card">
            <LoadingSpinner message="Analyzing network traffic…" />
            {progress > 0 && (
              <div className="mt-4">
                <div className="flex justify-between text-xs text-cyber-muted font-mono mb-1">
                  <span>Uploading</span>
                  <span>{progress}%</span>
                </div>
                <div className="h-1 bg-cyber-border rounded-full overflow-hidden">
                  <div
                    className="h-full bg-gradient-to-r from-cyber-neon to-cyber-blue rounded-full transition-all duration-300"
                    style={{ width: `${progress}%` }}
                  />
                </div>
              </div>
            )}
          </div>
        ) : (
          <form onSubmit={handleSubmit} className="cyber-card space-y-6">
            <div>
              <h2 className="text-lg font-semibold text-cyber-text mb-1">
                Upload Network Traffic CSV
              </h2>
              <p className="text-cyber-muted text-xs font-mono">
                Accepts KDD Cup / NSL-KDD format or custom CSV
              </p>
            </div>

            {/* Drop zone */}
            <div
              onDragOver={(e) => { e.preventDefault(); setDragOver(true); }}
              onDragLeave={() => setDragOver(false)}
              onDrop={onDrop}
              onClick={() => inputRef.current?.click()}
              className={`border-2 border-dashed rounded-xl p-10 text-center cursor-pointer transition-all duration-300 ${
                dragOver
                  ? "border-cyber-neon bg-cyber-neon/5 shadow-neon"
                  : file
                  ? "border-cyber-blue/50 bg-cyber-blue/5"
                  : "border-cyber-border hover:border-cyber-neon/40 hover:bg-cyber-neon/5"
              }`}
            >
              <input
                ref={inputRef}
                type="file"
                accept=".csv"
                className="hidden"
                onChange={(e) => handleFileChange(e.target.files[0])}
                id="csv-file-input"
              />

              {file ? (
                <div className="space-y-2">
                  <div className="text-4xl">📄</div>
                  <p className="text-cyber-neon font-mono text-sm font-semibold">
                    {file.name}
                  </p>
                  <p className="text-cyber-muted text-xs">
                    {(file.size / 1024).toFixed(1)} KB — Click to change
                  </p>
                </div>
              ) : (
                <div className="space-y-3">
                  <div className="text-5xl">📡</div>
                  <div>
                    <p className="text-cyber-text font-medium">
                      Drop CSV here or{" "}
                      <span className="text-cyber-neon underline underline-offset-2">
                        browse
                      </span>
                    </p>
                    <p className="text-cyber-muted text-xs mt-1">
                      Max 50 MB · CSV only
                    </p>
                  </div>
                </div>
              )}
            </div>

            {/* Error */}
            {error && (
              <div className="flex items-start gap-3 p-4 rounded-lg bg-cyber-red/10 border border-cyber-red/30 text-cyber-red text-sm">
                <span>⚠</span>
                <span>{error}</span>
              </div>
            )}

            {/* Submit */}
            <button
              type="submit"
              disabled={!file}
              className={`w-full cyber-btn-primary py-4 text-base ${
                !file ? "opacity-40 cursor-not-allowed" : ""
              }`}
              id="submit-upload-btn"
            >
              <span>🔍</span>
              Analyze Traffic
            </button>

            {/* Info */}
            <div className="grid grid-cols-3 gap-3">
              {[
                { icon: "🤖", label: "Random Forest" },
                { icon: "⚡", label: "Real-time ML" },
                { icon: "🔐", label: "Anomaly Detection" },
              ].map(({ icon, label }) => (
                <div
                  key={label}
                  className="flex flex-col items-center gap-1 p-3 rounded-lg bg-cyber-darker border border-cyber-border text-center"
                >
                  <span className="text-xl">{icon}</span>
                  <span className="text-cyber-muted text-xs font-mono">{label}</span>
                </div>
              ))}
            </div>
          </form>
        )}
      </div>
    </main>
  );
}
