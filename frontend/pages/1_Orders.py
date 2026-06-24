import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from utils.api import get_order

st.set_page_config(page_title="Orders | AI Op Manager", page_icon="📦", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.result-card {
    background: linear-gradient(135deg, #1e2130, #252840);
    border: 1px solid #2d3154;
    border-radius: 12px;
    padding: 24px;
    margin-top: 16px;
}
.result-card h3 { color: #7c8ef7; margin: 0 0 16px; }
.field { display: flex; justify-content: space-between; padding: 8px 0; border-bottom: 1px solid #2d3154; }
.field:last-child { border-bottom: none; }
.field label { color: #8b92b3; font-size: 0.85rem; }
.field span { color: #e2e6ff; font-weight: 500; font-size: 0.9rem; }
.badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
}
.badge-pending { background:#2d2520; color:#f59e0b; }
.badge-processing { background:#1e2538; color:#7c8ef7; }
.badge-completed { background:#1a2d25; color:#34d399; }
.badge-cancelled { background:#2d1f1f; color:#f87171; }
</style>
""", unsafe_allow_html=True)

st.markdown("## 📦 Order Lookup")
st.markdown("Enter an Order ID to fetch its details from the database.")

with st.form("order_form"):
    order_id = st.text_input("Order ID", placeholder="e.g. 6a363f75afe8e7403610cb05")
    submitted = st.form_submit_button("🔍 Fetch Order", use_container_width=True)

if submitted:
    if not order_id.strip():
        st.error("Please enter a valid Order ID.")
    else:
        with st.spinner("Fetching order..."):
            result = get_order(order_id.strip())

        if result.get("success") and result.get("order"):
            order = result["order"]
            status = order.get("status", "pending")
            badge_class = f"badge-{status}"

            st.markdown(f"""
            <div class="result-card">
                <h3>Order Details</h3>
                <div class="field"><label>Order ID</label><span><code>{order.get("_id","—")}</code></span></div>
                <div class="field"><label>User ID</label><span><code>{order.get("userId","—")}</code></span></div>
                <div class="field"><label>Amount</label><span>₹ {order.get("amount","—")}</span></div>
                <div class="field"><label>Status</label><span><span class="badge {badge_class}">{status.upper()}</span></span></div>
                <div class="field"><label>Created At</label><span>{str(order.get("createdAt","—"))[:19].replace("T"," ")}</span></div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.error(f"❌ {result.get('message', 'Order not found.')}")
