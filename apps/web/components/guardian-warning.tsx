import React from "react";

interface GuardianWarningProps {
  warnings: string[];
  recommendation: string;
  overallScore: number;
}

function getWarningStyle(score: number) {
  if (score > 70) return { bg: "#450a0a", border: "#ef4444", text: "#fca5a5", icon: "DANGER" };
  if (score > 40) return { bg: "#451a03", border: "#f59e0b", text: "#fcd34d", icon: "MODERATE" };
  return { bg: "#052e16", border: "#22c55e", text: "#86efac", icon: "SAFE" };
}

export default function GuardianWarning({
  warnings,
  recommendation,
  overallScore,
}: GuardianWarningProps) {
  const style = getWarningStyle(overallScore);

  return (
    <div
      style={{
        background: style.bg,
        border: `1px solid ${style.border}`,
        borderRadius: 12,
        padding: 20,
        color: style.text,
      }}
    >
      <div style={{ display: "flex", alignItems: "center", gap: 8, marginBottom: 12 }}>
        <span
          style={{
            background: style.border,
            color: "#000",
            padding: "2px 10px",
            borderRadius: 6,
            fontWeight: 700,
            fontSize: 12,
          }}
        >
          {style.icon}
        </span>
        <span style={{ fontWeight: 600, fontSize: 16 }}>Guardian Warning</span>
      </div>

      <ul style={{ margin: "0 0 16px 0", paddingLeft: 20, listStyle: "disc" }}>
        {warnings.map((w, i) => (
          <li key={i} style={{ marginBottom: 6, lineHeight: 1.5 }}>
            {w}
          </li>
        ))}
      </ul>

      <div
        style={{
          background: "rgba(0,0,0,0.3)",
          borderRadius: 8,
          padding: 12,
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
        }}
      >
        <span style={{ fontWeight: 500 }}>Recommendation</span>
        <span style={{ fontWeight: 700, fontSize: 16 }}>{recommendation}</span>
      </div>
    </div>
  );
}
