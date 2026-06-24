import asyncio
import sys
import os
import json


sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from agents import Runner
from agent.billing_agent import billing_agent
from traces.log import clear_traces , get_traces


async def main():

    clear_traces()

    user_query = input(
        "Enter your query: "
    )

   


    result = await Runner.run(
        billing_agent,
        user_query
    )

    # print traces from traces.json
    with open("../traces/traces.json", "r") as f:
        traces = json.load(f)
        for trace in traces:
            print(trace)

    print("\n")
    print("=" * 50)
    print("FINAL RESPONSE")
    print("=" * 50)
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())