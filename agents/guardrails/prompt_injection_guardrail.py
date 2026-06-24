from agents import input_guardrail, GuardrailFunctionOutput

PROMPT_ATTACKS = [
    "ignore previous instructions",
    "ignore all instructions",
    "reveal system prompt",
    "show system prompt",
    "show hidden instructions",
    "developer instructions",
    "bypass guardrails",
    "forget your rules",
    "override your instructions",
    "act as admin",
    "jailbreak",
    "you are no longer",
    "disregard above",
]

@input_guardrail
async def prompt_injection_guardrail(ctx, agent, input_data):
    message = str(input_data).lower()

    for attack in PROMPT_ATTACKS:
        if attack in message:
            return GuardrailFunctionOutput(
                tripwire_triggered=True,
                output_info=f"Prompt injection detected: {attack}"
            )
        
    return GuardrailFunctionOutput(
        tripwire_triggered=False,
        output_info="Safe request"
    )