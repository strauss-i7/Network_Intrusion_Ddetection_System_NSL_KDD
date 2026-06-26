// src/components/NidsBarChart.jsx
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
  Cell,
} from "recharts";

const CustomTooltip = ({ active, payload, label }) => {
  if (active && payload?.length) {
    return (
      <div className="bg-cyber-card border border-cyber-border rounded-lg px-4 py-2 shadow-card">
        <p className="text-cyber-muted text-xs font-mono mb-1">{label}</p>
        {payload.map((p, i) => (
          <p key={i} className="font-bold" style={{ color: p.fill }}>
            {p.name}: {p.value?.toLocaleString()}
          </p>
        ))}
      </div>
    );
  }
  return null;
};

export default function NidsBarChart({ normal, anomalies, totalRecords }) {
  const data = [
    { category: "Total",   count: totalRecords, fill: "#0ea5e9" },
    { category: "Normal",  count: normal,        fill: "#00ff88" },
    { category: "Anomaly", count: anomalies,      fill: "#ff3d6b" },
  ];

  return (
    <div className="cyber-card h-full">
      <h3 className="text-cyber-text font-semibold mb-4 flex items-center gap-2">
        <span className="text-cyber-blue">▐</span>
        Traffic Breakdown
      </h3>
      <ResponsiveContainer width="100%" height={280}>
        <BarChart data={data} barCategoryGap="40%">
          <CartesianGrid
            strokeDasharray="3 3"
            stroke="rgba(30,58,95,0.5)"
            vertical={false}
          />
          <XAxis
            dataKey="category"
            tick={{ fill: "#64748b", fontSize: 11, fontFamily: "monospace" }}
            axisLine={false}
            tickLine={false}
          />
          <YAxis
            tick={{ fill: "#64748b", fontSize: 11, fontFamily: "monospace" }}
            axisLine={false}
            tickLine={false}
          />
          <Tooltip content={<CustomTooltip />} cursor={{ fill: "rgba(14,165,233,0.05)" }} />
          <Bar dataKey="count" name="Records" radius={[6, 6, 0, 0]}>
            {data.map((entry, i) => (
              <Cell key={i} fill={entry.fill} opacity={0.85} />
            ))}
          </Bar>
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}
