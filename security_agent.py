from llm.openai_client import ask_llm


SYSTEM_PROMPT = """
You are a senior security engineer.
Review the code diff and identify:

1. SQL Injection
2. XSS
3. Hardcoded secrets
4. Unsafe deserialization
5. Authentication issues

Return concise comments.
"""


def review_security(diff: str):
    return ask_llm(SYSTEM_PROMPT, diff)
