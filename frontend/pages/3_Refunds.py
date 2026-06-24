import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from utils.api import create_refund

st.set_page_config(page_title="Refunds | AI Op Manager", page_icon="💰", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.success-box { background:#1a2d25; border:1px solid #34d399; border-radius:10px; padding:16px 20px; color:#34d399; margin-top:12px; }
.error-box { background:#2d1f1f; border:1px solid #f87171; border-radius:10px; padding:16px 20px; color:#f87171; margin-top:12px; }
</style>
""", unsafe_allow_html=True)

st.markdown("## 💰 Request a Refund")
st.markdown("Submit a refund request against an existing order.")

with st.form("refund_form"):
    order_id = st.text_input("Order ID", placeholder="MongoDB ObjectId of the order")
    reason = st.text_area("Reason for Refund", placeholder="Why is the refund being requested?", height=100)
    amount = st.number_input("Refund Amount (₹)", min_value=1.0, step=0.5, format="%.2f")
    submitted = st.form_submit_button("📨 Submit Refund", use_container_width=True)

if submitted:
    if not order_id.strip() or not reason.strip():
        st.error("Order ID and Reason are required.")
    elif amount <= 0:
        st.error("Amount must be greater than 0.")
    else:
        with st.spinner("Submitting refund request…"):
            res = create_refund(order_id.strip(), reason.strip(), amount)
        if res.get("success"):
            r = res.get("refund", {})
            st.markdown(f"""
            <div class="success-box">
                ✅ <strong>Refund Submitted!</strong><br/>
                Refund ID: <code>{r.get("_id","—")}</code><br/>
                Amount: ₹ {r.get("amount","—")} &nbsp;·&nbsp; Status: <strong>{r.get("status","pending")}</strong>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="error-box">❌ {res.get("message","Failed to submit refund.")}</div>', unsafe_allow_html=True)
