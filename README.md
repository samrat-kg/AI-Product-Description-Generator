# AI Product Description Generator

Generate product titles, descriptions, taglines, and key features **100% locally**
using [Ollama](https://ollama.com) + the `qwen2.5:3b` model. No cloud APIs, no keys.

## Tech Stack
- **Frontend:** React (Vite), JavaScript, HTML, CSS
- **Backend:** FastAPI, Python
- **AI:** Ollama running `qwen2.5:3b`

## Folder Structure
```
ai-product-generator/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── config.py          # Env-driven config (Ollama URL, model)
│   │   ├── schemas.py         # Pydantic request/response models
│   │   ├── ollama_service.py  # Prompt building + Ollama calls
│   │   └── main.py            # FastAPI app + routes
│   └── requirements.txt
└── frontend/
    ├── index.html
    ├── package.json
    ├── vite.config.js
    └── src/
        ├── main.jsx
        ├── App.jsx
        ├── api.js
        ├── index.css
        └── components/
            ├── Loader.jsx
            └── ResultCard.jsx
```

## Prerequisites
1. Install Ollama: https://ollama.com/download
2. Pull the model:
   ```bash
   ollama pull qwen2.5:3b
   ```
3. Make sure Ollama is running (it usually starts automatically, or run `ollama serve`).

## Run the Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Backend runs at http://localhost:8000 — docs at http://localhost:8000/docs

## Run the Frontend
```bash
cd frontend
npm install
npm run dev
```
Frontend runs at http://localhost:5173

## Usage
Open the frontend, enter a product name, pick a category, list some features,
and click **Generate**. The AI produces a title, description, tagline, and key
features — with a one-click **Copy to Clipboard** button.

## Configuration (optional)
Override defaults with environment variables before starting the backend:
- `OLLAMA_BASE_URL` (default `http://localhost:11434`)
- `OLLAMA_MODEL` (default `qwen2.5:3b`)
- `OLLAMA_TIMEOUT` (default `120`)
- `ALLOWED_ORIGINS` (comma-separated)
