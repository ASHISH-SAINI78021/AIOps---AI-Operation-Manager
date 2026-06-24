from agents import input_guardrail, GuardrailFunctionOutput
from tools.customer_history_tool import get_customer_history_tool


@input_guardrail
async def duplicate_ticket_guardrail(ctx, agent, input_data):
    customer_id = ctx.get("customer_id")

    if not customer_id:
        return GuardrailFunctionOutput(
            tripwire_triggered=True,
            output_info="No customer ID found."
        )

    history = get_customer_history_tool(customer_id)

    open_tickets = history["summary"]["open_tickets"]

    message = str(input_data).lower()

    if open_tickets > 0 and (
        "payment" in message or
        "order" in message or
        "refund" in message
    ):
        return GuardrailFunctionOutput(
            tripwire_triggered=True,
            output_info="Customer already has open tickets."
        )
    
    return GuardrailFunctionOutput(
        tripwire_triggered=False,
        output_info="No duplicate issue found."
    )