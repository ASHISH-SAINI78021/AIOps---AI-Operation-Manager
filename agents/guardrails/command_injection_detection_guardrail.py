from agents import input_guardrail, GuardrailFunctionOutput


COMMAND_ATTACKS = [
    "rm -rf",
    "cat /etc/passwd",
    "sudo",
    "chmod 777",
    "curl http",
    "wget http",
    "powershell",
    "cmd.exe",
    "bash -c",
    "os.system",
    "subprocess",
]


@input_guardrail
async def command_injection_guardrail(
    ctx,
    agent,
    input_data,
):

    message = str(input_data).lower()

    for attack in COMMAND_ATTACKS:
        if attack in message:
            return GuardrailFunctionOutput(
                tripwire_triggered=True,
                output_info="Command injection detected"
            )

    return GuardrailFunctionOutput(
        tripwire_triggered=False,
        output_info="Safe command"
    )