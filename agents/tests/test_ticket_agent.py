import asyncio
from agents import Runner
from agent.ticket_agent import ticket_agent
from traces.log import get_traces

async def main():
    result = await Runner.run(ticket_agent, """
    Create a ticket.
    Title: Payment Failure
    Description: Customer payment is failing on checkout.
    userId: 6a365556c9c3f1eb736da13a
    Category: payment
    """)
    print(result.final_output)

    print("\n--- Agent Traces ---")
    for tr in get_traces():
        print(f"\n[{tr['step']}]")
        print(f"  {tr['details']}")

asyncio.run(main())