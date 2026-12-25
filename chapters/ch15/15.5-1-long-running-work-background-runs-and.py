# Building AI Agents on Databricks (January 2027 edition)
# 15.5 Long-running work: background runs and recovery
# As printed in the book. See ERRATA.md for corrections.

from databricks_agentkit import DurableAgentServer, InvocationContext

app = DurableAgentServer()

@app.invoke
async def invoke(input, context: InvocationContext) -> dict:
    await context.emit({"type": "status", "message": "Collecting this week's returns"})
    answer = await run_supervisor(input, session_id=context.session_id)
    return {"answer": answer}

@app.recover
async def recover(input, context: InvocationContext) -> dict:
    if context.attempt > 3:
        raise RuntimeError("giving up after 3 attempts")
    return await invoke(input, context)
