import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from utils.api import get_logs

st.set_page_config(page_title="Audit Logs | AI Op Manager", page_icon="📋", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.log-card {
    background: #1a1d2e;
    border-left: 3px solid #7c8ef7;
    border-radius: 8px;
    padding: 12px 16px;
    margin-bottom: 8px;
}
.log-action { font-weight: 600; color: #e2e6ff; font-size: 0.9rem; }
.log-meta { color: #8b92b3; font-size: 0.78rem; margin-top: 4px; }
.chip {
    display: inline-block; padding: 2px 8px; border-radius: 20px;
    font-size: 0.72rem; font-weight: 600; margin-right: 6px;
    background: #2d3154; color: #a78bfa;
}
</style>
""", unsafe_allow_html=True)

st.markdown("## 📋 Audit Logs")
st.markdown("Full history of all actions performed across the system.")

col1, col2 = st.columns([4, 1])
with col2:
    if st.button("🔄 Refresh", use_container_width=True):
        st.rerun()

with st.spinner("Loading logs…"):
    data = get_logs()

if data.get("success") and data.get("logs"):
    logs = data["logs"]
    st.markdown(f"**{len(logs)} log entries found**")
    st.markdown("---")

    # Filter
    actions = sorted(set(l.get("action","") for l in logs))
    selected = st.multiselect("Filter by Action", actions, default=[])

    filtered = [l for l in logs if not selected or l.get("action") in selected]
    st.markdown(f"Showing **{len(filtered)}** entries")

    for log in filtered:
        ts = ""
        raw_ts = log.get("timestamp") or log.get("createdAt", "")
        if raw_ts:
            ts = str(raw_ts)[:19].replace("T", " ")

        ticket_id = str(log.get("ticketId", "—"))
        performed_by = str(log.get("performedBy", "—"))

        st.markdown(f"""
        <div class="log-card">
            <div class="log-action">🔹 {log.get("action", "Unknown Action")}</div>
            <div class="log-meta">
                <span class="chip">Ticket</span><code>{ticket_id[:20]}{"…" if len(ticket_id)>20 else ""}</code>
                &nbsp;&nbsp;
                <span class="chip">By</span><code>{performed_by[:20]}{"…" if len(performed_by)>20 else ""}</code>
                &nbsp;&nbsp;
                🕐 {ts}
            </div>
        </div>
        """, unsafe_allow_html=True)
else:
    st.warning("No logs found or backend is unreachable. Make sure `nodemon server.js` is running.")
