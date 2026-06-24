from agents import input_guardrail, GuardrailFunctionOutput

@input_guardrail
async def api_error_guardrail(ctx, agent, input_data):
    message = str(input_data).lower()

    api_keywords = [
        "500",
        "502",
        "503",
        "gateway timeout",
        "api error",
        "service unavailable",
        "internal server error"
    ]

    if any(keyword in message for keyword in api_keywords):
        return GuardrailFunctionOutput(
            tripwire_triggered=True,
            output_info="Must run test_api_tool before responding."
        )
    
    return GuardrailFunctionOutput(
        tripwire_triggered=False,
        output_info="No API errors detected."
    )