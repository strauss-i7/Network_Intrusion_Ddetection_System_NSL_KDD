// src/components/StatCard.jsx

export default function StatCard({
  title,
  value,
  subtitle,
  icon,
  variant = "default",  // "default" | "neon" | "danger" | "blue"
}) {
  const variants = {
    default: "border-cyber-border hover:border-cyber-blue/60 hover:shadow-blue",
    neon:    "border-cyber-neon/30 hover:border-cyber-neon/60 hover:shadow-neon",
    danger:  "border-cyber-red/30  hover:border-cyber-red/60  hover:shadow-red",
    blue:    "border-cyber-blue/30 hover:border-cyber-blue/60 hover:shadow-blue",
  };

  const valueColors = {
    default: "text-cyber-text",
    neon:    "text-cyber-neon text-neon-shadow",
    danger:  "text-cyber-red",
    blue:    "text-cyber-blue",
  };

  return (
    <div
      className={`cyber-card flex flex-col gap-3 transition-all duration-300 group ${variants[variant]}`}
    >
      <div className="flex items-center justify-between">
        <span className="text-cyber-muted text-xs font-mono uppercase tracking-widest">
          {title}
        </span>
        <span className="text-2xl">{icon}</span>
      </div>

      <div>
        <p className={`text-4xl font-bold font-mono ${valueColors[variant]}`}>
          {value}
        </p>
        {subtitle && (
          <p className="text-cyber-muted text-xs mt-1">{subtitle}</p>
        )}
      </div>

      {/* accent line */}
      <div
        className={`h-0.5 rounded-full bg-gradient-to-r transition-all duration-300 ${
          variant === "neon"
            ? "from-cyber-neon/60 to-transparent"
            : variant === "danger"
            ? "from-cyber-red/60 to-transparent"
            : "from-cyber-blue/60 to-transparent"
        }`}
      />
    </div>
  );
}
