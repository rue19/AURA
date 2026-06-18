import React from "react";
import RiskBreakdown from "./risk-breakdown";
import GuardianWarning from "./guardian-warning";
import PTBPreview from "./ptb-preview";

interface ApprovalCardProps {
  expectedApy: number;
  protocols: string[];
  budget: number;
  duration: string;
  riskReport: {
    liquidity_score: number;
    slippage_score: number;
    volatility_score: number;
    concentration_score: number;
    protocol_score: number;
    overall_score: number;
    warnings: string[];
    recommendation: string;
  };
  ptbPreview: {
    steps: string[];
    summary: string;
    estimated_apy: number;
  };
  onApprove: () => void;
  onCancel: () => void;
  onModify: () => void;
}

export default function ApprovalCard({
  expectedApy,
  protocols,
  budget,
  duration,
  riskReport,
  ptbPreview,
  onApprove,
  onCancel,
  onModify,
}: ApprovalCardProps) {
  return (
    <div
      style={{
        maxWidth: 600,
        margin: "0 auto",
        fontFamily: "system-ui, -apple-system, sans-serif",
      }}
    >
      <div
        style={{
          background: "#0f172a",
          border: "1px solid #1e293b",
          borderRadius: 16,
          padding: 28,
          color: "#e2e8f0",
          marginBottom: 20,
        }}
      >
        <h2 style={{ margin: "0 0 20px 0", fontSize: 22, fontWeight: 700 }}>
          Strategy Approval
        </h2>

        <div
          style={{
            display: "grid",
            gridTemplateColumns: "1fr 1fr",
            gap: 16,
            marginBottom: 20,
          }}
        >
          <InfoItem label="Expected APY" value={`${expectedApy}%`} color="#22c55e" />
          <InfoItem label="Budget" value={`$${budget}`} color="#e2e8f0" />
          <InfoItem label="Duration" value={duration} color="#e2e8f0" />
          <InfoItem
            label="Protocols"
            value={protocols.join(", ")}
            color="#6366f1"
          />
        </div>

        <div
          style={{
            display: "flex",
            gap: 12,
            marginTop: 20,
          }}
        >
          <button
            onClick={onApprove}
            style={{
              flex: 1,
              padding: "12px 0",
              background: "#22c55e",
              color: "#000",
              border: "none",
              borderRadius: 8,
              fontWeight: 700,
              fontSize: 14,
              cursor: "pointer",
            }}
          >
            Approve Strategy
          </button>
          <button
            onClick={onModify}
            style={{
              flex: 1,
              padding: "12px 0",
              background: "#6366f1",
              color: "#fff",
              border: "none",
              borderRadius: 8,
              fontWeight: 600,
              fontSize: 14,
              cursor: "pointer",
            }}
          >
            Modify Goal
          </button>
          <button
            onClick={onCancel}
            style={{
              flex: 1,
              padding: "12px 0",
              background: "transparent",
              color: "#94a3b8",
              border: "1px solid #334155",
              borderRadius: 8,
              fontWeight: 600,
              fontSize: 14,
              cursor: "pointer",
            }}
          >
            Cancel
          </button>
        </div>
      </div>

      <div style={{ marginBottom: 20 }}>
        <RiskBreakdown
          liquidityScore={riskReport.liquidity_score}
          slippageScore={riskReport.slippage_score}
          volatilityScore={riskReport.volatility_score}
          concentrationScore={riskReport.concentration_score}
          protocolScore={riskReport.protocol_score}
          overallScore={riskReport.overall_score}
        />
      </div>

      <div style={{ marginBottom: 20 }}>
        <GuardianWarning
          warnings={riskReport.warnings}
          recommendation={riskReport.recommendation}
          overallScore={riskReport.overall_score}
        />
      </div>

      <PTBPreview
        steps={ptbPreview.steps}
        summary={ptbPreview.summary}
        estimatedApy={ptbPreview.estimated_apy}
      />
    </div>
  );
}

function InfoItem({ label, value, color }: { label: string; value: string; color: string }) {
  return (
    <div style={{ background: "#1e293b", borderRadius: 8, padding: 14 }}>
      <div style={{ color: "#94a3b8", fontSize: 12, marginBottom: 4 }}>{label}</div>
      <div style={{ color, fontWeight: 600, fontSize: 15 }}>{value}</div>
    </div>
  );
}
