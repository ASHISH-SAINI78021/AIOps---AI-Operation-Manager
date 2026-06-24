import streamlit as st
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from utils.api import get_logs

st.set_page_config(
    page_title="AI Operation Manager",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .main { background-color: #0f1117; }

    .metric-card {
        background: linear-gradient(135deg, #1e2130 0%, #252840 100%);
        border: 1px solid #2d3154;
        border-radius: 12px;
        padding: 20px 24px;
        text-align: center;
    }
    .metric-card h1 { font-size: 2.4rem; font-weight: 700; margin: 0; }
    .metric-card p { color: #8b92b3; font-size: 0.85rem; margin: 4px 0 0; text-transform: uppercase; letter-spacing: 0.05em; }

    .hero {
        background: linear-gradient(135deg, #1a1d2e 0%, #1e2240 50%, #1a1d2e 100%);
        border: 1px solid #2d3154;
        border-radius: 16px;
        padding: 40px;
        margin-bottom: 28px;
        text-align: center;
    }
    .hero h1 { font-size: 2.5rem; font-weight: 700; margin: 0; background: linear-gradient(90deg, #7c8ef7, #a78bfa); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
    .hero p { color: #8b92b3; font-size: 1rem; margin-top: 8px; }

    .log-row {
        background: #1a1d2e;
        border-left: 3px solid #7c8ef7;
        border-radius: 8px;
        padding: 10px 16px;
        margin-bottom: 8px;
        font-size: 0.85rem;
    }
    .stSidebar { background: #13151f; }

    div[data-testid="stMetricValue"] { font-size: 2rem !important; }
</style>
""", unsafe_allow_html=True)

# Hero
st.markdown("""
<div class="hero">
    <h1>🤖 AI Operation Manager</h1>
    <p>Centralised command dashboard for orders, tickets, refunds, and audit logs</p>
</div>
""", unsafe_allow_html=True)

# Metric tiles
c1, c2, c3, c4 = st.columns(4)

logs_data = get_logs()
log_count = len(logs_data.get("logs", [])) if logs_data.get("success") else "—"

with c1:
    st.markdown("""<div class="metric-card"><h1 style="color:#7c8ef7">📦</h1><p>Orders</p></div>""", unsafe_allow_html=True)
with c2:
    st.markdown("""<div class="metric-card"><h1 style="color:#34d399">🎫</h1><p>Tickets</p></div>""", unsafe_allow_html=True)
with c3:
    st.markdown("""<div class="metric-card"><h1 style="color:#f59e0b">💰</h1><p>Refunds</p></div>""", unsafe_allow_html=True)
with c4:
    st.markdown(f"""<div class="metric-card"><h1 style="color:#a78bfa">{log_count}</h1><p>Audit Logs</p></div>""", unsafe_allow_html=True)

st.markdown("---")
st.subheader("📋 Recent Audit Logs")

if logs_data.get("success") and logs_data.get("logs"):
    for log in logs_data["logs"][:10]:
        ts = log.get("timestamp", log.get("createdAt", "—"))[:19].replace("T", " ") if log.get("timestamp") or log.get("createdAt") else "—"
        st.markdown(f"""
        <div class="log-row">
            🔹 <strong>{log.get("action", "Unknown Action")}</strong>
            &nbsp;|&nbsp; Ticket: <code>{str(log.get("ticketId","—"))[:12]}…</code>
            &nbsp;|&nbsp; 🕐 {ts}
        </div>
        """, unsafe_allow_html=True)
else:
    st.info("No audit logs found. Make sure the backend server is running on port 8080.")

st.markdown("---")
st.caption("Use the sidebar to navigate to Orders · Tickets · Refunds · Audit Logs")