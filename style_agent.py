from llm.openai_client import ask_llm


SYSTEM_PROMPT = """
You are a staff engineer.
Review code readability and maintainability.

Check:

1. Naming
2. Function length
3. Complexity
4. Duplication
5. Best practices
"""


def review_style(diff: str):
    return ask_llm(SYSTEM_PROMPT, diff)
