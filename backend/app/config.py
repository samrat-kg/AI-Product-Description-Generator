"""
Application configuration.
All values can be overridden with environment variables so the app
stays flexible without touching code.
"""
import os

# Base URL where the local Ollama server is listening.
# Ollama's default is http://localhost:11434
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

# The local model we pull with: `ollama pull qwen2.5:3b`
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")

# How long (seconds) we wait for Ollama before giving up.
OLLAMA_TIMEOUT = int(os.getenv("OLLAMA_TIMEOUT", "120"))

# CORS: which frontend origins are allowed to call this API.
ALLOWED_ORIGINS = os.getenv(
    "ALLOWED_ORIGINS",
    "http://localhost:5173,http://localhost:3000",
).split(",")

