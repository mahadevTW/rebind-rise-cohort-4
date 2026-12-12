# rebind-rise-cohort-4

A minimal FastAPI starter.

## Quick start

You need **Python 3.12+** and **git** (see [Prerequisites](#prerequisites) if you don't have them).

**Mac / Linux**

```bash
git clone https://github.com/mahadevTW/rebind-rise-cohort-4.git
cd rebind-rise-cohort-4
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -m app.main
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/mahadevTW/rebind-rise-cohort-4.git
cd rebind-rise-cohort-4
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python -m app.main
```

Then open http://127.0.0.1:8000/docs. The sections below explain each step and fix common problems.

## Project structure

```text
rebind-rise-cohort-4/
├── app/
│   ├── __init__.py
│   ├── chat.py      # OpenAI chat example
│   └── main.py      # FastAPI app
├── .env.example
├── .env            # your local copy (git-ignored)
└── requirements.txt
```

## Prerequisites

- **Python 3.12 or newer**
  - Mac: `brew install python@3.12` or the installer from https://www.python.org/downloads/
  - Windows: `winget install Python.Python.3.12` or the installer from https://www.python.org/downloads/ (tick **"Add python.exe to PATH"** during install)
- **git**: https://git-scm.com/downloads

Check your versions:

```bash
python3 --version   # Mac / Linux
python --version    # Windows
```

## Get the code

```bash
git clone https://github.com/mahadevTW/rebind-rise-cohort-4.git
cd rebind-rise-cohort-4
```

## Setup: Mac / Linux

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env              # then edit values
```

## Setup: Windows

Use **PowerShell** (not Command Prompt):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env       # then edit values
```

If activation fails with *"running scripts is disabled on this system"*, run this once, then activate again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Using **Command Prompt** instead:

```bat
python -m venv venv
venv\Scripts\activate.bat
pip install -r requirements.txt
copy .env.example .env
```

If `python` opens the Microsoft Store or is not found, try `py -3.12` instead of `python` (for example `py -3.12 -m venv venv`).

## Run

With the virtual environment activated (you will see `(venv)` in your prompt), the same commands work on every OS:

```bash
python -m app.main
# or
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000 and the API docs at http://127.0.0.1:8000/docs.

Stop the server with `Ctrl+C`. Leave the virtual environment with `deactivate`.

## OpenAI chat example

`app/chat.py` holds a two-turn conversation with the OpenAI Responses API. It keeps the full history so the second question has the context of the first.

1. Put your key in `.env`: `OPENAI_API_KEY=sk-...`
2. Run it with the virtual environment activated:

```bash
python -m app.chat
```

Import `ask()` from `app.chat` to use it in your own code.

## Configuration

Settings live in `.env` (copied from `.env.example`, never committed):

| Variable | Default | Purpose |
| --- | --- | --- |
| `APP_NAME` | `rebind-rise-cohort-4` | Name shown by the API |
| `HOST` | `127.0.0.1` | Address the server listens on |
| `PORT` | `8000` | Port the server listens on |
| `OPENAI_API_KEY` | placeholder | Your OpenAI API key |
| `OPENAI_MODEL` | `gpt-6.2-sol` | Model used by `app/chat.py` |
