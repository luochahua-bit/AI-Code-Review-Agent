from llm.openai_client import ask_llm


SYSTEM_PROMPT = """
You are a performance optimization expert.
Review the code diff and identify:

1. N+1 query issues
2. Memory leaks
3. Inefficient loops
4. Large object allocations
5. Expensive API calls

Return concise comments.
"""


def review_performance(diff: str):
    return ask_llm(SYSTEM_PROMPT, diff)
