/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx,ts,tsx}"],
  theme: {
    extend: {
      colors: {
        cyber: {
          black:   "#0a0a0f",
          darker:  "#0d1117",
          dark:    "#161b27",
          card:    "#1a2235",
          border:  "#1e3a5f",
          blue:    "#0ea5e9",
          neon:    "#00ff88",
          neonDim: "#00cc6a",
          red:     "#ff3d6b",
          orange:  "#f97316",
          muted:   "#64748b",
          text:    "#e2e8f0",
        },
      },
      fontFamily: {
        sans: ["Inter", "system-ui", "sans-serif"],
        mono: ["JetBrains Mono", "Fira Code", "monospace"],
      },
      boxShadow: {
        neon:    "0 0 20px rgba(0,255,136,0.3), 0 0 40px rgba(0,255,136,0.1)",
        blue:    "0 0 20px rgba(14,165,233,0.3), 0 0 40px rgba(14,165,233,0.1)",
        red:     "0 0 20px rgba(255,61,107,0.3)",
        card:    "0 4px 24px rgba(0,0,0,0.4)",
      },
      backgroundImage: {
        "cyber-grid":
          "linear-gradient(rgba(0,255,136,0.03) 1px, transparent 1px), linear-gradient(90deg, rgba(0,255,136,0.03) 1px, transparent 1px)",
        "hero-gradient":
          "radial-gradient(ellipse at top, #0d2137 0%, #0a0a0f 60%)",
      },
      backgroundSize: {
        "cyber-grid": "40px 40px",
      },
      animation: {
        "pulse-slow":   "pulse 3s cubic-bezier(0.4,0,0.6,1) infinite",
        "scan":         "scan 2s linear infinite",
        "glow":         "glow 2s ease-in-out infinite alternate",
        "fade-in":      "fadeIn 0.5s ease-out",
        "slide-up":     "slideUp 0.4s ease-out",
      },
      keyframes: {
        scan: {
          "0%":   { transform: "translateY(-100%)" },
          "100%": { transform: "translateY(100vh)" },
        },
        glow: {
          "0%":   { boxShadow: "0 0 10px rgba(0,255,136,0.2)" },
          "100%": { boxShadow: "0 0 30px rgba(0,255,136,0.6)" },
        },
        fadeIn: {
          "0%":   { opacity: 0 },
          "100%": { opacity: 1 },
        },
        slideUp: {
          "0%":   { opacity: 0, transform: "translateY(20px)" },
          "100%": { opacity: 1, transform: "translateY(0)" },
        },
      },
    },
  },
  plugins: [],
};
