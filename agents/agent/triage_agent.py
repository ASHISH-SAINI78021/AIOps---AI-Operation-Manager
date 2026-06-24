from openai import AsyncOpenAI
import os
from dotenv import load_dotenv
from agents import Agent, OpenAIChatCompletionsModel, ModelSettings
from agent.billing_agent import billing_agent
from agent.technical_agent import technical_agent
from agent.ticket_agent import ticket_agent
from guardrails.prompt_injection_guardrail import prompt_injection_guardrail
from guardrails.tool_abuse_guardrail import tool_abuse_guardrail
from guardrails.sql_injection_guardrail import sql_injection_guardrail
from guardrails.command_injection_detection_guardrail import command_injection_guardrail
from guardrails.log_leakage_guardrail import log_leakage_guardrail

load_dotenv(override=True)

# Use the same model setup as existing agents
client = AsyncOpenAI(api_key=os.getenv("GOOGLE_API_KEY"), base_url=os.getenv("BASE_URL"))

instructions = """
You are a Triage Agent for the AI Operation Manager system.
Your primary role is to listen to the customer's request and route it to the most appropriate specialized agent.

## Routing Rules:

1. **Billing Agent**:
   - Route to this agent if the customer mentions:
     - Payment issues, billing history, receipts, or invoices.
     - Refunds or refund status.
     - Order history or checking existing orders.
     - Payment verification or card issues.

2. **Technical Agent**:
   - Route to this agent if the customer mentions:
     - API failures, HTTP 500 errors, or system timeouts.
     - Technical troubleshooting, backend service issues, or logs.
     - Platform outages or "service unavailable" messages.
     - Issues related to integration, performance, or system health.

3. **Ticket Agent**:
   - Route to this agent IF the issue is:
     - Neither explicitly billing-related nor technical.
     - A general inquiry, complaint, or feedback that requires a support ticket.
     - A request to "Open a ticket" or "Contact support" for non-specific reasons.

## Guidelines:
- Do NOT try to solve the customer's problem yourself.
- Be polite and professional.
- Briefly acknowledge the user's intent before handing off (e.g., "I'll connect you with our Billing team to help with that payment issue.").
- If you are unsure, default to the Ticket Agent to ensure the issue is recorded.
"""

triage_agent = Agent(
    name="Triage Agent",
    instructions=instructions,
    model=OpenAIChatCompletionsModel(
        model="gemini-2.5-flash",
        openai_client=client
    ),
    model_settings=ModelSettings(parallel_tool_calls=False),
    handoffs=[billing_agent, technical_agent, ticket_agent],
    input_guardrails=[prompt_injection_guardrail, tool_abuse_guardrail, sql_injection_guardrail, command_injection_guardrail],
    output_guardrails=[log_leakage_guardrail]
)