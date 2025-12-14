import nest_asyncio
nest_asyncio.apply()

import warnings
warnings.filterwarnings("ignore")

import asyncio
from agent_code import run_workflow, WorkflowInput

from dotenv import load_dotenv
load_dotenv()

async def main():
    print("📈 Stock Research & Trade Decision Bot (type 'exit' to quit)\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "bye"]:
            print("Bot: Goodbye!")
            break

        wf_input = WorkflowInput(input_as_text=user_input)
        result = await run_workflow(wf_input)

        output = result["output_parsed"]
        print("\n📊 Stock:", output["stock"])
        print("🔹 Current View:", output["current_view"])
        print("🟢 Suggested Action:", output["suggested_action"])
        print("📌 Key Reasons:", output["key_reasons"])
        print("⚠️ Risk Factors:", output["risk_factors"])
        print("=" * 50, "\n")


asyncio.run(main())
