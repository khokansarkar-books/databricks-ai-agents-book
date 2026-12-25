# Building AI Agents on Databricks (January 2027 edition)
# 5.6 Wrapping an existing agent with ResponsesAgent
# As printed in the book. See ERRATA.md for corrections.

from uuid import uuid4
from mlflow.pyfunc import ResponsesAgent
from mlflow.types.responses import ResponsesAgentRequest, ResponsesAgentResponse

class SupportAgent(ResponsesAgent):
    def __init__(self, agent):
        self.agent = agent            # e.g. the LangGraph graph from 5.5

    def predict(self, request: ResponsesAgentRequest) -> ResponsesAgentResponse:
        messages = [m.model_dump() for m in request.input]
        result = self.agent.invoke({"messages": messages})
        text = result["messages"][-1].content
        return ResponsesAgentResponse(
            output=[self.create_text_output_item(text=text, id=str(uuid4()))]
        )
