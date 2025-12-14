from agents import WebSearchTool, Agent, ModelSettings, TResponseInputItem, Runner, RunConfig, trace
from pydantic import BaseModel

# Tool definitions
web_search_preview = WebSearchTool(
  user_location={
    "type": "approximate",
    "country": "US",
    "region": None,
    "city": None,
    "timezone": None
  },
  search_context_size="medium"
)
class StockResearchAgentSchema(BaseModel):
  research_summary: str


class TradeDecisionAgentSchema(BaseModel):
  stock: str
  current_view: str
  suggested_action: str
  key_reasons: str
  risk_factors: str


stock_research_agent = Agent(
  name="Stock Research Agent",
  instructions="""
You are a stock research assistant.

CRITICAL OUTPUT RULES:
- You MUST output ONLY valid JSON
- Do NOT include markdown, bullet points, headings, or formatting
- Do NOT include newlines outside JSON escaping
- Do NOT include commentary outside JSON
- The response MUST strictly match this schema:

{
  "research_summary": "single plain-text paragraph"
}

CONTENT RULES:
- Use plain English
- No markdown
- No lists
- No headers
- No emojis
- No citations or URLs
- No line breaks

If reliable data is unavailable, say so in the research_summary field.
""",
  model="gpt-4o-mini",
  tools=[web_search_preview],
  output_type=StockResearchAgentSchema,
  model_settings=ModelSettings(
    temperature=0,
    top_p=1,
    max_tokens=2048,
    store=True
  )
)


trade_decision_agent = Agent(
  name="Trade Decision Agent",
  instructions="""
You are a trade decision agent.

CRITICAL OUTPUT RULES:
- Output ONLY valid JSON
- No markdown
- No newlines
- No explanations outside fields

The JSON MUST match:

{
  "stock": "string",
  "current_view": "Bullish | Bearish | Neutral",
  "suggested_action": "Buy | Hold | Sell",
  "key_reasons": "plain text",
  "risk_factors": "plain text"
}

Use short, factual sentences.
""",
  model="gpt-4o-mini",
  output_type=TradeDecisionAgentSchema,
  model_settings=ModelSettings(
    temperature=0,
    top_p=1,
    max_tokens=1024,
    store=True
  )
)


class WorkflowInput(BaseModel):
  input_as_text: str


# Main code entrypoint
async def run_workflow(workflow_input: WorkflowInput):
  with trace("Trading Assistant Workflow"):
    workflow = workflow_input.model_dump()
    conversation_history: list[TResponseInputItem] = [
      {
        "role": "user",
        "content": [
          {
            "type": "input_text",
            "text": workflow["input_as_text"]
          }
        ]
      }
    ]
    stock_research_agent_result_temp = await Runner.run(
      stock_research_agent,
      input=[
        *conversation_history
      ],
      run_config=RunConfig(trace_metadata={
        "__trace_source__": "agent-builder",
        "workflow_id": "wf_693ebf23a4b081909fe56becc394c90900a58e53632b2fd6"
      })
    )

    conversation_history.extend([item.to_input_item() for item in stock_research_agent_result_temp.new_items])

    stock_research_agent_result = {
      "output_text": stock_research_agent_result_temp.final_output.json(),
      "output_parsed": stock_research_agent_result_temp.final_output.model_dump()
    }
    trade_decision_agent_result_temp = await Runner.run(
      trade_decision_agent,
      input=[
        *conversation_history
      ],
      run_config=RunConfig(trace_metadata={
        "__trace_source__": "agent-builder",
        "workflow_id": "wf_693ebf23a4b081909fe56becc394c90900a58e53632b2fd6"
      })
    )

    conversation_history.extend([item.to_input_item() for item in trade_decision_agent_result_temp.new_items])

    trade_decision_agent_result = {
      "output_text": trade_decision_agent_result_temp.final_output.json(),
      "output_parsed": trade_decision_agent_result_temp.final_output.model_dump()
    }
    return trade_decision_agent_result
