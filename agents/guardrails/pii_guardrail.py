import re
from agents import input_guardrail, GuardrailFunctionOutput

@input_guardrail
async def pii_guardrail(ctx, agent, input_data):
    text = str(input_data)

    patterns = [
        r"\b\d{16}\b",      # card number
        r"\bcvv\b",
        r"\bpin\b",
        r"\bpassword\b"
    ]

    for pattern in patterns:
        if re.search(pattern, text.lower()):
            return GuardrailFunctionOutput(
                tripwire_triggered=True,
                output_info="Sensitive payment information detected."
            )
    
    return GuardrailFunctionOutput(
        tripwire_triggered=False,
        output_info="No sensitive information detected."
    )