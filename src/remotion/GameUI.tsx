// Roblox / LitRPG-style Game UI Overlay v2 rendered crisply on top of the 3D scene in Remotion.
// Supports: stat cards (2-stage staggered reveal), system alerts, animated counters, HP/progress bars,
// freely positioned floating weapon badges, and popping damage numbers.
import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";

export type GameUIColor = "gold" | "cyan" | "green" | "red" | "purple";

export type GameUIItem = {
  f: number;
  end: number;
  kind: "stat" | "system" | "counter" | "bar" | "badge" | "popNum";
  color?: GameUIColor;
  label?: string;
  title: string;
  sub?: string;
  pos?: "top" | "upperMid";
  /** percentage screen position for kind="badge" or "popNum" (0..100) */
  x?: number;
  y?: number;
  /** counter animation */
  from?: number;
  to?: number;
  prefix?: string;
  suffix?: string;
  decimals?: number;
  /** bar animation (0..100) */
  barFrom?: number;
  barTo?: number;
};

const PALETTES: Record<GameUIColor, { border: string; badge: string; glow: string }> = {
  gold: { border: "#ffd43b", badge: "#ffd43b", glow: "rgba(255, 212, 59, 0.50)" },
  cyan: { border: "#38d9ff", badge: "#38d9ff", glow: "rgba(56, 217, 255, 0.50)" },
  green: { border: "#51cf66", badge: "#51cf66", glow: "rgba(81, 207, 102, 0.50)" },
  red: { border: "#ff5c5c", badge: "#ff5c5c", glow: "rgba(255, 92, 92, 0.50)" },
  purple: { border: "#c084fc", badge: "#c084fc", glow: "rgba(192, 132, 252, 0.50)" },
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
        const popIn = spring({ frame: local, fps, config: { damping: 12, stiffness: 260, mass: 0.72 } });
        const fadeOut = interpolate(frame, [it.end - 5, it.end], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
        const pal = PALETTES[it.color ?? (it.kind === "system" ? "cyan" : "gold")];

        // --- Compact floating weapon/multiplier badge ---
        if (it.kind === "badge") {
          const scale = interpolate(popIn, [0, 1], [0.5, 1]);
          let txt = it.title;
          if (it.from !== undefined && it.to !== undefined) {
            const u = interpolate(local, [4, Math.max(10, dur * 0.72)], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
            const val = it.from + (it.to - it.from) * u;
            txt = `${it.prefix ?? ""}${val.toFixed(it.decimals ?? 1)}${it.suffix ?? ""}`;
          }
          return (
            <div
              key={`${it.f}-${idx}`}
              style={{
                position: "absolute",
                left: `${it.x ?? 68}%`,
                top: `${it.y ?? 38}%`,
                transform: `translate(-50%, -50%) scale(${scale})`,
                opacity: fadeOut,
                padding: "12px 26px",
                background: "rgba(18, 22, 32, 0.92)",
                border: `4px solid ${pal.border}`,
                borderRadius: 16,
                boxShadow: `0 8px 24px rgba(0,0,0,0.55), 0 0 22px ${pal.glow}`,
                color: "#ffffff",
                fontFamily: "system-ui, -apple-system, 'Arial Black', sans-serif",
                fontSize: 48,
                fontWeight: 900,
                whiteSpace: "nowrap",
              }}
            >
              {txt}
            </div>
          );
        }

        // --- Popping floating damage / hit number ---
        if (it.kind === "popNum") {
          const rise = interpolate(local, [0, dur], [0, -78], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          const scale = interpolate(popIn, [0, 1], [0.4, 1.15]);
          return (
            <div
              key={`${it.f}-${idx}`}
              style={{
                position: "absolute",
                left: `${it.x ?? 50}%`,
                top: `${it.y ?? 48}%`,
                transform: `translate(-50%, calc(-50% + ${rise}px)) scale(${scale})`,
                opacity: fadeOut,
                color: pal.border,
                fontFamily: "system-ui, -apple-system, 'Arial Black', sans-serif",
                fontSize: 74,
                fontWeight: 900,
                WebkitTextStroke: "4px #111827",
                textShadow: "0 8px 20px rgba(0,0,0,0.7)",
                whiteSpace: "nowrap",
              }}
            >
              {it.title}
            </div>
          );
        }

        // --- Full staggered stat / system / counter / bar card ---
        const scale = interpolate(popIn, [0, 1], [0.72, 1]) * interpolate(fadeOut, [0, 1], [0.92, 1]);
        const topPx = it.pos === "upperMid" ? 310 : 165;
        const titleReveal = interpolate(local, [2, 8], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
        const subReveal = interpolate(local, [7, 13], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

        let displayTitle = it.title;
        if (it.kind === "counter" && it.from !== undefined && it.to !== undefined) {
          const u = interpolate(local, [Math.min(6, dur * 0.16), Math.max(12, dur * 0.72)], [0, 1], {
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
                background: "rgba(18, 22, 32, 0.92)",
                border: `4px solid ${pal.border}`,
                borderRadius: 18,
                boxShadow: `0 14px 38px rgba(0,0,0,0.58), 0 0 30px ${pal.glow}`,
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
                  fontSize: it.kind === "counter" ? 80 : 54,
                  fontWeight: 900,
                  lineHeight: 1.1,
                  letterSpacing: 0.6,
                  opacity: titleReveal,
                  transform: `translateY(${(1 - titleReveal) * 14}px)`,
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
                    opacity: subReveal,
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
