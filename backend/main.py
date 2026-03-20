from fastapi import FastAPI
from app.api.endpoints import router
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os
import vertexai
from dotenv import load_dotenv
import logging

load_dotenv()

# Global Vertex AI Init
GCP_PROJECT = os.getenv("GCP_PROJECT_ID")
GCP_LOCATION = os.getenv("GCP_LOCATION", "us-central1")
if GCP_PROJECT:
    vertexai.init(project=GCP_PROJECT, location=GCP_LOCATION)

try:
    import google.cloud.logging
    client = google.cloud.logging.Client()
    client.setup_logging()
except Exception:
    logging.basicConfig(level=logging.INFO)

logger = logging.getLogger("medical-harmonizer")

app = FastAPI(title="Medical History Harmonizer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api/v1")

@app.get("/health")
def health_check():
    return {"status": "ok"}

# Serve React Frontend from static folder
if os.path.exists("static"):
    app.mount("/assets", StaticFiles(directory="static/assets"), name="assets")
    app.mount("/vite.svg", StaticFiles(directory="static"), name="vite")
    
    @app.get("/{catchall:path}")
    def serve_react_app(catchall: str):
        # Allow API routes to 404 naturally instead of returning index.html
        if catchall.startswith("api/"):
            return {"detail": "Not Found"}
        return FileResponse("static/index.html")
