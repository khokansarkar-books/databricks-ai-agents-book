# Building AI Agents on Databricks (January 2027 edition)
# 18.5 Expert review with review queues
# As printed in the book. See ERRATA.md for corrections.

import mlflow
from mlflow.genai.databricks import review_queues as rq

mlflow.set_tracking_uri("databricks")
exp_id = mlflow.get_experiment_by_name("/Shared/support-supervisor-traces").experiment_id

correct = rq.create_review_question(
    exp_id,
    title="Is the answer correct under the current policy?",
    type="FEEDBACK",
    input=rq.InputCategorical(options=["pass", "fail"]),
)
escalate = rq.create_review_question(
    exp_id,
    title="Should the agent have opened a ticket?",
    type="FEEDBACK",
    input=rq.InputCategorical(options=["yes", "no", "not sure"]),
)

queue = rq.create_review_queue(
    exp_id, "Support policy review",
    question_ids=[correct.question_id, escalate.question_id],
)
rq.add_review_queue_member(exp_id, queue.queue_id, "support.lead@example.com")

flagged = mlflow.search_traces(
    experiment_ids=[exp_id],
    filter_string="tags.needs_review = 'returns'",
    max_results=50,
)
rq.add_review_queue_items(exp_id, queue.queue_id, trace_ids=list(flagged["trace_id"]))
