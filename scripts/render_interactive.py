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
<meta name="viewport" content="width=device-width, initial-scale=1" />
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
    --focus-ring: #7dd3fc;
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
    --slider-accent: #38bdf8;
    --chibi-shadow: drop-shadow(0 8px 24px rgba(147, 197, 253, 0.42));
    --bf-shadow: drop-shadow(0 4px 16px rgba(186, 230, 253, 0.55));
    --season-chip-bg: rgba(220, 38, 38, 0.20);
    --season-chip-border: rgba(251, 191, 36, 0.55);
    --season-chip-text: #fde68a;
  }
  body.light {
    --bg-0: #fcfdff;
    --bg-1: #f0f6ff;
    --bg-2: #fdf2f8;
    --surface: rgba(255, 255, 255, 0.84);
    --surface-strong: rgba(255, 255, 255, 0.96);
    --border: rgba(199, 214, 242, 0.72);
    --border-accent: rgba(96, 165, 250, 0.56);
    --focus-ring: #2563eb;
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
    --slider-accent: #3b82f6;
  }
  /* Direction A: 焰火流萤 · 守岁星穹 (02.05–02.08 CST) */
  body.chuxi {
    --bg-0: #17060c;
    --bg-1: #2b0b15;
    --bg-2: #39101a;
    --surface: rgba(41, 14, 23, 0.82);
    --surface-strong: rgba(34, 11, 19, 0.96);
    --border: rgba(245, 194, 107, 0.30);
    --border-accent: rgba(251, 191, 36, 0.62);
    --focus-ring: #fbbf24;
    --text: #fff8f6;
    --text-sub: #fde2d8;
    --muted: #d4a6a6;
    --aqua: #fde68a;
    --cyan: #fbbf24;
    --mint: #fbbf24;
    --lilac: #f97316;
    --rose: #fb7185;
    --pill-bg: rgba(52, 18, 29, 0.88);
    --pill-active-bg: linear-gradient(135deg, #ef4444, #f59e0b);
    --pill-active-text: #1a070d;
    --slider-accent: #fbbf24;
    --chibi-shadow: drop-shadow(0 8px 26px rgba(251, 191, 36, 0.45));
    --bf-shadow: drop-shadow(0 4px 16px rgba(253, 230, 138, 0.56));
    --season-chip-bg: rgba(220, 38, 38, 0.24);
    --season-chip-border: rgba(251, 191, 36, 0.55);
    --season-chip-text: #fde68a;
  }
  body.chuxi.light {
    --bg-0: #fffcfc;
    --bg-1: #fff0ef;
    --bg-2: #fff5eb;
    --surface: rgba(255, 255, 255, 0.88);
    --surface-strong: rgba(255, 255, 255, 0.98);
    --border: rgba(243, 181, 181, 0.82);
    --border-accent: rgba(220, 38, 38, 0.54);
    --focus-ring: #dc2626;
    --text: #380d14;
    --text-sub: #6b2832;
    --muted: #803e49;
    --aqua: #b91c1c;
    --cyan: #ad380e;
    --mint: #92400e;
    --lilac: #a8113c;
    --rose: #b91c1c;
    --pill-bg: rgba(255, 243, 242, 0.94);
    --pill-active-bg: linear-gradient(135deg, var(--rose), var(--cyan));
    --pill-active-text: #ffffff;
    --slider-accent: #dc2626;
    --chibi-shadow: drop-shadow(0 8px 22px rgba(220, 38, 38, 0.26));
    --bf-shadow: drop-shadow(0 4px 14px rgba(217, 119, 6, 0.34));
    --season-chip-bg: rgba(220, 38, 38, 0.10);
    --season-chip-border: rgba(220, 38, 38, 0.42);
    --season-chip-text: #b91c1c;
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
  #scene:focus-visible { outline: 3px solid var(--focus-ring); outline-offset: -4px; }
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
    align-items: center;
    flex-wrap: wrap;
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
  .season-chip {
    display: none;
    align-items: center;
    gap: 4px;
    padding: 2px 8px;
    border-radius: 999px;
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 10px;
    font-weight: 700;
    background: var(--season-chip-bg);
    border: 1px solid var(--season-chip-border);
    color: var(--season-chip-text);
  }
  .season-chip.visible { display: inline-flex; }
  .id-sub {
    font-size: 11.5px;
    line-height: 1.38;
    text-wrap: balance;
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
    flex-wrap: wrap;
    align-items: center;
    gap: 8px;
    padding: 8px 10px;
    max-width: 100%;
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
  .btn:hover:not(:disabled) { border-color: var(--border-accent); transform: translateY(-1px); }
  .btn:focus-visible, .month-btn:focus-visible, input[type=range]:focus-visible {
    outline: 2px solid var(--focus-ring);
    outline-offset: 2px;
  }
  .btn.active {
    background: var(--pill-active-bg);
    color: var(--pill-active-text);
    border-color: transparent;
  }
  .btn:disabled, .month-btn:disabled, input[type=range]:disabled {
    opacity: 0.42;
    cursor: not-allowed;
    transform: none;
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
    max-width: min(720px, 100%);
  }
  .deck-bar {
    display: none;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
  }
  .deck-summary {
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 11px;
    font-weight: 700;
    color: var(--text-sub);
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }
  .deck-body {
    display: flex;
    flex-direction: column;
    gap: 8px;
  }
  .hud-bottom.compact .deck-bar { display: flex; }
  .hud-bottom.compact.collapsed .deck-body,
  .hud-bottom.compact.collapsed .inspector { display: none; }
  .hud-bottom.compact.collapsed .control-deck {
    padding: 8px 12px;
    width: 100%;
  }
  .hud-bottom.scrollable {
    display: block;
    overflow-y: auto;
    overscroll-behavior: contain;
    scroll-padding-top: 44px;
    padding: 0 10px 8px;
    background: var(--surface-strong);
    border-radius: 16px;
    pointer-events: auto;
  }
  .scrollable .control-deck { display: contents; }
  .scrollable .deck-bar {
    position: sticky;
    top: 0;
    z-index: 1;
    padding: 6px 0;
    background: var(--bg-1);
  }
  .scrollable .inspector { margin-top: 8px; }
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
  .month-btn:hover:not(:disabled):not(.active) { border-color: var(--border-accent); color: var(--text); }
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
    accent-color: var(--slider-accent);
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

  .state-overlay {
    position: fixed;
    inset: 0;
    display: none;
    align-items: center;
    justify-content: center;
    z-index: 25;
    pointer-events: none;
    padding: 0 24px;
  }
  .state-overlay.visible { display: flex; }
  .state-card {
    max-height: 100%;
    overflow-y: auto;
    max-width: 380px;
    width: 100%;
    padding: 22px 24px;
    text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 10px;
    pointer-events: auto;
  }
  .state-spinner {
    width: 28px;
    height: 28px;
    border-radius: 50%;
    border: 2.5px solid var(--border);
    border-top-color: var(--cyan);
    animation: spin 0.9s linear infinite;
  }
  .state-title {
    font-size: 15px;
    font-weight: 700;
    color: var(--text);
  }
  .state-desc {
    font-size: 12.5px;
    line-height: 1.5;
    color: var(--muted);
  }

  .companions {
    position: fixed;
    right: 18px;
    display: flex;
    align-items: flex-end;
    transform-origin: bottom right;
    pointer-events: none;
    z-index: 12;
    transition: opacity .25s ease;
  }
  .companions.hidden { opacity: 0; }
  .chibi-companion {
    width: 104px;
    filter: var(--chibi-shadow);
    animation: chibiBob 5.8s ease-in-out infinite;
    transition: filter .25s ease;
  }
  .bf-companion {
    margin: 0 -10px 82px 0;
    width: 44px;
    filter: var(--bf-shadow);
    animation: chibiBob 4.6s ease-in-out 0.9s infinite;
    transition: filter .25s ease;
  }
  @keyframes chibiBob {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-8px); }
  }
  @keyframes spin {
    to { transform: rotate(360deg); }
  }
  @media (prefers-reduced-motion: reduce) {
    .chibi-companion, .bf-companion, .state-spinner { animation: none; }
    * { transition: none !important; }
  }
  @media (max-width: 900px), (max-height: 640px) {
    .hud-top { top: 10px; left: 10px; right: 10px; gap: 8px; }
    .hud-bottom { left: 10px; right: 10px; bottom: 10px; gap: 8px; }
    .stats-strip { display: none; }
    .identity { padding: 8px 12px; gap: 10px; max-width: 100%; }
    .avatar-wrap { width: 34px; height: 34px; }
    .id-title { font-size: 14.5px; gap: 6px; }
    .id-sub { font-size: 10.8px; }
    .top-actions { padding: 6px 8px; gap: 6px; }
    .btn { padding: 5px 8px; font-size: 11px; border-radius: 9px; }
    .control-deck { padding: 10px 12px; width: 100%; }
    .inspector { min-width: 0; width: 100%; padding: 9px 12px; }
    .ins-count { font-size: 18px; }
    .companions { right: 10px; }
    .chibi-companion { width: 72px; }
    .bf-companion { width: 30px; margin: 0 -8px 54px 0; }
  }
  @media (min-width: 520px) {
    .scrollable .inspector {
      display: grid;
      grid-template-columns: auto 1fr auto;
      align-items: center;
      gap: 0 12px;
      padding: 3px 10px;
    }
    .scrollable .ins-head { grid-row: 1 / 3; flex-direction: column; gap: 2px; }
    .scrollable .ins-meta { grid-column: 2 / 4; }
    .scrollable .ins-count { font-size: 14px; }
  }
  @media (max-width: 420px) {
    .identity { width: 100%; }
    .top-actions { width: 100%; justify-content: flex-start; gap: 5px; padding: 6px 7px; }
    .btn { padding: 4px 7px; font-size: 10.5px; }
    .month-btn { padding: 3px 6px; font-size: 10px; }
    .companions { right: 8px; }
    .chibi-companion { width: 64px; }
    .bf-companion { width: 26px; margin-right: -6px; }
  }
</style>
</head>
<body>
  <canvas id="scene" role="slider" aria-label="每日贡献地形" aria-describedby="scene-help"></canvas>
  <span id="scene-help" hidden>方向键选择日期，Home 和 End 跳到首尾，回车锁定当周，Esc 取消锁定。</span>

  <div class="hud-top">
    <div class="glass identity">
      <div class="avatar-wrap" id="avatar-box"></div>
      <div>
        <div class="id-title">
          <span id="id-name">Firefly</span>
          <span class="id-handle" id="id-handle">@XiYue-FireFly</span>
          <span class="season-chip" id="season-chip">✦ 除夕 02.05–02.08</span>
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
      <button class="btn active" id="btn-season" style="display:none" aria-pressed="true" title="切换除夕限定 / 星穹默认主题 (F)">🏮 除夕红</button>
      <button class="btn" id="btn-theme" aria-pressed="false" title="切换暗色/亮色主题 (T)">🌙 暗色</button>
      <button class="btn active" id="btn-chibi" aria-pressed="true" title="显示/隐藏流萤小人">🦋 小人</button>
      <a class="btn" id="btn-github" href="https://github.com/XiYue-FireFly" target="_blank" rel="noreferrer">← 返回 GitHub</a>
    </div>
  </div>

  <div class="companions" id="companions">
    <img class="bf-companion" id="bf-img" alt="SP Firefly Butterfly" />
    <img class="chibi-companion" id="chibi-img" alt="SP Firefly Chibi" />
  </div>

  <div class="state-overlay visible" id="state-overlay" role="status" aria-live="polite">
    <div class="glass state-card" id="state-card">
      <div class="state-spinner" id="state-spinner"></div>
      <div class="state-title" id="state-title">正在点亮 3D 贡献地形…</div>
      <div class="state-desc" id="state-desc">正在加载流萤星海坐标与年度提交数据</div>
      <button class="btn" id="btn-retry" style="display:none">重新加载</button>
    </div>
  </div>

  <div class="hud-bottom" id="hud-bottom">
    <div class="glass control-deck">
      <div class="deck-bar">
        <span class="deck-summary" id="deck-summary">3D 控制台</span>
        <button class="btn" id="btn-deck-toggle" aria-expanded="true">收起控制</button>
      </div>
      <div class="deck-body" id="deck-body">
        <div class="row">
          <span class="row-label">Camera</span>
          <button class="btn active" data-cam="iso" aria-pressed="true">45° 等距</button>
          <button class="btn" data-cam="top" aria-pressed="false">星海俯视</button>
          <button class="btn" data-cam="low" aria-pressed="false">低空仰望</button>
          <button class="btn" id="btn-orbit" aria-pressed="false">⟳ 自动巡航</button>
          <button class="btn" id="btn-reset" title="重置视角 (R)">复位</button>
          <label class="slider-wrap">
            <span>高度</span>
            <input id="height-slider" type="range" min="0.5" max="2.0" step="0.05" value="1.10" aria-label="棱柱高度缩放" />
          </label>
        </div>
        <div class="row" id="month-bar">
          <span class="row-label">Month</span>
        </div>
        <div class="hint-bar">🖱️ 左键拖拽 360° 旋转 · 滚轮缩放 · 悬停查看每日提交 · 轻触柱体锁周 · 方向键选日，回车锁周 · [Space] 巡航 · [R] 复位</div>
      </div>
    </div>

    <div class="glass inspector" id="inspector">
      <div class="ins-head">
        <span class="ins-kicker" id="ins-kicker">DAY INSPECTOR</span>
        <button class="month-btn" id="btn-unlock" hidden>取消锁定</button>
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
const BUILD_SEASONAL = __BUILD_SEASONAL_JSON__;
const CHIBI_SRC = __CHIBI_SRC__;
const BF_SRC = __BF_SRC__;

const PALETTES = {
  starlight: {
    dark: {
      slabTop: "#182243", slabLeft: "#111934", slabRight: "#0c1228", slabStroke: "rgba(147,197,253,0.34)",
      shadow: "rgba(7,10,24,0.48)",
      label: "rgba(191,219,254,0.86)",
      gridLine: "rgba(196,181,253,0.08)",
      bevel: "rgba(255,255,255,0.44)",
      hoverRim: "#ffffff",
      bloom1: ["rgba(125,211,252,0.14)", "rgba(196,181,253,0.09)"],
      bloom2: "rgba(251,207,232,0.10)",
      flareGlow: "#fbcfe8",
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
      bloom1: ["rgba(125,211,252,0.18)", "rgba(196,181,253,0.12)"],
      bloom2: "rgba(249,168,212,0.15)",
      flareGlow: "#f472b6",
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
  },
  chuxi: {
    dark: {
      slabTop: "#33121b", slabLeft: "#240b13", slabRight: "#19070d", slabStroke: "rgba(245,194,107,0.42)",
      shadow: "rgba(12,3,6,0.52)",
      label: "rgba(253,226,216,0.88)",
      gridLine: "rgba(251,191,36,0.10)",
      bevel: "rgba(255,251,235,0.44)",
      hoverRim: "#fde68a",
      bloom1: ["rgba(239,68,68,0.18)", "rgba(245,158,11,0.11)"],
      bloom2: "rgba(251,113,133,0.13)",
      flareGlow: "#fbbf24",
      prisms: {
        NONE: ["#3a1621", "#2a0f18", "#1e0a11"],
        FIRST_QUARTILE: ["#991b1b", "#7f1d1d", "#5c1414"],
        SECOND_QUARTILE: ["#e11d48", "#be123c", "#9f1239"],
        THIRD_QUARTILE: ["#f97316", "#ea580c", "#c2410c"],
        FOURTH_QUARTILE: ["#fef3c7", "#fbbf24", "#d97706"],
      },
      tiers: {
        NONE: ["DORMANT", "#3a1621", "#cca3a3"],
        FIRST_QUARTILE: ["LANTERN", "#5c1414", "#fecaca"],
        SECOND_QUARTILE: ["VERMILION", "#7f1d1d", "#fda4af"],
        THIRD_QUARTILE: ["EMBER", "#7c2d12", "#fed7aa"],
        FOURTH_QUARTILE: ["FIREWORK", "#78350f", "#fef3c7"],
      },
      motes: ["#fde68a", "#fbbf24", "#fb7185", "#ef4444", "#fed7aa"],
      fireworks: ["#fbbf24", "#fb7185", "#ef4444", "#fde68a"]
    },
    light: {
      slabTop: "#fceceb", slabLeft: "#f6dad9", slabRight: "#ebc5c4", slabStroke: "rgba(227,158,158,0.62)",
      shadow: "rgba(228,184,186,0.38)",
      label: "rgba(107,40,50,0.88)",
      gridLine: "rgba(220,38,38,0.08)",
      bevel: "rgba(255,255,255,0.72)",
      hoverRim: "#991b1b",
      bloom1: ["rgba(252,165,165,0.22)", "rgba(252,211,77,0.14)"],
      bloom2: "rgba(253,164,175,0.18)",
      flareGlow: "#f59e0b",
      prisms: {
        NONE: ["#f7e2e2", "#edd0d0", "#e2bcbc"],
        FIRST_QUARTILE: ["#fda4af", "#fb7185", "#e11d48"],
        SECOND_QUARTILE: ["#f87171", "#ef4444", "#dc2626"],
        THIRD_QUARTILE: ["#fb923c", "#f97316", "#ea580c"],
        FOURTH_QUARTILE: ["#fde68a", "#f59e0b", "#b45309"],
      },
      tiers: {
        NONE: ["DORMANT", "#f7e2e2", "#803e49"],
        FIRST_QUARTILE: ["LANTERN", "#ffe4e6", "#be123c"],
        SECOND_QUARTILE: ["VERMILION", "#fee2e2", "#b91c1c"],
        THIRD_QUARTILE: ["EMBER", "#ffedd5", "#ad380e"],
        FOURTH_QUARTILE: ["FIREWORK", "#fef3c7", "#92400e"],
      },
      motes: ["#ef4444", "#f59e0b", "#f43f5e", "#ea580c", "#fbbf24"],
      fireworks: ["#dc2626", "#f59e0b", "#e11d48", "#ea580c"]
    }
  }
};

const WEEKDAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
const MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"];
const motionPreference = window.matchMedia("(prefers-reduced-motion: reduce)");
let reducedMotion = motionPreference.matches;

const params = new URLSearchParams(window.location.search);
const forcedState = (params.get("state") || "").toLowerCase();

function previewMonthDay(raw) {
  // Local dates and naive timestamps denote Beijing time. URLSearchParams
  // decodes a literal + in an offset as a space.
  const value = raw.trim().replace(/(\d) (\d{2}:?\d{2})$/, "$1+$2");
  if (/T| /.test(value) && /(?:Z|[+-]\d{2}:?\d{2})$/i.test(value)) {
    const instant = Date.parse(value.replace(" ", "T"));
    if (Number.isFinite(instant)) {
      const beijing = new Date(instant + 8 * 3600_000);
      return { month: beijing.getUTCMonth() + 1, day: beijing.getUTCDate() };
    }
    return null;
  }
  const match = /^(?:\d{4})-(\d{2})-(\d{2})/.exec(value);
  return match && { month: Number(match[1]), day: Number(match[2]) };
}

function chuxiWindowUtcForYear(year, entry) {
  // Asia/Shanghai is fixed UTC+8: start_day 00:00 CST = (start_day - 1) 16:00 UTC
  // end_day 23:59:59.999 CST = end_day 16:00 UTC (exclusive)
  const start = Date.UTC(year, (entry.start_month || 2) - 1, (entry.start_day || 5) - 1, 16, 0, 0);
  const end = Date.UTC(year, (entry.end_month || 2) - 1, entry.end_day || 8, 16, 0, 0);
  return { start, end };
}

function nextSeasonalBoundaryMs(entry, nowMs) {
  const year = new Date(nowMs).getUTCFullYear();
  const cur = chuxiWindowUtcForYear(year, entry);
  if (nowMs < cur.start) return cur.start;
  if (nowMs < cur.end) return cur.end;
  return chuxiWindowUtcForYear(year + 1, entry).start;
}

function isInSeasonalWindow(entry, dateOverride, nowMs = Date.now()) {
  if (dateOverride) {
    const { month, day } = dateOverride;
    const cur = month * 100 + day;
    const start = entry.start_month * 100 + entry.start_day;
    const end = entry.end_month * 100 + entry.end_day;
    return start <= end ? (cur >= start && cur <= end) : (cur >= start || cur <= end);
  }
  const year = new Date(nowMs).getUTCFullYear();
  const { start, end } = chuxiWindowUtcForYear(year, entry);
  return nowMs >= start && nowMs < end;
}

function resolveSeasonalConfig(nowMs = Date.now()) {
  const chuxiEntry = (CONFIG.seasonal_themes || []).find(t => t.id === "chuxi") || {
    id: "chuxi",
    timezone: "Asia/Shanghai",
    start_month: 2,
    start_day: 5,
    end_month: 2,
    end_day: 8,
    pill_label: "除夕 02.05–02.08",
    tagline: "愿此行，终抵群星 · 除夕烟火映流萤，代码织就万家灯火"
  };

  const urlTheme = (params.get("theme") || "").toLowerCase();
  const urlDate = previewMonthDay(params.get("date") || "");

  if (urlTheme === "chuxi") return { active: true, available: true, liveClock: false, entry: chuxiEntry };
  if (urlTheme === "starlight" || urlTheme === "default") return { active: false, available: false, liveClock: false, entry: chuxiEntry };

  if (BUILD_SEASONAL.theme_override === "chuxi") return { active: true, available: true, liveClock: false, entry: chuxiEntry };
  if (["default", "starlight", "none", "off"].includes(BUILD_SEASONAL.theme_override)) {
    return { active: false, available: false, liveClock: false, entry: chuxiEntry };
  }

  // Python has already resolved the build override for the SVGs.
  if (!urlDate && BUILD_SEASONAL.date_override) {
    const active = BUILD_SEASONAL.active_id === "chuxi";
    return { active, available: active, liveClock: false, entry: chuxiEntry };
  }
  const inWindow = isInSeasonalWindow(chuxiEntry, urlDate, nowMs);
  return { active: inWindow, available: inWindow, liveClock: !urlDate, entry: chuxiEntry };
}

let seasonalInfo = resolveSeasonalConfig();
const initialMode = (params.get("mode") || "").toLowerCase() === "light" ? "light" : "dark";
let userSeasonalOverride = null;
let seasonalTimerId = null;
let lastSeasonalCheckMs = 0;

// Camera & Interaction State
const heightSlider = document.getElementById("height-slider");
const cameraPresets = {
  iso: { yaw: 0.34, pitch: 0.54, zoom: 1.04 },
  top: { yaw: 0.04, pitch: 1.30, zoom: 0.98 },
  low: { yaw: 0.48, pitch: 0.28, zoom: 1.16 },
};
const state = {
  theme: initialMode,
  seasonal: seasonalInfo.active ? "chuxi" : "starlight",
  seasonalAvailable: seasonalInfo.available,
  ...cameraPresets.iso,
  targetYaw: cameraPresets.iso.yaw,
  targetPitch: cameraPresets.iso.pitch,
  targetZoom: cameraPresets.iso.zoom,
  heightScale: heightSlider.valueAsNumber,
  autoOrbit: false,
  dragging: false,
  lastX: 0,
  lastY: 0,
  dragDist: 0,
  mouseX: -999,
  mouseY: -999,
  showChibi: true,
  uiState: "loading"
};

const seasonBtn = document.getElementById("btn-season");
const seasonChip = document.getElementById("season-chip");
const themeBtn = document.getElementById("btn-theme");
const chibiBtn = document.getElementById("btn-chibi");
const companionsEl = document.getElementById("companions");
const chibiEl = document.getElementById("chibi-img");
const bfEl = document.getElementById("bf-img");
const hudTopEl = document.querySelector(".hud-top");
const hudBottomEl = document.getElementById("hud-bottom");
const deckToggleBtn = document.getElementById("btn-deck-toggle");
const unlockBtn = document.getElementById("btn-unlock");
const deckSummaryEl = document.getElementById("deck-summary");
const stateOverlay = document.getElementById("state-overlay");
const stateCard = document.getElementById("state-card");
const stateSpinner = document.getElementById("state-spinner");
const stateTitle = document.getElementById("state-title");
const stateDesc = document.getElementById("state-desc");
const retryBtn = document.getElementById("btn-retry");

const HUD_GAP = 10;
const MIN_TERRAIN_HEIGHT = 120;
let compactExpanded = false;
let companionHeight = 0;
let safeTop = 0, safeBottom = 0;
let framePending = false;

function requestRender() {
  if (framePending || !ctx) return;
  framePending = true;
  requestAnimationFrame(renderFrame);
}

function syncCompactDeck() {
  const compact = window.innerWidth <= 900 || window.innerHeight <= 640;
  const top = hudTopEl.getBoundingClientRect().bottom + HUD_GAP;
  const scrollTop = hudBottomEl.scrollTop;
  const overlayVisible = stateOverlay.classList.contains("visible");
  hudBottomEl.classList.toggle("compact", compact);

  // Measure the full deck and natural card height, independent of the last layout.
  stateOverlay.style.top = top + "px";
  stateOverlay.style.bottom = "0px";
  deckToggleBtn.style.display = "";
  hudBottomEl.classList.remove("collapsed", "scrollable");
  hudBottomEl.style.maxHeight = "";
  const required = overlayVisible ? stateCard.getBoundingClientRect().height : MIN_TERRAIN_HEIGHT;
  const fits = hudBottomEl.getBoundingClientRect().top - HUD_GAP - top >= required;
  const blocked = overlayVisible && !fits;
  const collapsed = compact && (!compactExpanded || blocked);
  if (compact && blocked) deckToggleBtn.style.display = "none";
  if (compact && !collapsed && !fits) {
    hudBottomEl.classList.add("scrollable");
    hudBottomEl.style.maxHeight = Math.max(96, window.innerHeight - top - MIN_TERRAIN_HEIGHT - 2 * HUD_GAP) + "px";
    hudBottomEl.scrollTop = scrollTop;
  }
  hudBottomEl.classList.toggle("collapsed", collapsed);
  deckToggleBtn.textContent = collapsed ? "展开控制" : "收起控制";
  deckToggleBtn.setAttribute("aria-expanded", String(!collapsed));

  const bottom = hudBottomEl.getBoundingClientRect().top - HUD_GAP;
  stateOverlay.style.bottom = (window.innerHeight - bottom) + "px";
  companionsEl.style.bottom = stateOverlay.style.bottom;
  companionHeight = companionsEl.offsetHeight;
  safeTop = top;
  safeBottom = bottom;
  requestRender();
  if (overlayVisible) positionCompanions(bottom - stateCard.getBoundingClientRect().bottom);
}

function positionCompanions(clearance) {
  // Keep both sprites together, including the 8px bob, with a 6px gap above.
  const scale = Math.min(1, (clearance - 6) / (companionHeight + 8));
  companionsEl.style.visibility = scale < 0.6 ? "hidden" : "";
  companionsEl.style.transform = scale < 0.6 || scale === 1 ? "" : `scale(${scale})`;
}

deckToggleBtn.onclick = () => {
  compactExpanded = !compactExpanded;
  syncCompactDeck();
};

function syncLiveSeasonalWindow() {
  if (!seasonalInfo.liveClock) return;
  const nowMs = Date.now();
  const inWindow = isInSeasonalWindow(seasonalInfo.entry, null, nowMs);
  const changed = inWindow !== state.seasonalAvailable;
  if (changed) {
    state.seasonalAvailable = inWindow;
    if (!inWindow) {
      userSeasonalOverride = null;
      state.seasonal = "starlight";
    } else {
      state.seasonal = userSeasonalOverride || "chuxi";
    }
    applyTheme();
  }
  if (seasonalTimerId !== null) clearTimeout(seasonalTimerId);
  const boundary = nextSeasonalBoundaryMs(seasonalInfo.entry, nowMs);
  const delay = Math.max(50, Math.min(boundary - nowMs + 25, 86_400_000));
  seasonalTimerId = setTimeout(syncLiveSeasonalWindow, delay);
}

function setBalancedTagline(el, text) {
  el.textContent = "";
  const parts = String(text || "").split(" · ");
  parts.forEach((part, idx) => {
    if (idx > 0) {
      const sep = document.createElement("span");
      sep.textContent = " · ";
      el.appendChild(sep);
    }
    const seg = document.createElement("span");
    seg.style.display = "inline-block";
    seg.textContent = part;
    el.appendChild(seg);
  });
}

function applyTheme() {
  const isChuxi = state.seasonal === "chuxi";
  document.body.classList.toggle("chuxi", isChuxi);
  document.body.classList.toggle("light", state.theme === "light");

  themeBtn.textContent = state.theme === "dark" ? "🌙 暗色" : "☀️ 亮色";
  themeBtn.setAttribute("aria-pressed", String(state.theme === "light"));

  seasonChip.textContent = "✦ " + (seasonalInfo.entry.pill_label || "除夕 02.05–02.08");
  seasonChip.classList.toggle("visible", isChuxi);

  if (state.seasonalAvailable) {
    seasonBtn.style.display = "inline-flex";
    seasonBtn.classList.toggle("active", isChuxi);
    seasonBtn.setAttribute("aria-pressed", String(isChuxi));
    seasonBtn.textContent = isChuxi ? "🏮 除夕红" : "✨ 星穹";
  } else {
    seasonBtn.style.display = "none";
  }

  const taglineEl = document.getElementById("id-tagline");
  setBalancedTagline(
    taglineEl,
    isChuxi
      ? (seasonalInfo.entry.tagline || "愿此行，终抵群星 · 除夕烟火映流萤，代码织就万家灯火")
      : (CONFIG.tagline || "Interactive 3D Firefly Terrain")
  );
  if (deckSummaryEl) {
    const totalStr = (safeMetrics?.total_contributions || 0).toLocaleString();
    deckSummaryEl.textContent = `${totalStr} total · ${isChuxi ? "除夕红" : "星穹"} · 拖拽旋转`;
  }
  renderOverlay(isChuxi);
  renderDetails();
  syncCompactDeck();
}

function setControlsDisabled(disabled) {
  document.querySelectorAll("[data-cam], #btn-orbit, #btn-reset, #height-slider, #month-bar .month-btn").forEach(el => {
    el.disabled = disabled;
  });
}

function renderOverlay(isChuxi) {
  const kind = state.uiState;
  stateOverlay.classList.toggle("visible", kind !== "ready");
  if (kind === "ready") return;

  stateSpinner.style.display = kind === "loading" ? "block" : "none";
  retryBtn.style.display = kind === "error" ? "inline-flex" : "none";
  if (kind === "loading") {
    stateTitle.textContent = isChuxi ? "正在点亮除夕烟花地形…" : "正在点亮 3D 贡献地形…";
    stateDesc.textContent = "正在同步年度提交记录与星海坐标…";
  } else if (kind === "empty") {
    stateTitle.textContent = isChuxi ? "除夕辞旧岁 · 暂无贡献记录" : "暂无年度贡献记录";
    stateDesc.textContent = "当前统计窗口内尚无提交柱体，完成新的 GitHub 提交后将自动呈现 3D 地形。";
  } else if (kind === "error") {
    stateTitle.textContent = "无法渲染 3D 贡献地形";
    stateDesc.textContent = "当前浏览器未启用 Canvas 2D 上下文或数据加载异常，请重试或刷新页面。";
  }
}

retryBtn.onclick = () => {
  const clean = new URL(window.location.href);
  clean.searchParams.delete("state");
  window.location.href = clean.toString();
};

// Hydrate HUD metadata
const safeMetrics = (METRICS && typeof METRICS === "object") ? METRICS : null;
document.getElementById("id-name").textContent = safeMetrics?.name || CONFIG.display_name || "Firefly";
document.getElementById("id-handle").textContent = "@" + (safeMetrics?.username || CONFIG.username || "XiYue-FireFly");
document.getElementById("btn-github").href = "https://github.com/" + (safeMetrics?.username || CONFIG.username || "XiYue-FireFly");
document.getElementById("st-total").textContent = (safeMetrics?.total_contributions || 0).toLocaleString();
document.getElementById("st-peak").textContent = (safeMetrics?.peak_day?.count || 0).toLocaleString();
document.getElementById("st-active").textContent = (safeMetrics?.active_days || 0) + "d";
document.getElementById("st-streak").textContent = (safeMetrics?.longest_streak || 0) + "d";
document.getElementById("ins-synced").textContent = safeMetrics?.generated_at || "—";

if (safeMetrics?.avatar_data_uri) {
  const img = document.createElement("img");
  img.src = safeMetrics.avatar_data_uri;
  img.alt = safeMetrics.username || "Avatar";
  document.getElementById("avatar-box").appendChild(img);
}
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
const weeks = forcedState === "empty" ? [] : ((safeMetrics?.weeks || []).slice(-53));
const W_COUNT = weeks.length;
const D_COUNT = 7;
const peakCount = Math.max(safeMetrics?.peak_day?.count || 1, 1);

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
  b.setAttribute("aria-pressed", String(key === "ALL"));
  b.onclick = () => {
    selectedMonth = key;
    if (lockedCell && key !== "ALL" && lockedCell.monthKey !== key) lockedCell = null;
    keyboardCell = null;
    hoveredCell = null;
    document.querySelectorAll("#month-bar .month-btn").forEach(el => {
      const isActive = el.dataset.mkey === key;
      el.classList.toggle("active", isActive);
      el.setAttribute("aria-pressed", String(isActive));
    });
    renderDetails();
  };
  monthBar.appendChild(b);
}
addMonthBtn("ALL", "ALL");
monthAnchors.forEach(a => addMonthBtn(a.key, a.label));

let hoveredCell = null;
let lockedCell = null;
let keyboardCell = null;
let renderedHits = [];

seasonBtn.onclick = () => {
  state.seasonal = state.seasonal === "chuxi" ? "starlight" : "chuxi";
  userSeasonalOverride = state.seasonal;
  applyTheme();
};
themeBtn.onclick = () => {
  state.theme = state.theme === "dark" ? "light" : "dark";
  applyTheme();
};
chibiBtn.onclick = (e) => {
  state.showChibi = !state.showChibi;
  e.currentTarget.classList.toggle("active", state.showChibi);
  e.currentTarget.setAttribute("aria-pressed", String(state.showChibi));
  companionsEl.classList.toggle("hidden", !state.showChibi);
};
heightSlider.oninput = () => {
  state.heightScale = heightSlider.valueAsNumber;
  requestRender();
};
const cameraButtons = document.querySelectorAll("[data-cam]");
function selectCamera(mode) {
  const preset = cameraPresets[mode];
  state.targetYaw = preset.yaw;
  state.targetPitch = preset.pitch;
  state.targetZoom = preset.zoom;
  cameraButtons.forEach(btn => {
    const active = btn.dataset.cam === mode;
    btn.classList.toggle("active", active);
    btn.setAttribute("aria-pressed", String(active));
  });
  requestRender();
}
cameraButtons.forEach(btn => {
  btn.onclick = () => selectCamera(btn.dataset.cam);
});
const orbitBtn = document.getElementById("btn-orbit");
function setOrbit(enabled) {
  state.autoOrbit = enabled && !reducedMotion && state.uiState === "ready";
  orbitBtn.disabled = reducedMotion || state.uiState !== "ready";
  orbitBtn.classList.toggle("active", state.autoOrbit);
  orbitBtn.setAttribute("aria-pressed", String(state.autoOrbit));
}
orbitBtn.onclick = () => setOrbit(!state.autoOrbit);
motionPreference.addEventListener("change", event => {
  reducedMotion = event.matches;
  if (state.autoOrbit) state.targetYaw = state.yaw;
  setOrbit(false);
  requestRender();
});
document.getElementById("btn-reset").onclick = () => {
  selectCamera("iso");
  heightSlider.value = heightSlider.defaultValue;
  state.heightScale = heightSlider.valueAsNumber;
  setOrbit(false);
  lockedCell = null;
  renderDetails();
};
unlockBtn.onclick = () => {
  lockedCell = null;
  renderDetails();
};

function getActivePalette() {
  return PALETTES[state.seasonal][state.theme];
}

function updateInspector(dateStr, countStr, metaStr, kicker = "DAY INSPECTOR") {
  document.getElementById("ins-kicker").textContent = kicker;
  document.getElementById("ins-date").textContent = dateStr;
  document.getElementById("ins-count").textContent = countStr;
  document.getElementById("ins-meta").textContent = metaStr;
}

function renderDetails() {
  requestRender();
  // The inspector follows the lock, while the tooltip follows the pointer.
  const cell = lockedCell || hoveredCell;
  const { tiers } = getActivePalette();
  const month = monthStats.get(selectedMonth);
  // Keep the deck height stable so locking a week doesn't move the hit target.
  unlockBtn.style.visibility = lockedCell ? "visible" : "hidden";
  if (cell) {
    const [tier] = tiers[cell.level] || tiers.NONE;
    updateInspector(
      `${cell.date} · ${cell.weekday}`,
      `${cell.count} contributions`,
      `当周累计 ${cell.weekTotal} · 等级 ${tier}`,
      lockedCell ? "LOCKED WEEK" : "DAY INSPECTOR"
    );
  } else if (month) {
    updateInspector(
      month.label + " 月度聚焦",
      month.total.toLocaleString() + " contributions",
      `${month.active} 活跃日 · 单日峰值 ${month.peak} (${month.peakDate || "—"})`,
      "MONTH FOCUS"
    );
  } else {
    updateInspector(
      "悬停或点击任意晶柱查看详情",
      (safeMetrics?.total_contributions || 0).toLocaleString() + " total",
      "同步时间：" + (safeMetrics?.generated_at || "—")
    );
  }

  syncDayValue();
  if (!hoveredCell) return;
  const [label, bg, fg] = tiers[hoveredCell.level] || tiers.NONE;
  document.getElementById("tt-date").textContent = `${hoveredCell.date} · ${hoveredCell.weekday}`;
  document.getElementById("tt-num").textContent = `${hoveredCell.count} commits`;
  const tierEl = document.getElementById("tt-tier");
  tierEl.textContent = label;
  tierEl.style.background = bg;
  tierEl.style.color = fg;
  document.getElementById("tt-sub").textContent = `当周累计：${hoveredCell.weekTotal} contributions`;
}

// Ambient floating Firefly motes / Chuxi embers
const motes = Array.from({ length: 42 }, (_, i) => ({
  x: Math.random(),
  y: Math.random(),
  r: 1.2 + Math.random() * 2.4,
  vx: (Math.random() - 0.5) * 0.00018,
  vy: -0.00012 - Math.random() * 0.00022,
  phase: Math.random() * Math.PI * 2,
  ci: i % 5
}));

// Chuxi blooming firework anchors in upper sky
const fireworks = [
  { rx: 0.17, ry: 0.23, radius: 52, period: 5.4, offset: 0.0, ci: 0 },
  { rx: 0.80, ry: 0.21, radius: 46, period: 6.2, offset: 1.9, ci: 1 },
  { rx: 0.52, ry: 0.16, radius: 38, period: 5.8, offset: 3.4, ci: 2 },
  { rx: 0.30, ry: 0.18, radius: 34, period: 6.6, offset: 4.5, ci: 3 }
];

// Canvas setup
const canvas = document.getElementById("scene");
const ctx = forcedState === "error" ? null : canvas.getContext("2d");
let vw = 0, vh = 0, dpr = 1;
function resize() {
  dpr = Math.min(window.devicePixelRatio || 1, 2);
  vw = window.innerWidth;
  vh = window.innerHeight;
  canvas.width = Math.floor(vw * dpr);
  canvas.height = Math.floor(vh * dpr);
  if (ctx) ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  syncCompactDeck();
}
window.addEventListener("resize", resize);
resize();

function hitCell(x, y) {
  // Reverse painter order: the last painted face is the one under the pointer.
  for (let i = renderedHits.length - 1; i >= 0; i--) {
    const hit = renderedHits[i];
    if (hit.faces.some(poly => pointInPoly(x, y, poly))) return hit.c;
  }
  return null;
}

function selectableDays() {
  return selectedMonth === "ALL" ? cells : cells.filter(c => c.monthKey === selectedMonth);
}

function syncDayValue() {
  if (state.uiState !== "ready") return;
  const days = selectableDays();
  const index = Math.max(0, days.indexOf(keyboardCell || hoveredCell || lockedCell));
  const day = days[index];
  if (!day) return;
  canvas.setAttribute("aria-valuemin", "1");
  canvas.setAttribute("aria-valuemax", String(days.length));
  canvas.setAttribute("aria-valuenow", String(index + 1));
  const lock = !lockedCell ? "" : lockedCell === day ? "，已锁定" : `，已锁定 ${lockedCell.date} 所在周`;
  canvas.setAttribute("aria-valuetext", `${day.date}，${day.count} 次贡献，周累计 ${day.weekTotal}${lock}`);
}

function lockWeek(cell) {
  lockedCell = cell;
  renderDetails();
  if (cell && hudBottomEl.classList.contains("scrollable")) {
    hudBottomEl.scrollTop = hudBottomEl.scrollHeight;
  }
}

function selectDay(key) {
  const days = selectableDays();
  if (!days.length) return;
  let index = Math.max(0, days.indexOf(keyboardCell || lockedCell || hoveredCell));
  if (key === "Home") index = 0;
  if (key === "End") index = days.length - 1;
  if (key === "ArrowLeft" || key === "ArrowDown") index--;
  if (key === "ArrowRight" || key === "ArrowUp") index++;
  keyboardCell = days[Math.max(0, Math.min(index, days.length - 1))];
  hoveredCell = keyboardCell;
  setOrbit(false);
  if (key === "Enter") lockWeek(keyboardCell);
  else renderDetails();
}

canvas.addEventListener("focus", () => {
  if (state.uiState === "ready" && canvas.matches(":focus-visible")) selectDay("");
});
canvas.addEventListener("blur", () => {
  keyboardCell = null;
  requestRender();
});

// Pointer controls
canvas.addEventListener("pointerdown", (e) => {
  if (state.uiState !== "ready") return;
  keyboardCell = null;
  state.dragging = true;
  requestRender();
  state.lastX = e.clientX;
  state.lastY = e.clientY;
  state.dragDist = 0;
  setOrbit(false);
  canvas.classList.add("dragging");
  canvas.setPointerCapture(e.pointerId);
});
canvas.addEventListener("pointermove", (e) => {
  if (state.uiState !== "ready") return;
  keyboardCell = null;
  requestRender();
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
function endDrag() {
  state.dragging = false;
  canvas.classList.remove("dragging");
  requestRender();
}
canvas.addEventListener("pointercancel", endDrag);
canvas.addEventListener("pointerup", (e) => {
  if (!state.dragging) return;
  state.dragDist += Math.hypot(e.clientX - state.lastX, e.clientY - state.lastY);
  if (state.dragDist < 6) {
    lockWeek(hitCell(e.clientX, e.clientY));
    if (e.pointerType !== "touch") {
      state.mouseX = e.clientX;
      state.mouseY = e.clientY;
    }
  }
  endDrag();
});
canvas.addEventListener("pointerleave", () => {
  requestRender();
  state.mouseX = -999;
  state.mouseY = -999;
});
canvas.addEventListener("wheel", (e) => {
  if (state.uiState !== "ready") return;
  e.preventDefault();
  requestRender();
  const delta = e.deltaY > 0 ? -0.09 : 0.09;
  state.targetZoom = Math.max(0.62, Math.min(2.25, state.targetZoom + delta));
}, { passive: false });

window.addEventListener("keydown", (e) => {
  if (e.defaultPrevented || e.isComposing || e.keyCode === 229 ||
      e.ctrlKey || e.metaKey || e.altKey || e.shiftKey) return;
  if (e.target instanceof HTMLElement && (e.target.isContentEditable || e.target.closest("input:not([type=range]), textarea, select"))) return;
  if (e.target === canvas && state.uiState === "ready" &&
      ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Home", "End", "Enter"].includes(e.key)) {
    e.preventDefault();
    selectDay(e.key);
    return;
  }
  if (e.code === "Space" && (e.target === document.body || e.target === canvas) && !orbitBtn.disabled) {
    e.preventDefault();
    orbitBtn.click();
  }
  if (e.key === "r" && state.uiState === "ready") document.getElementById("btn-reset").click();
  if (e.key === "t") themeBtn.click();
  if (e.key === "f" && state.seasonalAvailable) seasonBtn.click();
  if (e.key === "Escape" && lockedCell) unlockBtn.click();
});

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

function drawChuxiFireworks(t, pal) {
  const cols = pal.fireworks || pal.motes;
  const rays = 12;
  for (const fw of fireworks) {
    const phase = reducedMotion ? 0.55 : ((t + fw.offset) % fw.period) / fw.period;
    const expand = Math.sin(Math.min(1, phase * 1.4) * Math.PI * 0.5);
    const fade = phase < 0.7 ? 1 : Math.max(0, 1 - (phase - 0.7) / 0.3);
    const alpha = (state.theme === "dark" ? 0.42 : 0.28) * fade;
    if (alpha <= 0.01) continue;

    const fx = fw.rx * vw;
    const fy = fw.ry * vh;
    const r = fw.radius * (0.35 + 0.65 * expand);
    const col1 = cols[fw.ci % cols.length];
    const col2 = cols[(fw.ci + 1) % cols.length];

    ctx.save();
    ctx.globalAlpha = alpha * 0.26;
    ctx.fillStyle = col1;
    ctx.beginPath();
    ctx.arc(fx, fy, r * 1.15, 0, Math.PI * 2);
    ctx.fill();

    for (let i = 0; i < rays; i++) {
      const a = (i / rays) * Math.PI * 2;
      const x1 = fx + Math.cos(a) * r * 0.28;
      const y1 = fy + Math.sin(a) * r * 0.28;
      const x2 = fx + Math.cos(a) * r;
      const y2 = fy + Math.sin(a) * r;
      const col = i % 2 === 0 ? col1 : col2;
      ctx.globalAlpha = alpha;
      ctx.strokeStyle = col;
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.moveTo(x1, y1);
      ctx.lineTo(x2, y2);
      ctx.stroke();

      ctx.fillStyle = col;
      ctx.beginPath();
      ctx.arc(x2, y2, 1.5, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.restore();
  }
}

const tooltip = document.getElementById("tooltip");

function renderFrame(now) {
  framePending = false;
  if (!reducedMotion) requestRender();

  if (seasonalInfo.liveClock && now - lastSeasonalCheckMs >= 500) {
    lastSeasonalCheckMs = now;
    const inWindow = isInSeasonalWindow(seasonalInfo.entry, null, Date.now());
    if (inWindow !== state.seasonalAvailable) syncLiveSeasonalWindow();
  }

  const t = reducedMotion ? 0 : now * 0.001;
  const pal = getActivePalette();

  if (state.autoOrbit && !state.dragging && !reducedMotion) {
    state.targetYaw += 0.0038;
  }
  const turn = reducedMotion ? 1 : 0.11;
  state.yaw += (state.targetYaw - state.yaw) * turn;
  state.pitch += (state.targetPitch - state.pitch) * turn;
  state.zoom += (state.targetZoom - state.zoom) * (reducedMotion ? 1 : 0.12);

  ctx.clearRect(0, 0, vw, vh);

  // Soft aurora / festive lantern blooms
  const g1 = ctx.createRadialGradient(vw * 0.45, vh * 0.42, 20, vw * 0.45, vh * 0.42, Math.max(vw, vh) * 0.50);
  g1.addColorStop(0, pal.bloom1[0]);
  g1.addColorStop(0.50, pal.bloom1[1]);
  g1.addColorStop(1, "rgba(0,0,0,0)");
  ctx.fillStyle = g1;
  ctx.fillRect(0, 0, vw, vh);

  const g2 = ctx.createRadialGradient(vw * 0.78, vh * 0.24, 10, vw * 0.78, vh * 0.24, Math.max(vw, vh) * 0.36);
  g2.addColorStop(0, pal.bloom2);
  g2.addColorStop(1, "rgba(0,0,0,0)");
  ctx.fillStyle = g2;
  ctx.fillRect(0, 0, vw, vh);

  if (state.seasonal === "chuxi") {
    drawChuxiFireworks(t, pal);
  }

  // Twinkling sparkles / Chuxi golden embers
  for (const m of motes) {
    if (!reducedMotion) {
      m.x = (m.x + m.vx + 1) % 1;
      m.y = (m.y + m.vy + 1) % 1;
    }
    const pulse = reducedMotion ? 0.72 : (0.35 + 0.65 * (0.5 + 0.5 * Math.sin(t * 1.9 + m.phase)));
    const mx = m.x * vw, my = m.y * vh;
    ctx.globalAlpha = pulse * (state.theme === "dark" ? 0.38 : 0.26);
    ctx.fillStyle = pal.motes[m.ci];
    ctx.beginPath();
    ctx.arc(mx, my, m.r * 3.8, 0, Math.PI * 2);
    ctx.fill();
    if (m.ci === 0 || m.ci === 4) {
      const sr = m.r * 2.4;
      ctx.globalAlpha = pulse * 0.9;
      ctx.fillStyle = state.theme === "dark" ? "#fffbeb" : pal.motes[m.ci];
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

  if (state.uiState !== "ready" || cells.length === 0) {
    tooltip.classList.remove("show");
    return;
  }

  const cosY = Math.cos(state.yaw), sinY = Math.sin(state.yaw);
  const cosP = Math.cos(state.pitch), sinP = Math.sin(state.pitch);
  const availH = Math.max(MIN_TERRAIN_HEIGHT, safeBottom - safeTop);
  const baseScale = Math.min((vw - 24) / 56, availH / 16.5) * state.zoom;
  const cx = vw * 0.5;
  const cy = safeTop + availH * 0.5;

  const P = (x, y, z) => project(x, y, z, cosY, sinY, cosP, sinP, baseScale, cx, cy);

  const sx0 = -W_COUNT / 2 - 0.5, sx1 = W_COUNT / 2 + 0.5;
  const sz0 = -D_COUNT / 2 - 0.5, sz1 = D_COUNT / 2 + 0.5;
  const slabH = -0.65;
  const shPts = [P(sx0, slabH - 0.45, sz0), P(sx1, slabH - 0.45, sz0), P(sx1, slabH - 0.45, sz1), P(sx0, slabH - 0.45, sz1)];
  drawPoly(shPts, pal.shadow, null);

  const st0 = P(sx0, 0, sz0), st1 = P(sx1, 0, sz0), st2 = P(sx1, 0, sz1), st3 = P(sx0, 0, sz1);
  const sb0 = P(sx0, slabH, sz0), sb1 = P(sx1, slabH, sz0), sb2 = P(sx1, slabH, sz1), sb3 = P(sx0, slabH, sz1);

  const slabSides = [
    { pts: [st0, st1, sb1, sb0], depth: (st0.depth + st1.depth) / 2, col: pal.slabLeft },
    { pts: [st1, st2, sb2, sb1], depth: (st1.depth + st2.depth) / 2, col: pal.slabRight },
    { pts: [st2, st3, sb3, sb2], depth: (st2.depth + st3.depth) / 2, col: pal.slabLeft },
    { pts: [st3, st0, sb0, sb3], depth: (st3.depth + st0.depth) / 2, col: pal.slabRight },
  ].sort((a, b) => a.depth - b.depth);
  slabSides.forEach(s => drawPoly(s.pts, s.col, null));
  drawPoly([st0, st1, st2, st3], pal.slabTop, pal.slabStroke, 1.0);

  const drawList = cells.map(c => {
    const rotZ = c.cx * sinY + c.cz * cosY;
    return { c, depth: rotZ };
  }).sort((a, b) => a.depth - b.depth);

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
    c.lift = reducedMotion ? 0 : c.lift + (targetLift - c.lift) * 0.22;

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

    if (c.level === "FOURTH_QUARTILE" && !monthDim) {
      const midX = (t0.sx + t2.sx) * 0.5;
      const midY = (t0.sy + t2.sy) * 0.5;
      const r = (4 + (reducedMotion ? 0.8 : 2 * Math.sin(t * 2.6 + c.wi))) * state.zoom;
      ctx.save();
      ctx.globalAlpha = 0.52;
      ctx.fillStyle = pal.flareGlow;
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

  ctx.font = `700 ${Math.max(9, Math.round(10 * Math.min(1.15, state.zoom)))}px ui-monospace, SFMono-Regular, Consolas, monospace`;
  ctx.textAlign = "center";
  ctx.fillStyle = pal.label;
  const labelZ = showPosZ ? sz1 + 1.05 : sz0 - 1.05;
  let terrainBottom = Math.max(...shPts.map(pt => pt.sy));
  for (const a of monthAnchors) {
    const pt = P(a.wi - (W_COUNT - 1) / 2, -0.2, labelZ);
    ctx.fillText(a.label, pt.sx, pt.sy);
    terrainBottom = Math.max(terrainBottom, pt.sy + 5);
  }
  positionCompanions(safeBottom - terrainBottom);

  renderedHits = newHits;
  const found = keyboardCell || (!state.dragging && state.mouseX >= 0
    ? hitCell(state.mouseX, state.mouseY) : null);

  if (found !== hoveredCell) {
    hoveredCell = found;
    canvas.classList.toggle("pointing", !!hoveredCell);
    renderDetails();
  }

  if (hoveredCell && !state.dragging) {
    const anchor = keyboardCell && P(keyboardCell.cx, keyboardCell.baseH * state.heightScale, keyboardCell.cz);
    const x = anchor?.sx ?? state.mouseX;
    const y = anchor?.sy ?? state.mouseY;
    const tx = Math.min(vw - 240, Math.max(12, x + 16));
    const ty = Math.min(vh - 105, Math.max(12, anchor && y - 78 < safeTop ? y + 12 : y - 78));
    tooltip.style.transform = `translate3d(${tx}px, ${ty}px, 0)`;
    tooltip.classList.add("show");
  } else {
    tooltip.classList.remove("show");
  }
}

// Resolve the page state before the first theme render or live clock update.
if (forcedState === "error" || !ctx || !safeMetrics) {
  state.uiState = "error";
} else if (forcedState !== "loading") {
  state.uiState = cells.some(c => c.count > 0) ? "ready" : "empty";
}
setControlsDisabled(state.uiState !== "ready");
setOrbit(false);
unlockBtn.hidden = state.uiState !== "ready";
canvas.tabIndex = state.uiState === "ready" ? 0 : -1;
if (state.uiState !== "ready") {
  canvas.setAttribute("role", "img");
  canvas.removeAttribute("aria-describedby");
}
applyTheme();
if (seasonalInfo.liveClock) {
  document.addEventListener("visibilitychange", syncLiveSeasonalWindow);
  window.addEventListener("focus", syncLiveSeasonalWindow);
  syncLiveSeasonalWindow();
}

const hudObserver = new ResizeObserver(syncCompactDeck);
[hudTopEl, hudBottomEl, companionsEl].forEach(el => hudObserver.observe(el));
requestRender();
</script>
</body>
</html>
'''


def render_interactive_page(
    metrics: dict[str, Any],
    config: dict[str, Any],
    out_dir: Path,
    seasonal_theme: dict[str, Any] | None = None,
    theme_override: str | None = None,
    date_override: str | None = None,
) -> list[Path]:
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

    build_seasonal = {
        "active_id": seasonal_theme["id"] if seasonal_theme else None,
        "theme_override": (theme_override or "auto").strip().lower(),
        "date_override": date_override,
    }

    # Render standalone zero-dependency interactive index.html
    title = f"{metrics.get('name', 'Firefly')} (@{metrics.get('username', '')})"
    safe_metrics = json.dumps(metrics, ensure_ascii=False).replace("</", "<\\/")
    safe_config = json.dumps(config, ensure_ascii=False).replace("</", "<\\/")
    safe_build_seasonal = json.dumps(build_seasonal, ensure_ascii=False).replace("</", "<\\/")
    html_out = (
        HTML_TEMPLATE
        .replace("__TITLE__", title)
        .replace("__METRICS_JSON__", safe_metrics)
        .replace("__CONFIG_JSON__", safe_config)
        .replace("__BUILD_SEASONAL_JSON__", safe_build_seasonal)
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
