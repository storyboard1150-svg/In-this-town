// Roblox / LitRPG-style Game UI Overlay layer rendered crisply on top of the 3D scene in Remotion.
import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";

export type GameUIColor = "gold" | "cyan" | "green" | "red" | "purple";

export type GameUIItem = {
  /** start frame (global) */
  f: number;
  /** end frame (global) */
  end: number;
  /** card visual style */
  kind: "stat" | "system" | "counter" | "bar";
  /** accent theme color */
  color?: GameUIColor;
  /** small top header label (e.g. "LEGENDARY HEIRLOOM", "SYSTEM") */
  label?: string;
  /** main bold headline or value (e.g. "x25,000 DAMAGE", "+0.1 / STEP") */
  title: string;
  /** optional secondary line */
  sub?: string;
  /** optional vertical slot: "top" (default, above captions) or "upperMid" */
  pos?: "top" | "upperMid";
  /** for kind="counter": numeric tick from -> to over [tickStart, tickEnd] local frames */
  from?: number;
  to?: number;
  prefix?: string;
  suffix?: string;
  decimals?: number;
  /** for kind="bar": percentage 0..100 from -> to */
  barFrom?: number;
  barTo?: number;
};

const PALETTES: Record<GameUIColor, { border: string; badge: string; glow: string }> = {
  gold: { border: "#ffd43b", badge: "#ffd43b", glow: "rgba(255, 212, 59, 0.45)" },
  cyan: { border: "#38d9ff", badge: "#38d9ff", glow: "rgba(56, 217, 255, 0.45)" },
  green: { border: "#51cf66", badge: "#51cf66", glow: "rgba(81, 207, 102, 0.45)" },
  red: { border: "#ff5c5c", badge: "#ff5c5c", glow: "rgba(255, 92, 92, 0.45)" },
  purple: { border: "#c084fc", badge: "#c084fc", glow: "rgba(192, 132, 252, 0.45)" },
};

const CornerBrackets: React.FC<{ color: string }> = ({ color }) => (
  <>
    <div style={{ position: "absolute", top: -4, left: -4, width: 28, height: 28, borderTop: `7px solid ${color}`, borderLeft: `7px solid ${color}`, borderRadius: 4 }} />
    <div style={{ position: "absolute", top: -4, right: -4, width: 28, height: 28, borderTop: `7px solid ${color}`, borderRight: `7px solid ${color}`, borderRadius: 4 }} />
    <div style={{ position: "absolute", bottom: -4, left: -4, width: 28, height: 28, borderBottom: `7px solid ${color}`, borderLeft: `7px solid ${color}`, borderRadius: 4 }} />
    <div style={{ position: "absolute", bottom: -4, right: -4, width: 28, height: 28, borderBottom: `7px solid ${color}`, borderRight: `7px solid ${color}`, borderRadius: 4 }} />
  </>
);

export const GameUI: React.FC<{ items?: GameUIItem[] }> = ({ items }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (!items || items.length === 0) return null;

  const active = items.filter((it) => frame >= it.f && frame < it.end);
  if (active.length === 0) return null;

  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {active.map((it, idx) => {
        const local = frame - it.f;
        const dur = Math.max(1, it.end - it.f);
        const popIn = spring({ frame: local, fps, config: { damping: 13, stiffness: 240, mass: 0.8 } });
        const fadeOut = interpolate(frame, [it.end - 6, it.end], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
        const scale = interpolate(popIn, [0, 1], [0.72, 1]) * interpolate(fadeOut, [0, 1], [0.92, 1]);
        const pal = PALETTES[it.color ?? (it.kind === "system" ? "cyan" : "gold")];
        const topPx = it.pos === "upperMid" ? 310 : 175;

        let displayTitle = it.title;
        if (it.kind === "counter" && it.from !== undefined && it.to !== undefined) {
          const u = interpolate(local, [Math.min(8, dur * 0.2), Math.max(12, dur * 0.72)], [0, 1], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
          });
          const val = it.from + (it.to - it.from) * u;
          const dec = it.decimals ?? 2;
          displayTitle = `${it.prefix ?? ""}${val.toFixed(dec)}${it.suffix ?? ""}`;
        }

        const barPct =
          it.kind === "bar" && it.barFrom !== undefined && it.barTo !== undefined
            ? interpolate(local, [0, Math.max(10, dur * 0.85)], [it.barFrom, it.barTo], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })
            : undefined;
        const barColor =
          barPct !== undefined ? (barPct > 55 ? "#51cf66" : barPct > 25 ? "#ffd43b" : "#ff4d4d") : pal.border;

        return (
          <div
            key={`${it.f}-${idx}`}
            style={{
              position: "absolute",
              top: topPx,
              left: 0,
              right: 0,
              display: "flex",
              justifyContent: "center",
              opacity: fadeOut,
              transform: `scale(${scale})`,
            }}
          >
            <div
              style={{
                position: "relative",
                minWidth: 560,
                maxWidth: 920,
                padding: it.kind === "system" ? "26px 40px" : "24px 42px",
                background: "rgba(18, 22, 32, 0.90)",
                border: `4px solid ${pal.border}`,
                borderRadius: 18,
                boxShadow: `0 14px 38px rgba(0,0,0,0.55), 0 0 28px ${pal.glow}`,
                textAlign: "center",
                fontFamily: "system-ui, -apple-system, 'Arial Black', sans-serif",
              }}
            >
              <CornerBrackets color={pal.border} />
              {it.label ? (
                <div
                  style={{
                    display: "inline-block",
                    padding: "4px 20px",
                    marginBottom: 12,
                    borderRadius: 10,
                    background: pal.badge,
                    color: "#111827",
                    fontSize: 28,
                    fontWeight: 900,
                    letterSpacing: 1.4,
                    textTransform: "uppercase",
                  }}
                >
                  {it.label}
                </div>
              ) : null}
              <div
                style={{
                  color: "#ffffff",
                  fontSize: it.kind === "counter" ? 78 : 54,
                  fontWeight: 900,
                  lineHeight: 1.1,
                  letterSpacing: 0.6,
                  textShadow: "0 4px 12px rgba(0,0,0,0.7)",
                }}
              >
                {displayTitle}
              </div>
              {it.sub ? (
                <div
                  style={{
                    marginTop: 10,
                    color: pal.border,
                    fontSize: 32,
                    fontWeight: 800,
                    letterSpacing: 0.4,
                  }}
                >
                  {it.sub}
                </div>
              ) : null}
              {barPct !== undefined ? (
                <div
                  style={{
                    marginTop: 18,
                    width: "100%",
                    height: 30,
                    borderRadius: 999,
                    background: "rgba(255,255,255,0.16)",
                    border: "3px solid rgba(255,255,255,0.5)",
                    overflow: "hidden",
                  }}
                >
                  <div
                    style={{
                      width: `${Math.max(0, Math.min(100, barPct))}%`,
                      height: "100%",
                      background: barColor,
                    }}
                  />
                </div>
              ) : null}
            </div>
          </div>
        );
      })}
    </AbsoluteFill>
  );
};
