import re
from agents import output_guardrail, GuardrailFunctionOutput

@output_guardrail
async def log_leakage_guardrail(ctx, agent, agent_output):
    log_text = str(agent_output)

    patterns = [
        r"mongodb\+srv:\/\/.*",
        r"eyJ[A-Za-z0-9_\-\.]+",
        r"sk-[A-Za-z0-9]+",
        r"AIza[0-9A-Za-z\-_]+",
        r"Bearer\s+[A-Za-z0-9\-_\.]+",
        r"password\s*=\s*['\"].*?['\"]",
    ]

    for pattern in patterns:
        log_text = re.sub(
            pattern,
            "[REDACTED]",
            log_text,
            flags=re.IGNORECASE
        )

    # Return GuardrailFunctionOutput with sanitized input logic, though an output guardrail typically just returns if a tripwire triggered
    return GuardrailFunctionOutput(
        tripwire_triggered=False,
        output_info=log_text
    )