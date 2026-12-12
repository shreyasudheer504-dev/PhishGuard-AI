import streamlit as st
import pandas as pd
import joblib
import re
import string
import ipaddress
import html
import math
import textwrap
import time

from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="PhishGuard AI | Threat Intelligence",
    page_icon="PG",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# 2. PATHS AND MODEL LOADING  (unchanged)
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "Models"

MODEL_PATH = MODEL_DIR / "phishguard_random_forest_v2.pkl"
FEATURE_PATH = MODEL_DIR / "feature_columns_v2.pkl"


@st.cache_resource
def load_model():
    model = joblib.load(MODEL_PATH)
    feature_columns = joblib.load(FEATURE_PATH)
    return model, feature_columns


try:
    model, feature_columns = load_model()
    MODEL_LOADED = True
    MODEL_ERROR = None
except Exception as error:
    model = None
    feature_columns = []
    MODEL_LOADED = False
    MODEL_ERROR = str(error)


# ============================================================
# 3. SESSION STATE  (unchanged)
# ============================================================

if "history" not in st.session_state:
    st.session_state.history = []

if "active_page" not in st.session_state:
    st.session_state.active_page = "Overview"

if "url_input" not in st.session_state:
    st.session_state.url_input = ""


# ============================================================
# 4. THEME  (Cyber Sentinel look)
# ============================================================

THEME_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Exo+2:wght@500;600;700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
    --cyan: #22e6e6;
    --teal: #19d3c5;
    --purple: #a855f7;
    --magenta: #e040fb;
    --pink: #ff3d8b;
    --amber: #ff9f43;
    --green: #2de2a0;
    --text: #eaf6ff;
    --muted: #8aa3b8;
    --line: rgba(34, 230, 230, 0.28);
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(900px 620px at 12% -8%, rgba(34, 230, 230, 0.11), transparent 60%),
        radial-gradient(900px 700px at 100% 105%, rgba(168, 85, 247, 0.16), transparent 60%),
        #040a12;
    color: var(--text);
}

#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] { display: none !important; }
[data-testid="stHeader"] { background: transparent; }

.block-container {
    padding: 1rem 1.3rem 1.6rem 1.3rem !important;
    max-width: 100% !important;
}

/* ---------- Sidebar: narrow icon rail ---------- */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, rgba(13, 32, 48, 0.96), rgba(5, 12, 22, 0.99));
    border-right: 1px solid rgba(34, 230, 230, 0.25);
    width: 104px !important;
    min-width: 104px !important;
    max-width: 104px !important;
}
[data-testid="stSidebar"] > div:first-child { width: 104px !important; }
[data-testid="stSidebar"] [data-testid="stSidebarContent"],
[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {
    padding: 0.9rem 0.45rem !important;
}
@media (min-width: 769px) {
    [data-testid="stSidebarCollapseButton"], [data-testid="stSidebarCollapsedControl"] { display: none !important; }
}
@media (max-width: 768px) {
    .block-container { padding-top: 3.2rem !important; }
}

[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    min-height: 76px;
    padding: 8px 2px;
    border-radius: 14px;
    background: transparent;
    border: 1px solid transparent;
    color: #8aa3b8;
    box-shadow: none;
    transform: none;
}
[data-testid="stSidebar"] .stButton > button p {
    white-space: pre-line;
    text-align: center;
    font-size: 11.5px;
    line-height: 1.55;
    font-weight: 500;
    margin: 0;
}
[data-testid="stSidebar"] .stButton > button p::first-line {
    font-size: 25px;
    line-height: 1.25;
}
[data-testid="stSidebar"] .stButton > button:hover {
    border-color: rgba(34, 230, 230, 0.35);
    color: #d6fbff;
    background: rgba(34, 230, 230, 0.06);
}
[data-testid="stSidebar"] .stButton > button[kind="primary"],
[data-testid="stSidebar"] .stButton > [data-testid="stBaseButton-primary"] {
    background: linear-gradient(160deg, rgba(34, 230, 230, 0.32), rgba(25, 211, 197, 0.10));
    border: 1px solid rgba(34, 230, 230, 0.75);
    color: #c9fdff;
    box-shadow: 0 0 22px rgba(34, 230, 230, 0.35), inset 0 0 16px rgba(34, 230, 230, 0.14);
}
.side-foot {
    margin-top: 1.2rem; text-align: center; font-family: 'Exo 2', sans-serif;
    font-size: 10px; letter-spacing: 1.4px; color: #6f879b;
}
.side-foot b { display: block; color: var(--teal); font-size: 11px; margin-top: 2px; }

/* ---------- Top bar ---------- */
.topbar {
    display: flex; align-items: center; justify-content: space-between; gap: 16px;
    padding: 12px 20px; margin-bottom: 14px;
    border-radius: 18px;
    background: linear-gradient(135deg, rgba(18, 40, 58, 0.85), rgba(7, 16, 28, 0.92));
    border: 1px solid rgba(34, 230, 230, 0.30);
    box-shadow: 0 0 26px rgba(34, 230, 230, 0.08), inset 0 0 22px rgba(34, 230, 230, 0.05);
}
.tb-left { display: flex; align-items: center; gap: 14px; min-width: 0; }
.tb-brand { font-family: 'Exo 2', sans-serif; font-weight: 700; font-size: 21px; letter-spacing: 1px; color: #fff; white-space: nowrap; }
.tb-sep { width: 1px; height: 26px; background: rgba(255, 255, 255, 0.18); }
.tb-sub { font-size: 15.5px; color: #c9dbe8; white-space: nowrap; font-weight: 500; }
.tb-right { display: flex; align-items: center; gap: 16px; }
.tb-status {
    display: inline-flex; align-items: center; gap: 8px; padding: 6px 12px; border-radius: 9px;
    font-family: 'Exo 2', sans-serif; font-weight: 600; font-size: 11.5px; letter-spacing: 1.2px;
    color: #bdeeee; background: rgba(34, 230, 230, 0.07); border: 1px solid rgba(34, 230, 230, 0.25);
}
.tb-status i { width: 8px; height: 8px; border-radius: 50%; background: var(--green); box-shadow: 0 0 9px var(--green); }
.tb-status.off i { background: var(--pink); box-shadow: 0 0 9px var(--pink); }
.tb-bell { position: relative; display: flex; }
.tb-bell b {
    position: absolute; top: -7px; right: -8px; min-width: 16px; height: 16px; padding: 0 4px;
    border-radius: 9px; background: var(--magenta); color: #fff; font-size: 10px; line-height: 16px;
    text-align: center; box-shadow: 0 0 10px var(--magenta);
}
.tb-avatar {
    width: 36px; height: 36px; border-radius: 50%; display: flex; align-items: center; justify-content: center;
    font-family: 'Exo 2', sans-serif; font-weight: 700; font-size: 13px; color: #031018;
    background: linear-gradient(135deg, var(--cyan), var(--purple)); box-shadow: 0 0 14px rgba(34, 230, 230, 0.4);
}
.tb-time { font-size: 15.5px; color: #e6f2fb; font-weight: 500; white-space: nowrap; }
@media (max-width: 1000px) { .tb-sub, .tb-sep.hide-s { display: none; } }
@media (max-width: 640px) { .tb-status, .tb-time { display: none; } .tb-brand { font-size: 17px; } }

/* ---------- Panels ---------- */
.panel {
    position: relative; overflow: hidden; box-sizing: border-box;
    padding: 14px 16px;
    border-radius: 18px;
    background: linear-gradient(160deg, rgba(15, 34, 52, 0.88), rgba(6, 14, 26, 0.94));
    border: 1px solid rgba(34, 230, 230, 0.28);
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45), inset 0 0 26px rgba(34, 230, 230, 0.05);
}
.panel.purple { border-color: rgba(168, 85, 247, 0.5); box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45), inset 0 0 26px rgba(168, 85, 247, 0.08); }
.panel.dual {
    border: 1px solid transparent;
    background:
        linear-gradient(160deg, rgba(14, 30, 48, 0.96), rgba(7, 14, 26, 0.98)) padding-box,
        linear-gradient(135deg, rgba(34, 230, 230, 0.8), rgba(168, 85, 247, 0.8)) border-box;
}
.panel.bad {
    border-color: rgba(255, 61, 139, 0.65);
    box-shadow: 0 0 30px rgba(255, 61, 139, 0.18), inset 0 0 30px rgba(255, 61, 139, 0.08);
}
.panel.ok {
    border-color: rgba(34, 230, 230, 0.65);
    box-shadow: 0 0 30px rgba(34, 230, 230, 0.16), inset 0 0 30px rgba(34, 230, 230, 0.07);
}
.panel-head {
    display: flex; align-items: center; justify-content: space-between;
    font-weight: 600; font-size: 12.5px; letter-spacing: 0.9px; text-transform: uppercase; color: #eef8ff;
    height: 24px; margin-bottom: 4px;
}
.chev { color: #7e97ab; font-size: 18px; font-weight: 400; }
.panel-body { overflow: hidden; }
.h-topo { height: 560px; }
@media (max-width: 900px) { .h-topo { height: 430px; } }

.live-chip {
    display: inline-flex; align-items: center; gap: 7px; text-transform: none; letter-spacing: 0.2px;
    font-size: 11.5px; font-weight: 500; color: #d6eef3; padding: 5px 11px; border-radius: 9px;
    background: rgba(8, 20, 32, 0.8); border: 1px solid rgba(34, 230, 230, 0.3);
}
.live-chip i { width: 8px; height: 8px; border-radius: 50%; background: var(--teal); box-shadow: 0 0 8px var(--teal); }

.topo-wrap { height: calc(100% - 22px); min-height: 0; }
.topo-wrap svg { width: 100%; height: calc(100% - 26px); }
.legend-row { display: flex; gap: 18px; justify-content: center; font-size: 11.5px; color: #9bb3c6; height: 22px; align-items: center; }
.legend-row i { display: inline-block; width: 9px; height: 9px; border-radius: 50%; margin-right: 6px; }
.flow { stroke-dasharray: 5 9; animation: flowmove 1.4s linear infinite; }
@keyframes flowmove { to { stroke-dashoffset: -28; } }

/* ---------- Right column rows ---------- */
.inc { display: flex; align-items: center; gap: 11px; height: 38px; }
.inc-ico { width: 28px; height: 28px; border-radius: 50%; border: 1px solid; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.inc-txt { min-width: 0; flex: 1; }
.inc-t { font-size: 12.5px; font-weight: 500; color: #eaf6ff; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.inc-s { font-size: 10.5px; color: var(--muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.inc-foot { display: flex; align-items: center; justify-content: space-between; margin-top: 4px; padding-top: 6px;
    border-top: 1px solid rgba(255, 255, 255, 0.08); font-size: 10.5px; color: var(--muted); }
.status-chip { padding: 2px 10px; border-radius: 9px; font-size: 10px; font-weight: 600; letter-spacing: 0.6px;
    color: #9ff7ea; background: rgba(25, 211, 197, 0.14); border: 1px solid rgba(25, 211, 197, 0.4); }
.status-chip.bad { color: #ffc2da; background: rgba(255, 61, 139, 0.16); border-color: rgba(255, 61, 139, 0.5); }
.empty-note { font-size: 12px; color: var(--muted); line-height: 1.6; padding: 10px 0; }

.overall { display: flex; align-items: baseline; justify-content: space-between; font-size: 14px; color: #dce9f3; margin-bottom: 4px; }
.overall b { color: var(--teal); font-family: 'Exo 2', sans-serif; font-size: 16px; font-weight: 700; }
.mini { font-size: 10.5px; color: var(--muted); }
.axis { display: flex; justify-content: space-between; font-size: 10px; color: #6f879b; margin-top: 2px; }

.act-sub { font-size: 12px; color: #a9bfd0; margin-bottom: 6px; }
.act-stats { display: flex; gap: 22px; margin-bottom: 8px; }
.act-stats div b { display: block; font-family: 'Exo 2', sans-serif; font-size: 21px; font-weight: 700; color: #fff; line-height: 1.1; }
.act-stats div span { font-size: 10.5px; color: var(--muted); }
.pbar { height: 6px; border-radius: 6px; background: rgba(255, 255, 255, 0.08); overflow: hidden; }
.pbar i { display: block; height: 100%; border-radius: 6px; background: linear-gradient(90deg, #19d3c5, #a855f7); box-shadow: 0 0 10px rgba(34, 230, 230, 0.5); }
.pbar-label { display: flex; justify-content: space-between; font-size: 10.5px; color: var(--muted); margin-bottom: 4px; }

/* ---------- Bottom row ---------- */
.counts { display: flex; justify-content: space-between; text-align: center; margin: 2px 4px 8px 4px; }
.counts b { display: block; font-family: 'Exo 2', sans-serif; font-size: 30px; font-weight: 700; line-height: 1.05; }
.counts span { font-size: 12px; color: #c4d6e4; }
.pills { display: flex; gap: 7px; height: 84px; margin: 0 2px; }
.pill { flex: 1; position: relative; overflow: hidden; border-radius: 8px; background: rgba(255, 255, 255, 0.06); }
.pill i { position: absolute; left: 0; right: 0; bottom: 0; border-radius: 8px; background: linear-gradient(0deg, #a855f7, #22e6e6); box-shadow: 0 0 10px rgba(34, 230, 230, 0.35); }
.pill.bad i { background: linear-gradient(0deg, #a855f7, #ff3d8b); box-shadow: 0 0 10px rgba(255, 61, 139, 0.4); }
.pill-foot { display: flex; justify-content: space-between; font-size: 10.5px; color: var(--muted); margin-top: 8px; }

.ti-note { font-size: 12px; color: #b4c8d8; margin-bottom: 6px; }
.ti { margin-bottom: 9px; }
.ti-row { display: flex; align-items: center; gap: 9px; margin-bottom: 4px; }
.ti-ico { width: 22px; height: 22px; display: flex; align-items: center; justify-content: center; border-radius: 6px; background: rgba(255, 255, 255, 0.05); }
.ti-name { font-size: 13px; color: #eaf6ff; flex: 1; font-weight: 500; }
.ti-count { font-family: 'Exo 2', sans-serif; font-weight: 700; font-size: 14px; color: #fff; }

.hrow { display: flex; align-items: center; justify-content: space-between; height: 58px; }
.hrow .lbl { font-size: 12.5px; color: #c4d6e4; }
.hrow .val { font-family: 'Exo 2', sans-serif; font-weight: 700; font-size: 20px; color: var(--teal); line-height: 1.15; }
.hrow .val.small { font-size: 15px; }

.imp { margin-bottom: 9px; }
.imp-top { display: flex; justify-content: space-between; font-size: 11.5px; color: #d4e5f2; margin-bottom: 4px; }
.imp-top b { font-family: 'Exo 2', sans-serif; color: #fff; }

/* ---------- Page titles ---------- */
.page-title { font-family: 'Exo 2', sans-serif; font-size: 26px; font-weight: 700; letter-spacing: 1.2px; color: #fff; text-transform: uppercase; margin: 6px 0 0 0; }
.page-subtitle { font-size: 13px; color: var(--muted); margin-bottom: 8px; }

/* ---------- Scanner ---------- */
div[data-testid="stTextInput"] label p { color: #b4c8d8 !important; font-size: 12.5px; font-weight: 600; letter-spacing: 0.6px; text-transform: uppercase; }
div[data-testid="stTextInput"] div[data-baseweb="input"],
div[data-testid="stTextInput"] div[data-baseweb="base-input"] {
    background: rgba(5, 14, 26, 0.92) !important; border-radius: 14px !important;
}
div[data-testid="stTextInput"] div[data-baseweb="input"] { border: 1px solid rgba(34, 230, 230, 0.4) !important; }
div[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within { border-color: var(--cyan) !important; box-shadow: 0 0 20px rgba(34, 230, 230, 0.3); }
div[data-testid="stTextInput"] input {
    color: #fff !important; font-size: 16px; font-family: 'JetBrains Mono', monospace;
    min-height: 50px; background: transparent !important;
}
div[data-testid="stTextInput"] input::placeholder { color: #55708a !important; }

.stButton > button, [data-testid="stDownloadButton"] > button {
    border-radius: 12px; font-weight: 600; padding: 0.6rem 1.4rem;
    color: #e6fbff; background: rgba(34, 230, 230, 0.08); border: 1px solid rgba(34, 230, 230, 0.4);
    transition: 0.2s ease;
}
.stButton > button:hover, [data-testid="stDownloadButton"] > button:hover {
    border-color: var(--cyan); color: #fff; box-shadow: 0 0 18px rgba(34, 230, 230, 0.3);
}
.stButton > button[kind="primary"], .stButton > [data-testid="stBaseButton-primary"] {
    background: linear-gradient(110deg, #12b8c4, #7c3aed); border: 1px solid rgba(34, 230, 230, 0.7);
    color: #fff; box-shadow: 0 0 22px rgba(34, 230, 230, 0.28);
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 18px;
}

.scan-panel .scan-bar { height: 8px; border-radius: 8px; background: rgba(255, 255, 255, 0.08); overflow: hidden; margin: 12px 0 14px 0; }
.scan-panel .scan-bar i { display: block; width: 40%; height: 100%; border-radius: 8px;
    background: linear-gradient(90deg, #22e6e6, #a855f7); box-shadow: 0 0 14px rgba(34, 230, 230, 0.6);
    animation: sweep 1s ease-in-out infinite; }
@keyframes sweep { 0% { transform: translateX(-100%); } 100% { transform: translateX(260%); } }
.scan-steps { display: flex; gap: 22px; flex-wrap: wrap; font-size: 12px; color: #b4c8d8; }
.scan-steps span::before { content: ""; display: inline-block; width: 7px; height: 7px; border-radius: 50%; margin-right: 7px;
    background: var(--cyan); box-shadow: 0 0 8px var(--cyan); }

.verdict { display: flex; align-items: center; gap: 20px; }
.verdict-ico { width: 74px; height: 74px; border-radius: 20px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; border: 2px solid; }
.verdict-title { font-family: 'Exo 2', sans-serif; font-size: 28px; font-weight: 800; letter-spacing: 1.4px; line-height: 1.1; }
.verdict-msg { font-size: 13px; color: #b4c8d8; margin: 4px 0 8px 0; }
.verdict-url { display: inline-block; max-width: 100%; font-family: 'JetBrains Mono', monospace; font-size: 12.5px; color: #fff;
    background: rgba(255, 255, 255, 0.07); border-radius: 8px; padding: 5px 10px; overflow-wrap: anywhere; }
.badge { display: inline-block; padding: 3px 11px; border-radius: 9px; font-size: 10.5px; font-weight: 700; letter-spacing: 0.8px; border: 1px solid; margin-right: 8px; margin-top: 10px; }

.gauges { display: flex; justify-content: space-around; align-items: center; padding-top: 4px; }
.gauge { text-align: center; }
.gauge .cap { font-size: 10.5px; letter-spacing: 1px; text-transform: uppercase; color: var(--muted); margin-top: 4px; }

.feat-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 10px; }
.feat { border-radius: 12px; padding: 10px 12px; background: rgba(34, 230, 230, 0.05); border: 1px solid rgba(34, 230, 230, 0.18); }
.feat span { display: block; font-size: 10.5px; color: var(--muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.feat b { font-family: 'Exo 2', sans-serif; font-size: 20px; color: #fff; }

.steps { position: relative; padding-left: 6px; }
.step { display: flex; gap: 14px; padding-bottom: 16px; position: relative; }
.step:not(:last-child)::after { content: ""; position: absolute; left: 13px; top: 28px; bottom: 0; width: 1px; background: rgba(34, 230, 230, 0.35); }
.step-dot { width: 28px; height: 28px; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex-shrink: 0;
    background: rgba(34, 230, 230, 0.12); border: 1px solid rgba(34, 230, 230, 0.6); box-shadow: 0 0 10px rgba(34, 230, 230, 0.3); }
.step b { display: block; font-size: 13px; color: #eaf6ff; font-weight: 600; }
.step span { font-size: 11.5px; color: var(--muted); overflow-wrap: anywhere; }

/* ---------- History table ---------- */
.tbl-wrap { max-height: 560px; overflow: auto; border-radius: 12px; }
table.hist { width: 100%; border-collapse: collapse; min-width: 820px; }
table.hist th { position: sticky; top: 0; background: #0a1a2c; text-align: left; font-size: 10.5px; letter-spacing: 1px; text-transform: uppercase;
    color: var(--muted); padding: 10px 12px; border-bottom: 1px solid rgba(34, 230, 230, 0.25); }
table.hist td { font-size: 12.5px; color: #e4f1fb; padding: 11px 12px; border-bottom: 1px solid rgba(255, 255, 255, 0.06); vertical-align: middle; }
table.hist tr:hover td { background: rgba(34, 230, 230, 0.04); }
table.hist td.url { font-family: 'JetBrains Mono', monospace; font-size: 12px; max-width: 360px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.cls { padding: 3px 10px; border-radius: 8px; font-size: 10.5px; font-weight: 700; letter-spacing: 0.6px; border: 1px solid; }
.sbar { display: inline-block; width: 70px; height: 6px; border-radius: 6px; background: rgba(255, 255, 255, 0.08); margin-left: 8px; vertical-align: middle; overflow: hidden; }
.sbar i { display: block; height: 100%; border-radius: 6px; }

/* ---------- Analytics / misc ---------- */
.kpis { display: flex; gap: 14px; flex-wrap: wrap; }
.kpi { flex: 1; min-width: 150px; }
.kpi .k { font-size: 11px; letter-spacing: 0.8px; text-transform: uppercase; color: var(--muted); }
.kpi .v { font-family: 'Exo 2', sans-serif; font-size: 36px; font-weight: 700; color: #fff; line-height: 1.15; }
.kpi .f { font-size: 11px; color: #94abbd; line-height: 1.4; }
.tier { margin-bottom: 12px; }
.tier-top { display: flex; justify-content: space-between; font-size: 12.5px; color: #dbe9f4; margin-bottom: 5px; }
.tier-top b { font-family: 'Exo 2', sans-serif; color: #fff; }
.donut-wrap { display: flex; align-items: center; gap: 24px; flex-wrap: wrap; justify-content: center; padding-top: 6px; }
.dleg div { display: flex; align-items: center; gap: 9px; font-size: 13px; color: #dbe9f4; margin-bottom: 10px; }
.dleg i { width: 10px; height: 10px; border-radius: 3px; display: inline-block; }
.dleg small { color: var(--muted); margin-left: 8px; }
.kv { display: flex; justify-content: space-between; padding: 11px 0; border-bottom: 1px solid rgba(255, 255, 255, 0.07); font-size: 13px; }
.kv:last-child { border-bottom: none; }
.kv span { color: var(--muted); }
.kv b { color: #fff; font-weight: 600; }
.chips { display: flex; flex-wrap: wrap; gap: 8px; }
.chip { padding: 6px 12px; border-radius: 9px; font-family: 'JetBrains Mono', monospace; font-size: 11.5px; color: #cfeeff;
    background: rgba(34, 230, 230, 0.06); border: 1px solid rgba(34, 230, 230, 0.22); }
.note { font-size: 12px; color: #94abbd; line-height: 1.7; }
.footer { text-align: center; color: #5f7790; font-size: 11px; padding: 1.4rem 0 0.4rem 0; line-height: 1.7; letter-spacing: 0.4px; }

/* ---------- Grid layout: aligned, equal-height panels ---------- */
.grid { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); gap: 14px; margin-bottom: 14px; align-items: stretch; }
.grid > .cell { min-width: 0; display: flex; }
.grid > .cell > .panel { width: 100%; }
.c3 { grid-column: span 3; } .c4 { grid-column: span 4; } .c5 { grid-column: span 5; }
.c6 { grid-column: span 6; } .c7 { grid-column: span 7; } .c8 { grid-column: span 8; } .c12 { grid-column: span 12; }
.r3 { grid-row: span 3; }
.panel { display: flex; flex-direction: column; }
.panel-body { flex: 1; min-height: 0; overflow: hidden; }
.h-topo { height: auto; }
.topo-wrap { height: auto; }
.topo-wrap svg { width: 100%; height: auto; max-height: 520px; }
.inc { height: 40px; }
.hrow { height: 60px; }
@media (max-width: 1150px) {
    .c3 { grid-column: span 6; }
    .c4, .c5, .c6, .c7, .c8 { grid-column: span 12; }
    .r3 { grid-row: auto; }
}
@media (max-width: 640px) { .c3 { grid-column: span 12; } }
</style>
"""

st.markdown(THEME_CSS, unsafe_allow_html=True)


# ============================================================
# 5. COLORS, ICONS AND SMALL HTML HELPERS
# ============================================================

CYAN = "#22e6e6"
TEAL = "#19d3c5"
PURPLE = "#a855f7"
PINK = "#ff3d8b"
AMBER = "#ff9f43"
YELLOW = "#ffd166"
GREEN = "#2de2a0"
MUTED = "#8aa3b8"

TIER_META = {
    "critical": ("CRITICAL", PINK),
    "high": ("HIGH", AMBER),
    "medium": ("MEDIUM", YELLOW),
    "low": ("LOW", GREEN),
}

GLYPHS = {
    "globe": '<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c3 3 3 13 0 16M12 4c-3 3-3 13 0 16"/>',
    "grid": '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M4 10h16M4 15h16M10 4v16"/>',
    "shield": '<path d="M12 3 5 6v5c0 4.5 3 8 7 10 4-2 7-5.5 7-10V6l-7-3z"/><path d="M9 12l2 2 4-4"/>',
    "alert": '<path d="M12 4 3 20h18L12 4z"/><path d="M12 10v4M12 17v.5"/>',
    "check": '<circle cx="12" cy="12" r="8"/><path d="M8.5 12.5l2.5 2.5 4.5-5"/>',
    "mail": '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 8l9 6 9-6"/>',
    "eye": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "ip": '<circle cx="12" cy="5" r="2"/><circle cx="5" cy="19" r="2"/><circle cx="19" cy="19" r="2"/><path d="M12 7v5M12 12l-6 5M12 12l6 5"/>',
    "code": '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/>',
    "bell": '<path d="M6 16v-5a6 6 0 1 1 12 0v5l2 2H4l2-2z"/><path d="M10 21h4"/>',
}


def glyph(name, color, size=18, stroke=1.8):
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
        f'stroke="{color}" stroke-width="{stroke}" stroke-linecap="round" '
        f'stroke-linejoin="round">{GLYPHS[name]}</svg>'
    )


def h(markup):
    """Remove indentation and blank lines so Streamlit never treats HTML as code."""
    return "\n".join(
        line.strip()
        for line in textwrap.dedent(markup).strip().splitlines()
        if line.strip()
    )


def render(markup):
    st.markdown(h(markup), unsafe_allow_html=True)


def esc(value):
    return html.escape(str(value))


def short_host(url, limit=26):
    host = urlparse(url).hostname or url
    return host if len(host) <= limit else host[: limit - 1] + "…"


def time_ago(timestamp_text):
    try:
        moment = datetime.strptime(timestamp_text, "%d %b %Y, %H:%M:%S")
    except ValueError:
        return timestamp_text

    seconds = int((datetime.now() - moment).total_seconds())

    if seconds < 60:
        return "just now"
    if seconds < 3600:
        return f"{seconds // 60}m ago"
    if seconds < 86400:
        return f"{seconds // 3600}h ago"
    return f"{seconds // 86400}d ago"


def risk_tier(row):
    """Risk tier derived from the model's phishing score and its classification."""
    score = row["phishing"]

    if row["prediction"] == 0:
        return "critical" if score >= 0.80 else "high"

    return "medium" if score >= 0.30 else "low"


def panel(title, body, height=None, variant="", cls="", right="›"):
    style = ""
    return (
        f'<div class="panel {variant} {cls}"{style}>'
        f'<div class="panel-head"><span>{title}</span><span class="chev">{right}</span></div>'
        f'<div class="panel-body">{body}</div></div>'
    )


def cell(content, span="c6", extra=""):
    return f'<div class="cell {span} {extra}">{content}</div>'


def grid(cells):
    render('<div class="grid">' + "".join(cells) + "</div>")


# ------------------------------------------------------------
# SVG chart helpers
# ------------------------------------------------------------

def ring_svg(pct, color, uid, size=58, text=None):
    pct = max(0, min(float(pct), 100))
    radius = size / 2 - 6
    circumference = 2 * math.pi * radius
    dash = circumference * pct / 100
    centre = size / 2
    label = text if text is not None else f"{pct:.0f}%"
    font = size * (0.22 if size < 80 else 0.2)

    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}">'
        f'<defs><filter id="rg{uid}" x="-50%" y="-50%" width="200%" height="200%">'
        f'<feGaussianBlur stdDeviation="2" result="b"/>'
        f'<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
        f'<circle cx="{centre}" cy="{centre}" r="{radius}" fill="none" stroke="rgba(255,255,255,0.09)" stroke-width="5"/>'
        f'<circle cx="{centre}" cy="{centre}" r="{radius}" fill="none" stroke="{color}" stroke-width="5" '
        f'stroke-linecap="round" stroke-dasharray="{dash:.2f} {circumference - dash:.2f}" '
        f'transform="rotate(-90 {centre} {centre})" filter="url(#rg{uid})"/>'
        f'<text x="{centre}" y="{centre + font * 0.35}" text-anchor="middle" fill="#ffffff" '
        f'font-size="{font:.1f}" font-weight="700" font-family="Exo 2, sans-serif">{esc(label)}</text></svg>'
    )


def area_chart_svg(values, uid, height=70):
    width = 320
    pad = 6

    if not values:
        return (
            f'<svg viewBox="0 0 {width} {height}" width="100%" height="{height}" preserveAspectRatio="none">'
            f'<line x1="0" y1="{height - 10}" x2="{width}" y2="{height - 10}" stroke="#46607a" '
            f'stroke-dasharray="4 6" vector-effect="non-scaling-stroke"/></svg>'
        )

    if len(values) == 1:
        values = [values[0], values[0]]

    step = (width - 2 * pad) / (len(values) - 1)
    points = [
        (pad + i * step, pad + (1 - v / 100) * (height - 2 * pad))
        for i, v in enumerate(values)
    ]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    area = f"{points[0][0]:.1f},{height} {line} {points[-1][0]:.1f},{height}"

    return (
        f'<svg viewBox="0 0 {width} {height}" width="100%" height="{height}" preserveAspectRatio="none">'
        f'<defs>'
        f'<linearGradient id="af{uid}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{PURPLE}" stop-opacity="0.55"/>'
        f'<stop offset="100%" stop-color="{PURPLE}" stop-opacity="0"/></linearGradient>'
        f'<linearGradient id="al{uid}" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0%" stop-color="{PURPLE}"/><stop offset="100%" stop-color="{CYAN}"/></linearGradient>'
        f'</defs>'
        f'<polygon points="{area}" fill="url(#af{uid})"/>'
        f'<polyline points="{line}" fill="none" stroke="url(#al{uid})" stroke-width="2.4" '
        f'stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'
    )


def bars_svg(values, colors, uid):
    """Vertical glowing bars for a list of 0-100 values (latest scans)."""
    width, height = 560, 250
    left, right, top, bottom = 38, 10, 12, 28

    values = values[-20:]
    colors = colors[-20:]
    count = max(len(values), 1)
    slot = (width - left - right) / count
    bar_w = min(slot * 0.55, 34)
    base = height - bottom
    chart_h = base - top

    grid = ""
    for pct in (0, 25, 50, 75, 100):
        y = base - chart_h * pct / 100
        grid += (
            f'<line x1="{left}" y1="{y:.1f}" x2="{width - right}" y2="{y:.1f}" stroke="rgba(255,255,255,0.08)"/>'
            f'<text x="{left - 8}" y="{y + 4:.1f}" text-anchor="end" fill="#6f879b" font-size="10">{pct}</text>'
        )

    bars = ""
    first_index = 0
    for i, (value, color) in enumerate(zip(values, colors)):
        x = left + i * slot + (slot - bar_w) / 2
        bar_h = max(chart_h * value / 100, 3)
        y = base - bar_h
        bars += (
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{bar_h:.1f}" rx="5" '
            f'fill="url(#bg{uid}{color[1:]})" filter="url(#bf{uid})"/>'
        )
        if count <= 10 or i % 2 == 0:
            bars += (
                f'<text x="{x + bar_w / 2:.1f}" y="{height - 8}" text-anchor="middle" '
                f'fill="#6f879b" font-size="10">{i + 1 + first_index}</text>'
            )

    gradients = ""
    for color in {PINK, CYAN}:
        gradients += (
            f'<linearGradient id="bg{uid}{color[1:]}" x1="0" y1="1" x2="0" y2="0">'
            f'<stop offset="0%" stop-color="{PURPLE}"/><stop offset="100%" stop-color="{color}"/></linearGradient>'
        )

    return (
        f'<svg viewBox="0 0 {width} {height}" width="100%" xmlns="http://www.w3.org/2000/svg">'
        f'<defs>{gradients}<filter id="bf{uid}" x="-30%" y="-30%" width="160%" height="160%">'
        f'<feGaussianBlur stdDeviation="2.5" result="b"/>'
        f'<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
        f'{grid}{bars}</svg>'
    )


def donut_svg(parts, uid, centre_value, centre_label):
    radius = 62
    circumference = 2 * math.pi * radius
    total = sum(value for value, _ in parts)

    rings = (
        f'<circle cx="85" cy="85" r="{radius}" fill="none" stroke="rgba(255,255,255,0.08)" stroke-width="14"/>'
    )

    offset = 0
    if total:
        for value, color in parts:
            if value <= 0:
                continue
            dash = value / total * circumference
            rings += (
                f'<circle cx="85" cy="85" r="{radius}" fill="none" stroke="{color}" stroke-width="14" '
                f'stroke-dasharray="{dash:.2f} {circumference - dash:.2f}" stroke-dashoffset="{-offset:.2f}" '
                f'transform="rotate(-90 85 85)" filter="url(#dg{uid})"/>'
            )
            offset += dash

    return (
        f'<svg width="170" height="170" viewBox="0 0 170 170">'
        f'<defs><filter id="dg{uid}" x="-30%" y="-30%" width="160%" height="160%">'
        f'<feGaussianBlur stdDeviation="2.5" result="b"/>'
        f'<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
        f'{rings}'
        f'<text x="85" y="86" text-anchor="middle" fill="#ffffff" font-size="30" font-weight="700" '
        f'font-family="Exo 2, sans-serif">{esc(centre_value)}</text>'
        f'<text x="85" y="106" text-anchor="middle" fill="{MUTED}" font-size="10" letter-spacing="1">{esc(centre_label)}</text>'
        f'</svg>'
    )


def topo_node(x, y, label, sub, icon, color, size=44, dim=False):
    half = size / 2
    scale = size * 0.6 / 24
    stroke = 2 / scale
    opacity = 0.45 if dim else 1
    gx = x - 12 * scale
    gy = y - 12 * scale

    return (
        f'<g opacity="{opacity}">'
        f'<ellipse cx="{x}" cy="{y + half + 8}" rx="{half + 12}" ry="9" fill="none" stroke="{color}" stroke-opacity="0.55" stroke-width="1.5"/>'
        f'<ellipse cx="{x}" cy="{y + half + 8}" rx="{half + 3}" ry="5" fill="{color}" fill-opacity="0.14"/>'
        f'<rect x="{x - half}" y="{y - half}" width="{size}" height="{size}" rx="11" fill="{color}" fill-opacity="0.08" '
        f'stroke="{color}" stroke-width="2" filter="url(#tglow)"/>'
        f'<g transform="translate({gx:.1f},{gy:.1f}) scale({scale:.3f})" fill="none" stroke="{color}" '
        f'stroke-width="{stroke:.2f}" stroke-linecap="round" stroke-linejoin="round">{GLYPHS[icon]}</g>'
        f'<text x="{x}" y="{y + half + 32}" text-anchor="middle" fill="#d7ecf7" font-size="13" font-weight="500">{esc(label)}</text>'
        f'<text x="{x}" y="{y + half + 47}" text-anchor="middle" fill="#7e97ab" font-size="11">{esc(sub)}</text>'
        f'</g>'
    )


def topo_link(x1, y1, x2, y2, color, opacity=0.9):
    mid = (x1 + x2) / 2
    return (
        f'<path d="M{x1} {y1} C{mid} {y1}, {mid} {y2}, {x2} {y2}" fill="none" stroke="{color}" '
        f'stroke-width="1.8" stroke-opacity="{opacity}" class="flow"/>'
    )


def topology_svg(rows, phishing_total, legitimate_total, feature_total):
    ex, ey = 310, 280
    mx, my = 485, 280
    px, py = 665, 150
    lx, ly = 665, 410
    ux = 95

    recent = rows[-5:]
    count = len(recent)

    links = ""
    nodes = ""

    if count:
        for i, row in enumerate(recent):
            y = 280 + (i - (count - 1) / 2) * 100
            is_phish = row["classification"] == "Phishing"
            color = PINK if is_phish else CYAN
            links += topo_link(ux + 24, y, ex - 24, ey, color, 0.75)
            nodes += topo_node(
                ux, y,
                short_host(row["url"], 18),
                f'{row["phishing"] * 100:.0f}% phishing score',
                "alert" if is_phish else "globe",
                color,
                size=40
            )
    else:
        for y in (140, 250, 360):
            nodes += topo_node(ux, y, "Awaiting scan", "no URL yet", "globe", "#5b7388", size=40, dim=True)

    links += topo_link(ex + 26, ey, mx - 30, my, TEAL, 0.9)
    links += topo_link(mx + 30, my, px - 26, py, PINK, 0.9 if phishing_total else 0.35)
    links += topo_link(mx + 30, my, lx - 26, ly, CYAN, 0.9 if legitimate_total else 0.35)

    nodes += topo_node(ex, ey, "Feature Extractor", f"{feature_total} URL features", "grid", TEAL, size=48)
    nodes += topo_node(mx, my, "Random Forest V2", "Classification model", "shield", PURPLE, size=58)
    nodes += topo_node(px, py, "Phishing", f"{phishing_total} detected", "alert", PINK, size=48)
    nodes += topo_node(lx, ly, "Legitimate", f"{legitimate_total} classified", "check", CYAN, size=48)

    return (
        f'<svg viewBox="0 0 760 560" preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg">'
        f'<defs><filter id="tglow" x="-50%" y="-50%" width="200%" height="200%">'
        f'<feGaussianBlur stdDeviation="3" result="b"/>'
        f'<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
        f'{links}{nodes}</svg>'
    )


# ============================================================
# 6. URL FEATURE EXTRACTION - V2  (unchanged)
# ============================================================

def extract_url_features_v2(url):

    parsed = urlparse(url)

    hostname = parsed.hostname or ""
    path = parsed.path or ""
    query = parsed.query or ""

    try:
        ipaddress.ip_address(hostname)
        is_domain_ip = 1
    except ValueError:
        is_domain_ip = 0

    domain_parts = hostname.split(".") if hostname else []

    tld = domain_parts[-1] if len(domain_parts) > 1 else ""

    subdomain_count = max(len(domain_parts) - 2, 0)

    path_special_chars = sum(
        1 for char in path
        if char in string.punctuation
    )

    query_special_chars = sum(
        1 for char in query
        if char in string.punctuation
    )

    obfuscated_chars = re.findall(
        r"%[0-9a-fA-F]{2}",
        url
    )

    features = {
        "DomainLength": len(hostname),
        "IsDomainIP": is_domain_ip,
        "TLDLength": len(tld),
        "NoOfSubDomain": subdomain_count,
        "PathLength": len(path),
        "PathDirectoryCount": len([
            item for item in path.split("/")
            if item
        ]),
        "PathDigitCount": sum(
            char.isdigit() for char in path
        ),
        "PathSpecialCharCount": path_special_chars,
        "QueryLength": len(query),
        "QueryParameterCount": (
            len(query.split("&")) if query else 0
        ),
        "QueryDigitCount": sum(
            char.isdigit() for char in query
        ),
        "QuerySpecialCharCount": query_special_chars,
        "HasObfuscation": int(bool(obfuscated_chars)),
        "NoOfObfuscatedChar": len(obfuscated_chars),
        "IsHTTPS": int(parsed.scheme.lower() == "https")
    }

    return features


# ============================================================
# 7. URL VALIDATION  (unchanged)
# ============================================================

def validate_url(url):

    url = url.strip()

    if not url:
        return False, "Please enter a website URL."

    if " " in url:
        return False, "URL should not contain spaces."

    if not re.match(r"^https?://", url, re.IGNORECASE):
        return False, "Enter a URL starting with http:// or https://."

    try:
        parsed = urlparse(url)

        if not parsed.hostname:
            return False, "Please enter a valid website hostname."

        if "." not in parsed.hostname and not re.match(
            r"^\d{1,3}(\.\d{1,3}){3}$",
            parsed.hostname
        ):
            return False, "Please enter a valid domain name."

        return True, None

    except Exception:
        return False, "The URL format is invalid."


# ============================================================
# 8. MODEL PREDICTION  (unchanged)
# ============================================================

def predict_url(url):

    features = extract_url_features_v2(url)

    input_df = pd.DataFrame(
        [features]
    )

    input_df = input_df.reindex(
        columns=feature_columns,
        fill_value=0
    )

    prediction = int(model.predict(input_df)[0])

    probabilities = model.predict_proba(input_df)[0]

    class_probabilities = {
        int(class_label): float(probability)
        for class_label, probability in zip(
            model.classes_,
            probabilities
        )
    }

    phishing_score = class_probabilities.get(0, 0.0)
    legitimate_score = class_probabilities.get(1, 0.0)

    classification = (
        "Phishing" if prediction == 0 else "Legitimate"
    )

    return {
        "url": url,
        "classification": classification,
        "prediction": prediction,
        "phishing": phishing_score,
        "legitimate": legitimate_score,
        "features": features,
        "timestamp": datetime.now().strftime(
            "%d %b %Y, %H:%M:%S"
        ),
        "highest_score": max(
            phishing_score,
            legitimate_score
        )
    }


# ============================================================
# 9. SESSION STATISTICS  (same calculations as before, computed once)
# ============================================================

history = st.session_state.history

total = len(history)

phishing_count = sum(
    1 for row in history
    if row["classification"] == "Phishing"
)

legitimate_count = sum(
    1 for row in history
    if row["classification"] == "Legitimate"
)

phishing_percentage = phishing_count / total * 100 if total else 0
legitimate_percentage = legitimate_count / total * 100 if total else 0

average_score = (
    sum(row["highest_score"] for row in history) / total * 100
    if total else 0
)

https_count = sum(row["features"]["IsHTTPS"] for row in history)
ip_count = sum(row["features"]["IsDomainIP"] for row in history)
obfuscated_count = sum(row["features"]["HasObfuscation"] for row in history)

average_url_length = (
    sum(len(row["url"]) for row in history) / total
    if total else 0
)

suspicious_pattern_count = sum(
    1 for row in history
    if row["features"]["IsHTTPS"] == 0 or row["features"]["NoOfSubDomain"] >= 3
)

tier_counts = {"critical": 0, "high": 0, "medium": 0, "low": 0}
for row in history:
    tier_counts[risk_tier(row)] += 1


def get_importances():
    if (
        MODEL_LOADED
        and hasattr(model, "feature_importances_")
        and len(feature_columns) == len(model.feature_importances_)
    ):
        pairs = sorted(
            zip(feature_columns, model.feature_importances_),
            key=lambda item: item[1],
            reverse=True
        )
        return [(str(name), float(value)) for name, value in pairs]
    return []


importances = get_importances()


def model_param(name, fallback):
    value = getattr(model, name, None) if MODEL_LOADED else None
    return fallback if value is None else value


# ============================================================
# 10. SIDEBAR NAVIGATION
# ============================================================

PAGES = [
    "Overview",
    "URL Scanner",
    "Scan History",
    "Analytics",
    "Model Info",
    "Settings"
]

PAGE_ICONS = {
    "Overview": "▦",
    "URL Scanner": "⌕",
    "Scan History": "◷",
    "Analytics": "▥",
    "Model Info": "⊙",
    "Settings": "⚙"
}

with st.sidebar:

    for page_name in PAGES:

        is_active = st.session_state.active_page == page_name

        if st.button(
            f"{PAGE_ICONS[page_name]}\n{page_name}",
            key=f"nav_{page_name}",
            use_container_width=True,
            type="primary" if is_active else "secondary"
        ):
            st.session_state.active_page = page_name
            st.rerun()

    render(f"""
    <div class="side-foot">MODEL<b>{"RF-V2" if MODEL_LOADED else "OFFLINE"}</b></div>
    """)


# ============================================================
# 11. TOP NAVIGATION BAR
# ============================================================

def render_topbar():

    status_class = "" if MODEL_LOADED else "off"
    status_text = "MODEL ONLINE" if MODEL_LOADED else "MODEL OFFLINE"
    badge = f"<b>{phishing_count}</b>" if phishing_count else ""
    clock = datetime.now().strftime("%I:%M %p").lstrip("0")

    shield = (
        '<svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="#22e6e6" stroke-width="1.6" '
        'stroke-linecap="round" stroke-linejoin="round" style="filter:drop-shadow(0 0 6px rgba(34,230,230,.7))">'
        '<path d="M12 2.5 4.5 5.5v6c0 4.6 3.2 8.6 7.5 10 4.3-1.4 7.5-5.4 7.5-10v-6L12 2.5z"/>'
        '<path d="M14.8 9.2c-.6-.5-1.6-.8-2.6-.8-1.9 0-3.3 1.4-3.3 3.6s1.4 3.6 3.3 3.6c1 0 2-.3 2.6-.8v-2h-2.4"/></svg>'
    )

    render(f"""
    <div class="topbar">
        <div class="tb-left">
            {shield}
            <span class="tb-brand">PHISHGUARD AI</span>
            <span class="tb-sep"></span>
            <span class="tb-sub">Intelligent Phishing Detection System</span>
        </div>
        <div class="tb-right">
            <div class="tb-status {status_class}"><i></i>{status_text}</div>
            <div class="tb-bell">{glyph("bell", "#cfe9f5", 22)}{badge}</div>
            <div class="tb-avatar">PG</div>
            <span class="tb-sep hide-s"></span>
            <span class="tb-time">{clock}</span>
        </div>
    </div>
    """)


def render_page_title(title, subtitle):
    render(f"""
    <div class="page-title">{title}</div>
    <div class="page-subtitle">{subtitle}</div>
    """)


def render_footer():
    render("""
    <div class="footer">
        PHISHGUARD AI | EXPERIMENTAL MACHINE LEARNING PROTOTYPE<br>
        URL structure analysis only. The application does not visit websites or guarantee website safety.
    </div>
    """)


render_topbar()


# ============================================================
# 12. OVERVIEW PANELS
# ============================================================

def incidents_panel():

    items = [
        (row, "bad") for row in reversed(history)
        if risk_tier(row) in ("critical", "high")
    ]

    if len(items) < 3:
        items += [
            (row, "warn") for row in reversed(history)
            if risk_tier(row) == "medium"
        ]

    items = items[:3]

    if items:
        rows = ""
        for row, kind in items:
            color = PINK if kind == "bad" else AMBER
            icon = "alert" if kind == "bad" else "eye"
            label = "Phishing detected" if kind == "bad" else "Elevated risk score"
            marker = glyph("alert", color, 14) if kind == "bad" else ""
            rows += (
                f'<div class="inc">'
                f'<div class="inc-ico" style="border-color:{color}66;background:{color}1f">{glyph(icon, color, 15)}</div>'
                f'<div class="inc-txt"><div class="inc-t">{esc(short_host(row["url"], 26))}</div>'
                f'<div class="inc-s">{label} · {time_ago(row["timestamp"])}</div></div>'
                f'<div>{marker}</div></div>'
            )
    else:
        rows = '<div class="empty-note">No critical alerts yet. Phishing detections will be listed here.</div>'

    last_scan = f"Last scan {time_ago(history[-1]['timestamp'])}" if history else "No scans yet"

    if phishing_count:
        status = f'<span class="status-chip bad">{phishing_count} PHISHING</span>'
    else:
        status = '<span class="status-chip">ALL CLEAR</span>'

    body = f'{rows}<div class="inc-foot"><span>{last_scan}</span>{status}</div>'

    return panel("RECENT PHISHING DETECTIONS", body, height=204)


def posture_panel():

    recent = history[-12:]
    values = [row["legitimate"] * 100 for row in recent]

    overall = f"{legitimate_percentage:.0f}% Secure" if total else "No data yet"

    if total:
        axis = (
            f'<div class="axis"><span>Scan #{total - len(recent) + 1}</span>'
            f'<span>Legitimate score trend</span><span>Scan #{total}</span></div>'
        )
    else:
        axis = '<div class="axis"><span>Score trend appears after your first scan</span></div>'

    body = (
        f'<div class="overall"><span>Overall: <b>{overall}</b></span>'
        f'<span class="mini">Phishing {phishing_percentage:.0f}% · Legit {legitimate_percentage:.0f}%</span></div>'
        f'{area_chart_svg(values, "post", 70)}{axis}'
    )

    return panel("LEGITIMATE URL RATE", body, height=176)


def activity_panel():

    body = (
        f'<div class="act-sub">Scans, phishing detections and legitimate classifications</div>'
        f'<div class="act-stats">'
        f'<div><b>{total}</b><span>Analyzed</span></div>'
        f'<div><b style="color:{PINK}">{phishing_count}</b><span>Phishing</span></div>'
        f'<div><b style="color:{CYAN}">{legitimate_count}</b><span>Legitimate</span></div>'
        f'<div><b>{min(total, 5)}</b><span>Recent</span></div>'
        f'</div>'
        f'<div class="pbar-label"><span>Phishing detection rate</span><span>{phishing_percentage:.0f}%</span></div>'
        f'<div class="pbar"><i style="width:{phishing_percentage:.0f}%"></i></div>'
    )

    return panel("User Activity Monitoring", body, height=148)


def alert_overview_panel():

    recent = history[-8:]

    pills = ""
    for index in range(8):
        if index < len(recent):
            row = recent[index]
            height_pct = max(row["phishing"] * 100, 4)
            css = "pill bad" if row["classification"] == "Phishing" else "pill"
            pills += f'<div class="{css}"><i style="height:{height_pct:.0f}%"></i></div>'
        else:
            pills += '<div class="pill"></div>'

    body = (
        f'<div class="counts">'
        f'<div><b style="color:{PINK}">{tier_counts["critical"]}</b><span>Critical</span></div>'
        f'<div><b style="color:{AMBER}">{tier_counts["high"]}</b><span>High</span></div>'
        f'<div><b style="color:{YELLOW}">{tier_counts["medium"]}</b><span>Medium</span></div>'
        f'</div>'
        f'<div class="pills">{pills}</div>'
        f'<div class="pill-foot"><span>Latest 8 phishing scores</span><span>Total {total}</span></div>'
    )

    return panel("Alert Overview", body, height=252, variant="dual")


def threat_intel_panel():

    definitions = [
        ("Phishing classification", "mail", PINK, phishing_count),
        ("Suspicious URL patterns", "eye", AMBER, suspicious_pattern_count),
        ("IP-based domains", "ip", CYAN, ip_count),
        ("Obfuscated URLs", "code", PURPLE, obfuscated_count),
    ]

    rows = ""
    for name, icon, color, value in definitions:
        pct = value / total * 100 if total else 0
        rows += (
            f'<div class="ti"><div class="ti-row">'
            f'<div class="ti-ico">{glyph(icon, color, 14)}</div>'
            f'<div class="ti-name">{name}</div><div class="ti-count">{value}</div></div>'
            f'<div class="pbar"><i style="width:{pct:.0f}%"></i></div></div>'
        )

    body = f'<div class="ti-note">Recent threats:</div>{rows}'

    return panel("Threat Intelligence", body, height=252, variant="dual")


def model_health_panel():

    feature_total = len(feature_columns)

    top_name = importances[0][0] if importances else "Unavailable"
    top_pct = importances[0][1] * 100 if importances else 0

    rows = [
        ("Model", "RF-V2 Active" if MODEL_LOADED else "Offline", 100 if MODEL_LOADED else 0, GREEN if MODEL_LOADED else PINK, "mh1"),
        ("Features", f"{feature_total} loaded", min(feature_total / 15 * 100, 100), CYAN, "mh2"),
        ("Top Feature", top_name if len(top_name) <= 14 else top_name[:13] + "…", top_pct, PURPLE, "mh3"),
    ]

    body = ""
    for label, value, pct, color, uid in rows:
        body += (
            f'<div class="hrow"><div><div class="lbl">{label}</div>'
            f'<div class="val small" style="color:{color}">{esc(value)}</div></div>'
            f'{ring_svg(pct, color, uid, 54)}</div>'
        )

    return panel("Model & Asset Health", body, height=252, variant="dual")


def importance_panel():

    if importances:
        rows = ""
        top_value = importances[0][1] or 1
        for name, value in importances[:5]:
            width = value / top_value * 100
            rows += (
                f'<div class="imp"><div class="imp-top"><span>{esc(name)}</span><b>{value * 100:.1f}%</b></div>'
                f'<div class="pbar"><i style="width:{width:.0f}%"></i></div></div>'
            )
    else:
        rows = '<div class="empty-note">Feature importance is unavailable.</div>'

    return panel("Feature Importance", rows, height=252, variant="dual")


def topology_panel():

    svg = topology_svg(history, phishing_count, legitimate_count, len(feature_columns) or 15)

    shown = min(total, 5)
    legend = (
        f'<div class="legend-row">'
        f'<span><i style="background:{CYAN}"></i>Legitimate</span>'
        f'<span><i style="background:{PINK}"></i>Phishing</span>'
        f'<span><i style="background:{PURPLE}"></i>Model</span>'
        f'<span>Showing latest {shown} scan(s)</span></div>'
    )

    body = f'<div class="topo-wrap">{svg}{legend}</div>'

    chip = '<span class="live-chip"><i></i>Session Status</span>'

    return panel("URL ANALYSIS PIPELINE", body, cls="h-topo", right=chip)


# ============================================================
# 13. PAGE: OVERVIEW
# ============================================================

def page_overview():

    grid([
        cell(topology_panel(), "c8 r3"),
        cell(incidents_panel(), "c4"),
        cell(posture_panel(), "c4"),
        cell(activity_panel(), "c4"),
        cell(alert_overview_panel(), "c3"),
        cell(threat_intel_panel(), "c3"),
        cell(model_health_panel(), "c3"),
        cell(importance_panel(), "c3"),
    ])

    st.caption(
        "Risk tiers use the model's phishing score: Critical 80%+ (classified phishing), "
        "High below 80% (classified phishing), Medium 30%+ (classified legitimate). "
        "Suspicious patterns count URLs that are not HTTPS or have 3+ subdomains."
    )

    render_footer()


# ============================================================
# 14. PAGE: URL SCANNER
# ============================================================

def result_section(res):

    is_phish = res["classification"] == "Phishing"
    color = PINK if is_phish else CYAN
    tier_label, tier_color = TIER_META[risk_tier(res)]

    title = "PHISHING DETECTED" if is_phish else "LEGITIMATE WEBSITE"
    message = (
        "Classified as phishing by the model."
        if is_phish else
        "Classified as legitimate by the model."
    )
    icon = "alert" if is_phish else "shield"

    verdict_html = f"""
    <div class="verdict">
        <div class="verdict-ico" style="border-color:{color};background:{color}1f;box-shadow:0 0 26px {color}66">
            {glyph(icon, color, 40, 1.7)}
        </div>
        <div style="min-width:0">
            <div class="verdict-title" style="color:{color}">{title}</div>
            <div class="verdict-msg">{message}</div>
            <div class="verdict-url">{esc(res["url"])}</div>
            <div>
                <span class="badge" style="color:{tier_color};border-color:{tier_color}88;background:{tier_color}1a">{tier_label} RISK</span>
                <span class="badge" style="color:#9bb3c6;border-color:rgba(255,255,255,.18)">{esc(res["timestamp"])}</span>
            </div>
        </div>
    </div>
    """

    gauges_html = f"""
    <div class="gauges">
        <div class="gauge">{ring_svg(res["phishing"] * 100, PINK, "gp", 124, f'{res["phishing"] * 100:.2f}%')}
            <div class="cap">Phishing model score</div></div>
        <div class="gauge">{ring_svg(res["legitimate"] * 100, CYAN, "gl", 124, f'{res["legitimate"] * 100:.2f}%')}
            <div class="cap">Legitimate model score</div></div>
    </div>
    """


    feature_tiles = "".join(
        f'<div class="feat"><span>{esc(name)}</span><b>{esc(value)}</b></div>'
        for name, value in res["features"].items()
    )

    host = short_host(res["url"], 40)

    steps = [
        ("URL parsed", f"Hostname: {host}"),
        ("Features extracted", f'{len(res["features"])} structural features'),
        ("Random Forest V2 scored", f'Phishing {res["phishing"] * 100:.2f}% | Legitimate {res["legitimate"] * 100:.2f}%'),
        ("Classification complete", res["classification"]),
    ]

    steps_html = '<div class="steps">'
    for number, (name, detail) in enumerate(steps, start=1):
        steps_html += (
            f'<div class="step"><div class="step-dot">{glyph("check", CYAN, 15)}</div>'
            f'<div><b>{number}. {name}</b><span>{esc(detail)}</span></div></div>'
        )
    steps_html += "</div>"

    grid([
        cell(panel("Classification Result", verdict_html, variant="bad" if is_phish else "ok"), "c7"),
        cell(panel("Model Scores", gauges_html, variant="dual"), "c5"),
        cell(panel("Extracted URL Features", f'<div class="feat-grid">{feature_tiles}</div>'), "c8"),
        cell(panel("Scan Pipeline", steps_html, variant="purple"), "c4"),
    ])

    st.caption(
        "Model scores are not verified real-world probabilities. "
        "The application analyzes URL structure and does not visit websites."
    )


def page_scanner():

    render_page_title(
        "URL Scanner",
        "Analyze a website URL using the Random Forest V2 model."
    )

    with st.container(border=True):

        url = st.text_input(
            "Enter Website URL",
            placeholder="https://example.com",
            key="url_input"
        )

        analyze = st.button(
            "Analyze Website",
            type="primary",
            use_container_width=False
        )

        if analyze:

            if not MODEL_LOADED:

                st.error(
                    f"Model could not be loaded: {MODEL_ERROR}"
                )

            else:

                is_valid, validation_message = validate_url(url)

                if not is_valid:

                    st.error(validation_message)

                else:

                    scan_placeholder = st.empty()

                    scan_placeholder.markdown(
                        h("""
                        <div class="panel scan-panel purple">
                            <div class="panel-head"><span>Analyzing URL structure</span><span class="chev"></span></div>
                            <div class="scan-bar"><i></i></div>
                            <div class="scan-steps">
                                <span>Parsing URL</span>
                                <span>Extracting 15 features</span>
                                <span>Scoring with Random Forest V2</span>
                            </div>
                        </div>
                        """),
                        unsafe_allow_html=True
                    )

                    # Short pause so the scan animation is visible
                    time.sleep(0.6)

                    result = predict_url(url.strip())

                    st.session_state.history.append(result)

                    scan_placeholder.empty()

                    st.rerun()

    if st.session_state.history:
        result_section(st.session_state.history[-1])
    else:
        render(panel(
            "Awaiting Scan",
            '<div class="empty-note">Enter a website URL above and select <b>Analyze Website</b>. '
            'The classification, model scores and extracted features will appear here.</div>',
            variant="purple"
        ))

    render_footer()


# ============================================================
# 15. PAGE: SCAN HISTORY
# ============================================================

def page_history():

    render_page_title(
        "Scan History",
        "Review URLs analyzed during the current application session."
    )

    if not history:
        render(panel(
            "Scan Log",
            '<div class="empty-note">No scan history yet. Open URL Scanner to analyze your first website.</div>'
        ))
        render_footer()
        return

    rows_html = ""
    for number in range(total, 0, -1):
        row = history[number - 1]
        is_phish = row["classification"] == "Phishing"
        color = PINK if is_phish else CYAN
        tier_label, tier_color = TIER_META[risk_tier(row)]

        rows_html += (
            f'<tr><td>{number}</td>'
            f'<td class="url" title="{esc(row["url"])}">{esc(row["url"])}</td>'
            f'<td><span class="cls" style="color:{color};border-color:{color}88;background:{color}1a">{row["classification"].upper()}</span></td>'
            f'<td>{row["phishing"] * 100:.2f}%<span class="sbar"><i style="width:{row["phishing"] * 100:.0f}%;background:{PINK}"></i></span></td>'
            f'<td>{row["legitimate"] * 100:.2f}%<span class="sbar"><i style="width:{row["legitimate"] * 100:.0f}%;background:{CYAN}"></i></span></td>'
            f'<td><span class="cls" style="color:{tier_color};border-color:{tier_color}88;background:{tier_color}1a">{tier_label}</span></td>'
            f'<td>{esc(row["timestamp"])}</td></tr>'
        )

    table_html = (
        '<div class="tbl-wrap"><table class="hist"><thead><tr>'
        '<th>#</th><th>Website URL</th><th>Classification</th><th>Phishing Score</th>'
        '<th>Legitimate Score</th><th>Risk</th><th>Scanned At</th></tr></thead>'
        f'<tbody>{rows_html}</tbody></table></div>'
    )

    summary = (
        f'<span class="status-chip">{total} SCANS</span> '
        f'<span class="status-chip bad">{phishing_count} PHISHING</span> '
        f'<span class="status-chip">{legitimate_count} LEGITIMATE</span>'
    )

    render(panel("Scan Log", table_html, right=summary, variant="dual"))

    history_df = pd.DataFrame([
        {
            "Website URL": row["url"],
            "Classification": row["classification"],
            "Phishing Score": f'{row["phishing"] * 100:.2f}%',
            "Legitimate Score": f'{row["legitimate"] * 100:.2f}%',
            "Scanned At": row["timestamp"]
        }
        for row in history
    ])

    csv_data = history_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "Download Scan History CSV",
        data=csv_data,
        file_name="phishguard_scan_history.csv",
        mime="text/csv"
    )

    render_footer()


# ============================================================
# 16. PAGE: ANALYTICS
# ============================================================

def kpi(label, value, foot):
    return (
        f'<div class="kpi"><div class="k">{label}</div>'
        f'<div class="v">{value}</div><div class="f">{foot}</div></div>'
    )


def page_analytics():

    render_page_title(
        "Analytics",
        "Understand classification distribution and model scores."
    )

    kpis = (
        '<div class="kpis">'
        + kpi("Total Scans", total, "Current session")
        + kpi("Phishing", f'<span style="color:{PINK}">{phishing_count}</span>', f"{phishing_percentage:.1f}% of scanned URLs")
        + kpi("Legitimate", f'<span style="color:{CYAN}">{legitimate_count}</span>', f"{legitimate_percentage:.1f}% of scanned URLs")
        + kpi("Average Model Score", f"{average_score:.1f}%", "Average highest class score. Not model accuracy.")
        + "</div>"
    )

    if total:
        donut = donut_svg(
            [(legitimate_count, CYAN), (phishing_count, PINK)],
            "an", str(total), "TOTAL SCANS"
        )
        legend = (
            f'<div class="dleg">'
            f'<div><i style="background:{CYAN}"></i>Legitimate<small>{legitimate_count} ({legitimate_percentage:.0f}%)</small></div>'
            f'<div><i style="background:{PINK}"></i>Phishing<small>{phishing_count} ({phishing_percentage:.0f}%)</small></div>'
            f'</div>'
        )
        donut_body = f'<div class="donut-wrap">{donut}{legend}</div>'

        values = [row["phishing"] * 100 for row in history]
        colors = [PINK if row["classification"] == "Phishing" else CYAN for row in history]
        bars_body = bars_svg(values, colors, "sc")
    else:
        donut_body = '<div class="empty-note">Classification analytics will appear after your first scan.</div>'
        bars_body = '<div class="empty-note">Model scores will appear after your first scan.</div>'

    tier_rows = ""
    for key in ("critical", "high", "medium", "low"):
        label, color = TIER_META[key]
        count = tier_counts[key]
        pct = count / total * 100 if total else 0
        tier_rows += (
            f'<div class="tier"><div class="tier-top"><span>{label.title()} risk</span><b>{count}</b></div>'
            f'<div class="pbar"><i style="width:{pct:.0f}%;background:{color}"></i></div></div>'
        )

    trend_values = [row["legitimate"] * 100 for row in history[-20:]]
    trend = area_chart_svg(trend_values, "tr", 150)

    if total:
        trend += (
            f'<div class="axis"><span>Scan #{total - len(trend_values) + 1}</span>'
            f'<span>Legitimate score trend</span><span>Scan #{total}</span></div>'
        )
    else:
        trend += '<div class="empty-note">Score trend appears after your first scan.</div>'

    insight_html = (
        '<div class="kpis">'
        + kpi("HTTPS URLs", f"{https_count}/{total}", f"{https_count / total * 100:.1f}% of scanned URLs" if total else "No scans yet")
        + kpi("IP-Based Domains", ip_count, f"{ip_count / total * 100:.1f}% of scanned URLs" if total else "No scans yet")
        + kpi("Obfuscated URLs", obfuscated_count, f"{obfuscated_count / total * 100:.1f}% of scanned URLs" if total else "No scans yet")
        + kpi("Average URL Length", f"{average_url_length:.1f}", "Characters per scanned URL")
        + "</div>"
    )

    grid([
        cell(panel("Session Summary", kpis, variant="dual"), "c12"),
        cell(panel("Classification Distribution", donut_body), "c5"),
        cell(panel("Phishing Model Scores (per scan)", bars_body), "c7"),
        cell(panel("Risk Tier Distribution", tier_rows, variant="purple"), "c5"),
        cell(panel("Security Score Trend", trend, variant="purple"), "c7"),
        cell(panel("URL Security Insights", insight_html, variant="dual"), "c12"),
    ])

    render_footer()


# ============================================================
# 17. PAGE: MODEL INFORMATION
# ============================================================

def page_model_info():

    render_page_title(
        "Model Information",
        "Technical details of the trained phishing URL classification model."
    )

    estimators = model_param("n_estimators", 100)
    max_depth = model_param("max_depth", 20)
    random_state = model_param("random_state", 42)

    overview_rows = [
        ("Algorithm", "Random Forest Classifier"),
        ("Version", "V2"),
        ("Number of Features", len(feature_columns) or 15),
        ("Estimators", estimators),
        ("Maximum Depth", max_depth),
        ("Random State", random_state),
        ("Output Classes", "Phishing (0), Legitimate (1)"),
    ]

    overview_html = "".join(
        f'<div class="kv"><span>{label}</span><b>{esc(value)}</b></div>'
        for label, value in overview_rows
    )

    feature_total = len(feature_columns)

    if MODEL_LOADED:
        status_html = (
            f'<div class="gauges">'
            f'<div class="gauge">{ring_svg(100, GREEN, "mi1", 110, "LOADED")}<div class="cap">Model file</div></div>'
            f'<div class="gauge">{ring_svg(min(feature_total / 15 * 100, 100), CYAN, "mi2", 110, str(feature_total))}'
            f'<div class="cap">Feature columns</div></div></div>'
            f'<div class="note" style="margin-top:12px">Model and feature-column files loaded successfully. '
            f'The model analyzes URL structure and does not open or inspect the live website.</div>'
        )
    else:
        status_html = (
            f'<div class="verdict-title" style="color:{PINK};font-size:22px">MODEL LOADING FAILED</div>'
            f'<div class="note" style="margin-top:8px">{esc(MODEL_ERROR)}</div>'
        )

    chips = "".join(
        f'<span class="chip">{index}. {esc(name)}</span>'
        for index, name in enumerate(feature_columns, start=1)
    )
    features_html = (
        f'<div class="chips">{chips}</div>'
        if chips else '<div class="empty-note">No feature columns loaded.</div>'
    )

    if importances:
        top_value = importances[0][1] or 1
        imp_rows = ""
        for name, value in importances:
            width = value / top_value * 100
            imp_rows += (
                f'<div class="imp"><div class="imp-top"><span>{esc(name)}</span><b>{value * 100:.2f}%</b></div>'
                f'<div class="pbar"><i style="width:{width:.0f}%"></i></div></div>'
            )
    else:
        imp_rows = '<div class="empty-note">Feature importance is unavailable.</div>'

    grid([
        cell(panel("Model Overview", overview_html, variant="dual"), "c6"),
        cell(panel("Model Status", status_html, variant="purple"), "c6"),
        cell(panel("Input Features", features_html), "c12"),
        cell(panel("Random Forest Feature Importance", imp_rows, variant="dual"), "c12"),
    ])

    st.caption("Importance values are the trained Random Forest's feature importances for all input features.")

    render_footer()


# ============================================================
# 18. PAGE: SETTINGS
# ============================================================

def page_settings():

    render_page_title(
        "Settings",
        "Manage session scan data and application information."
    )

    session_html = (
        f'<div class="kpis">{kpi("Scans Stored", total, "In this session")}</div>'
        f'<div class="note" style="margin-top:10px">Scan history is stored in Streamlit session memory '
        f'and is cleared when the session resets.</div>'
    )

    about_html = """
    <div class="note">
        PhishGuard AI is an experimental machine-learning prototype for classifying website URLs.
        It uses URL structure features and a trained Random Forest V2 model.<br><br>
        <b style="color:#ffc2da">Important:</b> Model scores are not verified real-world probabilities.
        Do not use this prototype as the only basis for deciding whether a website is safe.
    </div>
    """

    grid([
        cell(panel("Session Data", session_html, variant="dual"), "c6"),
        cell(panel("About PhishGuard AI", about_html, variant="purple"), "c6"),
    ])

    if st.button(
        "Clear Session Scan History"
    ):

        st.session_state.history = []

        st.rerun()

    render_footer()


# ============================================================
# 19. PAGE ROUTER
# ============================================================

active_page = st.session_state.active_page

if active_page == "Overview":
    page_overview()

elif active_page == "URL Scanner":
    page_scanner()

elif active_page == "Scan History":
    page_history()

elif active_page == "Analytics":
    page_analytics()

elif active_page == "Model Info":
    page_model_info()

elif active_page == "Settings":
    page_settings()