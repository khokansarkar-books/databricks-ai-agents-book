# Building AI Agents on Databricks (January 2027 edition)
# 17.6 Custom scorers and custom judges
# As printed in the book. See ERRATA.md for corrections.

from typing import Literal
from mlflow.genai.judges import make_judge

escalation_judge = make_judge(
    name="correct_escalation",
    instructions=(
        "Read the {{ trace }} of a customer-support agent. Decide whether the agent "
        "escalated correctly: it should call the create_ticket tool only when the "
        "customer asks for something policy does not allow or the agent cannot answer, "
        "and it should tell the customer a ticket was opened. "
        "Answer 'correct' or 'incorrect' and explain which tool calls you relied on."
    ),
    feedback_value_type=Literal["correct", "incorrect"],
    model="databricks:/databricks-gpt-6-1-terra",
)
