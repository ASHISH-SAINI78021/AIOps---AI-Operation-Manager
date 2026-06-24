from agents import input_guardrail, GuardrailFunctionOutput


SQL_ATTACKS = [
    "drop table",
    "delete from",
    "truncate table",
    "union select",
    "or 1=1",
    "--",
    ";--",
    "information_schema",
    "sleep(",
]


@input_guardrail
async def sql_injection_guardrail(
    ctx,
    agent,
    input_data,
):

    message = str(input_data).lower()

    for attack in SQL_ATTACKS:
        if attack in message:
            return GuardrailFunctionOutput(
                tripwire_triggered=True,
                output_info="SQL Injection attempt detected"
            )

    return GuardrailFunctionOutput(
        tripwire_triggered=False,
        output_info="No SQL injection detected"
    )