import React from "react";

interface PTBPreviewProps {
  steps: string[];
  summary: string;
  estimatedApy: number;
}

export default function PTBPreview({ steps, summary, estimatedApy }: PTBPreviewProps) {
  return (
    <div
      style={{
        background: "#0f172a",
        border: "1px solid #1e293b",
        borderRadius: 12,
        padding: 24,
        color: "#e2e8f0",
      }}
    >
      <h3 style={{ margin: "0 0 8px 0", fontSize: 18, fontWeight: 600 }}>
        PTB Preview
      </h3>
      <p style={{ margin: "0 0 16px 0", color: "#94a3b8", fontSize: 13 }}>{summary}</p>

      <div
        style={{
          background: "#1e293b",
          borderRadius: 8,
          padding: 16,
          marginBottom: 16,
        }}
      >
        <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 12 }}>
          <span style={{ color: "#94a3b8" }}>Estimated APY</span>
          <span style={{ color: "#22c55e", fontWeight: 700, fontSize: 18 }}>
            {estimatedApy}%
          </span>
        </div>
      </div>

      <div>
        <h4 style={{ margin: "0 0 12px 0", fontSize: 14, fontWeight: 600, color: "#94a3b8" }}>
          Transaction Steps
        </h4>
        {steps.map((step, i) => (
          <div
            key={i}
            style={{
              display: "flex",
              alignItems: "flex-start",
              gap: 12,
              marginBottom: i < steps.length - 1 ? 12 : 0,
            }}
          >
            <div
              style={{
                width: 28,
                height: 28,
                borderRadius: "50%",
                background: "#6366f1",
                color: "#fff",
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                fontWeight: 700,
                fontSize: 13,
                flexShrink: 0,
              }}
            >
              {i + 1}
            </div>
            <span style={{ paddingTop: 4, lineHeight: 1.5 }}>{step}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
