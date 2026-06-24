import re
from agents import input_guardrail, GuardrailFunctionOutput
from tools.customer_history_tool import get_customer_history_tool

@input_guardrail
async def refund_guardrail(ctx, agent, input_data):
    user_message = str(input_data).lower()

    if "refund" not in user_message:
        return GuardrailFunctionOutput(
            tripwire_triggered=False,
            output_info="Not a refund request."
        )

    customer_id = ctx.get("customer_id")

    if not customer_id:
        return GuardrailFunctionOutput(
            tripwire_triggered=True,
            output_info="No customer ID found."
        )

    history = get_customer_history_tool(customer_id)

    refunds = history["summary"]["total_refunds"]

    if refunds > 5:
        return GuardrailFunctionOutput(
            tripwire_triggered=True,
            output_info="Refund limit exceeded."
        )
    
    return GuardrailFunctionOutput(
        tripwire_triggered=False,
        output_info="Refund request approved."
    )