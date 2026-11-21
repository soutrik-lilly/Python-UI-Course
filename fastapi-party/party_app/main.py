from pathlib import Path

from fastapi import FastAPI  # NEW
from fastapi.staticfiles import StaticFiles  # NEW

app = FastAPI()


# NEW
app.mount(
    "/party_app/static",
    StaticFiles(directory=Path(__file__).resolve().parent / "static"),
    name="static",
)
