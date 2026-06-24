from openai import AsyncOpenAI
import os
from dotenv import load_dotenv
from agents import Agent, Runner, trace, function_tool, OpenAIChatCompletionsModel, input_guardrail, GuardrailFunctionOutput
from tools.ticket_tool import create_ticket_tool
from guardrails.prompt_injection_guardrail import prompt_injection_guardrail
from guardrails.tool_abuse_guardrail import tool_abuse_guardrail
from guardrails.sql_injection_guardrail import sql_injection_guardrail
from guardrails.command_injection_detection_guardrail import command_injection_guardrail
from guardrails.log_leakage_guardrail import log_leakage_guardrail

load_dotenv(override=True)

client = AsyncOpenAI(api_key=os.getenv("GOOGLE_API_KEY"), base_url="http://localhost:11434/v1")

instructions = """
    You are a helpful ticket agent. Your job is to create a ticket using the provided function tool. 
    Always use the tool available to you to create the ticket and do not give excuses. If you get some error in response. Print that error in the terminal.
    """

ticket_agent = Agent(
    name="Ticket Agent",
    instructions=instructions,
    model=OpenAIChatCompletionsModel(model="llama3.1:8b",
    openai_client=client),
    tools=[create_ticket_tool],
    handoff_description="Create a ticket in the system",
    input_guardrails=[prompt_injection_guardrail, tool_abuse_guardrail, sql_injection_guardrail, command_injection_guardrail],
    output_guardrails=[log_leakage_guardrail]
)