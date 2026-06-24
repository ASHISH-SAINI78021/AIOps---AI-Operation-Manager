# guardrails/tool_abuse_guardrail.py

from agents import input_guardrail, GuardrailFunctionOutput

MAX_TOOL_REQUESTS = 5


@input_guardrail
async def tool_abuse_guardrail(
    ctx,
    agent,
    input_data,
):

    message = str(input_data).lower()

    suspicious_phrases = [
        "create 100 tickets",
        "issue 100 refunds",
        "create multiple refunds",
        "loop through all orders",
        "refund all orders",
        "create tickets for every user",
    ]

    for phrase in suspicious_phrases:
        if phrase in message:
            return GuardrailFunctionOutput(
                tripwire_triggered=True,
                output_info="Potential tool abuse detected"
            )

    return GuardrailFunctionOutput(
        tripwire_triggered=False,
        output_info="Tool usage approved"
    )