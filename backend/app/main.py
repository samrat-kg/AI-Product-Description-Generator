"""
FastAPI entry point for the AI Product Description Generator.

Run with:
    uvicorn app.main:app --reload
Interactive docs available at http://localhost:8000/docs
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .config import ALLOWED_ORIGINS, OLLAMA_MODEL
from .schemas import GenerateRequest, GenerateResponse
from .ollama_service import generate_description, OllamaError

app = FastAPI(
    title="AI Product Description Generator",
    description="Generate product copy locally using Ollama + qwen2.5:3b.",
    version="1.0.0",
)

# Allow the React dev server to call this API from the browser.
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    """Simple health/info endpoint."""
    return {"status": "ok", "model": OLLAMA_MODEL}


@app.post("/api/generate", response_model=GenerateResponse)
def generate(req: GenerateRequest):
    """
    Main endpoint: take product details and return AI-generated copy.
    Wraps the service layer and converts errors into clean HTTP responses.
    """
    try:
        return generate_description(req)
    except OllamaError as exc:
        # 503: the AI backend (Ollama) is unavailable or misbehaving.
        raise HTTPException(status_code=503, detail=str(exc))
    except Exception as exc:  # noqa: BLE001 - catch-all safety net
        raise HTTPException(status_code=500, detail=f"Unexpected error: {exc}")
