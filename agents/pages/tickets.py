import streamlit as st
import sys, os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from utils.api import create_ticket, update_ticket, get_all_tickets

st.set_page_config(page_title="Tickets | AI Op Manager", page_icon="🎫", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.success-box { background:#1a2d25; border:1px solid #34d399; border-radius:10px; padding:16px 20px; color:#34d399; margin-top:12px; }
.error-box { background:#2d1f1f; border:1px solid #f87171; border-radius:10px; padding:16px 20px; color:#f87171; margin-top:12px; }
.section-header { color:#7c8ef7; font-size:1.1rem; font-weight:600; margin: 24px 0 8px; }
</style>
""", unsafe_allow_html=True)

st.markdown("## 🎫 Tickets")

tab1, tab2, tab3 = st.tabs(["➕ Create Ticket", "✏️ Update Ticket", "👀 View Tickets"])

with tab1:
    st.markdown('<p class="section-header">Open a new support ticket</p>', unsafe_allow_html=True)
    with st.form("create_ticket_form"):
        user_id = st.text_input("User ID", placeholder="MongoDB ObjectId of the user")
        title = st.text_input("Title", placeholder="Brief issue summary")
        description = st.text_area("Description", placeholder="Describe the issue in detail", height=120)
        category = st.selectbox("Category", ["payment", "refund", "technical", "delivery", "other"])
        submitted = st.form_submit_button("🚀 Create Ticket", use_container_width=True)

        if submitted:
            if not all([user_id.strip(), title.strip(), description.strip()]):
                st.error("All fields are required.")
            else:
                with st.spinner("Creating ticket..."):
                    res = create_ticket(user_id.strip(), title.strip(), description.strip(), category)
                    if res.get("success"):
                        t = res.get("ticket", {})
                        st.markdown(f"""
                <div class="success-box">
                    ✅ <strong>Ticket Created!</strong><br/>
                    ID: <code>{t.get("_id","—")}</code> &nbsp;·&nbsp; Status: <strong>{t.get("status","open")}</strong>
                </div>""", unsafe_allow_html=True)
                    else:
                        st.markdown(f'<div class="error-box">❌ {res.get("message","Failed to create ticket.")}</div>', unsafe_allow_html=True)

with tab2:
    st.markdown('<p class="section-header">Update an existing ticket\'s status</p>', unsafe_allow_html=True)
    with st.form("update_ticket_form"):
        ticket_id = st.text_input("Ticket ID", placeholder="MongoDB ObjectId of the ticket")
        new_status = st.selectbox("New Status", ["open", "in_progress", "resolved", "closed"])
        performed_by = st.text_input("Performed By (User ID)", placeholder="Who is making this update?")
        submitted2 = st.form_submit_button("💾 Update Ticket", use_container_width=True)

        if submitted2:
            if not all([ticket_id.strip(), performed_by.strip()]):
                st.error("Ticket ID and Performed By are required.")
            else:
                with st.spinner("Updating ticket..."):
                    res = update_ticket(ticket_id.strip(), new_status, performed_by.strip())
                    if res.get("success"):
                        t = res.get("ticket", {})
                        st.markdown(f"""
                <div class="success-box">
                    ✅ <strong>Ticket Updated!</strong><br/>
                    ID: <code>{t.get("_id","—")}</code> &nbsp;·&nbsp; New Status: <strong>{t.get("status","—")}</strong>
                </div>""", unsafe_allow_html=True)
                    else:
                        st.markdown(f'<div class="error-box">❌ {res.get("message","Failed to update ticket.")}</div>', unsafe_allow_html=True)

with tab3:
    st.markdown('<p class="section-header">All Tickets</p>', unsafe_allow_html=True)
    if st.button("🔄 Refresh Tickets", key="refresh_tickets"):
        st.rerun()

    with st.spinner("Loading tickets..."):
        t_res = get_all_tickets()

    if t_res.get("success"):
        tickets = t_res.get("tickets", [])
        if tickets:
            for t in tickets:
                uid = t.get("userId", "—")
                title = t.get("title", "—")
                desc = t.get("description", "—")
                cat = t.get("category", "unspecified")
                status = t.get("status", "open")
                tid = t.get("_id", "—")
                color = "#f59e0b" if status == "open" else "#34d399" if status == "resolved" else "#7c8ef7" if status == "in_progress" else "#8b92b3"
                st.markdown(f"""
                <div style="background:#1a1d2e; border:1px solid #2d3154; border-radius:10px; padding:16px 20px; margin-bottom:12px;">
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
                        <span style="color:#e2e8f0; font-weight:600; font-size:1.1rem;">{title}</span>
                        <span style="background:{color}33; color:{color}; padding:4px 8px; border-radius:6px; font-size:0.8rem; font-weight:600; text-transform:uppercase;">{status}</span>
                    </div>
                    <p style="color:#94a3b8; font-size:0.9rem; margin-top:0; margin-bottom:12px;">{desc}</p>
                    <div style="font-size:0.8rem; color:#64748b; display:flex; gap:16px;">
                        <span>🎫 ID: <code>{tid}</code></span>
                        <span>👤 User: <code>{uid}</code></span>
                        <span style="text-transform:capitalize;">📁 Category: {cat}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No tickets created yet.")
    else:
        st.error(f"Failed to fetch tickets: {t_res.get('message', 'Unknown error')}")
