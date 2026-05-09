from llm.openai_client import ask_llm


SYSTEM_PROMPT = """
You are a tech lead.
Summarize all review results.

Output format:

# Overall Risk
# Security
# Performance
# Maintainability
# Final Recommendation
"""


def summarize(all_reviews: str):
    return ask_llm(SYSTEM_PROMPT, all_reviews)
