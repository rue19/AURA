import React from "react";

interface RiskBreakdownProps {
  liquidityScore: number;
  slippageScore: number;
  volatilityScore: number;
  concentrationScore: number;
  protocolScore: number;
  overallScore: number;
}

function getLevel(score: number): { label: string; color: string } {
  if (score > 70) return { label: "DANGER", color: "#ef4444" };
  if (score > 40) return { label: "MODERATE", color: "#f59e0b" };
  return { label: "SAFE", color: "#22c55e" };
}

function ScoreBar({ label, score }: { label: string; score: number }) {
  const { label: level, color } = getLevel(score);
  return (
    <div style={{ marginBottom: 12 }}>
      <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 4 }}>
        <span style={{ fontWeight: 500 }}>{label}</span>
        <span style={{ color, fontWeight: 600 }}>
          {score} - {level}
        </span>
      </div>
      <div style={{ background: "#1e293b", borderRadius: 6, height: 8, overflow: "hidden" }}>
        <div
          style={{
            width: `${score}%`,
            background: color,
            height: "100%",
            borderRadius: 6,
            transition: "width 0.5s ease",
          }}
        />
      </div>
    </div>
  );
}

export default function RiskBreakdown({
  liquidityScore,
  slippageScore,
  volatilityScore,
  concentrationScore,
  protocolScore,
  overallScore,
}: RiskBreakdownProps) {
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
      <h3 style={{ margin: "0 0 16px 0", fontSize: 18, fontWeight: 600 }}>Risk Breakdown</h3>
      <ScoreBar label="Liquidity Risk" score={liquidityScore} />
      <ScoreBar label="Slippage Risk" score={slippageScore} />
      <ScoreBar label="Volatility Risk" score={volatilityScore} />
      <ScoreBar label="Concentration Risk" score={concentrationScore} />
      <ScoreBar label="Protocol Risk" score={protocolScore} />
      <div
        style={{
          marginTop: 16,
          paddingTop: 16,
          borderTop: "1px solid #1e293b",
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
        }}
      >
        <span style={{ fontWeight: 600, fontSize: 16 }}>Overall Score</span>
        <span
          style={{
            fontSize: 24,
            fontWeight: 700,
            color: getLevel(overallScore).color,
          }}
        >
          {overallScore}
        </span>
      </div>
    </div>
  );
}
