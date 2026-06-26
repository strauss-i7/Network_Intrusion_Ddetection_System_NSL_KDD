// src/components/Navbar.jsx
import { Link, useLocation } from "react-router-dom";

const links = [
  { to: "/",        label: "Upload",  icon: "⬆" },
  { to: "/history", label: "History", icon: "🕐" },
];

export default function Navbar() {
  const { pathname } = useLocation();

  return (
    <nav className="sticky top-0 z-50 border-b border-cyber-border bg-cyber-darker/90 backdrop-blur-md">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 flex items-center justify-between h-16">
        {/* Logo */}
        <Link to="/" className="flex items-center gap-3 group">
          <div className="w-9 h-9 rounded-lg bg-cyber-neon/10 border border-cyber-neon/30 flex items-center justify-center text-cyber-neon text-lg group-hover:shadow-neon transition-all duration-300">
            🛡
          </div>
          <div>
            <span className="text-cyber-neon font-bold text-lg text-neon-shadow tracking-wide">
              NIDS
            </span>
            <span className="hidden sm:inline text-cyber-muted text-xs ml-2 font-mono">
              Network Intrusion Detection
            </span>
          </div>
        </Link>

        {/* Nav links */}
        <div className="flex items-center gap-1">
          {links.map(({ to, label, icon }) => {
            const active = pathname === to;
            return (
              <Link
                key={to}
                to={to}
                className={`flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-medium transition-all duration-200 ${
                  active
                    ? "bg-cyber-neon/10 text-cyber-neon border border-cyber-neon/30"
                    : "text-cyber-muted hover:text-cyber-text hover:bg-cyber-card"
                }`}
              >
                <span>{icon}</span>
                {label}
              </Link>
            );
          })}

          {/* Status indicator */}
          <div className="ml-4 flex items-center gap-2 text-xs text-cyber-muted font-mono">
            <span className="w-2 h-2 rounded-full bg-cyber-neon animate-pulse-slow" />
            <span className="hidden sm:inline">SYSTEM ACTIVE</span>
          </div>
        </div>
      </div>
    </nav>
  );
}
