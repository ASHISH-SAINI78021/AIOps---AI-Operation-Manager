import streamlit as st
import asyncio
import os
import sys
import sysconfig
from dotenv import load_dotenv

# Strip any .venv paths injected by uv/VIRTUAL_ENV to avoid ABI mismatch
sys.path = [p for p in sys.path if '.venv' not in p.replace('\\', '/')]

# Ensure system site-packages are loaded (Python 3.12 native)
for _sp in (sysconfig.get_path('purelib'), sysconfig.get_path('platlib')):
    if _sp and _sp not in sys.path:
        sys.path.insert(0, _sp)

# Add project root
_project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if _project_root not in sys.path:
    sys.path.insert(0, _project_root)

from agents import Runner
from agent.triage_agent import triage_agent

load_dotenv(override=True)

# Page Configuration
st.set_page_config(
    page_title="Agent Support Chat",
    page_icon="💬",
    layout="centered"
)

# Custom Styling for modern look
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    .stApp {
        background-color: #0e1117;
    }
    
    .stChatMessage {
        border-radius: 12px;
        padding: 15px;
        margin-bottom: 10px;
    }
    
    .stChatMessage[data-testimonial="user"] {
        background-color: #1e2130;
        border: 1px solid #2d3154;
    }
    
    .stChatMessage[data-testimonial="assistant"] {
        background-color: #161b22;
        border: 1px solid #30363d;
    }
    
    h1 {
        background: linear-gradient(90deg, #7c8ef7, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

st.title("🤖 AI Operation Support")
st.caption("How can I help you today? I'll route you to the best agent for your needs.")

# Initialize Chat History and Runner State
if "messages" not in st.session_state:
    st.session_state.messages = []

if "agent_context" not in st.session_state:
    st.session_state.agent_context = []

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

async def process_user_input(prompt):
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Prepare response container
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        response_placeholder.markdown("*(Agent is thinking...)*")
        
        try:
            # Prepare input by appending the new user message to the conversation history
            inputs = st.session_state.agent_context
            inputs.append({"role": "user", "content": prompt})
            
            # Execute agent logic statically via Runner.run()
            # The agents-py Runner.run returns a Result object containing the final state
            result = await Runner.run(triage_agent, inputs)
            
            # Update session state history with the entire execution history
            st.session_state.agent_context = result.to_input_list()
            
            # Final output is result.final_output
            response_text = result.final_output
            
            # If final_output is empty but there's a last message, use that
            if not response_text and inputs:
                last_msg = inputs[-1]
                if hasattr(last_msg, 'content'):
                    response_text = last_msg.content
                elif isinstance(last_msg, dict):
                    response_text = last_msg.get('content', '')

            if not response_text:
                response_text = "The agent completed its task but didn't provide a textual summary."

            response_placeholder.markdown(response_text)
            st.session_state.messages.append({"role": "assistant", "content": response_text})
            
        except Exception as e:
            import traceback
            error_details = traceback.format_exc()
            error_msg = f"Sorry, I encountered an error: {str(e)}"
            st.error(f"**Error Details:**\n```\n{error_details}\n```")
            response_placeholder.error(error_msg)
            st.session_state.messages.append({"role": "assistant", "content": error_msg})

# Chat Input
if prompt := st.chat_input("Enter your query here..."):
    asyncio.run(process_user_input(prompt))
