# rebind-rise-cohort-4

A minimal FastAPI starter.

```text
rebind-rise-cohort-4/
├── app/
│   ├── __init__.py
│   └── main.py
├── .env.example
├── .env            # your local copy (git-ignored)
└── requirements.txt
```

## Setup

```bash
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # then edit values
```

## Run

```bash
python -m app.main
# or
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000 and the API docs at http://127.0.0.1:8000/docs.
