// src/components/NidsPieChart.jsx
import {
  PieChart,
  Pie,
  Cell,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from "recharts";

const COLORS = ["#00ff88", "#ff3d6b"];

const CustomTooltip = ({ active, payload }) => {
  if (active && payload?.length) {
    const { name, value } = payload[0];
    return (
      <div className="bg-cyber-card border border-cyber-border rounded-lg px-4 py-2 shadow-card">
        <p className="text-xs text-cyber-muted font-mono">{name}</p>
        <p className="text-cyber-text font-bold text-lg">{value.toLocaleString()}</p>
      </div>
    );
  }
  return null;
};

export default function NidsPieChart({ normal, anomalies }) {
  const data = [
    { name: "Normal",  value: normal   },
    { name: "Anomaly", value: anomalies },
  ];

  return (
    <div className="cyber-card h-full">
      <h3 className="text-cyber-text font-semibold mb-4 flex items-center gap-2">
        <span className="text-cyber-neon">◉</span>
        Traffic Distribution
      </h3>
      <ResponsiveContainer width="100%" height={280}>
        <PieChart>
          <Pie
            data={data}
            cx="50%"
            cy="50%"
            innerRadius={60}
            outerRadius={100}
            paddingAngle={4}
            dataKey="value"
            strokeWidth={0}
          >
            {data.map((_, i) => (
              <Cell
                key={i}
                fill={COLORS[i]}
                opacity={0.85}
              />
            ))}
          </Pie>
          <Tooltip content={<CustomTooltip />} />
          <Legend
            formatter={(value) => (
              <span className="text-cyber-muted text-xs font-mono">{value}</span>
            )}
          />
        </PieChart>
      </ResponsiveContainer>
    </div>
  );
}
