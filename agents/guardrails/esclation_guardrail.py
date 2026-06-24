from agents import input_guardrail, GuardrailFunctionOutput

@input_guardrail
async def escalation_guardrail(ctx, agent, input_data):
    message = str(input_data).lower()

    critical_keywords = [
        "production down",
        "outage",
        "all users affected",
        "service unavailable",
        "system down"
    ]

    if any(keyword in message for keyword in critical_keywords):
        return GuardrailFunctionOutput(
            tripwire_triggered=True,
            output_info="Immediate escalation required."
        )
    
    return GuardrailFunctionOutput(
        tripwire_triggered=False,
        output_info="No escalation required."
    )