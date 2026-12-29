from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from main import orchestrator

app = FastAPI(title="Production Data Pipeline")

STATIC_DIR = Path(__file__).parent / "static"

app.mount("/css", StaticFiles(directory=STATIC_DIR / "css"), name="css")
app.mount("/js", StaticFiles(directory=STATIC_DIR / "js"), name="js")
app.mount("/assets", StaticFiles(directory=STATIC_DIR / "assets"), name="assets")


@app.get("/")
def root():
    return FileResponse(STATIC_DIR / "index.html", media_type="text/html")


@app.get(
    "/report",
    responses={
        200: {
            "description": "Final Report of the metrics",
            "content": {"application/pdf": {"example": "No example available"}},
        }
    },
)
def report():
    return FileResponse(
        orchestrator(),
        media_type="application/pdf",
        headers={"Content-Disposition": 'inline; filename="Final Report.pdf"'},
    )