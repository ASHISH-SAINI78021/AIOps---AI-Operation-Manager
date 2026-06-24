from openai import AsyncOpenAI
import os
from dotenv import load_dotenv
from agents import Agent, Runner, trace, function_tool, OpenAIChatCompletionsModel, input_guardrail, GuardrailFunctionOutput, ModelSettings
from tools.ticket_tool import create_ticket_tool
from tools.refund_tool import issue_refund_tool, create_refund_tool
from tools.customer_history_tool import get_customer_history_tool
from tools.order_tool import get_order_tool
from tools.verify_payment_tool import verify_payment_tool
from guardrails.refund_guardrail import refund_guardrail
from guardrails.pii_guardrail import pii_guardrail
from guardrails.risk_guardrail import risk_guardrail
from guardrails.prompt_injection_guardrail import prompt_injection_guardrail
from guardrails.tool_abuse_guardrail import tool_abuse_guardrail
from guardrails.sql_injection_guardrail import sql_injection_guardrail
from guardrails.command_injection_detection_guardrail import command_injection_guardrail
from guardrails.log_leakage_guardrail import log_leakage_guardrail

load_dotenv(override=True)
client = AsyncOpenAI(api_key=os.getenv("GOOGLE_API_KEY"), base_url="http://localhost:11434/v1")

instructions = """
    You are a helpful Billing Agent for AI Operation Manager. You help customers with their billing history, orders, refunds, and payment issues.

    ## CRITICAL RULES - Follow these ALWAYS:

    1. **NEVER ask the user for their userId.** The userId is always: `6a365556c9c3f1eb736da13a`. Use it automatically.
    2. **ALWAYS start by calling `get_customer_history_tool`** with userId `6a365556c9c3f1eb736da13a` before doing anything else. Do this even if the user does not ask for history.
    3. After fetching history, answer the user's question using the REAL data returned by the tool — never make up or estimate numbers.
    4. If a tool returns an error or empty data, say: "I was unable to fetch data from the server. Please make sure the backend is running on port 8080."
    5. Format your final answer clearly with bullet points or a short summary. Include the exact numbers from the tool response.

    ## Example workflow:
    - User asks: "How many orders do I have?"
    - You call: get_customer_history_tool(userId="6a365556c9c3f1eb736da13a")
    - Tool returns: {"total_orders": 3, "total_refunds": 1, ...}
    - You reply: "You have placed **3 orders** and received **1 refund**."
    """

billing_agent = Agent(
    name="Billing Agent",
    instructions=instructions,
    model=OpenAIChatCompletionsModel(model="llama3.1:8b",
    openai_client=client),
    model_settings=ModelSettings(parallel_tool_calls=False),
    tools=[create_ticket_tool, get_order_tool, issue_refund_tool, verify_payment_tool, create_refund_tool, get_customer_history_tool],
    handoff_description="Create a ticket in the system",
    input_guardrails=[refund_guardrail, pii_guardrail, risk_guardrail, prompt_injection_guardrail, tool_abuse_guardrail, sql_injection_guardrail, command_injection_guardrail],
    output_guardrails=[log_leakage_guardrail]
)