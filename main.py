"""Seed project entry point for the backend-todo-v1 challenge.

This is a deliberately minimal, unimplemented FastAPI application. It boots
successfully and exposes a trivial health check, but it does NOT implement
the Todo API (`POST /todos`, `GET /todos`, `DELETE /todos/{id}`). Building
that API is the candidate's task.
"""

from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health() -> dict[str, str]:
    """Trivial route to prove the app boots. Not part of the Todo contract."""
    return {"status": "ok"}
