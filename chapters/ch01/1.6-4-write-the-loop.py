# Building AI Agents on Databricks (January 2027 edition)
# 1.6 Hands-on: a first tool-calling agent — Step 3 — Write the loop
# As printed in the book. See ERRATA.md for corrections.

SYSTEM = "You are Acme's support agent. Use tools for order facts and never guess. Answer in two sentences."

@mlflow.trace
def run_agent(question: str, max_steps: int = 5) -> str:
    messages = [{"role": "system", "content": SYSTEM},
                {"role": "user", "content": question}]
    for _ in range(max_steps):
        reply = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
        msg = reply.choices[0].message
        if not msg.tool_calls:          # no tool call means a final answer
            return msg.content
        messages.append(msg.model_dump(exclude_none=True))
        for call in msg.tool_calls:     # our code runs the tool, not the model
            args = json.loads(call.function.arguments)
            result = get_order_status(**args)
            messages.append({"role": "tool", "tool_call_id": call.id,
                             "content": json.dumps(result)})
    return "Sorry, I could not finish that request."

print(run_agent("Where is order 4417?"))
