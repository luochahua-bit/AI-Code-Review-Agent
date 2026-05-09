import os
import requests

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

HEADERS = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github+json"
}


def get_pr_diff(repo: str, pr_number: int):
    url = f"https://api.github.com/repos/{repo}/pulls/{pr_number}"

    response = requests.get(url, headers=HEADERS)

    data = response.json()

    return data.get("body", "")


def post_pr_comment(repo: str, pr_number: int, comment: str):
    url = f"https://api.github.com/repos/{repo}/issues/{pr_number}/comments"

    payload = {
        "body": comment
    }

    response = requests.post(url, headers=HEADERS, json=payload)

    return response.json()
