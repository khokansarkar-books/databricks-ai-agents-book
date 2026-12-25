# Building AI Agents on Databricks (January 2027 edition)
# 18.6 Checking and aligning judges
# As printed in the book. See ERRATA.md for corrections.

reviewed = mlflow.search_traces(
    experiment_ids=[exp_id],
    filter_string="tags.reviewed = 'true'",
    return_type="list",
)
train, holdout = reviewed[:40], reviewed[40:]

aligned_escalation = escalation_judge.align(train)   # default optimizer
aligned_escalation.register(experiment_id=exp_id, name="correct_escalation_aligned")
