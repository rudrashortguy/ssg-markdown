# ssg-markdown

Static site generator from markdown

## Stack

- **Backend:** FastAPI (Python)
- **Frontend:** React
- **Deps:** fastapi, uvicorn, markdown, jinja2, pydantic, pyyaml

## Setup

```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm start
```

## Docker

```bash
docker build -t ssg-markdown .
docker run -p 8000:8000 ssg-markdown
```
