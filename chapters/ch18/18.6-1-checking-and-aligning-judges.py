# Building AI Agents on Databricks (January 2027 edition)
# 18.6 Checking and aligning judges
# As printed in the book. See ERRATA.md for corrections.

def agreement(judge_name: str, traces) -> float:
    matched = total = 0
    for t in traces:
        labels = [a for a in t.search_assessments(type="feedback") if a.name == judge_name]
        human = next((a for a in labels if a.source.source_type == "HUMAN"), None)
        judge = next((a for a in labels if a.source.source_type == "LLM_JUDGE"), None)
        if human and judge:
            total += 1
            matched += human.value == judge.value
    return matched / total if total else float("nan")
