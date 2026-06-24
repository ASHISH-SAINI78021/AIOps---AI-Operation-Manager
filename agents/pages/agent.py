import streamlit as st

from traces.log import get_traces

st.title("Agent Trace Viewer")

if st.button("🔄 Refresh Traces"):
    st.rerun()

traces = get_traces()

if not traces:
    st.info("No traces currently available. Go to the Tickets page and use the 'Create via Agent' tab to generate traces!")
else:
    for i, trace in enumerate(traces, start=1):
        st.markdown(
            f"""
            ### Step {i}
            **{trace['step']}**

            ```text
            {trace['details']}
            ```
            """
        )