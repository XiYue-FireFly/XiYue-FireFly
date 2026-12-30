#!/usr/bin/env python3
"""Generate standalone interactive 3D SP Firefly Contribution Terrain web app (GitHub Pages ready)."""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

HTML_TEMPLATE = r'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1" />
<title>__TITLE__ · Interactive 3D Firefly Terrain</title>
<style>
  :root {
    --bg-0: #0e1328;
    --bg-1: #171f3f;
    --bg-2: #1c1c3e;
    --surface: rgba(22, 31, 61, 0.78);
    --surface-strong: rgba(20, 29, 58, 0.94);
    --border: rgba(196, 181, 253, 0.28);
    --border-accent: rgba(147, 197, 253, 0.56);
    --text: #f8fafc;
    --text-sub: #dbeafe;
    --muted: #9eb0d4;
    --aqua: #93c5fd;
    --cyan: #7dd3fc;
    --mint: #6ee7d8;
    --lilac: #c4b5fd;
    --rose: #fbcfe8;
    --pill-bg: rgba(27, 37, 72, 0.84);
    --pill-active-bg: linear-gradient(135deg, #6ee7d8, #93c5fd 48%, #fbcfe8);
    --pill-active-text: #131a34;
  }
  body.light {
    --bg-0: #fcfdff;
    --bg-1: #f0f6ff;
    --bg-2: #fdf2f8;
    --surface: rgba(255, 255, 255, 0.84);
    --surface-strong: rgba(255, 255, 255, 0.96);
    --border: rgba(199, 214, 242, 0.72);
    --border-accent: rgba(96, 165, 250, 0.56);
    --text: #1e2540;
    --text-sub: #3b4768;
    --muted: #6b799c;
    --aqua: #3b82f6;
    --cyan: #38bdf8;
    --mint: #14b8a6;
    --lilac: #8b5cf6;
    --rose: #ec4899;
    --pill-bg: rgba(240, 245, 255, 0.92);
    --pill-active-bg: linear-gradient(135deg, #38bdf8, #818cf8 55%, #f472b6);
    --pill-active-text: #ffffff;
  }
  * { box-sizing: border-box; user-select: none; -webkit-user-select: none; }
  html, body {
    margin: 0;
    width: 100%;
    height: 100%;
    overflow: hidden;
    background: radial-gradient(ellipse at 25% 15%, var(--bg-1), var(--bg-0) 60%, var(--bg-2));
    color: var(--text);
    font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", sans-serif;
    transition: background .25s ease, color .25s ease;
  }
  #scene {
    position: fixed;
    inset: 0;
    width: 100%;
    height: 100%;
    display: block;
    cursor: grab;
    touch-action: none;
  }
  #scene.dragging { cursor: grabbing; }
  #scene.pointing { cursor: pointer; }

  .hud-top {
    position: fixed;
    top: 16px;
    left: 16px;
    right: 16px;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    pointer-events: none;
    z-index: 10;
  }
  .glass {
    background: var(--surface);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid var(--border);
    border-radius: 16px;
    box-shadow: 0 12px 36px rgba(2, 6, 23, 0.28);
    pointer-events: auto;
  }
  .identity {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 10px 16px 10px 12px;
  }
  .avatar-wrap {
    position: relative;
    width: 42px;
    height: 42px;
    border-radius: 50%;
    padding: 2px;
    background: linear-gradient(135deg, var(--mint), var(--cyan), var(--lilac), var(--rose));
    flex-shrink: 0;
  }
  .avatar-wrap img {
    width: 100%;
    height: 100%;
    border-radius: 50%;
    object-fit: cover;
    display: block;
    background: var(--bg-1);
  }
  .id-title {
    display: flex;
    align-items: baseline;
    gap: 8px;
    font-weight: 800;
    font-size: 16px;
    letter-spacing: -0.2px;
  }
  .id-handle {
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 11px;
    font-weight: 600;
    color: var(--aqua);
  }
  .id-sub {
    font-size: 11.5px;
    color: var(--muted);
    margin-top: 2px;
  }
  .stats-strip {
    display: flex;
    align-items: center;
    gap: 16px;
    padding: 10px 18px;
  }
  .stat-item { text-align: right; }
  .stat-val {
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 17px;
    font-weight: 800;
    background: linear-gradient(90deg, var(--mint), var(--cyan), var(--lilac));
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    line-height: 1.15;
  }
  .stat-lbl {
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 9.5px;
    letter-spacing: 0.9px;
    color: var(--muted);
    text-transform: uppercase;
  }
  .top-actions {
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 8px 10px;
  }
  .btn {
    appearance: none;
    border: 1px solid var(--border);
    background: var(--pill-bg);
    color: var(--text);
    border-radius: 10px;
    padding: 6px 11px;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    text-decoration: none;
    display: inline-flex;
    align-items: center;
    gap: 5px;
    transition: all .15s ease;
    white-space: nowrap;
  }
  .btn:hover { border-color: var(--border-accent); transform: translateY(-1px); }
  .btn.active {
    background: var(--pill-active-bg);
    color: var(--pill-active-text);
    border-color: transparent;
  }

  .hud-bottom {
    position: fixed;
    left: 16px;
    right: 16px;
    bottom: 16px;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: flex-end;
    gap: 12px;
    pointer-events: none;
    z-index: 10;
  }
  .control-deck {
    display: flex;
    flex-direction: column;
    gap: 8px;
    padding: 12px 14px;
    max-width: 720px;
  }
  .row {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 6px;
  }
  .row-label {
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.9px;
    color: var(--muted);
    margin-right: 4px;
    text-transform: uppercase;
  }
  .month-btn {
    border: 1px solid var(--border);
    background: var(--pill-bg);
    color: var(--text-sub);
    border-radius: 8px;
    padding: 4px 8px;
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 10.5px;
    font-weight: 700;
    cursor: pointer;
    transition: all .14s ease;
  }
  .month-btn:hover { border-color: var(--border-accent); color: var(--text); }
  .month-btn.active {
    background: var(--pill-active-bg);
    color: var(--pill-active-text);
    border-color: transparent;
  }
  .slider-wrap {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    margin-left: 6px;
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 10.5px;
    color: var(--muted);
  }
  input[type=range] {
    width: 82px;
    accent-color: #38bdf8;
    cursor: pointer;
  }

  .inspector {
    padding: 12px 16px;
    min-width: 245px;
    display: flex;
    flex-direction: column;
    gap: 4px;
  }
  .ins-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
  }
  .ins-kicker {
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 9.5px;
    font-weight: 700;
    letter-spacing: 1px;
    color: var(--aqua);
    text-transform: uppercase;
  }
  .ins-date {
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 13px;
    font-weight: 700;
  }
  .ins-count {
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 22px;
    font-weight: 800;
    background: linear-gradient(90deg, var(--mint), var(--cyan), var(--rose));
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
  }
  .ins-meta { font-size: 11.5px; color: var(--muted); }
  .hint-bar {
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 10px;
    color: var(--muted);
    opacity: 0.85;
  }

  #tooltip {
    position: fixed;
    pointer-events: none;
    z-index: 30;
    padding: 10px 13px;
    border-radius: 12px;
    background: var(--surface-strong);
    border: 1px solid var(--border-accent);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    box-shadow: 0 12px 32px rgba(2, 6, 23, 0.42);
    opacity: 0;
    transform: translate3d(0, 6px, 0);
    transition: opacity .12s ease;
    min-width: 175px;
  }
  #tooltip.show { opacity: 1; }
  .tt-date {
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 11px;
    color: var(--muted);
    margin-bottom: 3px;
  }
  .tt-val {
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 17px;
    font-weight: 800;
    color: var(--text);
    display: flex;
    align-items: center;
    gap: 8px;
  }
  .tt-tier {
    font-size: 9.5px;
    padding: 2px 7px;
    border-radius: 999px;
    font-weight: 700;
    letter-spacing: 0.6px;
  }
  .tt-sub {
    margin-top: 4px;
    font-size: 11px;
    color: var(--text-sub);
  }

  .chibi-companion {
    position: fixed;
    right: 22px;
    bottom: 138px;
    width: 112px;
    pointer-events: none;
    z-index: 8;
    filter: drop-shadow(0 8px 24px rgba(147, 197, 253, 0.42));
    animation: chibiBob 5.8s ease-in-out infinite;
    transition: opacity .25s ease;
  }
  .bf-companion {
    position: fixed;
    right: 122px;
    bottom: 228px;
    width: 48px;
    pointer-events: none;
    z-index: 8;
    filter: drop-shadow(0 4px 16px rgba(186, 230, 253, 0.55));
    animation: chibiBob 4.6s ease-in-out 0.9s infinite;
    transition: opacity .25s ease;
  }
  .chibi-companion.hidden, .bf-companion.hidden { opacity: 0; }
  @keyframes chibiBob {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-8px); }
  }
  @media (max-width: 820px) {
    .stats-strip { display: none; }
    .chibi-companion { width: 78px; bottom: 196px; right: 10px; }
    .bf-companion { width: 34px; bottom: 266px; right: 78px; }
    .inspector { min-width: 100%; }
  }
</style>
</head>
<body>
  <canvas id="scene"></canvas>

  <div class="hud-top">
    <div class="glass identity">
      <div class="avatar-wrap" id="avatar-box"></div>
      <div>
        <div class="id-title">
          <span id="id-name">Firefly</span>
          <span class="id-handle" id="id-handle">@XiYue-FireFly</span>
        </div>
        <div class="id-sub" id="id-tagline">愿此行，终抵群星 · Interactive 3D Metamorphosis Terrain</div>
      </div>
    </div>

    <div class="glass stats-strip">
      <div class="stat-item">
        <div class="stat-val" id="st-total">—</div>
        <div class="stat-lbl">Total (1Y)</div>
      </div>
      <div class="stat-item">
        <div class="stat-val" id="st-peak">—</div>
        <div class="stat-lbl">Peak Day</div>
      </div>
      <div class="stat-item">
        <div class="stat-val" id="st-active">—</div>
        <div class="stat-lbl">Active Days</div>
      </div>
      <div class="stat-item">
        <div class="stat-val" id="st-streak">—</div>
        <div class="stat-lbl">Best Streak</div>
      </div>
    </div>

    <div class="glass top-actions">
      <button class="btn" id="btn-theme" title="切换暗色/亮色主题 (T)">🌙 暗色</button>
      <button class="btn active" id="btn-chibi" title="显示/隐藏流萤小人">🦋 小人</button>
      <a class="btn" id="btn-github" href="https://github.com/XiYue-FireFly" target="_blank" rel="noreferrer">← 返回 GitHub</a>
    </div>
  </div>

  <img class="bf-companion" id="bf-img" alt="SP Firefly Butterfly" />
  <img class="chibi-companion" id="chibi-img" alt="SP Firefly Chibi" />

  <div class="hud-bottom">
    <div class="glass control-deck">
      <div class="row">
        <span class="row-label">Camera</span>
        <button class="btn active" data-cam="iso">45° 等距</button>
        <button class="btn" data-cam="top">星海俯视</button>
        <button class="btn" data-cam="low">低空仰望</button>
        <button class="btn" id="btn-orbit">⟳ 自动巡航</button>
        <button class="btn" id="btn-reset" title="重置视角 (R)">复位</button>
        <label class="slider-wrap">
          <span>高度</span>
          <input id="height-slider" type="range" min="0.5" max="2.0" step="0.05" value="1.05" />
        </label>
      </div>
      <div class="row" id="month-bar">
        <span class="row-label">Month</span>
      </div>
      <div class="hint-bar">🖱️ 左键拖拽 360° 旋转 · 滚轮缩放 · 悬停查看每日提交 · 点击柱体锁定整周 · [Space] 巡航 · [R] 复位</div>
    </div>

    <div class="glass inspector" id="inspector">
      <div class="ins-head">
        <span class="ins-kicker" id="ins-kicker">DAY INSPECTOR</span>
        <button class="month-btn" id="btn-unlock" style="display:none">取消锁定</button>
      </div>
      <div class="ins-date" id="ins-date">悬停或点击任意晶柱查看详情</div>
      <div class="ins-count" id="ins-count">—</div>
      <div class="ins-meta" id="ins-meta">同步时间：<span id="ins-synced">—</span></div>
    </div>
  </div>

  <div id="tooltip">
    <div class="tt-date" id="tt-date"></div>
    <div class="tt-val"><span id="tt-num"></span><span class="tt-tier" id="tt-tier"></span></div>
    <div class="tt-sub" id="tt-sub"></div>
  </div>

<script>
const METRICS = __METRICS_JSON__;
const CONFIG = __CONFIG_JSON__;
const CHIBI_SRC = __CHIBI_SRC__;
const BF_SRC = __BF_SRC__;

const PALETTES = {
  dark: {
    slabTop: "#182243", slabLeft: "#111934", slabRight: "#0c1228", slabStroke: "rgba(147,197,253,0.34)",
    shadow: "rgba(7,10,24,0.48)",
    label: "rgba(191,219,254,0.86)",
    gridLine: "rgba(196,181,253,0.08)",
    bevel: "rgba(255,255,255,0.44)",
    hoverRim: "#ffffff",
    prisms: {
      NONE: ["#212c52", "#182140", "#121933"],
      FIRST_QUARTILE: ["#8b9cf9", "#6d7fe8", "#5566cc"],
      SECOND_QUARTILE: ["#7dd3fc", "#49b2f5", "#2d90d6"],
      THIRD_QUARTILE: ["#7bf0df", "#3cd2be", "#24ad9c"],
      FOURTH_QUARTILE: ["#ffe4f2", "#f5a3d0", "#c882d6"],
    },
    tiers: {
      NONE: ["DORMANT", "#1e294e", "#9eb0d4"],
      FIRST_QUARTILE: ["TWILIGHT", "#2c346b", "#c7d2fe"],
      SECOND_QUARTILE: ["STAR SKY", "#173c63", "#bae6fd"],
      THIRD_QUARTILE: ["FIREFLY", "#134747", "#99f6e4"],
      FOURTH_QUARTILE: ["SAKURA FLARE", "#5b2458", "#ffe4f2"],
    },
    motes: ["#bae6fd", "#93c5fd", "#99f6e4", "#ddd6fe", "#fbcfe8"]
  },
  light: {
    slabTop: "#eef3fc", slabLeft: "#dfe8f7", slabRight: "#cfdcf0", slabStroke: "rgba(165,188,224,0.55)",
    shadow: "rgba(180,195,224,0.34)",
    label: "rgba(76,92,133,0.88)",
    gridLine: "rgba(129,140,248,0.08)",
    bevel: "rgba(255,255,255,0.68)",
    hoverRim: "#1e2540",
    prisms: {
      NONE: ["#e4ebf8", "#d5dff2", "#c5d2ea"],
      FIRST_QUARTILE: ["#a5b4fc", "#818cf8", "#6366f1"],
      SECOND_QUARTILE: ["#7dd3fc", "#38bdf8", "#0284c7"],
      THIRD_QUARTILE: ["#5eead4", "#2dd4bf", "#0d9488"],
      FOURTH_QUARTILE: ["#fbcfe8", "#f472b6", "#c084fc"],
    },
    tiers: {
      NONE: ["DORMANT", "#e2e8f0", "#475569"],
      FIRST_QUARTILE: ["TWILIGHT", "#e0e7ff", "#4338ca"],
      SECOND_QUARTILE: ["STAR SKY", "#e0f2fe", "#0369a1"],
      THIRD_QUARTILE: ["FIREFLY", "#ccfbf1", "#0f766e"],
      FOURTH_QUARTILE: ["SAKURA FLARE", "#fce7f3", "#be185d"],
    },
    motes: ["#60a5fa", "#818cf8", "#2dd4bf", "#c084fc", "#f472b6"]
  }
};

const WEEKDAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
const MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"];

// Hydrate HUD metadata
document.getElementById("id-name").textContent = METRICS.name || CONFIG.display_name || "Firefly";
document.getElementById("id-handle").textContent = "@" + METRICS.username;
document.getElementById("id-tagline").textContent = CONFIG.tagline || "Interactive 3D Firefly Terrain";
document.getElementById("btn-github").href = "https://github.com/" + METRICS.username;
document.getElementById("st-total").textContent = (METRICS.total_contributions || 0).toLocaleString();
document.getElementById("st-peak").textContent = (METRICS.peak_day?.count || 0).toLocaleString();
document.getElementById("st-active").textContent = (METRICS.active_days || 0) + "d";
document.getElementById("st-streak").textContent = (METRICS.longest_streak || 0) + "d";
document.getElementById("ins-synced").textContent = METRICS.generated_at || "—";

if (METRICS.avatar_data_uri) {
  const img = document.createElement("img");
  img.src = METRICS.avatar_data_uri;
  img.alt = METRICS.username;
  document.getElementById("avatar-box").appendChild(img);
}
const chibiEl = document.getElementById("chibi-img");
const bfEl = document.getElementById("bf-img");
if (CHIBI_SRC) {
  chibiEl.src = CHIBI_SRC;
} else {
  chibiEl.style.display = "none";
}
if (BF_SRC) {
  bfEl.src = BF_SRC;
} else {
  bfEl.style.display = "none";
}

// Flatten 53x7 cells
const weeks = (METRICS.weeks || []).slice(-53);
const W_COUNT = weeks.length;
const D_COUNT = 7;
const peakCount = Math.max(METRICS.peak_day?.count || 1, 1);

const cells = [];
const monthStats = new Map();
const monthAnchors = [];
const seenMonths = new Set();

weeks.forEach((w, wi) => {
  const days = w.days || [];
  const weekTotal = days.reduce((s, d) => s + (d.count || 0), 0);
  if (days.length) {
    const ref = days[days.length - 1].date;
    const dt = new Date(ref + "T00:00:00Z");
    const mk = dt.getUTCFullYear() + "-" + dt.getUTCMonth();
    if (!seenMonths.has(mk)) {
      seenMonths.add(mk);
      monthAnchors.push({ wi, label: MONTHS[dt.getUTCMonth()], monthIdx: dt.getUTCMonth(), key: mk });
    }
  }
  days.slice(0, 7).forEach((d, di) => {
    const dt = new Date(d.date + "T00:00:00Z");
    const mIdx = dt.getUTCMonth();
    const mKey = dt.getUTCFullYear() + "-" + mIdx;
    const prev = monthStats.get(mKey) || { total: 0, peak: 0, peakDate: "", label: MONTHS[mIdx], active: 0 };
    prev.total += d.count;
    if (d.count > 0) prev.active += 1;
    if (d.count > prev.peak) { prev.peak = d.count; prev.peakDate = d.date; }
    monthStats.set(mKey, prev);

    const norm = d.count > 0 ? Math.log1p(d.count) / Math.log1p(Math.max(peakCount, 10)) : 0;
    const baseH = d.count > 0 ? (0.45 + 3.6 * Math.pow(norm, 0.88)) : 0.14;
    cells.push({
      wi, di,
      cx: wi - (W_COUNT - 1) / 2,
      cz: di - (D_COUNT - 1) / 2,
      date: d.date,
      weekday: WEEKDAYS[dt.getUTCDay()],
      count: d.count,
      level: d.level || "NONE",
      weekTotal,
      monthKey: mKey,
      baseH,
      lift: 0
    });
  });
});

// Build Month Filter Bar
const monthBar = document.getElementById("month-bar");
let selectedMonth = "ALL";
function addMonthBtn(key, label) {
  const b = document.createElement("button");
  b.className = "month-btn" + (key === "ALL" ? " active" : "");
  b.textContent = label;
  b.dataset.mkey = key;
  b.onclick = () => {
    selectedMonth = key;
    document.querySelectorAll("#month-bar .month-btn").forEach(el => el.classList.toggle("active", el.dataset.mkey === key));
    if (key !== "ALL") {
      const st = monthStats.get(key);
      if (st) {
        updateInspector(st.label + " 月度聚焦", st.total.toLocaleString() + " contributions", `${st.active} 活跃日 · 单日峰值 ${st.peak} (${st.peakDate || "—"})`, "MONTH FOCUS");
      }
    } else if (!lockedCell) {
      resetInspector();
    }
  };
  monthBar.appendChild(b);
}
addMonthBtn("ALL", "ALL");
monthAnchors.forEach(a => addMonthBtn(a.key, a.label));

// Camera & Interaction State (default to SP Firefly Dark Starlight; one-click switch to Pearl Light)
const state = {
  theme: "dark",
  yaw: 0.34,
  pitch: 0.54,
  targetYaw: 0.34,
  targetPitch: 0.54,
  zoom: 1.04,
  targetZoom: 1.04,
  heightScale: 1.12,
  autoOrbit: false,
  dragging: false,
  lastX: 0,
  lastY: 0,
  dragDist: 0,
  mouseX: -999,
  mouseY: -999,
  showChibi: true
};

let hoveredCell = null;
let lockedCell = null;
let renderedHits = []; // top-most first after sorting

function applyTheme() {
  document.body.classList.toggle("light", state.theme === "light");
  document.getElementById("btn-theme").textContent = state.theme === "dark" ? "🌙 暗色" : "☀️ 亮色";
}
applyTheme();

document.getElementById("btn-theme").onclick = () => {
  state.theme = state.theme === "dark" ? "light" : "dark";
  applyTheme();
};
document.getElementById("btn-chibi").onclick = (e) => {
  state.showChibi = !state.showChibi;
  e.currentTarget.classList.toggle("active", state.showChibi);
  chibiEl.classList.toggle("hidden", !state.showChibi);
  bfEl.classList.toggle("hidden", !state.showChibi);
};
document.getElementById("height-slider").oninput = (e) => {
  state.heightScale = parseFloat(e.target.value);
};
document.querySelectorAll("[data-cam]").forEach(btn => {
  btn.onclick = () => {
    document.querySelectorAll("[data-cam]").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
    const mode = btn.dataset.cam;
    if (mode === "iso") { state.targetYaw = 0.34; state.targetPitch = 0.54; state.targetZoom = 1.04; }
    if (mode === "top") { state.targetYaw = 0.04; state.targetPitch = 1.30; state.targetZoom = 0.98; }
    if (mode === "low") { state.targetYaw = 0.48; state.targetPitch = 0.28; state.targetZoom = 1.16; }
  };
});
const orbitBtn = document.getElementById("btn-orbit");
orbitBtn.onclick = () => {
  state.autoOrbit = !state.autoOrbit;
  orbitBtn.classList.toggle("active", state.autoOrbit);
};
document.getElementById("btn-reset").onclick = () => {
  state.targetYaw = 0.34; state.targetPitch = 0.54; state.targetZoom = 1.04;
  state.heightScale = 1.12;
  document.getElementById("height-slider").value = "1.12";
  state.autoOrbit = false;
  orbitBtn.classList.remove("active");
  lockedCell = null;
  document.getElementById("btn-unlock").style.display = "none";
  resetInspector();
};
document.getElementById("btn-unlock").onclick = () => {
  lockedCell = null;
  document.getElementById("btn-unlock").style.display = "none";
  resetInspector();
};

function updateInspector(dateStr, countStr, metaStr, kicker = "DAY INSPECTOR") {
  document.getElementById("ins-kicker").textContent = kicker;
  document.getElementById("ins-date").textContent = dateStr;
  document.getElementById("ins-count").textContent = countStr;
  document.getElementById("ins-meta").textContent = metaStr;
}
function resetInspector() {
  document.getElementById("ins-kicker").textContent = "DAY INSPECTOR";
  document.getElementById("ins-date").textContent = "悬停或点击任意晶柱查看详情";
  document.getElementById("ins-count").textContent = (METRICS.total_contributions || 0).toLocaleString() + " total";
  document.getElementById("ins-meta").textContent = "同步时间：" + (METRICS.generated_at || "—");
}
resetInspector();

// Ambient floating Firefly motes
const motes = Array.from({ length: 42 }, (_, i) => ({
  x: Math.random(),
  y: Math.random(),
  r: 1.2 + Math.random() * 2.4,
  vx: (Math.random() - 0.5) * 0.00018,
  vy: -0.00012 - Math.random() * 0.00022,
  phase: Math.random() * Math.PI * 2,
  ci: i % 5
}));

// Canvas setup
const canvas = document.getElementById("scene");
const ctx = canvas.getContext("2d");
let vw = 0, vh = 0, dpr = 1;
function resize() {
  dpr = Math.min(window.devicePixelRatio || 1, 2);
  vw = window.innerWidth;
  vh = window.innerHeight;
  canvas.width = Math.floor(vw * dpr);
  canvas.height = Math.floor(vh * dpr);
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
}
window.addEventListener("resize", resize);
resize();

// Pointer controls
canvas.addEventListener("pointerdown", (e) => {
  state.dragging = true;
  state.lastX = e.clientX;
  state.lastY = e.clientY;
  state.dragDist = 0;
  state.autoOrbit = false;
  orbitBtn.classList.remove("active");
  canvas.classList.add("dragging");
  canvas.setPointerCapture(e.pointerId);
});
canvas.addEventListener("pointermove", (e) => {
  state.mouseX = e.clientX;
  state.mouseY = e.clientY;
  if (state.dragging) {
    const dx = e.clientX - state.lastX;
    const dy = e.clientY - state.lastY;
    state.lastX = e.clientX;
    state.lastY = e.clientY;
    state.dragDist += Math.hypot(dx, dy);
    state.targetYaw += dx * 0.0065;
    state.targetPitch = Math.max(0.24, Math.min(1.42, state.targetPitch + dy * 0.0055));
  }
});
canvas.addEventListener("pointerup", (e) => {
  if (state.dragging && state.dragDist < 6) {
    // Click to lock / unlock hovered prism
    if (hoveredCell) {
      lockedCell = hoveredCell;
      document.getElementById("btn-unlock").style.display = "inline-block";
      const tier = PALETTES[state.theme].tiers[lockedCell.level]?.[0] || lockedCell.level;
      updateInspector(
        `${lockedCell.date} · ${lockedCell.weekday}`,
        `${lockedCell.count} contributions`,
        `当周累计 ${lockedCell.weekTotal} · 等级 ${tier}`,
        "LOCKED WEEK"
      );
    } else if (lockedCell) {
      lockedCell = null;
      document.getElementById("btn-unlock").style.display = "none";
      resetInspector();
    }
  }
  state.dragging = false;
  canvas.classList.remove("dragging");
});
canvas.addEventListener("pointerleave", () => {
  state.mouseX = -999;
  state.mouseY = -999;
});
canvas.addEventListener("wheel", (e) => {
  e.preventDefault();
  const delta = e.deltaY > 0 ? -0.09 : 0.09;
  state.targetZoom = Math.max(0.62, Math.min(2.25, state.targetZoom + delta));
}, { passive: false });

window.addEventListener("keydown", (e) => {
  if (e.code === "Space") { e.preventDefault(); orbitBtn.click(); }
  if (e.key === "r" || e.key === "R") document.getElementById("btn-reset").click();
  if (e.key === "t" || e.key === "T") document.getElementById("btn-theme").click();
  if (e.key === "Escape" && lockedCell) document.getElementById("btn-unlock").click();
});

// Right-handed 3D Projection: +rz points TOWARD the viewer (larger rz = closer, lower on screen)
function project(x, y, z, cosY, sinY, cosP, sinP, scale, cx, cy) {
  const rx = x * cosY - z * sinY;
  const rz1 = x * sinY + z * cosY;
  const ry = y * cosP - rz1 * sinP;
  const rz = y * sinP + rz1 * cosP;
  const persp = 1 / Math.max(0.45, 1 - rz * 0.0075);
  return {
    sx: cx + rx * scale * persp,
    sy: cy - ry * scale * persp,
    depth: rz
  };
}

function pointInPoly(px, py, pts) {
  let inside = false;
  for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) {
    const xi = pts[i].sx, yi = pts[i].sy;
    const xj = pts[j].sx, yj = pts[j].sy;
    const intersect = ((yi > py) !== (yj > py)) && (px < ((xj - xi) * (py - yi)) / (yj - yi + 1e-9) + xi);
    if (intersect) inside = !inside;
  }
  return inside;
}

function drawPoly(pts, fill, stroke, lineWidth = 0.7) {
  ctx.beginPath();
  ctx.moveTo(pts[0].sx, pts[0].sy);
  for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i].sx, pts[i].sy);
  ctx.closePath();
  if (fill) { ctx.fillStyle = fill; ctx.fill(); }
  if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lineWidth; ctx.stroke(); }
}

const tooltip = document.getElementById("tooltip");

function renderFrame(now) {
  requestAnimationFrame(renderFrame);
  const t = now * 0.001;
  const pal = PALETTES[state.theme];

  if (state.autoOrbit && !state.dragging) {
    state.targetYaw += 0.0038;
  }
  state.yaw += (state.targetYaw - state.yaw) * 0.11;
  state.pitch += (state.targetPitch - state.pitch) * 0.11;
  state.zoom += (state.targetZoom - state.zoom) * 0.12;

  ctx.clearRect(0, 0, vw, vh);

  // Soft anime starlight aurora blooms + gentle twilight cloud mist
  const g1 = ctx.createRadialGradient(vw * 0.45, vh * 0.42, 20, vw * 0.45, vh * 0.42, Math.max(vw, vh) * 0.50);
  g1.addColorStop(0, state.theme === "dark" ? "rgba(125,211,252,0.14)" : "rgba(125,211,252,0.18)");
  g1.addColorStop(0.50, state.theme === "dark" ? "rgba(196,181,253,0.09)" : "rgba(196,181,253,0.12)");
  g1.addColorStop(1, "rgba(0,0,0,0)");
  ctx.fillStyle = g1;
  ctx.fillRect(0, 0, vw, vh);

  const g2 = ctx.createRadialGradient(vw * 0.78, vh * 0.24, 10, vw * 0.78, vh * 0.24, Math.max(vw, vh) * 0.36);
  g2.addColorStop(0, state.theme === "dark" ? "rgba(251,207,232,0.10)" : "rgba(249,168,212,0.15)");
  g2.addColorStop(1, "rgba(0,0,0,0)");
  ctx.fillStyle = g2;
  ctx.fillRect(0, 0, vw, vh);

  // Twinkling anime 4-point star sparkles & soft bokeh firefly motes
  for (const m of motes) {
    m.x = (m.x + m.vx + 1) % 1;
    m.y = (m.y + m.vy + 1) % 1;
    const pulse = 0.35 + 0.65 * (0.5 + 0.5 * Math.sin(t * 1.9 + m.phase));
    const mx = m.x * vw, my = m.y * vh;
    ctx.globalAlpha = pulse * (state.theme === "dark" ? 0.38 : 0.28);
    ctx.fillStyle = pal.motes[m.ci];
    ctx.beginPath();
    ctx.arc(mx, my, m.r * 3.8, 0, Math.PI * 2);
    ctx.fill();
    if (m.ci === 0 || m.ci === 4) {
      // 4-point star twinkle
      const sr = m.r * 2.4;
      ctx.globalAlpha = pulse * 0.9;
      ctx.fillStyle = state.theme === "dark" ? "#ffffff" : pal.motes[m.ci];
      ctx.beginPath();
      ctx.moveTo(mx, my - sr); ctx.lineTo(mx + sr * 0.22, my - sr * 0.22);
      ctx.lineTo(mx + sr, my); ctx.lineTo(mx + sr * 0.22, my + sr * 0.22);
      ctx.lineTo(mx, my + sr); ctx.lineTo(mx - sr * 0.22, my + sr * 0.22);
      ctx.lineTo(mx - sr, my); ctx.lineTo(mx - sr * 0.22, my - sr * 0.22);
      ctx.closePath();
      ctx.fill();
    } else {
      ctx.globalAlpha = pulse * 0.88;
      ctx.beginPath();
      ctx.arc(mx, my, m.r * 0.95, 0, Math.PI * 2);
      ctx.fill();
    }
  }
  ctx.globalAlpha = 1;

  const cosY = Math.cos(state.yaw), sinY = Math.sin(state.yaw);
  const cosP = Math.cos(state.pitch), sinP = Math.sin(state.pitch);
  const baseScale = Math.min(vw / 58, vh / 26) * state.zoom;
  const cx = vw * 0.5;
  const cy = vh * 0.54;

  const P = (x, y, z) => project(x, y, z, cosY, sinY, cosP, sinP, baseScale, cx, cy);

  // Draw floating isometric base platform slab
  const sx0 = -W_COUNT / 2 - 0.5, sx1 = W_COUNT / 2 + 0.5;
  const sz0 = -D_COUNT / 2 - 0.5, sz1 = D_COUNT / 2 + 0.5;
  const slabH = -0.65;
  const shPts = [P(sx0, slabH - 0.45, sz0), P(sx1, slabH - 0.45, sz0), P(sx1, slabH - 0.45, sz1), P(sx0, slabH - 0.45, sz1)];
  drawPoly(shPts, pal.shadow, null);

  const st0 = P(sx0, 0, sz0), st1 = P(sx1, 0, sz0), st2 = P(sx1, 0, sz1), st3 = P(sx0, 0, sz1);
  const sb0 = P(sx0, slabH, sz0), sb1 = P(sx1, slabH, sz0), sb2 = P(sx1, slabH, sz1), sb3 = P(sx0, slabH, sz1);

  // Draw back-to-front visible slab side walls (smaller depth = farther back, larger depth = closer front)
  const slabSides = [
    { pts: [st0, st1, sb1, sb0], depth: (st0.depth + st1.depth) / 2, col: pal.slabLeft },
    { pts: [st1, st2, sb2, sb1], depth: (st1.depth + st2.depth) / 2, col: pal.slabRight },
    { pts: [st2, st3, sb3, sb2], depth: (st2.depth + st3.depth) / 2, col: pal.slabLeft },
    { pts: [st3, st0, sb0, sb3], depth: (st3.depth + st0.depth) / 2, col: pal.slabRight },
  ].sort((a, b) => a.depth - b.depth);
  slabSides.forEach(s => drawPoly(s.pts, s.col, null));
  drawPoly([st0, st1, st2, st3], pal.slabTop, pal.slabStroke, 1.0);

  // Sort prisms strictly back-to-front (smallest rz1 first -> largest rz1 last)
  const drawList = cells.map(c => {
    const rotZ = c.cx * sinY + c.cz * cosY;
    return { c, depth: rotZ };
  }).sort((a, b) => a.depth - b.depth);

  // Viewer is at +Z in rotated space; a vertical face is visible iff its rotated normal nz > 0
  const showPosX = sinY >= 0;
  const showNegX = sinY < 0;
  const showPosZ = cosY >= 0;
  const showNegZ = cosY < 0;

  const half = 0.41;
  const newHits = [];

  for (const item of drawList) {
    const c = item.c;
    const isHovered = hoveredCell === c;
    const isLocked = lockedCell === c;
    const inLockedWeek = lockedCell && lockedCell.wi === c.wi;
    const monthDim = selectedMonth !== "ALL" && c.monthKey !== selectedMonth;

    const targetLift = isHovered ? 0.34 : (isLocked ? 0.24 : 0);
    c.lift += (targetLift - c.lift) * 0.22;

    const h = (c.count > 0 ? c.baseH * state.heightScale : c.baseH) + c.lift;
    const x0 = c.cx - half, x1 = c.cx + half;
    const z0 = c.cz - half, z1 = c.cz + half;

    const b0 = P(x0, 0, z0), b1 = P(x1, 0, z0), b2 = P(x1, 0, z1), b3 = P(x0, 0, z1);
    const t0 = P(x0, h, z0), t1 = P(x1, h, z0), t2 = P(x1, h, z1), t3 = P(x0, h, z1);

    const [colTop, colLeft, colRight] = pal.prisms[c.level] || pal.prisms.NONE;
    ctx.globalAlpha = monthDim ? 0.22 : (lockedCell && !inLockedWeek ? 0.52 : 1.0);

    const faces = [];
    if (showNegZ) { const f = [t0, t1, b1, b0]; drawPoly(f, colLeft, null); faces.push(f); }
    if (showPosZ) { const f = [t3, t2, b2, b3]; drawPoly(f, colLeft, null); faces.push(f); }
    if (showPosX) { const f = [t1, t2, b2, b1]; drawPoly(f, colRight, null); faces.push(f); }
    if (showNegX) { const f = [t0, t3, b3, b0]; drawPoly(f, colRight, null); faces.push(f); }

    const topPoly = [t0, t1, t2, t3];
    const strokeCol = (isHovered || isLocked) ? pal.hoverRim : (c.count > 0 ? pal.bevel : null);
    drawPoly(topPoly, colTop, strokeCol, (isHovered || isLocked) ? 1.8 : 0.55);
    faces.push(topPoly);

    // Peak flare sparkle cap (soft sakura-pearl glow)
    if (c.level === "FOURTH_QUARTILE" && !monthDim) {
      const midX = (t0.sx + t2.sx) * 0.5;
      const midY = (t0.sy + t2.sy) * 0.5;
      const r = (4 + 2 * Math.sin(t * 2.6 + c.wi)) * state.zoom;
      ctx.save();
      ctx.globalAlpha = 0.52;
      ctx.fillStyle = "#fbcfe8";
      ctx.beginPath();
      ctx.arc(midX, midY, r * 1.9, 0, Math.PI * 2);
      ctx.fill();
      ctx.globalAlpha = 0.96;
      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.arc(midX, midY, r * 0.55, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    }

    if (!monthDim) {
      newHits.push({ c, faces });
    }
  }
  ctx.globalAlpha = 1;

  // Draw floating month labels along the frontmost edge
  ctx.font = `700 ${Math.max(9, Math.round(10 * Math.min(1.15, state.zoom)))}px ui-monospace, SFMono-Regular, Consolas, monospace`;
  ctx.textAlign = "center";
  ctx.fillStyle = pal.label;
  const labelZ = showPosZ ? sz1 + 1.05 : sz0 - 1.05;
  for (const a of monthAnchors) {
    const pt = P(a.wi - (W_COUNT - 1) / 2, -0.2, labelZ);
    ctx.fillText(a.label, pt.sx, pt.sy);
  }

  // Hit-test front-to-back (reverse of painter order)
  renderedHits = newHits;
  let found = null;
  if (!state.dragging && state.mouseX > -500) {
    for (let i = renderedHits.length - 1; i >= 0; i--) {
      const h = renderedHits[i];
      for (const poly of h.faces) {
        if (pointInPoly(state.mouseX, state.mouseY, poly)) {
          found = h.c;
          break;
        }
      }
      if (found) break;
    }
  }

  if (found !== hoveredCell) {
    hoveredCell = found;
    canvas.classList.toggle("pointing", !!hoveredCell);
    if (hoveredCell && !lockedCell) {
      const tier = pal.tiers[hoveredCell.level]?.[0] || hoveredCell.level;
      updateInspector(
        `${hoveredCell.date} · ${hoveredCell.weekday}`,
        `${hoveredCell.count} contributions`,
        `当周累计 ${hoveredCell.weekTotal} · 等级 ${tier}`
      );
    } else if (!hoveredCell && !lockedCell && selectedMonth === "ALL") {
      resetInspector();
    }
  }

  if (hoveredCell && !state.dragging) {
    const [tLabel, tBg, tFg] = pal.tiers[hoveredCell.level] || pal.tiers.NONE;
    document.getElementById("tt-date").textContent = `${hoveredCell.date} · ${hoveredCell.weekday}`;
    document.getElementById("tt-num").textContent = `${hoveredCell.count} commits`;
    const tierEl = document.getElementById("tt-tier");
    tierEl.textContent = tLabel;
    tierEl.style.background = tBg;
    tierEl.style.color = tFg;
    document.getElementById("tt-sub").textContent = `当周累计：${hoveredCell.weekTotal} contributions`;

    const tx = Math.min(vw - 210, Math.max(12, state.mouseX + 16));
    const ty = Math.min(vh - 105, Math.max(12, state.mouseY - 78));
    tooltip.style.transform = `translate3d(${tx}px, ${ty}px, 0)`;
    tooltip.classList.add("show");
  } else {
    tooltip.classList.remove("show");
  }
}

requestAnimationFrame(renderFrame);
</script>
</body>
</html>
'''


def render_interactive_page(metrics: dict[str, Any], config: dict[str, Any], out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []

    # Copy chibi + real butterfly sprites into dist/ so GitHub Pages serves them cleanly
    chibi_src = ASSETS_DIR / "firefly-chibi.png"
    chibi_rel = "null"
    if chibi_src.exists():
        dst_chibi = out_dir / "firefly-chibi.png"
        shutil.copy2(chibi_src, dst_chibi)
        written.append(dst_chibi)
        chibi_rel = '"firefly-chibi.png"'

    bf_src = ASSETS_DIR / "butterfly-1.png"
    bf_rel = "null"
    if bf_src.exists():
        dst_bf = out_dir / "butterfly-1.png"
        shutil.copy2(bf_src, dst_bf)
        written.append(dst_bf)
        bf_rel = '"butterfly-1.png"'

    # Export clean metrics.json (without giant base64 strings if someone inspects JSON)
    public_metrics = {k: v for k, v in metrics.items() if k != "avatar_data_uri"}
    metrics_json_path = out_dir / "metrics.json"
    metrics_json_path.write_text(
        json.dumps(public_metrics, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    written.append(metrics_json_path)

    # Render standalone zero-dependency interactive index.html
    title = f"{metrics.get('name', 'Firefly')} (@{metrics.get('username', '')})"
    safe_metrics = json.dumps(metrics, ensure_ascii=False).replace("</", "<\\/")
    safe_config = json.dumps(config, ensure_ascii=False).replace("</", "<\\/")
    html_out = (
        HTML_TEMPLATE
        .replace("__TITLE__", title)
        .replace("__METRICS_JSON__", safe_metrics)
        .replace("__CONFIG_JSON__", safe_config)
        .replace("__CHIBI_SRC__", chibi_rel)
        .replace("__BF_SRC__", bf_rel)
    )
    index_path = out_dir / "index.html"
    index_path.write_text(html_out, encoding="utf-8")
    written.append(index_path)

    # Disable Jekyll processing on GitHub Pages for fast direct static serving
    nojekyll = out_dir / ".nojekyll"
    nojekyll.write_text("", encoding="utf-8")
    written.append(nojekyll)

    return written
