from github.github_client import get_pr_diff
from github.github_client import post_pr_comment

from agents.security_agent import review_security
from agents.performance_agent import review_performance
from agents.style_agent import review_style
from agents.summary_agent import summarize


def handle_pr(repo: str, pr_number: int):
    diff = get_pr_diff(repo, pr_number)

    security_review = review_security(diff)
    performance_review = review_performance(diff)
    style_review = review_style(diff)

    all_reviews = f"""
SECURITY REVIEW:
{security_review}

PERFORMANCE REVIEW:
{performance_review}

STYLE REVIEW:
{style_review}
"""

    summary = summarize(all_reviews)

    final_comment = f"""
## AI Code Review

{summary}
"""

    post_pr_comment(repo, pr_number, final_comment)

    return {
        "status": "success"
    }
