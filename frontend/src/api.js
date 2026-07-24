// Thin wrapper around the backend REST API.
// Change API_BASE if your FastAPI server runs elsewhere.
const API_BASE = "http://localhost:8000";

export async function generateDescription({ productName, category, features }) {
  const res = await fetch(`${API_BASE}/api/generate`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      product_name: productName,
      category,
      features,
    }),
  });

  if (!res.ok) {
    // Surface backend error messages to the UI.
    let message = "Something went wrong.";
    try {
      const data = await res.json();
      message = data.detail || message;
    } catch (_) {
      // ignore JSON parse errors
    }
    throw new Error(message);
  }

  return res.json();
}
