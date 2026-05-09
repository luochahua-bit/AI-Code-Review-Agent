# AI Code Review Agent

## Install

```bash
pip install -r requirements.txt
```

## Run

```bash
uvicorn app:app --reload
```

## Test

```bash
curl -X POST http://localhost:8000/webhook/pr \
-H "Content-Type: application/json" \
-d '{
  "repo": "your-org/your-repo",
  "pr_number": 123
}'
```
