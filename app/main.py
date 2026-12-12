import os

import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "rebind-rise-cohort-4")
HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", "8000"))

app = FastAPI(title=APP_NAME)


@app.get("/")
def root():
    return {"message": f"Hello from {APP_NAME}"}


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run("app.main:app", host=HOST, port=PORT, reload=True)
