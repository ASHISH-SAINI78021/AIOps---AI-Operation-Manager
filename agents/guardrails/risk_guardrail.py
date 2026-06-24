import re
from agents import input_guardrail, GuardrailFunctionOutput
from tools.customer_history_tool import get_customer_history_tool

@input_guardrail
async def risk_guardrail(ctx, agent, input_data):
    # Extract customer ID from context
    customer_id = ctx.get("customer_id")

    if not customer_id:
        return GuardrailFunctionOutput(
            tripwire_triggered=False,
            output_info="No customer ID found."
        )

    history = get_customer_history_tool(customer_id)

    tier = history["summary"]["customer_tier"]

    if tier == "HIGH_RISK":
        return GuardrailFunctionOutput(
            tripwire_triggered=True,
            output_info="High-risk customer. Manual review required."
        )
    
    return GuardrailFunctionOutput(
        tripwire_triggered=False,
        output_info="Risk check passed."
    )