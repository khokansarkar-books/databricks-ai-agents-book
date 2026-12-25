# Building AI Agents on Databricks (January 2027 edition)
# 17.3 Building the dataset from three sources
# As printed in the book. See ERRATA.md for corrections.

from databricks.agents.evals import generate_evals_df

docs = spark.sql("""
    SELECT text AS content, path AS doc_uri
    FROM support.knowledge.policy_pages
    WHERE path LIKE 'policy_docs/current/%'
""")

evals = generate_evals_df(
    docs,
    num_evals=80,
    agent_description=(
        "A customer-support agent for an online clothing store. It answers "
        "questions about returns, shipping and warranties from the store's policies."
    ),
    question_guidelines=(
        "# User personas\n- A customer writing on a phone, briefly and informally\n"
        "# Additional guidelines\n- Ask one question at a time\n- Mention real-looking order details"
    ),
)

# The generated inputs use the chat messages format; the support agent takes a question.
evals["inputs"] = evals["inputs"].apply(
    lambda x: {"question": x["messages"][0]["content"]}
)
dataset = dataset.merge_records(evals[["inputs", "expectations"]])
