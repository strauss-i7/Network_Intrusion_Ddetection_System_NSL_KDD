// src/components/LoadingSpinner.jsx

export default function LoadingSpinner({ message = "Processing…" }) {
  return (
    <div className="flex flex-col items-center justify-center gap-6 py-16 animate-fade-in">
      {/* Animated rings */}
      <div className="relative w-24 h-24">
        <div className="absolute inset-0 rounded-full border-2 border-cyber-neon/20 animate-ping" />
        <div className="absolute inset-2 rounded-full border-2 border-cyber-neon/40 animate-spin" />
        <div className="absolute inset-4 rounded-full border-2 border-t-cyber-neon border-transparent animate-spin" style={{ animationDuration: "0.8s" }} />
        <div className="absolute inset-0 flex items-center justify-center text-cyber-neon text-2xl">
          🛡
        </div>
      </div>

      <div className="text-center">
        <p className="text-cyber-neon font-mono text-sm animate-pulse">{message}</p>
        <p className="text-cyber-muted text-xs mt-1">Running ML inference…</p>
      </div>

      {/* Progress bar */}
      <div className="w-64 h-1 bg-cyber-border rounded-full overflow-hidden">
        <div className="h-full bg-gradient-to-r from-cyber-neon to-cyber-blue rounded-full animate-scan" />
      </div>
    </div>
  );
}
