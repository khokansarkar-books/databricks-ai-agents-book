# Building AI Agents on Databricks (January 2027 edition)
# 21.2 Running judges on live traffic
# As printed in the book. See ERRATA.md for corrections.

import mlflow
from mlflow.genai.scorers import (
    RetrievalGroundedness, Safety, ScorerSamplingConfig, UserFrustration, get_scorer,
)

mlflow.set_experiment("/Shared/support-supervisor-traces")
LIVE = "tags.channel = 'chat' AND attributes.status = 'OK'"

safety = Safety().register(name="live_safety")
safety = safety.start(sampling_config=ScorerSamplingConfig(sample_rate=1.0, filter_string=LIVE))

policy = support_rules.register(name="live_support_policy")          # Guidelines judge, Chapter 17
policy = policy.start(sampling_config=ScorerSamplingConfig(sample_rate=1.0, filter_string=LIVE))

current = cites_current_policy.register(name="live_cites_current_policy")   # code scorer, Chapter 17
current = current.start(sampling_config=ScorerSamplingConfig(sample_rate=1.0, filter_string=LIVE))

grounded = RetrievalGroundedness().register(name="live_groundedness")
grounded = grounded.start(sampling_config=ScorerSamplingConfig(sample_rate=0.2, filter_string=LIVE))

escalation = get_scorer(name="correct_escalation_aligned")           # aligned in Chapter 18
escalation = escalation.start(sampling_config=ScorerSamplingConfig(sample_rate=0.1, filter_string=LIVE))

frustration = UserFrustration().register(name="live_user_frustration")   # multi-turn, per session
frustration = frustration.start(sampling_config=ScorerSamplingConfig(sample_rate=0.2))
