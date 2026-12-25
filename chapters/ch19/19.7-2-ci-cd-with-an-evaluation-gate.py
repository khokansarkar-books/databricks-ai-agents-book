# Building AI Agents on Databricks (January 2027 edition)
# 19.7 CI/CD with an evaluation gate
# As printed in the book. See ERRATA.md for corrections.

# ci/eval_gate.py
import argparse, json, sys
import mlflow
import mlflow.genai.datasets
from support_agent.evaluation import SCORERS, predict

parser = argparse.ArgumentParser()
parser.add_argument("--thresholds", required=True)
args = parser.parse_args()
thresholds = json.load(open(args.thresholds))

mlflow.set_experiment("/Shared/support-supervisor-traces")
results = mlflow.genai.evaluate(
    data=mlflow.genai.datasets.get_dataset("support.eval.support_eval"),
    predict_fn=predict,
    scorers=SCORERS,
)

failures = [
    f"{name}: {results.metrics.get(name, 0):.3f} < {minimum}"
    for name, minimum in thresholds.items()
    if results.metrics.get(name, 0) < minimum
]
print(f"Evaluation run: {results.run_id}")
if failures:
    print("Evaluation gate failed:\n  " + "\n  ".join(failures))
    sys.exit(1)
