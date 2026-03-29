from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import uvicorn

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="MOD_002")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


@app.get("/")
def home():
    return FileResponse(BASE_DIR / "templates" / "index.html")


if __name__ == "__main__":
    uvicorn.run("run:app", host="0.0.0.0", port=8000)
