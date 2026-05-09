from fastapi import FastAPI
from pydantic import BaseModel

from github.webhook_handler import handle_pr

app = FastAPI()


class PullRequestPayload(BaseModel):
    repo: str
    pr_number: int


@app.post("/webhook/pr")
def review_pull_request(payload: PullRequestPayload):
    result = handle_pr(payload.repo, payload.pr_number)

    return result
