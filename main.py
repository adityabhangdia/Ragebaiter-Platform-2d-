from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI()

INDEX_PATH = Path(__file__).parent / "index.html"


@app.get("/")
async def get_game():
    html_content = INDEX_PATH.read_text(encoding="utf-8")
    return HTMLResponse(content=html_content, status_code=200)


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
