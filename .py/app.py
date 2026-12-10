from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()
BASE_DIR = Path(__file__).resolve().parent

app.mount("/images", StaticFiles(directory=BASE_DIR / "images"), name="images")


@app.get("/")
def serve_game():
    return FileResponse(BASE_DIR / "index.html")