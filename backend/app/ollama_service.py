"""
Service layer that talks to the local Ollama server.

Responsibilities:
- Build a strong prompt from the user's input.
- Call Ollama's /api/generate endpoint (no cloud, no API keys).
- Parse the model's JSON response robustly.
"""
import json
import re
import requests

from .config import OLLAMA_BASE_URL, OLLAMA_MODEL, OLLAMA_TIMEOUT
from .schemas import GenerateRequest, GenerateResponse


class OllamaError(Exception):
    """Raised when anything goes wrong while talking to Ollama."""
    pass


def _build_prompt(req: GenerateRequest) -> str:
    """
    Craft an instruction that forces the model to answer with strict JSON.
    Asking for JSON makes the output easy to parse and display.
    """
    return f"""You are an expert e-commerce copywriter.
Write compelling marketing copy for the product below.

Product Name: {req.product_name}
Category: {req.category}
Features (raw notes from the seller): {req.features}

Respond with ONLY a valid JSON object (no markdown, no code fences, no extra text)
using exactly this structure:
{{
  "title": "A polished, catchy product title (max 10 words)",
  "description": "A persuasive 3-4 sentence product description highlighting benefits",
  "tagline": "One short punchy marketing tagline (max 12 words)",
  "key_features": ["feature benefit 1", "feature benefit 2", "feature benefit 3", "feature benefit 4"]
}}
"""


def _extract_json(text: str) -> dict:
    """
    Pull a JSON object out of the model's raw text.
    Models sometimes wrap JSON in prose or code fences, so we defensively
    grab the first {...} block and parse it.
    """
    # Try a direct parse first.
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # Fall back: find the first balanced-looking JSON object via regex.
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise OllamaError("Model did not return valid JSON.")
    try:
        return json.loads(match.group(0))
    except json.JSONDecodeError as exc:
        raise OllamaError(f"Failed to parse model JSON: {exc}") from exc


def generate_description(req: GenerateRequest) -> GenerateResponse:
    """
    Send the prompt to Ollama and return a structured response.
    Raises OllamaError on connection issues, timeouts, or bad output.
    """
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": _build_prompt(req),
        "stream": False,          # We want the full answer in one shot.
        "format": "json",         # Ask Ollama to constrain output to JSON.
        "options": {"temperature": 0.7},
    }

    try:
        resp = requests.post(
            f"{OLLAMA_BASE_URL}/api/generate",
            json=payload,
            timeout=OLLAMA_TIMEOUT,
        )
        resp.raise_for_status()
    except requests.exceptions.ConnectionError as exc:
        raise OllamaError(
            "Could not connect to Ollama. Is it running on "
            f"{OLLAMA_BASE_URL}? Start it with `ollama serve`."
        ) from exc
    except requests.exceptions.Timeout as exc:
        raise OllamaError("Ollama took too long to respond.") from exc
    except requests.exceptions.HTTPError as exc:
        raise OllamaError(f"Ollama returned an HTTP error: {exc}") from exc

    # Ollama wraps the model output in a "response" field.
    raw_text = resp.json().get("response", "")
    data = _extract_json(raw_text)

    # Normalise key_features into a clean list of strings.
    features = data.get("key_features", [])
    if isinstance(features, str):
        features = [features]
    features = [str(f).strip() for f in features if str(f).strip()]

    return GenerateResponse(
        title=str(data.get("title", req.product_name)).strip(),
        description=str(data.get("description", "")).strip(),
        tagline=str(data.get("tagline", "")).strip(),
        key_features=features,
    )
