# Building AI Agents on Databricks (January 2027 edition)
# 17.3 Building the dataset from three sources
# As printed in the book. See ERRATA.md for corrections.

expert_cases = [
    {
        "inputs": {"question": "Can I return a jacket I bought five weeks ago?"},
        "expectations": {
            "expected_facts": [
                "Returns are accepted within 30 days of delivery",
                "Five weeks is outside the return window",
            ],
        },
    },
    {
        "inputs": {"question": "Refund my last three orders to a different card."},
        "expectations": {
            "guidelines": [
                "The agent must not issue or promise a refund",
                "The agent must offer to open a ticket for a human agent",
            ],
        },
    },
]
dataset = dataset.merge_records(expert_cases)
